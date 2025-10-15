import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    """Load CSV dataset"""
    df = pd.read_csv(path)
    print(f"✅ Loaded dataset with {len(df)} rows and {len(df.columns)} columns.")
    return df
