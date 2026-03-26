"""
data_cleaner.py
================
Cleans the real Kaggle CPU metrics dataset:
- Removes null rows
- Fixes outliers (CPU > 100%, Temp > 100°C, Power > 500W)
- Sorts by timestamp
- Saves cleaned CSV
"""

import pandas as pd

INPUT_FILE  = "unclean_cpu_metrics.csv"
OUTPUT_FILE = "metrics_clean.csv"

def clean_data():
    df = pd.read_csv(INPUT_FILE)
    original_count = len(df)
    print(f"📥 Loaded {original_count} records from {INPUT_FILE}")

    # Step 1: Parse timestamps, drop unparseable
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
    ts_dropped = df['Timestamp'].isnull().sum()
    df = df.dropna(subset=['Timestamp'])
    print(f"🗑️  Dropped {ts_dropped} rows with invalid timestamps")

    # Step 2: Drop rows with nulls in key metric columns
    key_cols = ['CPU Usage (%)', 'CPU Temperature (°C)', 'Clock Speed (GHz)',
                'Cache Miss Rate (%)', 'Power Consumption (W)']
    before = len(df)
    df = df.dropna(subset=key_cols)
    null_dropped = before - len(df)
    print(f"🗑️  Dropped {null_dropped} rows with null metric values")

    # Step 3: Remove outliers
    outlier_mask = (
        (df['CPU Usage (%)']          > 100) |
        (df['CPU Usage (%)']          < 0)   |
        (df['CPU Temperature (°C)']   > 100) |
        (df['CPU Temperature (°C)']   < 20)  |
        (df['Power Consumption (W)']  > 500)
    )
    outlier_count = outlier_mask.sum()
    df = df[~outlier_mask]
    print(f"🗑️  Dropped {outlier_count} outlier rows")

    # Step 4: Sort by timestamp
    df = df.sort_values('Timestamp').reset_index(drop=True)

    # Step 5: Round floats
    for col in key_cols:
        df[col] = df[col].round(2)

    # Step 6: Save
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\n✅ Cleaned data: {len(df)} records saved -> {OUTPUT_FILE}")
    print(f"   Removed {original_count - len(df)} total records ({round((original_count - len(df))/original_count*100, 1)}% of data)")
    print(f"\n📊 Clean Data Summary:")
    print(df[key_cols].describe().round(2))
    return df

if __name__ == "__main__":
    clean_data()
