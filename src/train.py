import os
import sqlite3
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

conn = sqlite3.connect("data/maintenance.db")
df = pd.read_sql_query("SELECT * FROM machine_data", conn)
conn.close()

# 2. Features (X) und Zielvariable (y) sauber trennen
# Wichtig: UDI, Product ID (IDs) und TWF/HDF/PWF/OSF/RNF werden nicht berücksichtigt damit kein Data leakage auftritt
cat_features = ["Type"]
num_features = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

X = df[cat_features + num_features]
y = df["Machine failure"]

# 3. Trainings- und Testdaten trennen (stratify hält das 3,4%-Verhältnis in beiden Teilen gleich)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Pipeline bauen: Vorverarbeitung + Random Forest in einem Objekt
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features),
        ("num", "passthrough", num_features),
    ]
)

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=200,
                class_weight="balanced",
                random_state=42,
            ),
        ),
    ]
)
# 5. Modell  wird hier trainiert 
pipeline.fit(X_train, y_train)

# 6. Der selbe Schritt auf Testdaten anwenden ! 
y_pred = pipeline.predict(X_test)

print("=== Confusion Matrix ===")
print(confusion_matrix(y_test, y_pred))
print("\n=== Classification Report ===")
print(classification_report(y_test, y_pred, digits=3))

# 7. Fertige Pipeline für die spätere Streamlit-App speichern
os.makedirs("models", exist_ok=True)
joblib.dump(pipeline, "models/model.joblib")
print("Fertig! Modell gespeichert unter models/model.joblib")