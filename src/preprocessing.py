import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Simple cleaning: drop missing values & duplicates"""
    df = df.drop_duplicates()
    df = df.dropna()
    return df
