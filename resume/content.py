# -*- coding: utf-8 -*-
"""Single source of truth for the resume, the role-tailored resumes and the CV.

Edit facts here once; make_resume.py and make_cv.py both read from this file.
Text is ReportLab mini-markup (use &amp; for &, <b>, <i>, &ndash; etc.).
Keep every claim verifiable: no numbers that have not been confirmed.
"""

NAME = "Amoako Benedict Acheampong"
LOCATION = "Accra, Ghana"
PHONE = "+233 50 572 2027"
EMAIL = "amoakoben40@gmail.com"
SITE = "https://benedictamoako.vercel.app"
LINKEDIN = "https://linkedin.com/in/amoakoben"
GITHUB = "https://github.com/primeyloa"
X = "https://x.com/yloa_nyame"
SUBSTACK = "https://yloa.substack.com"

# --------------------------------------------------------------------------
# EDUCATION & TRAINING
# --------------------------------------------------------------------------
EDUCATION = [
    {
        "title": "B.Sc. Computer Science",
        "org": "University of Ghana, Legon",
        "where": "Accra, Ghana",
        "dates": "Expected Sep 2027",
        "bullets": [
            "CGPA: 3.4 / 4.0 (final year). GETFund Scholarship recipient.",
            "Relevant coursework: Data Structures &amp; Algorithms, Artificial "
            "Intelligence, Machine Learning, Database Systems, Software Engineering, "
            "Operating Systems, Object-Oriented Programming, Human-Computer "
            "Interaction, Discrete Mathematics.",
        ],
    },
    {
        "title": "FutureCode Project, Cohort 2 &ndash; Full-Stack Python &amp; AI Engineering",
        "org": "DataBloom Africa",
        "where": "Accra, Ghana",
        "dates": "Jul 2026 &ndash; Nov 2026",
        "bullets": [
            "Graduated as <b>Best Overall Student</b> of the cohort; certificate of completion.",
            "Intensive programme: Python backend development, frontend fundamentals, "
            "networking for full-stack integration, RAG pipelines with vector "
            "databases, AI ethics and LLM guardrails, and a team capstone (Ferlance).",
        ],
    },
]

# Shorter education for the one-page resumes (the CV uses EDUCATION).
EDUCATION_SHORT = [
    {
        "title": "B.Sc. Computer Science",
        "org": "University of Ghana, Legon",
        "where": "Accra, Ghana",
        "dates": "Expected Sep 2027",
        "bullets": [
            "CGPA: 3.4 / 4.0 | GETFund Scholarship recipient | Coursework: Data "
            "Structures &amp; Algorithms, AI, Machine Learning, Databases, Software "
            "Engineering, Operating Systems.",
        ],
    },
    {
        "title": "FutureCode Project, Cohort 2 &ndash; Full-Stack Python &amp; AI",
        "org": "DataBloom Africa",
        "where": "Accra, Ghana",
        "dates": "Jul 2026 &ndash; Nov 2026",
        "bullets": [
            "<b>Best Overall Student</b> (certificate). Python backends, RAG with vector "
            "databases, LLM guardrails and AI ethics, team capstone (Ferlance).",
        ],
    },
]

AWARDS = [
    ("Best Overall Student, FutureCode Project Cohort 2", "DataBloom Africa", "Nov 2026"),
    ("GETFund Scholarship", "Ghana Education Trust Fund", "Current"),
]

