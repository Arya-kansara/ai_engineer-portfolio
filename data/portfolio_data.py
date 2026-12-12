"""Verified portfolio profile, skills, and project repository metadata.

Structured as a dedicated data module so it can be replaced by a database
adapter in the future without modifying route handlers or templates.
"""

from __future__ import annotations

from typing import Any

PROFILE: dict[str, Any] = {
    "full_name": "Arya Kansara",
    "headline": "AI Engineer | Machine Learning Engineer | Generative AI Developer",
    "hero_summary": (
        "Fresher AI Engineer (BCA, CGPA 8.15) specializing in LLM-powered applications, "
        "Retrieval-Augmented Generation (RAG), vector search, stateful LangGraph agents, and "
        "Python Machine Learning systems deployed to production."
    ),
    "education": "Bachelor of Computer Applications (BCA)",
    "institution": "Uka Tarsadia University, Gujarat",
    "education_period": "Aug 2023 – May 2026",
    "cgpa": "8.15",
    "location": "Surat, Gujarat (Open to Onsite, Relocation & Remote)",
    "phone": "+91 9157947370",
    "career_stage": "Fresher — Open to AI & Machine Learning Engineering Opportunities",
    "about_intro": (
        "I am an AI/ML Engineer and Bachelor of Computer Applications (BCA) student at Uka Tarsadia "
        "University (CGPA 8.15 / 10) focused on building practical Artificial Intelligence applications in "
        "Python. As a fresher, I have built and deployed end-to-end systems spanning multilingual "
        "voice-enabled RAG, multi-agent LLM orchestration, local LangGraph research agents, ensemble ML "
        "recommendations, and n8n workflow automation."
    ),
    "technical_focus": (
        "Artificial Intelligence, Machine Learning, Deep Learning, Generative AI, Agentic AI, "
        "Natural Language Processing (NLP), Computer Vision, and AI-powered web applications."
    ),
    "engineering_approach": (
        "Turning AI models and LLM capabilities into structured, reliable applications — from data "
        "preprocessing and vector indexing to Flask APIs, evaluation rubrics, and cloud deployment."
    ),
    "publication": {
        "title": "Analysing Effectiveness of Deep Learning Models for Car Model Classification",
        "venue": "International Research Journal of Modernization in Engineering Technology and Science (IRJMETS)",
        "summary": "Benchmarked deep learning and transfer learning models on multi-class vehicle image datasets.",
    },
    "email": "kansaraarya00@gmail.com",
    "github_url": "https://github.com/Arya-kansara",
    "linkedin_url": "https://www.linkedin.com/in/arya-kansara-0536983a0",
}

SKILL_GROUPS: list[dict[str, Any]] = [
    {
        "title": "Programming & Data",
        "icon": "code",
        "skills": [
            "Python",
            "SQL",
            "NumPy",
            "Pandas",
            "SQLite",
            "PostgreSQL",
            "MySQL",
        ],
    },
    {
        "title": "Machine Learning & Deep Learning",
        "icon": "brain",
        "skills": [
            "Scikit-learn",
            "TensorFlow",
            "Keras",
            "Model Training",
            "Model Evaluation",
            "Feature Engineering",
            "Transfer Learning",
            "MobileNetV2",
            "ResNet50",
            "EfficientNet",
        ],
    },
    {
        "title": "Generative AI & Agentic AI",
        "icon": "sparkles",
        "skills": [
            "Generative AI",
            "LLMs",
            "RAG",
            "LangChain",
            "LangGraph",
            "AI Agents",
            "Prompt Engineering",
            "NLP",
            "Embeddings",
            "FAISS",
            "ChromaDB",
            "Hugging Face",
            "Groq",
            "Gemini",
            "OpenAI Models",
            "Ollama",
        ],
    },
    {
        "title": "Backend & Deployment",
        "icon": "server",
        "skills": [
            "Flask",
            "REST APIs",
            "Supabase",
            "Git",
            "GitHub",
            "Render",
            "Vercel",
        ],
    },
    {
        "title": "AI Tools & Automation",
        "icon": "workflow",
        "skills": [
            "n8n",
            "AI Workflow Integration",
            "API Integration",
        ],
    },
]

