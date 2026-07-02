import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from data_ingestion import load_data
from logger import update_train_log

MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

def train_models():
    """Trains a baseline and an advanced model, compares them, and saves the best."""
    df = load_data()
    
    # We will predict revenue based on views and duration.
    # For a specific country, we would filter, but here we train one model for simplicity,
    # or a model that uses country as a feature. Let's use One-Hot Encoding for country.
    
    df_encoded = pd.get_dummies(df, columns=['country'], drop_first=False)
    X = df_encoded.drop('revenue', axis=1)
    y = df_encoded['revenue']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 1. Baseline Model
    baseline = DummyRegressor(strategy='mean')
    baseline.fit(X_train, y_train)
    base_preds = baseline.predict(X_test)
    base_rmse = mean_squared_error(y_test, base_preds, squared=False)
    
    # 2. Advanced Model
    rf = RandomForestRegressor(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_preds = rf.predict(X_test)
    rf_rmse = mean_squared_error(y_test, rf_preds, squared=False)
    
    print(f"Baseline RMSE: {base_rmse}")
    print(f"Random Forest RMSE: {rf_rmse}")
    
    # Save the best model
    best_model = rf if rf_rmse < base_rmse else baseline
    model_path = os.path.join(MODEL_DIR, 'best_model.joblib')
    joblib.dump(best_model, model_path)
    
    # Save feature names for prediction
    joblib.dump(list(X.columns), os.path.join(MODEL_DIR, 'features.joblib'))
    
    update_train_log('RandomForest vs Baseline', {'base_rmse': base_rmse, 'rf_rmse': rf_rmse}, 'SUCCESS')
    return {'base_rmse': base_rmse, 'rf_rmse': rf_rmse}

def model_predict(country, views, duration):
    """Loads the model and makes a prediction."""
    model_path = os.path.join(MODEL_DIR, 'best_model.joblib')
    features_path = os.path.join(MODEL_DIR, 'features.joblib')
    
    if not os.path.exists(model_path):
        train_models()
        
    model = joblib.load(model_path)
    features = joblib.load(features_path)
    
    # Create input dictionary
    input_data = {f: 0 for f in features}
    input_data['views'] = views
    input_data['duration'] = duration
    
    if f'country_{country}' in input_data:
        input_data[f'country_{country}'] = 1
        
    input_df = pd.DataFrame([input_data])
    prediction = model.predict(input_df)[0]
    return prediction

if __name__ == "__main__":
    train_models()
