"""Build every book in library.py into the books folder, then the shelf list the reader opens with.
Usage: python build_library.py "<folder of PDFs>" [book ids...]   (--text skips drawing the page pictures)
The output holds the books' full text, so keep it for your own use."""
import json, pathlib, re, shutil, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
import pymupdf
from library import BOOKS
from split import split_book

here = pathlib.Path(__file__).resolve().parent
OUT = here / "books"


def nice(t):
    t = re.sub(r"\s+", " ", re.sub(r"[\ue000-\uf8ff]", "", t)).strip(" .:-")
    t = re.sub(r"(?i)^(chapter|module|part|unit)\s*(\d+|one|two|three|four|five|six|seven|eight|nine|ten)?\s*[:.\-–]?\s*", "", t) or t
    t = re.sub(r"^\d+[.:]?\s+", "", t)
    if sum(c.isupper() for c in t) > .6 * sum(c.isalpha() for c in t):
        small = {"a", "an", "and", "the", "of", "in", "on", "to", "for", "with", "or", "vs", "versus"}
        t = " ".join(w.lower() if i and w.lower() in small else w[:1].upper() + w[1:].lower() for i, w in enumerate(t.split()))
    return t.strip()


def chapters(b, doc):
    if "ch" in b: return b["ch"], b["end"]
    toc = [(lv, re.sub(r"\s+", " ", t).strip(), p) for lv, t, p in doc.get_toc() if p > 0]
    hit = [(i, lv, t, p) for i, (lv, t, p) in enumerate(toc) if re.search(b["toc"], t) and lv <= b.get("level", 9) and (not b.get("only") or lv == b["level"])]
    lv = max(h[1] for h in hit); i, _, _, last = hit[-1]
    end = next((p for l, t, p in toc[i + 1:] if l <= hit[-1][1] and p > last), len(doc) + 1)
    rows = []
    for _, _, t, p in hit:
        if b.get("header"): t = doc[p - 1].get_text().split("\n")[0].split("Theories")[-1]
        if b.get("planner"): t = re.sub(r"\s+\d+[a-z]?$", "", doc[p].get_text().strip().split("\n")[0])
        if not rows or p > rows[-1][1]: rows.append((nice(t), p))
    return rows, b.get("end", end)


Q = re.compile(r"^(What|Why|How|Do|Does|Can|Could|Is|Are|Would|Should|Have|Did|When|Who|Which|Where)\b")
def hooks(scenes):
    """A scene that asks a good question opens with it; the words are the book's own."""
    for s in scenes:
        qs = [x for p in s["ps"] if p["k"] == "p" for x in p["s"] if x.endswith("?")]
        if len(qs) > 5: continue
        good = [x for x in qs if 6 <= len(x.split()) <= 18 and Q.match(x) and not re.search(r"(?i)\b(this|that|these|those|it|they|them|he|she|his|her|above|below|figure|table|chapter|following|exercise|question)\b|[=_]", x)]
        if good: s["h"] = good[0]


def handmade(id, data):
    """Openers, recaps, quizzes and drawings from handmade/<id>.py; returns the drawings' code for book.js."""
    f = here / "handmade" / (id + ".py")
    if not f.exists(): return ""
    m = {}; exec(compile(f.read_text(encoding="utf-8"), str(f), "exec"), m)
    fix = [(re.compile(a), b) for a, b in m.get("FIX", [])]
    def clean(x):
        for a, b in fix: x = a.sub(b, x)
        return x
    notes = here / "private" / (id + ".json")   # footnotes are the book's own text, so they stay out of the shared code
    if notes.exists():   # pages kept only for a footnote: show the note itself, or nothing if it is just a reference
        m["NOTES"] = {int(k): v for k, v in json.loads(notes.read_text(encoding="utf-8")).items()}
        for s in data["scenes"]:
            s["ps"] = [{"k": "p", "s": m["NOTES"][p["pg"]]} if m["NOTES"].get(p.get("pg")) else p for p in s["ps"] if p["k"] != "fig" or m["NOTES"].get(p["pg"]) != []]
    for s in data["scenes"]:
        s["t"] = clean(s["t"])
        if "h" in s: s["h"] = clean(s["h"])
        for p in s["ps"]:
            if "s" in p: p["s"] = [clean(x) for x in p["s"]]
    js = here / "handmade" / (id + ".art.js"); code = js.read_text(encoding="utf-8") if js.exists() else ""; bad = []
    for e in m["E"]:
        hit = [s for s in data["scenes"] if s["c"] == e["c"] - 1 and re.search(e["pat"], " ".join(x for p in s["ps"] for x in p.get("s", [])))]
        if len(hit) != 1: bad.append((e["c"], e["pat"], len(hit))); continue
        s = hit[0]
        if s.get("made"): bad.append((e["c"], e["pat"], "scene already used")); continue
        s["made"] = 1; s["h"] = e["hook"]
        if e["title"]: s["t"] = e["title"]; s["own"] = 1
        if e["recap"]: s["r"] = e["recap"]
        if e["q"]: s["q"] = e["q"]
        if e["art"]:
            name, pat, cap = e["art"]
            at = next(((i, j) for i, p in enumerate(s["ps"]) for j, x in enumerate(p.get("s", [])) if re.search(pat, x)), None)
            if at and "A." + name + "=" in code: s["art"] = [name, cap, *at]
            else: bad.append((e["c"], name, pat, "no such sentence" if not at else "no such drawing"))
    names = [(s["c"], s["t"]) for s in data["scenes"]]
    for s in data["scenes"]:   # a scene with a title of its own needs no "3 of 58" after it
        if s.pop("own", None) and names.count((s["c"], s["t"])) == 1: s["n"] = 1
    for s in data["scenes"]: s.pop("made", None)
    if m.get("COL"): data["col"] = m["COL"]   # a book may bring its own chapter colours
    if bad: raise ValueError("handmade/" + id + ": " + "; ".join(map(str, bad)))
    return "ART.add((A,{W,Y,R,B,K,G,N,S1,S2,S3,X,c,r,p,l,t,at,an,mv,fi,fo,seq,head,hand,glass,floor})=>{\n" + code + "\n});\n" if code else ""