FEATURED_AI_PROJECTS: list[dict[str, Any]] = [
    {
        "slug": "notegoo-ai-study-assistant",
        "section": "featured_ai",
        "title": "Notegoo AI Study Assistant",
        "repo_name": "chatbot-RAG",
        "category": "Generative AI / RAG",
        "filter_key": "Generative AI / RAG",
        "status": "Deployed",
        "short_description": (
            "Multilingual voice-enabled RAG study assistant built with Flask, Groq LLM, and Supabase "
            "pgvector that turns PDF study notes into structured explanations and spoken audio across English, Hindi, and Gujarati."
        ),
        "overview": (
            "Notegoo (repository: chatbot-RAG) is a full-stack Flask RAG application deployed on Render that "
            "converts PDF study notes into structured Markdown explanations and natural spoken audio in "
            "English, Hindi, and Gujarati, and supports questions with or without an attached PDF."
        ),
        "problem_statement": (
            "Students reviewing dense PDF notes often struggle to locate exact concepts quickly or study "
            "comfortably in their preferred spoken language without switching tools."
        ),
        "solution": (
            "Built an end-to-end Retrieval-Augmented Generation (RAG) pipeline that extracts text from uploaded PDFs, "
            "indexes sentence-aware chunks with ONNX embeddings in Supabase pgvector, retrieves grounded passages for "
            "Groq LLM responses, and synthesizes MP3 audio via edge-tts."
        ),
        "features": [
            "PDF upload and sentence-aware chunking (1,000 chars, 150 overlap) using pdfplumber.",
            "384-dimensional local ONNX embeddings via fastembed (all-MiniLM-L6-v2) without PyTorch overhead.",
            "Semantic vector search via Supabase PostgreSQL pgvector (match_chunks RPC) with keyword-overlap fallback.",
            "Multilingual answers and 6 voice options (Male/Female) across English, Hindi, and Gujarati using edge-tts.",
            "Resolved 9 production issues including Supabase RLS policies and cross-document retrieval bleed-through.",
            "Context-aware follow-up memory sending the last 8 messages, browser localStorage chat history, and Supabase Storage audio hosting.",
        ],
        "implementation_details": (
            "Flask backend (app.py) coordinates PDF extraction (extract_pdf.py), vector indexing/retrieval "
            "(vector_search.py), adaptive prompting (prompts.py, answer_question.py, explain_text.py), "
            "neural TTS audio synthesis (text_to_speech.py), and Supabase persistence/storage (db.py). "
            "Supports text-based PDFs."
        ),
        "technologies": [
            "Python",
            "Flask",
            "Groq",
            "RAG",
            "Supabase",
            "pgvector",
            "fastembed",
            "pdfplumber",
            "edge-tts",
            "Render",
        ],
        "github_url": "https://github.com/Arya-kansara/chatbot-RAG",
        "live_demo_url": "https://chatbot-rag-2njh.onrender.com/",
    },
    {
        "slug": "ai-debate-arena",
        "section": "featured_ai",
        "title": "AI Debate Arena",
        "repo_name": "ai-debate-arena",
        "category": "Agentic AI / Multi-Agent Systems",
        "filter_key": "Agentic AI",
        "status": "Deployed",
        "short_description": (
            "Interactive multi-agent debate platform powered by Flask, Groq LLMs, and PostgreSQL where six "
            "AI agents debate structured rounds and an AI Judge scores arguments on a 100-point rubric."
        ),
        "overview": (
            "AI Debate Arena is a live-deployed multi-agent AI platform where users configure custom debate topics "
            "and assign six distinct AI personas across PRO, CON, and Judge roles over structured speaking rounds."
        ),
        "problem_statement": (
            "Single-turn LLM prompts lack adversarial reasoning; comparing perspectives objectively requires "
            "structured turn-taking, cross-questioning, and transparent multi-criteria evaluation."
        ),
        "solution": (
            "Engineered a stateless step-by-step debate engine backed by Supabase PostgreSQL, pairing six "
            "selectable AI agents with an automated 100-point AI Judge and hybrid rule-based tie-breaker evaluation."
        ),
        "features": [
            "Six selectable AI agents (Zyron, Minerva, Theia, Raven, Sapien, Orion) assignable to PRO, CON, or Judge.",
            "22-turn structured debate script spanning Opening Statements, Pros/Cons, Cross-questioning, Rebuttals, Evidence, and Closing.",
            "100-point AI Judge rubric: Logical Reasoning (20), Argument Quality (20), Evidence & Facts (20), Rebuttal (15), Communication (10), Confidence (10), Time Management (5).",
            "Hybrid evaluation mode triggering transparent rule-based secondary scoring when debates are within a close margin.",
            "Agent memory recall from past debates, debate history & performance dashboards, and interactive round/winner audio cues.",
        ],
        "implementation_details": (
            "Built with Flask (app.py), Groq LLM JSON/chat orchestration (services/llm.py, services/engine.py), "
            "hybrid scoring (services/evaluation.py), background step runner (services/runner.py), and parameterized "
            "PostgreSQL queries via psycopg (database/db_manager.py), deployed on Render with Gunicorn."
        ),
        "technologies": [
            "Python",
            "Flask",
            "Groq",
            "LLMs",
            "AI Agents",
            "PostgreSQL",
            "Supabase",
            "psycopg",
            "Gunicorn",
            "Render",
        ],
        "github_url": "https://github.com/Arya-kansara/ai-debate-arena",
        "live_demo_url": "https://ai-debate-arena-h5ew.onrender.com/",
    },
    {
        "slug": "next-song-prediction",
        "section": "featured_ai",
        "title": "Next Song Prediction",
        "repo_name": "Spotify_Recommendation",
        "category": "Machine Learning / Recommendation System",
        "filter_key": "Machine Learning",
        "status": "Deployed",
        "short_description": (
            "Deployed Machine Learning recommendation web app built with Flask, Scikit-learn, and XGBoost "
            "that pools candidates across a 7,000-song dataset and ranks tracks via a Random Forest + XGBoost ensemble."
        ),
        "overview": (
            "Next Song Prediction (repository: Spotify_Recommendation) is a live-deployed Flask ML application "
            "recommending next tracks from a 7,000-song Spotify dataset based on user-selected songs and genre filters."
        ),
        "problem_statement": (
            "Naive popularity sorting ignores musical context such as artist, album, and genre affinity, while "
            "scoring an entire catalog per request slows down interactive recommendations."
        ),
        "solution": (
            "Combined multi-tier candidate pooling (same album, same artist, same genre, and top popular songs) "
            "with an ensemble regressor averaging Random Forest and XGBoost predictions over engineered metadata features."
        ),
        "features": [
            "Trained and evaluated Random Forest (R² = 0.709, MAE 5.42) and XGBoost (R² = 0.689, MAE 5.52) models.",
            "Ensemble prediction achieved the lowest prediction error (MAE 5.40, R² = 0.708).",
            "Feature engineering extracting release year, LabelEncoded genre/artist/album, and artist/album track counts.",
            "Multi-tier candidate pooling across album, artist, genre, and top-50 popularity tracks.",
            "Live song search autocomplete endpoint (/search), JSON /predict API, genre filtering, and top-N selection (5, 10, 20).",
        ],
        "implementation_details": (
            "Implemented in spotify_recommendation.py and app.py using Pandas, NumPy, Scikit-learn, and XGBoost, "
            "deployed on Render with Gunicorn and render.yaml configuration."
        ),
        "technologies": [
            "Python",
            "Flask",
            "Scikit-learn",
            "XGBoost",
            "Pandas",
            "NumPy",
            "Feature Engineering",
            "REST APIs",
            "Render",
        ],
        "github_url": "https://github.com/Arya-kansara/Spotify_Recommendation",
        "live_demo_url": "https://spotify-recommendation-system-u35x.onrender.com/",
    },
    {
        "slug": "arxiv-research-assistant",
        "section": "featured_ai",
        "title": "arXiv Research Assistant",
        "repo_name": "arxiv-agent",
        "category": "Agentic AI / AI Research Agent",
        "filter_key": "Agentic AI",
        "status": "Completed",
        "short_description": (
            "LangGraph-orchestrated AI research agent that retrieves arXiv papers by ID, URL, or topic, "
            "indexes PDF text in FAISS, generates executive briefings, and answers grounded follow-up questions locally."
        ),
        "overview": (
            "arXiv Research Assistant (repository: arxiv-agent) is a stateful LangGraph workflow that automates "
            "academic paper discovery, PDF ingestion, vector indexing, executive summarization, and interactive Q&A "
            "with zero paid APIs."
        ),
        "problem_statement": (
            "Reading long academic preprints from scratch is time-consuming, while generic LLM chats often "
            "hallucinate details not present in the actual paper."
        ),
        "solution": (
            "Structured the pipeline into seven single-responsibility LangGraph nodes sharing an AgentState, "
            "pairing FAISS semantic retrieval over PyMuPDF-parsed text with strictly context-grounded local Ollama inference."
        ),
        "features": [
            "Accepts arXiv paper IDs (e.g., 1706.03762), full arXiv URLs, or natural-language research topics.",
            "7-node LangGraph StateGraph workflow: understand -> retrieve -> download -> parse -> chunk -> embed -> brief.",
            "End-to-end local RAG pipeline using PyMuPDF, Sentence-Transformers embeddings, and FAISS IndexFlatIP.",
            "Structured Executive Briefing (Why it matters, Problem, Method, Key Results, Limitations, Follow-up Questions).",
            "Local Ollama (Gemma 3 1B) inference benchmarked at 10–20 seconds per query with strict context-grounding guardrails.",
        ],
        "implementation_details": (
            "Implemented with LangGraph (graph.py, state.py), modular node handlers (nodes/*.py), and dedicated "
            "utilities for arXiv search, PDF parsing, chunking, embeddings, FAISS vector indexing, and Ollama LLM calls (utils/*.py)."
        ),
        "technologies": [
            "Python",
            "LangGraph",
            "FAISS",
            "Embeddings",
            "Ollama",
            "PyMuPDF",
            "arXiv API",
            "AI Agents",
        ],
        "github_url": "https://github.com/Arya-kansara/arxiv-agent",
        "live_demo_url": "",
    },
    {
        "slug": "ai-email-agent",
        "section": "featured_ai",
        "title": "AI Email Agent",
        "repo_name": "",
        "category": "AI Automation / n8n",
        "filter_key": "AI Automation",
        "status": "Completed",
        "short_description": (
            "Chat-based AI email automation agent built in n8n. Users type an instruction in plain language, "
            "and the agent composes the email and sends it automatically through Gmail."
        ),
        "overview": (
            "AI Email Agent is an interactive chat-driven automation workflow built in n8n that bridges natural-language "
            "instructions with LLM-generated email drafting and automated Gmail delivery."
        ),
        "problem_statement": (
            "Writing and dispatching routine or structured emails manually from scratch slows down everyday workflows "
            "when users already know the intent in plain language."
        ),
        "solution": (
            "Built an n8n chat-triggered AI agent workflow that interprets plain-language user prompts, generates "
            "structured recipient, subject, and body content via an LLM, and sends the email through Gmail."
        ),
        "features": [
            "Chat-based natural-language interface inside n8n for issuing email instructions.",
            "AI agent reasoning and structured email composition (recipient, subject, and body) from plain text.",
            "Automated email dispatch integrated directly with Gmail.",
        ],
        "implementation_details": (
            "Implemented as an n8n AI Agent workflow integrating a chat trigger, LLM node, and Gmail tool/action node. "
            "Workflow runs inside n8n with no public GitHub repository."
        ),
        "technologies": [
            "n8n",
            "AI Agents",
            "LLMs",
            "Gmail API",
            "AI Workflow Integration",
            "API Integration",
        ],
        "github_url": "",
        "live_demo_url": "",
    },
]

