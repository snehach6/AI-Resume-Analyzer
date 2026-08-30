import os
import google.genai as genai
from flask import Flask, jsonify
from config import Config
from extensions import db, login_manager
from routes.auth import auth_bp
from routes.main import main_bp

# Initialize Gemini client using API key from environment
client = genai.Client(api_key=Config.GEMINI_API_KEY)

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    # Test route to confirm Gemini client works
    @app.route("/test")
    def test():
        return jsonify({"status": "Gemini client initialized!"})

    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