# --------------------------------------------------------------------------
# PROFESSIONAL EXPERIENCE
# --------------------------------------------------------------------------
EXPERIENCE = [
    {
        "id": "scholafrik",
        "title": "Backend Engineer Intern",
        "org": "Scholafrik",
        "where": "Remote",
        "dates": "Apr 2026 &ndash; Sep 2026",
        "bullets": [
            "Shipped 6 production features end-to-end &ndash; authentication, community "
            "search and discovery, conversations and direct messaging &ndash; with their "
            "REST API endpoints, used by 100+ users.",
            "Built on a TypeScript, Node.js/Express and PostgreSQL stack with strict type "
            "safety; wrote and maintained automated tests and managed database queries "
            "across releases.",
            "Collaborated in a remote agile team, taking features from design review to "
            "production.",
        ],
        "tags": ["TypeScript", "Node.js", "Express", "PostgreSQL", "REST APIs", "Testing"],
        "resume_bullets": [
            "Shipped 6 production features (authentication, community search and "
            "discovery, conversations, direct messaging) with REST API endpoints in "
            "TypeScript, Node.js/Express and PostgreSQL, used by 100+ users.",
            "Wrote automated tests, managed PostgreSQL queries and took features from "
            "design review to production in a remote agile team.",
        ],
    },
    {
        "id": "disal",
        "title": "Machine Learning Research Intern",
        "org": "Data Intelligence &amp; Swarm Analytics (DISAL)",
        "where": "Accra, Ghana",
        "dates": "Sep 2025 &ndash; Dec 2025",
        "bullets": [
            "Fine-tuned Google MedGemma 4B, a vision-language model, with LoRA (Unsloth) "
            "to classify tropical skin diseases on dark (Fitzpatrick V&ndash;VI) skin "
            "tones, reaching ~91% classification accuracy.",
            "Curated and enhanced a 2,000+ image medical dataset (bulk processing, "
            "quality enhancement, filtering) under tight GPU-memory constraints.",
            "Ran systematic checkpoint evaluation and integrated the final model into a "
            "mobile application, covering the full research-to-deployment loop.",
        ],
        "tags": ["Python", "PyTorch", "LoRA", "Unsloth", "MedGemma", "Computer Vision"],
        "resume_bullets": [
            "Fine-tuned Google MedGemma 4B (vision-language model) with LoRA via Unsloth to "
            "classify tropical skin diseases on dark (Fitzpatrick V&ndash;VI) skin, "
            "reaching ~91% accuracy.",
            "Curated a 2,000+ image dataset under tight GPU-memory limits, evaluated "
            "checkpoints systematically and integrated the model into a mobile app.",
        ],
    },
    {
        "id": "agyaben",
        "title": "IT Business Analyst (Pro Bono)",
        "org": "Agyaben Skin Clinic",
        "where": "Accra, Ghana",
        "dates": "Nov 2025",
        "bullets": [
            "Mapped patient intake-to-consultation workflows with a small team, "
            "identified bottlenecks and implemented a hybrid scheduling system that "
            "reduced congestion and queueing.",
        ],
        "tags": ["Process Analysis", "Workflow Design"],
        "in_resume": False,   # CV only
    },
]

