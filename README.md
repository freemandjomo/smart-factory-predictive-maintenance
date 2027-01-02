# Smart Factory Predictive Maintenance

End-to-end machine learning pipeline for predicting industrial machine failures using sensor data, SQL-based exploratory analysis, physics-informed feature engineering, and cost-sensitive threshold optimization.

## Business Problem & Objective

Unplanned machine downtime in manufacturing is expensive, while unnecessary preventive inspections waste maintenance capacity. Standard classification accuracy is misleading here because machine failures are rare (~3.4% of observations).

**Core Question:** *At what predicted failure probability does preventive maintenance become economically optimal, given the cost imbalance between a missed failure (False Negative) and a false alarm (False Positive)?*

## Dataset

- **Source:** [AI4I 2020 Predictive Maintenance Dataset (UCI Machine Learning Repository)](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset)
- **Size:** 10,000 observations, 14 columns (machine quality type `L`/`M`/`H`, air & process temperature, rotational speed, torque, tool wear, failure target, and failure mode flags).

## Tech Stack

- **Data Storage & EDA:** SQLite (`sqlite3`), SQL
- **Data Processing:** Python, Pandas, NumPy
- **Machine Learning:** scikit-learn (`Pipeline`, `ColumnTransformer`, `StratifiedKFold`, `RandomForestClassifier`, `HistGradientBoostingClassifier`)
- **Model Persistence:** `joblib`
- **App (optional):** Streamlit *(Zeile entfernen, falls keine `app.py` im Repo ist)*

## Methodology

1. **ETL & SQL Exploration:** Raw CSV data is ingested into a local SQLite database (`data/maintenance.db`) and analyzed via SQL queries (`sql/analysis.sql`) to inspect overall failure rates, failure distributions by product type, and sensor behavior during failures.
2. **Data Leakage Prevention:** Identifier columns (`UDI`, `Product ID`) and post-failure mode indicators (`TWF`, `HDF`, `PWF`, `OSF`, `RNF`) are explicitly excluded from training features, as failure causes are only known *after* a breakdown occurs.
3. **Physics-Based Feature Engineering:**
   - `temp_diff` = Process temperature − Air temperature (heat dissipation indicator)
   - `power_w` = Torque × Rotational speed × $(2\pi / 60)$ (mechanical power in Watts)
   - `wear_torque` = Tool wear × Torque (combined mechanical load & wear)
4. **Model Comparison & Validation:** `RandomForestClassifier` and `HistGradientBoostingClassifier` are evaluated using 5-fold Stratified Cross-Validation with `class_weight="balanced"` on the training split (80/20 stratified train/test split).
5. **Cost-Sensitive Threshold Optimization:** Assuming an unplanned breakdown costs **5,000 € (FN)** and an unnecessary inspection costs **500 € (FP)**, the decision threshold is optimized strictly on out-of-fold training predictions to prevent test set leakage.

## Results (Test Set)

| Iteration | Model | Threshold | Precision (Class 1) | Recall (Class 1) | F1-Score (Class 1) | Est. Maintenance Cost |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Baseline | Random Forest (raw features) | 0.50 | `[z. B. 0.85]` | `0.66` | `[z. B. 0.74]` | `[optional]` |
| Optimized | `[Gewähltes Modell]` + FE | 0.50 | `[Wert]` | `[Wert]` | `[Wert]` | `[Wert] €` |
| Cost-Tuned | `[Gewähltes Modell]` + FE | `[z. B. 0.25]` | `[Wert]` | `[Wert]` | `[Wert]` | `[Wert] €` |

**Key Takeaway:** `[1–2 Sätze zu deinem echten Ergebnis – z. B. wie stark der Recall gestiegen ist und wie viel Euro Kosten auf dem Testset gegenüber dem Standard-Threshold 0.50 eingespart wurden.]`

## Project Structure

```text
smart-factory-predictive-maintenance/
├── data/
│   └── ai4i2020.csv          # Raw dataset (maintenance.db generated locally)
├── sql/
│   └── analysis.sql          # Exploratory SQL queries
├── src/
│   ├── load_to_db.py         # Loads CSV into SQLite
│   ├── run_analysis.py       # Runs SQL exploration queries
│   └── train.py              # Feature engineering, CV, cost-tuning & export
├── models/                   # Saved model artifacts (ignored in Git)
├── requirements.txt
└── README.md
```
*(Falls du `app.py` gebaut hast, hier einfach noch eine Zeile `├── app.py` ergänzen.)*

## How to Run Locally

```bash
# 1. Clone repository & set up virtual environment
git clone <dein-repo-link>
cd smart-factory-predictive-maintenance
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Build SQLite database & run SQL exploration
python src/load_to_db.py
python src/run_analysis.py

# 4. Train and evaluate model
python src/train.py
```

## Limitations & Next Steps

- **Synthetic Data:** The AI4I 2020 dataset is synthetically generated and contains no missing values or sensor noise; real-world industrial telemetry requires significantly more data cleaning and anomaly handling.
- **No Temporal Structure:** The dataset lacks timestamps, meaning time-based train/test splits and concept drift over machine lifecycles cannot be evaluated.
- **Cost Assumptions:** The 5,000 € vs. 500 € cost ratio is an illustrative business assumption and should be calibrated with real maintenance controlling data in production.
- **Potential Extensions:** SHAP value explainability per prediction, interactive cost-slider dashboard in Streamlit, and unit tests for feature engineering.
