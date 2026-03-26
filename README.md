# ⬡ Cloud Infrastructure Monitor

A Python-based cloud server monitoring system that simulates real-world infrastructure health tracking — similar to tools used in SAP Enterprise Cloud Services (ECS) for 24x7 customer landscape monitoring.

## 🔍 Overview

This project replicates core operational tasks performed in managed cloud environments:
- Continuous metric collection (CPU, RAM, Disk, Response Time)
- Automated threshold-based alerting
- SQL-driven KPI analysis
- Automated HTML dashboard generation for stakeholder reporting

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| Database | SQLite (SQL) |
| Data Processing | CSV, JSON |
| Visualization | Chart.js, HTML/CSS |
| Analysis | Custom SQL queries |

## 📁 Project Structure

```
cloud-infra-monitor/
│
├── main.py              # Run full pipeline (entry point)
├── data_generator.py    # Simulates 30-day hourly server metrics
├── database.py          # SQLite schema + CSV ingestion + alert generation
├── analyzer.py          # SQL KPI queries + JSON export
├── report.py            # Auto-generates HTML monitoring dashboard
│
├── metrics.csv          # Generated: raw server metric data
├── infra_monitor.db     # Generated: SQLite database
├── analysis.json        # Generated: SQL query results
└── report.html          # Generated: live dashboard
```

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/cloud-infra-monitor
cd cloud-infra-monitor

# Run the full pipeline
python main.py

# Open dashboard
open report.html   # macOS
# or just double-click report.html in file explorer
```

## 📊 Features

### 1. Data Generation (`data_generator.py`)
- Simulates **5 servers** across 3 cloud regions (us-east, eu-west, ap-south)
- Generates **hourly metrics** for 30 days (~3,600 records)
- Realistic patterns: higher load during business hours (9AM–6PM)
- Random downtime events (1% probability) simulating real outages

### 2. Database Layer (`database.py`)
- Normalized SQLite schema: `servers`, `metrics`, `alerts` tables
- **Foreign key integrity** enforcement
- **Auto-alert generation** on threshold breaches:
  - CPU > 85% → HIGH_CPU alert
  - RAM > 90% → HIGH_RAM alert
  - Status = DOWN → SERVER_DOWN alert

### 3. SQL Analysis (`analyzer.py`)
- **5 KPI queries:**
  - Average CPU/RAM/Disk/Response per server
  - Downtime incident count per server
  - Peak load hours (hourly CPU trend)
  - Alert frequency by type and server
  - 7-day CPU rolling trend
- Results exported to `analysis.json`

### 4. Dashboard Report (`report.py`)
- Auto-generated HTML dashboard with **Chart.js** visualizations:
  - Line chart: CPU load by hour of day
  - Line chart: 7-day CPU trend
  - Bar chart: Average CPU per server
- Server health table with color-coded status
- Alert log with severity badges
- KPI summary cards (Total Alerts, Downtime Hours, Availability %)

## 💼 SAP Relevance

This project mirrors real tasks in **SAP Enterprise Cloud Services (ECS)**:

| Project Feature | SAP ECS Equivalent |
|---|---|
| 24x7 metric monitoring | Technical Operations team responsibilities |
| Threshold-based alerting | Escalation Management workflows |
| Automated reporting | Customer health dashboards |
| Multi-region server tracking | Global cloud landscape management |
| SQL-driven analysis | Data-driven operations and SLA reporting |

## 📈 Sample Output

After running `main.py`, open `report.html` to see:
- Real-time KPI cards (alerts, downtime, availability)
- CPU load patterns across 24 hours
- Per-server health comparison
- Full alert log with incident types

---

Built as part of cloud infrastructure monitoring portfolio work.
