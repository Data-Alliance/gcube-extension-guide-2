from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import platform
import os
from datetime import datetime

app = FastAPI(title="gcube Extension Guide")

HTML = """
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>gcube Extension Guide</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Segoe UI', sans-serif;
      background: #0d1117;
      color: #e6edf3;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 48px 24px;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: #1a3a2a;
      border: 1px solid #2ea043;
      color: #3fb950;
      font-size: 13px;
      font-weight: 600;
      padding: 6px 14px;
      border-radius: 20px;
      margin-bottom: 28px;
    }

    .badge::before {
      content: '';
      width: 8px;
      height: 8px;
      background: #3fb950;
      border-radius: 50%;
      animation: pulse 1.5s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.3; }
    }

    h1 {
      font-size: 32px;
      font-weight: 700;
      margin-bottom: 10px;
      text-align: center;
    }

    .subtitle {
      color: #8b949e;
      font-size: 15px;
      margin-bottom: 48px;
      text-align: center;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 16px;
      width: 100%;
      max-width: 860px;
      margin-bottom: 32px;
    }

    .card {
      background: #161b22;
      border: 1px solid #30363d;
      border-radius: 12px;
      padding: 24px;
    }

    .card h2 {
      font-size: 13px;
      font-weight: 600;
      color: #8b949e;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 16px;
    }

    .info-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 8px 0;
      border-bottom: 1px solid #21262d;
      font-size: 14px;
    }

    .info-row:last-child { border-bottom: none; }

    .info-row .label { color: #8b949e; }
    .info-row .value { color: #e6edf3; font-weight: 500; }
    .info-row .value.green { color: #3fb950; }

    .endpoints {
      width: 100%;
      max-width: 860px;
    }

    .endpoint {
      display: flex;
      align-items: center;
      gap: 12px;
      background: #161b22;
      border: 1px solid #30363d;
      border-radius: 8px;
      padding: 12px 16px;
      margin-bottom: 8px;
      font-size: 14px;
      text-decoration: none;
      color: #e6edf3;
      transition: border-color 0.15s;
    }

    .endpoint:hover { border-color: #58a6ff; }

    .method {
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 4px;
      min-width: 44px;
      text-align: center;
    }

    .get { background: #0d419d; color: #79c0ff; }

    .path { color: #79c0ff; font-family: monospace; }
    .desc { color: #8b949e; margin-left: auto; }

    footer {
      margin-top: 48px;
      color: #484f58;
      font-size: 13px;
    }
  </style>
</head>
<body>

  <div class="badge">워크로드 배포 성공</div>

  <h1>🚀 gcube Extension Guide</h1>
  <p class="subtitle">VSCode gcube Extension 튜토리얼용 컨테이너가 정상적으로 실행 중입니다.</p>

  <div class="grid">
    <div class="card">
      <h2>컨테이너 정보</h2>
      <div class="info-row">
        <span class="label">상태</span>
        <span class="value green">● Running</span>
      </div>
      <div class="info-row">
        <span class="label">Python</span>
        <span class="value">{python_version}</span>
      </div>
      <div class="info-row">
        <span class="label">OS</span>
        <span class="value">{os_info}</span>
      </div>
      <div class="info-row">
        <span class="label">포트</span>
        <span class="value">8080</span>
      </div>
    </div>

    <div class="card">
      <h2>API 상태</h2>
      <div class="info-row">
        <span class="label">GET /</span>
        <span class="value green">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">GET /health</span>
        <span class="value green">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">GET /info</span>
        <span class="value green">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">시작 시각</span>
        <span class="value">{started_at}</span>
      </div>
    </div>
  </div>

  <div class="endpoints">
    <a class="endpoint" href="/health" target="_blank">
      <span class="method get">GET</span>
      <span class="path">/health</span>
      <span class="desc">헬스체크</span>
    </a>
    <a class="endpoint" href="/info" target="_blank">
      <span class="method get">GET</span>
      <span class="path">/info</span>
      <span class="desc">컨테이너 상세 정보</span>
    </a>
    <a class="endpoint" href="/docs" target="_blank">
      <span class="method get">GET</span>
      <span class="path">/docs</span>
      <span class="desc">Swagger UI</span>
    </a>
  </div>

  <footer>gcube Extension Guide · {year}</footer>

</body>
</html>
"""

STARTED_AT = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@app.get("/", response_class=HTMLResponse)
def index():
    return HTML.format(
        python_version=platform.python_version(),
        os_info=f"{platform.system()} {platform.release()}",
        started_at=STARTED_AT,
        year=datetime.now().year,
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/info")
def info():
    return {
        "status": "running",
        "python": platform.python_version(),
        "os": f"{platform.system()} {platform.release()}",
        "port": 8080,
        "started_at": STARTED_AT,
    }