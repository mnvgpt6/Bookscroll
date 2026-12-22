"""Copy the app, without any book text, into a folder that is safe to share.
Usage: python make_public.py "<empty folder or earlier copy>"
Only the files named here are copied: never books/, ocr/ or private/, which hold the books' own words."""
import json, pathlib, shutil, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
FILES = ["art.js", "build.py", "build_library.py", "extract.py", "extras.py", "library.py", "make_public.py", "ocr.ps1", "ocr.py", "split.py", "template.html",
         "handmade/frankl.py", "handmade/frankl.art.js", "handmade/ncert12.py", "handmade/ncert12.art.js"]
for f in FILES:
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(here / f, out / f)

# The starter guide: a tiny book written for this app, so a fresh download has something to swipe
def p(*s): return {"k": "p", "s": list(s)}
def scene(c, t, h, ps, r="", q=None, art=None):
    d = {"c": c, "t": t, "i": 1, "n": 1, "h": h, "ps": ps}
    if r: d["r"] = r
    if q: d["q"] = q
    if art: d["art"] = art
    return d
S = [
    scene(0, "One card at a time", "A book, but you swipe it", [
        p("Book Reels cuts a book into short cards.", "Swipe up, or press the down arrow, and the next one appears."),
        p("Every scene opens with a line like the one you just saw.", "It gives you a reason to keep going, and then the book's own words take over."),
        p("Cards start short and grow a little as you settle in.", "You can fix the length yourself under Contents.")],
        "Books become short cards. You swipe up to go on.", art=["library", "A whole shelf, one card at a time.", 1, 1]),
    scene(0, "In the order it was written", "You can't skip to the end", [
        p("A reel feed throws you anywhere.", "This one doesn't.", "Each book is read from the first page to the last, in the order its author wrote it."),
        p("Later scenes open as you reach them.", "Close the app whenever you like: it remembers your place in every book.")],
        "Books are read in order, and your place is kept.",
        ["What happens when you come back to a book?", ["You start again", "You land on a random scene", "You carry on where you stopped"], 2, "Each book keeps its own place on this device."], ["steps", "One step after another.", 0, 2]),
    scene(0, "Small checks", "A question now and then helps it stick", [
        p("Some scenes end with a quick question.", "Get one wrong and it comes back later, once you've had time to forget it a little."),
        p("Nothing is scored or sent anywhere.", "Your answers stay in this browser.")],
        "Quick questions help you remember."),
    scene(1, "Where the books come from", "No books come in the box", [
        p("This copy holds only the guide you're reading.", "Most books are protected by copyright, so they can't be handed out with the app."),
        p("You bring your own PDFs.", "The builder turns them into cards on your computer, and nothing is uploaded.")],
        "You add your own PDFs. They stay on your computer."),
    scene(1, "Adding a book", "Three steps to your first book", [
        p("First, install Python and the PyMuPDF package."),
        p("Second, add your PDF to the list in library.py, with its title, its author and where its chapters start."),
        p("Third, run build_library.py with the folder that holds your PDFs.", "Then reload this page.", "Your book will be waiting under Explore."),
        p("The README has the exact commands.")]),
]
words = sum(len(x.split()) for s in S for q in s["ps"] for x in q["s"])
data = {"chapters": [{"title": "How it works"}, {"title": "Your own books"}], "scenes": S, "id": "guide", "title": "Start Here", "author": "A short guide to Book Reels"}
d = out / "books" / "guide"; d.mkdir(parents=True, exist_ok=True)
(d / "book.js").write_text("bookLoaded(" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ")", encoding="utf-8")
(d / "info.json").write_text(json.dumps({"id": "guide", "title": data["title"], "author": data["author"], "scenes": len(S), "chapters": 2, "words": words}), encoding="utf-8")

(out / ".gitignore").write_text("# Books you add are for your own use: keep them, and anything made from them, out of the repository\n/books/*\n!/books/guide/\n/ocr/\n/private/\n*.pdf\n__pycache__/\n", encoding="utf-8")
(out / "README.md").write_text("""# Book Reels

Read whole books by swiping, one short card at a time. It feels like scrolling reels, but each book is read in the order it was written.

## [⬇ Download the app](https://github.com/mnvgpt6/Bookscroll/archive/refs/heads/main.zip)

1. Download the zip and unzip it.
2. Open `book-reels.html` in your browser. There is nothing to install.

It works offline. Your place in each book is kept in your browser, and nothing is sent anywhere.

## What it does

- **Cards, not pages.** Books are cut into scenes, and scenes into short cards.
- **In order.** Later scenes open as you reach them, and the app remembers where you stopped.
- **Openers, recaps and quick questions**, with small animated drawings, for the books that have been worked on by hand.
- **Books and Explore.** Books shows what you're reading. Explore shows everything else.

## Books are not included

The download has one short guide in it. Most books are under copyright, so you add PDFs you own yourself. They are turned into cards on your computer and never uploaded.

### Add your own PDF

You need [Python 3](https://www.python.org/downloads/) and one package:

```
pip install pymupdf
```

1. Open `library.py` and add a line to `BOOKS`:

   ```python
   dict(id="mybook", file="My Book", title="My Book", author="Its Author", end=120,
        ch=[("Chapter one", 5), ("Chapter two", 41)]),
   ```

   `file` is how the PDF's file name starts. `ch` lists each chapter with the PDF page it starts on, and `end` is the page after the last chapter.

2. Build it, giving the folder that holds the PDF:

   ```
   python build_library.py "path/to/your/PDFs" mybook
   ```

3. Reload `book-reels.html`. The book is under Explore.

Scanned PDFs need their text recognised first. `ocr.py` does that with the recognition built into Windows.

The splitting uses fixed rules, not AI. The entries already in `library.py` are settings for particular PDFs; they do nothing unless you have the same files.

Please don't publish or share the `books` folder once you've added copyrighted books to it.
""", encoding="utf-8")
subprocess.run([sys.executable, "-B", "-c", "import build_library as b; print(b.page(), 'book on the public shelf')"], cwd=out, check=True)
extra = [str(f.relative_to(out)) for f in out.rglob("*") if f.is_file() and ".git" not in f.relative_to(out).parts and f.relative_to(out).as_posix() not in FILES + ["README.md", ".gitignore", "book-reels.html", "books/guide/book.js", "books/guide/info.json"]]
print("Files that should not be here:", extra or "none")