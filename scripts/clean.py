import os
import pandas as pd

# ----------------------------------------------------------------------
# CONFIG - update the input filename if yours is different
# ----------------------------------------------------------------------
FILE_PATH = "data/raw/rows.csv"
OUTPUT_PATH = "data/processed/rows_clean.csv"

# ----------------------------------------------------------------------
# 1. Load
# ----------------------------------------------------------------------
df = pd.read_csv(FILE_PATH, low_memory=False)
print(f"Loaded {len(df):,} rows, {len(df.columns)} columns")

# ----------------------------------------------------------------------
# 2. Drop columns that are mostly empty and don't feed any planned KPI
#    (decision made from last step's profiling output)
# ----------------------------------------------------------------------
DROP_COLS = [
    "Tags",
    "Company public response",
    "Consumer consent provided?",
    "Consumer complaint narrative",
    "ZIP code",
]
df = df.drop(columns=[c for c in DROP_COLS if c in df.columns])
print(f"Dropped {len(DROP_COLS)} mostly-empty columns")

# ----------------------------------------------------------------------
# 3. Remove duplicate complaints (same Complaint ID appearing twice)
# ----------------------------------------------------------------------
before = len(df)
df = df.drop_duplicates(subset="Complaint ID")
print(f"Removed {before - len(df):,} duplicate Complaint IDs")

# ----------------------------------------------------------------------
# 4. Parse dates properly (they loaded as plain text)
# ----------------------------------------------------------------------
df["Date received"] = pd.to_datetime(df["Date received"], format="%m/%d/%Y", errors="coerce")
df["Date sent to company"] = pd.to_datetime(df["Date sent to company"], format="%m/%d/%Y", errors="coerce")
df["Year received"] = df["Date received"].dt.year

# ----------------------------------------------------------------------
# 5. Consolidate Product taxonomy
#    CFPB renamed several categories partway through this data's history.
#    "Consumer Loan" is deliberately NOT merged into "Vehicle loan or
#    lease" - the old category was broader than the new split allows us
#    to reconstruct, so forcing that merge would misrepresent the data.
# ----------------------------------------------------------------------
PRODUCT_MAP = {
    "Credit reporting": "Credit reporting",
    "Credit reporting, credit repair services, or other personal consumer reports": "Credit reporting",
    "Credit card": "Credit card or prepaid card",
    "Credit card or prepaid card": "Credit card or prepaid card",
    "Prepaid card": "Credit card or prepaid card",
    "Bank account or service": "Checking or savings account",
    "Checking or savings account": "Checking or savings account",
    "Money transfers": "Money transfer or virtual currency",
    "Money transfer, virtual currency, or money service": "Money transfer or virtual currency",
    "Virtual currency": "Money transfer or virtual currency",
    "Payday loan": "Payday, title, or personal loan",
    "Payday loan, title loan, or personal loan": "Payday, title, or personal loan",
    "Mortgage": "Mortgage",
    "Debt collection": "Debt collection",
    "Student loan": "Student loan",
    "Vehicle loan or lease": "Vehicle loan or lease",
    "Consumer Loan": "Consumer loan (legacy category)",
    "Other financial service": "Other financial service",
}
df["Product_clean"] = df["Product"].map(PRODUCT_MAP).fillna(df["Product"])
print(f"Product consolidated: {df['Product'].nunique()} raw values -> {df['Product_clean'].nunique()} clean categories")

# ----------------------------------------------------------------------
# 6. Fill sub-category blanks instead of dropping those rows
# ----------------------------------------------------------------------
for col in ["Sub-issue", "Sub-product"]:
    if col in df.columns:
        df[col] = df[col].fillna("Not specified")

# ----------------------------------------------------------------------
# 7. Check whether 'Consumer disputed?' blanks are a data-collection
#    change over time rather than random missingness - print it,
#    don't assume it
# ----------------------------------------------------------------------
if "Consumer disputed?" in df.columns:
    dispute_missing_by_year = (
        df.groupby("Year received")["Consumer disputed?"]
        .apply(lambda s: round(s.isna().mean() * 100, 1))
    )
    print("\n% missing 'Consumer disputed?' by year received:")
    print(dispute_missing_by_year)

# ----------------------------------------------------------------------
# 8. Find every spelling variant of Barclays actually present
#    (don't hardcode a guess - check the real data)
# ----------------------------------------------------------------------
barclays_rows = df[df["Company"].str.contains("barclay", case=False, na=False)]
print("\nBarclays name variants found in this file:")
print(barclays_rows["Company"].value_counts())

# ----------------------------------------------------------------------
# 9. Save the cleaned file
# ----------------------------------------------------------------------
os.makedirs("data/processed", exist_ok=True)
df.to_csv(OUTPUT_PATH, index=False)
print(f"\nSaved cleaned file: {OUTPUT_PATH}  ({len(df):,} rows, {len(df.columns)} columns)")
