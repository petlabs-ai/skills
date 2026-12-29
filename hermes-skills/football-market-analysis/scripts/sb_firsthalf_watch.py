#!/usr/bin/env python3
"""SportyBet first-half totals watch: scan, log, settle.

Read-only. Scans the basketball board for first-half totals whose line deviates
from a 50% share of the full-game line (NBA halves split 50.2/49.8), logs
candidates with a timestamp, and settles finished first halves from the event API.

Usage:
    python sb_firsthalf_watch.py             # scan + log + settle
    python sb_firsthalf_watch.py --settle-only

Files written next to this script: picks.jsonl, results.jsonl, log.md.
"""
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
BOARD = "https://www.sportybet.com/ng/sport/basketball/today"
API = ("https://www.sportybet.com/api/ng/factsCenter/pcUpcomingEvents?"
       "sportId=sr%3Asport%3A2&marketId=68%2C225%2C219&pageSize=100&pageNum=1"
       "&todayGames=true&timeline=3.2")
EVENT = "https://www.sportybet.com/api/ng/factsCenter/event?eventId=%s&productId=3"
BENCH_SHARE = 0.500   # NBA halves split 50.2/49.8; the board median is ~50%
MIN_DEV = 0.015       # ignore anything within 1.5 points of the benchmark
MIN_PRICE = 1.55
FINISHED = ("FT", "Finished", "Ended", "Abandoned", "OT")


def fetch(url, ref, tries=3):
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": UA, "Referer": ref})
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.load(r)
            return json.loads(d["body"]) if isinstance(d.get("body"), str) else d
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2)
    raise last


def balanced(markets, mid):
    """(line, over_odds, under_odds) for the most balanced line of a market."""
    best = None
    for m in markets:
        if str(m.get("id")) != str(mid):
            continue
        outs = {str(o.get("desc", "")): o for o in m.get("outcomes", [])
                if o.get("isActive")}
        ov = next((v for k, v in outs.items() if k.startswith("Over")), None)
        un = next((v for k, v in outs.items() if k.startswith("Under")), None)
        if not ov or not un:
            continue
        line = None
        for tok in str(ov.get("desc", "")).replace(",", " ").split():
            try:
                line = float(tok)
            except ValueError:
                pass
        if line is None:
            continue
        gap = abs(float(ov["odds"]) - float(un["odds"]))
        if best is None or gap < best[0]:
            best = (gap, line, float(ov["odds"]), float(un["odds"]))
    return best[1:] if best else None


def scan():
    data = fetch(API, BOARD).get("data") or {}
    rows = []
    for t in data.get("tournaments") or []:
        for e in t.get("events") or []:
            full = balanced(e.get("markets") or [], 225)
            half = balanced(e.get("markets") or [], 68)
            if not full or not half:
                continue
            fl = full[0]
            hl, ho, hu = half
            share = hl / fl
            dev = share - BENCH_SHARE
            if abs(dev) < MIN_DEV:
                continue
            side = "Over" if dev < 0 else "Under"
            price = ho if side == "Over" else hu
            if price < MIN_PRICE:
                continue
            rows.append({
                "tournament": t.get("name"),
                "event": "%s vs %s" % (e.get("homeTeamName"), e.get("awayTeamName")),
                "eventId": e.get("id"), "full_line": fl, "half_line": hl,
                "half_over": ho, "half_under": hu,
                "half_share": round(share, 4), "side": side, "odds": price,
            })
    rows.sort(key=lambda r: r["half_share"])
    return rows


def _score(s):
    try:
        h, a = str(s).split(":")
        return int(h), int(a)
    except Exception:  # noqa: BLE001
        return None


def settle(event_id):
    """First-half total and status for a finished fixture, or None."""
    e = (fetch(EVENT % str(event_id).replace(":", "%3A"), BOARD)
         .get("data") or {})
    ms = e.get("matchStatus")
    if ms not in FINISHED:
        return None
    halves = []
    for item in (e.get("gameScore") or []):
        sc = _score(item)
        if sc:
            halves.append(sc)
    if len(halves) >= 4:            # quarters: first half = Q1 + Q2
        h = halves[0][0] + halves[1][0]
        a = halves[0][1] + halves[1][1]
    elif halves:                   # halves: first entry is the first half
        h, a = halves[0]
    else:
        sc = _score(e.get("setScore"))
        if not sc:
            return None
        h, a = sc
    return {"home": h, "away": a, "total": h + a, "matchStatus": ms}


def main():
    settle_only = "--settle-only" in sys.argv
    if not settle_only:
        rows = scan()
        print("candidates:", len(rows))
        for r in rows:
            print("  %-44s %-26s %s %s @%.2f  full %s  share %.3f" % (
                r["event"][:44], r["tournament"][:26], r["side"],
                r["half_line"], r["odds"], r["full_line"], r["half_share"]))
        path = os.path.join(HERE, "picks.jsonl")
        have = set()
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                try:
                    have.add(json.loads(line)["eventId"])
                except Exception:  # noqa: BLE001
                    pass
        now = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        added = 0
        with open(path, "a", encoding="utf-8") as f:
            for r in rows:
                if r["eventId"] in have:
                    continue
                f.write(json.dumps({"ts": now, "sport": "basketball", **r,
                                  "rule": "1H share %.3f vs bench %.3f" % (
                                      r["half_share"], BENCH_SHARE)}) + "\n")
                added += 1
        print("logged", added)

    rp = os.path.join(HERE, "results.jsonl")
    done = set()
    if os.path.exists(rp):
        for line in open(rp, encoding="utf-8"):
            try:
                done.add(json.loads(line)["eventId"])
            except Exception:  # noqa: BLE001
                pass
    n = 0
    if os.path.exists(os.path.join(HERE, "picks.jsonl")):
        for line in open(os.path.join(HERE, "picks.jsonl"), encoding="utf-8"):
            try:
                p = json.loads(line)
            except Exception:  # noqa: BLE001
                continue
            if not p.get("eventId"):
                continue
            if p["eventId"] in done:
                continue
            s = settle(p["eventId"])
            if not s or s["matchStatus"] not in FINISHED:
                continue
            won = ((s["total"] > p["half_line"]) if p["side"] == "Over"
                   else (s["total"] < p["half_line"]))
            with open(rp, "a", encoding="utf-8") as f:
                f.write(json.dumps({**p, "settled": s, "won": won}) + "\n")
            done.add(p["eventId"])
            n += 1
    print("settled", n)


if __name__ == "__main__":
    main()