def one(b, folder, text_only):
    t0 = time.time(); pdf = next(f for f in sorted(pathlib.Path(folder).glob("*.pdf")) if f.name.startswith(b["file"]))
    doc = pymupdf.open(pdf); dest = OUT / b["id"]; dest.mkdir(parents=True, exist_ok=True)
    if b["id"] == "miller":
        import subprocess, tempfile
        with tempfile.TemporaryDirectory() as tmp:   # the first book keeps its own hand-made extractor, hooks and drawings
            subprocess.run([sys.executable, "-B", str(here / "build.py"), str(pdf), str(pathlib.Path(tmp) / "b.json")], check=True, stdout=subprocess.DEVNULL)
            data = json.loads((pathlib.Path(tmp) / "b.json").read_text(encoding="utf-8"))
        info = {"words": sum(len(x.split()) for s in data["scenes"] for p in s["ps"] for x in p.get("s", [])), "scenes": len(data["scenes"]), "figs": 0, "lost_chapters": []}
    else:
        ch, end = chapters(b, doc)
        data, info = split_book(pdf, ch, end, ocr=str(here / "ocr" / b["ocr"]) if "ocr" in b else None, body=b.get("body"), tol=b.get("tol"), loose=b.get("loose", False), pic_min=b.get("pic_min", 220), spaced=b.get("spaced", False), apos=b.get("apos", False), drop=b.get("drop"), spread=b.get("spread", False))
        hooks(data["scenes"])
        info["pages"] = f"{ch[0][1]}-{end - 1}"
    drawings = handmade(b["id"], data)
    data.update(id=b["id"], title=b["title"], author=b["author"])
    pics = sorted({p["pg"] for s in data["scenes"] for p in s["ps"] if p["k"] == "fig"})
    if not text_only:
        for f in dest.glob("p*.jpg"):
            if int(f.stem[1:]) not in pics: f.unlink()
        for p in pics:
            f = dest / f"p{p}.jpg"
            if f.exists(): continue
            pg = doc[p - 1]; z = min(3, 1000 / max(pg.rect.width, 1))
            pg.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csRGB).save(f, jpg_quality=50)
    (dest / "book.js").write_text(drawings + "bookLoaded(" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("\u2028", " ").replace("\u2029", " ") + ")", encoding="utf-8")
    info.update(id=b["id"], chapters=len(data["chapters"]), secs=round(time.time() - t0), mb=round(sum(f.stat().st_size for f in dest.glob("*")) / 1e6, 1))
    (dest / "info.json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    return info


def page():
    """The reader itself: template + drawings + the shelf list."""
    shelf = []
    for b in BOOKS:
        f = OUT / b["id"] / "info.json"
        if f.exists() and (OUT / b["id"] / "book.js").exists():
            i = json.loads(f.read_text(encoding="utf-8")); shelf.append({"id": b["id"], "title": b["title"], "author": b["author"], "n": i["scenes"], "ch": i["chapters"], "w": i["words"]})
    known = {b["id"] for b in BOOKS}
    for f in sorted(OUT.glob("*/info.json")):   # books made some other way, like the starter guide
        i = json.loads(f.read_text(encoding="utf-8"))
        if i["id"] not in known and "title" in i: shelf.append({"id": i["id"], "title": i["title"], "author": i["author"], "n": i["scenes"], "ch": i["chapters"], "w": i["words"]})
    html = (here / "template.html").read_text(encoding="utf-8")
    html = html.replace("/*ART*/", (here / "art.js").read_text(encoding="utf-8")).replace("/*SHELF*/", json.dumps(shelf, ensure_ascii=False).replace("</", "<\\/"))
    (here / "book-reels.html").write_text(html, encoding="utf-8"); return len(shelf)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; ids = args[1:]
    todo = [b for b in BOOKS if not ids or b["id"] in ids]
    with ProcessPoolExecutor(3) as ex:
        jobs = {ex.submit(one, b, args[0], "--text" in sys.argv): b["id"] for b in todo}
        for j in as_completed(jobs):
            try: print(json.dumps(j.result(), ensure_ascii=False), flush=True)
            except BaseException as e: print("FAILED", jobs[j], type(e).__name__, e, flush=True)
    if "--text" not in sys.argv: print(page(), "books on the shelf")
