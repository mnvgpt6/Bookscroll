"""Scenes for the first book, with its hand-written hooks, quizzes and drawings.
build_library.py runs this as:  python build.py "path to the book.pdf" out.json"""
import base64, json, pathlib, re, subprocess, sys, tempfile
import pymupdf

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from extras import ART, E

pdf = sys.argv[1]
with tempfile.TemporaryDirectory() as tmp:
    raw = pathlib.Path(tmp) / "book.json"
    subprocess.run([sys.executable, str(here / "extract.py"), pdf, str(raw)], check=True)
    book = json.loads(raw.read_text(encoding="utf-8"))

text = lambda s: " ".join(x for p in s["ps"] for x in p.get("s", []))
bad = []
for e in E:
    hit = next((s for s in book["scenes"] if s["c"] == e["c"] - 1 and s["t"].startswith(e["title"]) and re.search(e["pat"], text(s)) and "h" not in s), None)
    if not hit: bad.append((e["c"], e["title"], e["pat"])); continue
    hit["h"] = e["hook"]
    if e["recap"]: hit["r"] = e["recap"]
    if e["q"]: hit["q"] = e["q"]
for c, pat, name, cap in ART:
    hit = next(((s, i, j) for s in book["scenes"] if s["c"] == c - 1 and "art" not in s for i, q in enumerate(s["ps"]) for j, x in enumerate(q.get("s", [])) if re.search(pat, x)), None)
    if hit: hit[0]["art"] = [name, cap, hit[1], hit[2]]
    else: bad.append((c, pat, name))
if bad: sys.exit("No matching scene for: " + repr(bad))

if len(sys.argv) > 2:   # called by build_library.py: hand over the scenes, it does the rest
    pathlib.Path(sys.argv[2]).write_text(json.dumps(book, ensure_ascii=False), encoding="utf-8"); sys.exit()
doc = pymupdf.open(pdf)
figs = {}
for s in book["scenes"]:
    for p in s["ps"]:
        if p["k"] == "fig" and p["pg"] not in figs:
            pix = doc[p["pg"] - 1].get_pixmap(dpi=150, colorspace=pymupdf.csGRAY)
            figs[p["pg"]] = "data:image/jpeg;base64," + base64.b64encode(pix.tobytes("jpeg", jpg_quality=60)).decode()
book["figs"] = figs
book["id"] = "miller"
meta = doc.metadata or {}
stem = pathlib.Path(pdf).stem
book["title"] = (meta.get("title") or stem.split(" -")[0]).strip()
book["author"] = (meta.get("author") or (stem.split(" -")[1] if " -" in stem else "")).strip()
data = json.dumps(book, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
out = here / "book-reels.html"
out.write_text((here / "template.html").read_text(encoding="utf-8").replace("/*ART*/", (here / "art.js").read_text(encoding="utf-8")).replace("/*DATA*/", data), encoding="utf-8")
print(f"{out}  {out.stat().st_size/1e6:.1f} MB, {len(figs)} figure pages, {sum('h' in s for s in book['scenes'])} hooks, {sum('q' in s for s in book['scenes'])} quizzes, {sum('art' in s for s in book['scenes'])} illustrations")
for i, s in enumerate(book["scenes"]):
    if "art" in s: print("  ", s["art"][0], "-> scene", i + 1, s["t"], s["i"])
