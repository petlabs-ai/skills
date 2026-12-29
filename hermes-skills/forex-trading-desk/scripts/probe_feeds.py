"""Probe which symbols / intervals / ranges actually return data.

Run before committing to a dataset or adding a pair to the desk:

    python probe_feeds.py

Stdlib only. Prints a table of bar counts so unsupported combinations are
caught before strategy code depends on them.
"""
import json
import ssl
import sys
import time
import urllib.request

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

SYMBOLS = {
    "EURUSD": "EURUSD=X", "GBPUSD": "GBPUSD=X", "USDJPY": "USDJPY=X",
    "AUDUSD": "AUDUSD=X", "USDCAD": "USDCAD=X", "NZDUSD": "NZDUSD=X",
    "XAUUSD": "GC=F",
}
COMBOS = [("5m", "60d"), ("15m", "60d"), ("1h", "2y"), ("1d", "5y")]

_ctx = ssl.create_default_context()
_ctx.check_hostname = False
_ctx.verify_mode = ssl.CERT_NONE


def probe(symbol, interval, range_, retries=3):
    url = ("https://query2.finance.yahoo.com/v8/finance/chart/"
           f"{symbol}?range={range_}&interval={interval}")
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            raw = urllib.request.urlopen(req, context=_ctx, timeout=25).read()
            d = json.loads(raw)
            res = d["chart"]["result"]
            if not res:
                last = "empty result"
            else:
                ts = res[0].get("timestamp") or []
                if ts:
                    return len(ts), time.strftime("%Y-%m-%d", time.gmtime(ts[0])), \
                        time.strftime("%Y-%m-%d", time.gmtime(ts[-1]))
                last = "no timestamps"
        except Exception as exc:  # noqa: BLE001
            last = repr(exc)
        time.sleep(1.0 + attempt)
    return None, last, "-"


def main():
    print(f"{'pair':8s} {'tf':4s} {'range':6s} {'bars':>7s}  {'from':10s} {'to':10s}")
    for pair, sym in SYMBOLS.items():
        for interval, range_ in COMBOS:
            n, start, end = probe(sym, interval, range_)
            shown = str(n) if n is not None else "UNAVAILABLE"
            print(f"{pair:8s} {interval:4s} {range_:6s} {shown:>7s}  {start:10s} {end:10s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
