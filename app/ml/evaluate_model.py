from pathlib import Path
import json

import joblib
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from .preprocessing import FEATURES, TARGET, prepare_data
from .train_model import DATASET_PATH, MODEL_PATH


def main():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATASET_PATH}")
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Trained model not found. Run: python -m app.ml.train_model")

    df = pd.read_csv(DATASET_PATH)
    df.columns = [str(c).strip().lower() for c in df.columns]
    data = prepare_data(df)

    model = joblib.load(MODEL_PATH)
    classes = getattr(model, "class_names", None)

    # Recreate the same numeric label mapping used during training.
    labels = sorted(data[TARGET].astype(str).unique().tolist())
    mapping = {label: i for i, label in enumerate(labels)}
    y = data[TARGET].astype(str).map(mapping)

    _, X_test, _, y_test = train_test_split(
        data[FEATURES], y, test_size=0.20, random_state=42, stratify=y
    )
    predictions = model.predict(X_test)

    print("Classification report:")
    print(classification_report(y_test, predictions, zero_division=0))

    matrix = confusion_matrix(y_test, predictions)
    print("Confusion matrix shape:", matrix.shape)

    if classes:
        print("Saved model classes:", classes)


if __name__ == "__main__":
    main()