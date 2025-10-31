from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.routes import all_blueprints

def create_app():
    """Application factory for creating the Flask app instance."""
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS for frontend (React, etc.)
    CORS(app)

    # Register Blueprints
    for bp in all_blueprints:
        app.register_blueprint(bp)

    # Default route for health check
    @app.route("/")
    def index():
        return {"message": "Medical Store Backend is running!"}, 200

    return app
