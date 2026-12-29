#!/usr/bin/env bash
# chunked-get.sh URL OUTPUT [N]
#
# Download URL to OUTPUT using N parallel range-start streams, each cut to size
# with `head -c`. Needed because the CDNs reachable from this host honour a
# Range START but ignore the END (they stream to EOF), and a single stream
# resets at ~25 KB/s.
#
#   bash chunked-get.sh https://example.com/big.zip ./big.zip 12
#
# `-q` bypasses ~/.curlrc so its --retry cannot append-duplicate a partial body.
# Parts are concatenated in NUMERIC order (part10 after part9), never via a
# `part*` glob, which bash sorts lexicographically.
set -u
URL="${1:?url}"; OUT="${2:?output}"; N="${3:-12}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

SIZE="$(curl -4 -q -sS --ssl-no-revoke -I -L "$URL" 2>/dev/null \
  | grep -i '^content-length' | tail -1 | tr -d '\r' | awk '{print $2}')"
[ -n "$SIZE" ] || { echo "could not determine size for $URL" >&2; exit 1; }
CHUNK=$(( (SIZE + N - 1) / N ))
echo "url=$URL size=$SIZE parts=$N chunk=$CHUNK"

fetch_part() {
  local i=$1 start=$2 want=$3 out="$TMP/part$i"
  for a in $(seq 1 20); do
    local have=0
    [ -f "$out" ] && have=$(stat -c %s "$out")
    [ "$have" -eq "$want" ] && return 0
    curl -q -4 -sS --ssl-no-revoke -L --connect-timeout 20 --max-time 600 \
         --speed-limit 20000 --speed-time 25 -r "$start-" "$URL" 2>/dev/null \
      | head -c "$want" > "$out"
    have=$(stat -c %s "$out" 2>/dev/null || echo 0)
    [ "$have" -eq "$want" ] && return 0
    sleep 1
  done
  echo "part$i FAILED ($have/$want)" >&2
  return 1
}

for i in $(seq 0 $((N-1))); do
  start=$(( i * CHUNK )); want=$(( SIZE - start )); [ "$want" -gt "$CHUNK" ] && want=$CHUNK
  fetch_part "$i" "$start" "$want" &
done
wait

BAD=0
for i in $(seq 0 $((N-1))); do
  start=$(( i * CHUNK )); want=$(( SIZE - start )); [ "$want" -gt "$CHUNK" ] && want=$CHUNK
  have=$(stat -c %s "$TMP/part$i" 2>/dev/null || echo 0)
  [ "$have" -eq "$want" ] || { echo "part$i $have/$want" >&2; BAD=1; }
done

if [ "$BAD" -eq 0 ]; then
  cat $(for i in $(seq 0 $((N-1))); do echo "$TMP/part$i"; done) > "$OUT"
  echo "OK $OUT $(stat -c %s "$OUT") bytes"
  exit 0
fi
echo "INCOMPLETE" >&2
exit 1
