import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import mlflow
import mlflow.sklearn

from processing import load_and_clean_data, feature_engineering
import azureml.mlflow
from azureml.core import Workspace

# Load Azure ML workspace using config.json
ws = Workspace.from_config()

# Set MLflow tracking URI to Azure ML
mlflow.set_tracking_uri(ws.get_mlflow_tracking_uri())

print("Current tracking URI:", mlflow.get_tracking_uri())

def train_model(data_path):
    df = load_and_clean_data(data_path)
    df_clean = feature_engineering(df)

    X = df_clean.drop('price', axis=1)
    y = np.log(df_clean['price'])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    param_dist = {
        'n_estimators': [100, 200, 300],
        'max_depth': [None, 10, 20, 30],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4],
        'max_features': ['sqrt', 'log2', None]
    }

    rf = RandomForestRegressor(random_state=42, n_jobs=-1)
    random_search = RandomizedSearchCV(
        rf,
        param_distributions=param_dist,
        n_iter=15,
        cv=5,
        verbose=2,
        random_state=42,
        n_jobs=-1,
        scoring='neg_root_mean_squared_error'
    )

    mlflow.set_experiment("Housing_RF_Experiment")

    with mlflow.start_run(run_name="RF_Tuning"):
        random_search.fit(X_train, y_train)
        best_rf = random_search.best_estimator_
        y_pred = best_rf.predict(X_test)

        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)

        mlflow.log_params(random_search.best_params_)
        mlflow.log_metric("rmse", rmse)
        mlflow.log_metric("r2", r2)

        mlflow.sklearn.log_model(
            sk_model=best_rf,
            artifact_path="random_forest_model",
            registered_model_name="HousingPrice_RF_Model"
        )

        print(f"✅ Best Parameters: {random_search.best_params_}")
        print(f"✅ RMSE: {rmse:.4f}, R²: {r2:.4f}")
        print("✅ Model registered in MLflow.")

if __name__ == "__main__":
    train_model("../data/housing.csv")
    
