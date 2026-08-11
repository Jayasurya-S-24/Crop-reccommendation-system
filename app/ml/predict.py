import os
import joblib
import numpy as np


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "crop_model.pkl"
)

ENCODER_PATH = os.path.join(
    BASE_DIR,
    "models",
    "label_encoder.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

def load_model():

    if not os.path.exists(MODEL_PATH):

        raise FileNotFoundError(
            f"Model not found:\n{MODEL_PATH}\n\n"
            "Please train the model first."
        )

    return joblib.load(
        MODEL_PATH
    )


# ============================================================
# LOAD LABEL ENCODER
# ============================================================

def load_label_encoder():

    if not os.path.exists(ENCODER_PATH):

        raise FileNotFoundError(
            f"Label encoder not found:\n{ENCODER_PATH}\n\n"
            "Please train the model again."
        )

    return joblib.load(
        ENCODER_PATH
    )


# ============================================================
# PREDICT CROP
# ============================================================

def predict_crop(
    temperature,
    rainfall,
    humidity,
    soil_ph
):

    # Load trained model
    model = load_model()

    # Load label encoder
    label_encoder = load_label_encoder()

    # IMPORTANT:
    # Same feature order used during training
    features = np.array([
        [
            temperature,
            humidity,
            soil_ph,
            rainfall
        ]
    ])

    # Model prediction
    encoded_prediction = model.predict(
        features
    )

    # Convert encoded number to crop name
    crop_name = label_encoder.inverse_transform(
        encoded_prediction.astype(int)
    )[0]

    return crop_name


# ============================================================
# COMMAND LINE TEST
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 60)
    print("AUTOMATIC CROP RECOMMENDATION")
    print("=" * 60)

    print("\nEnter the following values:\n")

    try:

        temperature = float(
            input("Enter Temperature (°C): ")
        )

        rainfall = float(
            input("Enter Rainfall (mm): ")
        )

        humidity = float(
            input("Enter Humidity (%): ")
        )

        soil_ph = float(
            input("Enter Soil pH: ")
        )

        print("\nPredicting crop...\n")

        crop = predict_crop(

            temperature,

            rainfall,

            humidity,

            soil_ph
        )

        print("=" * 60)

        print(
            f"Recommended Crop: {crop}"
        )

        print("=" * 60)

    except ValueError:

        print(
            "\nERROR: Please enter valid numeric values."
        )

    except Exception as e:

        print(
            f"\nERROR: {e}"
        )