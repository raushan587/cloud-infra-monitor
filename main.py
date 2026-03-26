"""
Cloud Infrastructure Monitor — Real Data Pipeline
===================================================
1. Clean raw Kaggle CPU metrics CSV
2. Ingest into SQLite
3. SQL analysis
4. Generate HTML dashboard
"""
from data_cleaner import clean_data
from database import init_db, ingest_csv
from analyzer import export_json
from report import generate_report

if __name__ == "__main__":
    print("🚀 Starting Pipeline...\n")
    print("Step 1/4 — Cleaning raw data...")
    clean_data()
    print("\nStep 2/4 — Loading into SQLite...")
    conn = init_db()
    ingest_csv(conn)
    conn.close()
    print("\nStep 3/4 — Running SQL analysis...")
    export_json()
    print("\nStep 4/4 — Generating dashboard...")
    generate_report()
    print("\n✅ Done! Open report.html in browser.")
