from flask import Flask, jsonify
import socket
import threading
import os
from datetime import datetime

app = Flask(__name__)
request_count = 0

APP_VERSION = os.getenv("APP_VERSION", "1.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "Dev")

def generate_load():
    while True:
        for i in range(15000000):
            _ = i * i

@app.route("/")
def home():
    global request_count
    request_count += 1

    pod_name = socket.gethostname()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>ScaleMate</title>
        <style>
            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #e0f2fe, #f8fafc);
                color: #0f172a;
            }}
            .container {{
                max-width: 1000px;
                margin: 40px auto;
                padding: 20px;
            }}
            .header {{
                text-align: center;
                margin-bottom: 30px;
            }}
            .header h1 {{
                font-size: 42px;
                color: #2563eb;
                margin-bottom: 8px;
            }}
            .header p {{
                font-size: 18px;
                color: #475569;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 20px;
            }}
            .card {{
                background: white;
                padding: 24px;
                border-radius: 18px;
                box-shadow: 0 8px 25px rgba(0,0,0,0.08);
            }}
            .card h3 {{
                margin-top: 0;
                color: #1e293b;
            }}
            .value {{
                font-size: 22px;
                font-weight: bold;
                color: #2563eb;
            }}
            .status {{
                color: #16a34a;
                font-weight: bold;
            }}
            .btn {{
                display: inline-block;
                margin-top: 20px;
                padding: 12px 22px;
                background: #2563eb;
                color: white;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                color: #64748b;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🚀 ScaleMate</h1>
                <p>Kubernetes Auto Scaling CI/CD Demo Platform</p>
            </div>

            <div class="grid">
                <div class="card">
                    <h3>Application Status</h3>
                    <p class="value status">Running</p>
                    <p>Health endpoint: <b>/health</b></p>
                </div>

                <div class="card">
                    <h3>Pod / Container Info</h3>
                    <p class="value">{pod_name}</p>
                    <p>This value changes when Kubernetes creates new pods.</p>
                </div>

                <div class="card">
                    <h3>Traffic Info</h3>
                    <p>Requests Served</p>
                    <p class="value">{request_count}</p>
                </div>

                <div class="card">
                    <h3>Deployment Info</h3>
                    <p>Version: <b>{APP_VERSION}</b></p>
                    <p>Environment: <b>{ENVIRONMENT}</b></p>
                    <p>Time: <b>{current_time}</b></p>
                </div>
            </div>

            <div style="text-align:center;">
                <a class="btn" href="/load">Generate CPU Load</a>
                <a class="btn" href="/api">View API JSON</a>
            </div>

            <div class="footer">
                Built with Flask, Docker, GitHub Actions and Kubernetes HPA
            </div>
        </div>
    </body>
    </html>
    """

@app.route("/api")
def api():
    return jsonify({
        "app": "ScaleMate",
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "pod_name": socket.gethostname(),
        "requests_served": request_count,
        "status": "Running"
    })

@app.route("/health")
def health():
    return "OK", 200

@app.route("/load")
def load():
    thread = threading.Thread(target=generate_load)
    thread.daemon = True
    thread.start()
    return """
    <h2>CPU Load generation started 🚀</h2>
    <p>This helps Kubernetes HPA scale pods when deployed in Kubernetes.</p>
    <a href="/">Back to Dashboard</a>
    """, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