# --------------------------------------------------------------------------
# PROJECTS  (keyed by id so each resume can pick the relevant ones)
# --------------------------------------------------------------------------
PROJECTS = {
    "ferlance": {
        "title": "Ferlance &ndash; AI Business Intelligence for Ghanaian SMEs",
        "role": "Lead Software &amp; AI Engineer, team of 4",
        "dates": "Jul 2026 &ndash; Nov 2026",
        "stack": "Python, FastAPI, React, Vite, TypeScript, RAG, OpenAI gpt-oss, AWS",
        "link": "https://13-48-56-28.sslip.io",
        "bullets": [
            "Built ~90% of the software as lead engineer: the FastAPI backend, React/"
            "TypeScript frontend, ingestion for 5 file formats (incl. CSV and Excel), and "
            "deployment on AWS.",
            "Built the retrieval-augmented generation (RAG) pipeline behind "
            "&ldquo;Lance&rdquo;, an AI assistant that answers business questions from an "
            "SME&rsquo;s own sales sheets, Mobile Money alerts and stock counts using "
            "OpenAI gpt-oss models.",
        ],
        "short": "AI business-intelligence tool for Ghanaian SMEs. RAG assistant "
                 "&ldquo;Lance&rdquo; answers questions from sales sheets, Mobile Money "
                 "alerts and stock counts.",
        "tags": ["Python", "FastAPI", "RAG", "gpt-oss", "React", "AWS"],
    },
    "visorr": {
        "title": "Visorr &ndash; Social Music-Taste App",
        "role": "Solo developer",
        "dates": "Dec 2026",
        "stack": "Next.js, React, TypeScript, Supabase (PostgreSQL), Deezer API, ACRCloud",
        "link": "https://visorr-ten.vercel.app",
        "bullets": [
            "Designed, built and launched solo a social app where users post songs they "
            "love and &ldquo;stitch&rdquo; their taste with a friend&rsquo;s into a "
            "shareable Taste Monster with a match score.",
            "Implemented magic-link auth, a PostgreSQL schema on Supabase, REST API routes "
            "for stories, profiles and search, Deezer song search, hum-to-identify song "
            "recognition (ACRCloud) and dynamic Open Graph share images.",
        ],
        "short": "Post the songs you love, pick a friend, and get your tastes stitched "
                 "into one Taste Monster with a match score. Hum a song to find it.",
        "tags": ["Next.js", "TypeScript", "Supabase", "PostgreSQL", "Deezer API"],
    },
    "causehive": {
        "title": "CauseHive &ndash; Donation Management Platform",
        "role": "Backend Lead, agile team",
        "dates": None,
        "stack": "Django REST Framework, PostgreSQL, Celery, Redis, Paystack, React, Docker",
        "link": "https://github.com/primeyloa/CauseHive-front",
        "bullets": [
            "Led backend development; consolidated four microservices into one deployable "
            "Django monolith with per-domain databases and a custom database router.",
            "Implemented JWT auth, rate limiting, Celery/Redis background jobs and "
            "Paystack payments for a Ghana-focused platform (in active development).",
        ],
        "short": "Donation platform for causes in Ghana. Led the Django backend: JWT auth, "
                 "Celery jobs, Paystack payments, microservices-to-monolith migration.",
        "tags": ["Django REST", "PostgreSQL", "Celery", "Redis", "Paystack"],
    },
    "twicorpus": {
        "title": "twicorpus &ndash; Twi (Akan) NLP Corpus Package",
        "role": "Author, open source",
        "dates": None,
        "stack": "Python, NLTK, PyPI",
        "link": "https://github.com/primeyloa/twicorpus",
        "bullets": [
            "Published an installable, NLTK-style Python package (pip install twicorpus) "
            "of Twi word lists and corpora, lowering the barrier to NLP research in a "
            "low-resource Ghanaian language.",
        ],
        "short": "pip-installable, NLTK-style word lists and corpora for Twi, a "
                 "low-resource Ghanaian language.",
        "tags": ["Python", "NLP", "NLTK", "Open source"],
    },
    "sentiment": {
        "title": "Tripadvisor Review Sentiment Analysis (ongoing)",
        "role": "Independent project",
        "dates": "2025 &ndash; Present",
        "stack": "Python, NLTK, scikit-learn, Pandas",
        "link": None,
        "bullets": [
            "Building a sentiment-analysis pipeline on Tripadvisor hospitality reviews: "
            "tokenisation, preprocessing, Bag-of-Words features, model training and error "
            "analysis linking predictions to service-quality factors.",
        ],
        "short": "Sentiment-analysis pipeline over Tripadvisor reviews, linking "
                 "predictions to service-quality factors. In progress.",
        "tags": ["NLP", "scikit-learn", "NLTK", "Pandas"],
    },
    "servicehub": {
        "title": "Service Hub &ndash; Campus Service-Request Optimiser",
        "role": "Team project, University of Ghana",
        "dates": None,
        "stack": "Java, Java Swing, SQLite",
        "link": "https://github.com/primeyloa/Service-Hub",
        "bullets": [
            "Co-built a service-request dispatcher with custom data structures (heaps, "
            "red-black trees, graphs), classic algorithms (Dijkstra, MST, knapsack), a "
            "simulation GUI and an empirical benchmarker.",
        ],
        "short": "Campus service dispatcher built from scratch: heaps, red-black trees, "
                 "Dijkstra, MST, knapsack, plus a simulation GUI and benchmarker.",
        "tags": ["Java", "Algorithms", "Data Structures"],
    },
    "twiasr": {
        "title": "Twi ASR &ndash; Speech Recognition Prototype",
        "role": "Solo developer",
        "dates": None,
        "stack": "React Native, Expo, TypeScript, SQLite",
        "link": "https://github.com/primeyloa/asr",
        "bullets": [
            "Prototype mobile app for Twi speech transcription with simulated realtime "
            "streaming, dialect switching (Asante, Akuapem, Fante), searchable transcript "
            "history and export; architecture ready for a real inference backend.",
        ],
        "short": "Mobile prototype for Twi speech transcription with dialect switching "
                 "and searchable transcript history.",
        "tags": ["React Native", "Expo", "TypeScript"],
    },
    "spindle": {
        "title": "spindle &ndash; Agent Harness for Local LLMs",
        "role": "Solo developer",
        "dates": None,
        "stack": "TypeScript, Vite, Supabase",
        "link": "https://github.com/primeyloa/spindle",
        "bullets": [
            "Early-stage framework for running AI agents on locally hosted LLMs, focused "
            "on cross-model compatibility and an extensible skills/tools marketplace.",
        ],
        "short": "Early-stage harness for running AI agents on locally hosted LLMs.",
        "tags": ["TypeScript", "LLM Agents"],
    },
    "flail": {
        "title": "Flail &ndash; AI Agent for Animated Videos",
        "role": "Solo developer",
        "dates": None,
        "stack": "JavaScript",
        "link": "https://github.com/primeyloa/flail",
        "bullets": [
            "AI agent that turns a brief into a short animated video; the user approves "
            "each step and every video stays as editable source files.",
        ],
        "short": "AI agent that turns a brief into a short animated video, with a "
                 "human approval at every step.",
        "tags": ["JavaScript", "AI Agents"],
    },
    "cevin": {
        "title": "Cevin &ndash; Financial Literacy Platform",
        "role": "Hackathon team",
        "dates": None,
        "stack": "TypeScript",
        "link": "https://github.com/primeyloa/cevin",
        "bullets": [
            "Hackathon project helping users find reliable financial-literacy and "
            "investment platforms.",
        ],
        "short": "Hackathon project that helps people find reliable financial-literacy "
                 "and investment platforms.",
        "tags": ["TypeScript", "Hackathon"],
    },
    "healthtrust": {
        "title": "HealthTrust &ndash; Alle-AI Hackathon",
        "role": "Hackathon team",
        "dates": "2026",
        "stack": "Alle-AI NLP APIs",
        "link": None,
        "bullets": [
            "Used Alle-AI&rsquo;s NLP capabilities to analyse public-health data, surface "
            "insights, recommend preventive actions and produce verified educational "
            "content on vaccines and vaccination.",
        ],
        "short": "Hackathon build using NLP on public-health data to produce verified "
                 "vaccine education content.",
        "tags": ["NLP", "Hackathon"],
    },
    "mood": {
        "title": "Mood-Based Music Expert System",
        "role": "Course project",
        "dates": None,
        "stack": "Prolog, Python, React Native, Spotify API",
        "link": None,
        "bullets": [
            "Knowledge-based recommender: Prolog facts, rules and queries select songs by "
            "mood, with a React Native frontend, Spotify playback and user feedback that "
            "tunes the valence values driving selection.",
        ],
        "short": "Prolog rule engine that picks music by mood, tuned by user feedback.",
        "tags": ["Prolog", "Expert Systems"],
    },
}

