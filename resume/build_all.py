#!/usr/bin/env python3
"""Build every resume + the CV, check them the way an ATS would, then copy the
public versions into ../site/files/ for the portfolio download buttons.

    python3 build_all.py          (needs: pip install reportlab pypdf)
"""

import os
import re
import shutil
import sys

import content as C
import make_cv
import make_resume
from pdfkit_common import build_pdf
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_FILES = os.path.join(HERE, "..", "site", "files")

REQUIRED = [C.NAME, C.EMAIL, C.PHONE, "benedictamoako.vercel.app", "linkedin.com/in/amoakoben",
            "github.com/primeyloa", "EDUCATION", "EXPERIENCE", "SKILLS"]
FORBIDDEN = ["->", "yloa_nyame", "x.com/yloa", "Umbrella", "multiple African countries", "&amp;", "&ndash;", "�"]
DATE_RANGE = re.compile(r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{4}")


def check(path, max_pages=None):
    r = PdfReader(path)
    text = "\n".join(p.extract_text() for p in r.pages)
    flat = re.sub(r"\s+", " ", text)
    errors = []
    if max_pages and len(r.pages) > max_pages:
        errors.append(f"{len(r.pages)} pages (max {max_pages})")
    for s in REQUIRED:
        if s not in flat:
            errors.append(f"missing text: {s!r}")
    for s in FORBIDDEN:
        if s in text:
            errors.append(f"forbidden text: {s!r}")
    if not DATE_RANGE.search(text):
        errors.append("no Mon YYYY dates found")
    name = os.path.basename(path)
    print(f"{'OK  ' if not errors else 'FAIL'} {name}: {len(r.pages)} page(s), "
          f"{len(flat.split())} words" + ("".join("\n     - " + e for e in errors)))
    return not errors


def main():
    ok = True
    for role in C.ROLES:
        ok &= check(make_resume.build(role), max_pages=1)
    cv = os.path.join(HERE, f"{C.FILE_PREFIX}_CV.pdf")
    build_pdf(cv, make_cv.story(), f"{C.NAME} - Curriculum Vitae", margins_mm=16)
    ok &= check(cv)
    if not ok:
        sys.exit("Some checks failed; site files not updated.")
    os.makedirs(SITE_FILES, exist_ok=True)
    current = [C.ROLES[r]["file"] for r in C.ROLES] + [os.path.basename(cv)]
    for f in os.listdir(SITE_FILES):          # drop PDFs left over from old names
        if f.endswith(".pdf") and f not in current:
            os.remove(os.path.join(SITE_FILES, f))
            print(f"removed stale site/files/{f}")
    for f in current:
        shutil.copy(os.path.join(HERE, f), SITE_FILES)
    print(f"copied PDFs to {os.path.normpath(SITE_FILES)}")


if __name__ == "__main__":
    main()
