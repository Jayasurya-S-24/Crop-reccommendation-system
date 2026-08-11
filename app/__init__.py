from flask import Flask, jsonify
from flask_cors import CORS

from .config import Config
from .extensions import db, jwt


def create_app():

    app = Flask(__name__)

    # --------------------------------
    # Configuration
    # --------------------------------
    app.config.from_object(Config)

    # --------------------------------
    # Initialize Extensions
    # --------------------------------
    db.init_app(app)
    jwt.init_app(app)

    # --------------------------------
    # CORS
    # --------------------------------
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": "*"
            }
        }
    )

    # ================================================
    # BASIC TEST ROUTES
    # ================================================

    @app.route("/", methods=["GET"])
    def home():

        return jsonify({
            "success": True,
            "message": "Automatic Crop Recommendation API is running",
            "status": "online"
        }), 200

    @app.route("/health", methods=["GET"])
    def health():

        return jsonify({
            "success": True,
            "message": "Backend is healthy",
            "database": "configured"
        }), 200

    # ================================================
    # IMPORT MODELS
    # ================================================

    from .models.user import User
    from .models.prediction import Prediction

    # ================================================
    # CREATE DATABASE TABLES
    # ================================================

    with app.app_context():

        try:
            db.create_all()
            print("Database tables created successfully.")

        except Exception as e:
            print("Database connection error:", e)
            print("Switching database URI to local SQLite...")
            app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///crop_recommendation.db"
            db.engine.dispose()
            db.create_all()
            print("SQLite database initialized successfully.")

    # ================================================
    # REGISTER BLUEPRINTS
    # ================================================

    try:

        from .routes.auth_routes import auth_bp

        app.register_blueprint(
            auth_bp,
            url_prefix="/api/auth"
        )

        print("Auth routes registered.")

    except Exception as e:

        print("Auth routes could not be registered:")
        print(e)

    try:

        from .routes.recommendation_routes import recommendation_bp

        app.register_blueprint(
            recommendation_bp,
            url_prefix="/api/recommendation"
        )

        print("Recommendation routes registered.")

    except Exception as e:

        print("Recommendation routes could not be registered:")
        print(e)


    try:

        from .routes.chatbot_routes import chatbot_bp

        app.register_blueprint(
            chatbot_bp,
            url_prefix="/api/chatbot"
        )

        print("Chatbot routes registered.")

    except Exception as e:

        print("Chatbot routes could not be registered:")
        print(e)

    # ================================================
    # 404 ERROR HANDLER
    # ================================================

    @app.errorhandler(404)
    def not_found(error):

        return jsonify({
            "success": False,
            "error": "Endpoint not found.",
            "available_endpoints": [
                "/",
                "/health",
                "/api/auth",
                "/api/recommendation",
                "/api/chatbot"
            ]
        }), 404

    # ================================================
    # 500 ERROR HANDLER
    # ================================================

    @app.errorhandler(500)
    def internal_error(error):

        return jsonify({
            "success": False,
            "error": "Internal server error."
        }), 500

    return app