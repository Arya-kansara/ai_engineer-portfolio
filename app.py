"""Flask application factory and entry point."""

from __future__ import annotations

import os
from datetime import datetime, timezone
from flask import Flask, render_template

from config import get_config, ProductionConfig
from routes.public import public_bp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def create_app(env_name: str | None = None) -> Flask:
    """Create and configure the Flask application instance."""
    app = Flask(
        __name__,
        template_folder=os.path.join(BASE_DIR, "templates"),
        static_folder=os.path.join(BASE_DIR, "static"),
    )
    config_cls = get_config(env_name)
    app.config.from_object(config_cls)

    if config_cls is ProductionConfig:
        from werkzeug.middleware.proxy_fix import ProxyFix
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)

    app.register_blueprint(public_bp)

    @app.context_processor
    def inject_globals() -> dict:
        return {
            "current_year": datetime.now(timezone.utc).year,
            "app_name": app.config["APP_NAME"],
        }

    @app.after_request
    def apply_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        return response

    @app.errorhandler(404)
    def page_not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(_error):
        return render_template("errors/500.html"), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=app.config.get("DEBUG", False))