# --------------------------------------------------------------------------
# RESEARCH & PUBLICATIONS
# --------------------------------------------------------------------------
PUBLICATIONS = [
    {
        "title": "Crisis-Driven Bias in Social Media Flagging: Quantifying Topic "
                 "Sensitivity in Content Moderation Classifiers",
        "venue": "Preprint, sole author, 2026",
        "link": "https://doi.org/10.13140/RG.2.2.24694.36165",
        "bullets": [
            "Quantifies how content-moderation classifiers grow more sensitive to "
            "certain topics during crises, and the flagging bias that results; proposes "
            "methods for measuring topic sensitivity (NLP, algorithmic fairness).",
        ],
    },
]

RESEARCH_PROJECTS = [
    {
        "title": "Fine-Tuning Vision-Language Models for Tropical Skin-Disease "
                 "Classification on Dark Skin Tones",
        "venue": "Applied research, DISAL, Sep 2025 &ndash; Dec 2025",
        "link": None,
        "bullets": [
            "LoRA fine-tuning of MedGemma 4B on a curated 2,000+ image dataset; ~91% "
            "accuracy, with evaluation focused on reducing diagnostic bias for "
            "Fitzpatrick V&ndash;VI skin.",
        ],
    },
]

# --------------------------------------------------------------------------
# LEADERSHIP & COMMUNITY
# --------------------------------------------------------------------------
LEADERSHIP = [
    {
        "title": "Claude Campus Ambassador",
        "org": "University of Ghana",
        "dates": "Sep 2026 &ndash; Present",
        "short": "teach students and faculty to use AI tools effectively and responsibly.",
        "bullets": [
            "Teach students and faculty how to use Claude and other AI tools effectively "
            "and responsibly, and grow interest in building with AI on campus.",
        ],
    },
    {
        "title": "Club Lead, Claude Builder Club",
        "org": "University of Ghana Chapter",
        "dates": "2026 &ndash; Present",
        "short": "lead a 600+ member chapter; hosted 4 events (2 workshops, 2 meetings).",
        "bullets": [
            "Lead a 600+ member student chapter; hosted 4 events so far (2 hands-on "
            "workshops, 2 community meetings) on building with AI.",
        ],
    },
    {
        "title": "Head, Welfare Committee",
        "org": "Department of Computer Science, University of Ghana",
        "dates": "2026 &ndash; Present",
        "short": None,
        "bullets": [],
    },
    {
        "title": "Founder &amp; Community Lead",
        "org": "dotBAC (.BAC) Student Tech Community, Accra",
        "dates": "Ongoing",
        "short": None,
        "bullets": [
            "Mentor young builders through real-world projects; supported several "
            "community projects with documented success stories.",
        ],
    },
]

