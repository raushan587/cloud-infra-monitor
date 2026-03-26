import json
from datetime import datetime
from analyzer import overall_stats, peak_load_hours, daily_trend, alert_summary, high_cpu_periods

def generate_report():
    stats   = overall_stats()   # avg_cpu, max_cpu, avg_temp, max_temp, avg_power
    peaks   = peak_load_hours()
    trend   = daily_trend()
    alerts  = alert_summary()
    top_cpu = high_cpu_periods()

    total_alerts = sum(r[1] for r in alerts)

    def alert_rows():
        html = ""
        colors = {"HIGH_CPU": "badge-orange", "HIGH_TEMP": "badge-red", "HIGH_POWER": "badge-purple"}
        for r in alerts:
            badge = colors.get(r[0], "badge-orange")
            html += f"<tr><td><span class='badge {badge}'>{r[0]}</span></td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>"
        return html

    def top_cpu_rows():
        html = ""
        for r in top_cpu:
            html += f"<tr><td>{r[0]}</td><td class='danger'>{r[1]}%</td><td>{r[2]}°C</td><td>{r[3]}W</td></tr>"
        return html

    peak_labels  = json.dumps([r[0]+":00" for r in peaks])
    peak_data    = json.dumps([r[1] for r in peaks])
    trend_labels = json.dumps([r[0] for r in trend])
    trend_cpu    = json.dumps([r[1] for r in trend])
    trend_temp   = json.dumps([r[2] for r in trend])
    trend_power  = json.dumps([r[3] for r in trend])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Cloud Infrastructure Monitor</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;600;700&display=swap');
  :root {{
    --bg:#0a0e1a; --card:#111827; --border:#1f2937;
    --accent:#00d4ff; --accent2:#ff6b35; --green:#00ff88;
    --purple:#a855f7; --text:#e2e8f0; --muted:#6b7280;
  }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:var(--bg); color:var(--text); font-family:'Inter',sans-serif; }}
  header {{ border-bottom:1px solid var(--border); padding:20px 40px; display:flex; justify-content:space-between; align-items:center; }}
  .logo {{ font-family:'Space Mono',monospace; color:var(--accent); letter-spacing:2px; font-size:1rem; }}
  .ts   {{ font-size:0.75rem; color:var(--muted); font-family:'Space Mono',monospace; }}
  .container {{ padding:28px 40px; max-width:1400px; margin:0 auto; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(5,1fr); gap:14px; margin-bottom:28px; }}
  .kpi {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:20px; position:relative; overflow:hidden; }}
  .kpi::before {{ content:''; position:absolute; top:0;left:0;right:0; height:2px; background:var(--accent); }}
  .kpi.warn::before {{ background:var(--accent2); }}
  .kpi.danger::before {{ background:#ef4444; }}
  .kpi.success::before {{ background:var(--green); }}
  .kpi.purple::before {{ background:var(--purple); }}
  .kpi-label {{ font-size:0.7rem; color:var(--muted); text-transform:uppercase; letter-spacing:1px; margin-bottom:6px; }}
  .kpi-value {{ font-family:'Space Mono',monospace; font-size:1.6rem; font-weight:700; color:var(--accent); }}
  .kpi.warn .kpi-value {{ color:var(--accent2); }}
  .kpi.danger .kpi-value {{ color:#ef4444; }}
  .kpi.success .kpi-value {{ color:var(--green); }}
  .kpi.purple .kpi-value {{ color:var(--purple); }}
  .kpi-sub {{ font-size:0.7rem; color:var(--muted); margin-top:4px; }}
  .charts-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; margin-bottom:24px; }}
  .chart-card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:22px; }}
  .chart-title {{ font-size:0.75rem; text-transform:uppercase; letter-spacing:1px; color:var(--muted); margin-bottom:16px; font-family:'Space Mono',monospace; }}
  .two-col {{ display:grid; grid-template-columns:1fr 1fr; gap:18px; }}
  .table-card {{ background:var(--card); border:1px solid var(--border); border-radius:10px; padding:22px; }}
  .section-title {{ font-family:'Space Mono',monospace; font-size:0.75rem; text-transform:uppercase; letter-spacing:2px; color:var(--muted); margin-bottom:14px; }}
  table {{ width:100%; border-collapse:collapse; }}
  th {{ font-size:0.65rem; text-transform:uppercase; letter-spacing:1px; color:var(--muted); padding:10px 14px; text-align:left; border-bottom:1px solid var(--border); }}
  td {{ padding:10px 14px; font-size:0.82rem; border-bottom:1px solid #1a2035; }}
  tr:hover td {{ background:#161d2e; }}
  .danger {{ color:#ef4444; font-weight:600; }}
  .badge {{ padding:3px 9px; border-radius:4px; font-size:0.65rem; font-family:'Space Mono',monospace; font-weight:700; }}
  .badge-orange {{ background:rgba(255,107,53,0.15); color:var(--accent2); border:1px solid var(--accent2); }}
  .badge-red    {{ background:rgba(239,68,68,0.15);  color:#ef4444; border:1px solid #ef4444; }}
  .badge-purple {{ background:rgba(168,85,247,0.15); color:var(--purple); border:1px solid var(--purple); }}
</style>
</head>
<body>
<header>
  <div class="logo">[CLOUD] CLOUD INFRA MONITOR — CPU METRICS ANALYSIS</div>
  <div class="ts">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Source: Real Kaggle Dataset</div>
</header>
<div class="container">

  <div class="kpi-grid">
    <div class="kpi">
      <div class="kpi-label">Avg CPU Usage</div>
      <div class="kpi-value">{stats[0]}%</div>
      <div class="kpi-sub">Across all records</div>
    </div>
    <div class="kpi danger">
      <div class="kpi-label">Max CPU Spike</div>
      <div class="kpi-value">{stats[1]}%</div>
      <div class="kpi-sub">Peak observed</div>
    </div>
    <div class="kpi warn">
      <div class="kpi-label">Avg Temperature</div>
      <div class="kpi-value">{stats[2]}°C</div>
      <div class="kpi-sub">Thermal baseline</div>
    </div>
    <div class="kpi purple">
      <div class="kpi-label">Avg Power</div>
      <div class="kpi-value">{stats[4]}W</div>
      <div class="kpi-sub">Consumption avg</div>
    </div>
    <div class="kpi danger">
      <div class="kpi-label">Total Alerts</div>
      <div class="kpi-value">{total_alerts}</div>
      <div class="kpi-sub">Threshold breaches</div>
    </div>
  </div>

  <div class="charts-grid">
    <div class="chart-card">
      <div class="chart-title">CPU Usage by Hour of Day</div>
      <canvas id="peakChart" height="130"></canvas>
    </div>
    <div class="chart-card">
      <div class="chart-title">Daily Trend — CPU / Temp / Power</div>
      <canvas id="trendChart" height="130"></canvas>
    </div>
  </div>

  <div class="two-col">
    <div class="table-card">
      <div class="section-title">Alert Summary</div>
      <table>
        <tr><th>Type</th><th>Count</th><th>Avg Value</th><th>Max Value</th></tr>
        {alert_rows()}
      </table>
    </div>
    <div class="table-card">
      <div class="section-title">Top 10 High CPU Events</div>
      <table>
        <tr><th>Timestamp</th><th>CPU %</th><th>Temp</th><th>Power</th></tr>
        {top_cpu_rows()}
      </table>
    </div>
  </div>

</div>
<script>
const opts = {{
  responsive:true,
  plugins:{{legend:{{labels:{{color:'#9ca3af',font:{{size:10}}}}}}}},
  scales:{{
    x:{{grid:{{color:'#1f2937'}},ticks:{{color:'#6b7280',font:{{size:10}}}}}},
    y:{{grid:{{color:'#1f2937'}},ticks:{{color:'#6b7280',font:{{size:10}}}}}}
  }}
}};
new Chart(document.getElementById('peakChart'),{{
  type:'line',
  data:{{
    labels:{peak_labels},
    datasets:[{{data:{peak_data},borderColor:'#00d4ff',backgroundColor:'rgba(0,212,255,0.05)',
      borderWidth:2,pointRadius:3,tension:0.4,fill:true,label:'Avg CPU %'}}]
  }},
  options:opts
}});
new Chart(document.getElementById('trendChart'),{{
  type:'line',
  data:{{
    labels:{trend_labels},
    datasets:[
      {{data:{trend_cpu},  borderColor:'#00d4ff', borderWidth:2, pointRadius:2, tension:0.3, fill:false, label:'CPU %'}},
      {{data:{trend_temp}, borderColor:'#ff6b35', borderWidth:2, pointRadius:2, tension:0.3, fill:false, label:'Temp °C'}},
      {{data:{trend_power},borderColor:'#a855f7', borderWidth:2, pointRadius:2, tension:0.3, fill:false, label:'Power W'}}
    ]
  }},
  options:opts
}});
</script>
</body>
</html>"""

    with open("report.html","w", encoding="utf-8") as f:
        f.write(html)
    print("✅ Dashboard generated -> report.html")

if __name__ == "__main__":
    generate_report()
