from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import platform
import os
from datetime import datetime

app = FastAPI(title="gcube Extension Guide")

WELCOME_MESSAGE = os.environ.get("WELCOME_MESSAGE", "VSCode gcube Extension 튜토리얼용 컨테이너가 정상적으로 실행 중입니다.")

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
      background: linear-gradient(135deg, #0a0a1a 0%, #12063a 50%, #0d0d1f 100%);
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
      background: rgba(124, 58, 237, 0.15);
      border: 1px solid #7c3aed;
      color: #a78bfa;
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
      background: #a78bfa;
      border-radius: 50%;
      animation: pulse 1.5s infinite;
    }

    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.3; }
    }

    h1 { font-size: 32px; font-weight: 700; margin-bottom: 10px; text-align: center; }

    .subtitle { color: #8b949e; font-size: 15px; margin-bottom: 48px; text-align: center; }

    .section-title {
      width: 100%;
      max-width: 860px;
      font-size: 11px;
      font-weight: 600;
      color: #8b949e;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 10px;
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
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(124, 58, 237, 0.3);
      border-radius: 12px;
      padding: 24px;
      backdrop-filter: blur(10px);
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
      border-bottom: 1px solid rgba(255,255,255,0.06);
      font-size: 14px;
    }

    .info-row:last-child { border-bottom: none; }
    .info-row .label { color: #8b949e; }
    .info-row .value { color: #e6edf3; font-weight: 500; }
    .info-row .value.purple { color: #a78bfa; }

    .welcome-card {
      width: 100%;
      max-width: 860px;
      background: rgba(124, 58, 237, 0.08);
      border: 1px solid rgba(124, 58, 237, 0.4);
      border-radius: 12px;
      padding: 20px 24px;
      margin-bottom: 32px;
    }

    .welcome-card .welcome-label {
      font-size: 11px;
      font-weight: 600;
      color: #7c3aed;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 8px;
    }

    .welcome-card .welcome-text {
      font-size: 15px;
      color: #e6edf3;
    }

    .welcome-card .welcome-hint {
      font-size: 12px;
      color: #6b7280;
      margin-top: 8px;
    }

    .welcome-card .welcome-hint code {
      background: rgba(124, 58, 237, 0.2);
      color: #a78bfa;
      padding: 1px 6px;
      border-radius: 4px;
      font-family: monospace;
    }

    .endpoints { width: 100%; max-width: 860px; margin-bottom: 32px; display: flex; flex-direction: column; gap: 8px; }

    .endpoint {
      display: flex;
      align-items: center;
      gap: 12px;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(124, 58, 237, 0.3);
      border-radius: 8px;
      padding: 12px 16px;
      font-size: 14px;
      text-decoration: none;
      color: #e6edf3;
      transition: border-color 0.15s, background 0.15s;
    }

    .endpoint:hover {
      border-color: #7c3aed;
      background: rgba(124, 58, 237, 0.1);
    }

    .method {
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 4px;
      min-width: 44px;
      text-align: center;
    }

    .get { background: rgba(124, 58, 237, 0.25); color: #a78bfa; border: 1px solid #7c3aed; }
    .path { color: #a78bfa; font-family: monospace; }
    .desc { color: #8b949e; margin-left: auto; font-size: 13px; }

    footer { margin-top: 48px; color: #484f58; font-size: 13px; }
  </style>
</head>
<body>

  <div class="badge">워크로드 배포 성공</div>

  <h1>gcube Extension Guide</h1>
  <p class="subtitle">__WELCOME_MESSAGE__</p>

  <div class="grid">
    <div class="card">
      <h2>컨테이너 정보</h2>
      <div class="info-row">
        <span class="label">상태</span>
        <span class="value purple">● Running</span>
      </div>
      <div class="info-row">
        <span class="label">Python</span>
        <span class="value">__PYTHON_VERSION__</span>
      </div>
      <div class="info-row">
        <span class="label">OS</span>
        <span class="value">__OS_INFO__</span>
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
        <span class="value purple">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">GET /health</span>
        <span class="value purple">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">GET /info</span>
        <span class="value purple">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">GET /echo</span>
        <span class="value purple">200 OK</span>
      </div>
      <div class="info-row">
        <span class="label">시작 시각</span>
        <span class="value">__STARTED_AT__</span>
      </div>
    </div>
  </div>

  <div class="section-title">실습 — 환경변수로 메시지 바꾸기</div>
  <div class="welcome-card">
    <div class="welcome-label">WELCOME_MESSAGE</div>
    <div class="welcome-text">__WELCOME_MESSAGE__</div>
    <div class="welcome-hint">
      gcube 워크로드의 컨테이너 환경변수에서 <code>WELCOME_MESSAGE</code> 값을 바꾸고 재배포하면 이 문구가 바뀝니다.
    </div>
  </div>

  <div class="section-title">API 엔드포인트</div>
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
    <a class="endpoint" href="/echo?text=hello" target="_blank">
      <span class="method get">GET</span>
      <span class="path">/echo?text=hello</span>
      <span class="desc">텍스트 에코 — Swagger에서 직접 실행해보세요</span>
    </a>
    <a class="endpoint" href="/docs" target="_blank">
      <span class="method get">GET</span>
      <span class="path">/docs</span>
      <span class="desc">Swagger UI</span>
    </a>
  </div>

  <footer>gcube Extension Guide · __YEAR__</footer>

</body>
</html>
"""

STARTED_AT = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@app.get("/", response_class=HTMLResponse)
def index():
    html = HTML \
        .replace("__WELCOME_MESSAGE__", WELCOME_MESSAGE) \
        .replace("__PYTHON_VERSION__", platform.python_version()) \
        .replace("__OS_INFO__", f"{platform.system()} {platform.release()}") \
        .replace("__STARTED_AT__", STARTED_AT) \
        .replace("__YEAR__", str(datetime.now().year))
    return html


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
        "welcome_message": WELCOME_MESSAGE,
    }


@app.get("/echo")
def echo(text: str = ""):
    return {
        "echo": text,
        "length": len(text),
        "upper": text.upper(),
        "reversed": text[::-1],
    }