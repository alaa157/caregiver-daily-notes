#!/usr/bin/env bash
# Render the Rafeek poster (A1 print) and infographic (screen) from their HTML sources.
#
#   ./render.sh           PDF + PNG deliverables
#   ./render.sh --print   also writes a CMYK poster PDF for a print shop
#
# Requires: google-chrome (or CHROME=/path), pdftoppm, python3 + Pillow.
# --print additionally needs Ghostscript.

set -euo pipefail
cd "$(dirname "$0")"

CHROME="${CHROME:-google-chrome}"
OUT="exports"
mkdir -p "$OUT"

render_pdf () { # $1 = html, $2 = pdf
  "$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --virtual-time-budget=4000 --no-pdf-header-footer \
    --print-to-pdf="$2" "file://$PWD/$1" >/dev/null 2>&1
}

render_png () { # $1 = html, $2 = png, $3 = width, $4 = height
  "$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --virtual-time-budget=4000 --force-device-scale-factor=1 \
    --window-size="$3,$4" --screenshot="$2" "file://$PWD/$1" >/dev/null 2>&1
}

echo "→ poster (A1, 600×847 mm with 3 mm bleed)"
render_pdf poster.html "$OUT/poster.pdf"
pdftoppm -png -r 60 -singlefile "$OUT/poster.pdf" "$OUT/poster-preview"

echo "→ slide (16:9, 2560×1440) + PDF at 13.333×7.5 in"
render_png slide.html "$OUT/slide.png" 2560 1440
render_pdf slide.html "$OUT/slide.pdf"
python3 - "$OUT/slide.png" "$OUT/slide-1920.png" <<'PY'
import sys
from PIL import Image
Image.open(sys.argv[1]).convert("RGB").resize((1920, 1080), Image.LANCZOS).save(sys.argv[2])
PY

echo "→ infographic (1200×3370)"
render_png infographic.html "$OUT/infographic.png" 1200 3370
render_pdf infographic.html "$OUT/infographic.pdf"

echo "→ infographic share copy (1080 wide)"
python3 - "$OUT/infographic.png" "$OUT/infographic-1080.png" <<'PY'
import sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w = 1080
im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, optimize=True)
PY

if [[ "${1:-}" == "--print" ]]; then
  echo "→ CMYK poster for print (text outlined, 3 mm bleed)"
  ICC="/usr/share/color/icc/ghostscript/default_cmyk.icc"
  GS_ARGS=(-dSAFER -dBATCH -dNOPAUSE -dQUIET -sDEVICE=pdfwrite -dPDFSETTINGS=/prepress
           -dNoOutputFonts -sColorConversionStrategy=CMYK -dProcessColorModel=/DeviceCMYK)
  [[ -f "$ICC" ]] && GS_ARGS+=(-sOutputICCProfile="$ICC")

  gs "${GS_ARGS[@]}" -sOutputFile="$OUT/poster-print.pdf" "$OUT/poster.pdf"

  # TrimBox = 594×841 mm inside the 600×847 mm page (3 mm bleed on each side)
  python3 - "$OUT/poster-print.pdf" <<'PY'
import sys, pymupdf
doc = pymupdf.open(sys.argv[1])
for page in doc:
    page.set_trimbox(pymupdf.Rect(8.5039, 8.5039, 1692.376, 2392.456))
doc.saveIncr()
doc.close()
PY
  echo "   $OUT/poster-print.pdf"
fi

echo
echo "deliverables in $OUT/ (committed — keep them in sync with the HTML sources):"
ls -1sh "$OUT" | sed 's/^/  /'
