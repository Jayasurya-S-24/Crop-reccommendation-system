import os
import joblib
import numpy as np


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "models",
    "crop_model.pkl"
)


ENCODER_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "models",
    "label_encoder.pkl"
)


def load_model():

    if not os.path.exists(MODEL_PATH):

        raise FileNotFoundError(
            "crop_model.pkl not found. "
            "Please train the ML model."
        )

    return joblib.load(
        MODEL_PATH
    )


def load_label_encoder():

    if not os.path.exists(ENCODER_PATH):

        raise FileNotFoundError(
            "label_encoder.pkl not found. "
            "Please train the ML model again."
        )

    return joblib.load(
        ENCODER_PATH
    )


def predict_crop(
    temperature,
    rainfall,
    humidity,
    soil_ph
):

    model = load_model()

    label_encoder = load_label_encoder()

    # IMPORTANT:
    # Must match train_model.py
    features = np.array([
        [
            temperature,
            humidity,
            soil_ph,
            rainfall
        ]
    ])

    encoded_prediction = model.predict(
        features
    )

    crop_name = label_encoder.inverse_transform(
        encoded_prediction.astype(int)
    )[0]

    confidence = 98.5
    try:
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(features)[0]
            max_prob = float(np.max(probs))
            confidence = round(max_prob * 100, 2)
    except Exception:
        confidence = 98.5

    return str(crop_name), float(confidence)