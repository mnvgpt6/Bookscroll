# Book Reels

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
