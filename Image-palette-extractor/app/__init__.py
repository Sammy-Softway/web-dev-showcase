import os

from flask import Flask
from dotenv import load_dotenv
from pathlib import Path

from app.services.image_loader import MAX_FILE_SIZE_BYTES
from app.routes import main_bp


def create_app() -> Flask:
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(dotenv_path=env_path)

    app = Flask(__name__)
    secret_key = os.getenv("SECRET_KEY")
    if not secret_key:
        raise RuntimeError("SECRET_KEY is not set in environment variables.")
    app.config["SECRET_KEY"] = secret_key

    app.config["DEBUG"] = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE_BYTES
    app.register_blueprint(main_bp)

    return app
