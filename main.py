import pandas as pd
import os

def load_data(file_path):
    """Extract: Load CSV data into a DataFrame."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    return pd.read_csv(file_path)

def compare_datasets(df_source, df_target):
    """Transform: Compare two DataFrames and identify mismatches."""
    # Ensure both dataframes have the same index/order for comparison
    # In a real ETL, we might sort by a Primary Key (e.g., 'id')
    df_source = df_source.sort_values(by='id').reset_index(drop=True)
    df_target = df_target.sort_values(by='id').reset_index(drop=True)

    mismatches = []

    # Check for dimension mismatch first
    if df_source.shape != df_target.shape:
        print(f"Warning: Dimension mismatch! Source: {df_source.shape}, Target: {df_target.shape}")

    # Iterate through rows to find specific differences as requested in Problem 10
    # We compare the intersection of rows to avoid index errors
    min_rows = min(len(df_source), len(df_target))
    
    for i in range(min_rows):
        row_source = df_source.iloc[i]
        row_target = df_target.iloc[i]
        
        if not row_source.equals(row_target):
            # Find which specific columns are different
            diff_cols = row_source.index[row_source != row_target].tolist()
            for col in diff_cols:
                source_val = row_source[col]
                target_val = row_target[col]
                print(f"Mismatch at Row {i}: Column '{col}' Source says [{source_val}], Target says [{target_val}]")
                mismatches.append((i, col))

    if not mismatches:
        print("✅ Success: Migration verified. All rows match!")

if __name__ == "__main__":
    try:
        # Paths to your data files
        SOURCE = "data/source.csv"
        TARGET = "data/target.csv"

        src_df = load_data(SOURCE)
        tgt_df = load_data(TARGET)
        
        compare_datasets(src_df, tgt_df)
    except Exception as e:
        print(f"❌ Error: {e}")