# =========================================
# Dynamic Pricing - Training with MLflow
# =========================================

import pandas as pd
import mlflow
import mlflow.sklearn

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

from xgboost import XGBRegressor


# =========================================
# MLflow Setup
# =========================================
mlflow.set_tracking_uri("file:./mlruns")
mlflow.set_experiment("dynamic_pricing_project")


# =========================================
# Load Data
# =========================================
def load_data(path):
    return pd.read_csv(path)


# =========================================
# Preprocessing
# =========================================
def preprocess(df):
    
    # Drop unnecessary columns
    if "timestamp" in df.columns:
        df = df.drop(columns=["timestamp"])
    
    # Remove leakage
    if "demand_supply_ratio" in df.columns:
        df = df.drop(columns=["demand_supply_ratio"])
    
    # One-hot encoding
    df = pd.get_dummies(df, columns=["zone_type", "weather"], drop_first=True)
    
    X = df.drop(columns=["surge_multiplier"])
    y = df["surge_multiplier"]
    
    return X, y


# =========================================
# Train + Log Function
# =========================================
def train_and_log_model(name, model, X_train, X_test, y_train, y_test):
    
    with mlflow.start_run(run_name=name):
        
        # -------------------
        # Train
        # -------------------
        model.fit(X_train, y_train)
        
        # -------------------
        # Predict
        # -------------------
        preds = model.predict(X_test)
        
        # -------------------
        # Metrics
        # -------------------
        mae = mean_absolute_error(y_test, preds)
        r2 = r2_score(y_test, preds)
        
        # -------------------
        # Log basic info
        # -------------------
        mlflow.log_param("model_name", name)
        
        # Log only important params (avoid clutter/errors)
        important_params = [
            "n_estimators",
            "max_depth",
            "learning_rate",
            "subsample"
        ]
        
        for param in important_params:
            if param in model.get_params():
                mlflow.log_param(param, model.get_params()[param])
        
        # -------------------
        # Log metrics
        # -------------------
        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("R2", r2)
        
        # -------------------
        # Log + Register model (FIXED)
        # -------------------
        mlflow.sklearn.log_model(
            model,
            artifact_path="model",   # ✅ correct field
            registered_model_name="dynamic_pricing_model",
            input_example=X_train.iloc[:1]  # ✅ avoids schema issues
        )
        
        # -------------------
        # Print results
        # -------------------
        print(f"\n{name} logged")
        print("MAE:", round(mae, 3))
        print("R2:", round(r2, 3))


# =========================================
# Pipeline
# =========================================
def run_pipeline():
    
    # Load data
    df = load_data("data/simulated_ride_data.csv")
    
    # Preprocess
    X, y = preprocess(df)
    
    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # -------------------
    # Models
    # -------------------
    
    rf = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_split=2,
        random_state=42
    )
    
    xgb = XGBRegressor(
        n_estimators=100,
        max_depth=3,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        verbosity=0
    )
    
    # -------------------
    # Train & log
    # -------------------
    
    train_and_log_model("RandomForest", rf, X_train, X_test, y_train, y_test)
    train_and_log_model("XGBoost", xgb, X_train, X_test, y_train, y_test)


# =========================================
# Run
# =========================================
if __name__ == "__main__":
    run_pipeline()