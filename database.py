"""
database.py
============
Ingests cleaned CPU metrics CSV into SQLite.
Schema: cpu_metrics, alerts
"""

import sqlite3
import pandas as pd

DB_NAME   = "infra_monitor.db"
CLEAN_CSV = "metrics_clean.csv"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur  = conn.cursor()
    cur.executescript("""
        DROP TABLE IF EXISTS alerts;
        DROP TABLE IF EXISTS cpu_metrics;

        CREATE TABLE cpu_metrics (
            id                INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp         TEXT NOT NULL,
            cpu_usage         REAL,
            cpu_temp          REAL,
            clock_speed       REAL,
            cache_miss_rate   REAL,
            power_consumption REAL
        );

        CREATE TABLE alerts (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp  TEXT NOT NULL,
            alert_type TEXT NOT NULL,
            value      REAL,
            threshold  REAL
        );
    """)
    conn.commit()
    print("✅ Database initialized -> infra_monitor.db")
    return conn

def ingest_csv(conn):
    df = pd.read_csv(CLEAN_CSV)
    rows, alert_rows = [], []

    for _, row in df.iterrows():
        rows.append((
            str(row['Timestamp']),
            row['CPU Usage (%)'],
            row['CPU Temperature (°C)'],
            row['Clock Speed (GHz)'],
            row['Cache Miss Rate (%)'],
            row['Power Consumption (W)']
        ))
        if row['CPU Usage (%)'] > 80:
            alert_rows.append((str(row['Timestamp']), 'HIGH_CPU',   row['CPU Usage (%)'],         80))
        if row['CPU Temperature (°C)'] > 85:
            alert_rows.append((str(row['Timestamp']), 'HIGH_TEMP',  row['CPU Temperature (°C)'],  85))
        if row['Power Consumption (W)'] > 200:
            alert_rows.append((str(row['Timestamp']), 'HIGH_POWER', row['Power Consumption (W)'], 200))

    cur = conn.cursor()
    cur.executemany(
        "INSERT INTO cpu_metrics (timestamp,cpu_usage,cpu_temp,clock_speed,cache_miss_rate,power_consumption) VALUES (?,?,?,?,?,?)",
        rows
    )
    cur.executemany(
        "INSERT INTO alerts (timestamp,alert_type,value,threshold) VALUES (?,?,?,?)",
        alert_rows
    )
    conn.commit()
    print(f"✅ Ingested {len(rows)} records, {len(alert_rows)} alerts")

if __name__ == "__main__":
    conn = init_db()
    ingest_csv(conn)
    conn.close()
