import sqlite3
import pandas as pd

# ----------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------
INPUT_PATH = "data/processed/rows_clean.csv"
DB_PATH = "data/processed/complaints.db"

# ----------------------------------------------------------------------
# 1. Load the cleaned file
# ----------------------------------------------------------------------
df = pd.read_csv(INPUT_PATH, low_memory=False)
print(f"Loaded {len(df):,} rows from cleaned CSV")

# ----------------------------------------------------------------------
# 2. Rename columns to simple snake_case - spaces and "?" in column
#    names make every SQL query painful to write and read
# ----------------------------------------------------------------------
RENAME_MAP = {
    "Date received": "date_received",
    "Product": "product_raw",
    "Sub-product": "sub_product",
    "Issue": "issue",
    "Sub-issue": "sub_issue",
    "Company": "company",
    "State": "state",
    "Submitted via": "submitted_via",
    "Date sent to company": "date_sent_to_company",
    "Company response to consumer": "company_response",
    "Timely response?": "timely_response",
    "Consumer disputed?": "consumer_disputed",
    "Complaint ID": "complaint_id",
    "Year received": "year_received",
    "Product_clean": "product_clean",
}
df = df.rename(columns={k: v for k, v in RENAME_MAP.items() if k in df.columns})

# ----------------------------------------------------------------------
# 3. Flag which rows have a trustworthy 'consumer_disputed' value.
#    CFPB's own data shows this field goes from 0% missing (2011-2016)
#    to fully missing by 2018 - it was phased out, not randomly
#    unanswered. Any query using this field should filter on this flag.
# ----------------------------------------------------------------------
if "year_received" in df.columns:
    df["disputed_field_reliable"] = df["year_received"] <= 2016

# ----------------------------------------------------------------------
# 4. Write to a local SQLite database
# ----------------------------------------------------------------------
conn = sqlite3.connect(DB_PATH)
df.to_sql("complaints", conn, if_exists="replace", index=False)

count = conn.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
print(f"\nLoaded {count:,} rows into {DB_PATH}, table 'complaints'")

print("\nFinal columns:")
for row in conn.execute("PRAGMA table_info(complaints)").fetchall():
    print(" -", row[1])

conn.close()
