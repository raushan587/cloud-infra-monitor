import sqlite3
import json

DB_NAME = "infra_monitor.db"

def get_conn():
    return sqlite3.connect(DB_NAME)

def overall_stats():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT ROUND(AVG(cpu_usage),2), ROUND(MAX(cpu_usage),2),
               ROUND(AVG(cpu_temp),2),  ROUND(MAX(cpu_temp),2),
               ROUND(AVG(power_consumption),2)
        FROM cpu_metrics
    """)
    row = cur.fetchone()
    conn.close()
    return row

def peak_load_hours():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT SUBSTR(timestamp,12,2) AS hour,
               ROUND(AVG(cpu_usage),2) AS avg_cpu
        FROM cpu_metrics
        GROUP BY hour ORDER BY hour
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def daily_trend():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT DATE(timestamp) AS day,
               ROUND(AVG(cpu_usage),2)        AS avg_cpu,
               ROUND(AVG(cpu_temp),2)         AS avg_temp,
               ROUND(AVG(power_consumption),2) AS avg_power
        FROM cpu_metrics
        GROUP BY day ORDER BY day
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def alert_summary():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT alert_type, COUNT(*) AS count,
               ROUND(AVG(value),2) AS avg_val,
               ROUND(MAX(value),2) AS max_val
        FROM alerts
        GROUP BY alert_type ORDER BY count DESC
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def high_cpu_periods():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT timestamp, cpu_usage, cpu_temp, power_consumption
        FROM cpu_metrics
        WHERE cpu_usage > 80
        ORDER BY cpu_usage DESC
        LIMIT 10
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def clock_vs_cpu():
    conn = get_conn()
    cur  = conn.cursor()
    cur.execute("""
        SELECT ROUND(clock_speed,1) AS clk,
               ROUND(AVG(cpu_usage),2) AS avg_cpu
        FROM cpu_metrics
        GROUP BY clk ORDER BY clk
    """)
    rows = cur.fetchall()
    conn.close()
    return rows

def export_json():
    data = {
        "overall_stats":    overall_stats(),
        "peak_hours":       peak_load_hours(),
        "daily_trend":      daily_trend(),
        "alert_summary":    alert_summary(),
        "high_cpu_periods": high_cpu_periods(),
        "clock_vs_cpu":     clock_vs_cpu(),
    }
    with open("analysis.json", "w") as f:
        json.dump(data, f, indent=2)
    print("✅ Analysis exported -> analysis.json")
    return data

if __name__ == "__main__":
    print("📊 Overall Stats (avg_cpu, max_cpu, avg_temp, max_temp, avg_power):")
    print(overall_stats())
    print("\n🕐 Peak Load Hours:"); [print(r) for r in peak_load_hours()]
    print("\n📅 Daily Trend:");     [print(r) for r in daily_trend()]
    print("\n🚨 Alerts:");          [print(r) for r in alert_summary()]
    export_json()
