#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the full academic-style CV (everything, multi-page) from content.py."""

import os

import content as C
from pdfkit_common import Builder, build_pdf

HERE = os.path.dirname(os.path.abspath(__file__))

PROFILE = (
    "Final-year Computer Science student at the University of Ghana working across applied "
    "machine learning, LLM systems and backend engineering. Research focuses on fairness "
    "and low-resource settings, including a sole-author preprint on crisis-driven bias in "
    "content-moderation classifiers, fine-tuning vision-language models for skin disease on "
    "dark skin tones, and open-source NLP resources for Twi. Engineering experience includes "
    "a remote backend internship, leading the engineering of Ferlance (an AI "
    "business-intelligence product deployed on AWS) and building Visorr solo. Active in "
    "campus AI education as a Claude Campus Ambassador and Claude Builder Club lead."
)


def story():
    b = Builder(9.8)
    s = []
    s += b.header("Curriculum Vitae", extra_links=True)
    s += b.section("Profile")
    s.append(b.P(PROFILE, "body"))

    s += b.section("Education &amp; Training")
    s += b.education()

    s += b.section("Honours &amp; Awards")
    s += b.awards()

    s += b.section("Technical Skills")
    s += b.skills(["languages", "ml", "llm", "backend", "data", "frontend", "devops",
                   "research"])

    s += b.section("Research &amp; Publications")
    s += b.publications(include_research_projects=True)

    s += b.section("Professional Experience")
    s += b.experience()

    s += b.section("Projects")
    s += [b.project(k) for k in C.CV_PROJECTS]

    s += b.section("Leadership &amp; Community")
    s += b.leadership()

    s += b.section("Languages")
    s.append(b.P(C.SPOKEN, "body"))
    return s


if __name__ == "__main__":
    path = os.path.join(HERE, f"{C.FILE_PREFIX}_CV.pdf")
    pages = build_pdf(path, story(), f"{C.NAME} - Curriculum Vitae", margins_mm=16)
    print(f"built {C.FILE_PREFIX}_CV.pdf ({pages} pages)")
