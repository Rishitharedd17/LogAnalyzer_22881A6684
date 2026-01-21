from flask import Flask, render_template_string, send_from_directory
import pandas as pd

app = Flask(__name__)

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Log Analyzer</title>
    <style>
    :root{--bg:#0f172a;--card:#111827;--muted:#94a3b8;--accent:#22c55e;--accent2:#60a5fa;--border:#1f2933}
    *{box-sizing:border-box}
    body{font-family:Inter,system-ui,Segoe UI,Arial; background:linear-gradient(180deg,#0b1020,#0f172a); color:#e5e7eb; padding:24px}
    h1{font-size:2rem; letter-spacing:.3px; margin-bottom:16px}
    .grid{display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:16px}
    .card{background:radial-gradient(1200px 400px at -10% -10%, rgba(96,165,250,.12), transparent 40%), linear-gradient(180deg,#0b1020,#111827); border:1px solid var(--border); border-radius:16px; padding:16px; box-shadow:0 10px 30px rgba(0,0,0,.35)}
    .card h3{color:var(--muted); font-weight:600; margin:0 0 8px}
    .card h2{font-size:1.8rem; margin:0; background:linear-gradient(90deg,var(--accent),var(--accent2)); -webkit-background-clip:text; background-clip:text; color:transparent}
    .chip{display:inline-flex; align-items:center; gap:8px; padding:6px 10px; border-radius:999px; background:#0b1020; border:1px solid var(--border); color:var(--muted); font-size:.8rem}
    .section{margin-top:16px}
    table{width:100%; border-collapse:collapse; overflow:hidden; border-radius:12px}
    th,td{padding:10px; text-align:center}
    th{background:#0b1020; color:#cbd5f5; border-bottom:1px solid var(--border)}
    td{border-bottom:1px solid var(--border); color:#e5e7eb}
    tr:hover td{background:rgba(96,165,250,.05)}
    .wrap{max-width:1100px; margin:auto}
</style>
</head>
<body>
    <h1>Log Analyzer</h1>

    <div class='grid'>
        <div class='card'><h3>Total Requests</h3><h2>{{ total_requests }}</h2></div>
        <div class='card'><h3>Total Errors</h3><h2>{{ total_errors }}</h2></div>
        <div class='card'><h3>Unique IPs</h3><h2>{{ unique_ips }}</h2></div>
        <div class='card'><h3>Error Types</h3><h2>{{ error_types }}</h2></div>
    </div>

    <div class='card'>
        <h3>Error Distribution</h3>
        {{ error_table|safe }}
    </div>

    <div class='card'>
        <h3>Top 5 IPs Causing Errors</h3>
        {{ top_ip_table|safe }}
    </div>

    <div class='card'>
        <h3>Errors by Hour</h3>
        {{ hour_table|safe }}
    </div>
    <div class='card section'>
        <h3>Error Chart</h3>
        <img src="/chart" alt="Error Chart" style="max-width:100%; border-radius:12px; border:1px solid #1f2933;" />
    </div>
</body>
</html>
"""

@app.route("/")
def dashboard():
    df = pd.read_csv("output/processed.csv")

    total_requests = len(df)
    total_errors = len(df[df["code"] != 200])
    unique_ips = df["ip"].nunique()
    error_types = df[df["code"] != 200]["code"].nunique()

    error_dist = df[df["code"] != 200]["code"].value_counts().reset_index()
    error_dist.columns = ["Error Code", "Count"]

    top_ips = df[df["code"] != 200].groupby("ip").size().sort_values(ascending=False).head(5).reset_index()
    top_ips.columns = ["IP Address", "Error Count"]

    hour_errors = df[df["code"] != 200].groupby("hour").size().reset_index()
    hour_errors.columns = ["Hour", "Errors"]

    return render_template_string(

        TEMPLATE,
        total_requests=total_requests,
        total_errors=total_errors,
        unique_ips=unique_ips,
        error_types=error_types,
        error_table=error_dist.to_html(index=False),
        top_ip_table=top_ips.to_html(index=False),
        hour_table=hour_errors.to_html(index=False)
    )

@app.route("/chart")
def chart():
    return send_from_directory("output", "error_chart.png")

if __name__ == "__main__":
    app.run(debug=True)
