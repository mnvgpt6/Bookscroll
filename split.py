"""Turn any book PDF into scenes, using fixed rules and no AI.
It works out the body text style, headings, columns and running headers from the PDF itself.
Text it cannot place in a card (figures, tables, boxes, footnotes) is flagged so the page is shown as a picture.
"""
import difflib, json, pathlib, re, unicodedata
from collections import Counter, defaultdict
from statistics import median
import pymupdf

pymupdf.TOOLS.mupdf_display_errors(False)
CAP = re.compile(r"^(figures?|figs?\.?|tables?|box|exhibit|chart|plate|photo|diagram|activity)\s*[\dIVXl]+([.\-–:]\d+)*\b", re.I)
SKIP = re.compile(r"^(\W|\d)*(references?( and .*)?|bibliography|(suggested|further|recommended|additional|selected|annotated) (readings?|references|resources|bibliography)\b.*|works cited|literature cited|(end)?notes|index|web ?sites?( .*)?|weblinks|photo credits|credits)\W*$", re.I)
LIST = re.compile(r"^\s*(\(?\d{1,2}[.)]|[•■▪●◆✓–]|\(?[a-h][.)])\s*\S")
REF = re.compile(r"^[A-Z][\w’'\-]+,? (&? ?[A-Z]\. ?-?)+.{0,260}?\(?(19|20)\d\d|^[A-Z][\w’'\-]+, [A-Z][a-z]+.{0,120}(19|20)\d\d\.|^\d{1,3}\.? [A-Z][\w’'\-]+,? [A-Z]\..{0,260}(19|20)\d\d")
BOLD = re.compile(r"bold|black|heavy|demi|semib|extrab|(frutiger|univers|caecilia|helvetica|avenir)\D*-?(65|75|85)", re.I)
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "\u00a0": " ", "\u2002": " ", "\u2003": " ", "\u2009": " ", "\u200b": "", "\ufeff": "", "\u00ad": "-"}


class Line:
    __slots__ = ("x0", "x1", "y", "top", "size", "font", "bold", "ital", "text", "kind", "pg", "mix", "blk")
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)


def fix(t):
    t = re.sub(r"[\uf06c\uf0b7\uf0a7\uf076\uf0d8]", "•", t)
    for a, b in LIG.items():
        if a in t: t = t.replace(a, b)
    return t


def read_pdf(doc, pages):
    out = {}
    for p in pages:
        L = []; page = doc[p - 1]
        flags = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES
        for bn, b in enumerate(page.get_text("dict", flags=flags)["blocks"]):
            for l in b.get("lines", []):
                if abs(l["dir"][1]) > .1: continue
                sp = [s for s in l["spans"] if s["text"].strip()]
                if len(sp) > 1: sp = [s for s in sp if not (s["flags"] & 1 and re.fullmatch(r"[\d,\s–-]+", s["text"]))]   # footnote numbers
                if not sp: continue
                c = Counter(); bo = it = n = 0
                for s in sp:
                    k = len(s["text"].strip()); f = re.sub(r"-\d+-\d+$", "", s["font"].split("+")[-1]); n += k
                    c[(f, round(s["size"], 1))] += k
                    if s["flags"] & 16 or BOLD.search(f): bo += k
                    if s["flags"] & 2 or re.search(r"ital|obli", f, re.I): it += k
                (f, z), _ = c.most_common(1)[0]
                L.append(Line(x0=sp[0]["bbox"][0], x1=sp[-1]["bbox"][2], y=sp[0]["origin"][1], top=l["bbox"][1], size=z, font=f, bold=bo > .8 * n, ital=it > .8 * n,
                              text=fix("".join(s["text"] for s in l["spans"] if s in sp or not s["text"].strip())), kind="", pg=p, mix={a for a, _ in c}, blk=bn))
        out[p] = (join_rows(L), page.rect.width, page.rect.height)
    return out


