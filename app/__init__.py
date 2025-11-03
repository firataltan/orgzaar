import logging
import os
from flask import Flask


def configure_logging(app: Flask) -> None:
    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    app.logger.setLevel(level)
    app.logger.debug("Logging configured with level %s", level_name)


def create_app() -> Flask:
    app = Flask(__name__)

    # Basic config (extend as needed)
    app.config.setdefault("JSON_SORT_KEYS", False)

    # Logging
    configure_logging(app)

    # Blueprints
    from .api import api_bp
    app.register_blueprint(api_bp, url_prefix="/api/v1")

    @app.route("/health", methods=["GET"])
    def health_check():
        return {"status": "ok"}, 200

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))


