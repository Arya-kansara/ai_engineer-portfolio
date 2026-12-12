# Arya Kansara — AI Engineer Portfolio

A clean, modular, responsive personal portfolio built with Python and Flask to showcase Artificial Intelligence, Machine Learning, Deep Learning, Generative AI, Agentic AI, and Python engineering projects.

---

## Features

- **Dark-First AI Design System** with persisted Light/Dark mode toggle (`localStorage`) and subtle HTML5 Canvas neural network hero animation (`prefers-reduced-motion` aware).
- **Modular Data Architecture**: All profile metadata, categorized skills, and verified project details live in [`data/portfolio_data.py`](data/portfolio_data.py) and [`services/portfolio_service.py`](services/portfolio_service.py), making it straightforward to connect a database or admin dashboard in the future without rewriting templates or routes.
- **Featured AI Projects (5)**:
  1. **Notegoo AI Study Assistant** (`chatbot-RAG`) — Generative AI / RAG ([Live Demo](https://chatbot-rag-2njh.onrender.com/))
  2. **AI Debate Arena** (`ai-debate-arena`) — Agentic AI / Multi-Agent Systems ([Live Demo](https://ai-debate-arena-h5ew.onrender.com/))
  3. **Next Song Prediction** (`Spotify_Recommendation`) — Machine Learning / Recommendation System ([Live Demo](https://spotify-recommendation-system-u35x.onrender.com/))
  4. **arXiv Research Assistant** (`arxiv-agent`) — Agentic AI / AI Research Agent
  5. **AI Email Agent** — AI Automation / n8n (Chat-based Gmail workflow)
- **Additional Python Projects (3)**:
  6. **Restaurant Management System** (`Restaurant_Management_Python`) — Python / SQLite
  7. **2D Platformer Game** (`2D_Platformer_Game`) — Python / Game Development
  8. **Random Password Generator** (`Random_Password_Generator`) — Python / Utility Application
- **Project Details Modal & Dedicated Pages**: Every project includes an interactive modal and a shareable `/projects/<slug>` route detailing overview, problem statement, solution, key features, implementation details, and technologies.
- **Resume Download**: Serves `static/resume/Arya_Kansara_Resume.pdf` automatically when present.

---

## Project Structure

```text
ai-engineer-portfolio/
├── api/
│   └── index.py               # Vercel serverless WSGI entry point
├── app.py                     # Flask application factory, security headers, 404/500 handlers
├── config.py                  # Environment configurations (auto-detects Vercel)
├── Procfile                   # Render Gunicorn web startup command
├── vercel.json                # Vercel rewrite rules to /api/index
├── .vercelignore              # Excludes venv, caches, and tests from Vercel bundle
├── requirements.txt           # Python dependencies
├── data/
│   └── portfolio_data.py      # Profile, skills, and verified project catalog
├── services/
│   └── portfolio_service.py   # Data provider and resume file detector
├── routes/
│   └── public.py              # Public routes (/, /projects/<slug>, /api/health)
├── templates/
│   ├── base.html              # SEO, Open Graph, fonts, theme bootstrap
│   ├── public/
│   │   ├── index.html         # Main portfolio page
│   │   └── project_detail.html# Dedicated project case study page
│   └── errors/
│       ├── 404.html
│       └── 500.html
├── static/
│   ├── css/main.css
│   ├── js/
│   │   ├── main.js
│   │   └── neural-bg.js
│   └── resume/Arya_Kansara_Resume.pdf
└── tests/
    └── test_portfolio.py
```

---

## Local Setup & Testing

```bash
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# macOS/Linux:
# source venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

Run automated tests:

```bash
pytest -v
```

---

## Deployment

### Vercel
- Uses [`api/index.py`](api/index.py) + [`vercel.json`](vercel.json) (`{"rewrites": [{"source": "/(.*)", "destination": "/api/index"}]}`).
- Set optional environment variable `SECRET_KEY` (and `FLASK_ENV=production`) in Vercel Project Settings -> Environment Variables.

### Render
- Uses [`Procfile`](Procfile): `gunicorn "app:create_app()" --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 60`.