def read_ocr(folder, doc, pages, spread=False):
    out = {}; k = 72 / 170
    for p in pages:
        f = pathlib.Path(folder) / f"{p:04}.txt"; L = []
        for row in f.read_text(encoding="utf-8-sig").splitlines() if f.exists() else []:
            a = row.split("\t")
            if len(a) != 5: continue
            x0, y0, x1, y1 = (float(v.replace(",", "")) * k for v in a[:4]); t = a[4].strip()
            if len(re.sub(r"\W", "", t)) < 1: continue
            up = bool(re.search(r"[A-Zbdfhklt0-9]", t)); dn = bool(re.search(r"[gjpqy,;()]", t))
            h = (y1 - y0) / (.70 + .02 * up + .22 * dn + (0 if up else -.2)) if y1 > y0 else 1
            L.append(Line(x0=x0, x1=x1, y=y1 - (.22 * h if dn else 0), top=y0, size=round(h, 1), font="ocr", bold=False, ital=False, text=t, kind="", pg=p, mix={"ocr"}, blk=0))
        out[p] = (join_rows(L, .5), doc[p - 1].rect.width, doc[p - 1].rect.height)
    return out


def join_rows(L, gap=.95):
    """PDFs often store one printed line as several pieces; put them back together."""
    L.sort(key=lambda l: (round(l.y), l.x0)); out = []
    for l in L:
        for m in reversed(out[-8:]):
            if abs(m.y - l.y) < .3 * max(m.size, l.size) and -2 < l.x0 - m.x1 < (gap if m.blk == l.blk else .4) * max(m.size, l.size) and max(m.size, l.size) < 1.9 * min(m.size, l.size):
                sep = "" if l.x0 - m.x1 < .12 * l.size or m.text.endswith(" ") or l.text.startswith(" ") else " "
                if len(l.text) > len(m.text): m.font, m.size = l.font, l.size
                m.text += sep + l.text; m.x1 = l.x1; m.bold &= l.bold; m.ital &= l.ital; m.mix |= l.mix; break
        else: out.append(l)
    return out


def order(L, depth=0):
    """Reading order: find a gutter, read the left column then the right; lines that cross it split the page into bands."""
    L = sorted(L, key=lambda l: (l.y, l.x0))
    if len(L) < 8 or depth > 2: return L
    best = None; lo, hi = min(l.x0 for l in L), max(l.x1 for l in L)
    for x in sorted({round(l.x0) for l in L}):
        if not lo + .15 * (hi - lo) < x < hi - .12 * (hi - lo): continue
        v = a = b = 0   # count rows that sit side by side, band by band
        for l in L + [None]:
            if l is None or l.x1 > x + 1 and l.x0 < x - 1.5: v += min(a, b) if min(a, b) >= 3 else 0; a = b = 0
            elif l.x1 <= x + 1: a += 1
            else: b += 1
        if v >= 3 and (best is None or v > best[0]): best = (v, x)
    if not best: return L
    x = best[1]; out = []; band = []
    def flush():
        a = [l for l in band if l.x1 <= x + 1]; b = [l for l in band if l.x1 > x + 1]
        out.extend(order(a, depth + 1)); out.extend(order(b, depth + 1)); band.clear()
    for l in L:
        if l.x1 > x + 1 and l.x0 < x - 1.5: flush(); out.append(l)
        else: band.append(l)
    flush(); return out


