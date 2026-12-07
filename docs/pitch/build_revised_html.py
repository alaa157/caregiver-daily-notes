from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
PITCH = ROOT / "docs/pitch"
PDF = PITCH / "rafeek-pitch-deck.pdf"
ASSET_DIR = PITCH / "assets/slideshow-14"
OUTPUT = PITCH / "rafeek-pitch-deck.html"
SLIDE_COUNT = 14

def build():
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    for stale_image in ASSET_DIR.glob("slide-*.jpg"):
        stale_image.unlink()
    prefix = ASSET_DIR / "slide"
    subprocess.run([
        "pdftoppm", "-jpeg", "-jpegopt", "quality=90",
        "-r", "110", "-f", "1", "-l", str(SLIDE_COUNT),
        str(PDF), str(prefix)
    ], check=True)
    slides = sorted(ASSET_DIR.glob("slide-*.jpg"))
    if len(slides) != SLIDE_COUNT:
        raise RuntimeError(f"Expected {SLIDE_COUNT} rendered slides, found {len(slides)}")

    sections = []
    for index, path in enumerate(slides, 1):
        sections.append(
            f'<section class="slide{" active" if index == 1 else ""}" '
            f'data-index="{index}"><img src="assets/slideshow-14/{path.name}" '
            f'alt="Rafeek presentation slide {index}" draggable="false"></section>'
        )
    body = "\n".join(sections)
    html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rafeek — DEPI Software Testing Presentation</title>
<style>
:root{color-scheme:dark;font-family:Arial,sans-serif}
*{box-sizing:border-box}
html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#101512}
#stage{position:fixed;inset:0;display:grid;place-items:center}
.slide{display:none;max-width:100vw;max-height:100vh;width:100vw;height:100vh;align-items:center;justify-content:center}
.slide.active{display:flex}
.slide img{display:block;max-width:100vw;max-height:100vh;width:auto;height:auto;object-fit:contain;user-select:none}
#progress{position:fixed;left:0;top:0;height:4px;background:#C77F68;width:7.14%;z-index:10;transition:width .15s}
#controls{position:fixed;right:18px;bottom:18px;z-index:11;display:flex;align-items:center;gap:9px}
button{border:1px solid #ffffff55;background:#1D4635e8;color:#fff;border-radius:30px;padding:10px 16px;font-size:14px;cursor:pointer}
button:hover{background:#285B45}
#counter{color:#fff;font-size:13px;min-width:54px;text-align:center;text-shadow:0 1px 3px #000}
#hint{position:fixed;left:18px;bottom:22px;color:#fff9;font-size:12px;z-index:11;text-shadow:0 1px 3px #000}
@media print{html,body{height:auto;overflow:visible;background:#fff}#stage{position:static;display:block}.slide{display:flex;page-break-after:always;width:100%;height:auto}.slide img{width:100%;height:auto;max-width:100%}#controls,#progress,#hint{display:none}}
</style>
</head>
<body>
<div id="progress"></div>
<main id="stage">""" + body + """</main>
<div id="hint">Use ← → or Space to navigate · Home / End to jump</div>
<nav id="controls">
<button id="prev" type="button">←</button>
<span id="counter">1 / 14</span>
<button id="next" type="button">→</button>
<button id="full" type="button">Fullscreen</button>
</nav>
<script>
const slides=[...document.querySelectorAll('.slide')];
let current=0;
function show(index){
  current=Math.max(0,Math.min(slides.length-1,index));
  slides.forEach((slide,i)=>slide.classList.toggle('active',i===current));
  document.getElementById('counter').textContent=(current+1)+' / '+slides.length;
  document.getElementById('progress').style.width=((current+1)/slides.length*100)+'%';
}
document.getElementById('prev').addEventListener('click',()=>show(current-1));
document.getElementById('next').addEventListener('click',()=>show(current+1));
document.getElementById('full').addEventListener('click',()=>{
  if(document.fullscreenElement) document.exitFullscreen();
  else document.documentElement.requestFullscreen?.();
});
addEventListener('keydown',event=>{
  if(['ArrowRight','PageDown',' '].includes(event.key)){event.preventDefault();show(current+1);}
  else if(['ArrowLeft','PageUp'].includes(event.key)){event.preventDefault();show(current-1);}
  else if(event.key==='Home')show(0);
  else if(event.key==='End')show(slides.length-1);
});
show(0);
</script>
</body>
</html>
"""
    OUTPUT.write_text(html, encoding="utf-8")
    print(f"Generated {OUTPUT} with {len(slides)} slides")

if __name__ == "__main__":
    build()
