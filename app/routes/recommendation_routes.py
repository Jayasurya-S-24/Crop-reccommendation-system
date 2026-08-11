from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from ..extensions import db
from ..models.prediction import Prediction
from ..services.recommendation_service import predict_crop


recommendation_bp = Blueprint(
    "recommendation",
    __name__
)


@recommendation_bp.route(
    "/predict",
    methods=["POST"]
)
@jwt_required()
def recommend():

    try:

        data = request.get_json()

        if not data:

            return jsonify({
                "success": False,
                "error": "Request body is required."
            }), 400

        # -----------------------------------
        # Get input values
        # -----------------------------------

        temperature = data.get("temperature")
        rainfall = data.get("rainfall")
        humidity = data.get("humidity")
        soil_ph = data.get("soil_ph") if data.get("soil_ph") is not None else data.get("ph")

        # -----------------------------------
        # Validate
        # -----------------------------------

        if temperature is None:
            return jsonify({
                "success": False,
                "error": "Temperature is required."
            }), 400

        if rainfall is None:
            return jsonify({
                "success": False,
                "error": "Rainfall is required."
            }), 400

        if humidity is None:
            return jsonify({
                "success": False,
                "error": "Humidity is required."
            }), 400

        if soil_ph is None:
            return jsonify({
                "success": False,
                "error": "Soil pH is required."
            }), 400

        # -----------------------------------
        # Convert to float
        # -----------------------------------

        temperature = float(temperature)
        rainfall = float(rainfall)
        humidity = float(humidity)
        soil_ph = float(soil_ph)

        # -----------------------------------
        # Prediction
        # -----------------------------------

        crop, confidence = predict_crop(
            temperature,
            rainfall,
            humidity,
            soil_ph
        )

        # -----------------------------------
        # Current logged-in user
        # -----------------------------------

        user_id = int(
            get_jwt_identity()
        )

        # -----------------------------------
        # Save prediction
        # -----------------------------------

        prediction = Prediction(
            user_id=user_id,
            temperature=temperature,
            rainfall=rainfall,
            humidity=humidity,
            soil_ph=soil_ph,
            recommended_crop=crop,
            model_used="Best ML Model",
            confidence=confidence
        )

        db.session.add(prediction)

        db.session.commit()

        # -----------------------------------
        # Response
        # -----------------------------------

        res_data = {
            "crop": crop,
            "confidence": confidence,
            "temperature": temperature,
            "rainfall": rainfall,
            "humidity": humidity,
            "soil_ph": soil_ph,
            "ph": soil_ph,
            "model": "Best ML Model",
            "model_name": "Best ML Model",
            "prediction_id": prediction.id
        }

        return jsonify({
            "success": True,
            "message": "Crop recommendation generated successfully.",
            "data": res_data,
            "prediction": res_data
        }), 200

    except ValueError:

        return jsonify({
            "success": False,
            "error": "All input values must be numeric."
        }), 400

    except FileNotFoundError as e:

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

    except Exception as e:

        db.session.rollback()

        print("Prediction error:", e)

        return jsonify({
            "success": False,
            "error": "Prediction failed.",
            "details": str(e)
        }), 500


@recommendation_bp.route("/history", methods=["GET"])
@jwt_required()
def history():
    user_id = int(get_jwt_identity())
    predictions = Prediction.query.filter_by(user_id=user_id).order_by(Prediction.created_at.desc()).all()
    return jsonify({
        "success": True,
        "predictions": [p.to_dict() for p in predictions]
    }), 200