def split_book(pdf, chapters, end, ocr=None, body=None, tol=None, loose=False, pic_min=220, spaced=False, apos=False, drop=None, spread=False):
    """chapters: [(title, first page)], end: page after the last one. Returns scenes and pages to show as pictures."""
    doc = pymupdf.open(pdf); first = int(chapters[0][1])
    pages = range(first, min(end, len(doc) + 1))
    raw = read_ocr(ocr, doc, pages) if ocr else read_pdf(doc, pages)

    if drop:   # decorative fonts, such as margin tabs
        for L, *_ in raw.values(): L[:] = [l for l in L if not re.search(drop, l.font)]

    # body style
    st = Counter()
    for L, *_ in raw.values():
        for l in L: st[(l.font, l.size)] += len(l.text)
    bysize = Counter()
    for (f, z), n in st.items(): bysize[z] += n
    if body: B = body
    else: B = max(bysize, key=lambda z: sum(n for y, n in bysize.items() if abs(y - z) <= .04 * z))
    total = sum(bysize.values())
    if tol is None:
        near = sum(n for y, n in bysize.items() if abs(y - B) <= .02 * B); wide = sum(n for y, n in bysize.items() if abs(y - B) <= .13 * B)
        tol = .28 if ocr else .13 if wide > 1.6 * near else .04
    fc = Counter()
    for (f, z), n in st.items():
        if abs(z - B) <= tol * B and not BOLD.search(f): fc[f] += n
    main = fc.most_common(1)[0][0]; fam = re.sub(r"[-,_ ].*|\d.*", "", main)[:7].lower()
    bf = {f for f, n in fc.items() if n > .12 * fc[main] or f.lower().startswith(fam)}
    for L, *_ in raw.values():
        for l in L:
            if l.font == main and abs(l.size - B) <= tol * B: bf |= {f for f in l.mix if fc[f] > .004 * fc[main] and not BOLD.search(f)} if len(l.mix) > 1 else set()

    # running headers and footers: the outer rows of a page that repeat, or carry the page number
    norm = lambda t: re.sub(r"[^a-z#]", "", re.sub(r"\d+", "#", t.lower()))
    rep = Counter(); edge = {}
    for p, (L, W, H) in raw.items():
        if not L: continue
        ys = sorted({round(l.y) for l in L}); E = [l for l in L if l.y <= ys[min(1, len(ys) - 1)] + 2 and l.y < .16 * H or l.y >= ys[max(-2, -len(ys))] - 2 and l.y > .88 * H]
        edge[p] = E
        for t in {norm(l.text) for l in E}: rep[t] += 1
    common = [t for t, n in rep.items() if n >= 3 and len(t) > 8]; seen = {}
    def likehead(n):   # scans misread the running header a little differently each time
        if n not in seen: seen[n] = len(n) > 8 and any(abs(len(c) - len(n)) < 8 and difflib.SequenceMatcher(None, c, n).ratio() > .78 for c in common)
        return seen[n]
    for p, (L, W, H) in raw.items():
        if ocr and L:
            y0 = min(l.y for l in L); y1 = max(l.y for l in L)
            for l in L:
                t = l.text.strip(); n = norm(t)
                if (l.y < y0 + 6 or l.y > y1 - 6) and len(t) < 90 and (likehead(n) or re.search(r"^[\dIOl]{1,3}\s+[A-Z]|[a-zA-Z]\s+\d{1,3}$", t)): l.kind = "run"
        for l in edge.get(p, []):
            t = l.text.strip(); n = norm(t)
            if rep[n] >= 3 and len(n) < 90 or re.fullmatch(r"[\divxlc\s|.\-–•]+", t, re.I) or len(t) < 90 and re.search(r"^\d{1,3}\s+\D|\D\s+\d{1,3}$", t) and (l.y < .1 * H or l.y > .93 * H): l.kind = "run"
            elif len(t) < 90 and l.y < .1 * H and abs(l.size - B) > tol * B and l.size < 1.3 * B and (l.size < .97 * B or t.isupper()): l.kind = "run"
            elif len(t) < 90 and l.y < .1 * H and ocr and not re.search(r"[.?!]$", t):
                nxt = min((m.y for m in L if m.y > l.y + 3), default=l.y)
                if nxt - l.y > 1.9 * B: l.kind = "run"

    # leading, used to spot paragraph gaps
    gaps = Counter()
    for L, *_ in raw.values():
        q = [l for l in L if l.font in bf and abs(l.size - B) <= tol * B]; q.sort(key=lambda l: (round(l.x0 / 20), l.y))
        for a, b in zip(q, q[1:]):
            if 0 < b.y - a.y < 2.5 * B: gaps[round(b.y - a.y, 1)] += 1
    lead = max(gaps, key=lambda g: sum(n for h, n in gaps.items() if abs(h - g) < .5)) if gaps else 1.2 * B

    items = []; pics = defaultdict(int); stats = Counter()
    starts = [p for _, p in chapters]
    for p, (L, W, H) in raw.items():
        ci = max((i for i, s in enumerate(starts) if s <= p), default=0)
        L = [l for l in L if l.kind != "run"]
        drops = [l for l in L if l.size > 1.9 * B and 1 <= len(l.text.strip()) <= 2 and l.text.strip()[0].isalpha()] if not ocr else []
        for l in L:
            t = l.text.strip(); w = len(t.split()); ok = len(re.findall(r"[A-Za-z]", t)) >= .55 * len(t.replace(" ", ""))
            isb = abs(l.size - B) <= tol * B and (l.font in bf or l.ital or bool(l.mix & bf) or not l.bold and l.font[:5] == main[:5])
            if l.kind == "run": continue
            if l in drops: l.kind = "drop"
            elif ocr and re.match(r".{0,3}(figure|table)\W{0,2}\d", t, re.I) and w < 12: l.kind = "cap"
            elif re.search(r"(?i)page (is |has been )?(intentionally|purposely) left blank", t): l.kind = "run"
            elif SKIP.match(t) and w <= 5 and l.size >= .8 * B and re.match(r"[A-Z\d]", t): l.kind = "head"
            elif CAP.match(t) and (not isb or l.bold or len(l.mix) > 1 or ocr and re.match(r"(?i)(fig|table|box)\S*\s*[\d.\-]+", t) and not re.search(r"^\S+ [\d.\-]+ (shows|is|are|gives|presents|illustrates|depicts|summar|provides|lists|contains)", t)): l.kind = "cap"
            elif ok and w <= 14 and len(t) > 2 and len(t) < 110 and re.search(r"[A-Za-z]{3}", t) and (l.size > 1.09 * B + (.28 * B if ocr else 0) or l.bold and l.size > .93 * B or t.isupper() and w > 1 and l.size > .8 * B) and not re.search(r"[,;]$", t) and (l.size > 1.09 * B or not re.match(r"[a-z]", t)): l.kind = "head"
            elif isb and not l.bold: l.kind = "body"
            elif l.bold and abs(l.size - B) <= tol * B: l.kind = "body"
            elif .8 * B <= l.size < B and l.font[:5].lower() == main[:5].lower() and not ocr: l.kind = "small"
            else: l.kind = "other"
        if not ocr:   # opening passages set a little larger than the body are text, not headings
            q = sorted((l for l in L if l.kind in ("head", "other") and 1.03 * B < l.size < 1.75 * B and not l.bold and not CAP.match(l.text)), key=lambda l: (l.font, l.size, round(l.x0 / (8 * B)), l.y)); run = []
            for l in q + [None]:
                if l and run and l.font == run[-1].font and abs(l.size - run[-1].size) < .3 and 0 < l.y - run[-1].y < 2 * l.size and abs(l.x0 - run[-1].x0) < 6 * B: run.append(l); continue
                if len(run) >= 4 and sum(bool(re.match(r"\W*[a-z]", m.text)) for m in run) >= .4 * len(run) and sum(len(m.text.split()) for m in run) > 4.5 * len(run):
                    for m in run: m.kind = "body"
                run = [l] if l else []
        if ocr or loose:   # scans carry no bold; a short line standing alone above text is a heading
            for l in L:
                t = l.text.strip()
                if l.kind == "body" and len(t.split()) <= 9 and re.match(r"[A-Z\d]", t) and not re.search(r"[.,;:\-]$", t):
                    up = max((m.y for m in L if m is not l and m.y < l.y - 2 and m.x0 < l.x1 and m.x1 > l.x0), default=None); dn = min((m.y for m in L if m.y > l.y + 2 and m.x0 < l.x1 + 90 and m.x1 > l.x0), default=None)
                    caps = sum(x[0].isupper() or len(x) < 5 for x in t.split()) >= .8 * len(t.split())
                    if (up is None or l.y - up > 1.45 * lead) and dn and dn - l.y < 3 * lead and caps and l.x1 - l.x0 < .75 * W: l.kind = "head"
        if ocr:
            for l in L:
                if l.kind == "head" and (re.search(r"[)=\]]", l.text) and "(" not in l.text or any(0 < m.y - l.y < 1.35 * lead and m.x0 < l.x1 and m.x1 > l.x0 and re.match(r"[a-z]", m.text) and len(m.text.split()) > 4 for m in L)): l.kind = "body"
        keep = order([l for l in L if l.kind in ("body", "small", "head", "cap", "drop")])
        if spread: keep = order([l for l in keep if l.x0 <= W / 2 - 6]) + order([l for l in keep if l.x0 > W / 2 - 6])   # left page first, then the right
        pend = ""; cap = False; seq = []
        for i, l in enumerate(keep):
            nx = keep[i + 1:i + 6]
            if l.kind == "drop": continue
            if l.kind == "cap": cap = True; capl = l; pics[p] += 400; seq.append(("fig", l)); continue
            if l.kind == "head" and l.size <= 1.09 * B and seq and seq[-1][0] == "p" and 0 < l.y - seq[-1][1].y < 1.3 * lead and not re.search(r"[.?!:]\W*$", seq[-1][1].text) and nx and nx[0].kind == "body" and re.match(r"\s*[a-z]", nx[0].text): l.kind = "body"   # bold words inside a sentence
            if l.kind == "head":
                foll = next((m for m in nx if m.kind != "head"), None)
                if SKIP.match(l.text.strip()): cap = False; seq.append(("head", l)); continue
                if foll is not None and foll.kind != "body" and not l.size > 1.3 * B or cap and l.size <= 1.09 * B: stats["other"] += len(l.text); pics[p] += len(l.text); continue
                cap = False; seq.append(("head", l)); continue
            if l.kind == "small":
                if cap or not any(m.kind in ("body", "head") and m.y > l.y and m.x0 < l.x1 and m.x1 > l.x0 for m in keep[i + 1:]): stats["other"] += len(l.text); pics[p] += len(l.text); continue
                seq.append(("quote", l)); continue
            if cap and 0 < l.y - capl.y < 1.3 * lead and abs(l.x0 - capl.x0) < 6 * B and abs(l.size - capl.size) < .3: capl = l; continue   # the caption runs on
            cap = False; seq.append(("p", l))
        for l in L:
            if l.kind == "other": stats["other"] += len(l.text); pics[p] += len(l.text) if len(l.text) > 12 else 3
        # columns' left and right edges, for indents
        edges = defaultdict(list)
        for k, l in seq:
            if k in ("p", "quote"): edges[(k, round(l.x0 / (4 * B)))].append(l)
        prev = None; figdone = False
        for j, (k, l) in enumerate(seq):
            t = l.text
            if spread: ci = max((i for i, s in enumerate(starts) if s <= p + (.5 if l.x0 > W / 2 - 6 else 0)), default=0)   # two printed pages on one sheet
            if k == "fig":
                if not figdone: items.append([ci, "fig", "", p, 0]); figdone = True
                prev = None if prev is None else prev; continue
            if k == "head":
                if prev and prev[0] == "head" and 0 < l.y - prev[1].y < 1.5 * max(l.size, prev[1].size) * 1.15 and abs(l.size - prev[1].size) < .6 + (3 if ocr else 0): items[-1][2] += "\n" + t
                else: items.append([ci, "head", t, p, l.size + (.5 if l.bold else 0)])
                prev = (k, l); continue
            for d in drops:
                if d.kind == "drop" and d.x1 <= l.x0 + 2 and d.top - 4 <= l.y <= d.y + 3 and l.x0 - d.x1 < 3 * B: t = d.text.strip() + t.lstrip(); d.kind = "used"; prev = None; break
            near = [m for q in (-1, 0, 1) for m in edges.get((k, round(l.x0 / (4 * B)) + q), [])]
            xs = [m.x0 for m in near if abs(m.y - l.y) < 12 * lead]; left = min(xs) if xs else l.x0; right = max((m.x1 for m in near), default=l.x1)
            ind = l.x0 - left
            new = prev is None or prev[0] != k or items[-1][1] != k
            if not new:
                q = prev[1]; dy = l.y - q.y
                pind = q.x0 - left
                if 0 < dy: new = dy > 1.45 * lead or bool(LIST.match(t)) and ind < pind + .3 * B or (.6 * B < ind and pind < .4 * B and not LIST.match(q.text)) or (q.x1 < right - .18 * (right - left) and re.search(r"[.?!:”\"]$", q.text.strip()))
                else: new = .6 * B < ind and bool(re.search(r"[.?!:”\"]$", q.text.strip()))
            if new: items.append([ci, k, t, p, l.size])
            else: items[-1][2] = items[-1][2].rstrip() + "\n" + t.strip()
            prev = (k, l)
        if pics[p] >= pic_min and not figdone: items.append([ci, "fig", "", p, 0])

    # diagram labels and table cells that share the text's font: many very short lines
    for it in items:
        if it[1] == "head" and REF.match(it[2].replace("\n", " ")): it[1] = "p"
        if it[1] == "head" and re.match(r"(?i)(courtesy|source|photo|reprinted|adapted)\b", it[2]): it[1] = "fig"; it[2] = ""
        if ocr and it[1] == "p" and len(it[2].split()) <= 7 and not re.search(r"[.?!:;”\"’')]\s*$", it[2]) and not LIST.match(it[2]): stats["other"] += len(it[2]); it[1] = "fig"; it[2] = ""; continue
        if it[1] in ("p", "quote"):
            ls = it[2].split("\n")
            if it[1] == "quote" and len(it[2].split()) <= 14 and not re.search(r"[.?!:”\"]\s*$", it[2]): stats["other"] += len(it[2]); it[1] = "fig"; it[2] = ""; continue
            if len(ls) >= 3 and sum(len(x.split()) for x in ls) / len(ls) < 3.4: stats["other"] += len(it[2]); it[1] = "fig"; it[2] = ""
    # reference lists without a heading
    isref = [it[1] in ("p", "quote") and bool(REF.match(it[2].replace("\n", " "))) for it in items]; kill = set()
    for i in range(len(items)):
        if sum(isref[max(0, i - 3):i + 4]) >= 4 and items[i][1] in ("p", "quote"): kill.add(i)
    items = [it for i, it in enumerate(items) if i not in kill]

    # words, hyphens, sentences
    vocab = Counter(w.lower() for it in items for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", it[2]))
    def dehy(m):
        a, b = m.group(1), m.group(2); j, h = (a + b).lower(), (a + "-" + b).lower()
        return a + "-" + b if vocab[h] > vocab[j] else a + b
    words = set(vocab)
    def lig(m):   # "confi rmation", "diffi cult": the PDF broke the word after a joined letter pair
        a, b = m.group(1), m.group(2); j = (a + b).lower()
        return a + b if not a.lower().endswith("ff") or j in words else m.group(0)
    forms = defaultdict(Counter)   # how each word is normally written mid-sentence, to undo ALL CAPS headings
    for it in items:
        if it[1] == "p":
            for w in re.findall(r"(?<=[a-z,] )[A-Za-z][A-Za-z’']+", it[2]): forms[w.lower()][w] += 1
    def clean(t):
        t = re.sub(r"\bTh (?=[a-z]{2})", "Th", t)   # another broken letter pair
        if spaced: t = re.sub(r"(\w) - (?=\w)", r"\1-", t)
        if apos: t = re.sub(r"(?<=[a-z]n) t (?=[a-z])", "’t ", re.sub(r"(?<=[A-Za-z]) s (?=[A-Za-z])", "’s ", t))   # this PDF lost its apostrophes
        t = re.sub(r"\b([A-Za-z]*f(?:i|l|f|fi|fl)) ([a-z]+)", lig, t) if re.search(r"f[ilf] [a-z]", t) else t
        t = re.sub(r"([A-Za-z]+)[-\u2010]\s*\n\s*([a-z]+)", dehy, t)
        t = re.sub(r"([-\u2013\u2014/])\n", r"\1", t).replace("\n", " ")
        t = "".join(c for c in t if c == " " or unicodedata.category(c)[0] != "C" and unicodedata.category(c) != "Co")
        t = re.sub(r"([a-z]{2}[.?!])([A-Z][a-z])", r"\1 \2", t)
        t = re.sub(r"(^|\s)[l■](?= [A-Z])", r"\1•", t)
        t = re.sub(r"\s+([,.;:?!)\]])(?=\s|$)", r"\1", t)
        return re.sub(r"\s+", " ", t).strip()
    def title(t):
        t = clean(t).strip(" .:■•–-")
        if spaced: t = re.sub(r"(?<![A-Za-z])(?!a )([a-z]) (?=[a-z]{2})", r"\1", t)   # small capitals split from their word
        letters = re.sub(r"[^A-Za-z]", "", t)
        if letters and sum(c.isupper() for c in letters) > .75 * len(letters) and len(letters) > 4:
            t = " ".join(forms[w.lower().strip(",:;()“”")].most_common(1)[0][0].join(re.split(re.escape(w.lower().strip(",:;()“”")), w.lower(), maxsplit=1)) if forms.get(w.lower().strip(",:;()“”")) else w.lower() for w in t.split())
            t = t[:1].upper() + t[1:]
        return t[:140]

    ABB = r"(?:\b(?:e\.g|i\.e|et al|pp?|vs|Dr|Mr|Mrs|Ms|St|cf|etc|Eds?|Vol|No|Figs?|ch|Prof|[A-Z])\.)$"
    def sents(t):
        parts = re.split(r"(?<=[.?!])([\"\u201d\u2019)\]]*)\s+(?=[\"\u201c\u2018(\[]?[A-Z0-9])", t); res = []; i = 0
        while i < len(parts):
            s = parts[i] + (parts[i + 1] if i + 1 < len(parts) else ""); i += 2
            if res and (re.search(ABB, res[-1]) or re.fullmatch(r"\(?\w{1,2}[.)]", res[-1])): res[-1] += " " + s
            else: res.append(s)
        out = []
        for s in (x.strip() for x in res):   # one endless sentence (often a list) still has to fit on cards
            w = s.split()
            while len(w) > 90:
                cut = next((k for k in range(70, 35, -1) if re.search(r"[;:,]$", w[k - 1])), 60); out.append(" ".join(w[:cut])); w = w[cut:]
            if w: out.append(" ".join(w))
        return out

    # sections
    secs = []; cur = None; skip = 0; key = lambda t: re.sub(r"[^a-z]", "", t.lower())
    for ci, k, t, p, z in items:
        if cur is not None and cur["c"] != ci or cur is None and (not skip or skip[0] != ci):
            cur = None; skip = 0
        if k == "head" and (len(t.split()) > 22 or re.match(r"[a-z]{3}", t)): k = "p"   # a passage set in large type, not a heading
        if k == "head":
            t = title(t)
            if not re.search(r"[A-Za-z]{3}", t): continue
            if SKIP.match(t): skip = (ci, z); cur = None; continue
            if skip and skip[0] == ci and z < skip[1] - .3: continue
            skip = 0; ck = key(chapters[ci][0])
            if (not any(s["c"] == ci and s["w"] for s in secs)) and key(t) and (key(t) in ck or ck in key(t) or ocr and difflib.SequenceMatcher(None, key(t), ck).ratio() > .8 or re.match(r"(?i)(chapter|part|unit)\b", t)): continue
            if not any(s["c"] == ci and s["w"] for s in secs) and re.search(r"\b[A-Z]\. ", t + " ") and all(w[0].isupper() or w in ("and", "&", "de", "van", "von") for w in t.split()): continue   # author line
            cur = {"c": ci, "t": t, "ps": [], "w": 0}; secs.append(cur); continue
        if skip and skip[0] == ci: continue
        if cur is None: cur = {"c": ci, "t": "Opening", "ps": [], "w": 0}; secs.append(cur)
        if k == "fig": cur["ps"].append({"k": "fig", "pg": p}); continue
        t = clean(t); n = len(t.split())
        if len(re.findall(r"[A-Za-z]", t)) < .5 * len(t.replace(" ", "")) or n < 4 and not re.search(r"[a-z]{3}", t): stats["junk"] += len(t); continue
        last = next((q for q in reversed(cur["ps"]) if q["k"] != "fig"), None)
        if k == "p" and re.match(r"[a-z]", t) and not LIST.match(t):   # a heading, quotation, box or picture interrupted the sentence
            back = cur["ps"][-7:] if cur["w"] else []
            if len(back) < 7 and len(secs) > 1 and secs[-2]["c"] == ci: back = secs[-2]["ps"][-6:] + back
            open_ = next((q for q in reversed(back) if q["k"] == "p" and not re.search(r"[.?!:;\u201d\")\]]$", q["raw"])), None)
            if open_: open_["raw"] = clean(open_["raw"] + "\n" + t); cur["w"] += n if any(q is open_ for q in cur["ps"]) else 0; continue
            if not cur["w"] and len(cur["t"].split()) > 3 and re.search(r"(^|\s)[a-z][\w-]*,?$", cur["t"]) and len(secs) > 0:   # the "heading" was the first line of this sentence
                t = cur["t"] + " " + t; n = len(t.split()); cur["t"] = "Opening"
        if last and last["k"] == k and not LIST.match(t) and (not re.search(r"[.?!:;\u201d\")\]]$", last["raw"]) or re.match(r"[a-z]", t)):
            j = last["raw"] + "\n" + t; last["raw"] = clean(j)
        else: cur["ps"].append({"k": k, "raw": t, "pg": p})
        cur["w"] += n

    # join very short sections so each scene has something to say; the heading stays inside as a subheading
    out = []
    for s in secs:
        if out and out[-1]["c"] == s["c"] and (out[-1]["w"] < 170 or s["w"] < 60) and out[-1]["w"] + s["w"] < 620:
            if s["t"] != "Opening" and s["w"]: out[-1]["ps"].append({"k": "h", "raw": s["t"], "pg": s["ps"][0]["pg"]})
            if out[-1]["w"] == 0 and out[-1]["t"] == "Opening": out[-1]["t"] = "Opening"
            out[-1]["ps"] += s["ps"]; out[-1]["w"] += s["w"]
        else: out.append(s)
    scenes = []
    wc = lambda q: len(q.get("raw", "").split())
    for s in out:
        if s["w"] < 12:
            figs = [q for q in s["ps"] if q["k"] == "fig"]
            if scenes and scenes[-1]["c"] == s["c"]: scenes[-1]["ps"] += figs
            continue
        # a wall of text still has to break somewhere: cut giant paragraphs at sentence ends
        ps = []
        for q in s["ps"]:
            if wc(q) > 420:
                g = []; n = 0
                for x in sents(q["raw"]):
                    g.append(x); n += len(x.split())
                    if n > 260: ps.append({**q, "raw": " ".join(g)}); g = []; n = 0
                if g: ps.append({**q, "raw": " ".join(g)})
            else: ps.append(q)
        tot = sum(map(wc, ps)); n = max(1, round(tot / 480)); target = tot / n; groups = [[]]; acc = 0
        for q in ps:
            if len(groups) < n and acc >= target * len(groups) - 40 and groups[-1] and groups[-1][-1]["k"] != "h": groups.append([])
            groups[-1].append(q); acc += wc(q)
        merged = []
        for g in groups:
            if merged and sum(map(wc, g)) < 40: merged[-1] += g
            else: merged.append(g)
        for i, g in enumerate(merged):
            seen = set(); q2 = []
            for q in g:
                if q["k"] == "fig":
                    if q["pg"] in seen: continue
                    seen.add(q["pg"]); q2.append({"k": "fig", "pg": q["pg"]})
                else: q2.append({"k": q["k"], "s": [q["raw"]] if q["k"] == "h" else sents(q["raw"])})
            scenes.append({"c": s["c"], "t": s["t"], "in": "", "i": i + 1, "n": len(merged), "pg": g[0]["pg"], "ps": q2})
    used = sorted({c["c"] for c in scenes}); remap = {c: i for i, c in enumerate(used)}
    for s in scenes: s["c"] = remap[s["c"]]
    text = " ".join(x for s in scenes for q in s["ps"] for x in q.get("s", []))
    info = {"body": f"{main} {B} tol {tol}", "words": len(text.split()), "scenes": len(scenes), "figs": len({q["pg"] for s in scenes for q in s["ps"] if q["k"] == "fig"}),
            "lost_chapters": [chapters[i][0] for i in range(len(chapters)) if i not in remap], "pagesize": len(pages), "lead": lead}
    return {"chapters": [{"title": chapters[c][0]} for c in used], "scenes": scenes}, info
