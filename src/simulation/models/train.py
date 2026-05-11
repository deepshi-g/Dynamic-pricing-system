
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score


# -------------------------------
# Load Data
# -------------------------------
def load_data(path):
    df = pd.read_csv(path)
    return df


# -------------------------------
# Preprocessing
# -------------------------------
def preprocess(df):
    
    # Drop timestamp only if it exists
    if "timestamp" in df.columns:
        df = df.drop(columns=["timestamp"])
    
    # Encode categorical variables
    df = pd.get_dummies(df, columns=["zone_type", "weather"], drop_first=True)
    
    # Features and target
    X = df.drop(columns=["surge_multiplier"])
    y = df["surge_multiplier"]
    
    return X, y


# -------------------------------
# Models
# -------------------------------
def get_models():
    return {
        "LinearRegression": LinearRegression(),
        "RandomForest": RandomForestRegressor(random_state=42)
    }


# -------------------------------
# Train & Evaluate
# -------------------------------
def train_and_evaluate(X_train, X_test, y_train, y_test):
    
    models = get_models()
    
    for name, model in models.items():
        
        print(f"\n🔹 Training {name}...")
        
        model.fit(X_train, y_train)
        
        preds = model.predict(X_test)
        
        mae = mean_absolute_error(y_test, preds)
        r2 = r2_score(y_test, preds)
        
        print(f"{name} MAE:", round(mae, 3))
        print(f"{name} R2:", round(r2, 3))


# -------------------------------
# Pipeline
# -------------------------------
def run_training_pipeline():
    
    # Use relative path (IMPORTANT)
    df = load_data("data/simulated_ride_data.csv")
    
    X, y = preprocess(df)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    train_and_evaluate(X_train, X_test, y_train, y_test)


# -------------------------------
# Run
# -------------------------------
if __name__ == "__main__":
    run_training_pipeline()