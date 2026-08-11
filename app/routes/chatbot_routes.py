from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from ..services.chatbot_service import ask_chatbot

chatbot_bp = Blueprint("chatbot", __name__)


@chatbot_bp.post("/chat")
@jwt_required()
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({"success": False, "error": "Message is required."}), 400
    if len(message) > 4000:
        return jsonify({"success": False, "error": "Message is too long."}), 400

    try:
        response = ask_chatbot(message)
        return jsonify({"success": True, "response": response})
    except Exception as exc:
        return jsonify({"success": False, "error": str(exc)}), 502