#!/bin/sh
# notatki.md -> index.html (jeden samodzielny plik). Wymaga: pandoc 3.x
cd "$(dirname "$0")" && pandoc notatki.md -o index.html \
  --standalone --template szablon.html \
  --toc --toc-depth=2 \
  --lua-filter svg-inline.lua \
  --syntax-highlighting=breezedark \
  && echo "OK: $(pwd)/index.html"
