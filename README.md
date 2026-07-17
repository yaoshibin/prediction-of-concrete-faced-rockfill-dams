# Prediction of Concrete-Faced Rockfill Dams

This repository provides the trained machine learning models associated with the manuscript on prediction for concrete-faced rockfill dams (CFRDs). The repository is intended to support practical reuse of the published models and to improve reproducibility at the inference stage.

The original training dataset is not distributed here because it is not publicly shareable. Instead, this repository releases the trained model artifacts, a command-line inference script, and a Streamlit application for interactive prediction.

## Contents

- Trained `Joblib` model files
- Command-line prediction script
- Streamlit-based web application
- Sample input file
- Model metadata and hyperparameter summary

## Repository Structure

```text
.
├── app.py
├── model_metadata.json
├── models/
│   ├── lgbm_model.joblib
│   ├── rf_model.joblib
│   └── xgb_model.joblib
├── predict.py
├── requirements.txt
├── reviewer_response_draft.md
├── run_app.bat
└── sample_input.csv
```

## Models Included

Three trained regression models are provided:

- `rf_model.joblib`: Random Forest Regressor
- `xgb_model.joblib`: XGBoost Regressor
- `lgbm_model.joblib`: LightGBM Regressor

All three models use the same 10 input features:

1. `H`
2. `SF`
3. `e`
4. `MP`
5. `IRS_M-MH`
6. `IRS_MH-VH`
7. `IRS_VH`
8. `Fc_G`
9. `Fc_R`
10. `Fc_R-G`

These variables must be prepared exactly as defined in the manuscript, including the same physical meaning, units, preprocessing rules, and encoding scheme.

## Requirements

Recommended environment:

- Python 3.10 or later
- `scikit-learn==1.6.1`

Install dependencies:

```bash
pip install -r requirements.txt
```

Note: the Random Forest artifact was serialized from a `scikit-learn 1.6.1` environment, so that version is recommended for the most stable loading behavior.

## Command-Line Usage

Run prediction on the provided sample input:

```bash
python predict.py --model rf --input sample_input.csv
python predict.py --model xgb --input sample_input.csv
python predict.py --model lgbm --input sample_input.csv
```

Save predictions to a CSV file:

```bash
python predict.py --model rf --input sample_input.csv --output predictions.csv
```

## Streamlit Application

Launch the local web app:

```bash
streamlit run app.py
```

On Windows, you can also start it by double-clicking:

```text
run_app.bat
```

The app supports:

- single-sample manual input
- batch prediction from uploaded CSV files
- download of prediction results

## Input File Format

The input CSV file must contain all 10 required columns with exactly the following names:

```text
H,SF,e,MP,IRS_M-MH,IRS_MH-VH,IRS_VH,Fc_G,Fc_R,Fc_R-G
```

An example is provided in `sample_input.csv`.

## Notes on Encoded Variables

The following columns are one-hot encoded categorical indicators:

- `IRS_M-MH`
- `IRS_MH-VH`
- `IRS_VH`
- `Fc_G`
- `Fc_R`
- `Fc_R-G`

For a valid row, the category encoding should remain consistent with the manuscript. In typical use:

- one `IRS_*` column should be `1`
- one `Fc_*` column should be `1`

## Metadata

The file `model_metadata.json` contains a compact summary of:

- model file names
- model classes
- feature names
- key hyperparameter settings

## Reproducibility Scope

This repository supports reproducibility of model deployment and prediction, not full retraining from raw data. Because the original database is not publicly available, users can reproduce the published inference workflow only to the extent that new input samples are prepared according to the same feature definitions and encoding rules used in the manuscript.

## Citation

If you use these trained models or the inference workflow in academic work, please cite the associated manuscript.

## Contact

For questions about feature definitions, interpretation of variables, or manuscript-related details, please refer to the paper and supplementary materials.
