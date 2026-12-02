#!/bin/sh
# Build the companion PDF from its single editable source.
set -eu
source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
output=${1:-"$source_dir/SPROUT.pdf"}
source_hash=$(shasum -a 256 "$source_dir/SPROUT.md" | cut -d ' ' -f 1)
title=$(sed -n '1s/^# //p' "$source_dir/SPROUT.md")
export SOURCE_DATE_EPOCH=1796169600
exec pandoc --from=markdown --pdf-engine=tectonic --pdf-engine-opt=--only-cached \
  --metadata='author=Chey G. A. Loveday' \
  --metadata="title-meta=$title" \
  --metadata="subject=Generated PDF. Edit companions/sprout/SPROUT.md. Source SHA-256 $source_hash. Build with sh companions/sprout/build.sh." \
  -V papersize:a4 -V fontsize:12pt -V geometry:margin=23mm \
  -V mainfont=lmroman10-regular.otf \
  -V 'mainfontoptions=BoldFont=lmroman10-bold.otf,ItalicFont=lmroman10-italic.otf' \
  -V mathfont=latinmodern-math.otf \
  -V monofont=lmmono10-regular.otf \
  -V colorlinks=true -V urlcolor:MidnightBlue \
  -o "$output" "$source_dir/SPROUT.md"