# --------------------------------------------------------------------------
# SKILLS  (category key -> (label, values))
# --------------------------------------------------------------------------
SKILLS = {
    "languages": ("Languages", "Python, TypeScript, JavaScript, SQL, Java, C#"),
    "ml": ("Machine Learning", "PyTorch, LoRA fine-tuning, Unsloth, scikit-learn, NLTK, "
           "Pandas, computer vision, NLP, sentiment analysis, model evaluation, error analysis"),
    "llm": ("LLMs &amp; GenAI", "RAG pipelines, vector databases, OpenAI gpt-oss, MedGemma, "
            "LLM guardrails, AI agents, prompt design"),
    "backend": ("Backend", "FastAPI, Django REST Framework, Node.js, Express, REST API design, "
                "JWT auth, Celery, Redis"),
    "data": ("Databases", "PostgreSQL, Supabase, MongoDB, SQLite"),
    "frontend": ("Frontend &amp; Mobile", "React, Next.js, Vite, React Native (Expo), "
                 "Tailwind CSS, HTML/CSS"),
    "devops": ("Cloud &amp; Tools", "AWS, Docker, Vercel, Railway, Git, GitHub, Linux, "
               "automated testing, Postman"),
    "research": ("Research", "Dataset curation, experimental evaluation, error analysis, "
                 "algorithmic fairness, low-resource NLP, technical writing"),
}
SPOKEN = "English (fluent), Twi (native)"

