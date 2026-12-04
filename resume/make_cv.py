#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the full academic-style CV (everything, multi-page) from content.py."""

import os

import content as C
from pdfkit_common import Builder, build_pdf

HERE = os.path.dirname(os.path.abspath(__file__))

PROFILE = (
    "Final-year Computer Science student at the University of Ghana (CGPA 3.4, GETFund "
    "scholar) working across applied machine learning, LLM systems and backend "
    "engineering. Research focuses on fairness and low-resource settings: a sole-author "
    "preprint on crisis-driven bias in content-moderation classifiers, LoRA fine-tuning "
    "of MedGemma 4B for skin disease on dark skin tones (~91% accuracy), and open-source "
    "NLP resources for Twi. Engineering work includes 6 production backend features for "
    "100+ users at Scholafrik, RAG pipelines and AWS deployment for Ferlance, and Visorr, "
    "a social music app built and launched solo. Best Overall Student, FutureCode Project "
    "Cohort 2 (DataBloom Africa). Claude Campus Ambassador and lead of a 600+ member "
    "Claude Builder Club chapter."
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
    path = os.path.join(HERE, "Benedict_Acheampong_CV.pdf")
    pages = build_pdf(path, story(), f"{C.NAME} - Curriculum Vitae", margins_mm=16)
    print(f"built Benedict_Acheampong_CV.pdf ({pages} pages)")
