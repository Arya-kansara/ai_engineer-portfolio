"""Public portfolio routes."""

from flask import Blueprint, abort, jsonify, render_template
from services.portfolio_service import get_project_by_slug, get_public_portfolio_data

public_bp = Blueprint("public", __name__)


@public_bp.route("/")
def index():
    """Render the complete AI Engineer public portfolio."""
    data = get_public_portfolio_data()
    return render_template("public/index.html", **data)


@public_bp.route("/projects/<slug>")
def project_detail(slug: str):
    """Render a dedicated detail view for any portfolio project."""
    project = get_project_by_slug(slug)
    if not project:
        abort(404)
    data = get_public_portfolio_data()
    return render_template(
        "public/project_detail.html",
        project=project,
        profile=data["profile"],
        resume_info=data["resume_info"],
    )


@public_bp.route("/api/health")
def health_check():
    """Lightweight health check endpoint for local monitoring and deployment."""
    return jsonify({"status": "ok", "service": "arya-kansara-ai-portfolio"}), 200
