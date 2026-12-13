#!/bin/sh
cd "$(dirname "$0")" && pandoc notatki.md -o index.html \
  --standalone --template szablon.html \
  --toc --toc-depth=2 \
  --lua-filter svg-inline.lua \
  --syntax-highlighting=breezedark \
  && echo "OK: $(pwd)/index.html"
