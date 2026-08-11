from datetime import datetime

from ..extensions import db


class Prediction(db.Model):

    __tablename__ = "predictions"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    temperature = db.Column(
        db.Float,
        nullable=False
    )

    rainfall = db.Column(
        db.Float,
        nullable=False
    )

    humidity = db.Column(
        db.Float,
        nullable=False
    )

    soil_ph = db.Column(
        db.Float,
        nullable=False
    )

    recommended_crop = db.Column(
        db.String(100),
        nullable=False
    )

    model_used = db.Column(
        db.String(50),
        nullable=True
    )

    confidence = db.Column(
        db.Float,
        nullable=True,
        default=0.0
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __init__(
        self,
        user_id=None,
        temperature=None,
        rainfall=None,
        humidity=None,
        soil_ph=None,
        recommended_crop=None,
        model_used=None,
        confidence=None,
        **kwargs
    ):
        super().__init__(**kwargs)
        if user_id is not None:
            self.user_id = user_id
        if temperature is not None:
            self.temperature = temperature
        if rainfall is not None:
            self.rainfall = rainfall
        if humidity is not None:
            self.humidity = humidity
        if soil_ph is not None:
            self.soil_ph = soil_ph
        if recommended_crop is not None:
            self.recommended_crop = recommended_crop
        if model_used is not None:
            self.model_used = model_used
        if confidence is not None:
            self.confidence = confidence

    def to_dict(self):

        return {
            "id": self.id,
            "user_id": self.user_id,
            "temperature": self.temperature,
            "rainfall": self.rainfall,
            "humidity": self.humidity,
            "soil_ph": self.soil_ph,
            "recommended_crop": self.recommended_crop,
            "model_used": self.model_used,
            "confidence": self.confidence,
            "created_at": self.created_at.isoformat()
            if self.created_at else None
        }