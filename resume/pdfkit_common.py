# -*- coding: utf-8 -*-
"""Shared ATS-safe layout helpers for the resume and CV.

ATS rules applied here:
- single column, no tables, no text boxes, no images, no icons
- standard section headings in plain text (rendered uppercase)
- every entry: "Title | Organisation, Location | Mon YYYY - Mon YYYY" on one line
- links show the readable URL as their text, so parsers still see them
- core PDF fonts (Helvetica) so text extracts cleanly
"""

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, KeepTogether,
                                PageTemplate, Paragraph, Spacer)

import content as C

ACCENT_HEX = "#1d4ed8"
ACCENT = HexColor(ACCENT_HEX)
DARK = HexColor("#111111")
GREY = HexColor("#444444")


def make_styles(base=9.0):
    lead = base * 1.22
    return {
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=base + 10,
                               leading=base + 13, textColor=DARK, spaceAfter=4),
        "headline": ParagraphStyle("headline", fontName="Helvetica", fontSize=base + 1,
                                   leading=base + 4, textColor=ACCENT),
        "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=base - 0.5,
                                  leading=lead, textColor=GREY),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=base + 1.5,
                                  leading=base + 3, textColor=ACCENT, spaceBefore=base * 0.6,
                                  spaceAfter=0),
        "entry": ParagraphStyle("entry", fontName="Helvetica", fontSize=base + 0.3,
                                leading=lead + 0.5, textColor=DARK, spaceBefore=base * 0.3),
        "sub": ParagraphStyle("sub", fontName="Helvetica-Oblique", fontSize=base - 0.5,
                              leading=lead - 0.5, textColor=GREY),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=base, leading=lead,
                               textColor=DARK),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=base, leading=lead,
                                 textColor=DARK, leftIndent=11, bulletIndent=2,
                                 spaceAfter=0.6),
    }


def link(url, text=None):
    label = text or url.replace("https://", "").replace("mailto:", "")
    return f'<a href="{url}" color="{ACCENT_HEX}">{label}</a>'


class Builder:
    def __init__(self, base=9.0):
        self.s = make_styles(base)

    def P(self, text, style):
        return Paragraph(text, self.s[style])

    def header(self, headline=None, extra_links=False):
        out = [self.P(C.NAME, "name")]
        if headline:
            out.append(self.P(headline, "headline"))
        first = [C.LOCATION, C.PHONE, link("mailto:" + C.EMAIL)]
        links = [link(C.SITE), link(C.LINKEDIN), link(C.GITHUB)]
        if extra_links:
            out.append(self.P(" | ".join(first), "contact"))
            out.append(self.P(" | ".join(links + [link(C.X), link(C.SUBSTACK)]), "contact"))
        else:
            out.append(self.P(" | ".join(first + links), "contact"))
        return out

    def section(self, title):
        return [self.P(title.upper(), "section"),
                HRFlowable(width="100%", thickness=0.7, color=ACCENT,
                           spaceBefore=1, spaceAfter=1)]

    def bullets(self, items):
        return [Paragraph(f"<bullet>&bull;</bullet>{t}", self.s["bullet"]) for t in items]

    def entry(self, title, org=None, dates=None, sub=None, items=()):
        parts = [f"<b>{title}</b>"]
        if org:
            parts.append(org)
        if dates:
            parts.append(dates)
        block = [self.P(" | ".join(parts), "entry")]
        if sub:
            block.append(self.P(sub, "sub"))
        block += self.bullets(items)
        return KeepTogether(block)

    # ---- content blocks -------------------------------------------------
    def education(self, items=None):
        out = []
        for e in items or C.EDUCATION:
            out.append(self.entry(e["title"], f'{e["org"]}, {e["where"]}', e["dates"],
                                  items=e["bullets"]))
        return out

    def experience(self, short=False):
        out = []
        for e in C.EXPERIENCE:
            if short and not e.get("in_resume", True):
                continue
            b = e.get("resume_bullets", e["bullets"]) if short else e["bullets"]
            out.append(self.entry(e["title"], f'{e["org"]}, {e["where"]}', e["dates"],
                                  items=b))
        return out

    def project(self, key, n_bullets=None):
        p = C.PROJECTS[key]
        sub = p["stack"]
        if p["link"]:
            sub += " | " + link(p["link"])
        b = p["bullets"][:n_bullets] if n_bullets else p["bullets"]
        return self.entry(p["title"], p["role"], p["dates"], sub=sub, items=b)

    def publications(self, include_research_projects=False):
        out = []
        items = list(C.PUBLICATIONS)
        if include_research_projects:
            items += C.RESEARCH_PROJECTS
        for r in items:
            sub = r["venue"]
            if r["link"]:
                sub += " | " + link(r["link"])
            out.append(self.entry(r["title"], sub=sub, items=r["bullets"]))
        return out

    def skills(self, order):
        return [Paragraph(f"<b>{C.SKILLS[k][0]}:</b> {C.SKILLS[k][1]}", self.s["bullet"])
                for k in order]

    def leadership(self, compact=False):
        out = []
        for l in C.LEADERSHIP:
            if compact:
                text = f"<b>{l['title']}</b> | {l['org']} | {l['dates']}"
                if l.get("short"):
                    text += ": " + l["short"]
                out.append(Paragraph(f"<bullet>&bull;</bullet>{text}", self.s["bullet"]))
            else:
                out.append(self.entry(l["title"], l["org"], l["dates"], items=l["bullets"]))
        return out

    def awards(self):
        return [Paragraph(f"<bullet>&bull;</bullet><b>{t}</b> | {o} | {d}", self.s["bullet"])
                for t, o, d in C.AWARDS]


def build_pdf(path, story, title, margins_mm=12):
    doc = BaseDocTemplate(path, pagesize=A4,
                          leftMargin=margins_mm * mm, rightMargin=margins_mm * mm,
                          topMargin=10 * mm, bottomMargin=10 * mm,
                          title=title, author=C.NAME,
                          subject="Resume of " + C.NAME,
                          keywords="Software Engineer, Machine Learning, AI, Backend, "
                                   "Python, TypeScript, RAG, LLM")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    doc.build(story)
    return doc.page
