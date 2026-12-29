"""Dependency-free CDP-over-WebSocket client (stdlib only).

Use when a browser-automation CLI hangs and you need to talk to a running
Chromium/Brave directly: read decrypted cookies, capture the headers of a real
request, evaluate JS.

    import cdp
    ws = cdp.connect(9222)              # or cdp.connect(9222, url_substr="qwen")
    print(ws.evaluate("location.href"))
    cookies = ws.call("Network.getAllCookies")["result"]["cookies"]
    ws.send("Network.enable")           # then loop ws.recv() for events

Launch the browser with --remote-debugging-port=9222 first; see
references/cdp-cookie-header-capture.md.
"""

import base64
import json
import os
import socket
import struct
import urllib.request


class WS:
    def __init__(self, url, timeout=60):
        rest = url[5:]
        hostport, _, path = rest.partition("/")
        host, _, port = hostport.partition(":")
        self.sock = socket.create_connection((host, int(port or 80)), timeout=timeout)
        self.sock.settimeout(timeout)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\nHost: {hostport}\r\n"
            "Upgrade: websocket\r\nConnection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise RuntimeError("ws handshake dropped")
            buf += chunk
        head, _, self.buf = buf.partition(b"\r\n\r\n")
        if b"101" not in head.split(b"\r\n")[0]:
            raise RuntimeError("ws handshake refused: " + head.split(b"\r\n")[0].decode(errors="replace"))
        self._id = 0

    def _read_exact(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("ws closed")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def _frame(self, payload):
        header = bytearray([0x81])
        n = len(payload)
        mask = os.urandom(4)
        if n < 126:
            header.append(0x80 | n)
        elif n < 65536:
            header.append(0x80 | 126)
            header += struct.pack(">H", n)
        else:
            header.append(0x80 | 127)
            header += struct.pack(">Q", n)
        header += mask
        return bytes(header) + bytes(b ^ mask[i % 4] for i, b in enumerate(payload))

    def send(self, method, params=None):
        """Send a command without waiting for its reply."""
        self._id += 1
        body = json.dumps({"id": self._id, "method": method, "params": params or {}}).encode()
        self.sock.sendall(self._frame(body))
        return self._id

    def recv(self, timeout=30):
        """Return the next protocol message (command reply or event)."""
        self.sock.settimeout(timeout)
        while True:
            b1, b2 = self._read_exact(2)
            opcode, ln = b1 & 0x0F, b2 & 0x7F
            if ln == 126:
                ln = struct.unpack(">H", self._read_exact(2))[0]
            elif ln == 127:
                ln = struct.unpack(">Q", self._read_exact(8))[0]
            data = self._read_exact(ln)
            if opcode == 0x9:  # ping
                continue
            if opcode == 0x8:  # close
                raise RuntimeError("ws close frame")
            return json.loads(data.decode())

    def call(self, method, params=None, timeout=60):
        mid = self.send(method, params)
        self.sock.settimeout(timeout)
        while True:
            msg = self.recv(timeout=timeout)
            if msg.get("id") == mid:
                return msg

    def evaluate(self, expr, timeout=60):
        r = self.call("Runtime.evaluate",
                      {"expression": expr, "returnByValue": True, "awaitPromise": True},
                      timeout=timeout)
        res = r.get("result", {})
        if "exceptionDetails" in res:
            return {"__error__": str(res["exceptionDetails"])[:300]}
        return res.get("result", {}).get("value")

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


def list_targets(port=9222):
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=10) as r:
        return [t for t in json.loads(r.read().decode()) if t.get("type") == "page"]


def connect(port=9222, url_substr="", index=0):
    """Attach to a page target, preferring one whose URL contains url_substr."""
    targets = list_targets(port)
    if url_substr:
        preferred = [t for t in targets if url_substr in t.get("url", "")]
        if preferred:
            targets = preferred
    if not targets:
        raise RuntimeError(f"no page targets on port {port}")
    return WS(targets[min(index, len(targets) - 1)]["webSocketDebuggerUrl"])


if __name__ == "__main__":
    import sys

    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9222
    needle = sys.argv[2] if len(sys.argv) > 2 else ""
    w = connect(port, needle)
    print("href:", w.evaluate("location.href"))
    print("title:", w.evaluate("document.title"))
    w.close()
