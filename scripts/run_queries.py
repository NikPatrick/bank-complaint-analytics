import sqlite3

DB_PATH = "data/processed/complaints.db"
QUERIES_PATH = "scripts/queries.sql"

conn = sqlite3.connect(DB_PATH)
sql = open(QUERIES_PATH).read()
statements = [s.strip() for s in sql.split(";") if s.strip()]

for i, stmt in enumerate(statements, 1):
    lines = [l for l in stmt.split("\n") if not l.strip().startswith("--")]
    clean_stmt = "\n".join(lines).strip()
    if not clean_stmt:
        continue
    print(f"\n{'=' * 60}\nQuery {i}\n{'=' * 60}")
    try:
        cur = conn.execute(clean_stmt)
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description]
        print(" | ".join(cols))
        for r in rows[:20]:
            print(" | ".join(str(x) for x in r))
        if len(rows) > 20:
            print(f"... ({len(rows):,} total rows, showing first 20)")
    except Exception as e:
        print("ERROR:", e)

conn.close()
