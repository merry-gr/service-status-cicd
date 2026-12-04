import argparse
import os
from datetime import datetime, timezone

APP_VERSION = "2.0.0"
SERVICE_NAME = "CampusAuth & API Gateway"
STATUS_TITLE = "All Systems Operational — v2.0"
STATUS_MESSAGE = "Multi-region gateway upgraded. Zero downtime detected."
STATUS_COLOR = "#059669"  # Emerald Green


def generate_html(env_name: str, commit_sha: str) -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{SERVICE_NAME} - Status ({env_name.upper()})</title>
    <style>
        body {{
            font-family: system-ui, -apple-system, sans-serif;
            background: #f1f5f9;
            color: #0f172a;
            padding: 3rem 1.5rem;
            margin: 0;
        }}
        .card {{
            max-width: 640px;
            margin: auto;
            background: #ffffff;
            border-radius: 14px;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
            overflow: hidden;
        }}
        .header {{
            background: {STATUS_COLOR};
            color: #ffffff;
            padding: 1.75rem;
        }}
        .badge {{
            display: inline-block;
            background: rgba(255, 255, 255, 0.22);
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }}
        h1 {{
            margin: 0.75rem 0 0.35rem;
            font-size: 1.65rem;
        }}
        .subtitle {{
            margin: 0;
            opacity: 0.95;
            font-size: 0.98rem;
        }}
        .content {{
            padding: 1.75rem;
            line-height: 1.7;
        }}
        .meta-row {{
            margin: 0.45rem 0;
        }}
        code {{
            background: #e2e8f0;
            padding: 0.2rem 0.45rem;
            border-radius: 5px;
            font-size: 0.9rem;
        }}
    </style>
</head>
<body>
    <div class="card">
        <div class="header">
            <span class="badge">Environment: {env_name}</span>
            <h1>{STATUS_TITLE}</h1>
            <p class="subtitle">{STATUS_MESSAGE}</p>
        </div>
        <div class="content">
            <div class="meta-row"><strong>Service:</strong> <code>{SERVICE_NAME}</code></div>
            <div class="meta-row"><strong>Release Version:</strong> <code>{APP_VERSION}</code></div>
            <div class="meta-row"><strong>Commit SHA:</strong> <code>{commit_sha}</code></div>
            <div class="meta-row"><strong>Last Updated:</strong> {timestamp}</div>
        </div>
    </div>
</body>
</html>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env", default=os.getenv("DEPLOY_ENV", "local"))
    parser.add_argument("--sha", default=os.getenv("CI_COMMIT_SHORT_SHA", "0000000"))
    args = parser.parse_args()
    print(generate_html(args.env, args.sha))