import pandas as pd
import numpy as np
import mlflow.sklearn
from processing import load_and_clean_data, feature_engineering

def predict(data_path, model_uri="models:/HousingPrice_RF_Model/Production"):
    df = load_and_clean_data(data_path)
    df_clean = feature_engineering(df)

    X = df_clean.drop('price', axis=1)
    y_actual_price = df_clean['price']

    # Load registered model
    model = mlflow.sklearn.load_model(model_uri)

    # Predict
    y_pred_log = model.predict(X)
    y_pred_price = np.exp(y_pred_log)

    # Result DataFrame
    results_df = X.copy()
    results_df['Actual Price'] = y_actual_price.values
    results_df['Predicted Price'] = y_pred_price

    print(results_df[['Actual Price', 'Predicted Price']].head(20))

    results_df.to_csv("housing_predictions.csv", index=False)
    print("✅ Predictions completed and saved to housing_predictions.csv")

if __name__ == "__main__":
    predict("Housing.csv")
