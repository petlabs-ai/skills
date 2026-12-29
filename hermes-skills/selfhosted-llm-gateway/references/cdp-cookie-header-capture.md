# Driving a logged-in browser over CDP

Use this when you need something only the real browser can produce: decrypted
cookies, or the authoritative headers of a request the page makes.

## Launch with debugging

Chromium-based browsers take `--remote-debugging-port`. Prefer a **real** profile
(not a copy) so the logged-in session is present; a running browser locks its
profile, so launch only when it is closed.

```powershell
Start-Process -FilePath '<browser>.exe' -ArgumentList @(
  '--remote-debugging-port=9222','--remote-allow-origins=*',
  '--no-first-run','--no-default-browser-check','about:blank')
```

Then `http://127.0.0.1:9222/json/version` and `/json` list targets.

Dedicated browser-automation CLIs often hang on navigation to heavy apps. When
one does, drop to raw CDP — `scripts/cdp.py` in this skill is enough.

## Read decrypted cookies

`Network.getAllCookies` returns values the browser has already decrypted, which
is the only practical route for app-bound (v20) cookie encryption.

```python
cookies = ws.call("Network.getAllCookies")["result"]["cookies"]
jar = "; ".join(f"{c['name']}={c['value']}" for c in cookies if "qwen" in c["domain"])
```

Write the jar to a file and print only names, lengths, and expiry. Never echo
values into the transcript.

## Capture the headers of a real request

Enable `Network`, trigger the request from the page, and read
`Network.requestWillBeSent`:

```python
ws.call("Network.enable")
# ... make the page issue the request ...
msg = ws.recv()                      # loop, filtering on msg["method"]
r = msg["params"]["request"]      # r["headers"], r["postData"], r["url"]
```

This is the ground truth for any header contract. Note CDP omits the
`Cookie` header on cross-origin requests — the browser still sends it, so
replay with your own cookie header.

To force a token refresh for capture, clear the token from `localStorage` and
reload; the app re-authenticates from its cookies.

## Send input for a capture

```python
ws.evaluate("document.querySelector('textarea').focus()")
ws.call("Input.insertText", {"text": "..."})
ws.call("Input.dispatchKeyEvent", {"type": "keyDown", "key": "Enter",
                                       "windowsVirtualKeyCode": 13})
```

Then wait on `Network.responseReceived` and read `document.body.innerText` to
see whether the reply rendered.

## Shut it down

A browser left with `--remote-debugging-port` lets any local process drive it.
Close the instance you opened once the capture is done, and say so.
