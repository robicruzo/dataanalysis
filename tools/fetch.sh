#!/usr/bin/env bash
# Download the Pressbooks source of the book via its JSON API.
# usage: tools/fetch.sh RAW_DIR
# Then:  python3 tools/convert.py RAW_DIR .   (requires pandoc, beautifulsoup4, lxml)
#        and download the images listed in tools/images.json into src/img/.
set -euo pipefail
RAW=${1:?usage: fetch.sh RAW_DIR}
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
B=https://uq.pressbooks.pub/portable-introduction-data-analysis/wp-json/pressbooks/v2
mkdir -p "$RAW/json"
curl -sf -A "$UA" "$B/toc" -o "$RAW/toc.json"
python3 -I - "$RAW/toc.json" <<'EOF' | while read -r kind id; do
import json, sys
t = json.load(open(sys.argv[1]))
for c in t["front-matter"]: print("front-matter", c["id"])
for c in t["back-matter"]: print("back-matter", c["id"])
for p in t["parts"]:
    for c in p["chapters"]: print("chapters", c["id"])
EOF
  case $kind in front-matter) pre=fm;; back-matter) pre=bm;; *) pre=ch;; esac
  curl -sf -A "$UA" "$B/$kind/$id" -o "$RAW/json/$pre-$id.json"
done
