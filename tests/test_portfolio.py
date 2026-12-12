"""Automated test suite for Arya Kansara's AI Engineer Portfolio."""

import html as html_lib
import pytest

from app import create_app
from data.portfolio_data import (
    ADDITIONAL_PYTHON_PROJECTS,
    FEATURED_AI_PROJECTS,
    PROFILE,
    SKILL_GROUPS,
)


@pytest.fixture
def client():
    app = create_app("testing")
    return app.test_client()


def test_home_page_profile_skills_and_sections(client):
    res = client.get("/")
    assert res.status_code == 200
    body = html_lib.unescape(res.data.decode("utf-8"))

    # Profile, Education & Publication
    assert PROFILE["full_name"] in body
    assert PROFILE["headline"] in body
    assert "Bachelor of Computer Applications (BCA)" in body
    assert "Uka Tarsadia University, Gujarat" in body
    assert "8.15" in body
    assert "Analysing Effectiveness of Deep Learning Models for Car Model Classification" in body
    assert "kansaraarya00@gmail.com" in body
    assert "https://github.com/Arya-kansara" in body
    assert "https://www.linkedin.com/in/arya-kansara-0536983a0" in body

    # Navigation & UI Controls
    for anchor in ["#home", "#about", "#skills", "#projects", "#contact", "#resume"]:
        assert anchor in body
    assert 'id="themeToggle"' in body
    assert 'id="neuralCanvas"' in body
    assert 'id="backToTop"' in body

    # Skill Categories & Skills
    for group in SKILL_GROUPS:
        assert group["title"] in body
        for skill in group["skills"]:
            assert skill in body


def test_all_eight_projects_and_verified_links_present(client):
    res = client.get("/")
    assert res.status_code == 200
    body = html_lib.unescape(res.data.decode("utf-8"))

    assert len(FEATURED_AI_PROJECTS) == 5
    assert len(ADDITIONAL_PYTHON_PROJECTS) == 3

    # Waste Classification was explicitly removed
    assert "Waste Classification" not in body

    for project in FEATURED_AI_PROJECTS + ADDITIONAL_PYTHON_PROJECTS:
        assert project["title"] in body
        if project["github_url"]:
            assert project["github_url"] in body
        if project["live_demo_url"]:
            assert project["live_demo_url"] in body

    # All 3 verified live demo URLs
    assert "https://chatbot-rag-2njh.onrender.com/" in body
    assert "https://ai-debate-arena-h5ew.onrender.com/" in body
    assert "https://spotify-recommendation-system-u35x.onrender.com/" in body

    # AI Email Agent description
    assert "AI Email Agent" in body
    assert "Gmail" in body


def test_project_detail_routes_for_all_eight_projects(client):
    for project in FEATURED_AI_PROJECTS + ADDITIONAL_PYTHON_PROJECTS:
        res = client.get(f"/projects/{project['slug']}")
        assert res.status_code == 200
        body = html_lib.unescape(res.data.decode("utf-8"))
        assert project["title"] in body
        assert "Project Overview" in body
        assert "Problem Statement" in body
        assert "Solution" in body
        assert "Key Features" in body
        assert "Implementation Details" in body
        assert "Technologies Used" in body


def test_resume_download_active_in_project(client):
    res = client.get("/")
    assert res.status_code == 200
    body = res.data.decode("utf-8")
    assert "Download Resume PDF" in body
    assert "/static/resume/Arya_Kansara_Resume.pdf" in body

    dl = client.get("/static/resume/Arya_Kansara_Resume.pdf")
    assert dl.status_code == 200
    assert dl.data.startswith(b"%PDF")


def test_resume_placeholder_when_pdf_missing(tmp_path):
    app = create_app("testing")
    app.static_folder = str(tmp_path)
    client = app.test_client()

    res = client.get("/")
    assert res.status_code == 200
    assert "Resume PDF Pending Upload" in res.data.decode("utf-8")


def test_health_404_and_security_headers(client):
    health = client.get("/api/health")
    assert health.status_code == 200
    assert health.get_json()["status"] == "ok"

    not_found = client.get("/does-not-exist")
    assert not_found.status_code == 404
    assert b"Page Not Found" in not_found.data

    missing_proj = client.get("/projects/waste-classification")
    assert missing_proj.status_code == 404

    home = client.get("/")
    assert home.headers.get("X-Content-Type-Options") == "nosniff"
    assert home.headers.get("X-Frame-Options") == "SAMEORIGIN"
    assert home.headers.get("Referrer-Policy") == "strict-origin-when-cross-origin"


def test_vercel_entrypoint_and_config(monkeypatch):
    import importlib
    import json
    from pathlib import Path
    from werkzeug.middleware.proxy_fix import ProxyFix
    import config

    monkeypatch.delenv("FLASK_ENV", raising=False)
    monkeypatch.setenv("VERCEL", "1")
    assert config.get_config() is config.ProductionConfig

    import api.index as vercel_entry
    importlib.reload(vercel_entry)

    assert vercel_entry.app.debug is False
    assert isinstance(vercel_entry.app.wsgi_app, ProxyFix)

    v_client = vercel_entry.app.test_client()
    assert v_client.get("/").status_code == 200
    assert v_client.get("/api/health").status_code == 200
    assert v_client.get("/static/css/main.css").status_code == 200
    assert v_client.get("/static/resume/Arya_Kansara_Resume.pdf").status_code == 200
    assert v_client.get("/projects/ai-debate-arena").status_code == 200

    vercel_cfg = json.loads(Path("vercel.json").read_text(encoding="utf-8"))
    assert vercel_cfg["rewrites"] == [{"source": "/(.*)", "destination": "/api/index"}]

