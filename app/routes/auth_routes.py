from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, get_jwt_identity, jwt_required
from sqlalchemy.exc import IntegrityError
from ..models.user import User
from ..services.auth_service import authenticate_user, create_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/signup")
def signup():
    data = request.get_json(silent=True) or {}
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))

    if not name or not email or not password:
        return jsonify({"success": False, "error": "Name, email and password are required."}), 400
    if len(password) < 8:
        return jsonify({"success": False, "error": "Password must contain at least 8 characters."}), 400

    try:
        user = create_user(name, email, password)
    except ValueError as exc:
        return jsonify({"success": False, "error": str(exc)}), 409
    except IntegrityError:
        from ..extensions import db
        db.session.rollback()
        return jsonify({"success": False, "error": "Email is already registered."}), 409

    return jsonify({"success": True, "message": "Account created successfully.", "user": user.to_dict()}), 201


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    user = authenticate_user(str(data.get("email", "")), str(data.get("password", "")))
    if not user:
        return jsonify({"success": False, "error": "Invalid email or password."}), 401

    token = create_access_token(identity=str(user.id))
    return jsonify({"success": True, "token": token, "user": user.to_dict()})


@auth_bp.get("/me")
@jwt_required()
def me():
    user = User.query.get(int(get_jwt_identity()))
    if not user:
        return jsonify({"success": False, "error": "User not found."}), 404
    return jsonify({"success": True, "user": user.to_dict()})


@auth_bp.post("/logout")
@jwt_required()
def logout():
    # JWTs are stateless. Client removes the token.
    return jsonify({"success": True, "message": "Logged out successfully."})