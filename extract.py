"""Turn the PDF into scenes (sections split into ~500-word parts, each a list of paragraphs of sentences).
Usage: python extract.py <book.pdf> <out.json>"""
import json, re, sys
from collections import Counter
import pymupdf

pdf, out = sys.argv[1], sys.argv[2]
doc = pymupdf.open(pdf)
toc = doc.get_toc()
chap_pages = [(t.strip(), p) for lv, t, p in toc if lv == 1 and t.startswith("Chapter")]
end_page = next((p for lv, t, p in toc if lv == 1 and t.strip().lower().startswith("reference")), len(doc) + 1)

items = []   # (chapter, kind, text, page)
def add(*a): items.append(list(a))

for ci, (title, start) in enumerate(chap_pages):
    stop = chap_pages[ci + 1][1] if ci + 1 < len(chap_pages) else end_page
    cur = None; lasty = None
    for pno in range(start, min(stop, end_page)):
        lines = []
        for b in doc[pno - 1].get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                sp = [s for s in l["spans"] if s["text"].strip()]
                if not sp: continue
                lines.append((l["bbox"][0], l["bbox"][1], sp[0]["font"], sp[0]["size"], "".join(s["text"] for s in l["spans"]), sp))
        margin = 44 if pno % 2 == 0 else 65
        drop = ""
        prev_ind = False; firstbody = True; figure = False
        for x, y, font, size, text, sp in lines:
            if y < 60 and size < 10: continue
            if "ZapfDingbats" in font:
                text = text.replace("\u25a0", "").strip(); cur = None; lasty = None
                if not text: continue
                rest = [s for s in sp if "Zapf" not in s["font"] and s["text"].strip()]
                font, size = rest[0]["font"], rest[0]["size"]
            if size > 50: drop = text.strip(); cur = None; continue
            if "Duty-Light" in font and size > 25:
                drop = text.strip() + ". "; cur = None; continue
            if "ImagoBQ" in font:
                if 12 < size < 13.5 or 16 < size < 17.5:
                    t = re.sub(r"^\s*>\s*", "", text.split("\u25a0")[0]).strip()
                    k = "h1" if size > 16 or "ExtraBold" in font else "h2"
                    if items and items[-1][1] == k and items[-1][3] == pno and cur is None and lasty is not None and 0 < y - lasty < (24 if size > 16 else 17.5):
                        items[-1][2] += "\n" + t
                    else: add(ci, k, t, pno)
                    cur = None; lasty = y
                continue
            if not font.startswith("Perpetua") or size > 14 or size < 10.5:
                if font.startswith(("Duty", "LegacySans")) and not figure and size < 14:
                    figure = True; add(ci, "fig", "", pno)
                continue
            lasty = None
            quote = size < 12.3
            ind = x - margin > 8 and not quote
            new = cur is None or drop or cur[1] != ("quote" if quote else "p") or (ind and not prev_ind)
            if drop and quote: new = True
            if new:
                cur = [ci, "quote" if quote else "p", (drop + text.lstrip()) if drop else text, pno]
                items.append(cur); 
                prev_ind = ind if not drop else True
                drop = ""
            else:
                cur[2] = cur[2].rstrip() + "\n" + text.strip()
                prev_ind = ind

vocab = Counter(w.lower() for it in items for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", it[2]))
def dehy(m):
    a, b = m.group(1), m.group(2)
    j, h = (a + b).lower(), (a + "-" + b).lower()
    return a + "-" + b if vocab[h] > vocab[j] else a + b
def clean(t):
    t = re.sub(r"([A-Za-z]+)-\n([a-z]+)", dehy, t)
    t = re.sub(r"([-\u2013\u2014/])\n", r"\1", t).replace("\n", " ")
    t = re.sub(r"([a-z]{2}[.?!])([A-Z][a-z])", r"\1 \2", t)
    return re.sub(r"\s+", " ", t).strip()

ABB = r"(?:\b(?:e\.g|i\.e|et al|pp?|vs|Dr|Mr|Mrs|Ms|St|cf|etc|Eds?|Vol|No|Figs?|ch|[A-Z])\.)$"
def sents(t):
    parts = re.split(r"(?<=[.?!])([\"\u201d\u2019)\]]*)\s+(?=[\"\u201c\u2018(\[]?[A-Z0-9])", t)
    res = []; i = 0
    while i < len(parts):
        s = parts[i] + (parts[i + 1] if i + 1 < len(parts) else ""); i += 2
        if res and (re.search(ABB, res[-1]) or re.fullmatch(r"\d\.", res[-1]) or re.search(r"\. \.$|\. \. \.$", res[-1])): res[-1] += " " + s
        else: res.append(s)
    return [s.strip() for s in res if s.strip()]

chapters = [{"title": re.sub(r"^Chapter \d+:\s*", "", t).strip()} for t, _ in chap_pages]
sections = []; cur = None; skip = False; part = None
for ci, k, t, pno in items:
    if k in ("h1", "h2"):
        t = clean(t)
        if t.isupper(): t = t.capitalize()
        if k == "h1" or not skip: skip = t.lower().startswith("suggested reading")
        if k == "h1": part = None if skip else t
        cur = None if skip else {"c": ci, "t": t, "in": part if k == "h2" else "", "page": pno, "ps": []}
        if cur: sections.append(cur)
        continue
    if cur is None or cur["c"] != ci:
        if skip and sections and sections[-1]["c"] == ci: continue
        skip = False
        cur = {"c": ci, "t": "Opening", "in": "", "page": pno, "ps": []}; sections.append(cur)
    if k == "fig": cur["ps"].append({"k": "fig", "pg": pno}); continue
    t = clean(t)
    last = next((p for p in reversed(cur["ps"]) if p["k"] != "fig"), None)
    if last and last["k"] == k and k == "p" and not re.search(r"[.?!:\u201d\")]$", last["raw"]): last["raw"] += " " + t
    else: cur["ps"].append({"k": k, "raw": t, "pg": pno})

# fold tiny lead-in sections into the section that follows them
wc0 = lambda s: sum(len(p.get("raw", "").split()) for p in s["ps"])
folded = []
for s in sections:
    if folded and folded[-1]["c"] == s["c"] and 0 < wc0(folded[-1]) < 80 and folded[-1]["t"] == s["in"]:
        s["ps"] = folded.pop()["ps"] + s["ps"]
    folded.append(s)
sections = folded

scenes = []
wc = lambda p: len(p.get("raw", "").split())
for s in sections:
    if not any(p["k"] != "fig" for p in s["ps"]): continue
    total = sum(map(wc, s["ps"])); n = max(1, round(total / 480)); target = total / n
    groups = [[]]; acc = 0
    for p in s["ps"]:
        if len(groups) < n and acc >= target * len(groups) - 40 and groups[-1]: groups.append([])
        groups[-1].append(p); acc += wc(p)
    groups = [g for g in groups if any(p["k"] != "fig" for p in g)]
    for i, g in enumerate(groups):
        scenes.append({"c": s["c"], "t": s["t"], "in": s["in"], "i": i + 1, "n": len(groups), "pg": next(p["pg"] for p in g),
            "ps": [{"k": "fig", "pg": p["pg"]} if p["k"] == "fig" else {"k": p["k"], "s": sents(p["raw"])} for p in g]})
json.dump({"chapters": chapters, "scenes": scenes}, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(chapters), "chapters", len(scenes), "scenes", sum(len(x.split()) for s in scenes for p in s["ps"] for x in p.get("s", [])), "words")
