"""Render a scanned PDF to images and read them with Windows' built-in text recognition (nothing leaves the computer).
Usage: python ocr.py <book.pdf> <folder for the text files>"""
import pathlib, subprocess, sys
import pymupdf
pdf, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
here = pathlib.Path(__file__).resolve().parent
pymupdf.TOOLS.mupdf_display_errors(False)
d = pymupdf.open(pdf)
todo = [i for i in range(len(d)) if not (out / f"{i+1:04}.txt").exists()]
for k in range(0, len(todo), 40):
    for i in todo[k:k+40]: d[i].get_pixmap(dpi=170, colorspace=pymupdf.csGRAY).save(out / f"{i+1:04}.png")
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(here / "ocr.ps1"), str(out)], check=True)
    for i in todo[k:k+40]: (out / f"{i+1:04}.png").unlink(missing_ok=True)
print(out.name, len(list(out.glob("*.txt"))), "of", len(d), "pages")
