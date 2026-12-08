import html
import json
import os
from datetime import datetime, timezone
from pathlib import Path

SERVICE_NAME = "CampusAuth & API Gateway"
APP_VERSION = "2.0.0"

DEFAULT_SERVICES = [
    {"name": "Authentication Service (OAuth2)", "uptime": "99.98% uptime", "status": "Operational"},
    {"name": "Core API Gateway", "uptime": "99.95% uptime", "status": "Operational"},
    {"name": "Student Database Cluster", "uptime": "99.99% uptime", "status": "Operational"},
    {"name": "Notification Worker", "uptime": "99.91% uptime", "status": "Operational"},
]


def load_services(json_path="data/services.json"):
    path = Path(json_path)
    if path.exists():
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list) and len(data) > 0:
                return data
    return DEFAULT_SERVICES


def generate_html(
    env: str | None = None,
    version: str | None = None,
    commit_sha: str | None = None,
) -> str:
    resolved_env = (env or os.getenv("DEPLOY_ENV", "LOCAL")).upper()
    raw_version = str(version or os.getenv("APP_VERSION", APP_VERSION)).lstrip("vV")
    raw_sha = commit_sha or os.getenv("GITHUB_SHA", "local-dev")
    short_sha = raw_sha[:7]
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    loaded = load_services()
    is_broken = "BROKEN" in raw_version.upper() or any(
        str(item.get("status", "")).strip().lower() in {"outage", "major outage", "down"}
        for item in loaded
    )

    if is_broken:
        accent = "#ef4444"
        accent_bg = "rgba(239, 68, 68, 0.12)"
        accent_border = "rgba(239, 68, 68, 0.35)"
        status_title = "Critical Service Outage"
        status_subtitle = "Elevated error rates detected across authentication endpoints."
        badge_text = "MAJOR OUTAGE"
    else:
        accent = "#10b981"
        accent_bg = "rgba(16, 185, 129, 0.12)"
        accent_border = "rgba(16, 185, 129, 0.35)"
        status_title = "All Systems Operational"
        status_subtitle = "All platform microservices and API gateways are running smoothly."
        badge_text = "OPERATIONAL"

    services_html = ""
    for item in loaded:
        name = html.escape(str(item.get("name", "Unknown Service")))
        state = html.escape(str(item.get("status", "Operational")))
        metric = html.escape(str(item.get("uptime", "99.90% uptime")))
        lower_state = state.strip().lower()

        if "outage" in lower_state or "down" in lower_state:
            color = "#ef4444"
        elif "degraded" in lower_state or "warn" in lower_state:
            color = "#f59e0b"
        else:
            color = "#10b981"

        services_html += f"""
        <div class="service-row">
            <div class="service-info">
                <span class="dot" style="background:{color}; box-shadow: 0 0 8px {color};"></span>
                <span class="service-name">{name}</span>
            </div>
            <div class="service-meta">
                <span class="metric">{metric}</span>
                <span class="state-pill" style="color:{color}; border-color:{color}44; background:{color}15;">{state}</span>
            </div>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(SERVICE_NAME)} — Service Status</title>
    <style>
        :root {{
            --bg: #0b1120;
            --card: #111827;
            --card-hover: #162033;
            --border: #1f2937;
            --text: #f3f4f6;
            --muted: #9ca3af;
            --accent: {accent};
        }}
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
            background: radial-gradient(circle at top, #172036 0%, var(--bg) 60%);
            color: var(--text);
            min-height: 100vh;
            padding: 36px 20px;
            display: flex;
            justify-content: center;
        }}
        .container {{
            width: 100%;
            max-width: 820px;
        }}
        .topbar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 24px;
            flex-wrap: wrap;
            gap: 12px;
        }}
        .brand {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .logo {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            background: linear-gradient(135deg, #3b82f6, #10b981);
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: 18px;
            color: white;
        }}
        .brand h1 {{ font-size: 1.25rem; font-weight: 700; letter-spacing: -0.01em; }}
        .brand p {{ font-size: 0.82rem; color: var(--muted); }}
        .env-badge {{
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            background: #1e293b;
            border: 1px solid #334155;
            color: #60a5fa;
        }}
        .banner {{
            background: {accent_bg};
            border: 1px solid {accent_border};
            border-radius: 16px;
            padding: 24px 28px;
            margin-bottom: 22px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 16px;
        }}
        .banner h2 {{
            font-size: 1.45rem;
            color: var(--accent);
            margin-bottom: 4px;
        }}
        .banner p {{ color: var(--muted); font-size: 0.92rem; }}
        .status-pill {{
            background: var(--accent);
            color: #061018;
            font-weight: 800;
            font-size: 0.78rem;
            padding: 7px 14px;
            border-radius: 999px;
            letter-spacing: 0.05em;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 14px;
            margin-bottom: 22px;
        }}
        .stat-card {{
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 16px 18px;
        }}
        .stat-label {{
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--muted);
            margin-bottom: 6px;
        }}
        .stat-value {{
            font-size: 1.05rem;
            font-weight: 700;
            font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
        }}
        .panel {{
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 16px;
            overflow: hidden;
            margin-bottom: 22px;
        }}
        .panel-header {{
            padding: 16px 22px;
            border-bottom: 1px solid var(--border);
            font-weight: 600;
            font-size: 0.95rem;
            display: flex;
            justify-content: space-between;
            color: #e5e7eb;
        }}
        .service-row {{
            padding: 15px 22px;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: background 0.15s;
        }}
        .service-row:last-child {{ border-bottom: none; }}
        .service-row:hover {{ background: var(--card-hover); }}
        .service-info {{ display: flex; align-items: center; gap: 12px; }}
        .dot {{ width: 10px; height: 10px; border-radius: 50%; display: inline-block; }}
        .service-name {{ font-weight: 500; font-size: 0.95rem; }}
        .service-meta {{ display: flex; align-items: center; gap: 14px; }}
        .metric {{ font-size: 0.82rem; color: var(--muted); font-family: monospace; }}
        .state-pill {{
            font-size: 0.76rem;
            font-weight: 600;
            padding: 4px 10px;
            border-radius: 999px;
            border: 1px solid;
        }}
        .footer {{
            text-align: center;
            color: var(--muted);
            font-size: 0.8rem;
            margin-top: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="topbar">
            <div class="brand">
                <div class="logo">CA</div>
                <div>
                    <h1>{SERVICE_NAME}</h1>
                    <p>Real-Time Service Health &amp; Progressive Release Portal</p>
                </div>
            </div>
            <span class="env-badge">ENV: {html.escape(resolved_env)}</span>
        </div>

        <div class="banner">
            <div>
                <h2>{html.escape(status_title)}</h2>
                <p>{html.escape(status_subtitle)}</p>
            </div>
            <span class="status-pill">{html.escape(badge_text)}</span>
        </div>

        <div class="grid">
            <div class="stat-card">
                <div class="stat-label">Environment</div>
                <div class="stat-value" style="color:#60a5fa;">{html.escape(resolved_env)}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Release Version</div>
                <div class="stat-value" style="color:var(--accent);">v{html.escape(raw_version)} ({html.escape(APP_VERSION)})</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Commit SHA</div>
                <div class="stat-value">{html.escape(short_sha)}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Deployed At</div>
                <div class="stat-value" style="font-size:0.88rem;">{html.escape(timestamp)}</div>
            </div>
        </div>

        <div class="panel">
            <div class="panel-header">
                <span>Core Infrastructure &amp; Microservices</span>
                <span style="color:var(--muted); font-weight:400; font-size:0.82rem;">{len(loaded)} Monitored Components</span>
            </div>
            {services_html}
        </div>

        <div class="footer">
            Automated CI/CD Pipeline (v{html.escape(APP_VERSION)}) &bull; Build &rarr; Review &rarr; Staging &rarr; Production Approval
        </div>
    </div>
</body>
</html>
"""


def generate_status_page() -> str:
    return generate_html()


if __name__ == "__main__":
    os.makedirs("dist", exist_ok=True)
    output_path = os.path.join("dist", "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(generate_html())
    print(f"Generated {output_path} successfully.")
