import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# pyrefly: ignore [missing-import]
from xgboost import XGBClassifier


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "Crop_recommendation.csv"
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "crop_model.pkl"
)

ENCODER_PATH = os.path.join(
    MODEL_DIR,
    "label_encoder.pkl"
)


# ============================================================
# CREATE MODEL DIRECTORY
# ============================================================

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)


# ============================================================
# LOAD DATASET
# ============================================================

print("=" * 60)
print("AUTOMATIC CROP RECOMMENDATION - MODEL TRAINING")
print("=" * 60)

print("\nLoading dataset...")

df = pd.read_csv(DATASET_PATH)

print(
    f"Dataset loaded successfully: {df.shape}"
)

print("\nColumns:")
print(df.columns.tolist())


# ============================================================
# FEATURES
# ============================================================

# IMPORTANT:
# Your website only accepts these 4 values.

FEATURE_COLUMNS = [
    "temperature",
    "humidity",
    "ph",
    "rainfall"
]

TARGET_COLUMN = "label"


X = df[FEATURE_COLUMNS]
y = df[TARGET_COLUMN]


# ============================================================
# ENCODE CROP NAMES
# ============================================================

print("\nEncoding crop names...")

label_encoder = LabelEncoder()

y_encoded = label_encoder.fit_transform(y)


print("\nCrop mapping:")

for number, crop in enumerate(
    label_encoder.classes_
):

    print(
        f"{number} -> {crop}"
    )


# ============================================================
# SAVE LABEL ENCODER
# ============================================================

joblib.dump(
    label_encoder,
    ENCODER_PATH
)

print(
    f"\nLabel encoder saved to:\n{ENCODER_PATH}"
)


# ============================================================
# TRAIN TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y_encoded,

    test_size=0.2,

    random_state=42,

    stratify=y_encoded
)


print("\nTraining samples:", len(X_train))
print("Testing samples :", len(X_test))


# ============================================================
# SVM MODEL
# ============================================================

print("\n" + "=" * 60)
print("Training SVM...")
print("=" * 60)


svm_model = Pipeline([

    (
        "scaler",
        StandardScaler()
    ),

    (
        "classifier",
        SVC(
            kernel="rbf",
            C=10,
            gamma="scale"
        )
    )
])


svm_model.fit(
    X_train,
    y_train
)


svm_predictions = svm_model.predict(
    X_test
)


svm_accuracy = accuracy_score(
    y_test,
    svm_predictions
)


print(
    f"SVM Accuracy: {svm_accuracy:.4f}"
)


# ============================================================
# XGBOOST MODEL
# ============================================================

print("\n" + "=" * 60)
print("Training XGBoost...")
print("=" * 60)


xgb_model = XGBClassifier(

    n_estimators=300,

    max_depth=6,

    learning_rate=0.05,

    subsample=0.8,

    colsample_bytree=0.8,

    objective="multi:softmax",

    num_class=len(
        label_encoder.classes_
    ),

    eval_metric="mlogloss",

    random_state=42
)


xgb_model.fit(
    X_train,
    y_train
)


xgb_predictions = xgb_model.predict(
    X_test
)


xgb_accuracy = accuracy_score(
    y_test,
    xgb_predictions
)


print(
    f"XGBoost Accuracy: {xgb_accuracy:.4f}"
)


# ============================================================
# SELECT BEST MODEL
# ============================================================

print("\n" + "=" * 60)
print("MODEL COMPARISON")
print("=" * 60)

print(
    f"SVM Accuracy     : {svm_accuracy:.4f}"
)

print(
    f"XGBoost Accuracy : {xgb_accuracy:.4f}"
)


if xgb_accuracy >= svm_accuracy:

    best_model = xgb_model

    best_model_name = "XGBoost"

    best_accuracy = xgb_accuracy

else:

    best_model = svm_model

    best_model_name = "SVM"

    best_accuracy = svm_accuracy


print(
    f"\nBest Model: {best_model_name}"
)

print(
    f"Best Accuracy: {best_accuracy:.4f}"
)


# ============================================================
# SAVE BEST MODEL
# ============================================================

joblib.dump(
    best_model,
    MODEL_PATH
)


print(
    f"\nModel saved successfully to:\n{MODEL_PATH}"
)

print("\nTraining completed successfully.")

print("=" * 60)