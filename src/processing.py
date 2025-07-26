import pandas as pd

def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    df.fillna(0, inplace=True)
    return df

def feature_engineering(df):
    df = pd.get_dummies(df, drop_first=True)

    corr_matrix = df.corr()
    price_corr = corr_matrix['price'].sort_values(ascending=False)
    high_corr_features = price_corr[abs(price_corr) > 0.99].index.tolist()
    high_corr_features = [col for col in high_corr_features if col != 'price']
    df_clean = df.drop(columns=high_corr_features)
    
    return df_clean
