"""Portfolio data service layer.

Reads structured portfolio content from data.portfolio_data and resolves
local static resume availability. Designed so a database backend can replace
the data source cleanly in the future.
"""

from __future__ import annotations

import os
from typing import Any, Optional
from flask import current_app, url_for

from data.portfolio_data import (
    ADDITIONAL_PYTHON_PROJECTS,
    FEATURED_AI_PROJECTS,
    PROFILE,
    SKILL_GROUPS,
)


def resolve_resume_info() -> dict[str, Any]:
    """Check whether an actual resume PDF exists in static/resume/."""
    subpath = current_app.config.get("RESUME_STATIC_SUBPATH", "resume/Arya_Kansara_Resume.pdf")
    static_root = current_app.static_folder or os.path.join(current_app.root_path, "static")
    abs_path = os.path.join(static_root, *subpath.split("/"))
    exists = os.path.isfile(abs_path) and os.path.getsize(abs_path) > 0
    return {
        "exists": exists,
        "url": url_for("static", filename=subpath) if exists else "",
        "expected_path": f"static/{subpath}",
    }


def get_public_portfolio_data() -> dict[str, Any]:
    """Return all public portfolio sections, skills, projects, and resume info."""
    ai_categories = list(
        dict.fromkeys(project["filter_key"] for project in FEATURED_AI_PROJECTS)
    )
    return {
        "profile": PROFILE,
        "skill_groups": SKILL_GROUPS,
        "featured_ai_projects": FEATURED_AI_PROJECTS,
        "additional_python_projects": ADDITIONAL_PYTHON_PROJECTS,
        "ai_categories": ai_categories,
        "resume_info": resolve_resume_info(),
    }


def get_project_by_slug(slug: str) -> Optional[dict[str, Any]]:
    """Find any portfolio project (featured AI or additional Python) by slug."""
    for project in FEATURED_AI_PROJECTS + ADDITIONAL_PYTHON_PROJECTS:
        if project["slug"] == slug:
            return project
    return None
