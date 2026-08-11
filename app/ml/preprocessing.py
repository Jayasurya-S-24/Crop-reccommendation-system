FEATURES = ["temperature", "humidity", "ph", "rainfall"]
TARGET = "label"


def validate_dataset_columns(df):
    missing = [column for column in FEATURES + [TARGET] if column not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")


def prepare_data(df):
    validate_dataset_columns(df)
    data = df[FEATURES + [TARGET]].copy()
    data = data.dropna()
    return data