# =========================================
# Hyperparameter Tuning
# =========================================

import pandas as pd

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import mean_absolute_error, r2_score

from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor


# -------------------------------
# Load Data
# -------------------------------
def load_data(path):
    return pd.read_csv(path)


# -------------------------------
# Preprocessing
# -------------------------------
def preprocess(df):
    
    if "timestamp" in df.columns:
        df = df.drop(columns=["timestamp"])
    
    if "demand_supply_ratio" in df.columns:
        df = df.drop(columns=["demand_supply_ratio"])
    
    df = pd.get_dummies(df, columns=["zone_type", "weather"], drop_first=True)
    
    X = df.drop(columns=["surge_multiplier"])
    y = df["surge_multiplier"]
    
    return X, y


# -------------------------------
# Random Forest Tuning
# -------------------------------
def tune_rf(X_train, y_train):
    
    model = RandomForestRegressor(random_state=42)
    
    param_grid = {
        "n_estimators": [100, 200],
        "max_depth": [None, 10, 20],
        "min_samples_split": [2, 5],
        "min_samples_leaf": [1, 2]
    }
    
    grid = GridSearchCV(
        model, param_grid,
        cv=3,
        scoring="r2",
        n_jobs=-1,
        verbose=1
    )
    
    grid.fit(X_train, y_train)
    
    print("\n🔥 RF Best Params:", grid.best_params_)
    
    return grid.best_estimator_


# -------------------------------
# XGBoost Tuning
# -------------------------------
def tune_xgb(X_train, y_train):
    
    model = XGBRegressor(random_state=42, verbosity=0)
    
    param_grid = {
        "n_estimators": [100, 200],
        "max_depth": [3, 6],
        "learning_rate": [0.05, 0.1],
        "subsample": [0.8, 1.0],
        "colsample_bytree": [0.8, 1.0]
    }
    
    grid = GridSearchCV(
        model, param_grid,
        cv=3,
        scoring="r2",
        n_jobs=-1,
        verbose=1
    )
    
    grid.fit(X_train, y_train)
    
    print("\n🔥 XGB Best Params:", grid.best_params_)
    
    return grid.best_estimator_


# -------------------------------
# Evaluate
# -------------------------------
def evaluate(model, X_test, y_test, name):
    
    preds = model.predict(X_test)
    
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    
    print(f"\n📊 {name}")
    print("MAE:", round(mae, 3))
    print("R2:", round(r2, 3))


# -------------------------------
# MAIN
# -------------------------------
if __name__ == "__main__":
    
    df = load_data("data/simulated_ride_data.csv")
    X, y = preprocess(df)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    best_rf = tune_rf(X_train, y_train)
    best_xgb = tune_xgb(X_train, y_train)
    
    evaluate(best_rf, X_test, y_test, "RandomForest Tuned")
    evaluate(best_xgb, X_test, y_test, "XGBoost Tuned")