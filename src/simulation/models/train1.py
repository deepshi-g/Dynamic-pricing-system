# =========================================
# Basic Model Training (FIXED VERSION)
# =========================================

import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor


# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("data/simulated_ride_data.csv")


# -------------------------------
# Preprocessing
# -------------------------------
if "timestamp" in df.columns:
    df = df.drop(columns=["timestamp"])

if "demand_supply_ratio" in df.columns:
    df = df.drop(columns=["demand_supply_ratio"])

df = pd.get_dummies(df, columns=["zone_type", "weather"], drop_first=True)

X = df.drop(columns=["surge_multiplier"])
y = df["surge_multiplier"]


# -------------------------------
# Train-test split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# -------------------------------
# Models
# -------------------------------
models = {
    "LinearRegression": LinearRegression(),
    "Ridge": Ridge(alpha=1.0),
    "Lasso": Lasso(alpha=0.01),
    "RandomForest": RandomForestRegressor(random_state=42)
}


# -------------------------------
# Track best model
# -------------------------------
best_model = None
best_r2 = -1


# -------------------------------
# Train & Evaluate
# -------------------------------
for name, model in models.items():
    
    print(f"\n🔹 Training {name}...")
    
    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    
    print(f"{name} MAE:", round(mae, 3))
    print(f"{name} R2:", round(r2, 3))
    
    # Save best model
    if r2 > best_r2:
        best_r2 = r2
        best_model = model


# -------------------------------
# Save Best Model
# -------------------------------
os.makedirs("models", exist_ok=True)

joblib.dump(best_model, "models/model.pkl")

print("\n✅ Best model saved successfully!")
print("🏆 Best R2 score:", round(best_r2, 3))