ADDITIONAL_PYTHON_PROJECTS: list[dict[str, Any]] = [
    {
        "slug": "restaurant-management-system",
        "section": "additional_python",
        "title": "Restaurant Management System",
        "repo_name": "Restaurant_Management_Python",
        "category": "Python / SQLite",
        "status": "Completed",
        "short_description": (
            "Python CLI billing and sales analytics application backed by SQLite, supporting interactive cart "
            "management, 18% GST invoicing, synthetic order generation, and Pandas revenue reports."
        ),
        "overview": (
            "A modular Python console application for managing restaurant orders, printing itemized GST bills, "
            "persisting transaction history in SQLite, and analyzing sales trends with Pandas."
        ),
        "problem_statement": (
            "Small food outlets need reliable order billing and transaction history tracking without heavy POS infrastructure."
        ),
        "solution": (
            "Separated interactive billing (bill.py), parameterized SQLite persistence (db_bill_handler.py), "
            "synthetic data generation (generate_data.py), and Pandas analytics reporting (analytics.py)."
        ),
        "features": [
            "Interactive menu ordering with cart item addition, removal, and quantity updates.",
            "Formatted itemized bill generation including 18% GST calculation and timestamping.",
            "SQLite database persistence storing customer name, items, quantities, totals, and payment method.",
            "Pandas analytics script reporting total revenue, most popular item, payment method counts, and top 3 orders.",
        ],
        "implementation_details": (
            "Uses Python's built-in sqlite3 module with parameterized SQL inserts in db_bill_handler.py and "
            "Pandas read_sql_query aggregations in analytics.py."
        ),
        "technologies": ["Python", "SQLite", "SQL", "Pandas"],
        "github_url": "https://github.com/Arya-kansara/Restaurant_Management_Python",
        "live_demo_url": "",
    },
    {
        "slug": "2d-platformer-game",
        "section": "additional_python",
        "title": "2D Platformer Game",
        "repo_name": "2D_Platformer_Game",
        "category": "Python / Game Development",
        "status": "Completed",
        "short_description": (
            "Interactive 2D side-scrolling game ('Don't Touch the Dino') built with Python and Pygame, "
            "featuring gravity physics, obstacle collision, audio effects, and three difficulty levels."
        ),
        "overview": (
            "A Python 2D platformer game developed with Pygame in a Jupyter Notebook (Game.ipynb), complete with "
            "custom sprite graphics, background soundtrack, and win/loss sound effects."
        ),
        "problem_statement": (
            "Applying core Python game-loop architecture, real-time physics, and collision handling in a playable 2D game."
        ),
        "solution": (
            "Built a 60 FPS Pygame loop implementing gravity, jump velocity, enemy spawning, bounding-box collision, "
            "and three difficulty tiers."
        ),
        "features": [
            "Three difficulty levels (Easy, Medium, Hard) dynamically adjusting enemy speed and spawn rates.",
            "Custom player jumping, gravity physics, and platform/obstacle collision detection.",
            "Integrated sprite assets (player, enemy, flag, background) and sound effects (.mp3, .ogg, .wav, .flac).",
        ],
        "implementation_details": (
            "Implemented in Game.ipynb using pygame, sys, and random with an 800x600 display at 60 FPS and pygame.mixer audio."
        ),
        "technologies": ["Python", "Pygame", "Jupyter Notebook", "Game Physics"],
        "github_url": "https://github.com/Arya-kansara/2D_Platformer_Game",
        "live_demo_url": "",
    },
    {
        "slug": "random-password-generator",
        "section": "additional_python",
        "title": "Random Password Generator",
        "repo_name": "Random_Password_Generator",
        "category": "Python / Utility Application",
        "status": "Completed",
        "short_description": (
            "Python security utility for generating strong, customizable passwords using alphanumeric and special "
            "characters and storing them locally labeled by application or service name."
        ),
        "overview": (
            "A lightweight Python command-line utility documented for generating strong random passwords and "
            "recording them against user-specified application labels in a local text file."
        ),
        "problem_statement": (
            "Users frequently reuse weak passwords because strong random strings are difficult to remember across services."
        ),
        "solution": (
            "Generates randomized character combinations with configurable complexity and saves them alongside "
            "service labels (e.g., Gmail, Instagram) to a local .txt file."
        ),
        "features": [
            "Generates strong random passwords combining letters, numbers, and special characters.",
            "Labels each saved password with the target application or service name.",
            "Persists generated credentials locally in a .txt file for quick reference.",
        ],
        "implementation_details": (
            "Documented in the repository README; note that source scripts have not yet been committed to the main branch."
        ),
        "technologies": ["Python", "CLI Utility"],
        "github_url": "https://github.com/Arya-kansara/Random_Password_Generator",
        "live_demo_url": "",
    },
]
