import pandas as pd

# ----------------------------------------------------------------------
# STEP 1: Load the raw dataset
# ----------------------------------------------------------------------
# Change this filename to match whatever's actually inside data/raw/
FILE_PATH = "data/raw/rows.csv"

try:
    df = pd.read_csv(FILE_PATH, low_memory=False)
except UnicodeDecodeError:
    # Some CFPB exports aren't clean UTF-8 - this fallback almost always fixes it
    df = pd.read_csv(FILE_PATH, low_memory=False, encoding="latin1")

print("=" * 60)
print("SHAPE")
print("=" * 60)
print(f"Rows: {df.shape[0]:,}   Columns: {df.shape[1]}")

# ----------------------------------------------------------------------
# STEP 2: Column names and data types
# ----------------------------------------------------------------------
print("\n" + "=" * 60)
print("COLUMNS AND TYPES")
print("=" * 60)
print(df.dtypes)

# ----------------------------------------------------------------------
# STEP 3: Missing values - which columns need cleaning attention
# ----------------------------------------------------------------------
print("\n" + "=" * 60)
print("MISSING VALUES (% of rows)")
print("=" * 60)
missing_pct = (df.isnull().sum() / len(df) * 100).round(1)
print(missing_pct.sort_values(ascending=False))

# ----------------------------------------------------------------------
# STEP 4: Peek at a few real rows
# ----------------------------------------------------------------------
print("\n" + "=" * 60)
print("SAMPLE ROWS")
print("=" * 60)
print(df.head(3).to_string())

# ----------------------------------------------------------------------
# STEP 5: Value counts for the columns that power our KPIs
# ----------------------------------------------------------------------
key_columns = [
    "Product",
    "Company",
    "State",
    "Timely response?",
    "Company response to consumer",
    "Consumer disputed?",
]

print("\n" + "=" * 60)
print("KEY COLUMN BREAKDOWNS")
print("=" * 60)
for col in key_columns:
    if col in df.columns:
        print(f"\n--- {col} ({df[col].nunique()} unique values) ---")
        print(df[col].value_counts(dropna=False).head(10))
    else:
        print(f"\n--- {col} not found in this file (check exact spelling) ---")

# ----------------------------------------------------------------------
# STEP 6: Duplicate complaint IDs (should be 0 - flag if not)
# ----------------------------------------------------------------------
if "Complaint ID" in df.columns:
    dupes = df["Complaint ID"].duplicated().sum()
    print("\n" + "=" * 60)
    print(f"DUPLICATE COMPLAINT IDs: {dupes}")
    print("=" * 60)