# --------------------------------------------------------------------------
# ROLE-TAILORED RESUMES
# Each entry: file suffix, headline under the name, summary, skills order,
# projects to show, and whether research leads the page.
# --------------------------------------------------------------------------
ROLES = {
    "general": {
        "file": "Benedict_Acheampong_Resume.pdf",
        "headline": "Software Engineer &middot; Machine Learning &amp; AI",
        "summary": (
            "Final-year Computer Science student (University of Ghana, CGPA 3.4) who ships "
            "AI products end-to-end: fine-tuned a vision-language model to ~91% accuracy, "
            "shipped 6 backend features to 100+ users at Scholafrik, and led the build "
            "of Ferlance, a RAG app on AWS. Best Overall Student, FutureCode Cohort 2."
        ),
        "skills": ["languages", "ml", "llm", "backend", "devops"],
        "projects": ["ferlance", "visorr", "causehive", "twicorpus"],
        "research_first": False,
        "show_research": True,
    },
    "ml_ai_engineer": {
        "file": "Benedict_Acheampong_Resume_ML_AI_Engineer.pdf",
        "headline": "Machine Learning / AI Engineer",
        "summary": (
            "Machine learning engineer in the final year of a B.Sc. in Computer Science "
            "(University of Ghana, CGPA 3.4). Fine-tuned MedGemma 4B with LoRA on a "
            "2,000+ image dataset to ~91% accuracy, built production RAG pipelines on "
            "OpenAI gpt-oss deployed on AWS, and published research on bias in "
            "content-moderation classifiers. Best Overall Student, FutureCode Cohort 2."
        ),
        "skills": ["ml", "llm", "languages", "backend", "devops"],
        "projects": ["ferlance", "sentiment", "twicorpus", "visorr"],
        "research_first": False,
        "show_research": True,
    },
    "backend_fullstack": {
        "file": "Benedict_Acheampong_Resume_Backend_Fullstack.pdf",
        "headline": "Backend / Full-Stack Engineer",
        "summary": (
            "Backend and full-stack engineer in the final year of a B.Sc. in Computer "
            "Science (University of Ghana, CGPA 3.4). Shipped 6 production features with "
            "REST APIs on Node.js/Express and PostgreSQL to 100+ users, led a Django "
            "backend with Celery, Redis and Paystack, and built most of a FastAPI + "
            "RAG application deployed on AWS. Ships full products solo, from database schema to React/Next.js UI."
        ),
        "skills": ["languages", "backend", "data", "frontend", "devops"],
        "projects": ["ferlance", "visorr", "causehive", "servicehub"],
        "research_first": False,
        "show_research": False,
    },
    "ai_llm_researcher": {
        "file": "Benedict_Acheampong_Resume_AI_LLM_Researcher.pdf",
        "headline": "AI / LLM Researcher",
        "summary": (
            "AI researcher in the final year of a B.Sc. in Computer Science (University "
            "of Ghana, CGPA 3.4), focused on fairness and low-resource settings. Sole "
            "author of a preprint quantifying crisis-driven bias in content-moderation "
            "classifiers; fine-tuned MedGemma 4B with LoRA to ~91% accuracy on dark "
            "skin tones; built RAG systems on OpenAI gpt-oss and open-source NLP "
            "resources for Twi."
        ),
        "skills": ["llm", "ml", "research", "languages", "backend"],
        "projects": ["ferlance", "twicorpus", "sentiment", "spindle"],
        "research_first": True,
        "show_research": True,
    },
    "research": {
        "file": "Benedict_Acheampong_Resume_Research.pdf",
        "headline": "Research &middot; Machine Learning &amp; NLP",
        "summary": (
            "Computer Science researcher in the final year of a B.Sc. at the University "
            "of Ghana (CGPA 3.4). Sole-author preprint on topic sensitivity and bias in "
            "content moderation; applied research fine-tuning vision-language models for "
            "underserved dermatology populations (~91% accuracy, 2,000+ images); "
            "open-source corpora for the low-resource Twi language."
        ),
        "skills": ["research", "ml", "llm", "languages", "devops"],
        "projects": ["twicorpus", "sentiment", "ferlance", "servicehub"],
        "research_first": True,
        "show_research": True,
    },
    "software_engineer": {
        "file": "Benedict_Acheampong_Resume_Software_Engineer.pdf",
        "headline": "Software Engineer",
        "summary": (
            "Software engineer in the final year of a B.Sc. in Computer Science "
            "(University of Ghana, CGPA 3.4). Shipped 6 production features to 100+ users "
            "in a TypeScript/Node.js/PostgreSQL codebase, built and deployed AI products "
            "on AWS and Vercel, and launched Visorr solo. Strong foundation in data "
            "structures and algorithms. Best Overall Student, FutureCode Cohort 2."
        ),
        "skills": ["languages", "backend", "frontend", "data", "devops", "llm"],
        "projects": ["visorr", "ferlance", "causehive", "servicehub"],
        "research_first": False,
        "show_research": False,
    },
}

# CV: everything, in this order.
CV_PROJECTS = ["ferlance", "visorr", "causehive", "twicorpus", "sentiment",
               "servicehub", "twiasr", "spindle", "flail", "cevin", "healthtrust", "mood"]
