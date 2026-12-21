#!/bin/sh
# Fetch Internet Archive copies of FDA's own MAUDE base files (FDA's server refuses scripted requests).
# usage: fetch_archive.sh DEST_DIR
D="$1"
get() {  # timestamp file
  out="$D/$1_$2"
  for i in 1 2 3 4 5; do
    curl -sSL -m 1500 -o "$out" -w "%{http_code} %{size_download} bytes %{url_effective}\n" "https://web.archive.org/web/$1id_/https://www.accessdata.fda.gov/MAUDE/ftparea/$2"
    if python3 -I -c "import sys,zipfile; z=zipfile.ZipFile(sys.argv[1]); print([ (i.filename,i.file_size) for i in z.infolist()])" "$out" 2>/dev/null; then shasum -a 256 "$out"; return 0; fi
    echo "attempt $i did not give a readable zip; waiting"; sleep 30
  done
  return 1
}
get 20260122155015 mdrfoiadd.zip
sleep 10
get 20251216005214 mdrfoi.zip
sleep 10
get 20260122214316 foitextadd.zip
