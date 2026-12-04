#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build one-page, ATS-friendly resumes, one per target role.

    python3 make_resume.py              # all roles
    python3 make_resume.py backend_fullstack ml_ai_engineer

Content lives in content.py; roles are defined in content.ROLES.
Each resume is shrunk (font size) until it fits on exactly one page.
"""

import os
import sys

import content as C
from pdfkit_common import Builder, build_pdf

HERE = os.path.dirname(os.path.abspath(__file__))


def story_for(role, base):
    r = C.ROLES[role]
    b = Builder(base)
    s = []
    s += b.header(r["headline"])
    s += b.section("Summary")
    s.append(b.P(r["summary"], "body"))

    s += b.section("Education")
    s += b.education(C.EDUCATION_SHORT)

    research = []
    if r["show_research"]:
        research += b.section("Research &amp; Publications")
        research += b.publications()

    if r["research_first"]:
        s += research

    s += b.section("Experience")
    s += b.experience(short=True)

    s += b.section("Projects")
    main, more = r["projects"][:3], r["projects"][3:]
    s += [b.project(k, None if i < 2 else 1) for i, k in enumerate(main)]
    if more:
        names = []
        for k in more:
            p = C.PROJECTS[k]
            name = p["title"].split(" &ndash; ")[0]
            names.append(f"{name} ({p['stack'].split(', ')[0]})")
        s.append(b.P("<b>More projects:</b> " + "; ".join(names)
                     + " &ndash; details at benedictamoako.vercel.app", "entry"))

    if not r["research_first"]:
        s += research

    s += b.section("Skills")
    s += b.skills(r["skills"])

    s += b.section("Leadership &amp; Community")
    s += b.leadership(compact=True)
    return s


def build(role):
    r = C.ROLES[role]
    path = os.path.join(HERE, r["file"])
    title = f"{C.NAME} - Resume - {r['headline'].replace('&middot;', '-').replace('&amp;', '&')}"
    base = 9.6
    while base >= 8.8:
        pages = build_pdf(path, story_for(role, base), title)
        if pages == 1:
            print(f"built {r['file']} (1 page, {base:.1f}pt)")
            return path
        base -= 0.1
    raise SystemExit(f"ERROR: {r['file']} does not fit on one page; trim content.")


if __name__ == "__main__":
    for role in (sys.argv[1:] or list(C.ROLES)):
        build(role)
