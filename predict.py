import argparse
from pathlib import Path

import joblib
import pandas as pd


FEATURES = [
    "H",
    "SF",
    "e",
    "MP",
    "IRS_M-MH",
    "IRS_MH-VH",
    "IRS_VH",
    "Fc_G",
    "Fc_R",
    "Fc_R-G",
]

MODEL_FILES = {
    "rf": Path("models/rf_model.joblib"),
    "xgb": Path("models/xgb_model.joblib"),
    "lgbm": Path("models/lgbm_model.joblib"),
}


def validate_input_frame(frame: pd.DataFrame) -> pd.DataFrame:
    missing = [col for col in FEATURES if col not in frame.columns]
    extra = [col for col in frame.columns if col not in FEATURES]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if extra:
        raise ValueError(f"Unexpected columns found: {extra}")

    return frame[FEATURES].copy()


def run_prediction(model_name: str, input_path: Path) -> pd.DataFrame:
    model = joblib.load(MODEL_FILES[model_name])
    frame = pd.read_csv(input_path)
    frame = validate_input_frame(frame)
    predictions = model.predict(frame)

    result = frame.copy()
    result["prediction"] = predictions
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run prediction using the trained CFRD models."
    )
    parser.add_argument(
        "--model",
        choices=sorted(MODEL_FILES),
        required=True,
        help="Model to use: rf, xgb, or lgbm.",
    )
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to a CSV file containing the required input columns.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional path to save prediction results as CSV.",
    )

    args = parser.parse_args()
    result = run_prediction(args.model, args.input)

    if args.output:
        result.to_csv(args.output, index=False)
        print(f"Predictions saved to: {args.output}")
    else:
        print(result.to_csv(index=False))


if __name__ == "__main__":
    main()

