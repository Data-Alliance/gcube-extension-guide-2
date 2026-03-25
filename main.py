from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import platform
import os
import yaml
from datetime import datetime
from pathlib import Path

app = FastAPI(title="gcube Extension Guide")

config_path = Path(__file__).parent / "config.yaml"
with open(config_path, "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

TITLE    = config.get("title",    "gcube Extension Guide")
SUBTITLE = config.get("subtitle", "")
AUTHOR   = config.get("author",   "")
THEME    = os.environ.get("THEME", "gcube").lower()

THEMES = {
    "gcube": {
        "bg":                 "linear-gradient(135deg, #0a0a1a 0%, #12063a 50%, #0d0d1f 100%)",
        "card_bg":            "rgba(255,255,255,0.04)",
        "card_border":        "rgba(124,58,237,0.3)",
        "card_border_hover":  "#7c3aed",
        "badge_bg":           "rgba(124,58,237,0.15)",
        "badge_border":       "#7c3aed",
        "badge_color":        "#a78bfa",
        "accent":             "#a78bfa",
        "accent_dark":        "#7c3aed",
        "method_bg":          "rgba(124,58,237,0.25)",
        "ok_color":           "#7c9e8f",
        "text_primary":       "#e6edf3",
        "text_muted":         "#8b949e",
        "divider":            "rgba(255,255,255,0.06)",
        "footer":             "#484f58",
    },
    "dark": {
        "bg":                 "#0f0f18",
        "card_bg":            "#17172a",
        "card_border":        "rgba(124,58,237,0.2)",
        "card_border_hover":  "#7c3aed",
        "badge_bg":           "rgba(124,58,237,0.12)",
        "badge_border":       "#6d28d9",
        "badge_color":        "#c4b5fd",
        "accent":             "#c4b5fd",
        "accent_dark":        "#6d28d9",
        "method_bg":          "rgba(109,40,217,0.2)",
        "ok_color":           "#7c9e8f",
        "text_primary":       "#ddd6fe",
        "text_muted":         "#7c7a9e",
        "divider":            "rgba(196,181,253,0.08)",
        "footer":             "#4c4a6e",
    },
    "light": {
        "bg":                 "#f5f3ff",
        "card_bg":            "#ffffff",
        "card_border":        "#ddd6fe",
        "card_border_hover":  "#7c3aed",
        "badge_bg":           "#ede9fe",
        "badge_border":       "#a78bfa",
        "badge_color":        "#6d28d9",
        "accent":             "#7c3aed",
        "accent_dark":        "#5b21b6",
        "method_bg":          "#ede9fe",
        "ok_color":           "#5a8a7a",
        "text_primary":       "#1e1b4b",
        "text_muted":         "#6b7280",
        "divider":            "#e9e5f8",
        "footer":             "#9ca3af",
    },
}

t = THEMES.get(THEME, THEMES["gcube"])

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>__TITLE__</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', sans-serif;
      background: __BG__;
      color: __TEXT_PRIMARY__;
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
      background: __BADGE_BG__;
      border: 1px solid __BADGE_BORDER__;
      color: __BADGE_COLOR__;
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
      background: __BADGE_COLOR__;
      border-radius: 50%;
      animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.3; }
    }
    h1 { font-size: 32px; font-weight: 700; margin-bottom: 10px; text-align: center; color: __TEXT_PRIMARY__; }
    .subtitle { color: __TEXT_MUTED__; font-size: 15px; margin-bottom: 48px; text-align: center; }
    .section-title {
      width: 100%;
      max-width: 860px;
      font-size: 11px;
      font-weight: 600;
      color: __TEXT_MUTED__;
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
      background: __CARD_BG__;
      border: 1px solid __CARD_BORDER__;
      border-radius: 12px;
      padding: 24px;
    }
    .card h2 {
      font-size: 13px;
      font-weight: 600;
      color: __TEXT_MUTED__;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      margin-bottom: 16px;
    }
    .info-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 8px 0;
      border-bottom: 1px solid __DIVIDER__;
      font-size: 14px;
    }
    .info-row:last-child { border-bottom: none; }
    .info-row .label { color: __TEXT_MUTED__; }
    .info-row .value { color: __TEXT_PRIMARY__; font-weight: 500; }
    .info-row .value.accent { color: __ACCENT__; }
    .info-row .value.ok { color: __OK_COLOR__; }
    .endpoints {
      width: 100%;
      max-width: 860px;
      margin-bottom: 32px;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .endpoint {
      display: flex;
      align-items: center;
      gap: 12px;
      background: __CARD_BG__;
      border: 1px solid __CARD_BORDER__;
      border-radius: 8px;
      padding: 12px 16px;
      font-size: 14px;
      text-decoration: none;
      color: __TEXT_PRIMARY__;
      transition: border-color 0.15s;
    }
    .endpoint:hover { border-color: __CARD_BORDER_HOVER__; }
    .method {
      font-size: 11px;
      font-weight: 700;
      padding: 2px 8px;
      border-radius: 4px;
      min-width: 44px;
      text-align: center;
      background: __METHOD_BG__;
      color: __ACCENT__;
      border: 1px solid __ACCENT_DARK__;
    }
    .path { color: __ACCENT__; font-family: monospace; }
    .desc { color: __TEXT_MUTED__; margin-left: auto; font-size: 13px; }
    footer { margin-top: 48px; color: __FOOTER__; font-size: 13px; }
  </style>
</head>
<body>
  <div class="badge">워크로드 배포 성공</div>
  <h1>__TITLE__</h1>
  <p class="subtitle">__SUBTITLE__</p>

  <div class="grid">
    <div class="card">
      <h2>컨테이너 정보</h2>
      <div class="info-row"><span class="label">상태</span><span class="value accent">● Running</span></div>
      <div class="info-row"><span class="label">Python</span><span class="value">__PYTHON_VERSION__</span></div>
      <div class="info-row"><span class="label">OS</span><span class="value">__OS_INFO__</span></div>
      <div class="info-row"><span class="label">포트</span><span class="value">8080</span></div>
    </div>
    <div class="card">
      <h2>API 상태</h2>
      <div class="info-row"><span class="label">GET /</span><span class="value ok">200 OK</span></div>
      <div class="info-row"><span class="label">GET /health</span><span class="value ok">200 OK</span></div>
      <div class="info-row"><span class="label">GET /info</span><span class="value ok">200 OK</span></div>
      <div class="info-row"><span class="label">시작 시각</span><span class="value">__STARTED_AT__</span></div>
    </div>
  </div>

  <div class="section-title">API 엔드포인트</div>
  <div class="endpoints">
    <a class="endpoint" href="/health" target="_blank">
      <span class="method">GET</span><span class="path">/health</span><span class="desc">헬스체크</span>
    </a>
    <a class="endpoint" href="/info" target="_blank">
      <span class="method">GET</span><span class="path">/info</span><span class="desc">컨테이너 상세 정보</span>
    </a>
    <a class="endpoint" href="/docs" target="_blank">
      <span class="method">GET</span><span class="path">/docs</span><span class="desc">Swagger UI</span>
    </a>
  </div>

  <footer>__AUTHOR__ · __YEAR__</footer>
</body>
</html>"""

STARTED_AT = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def render_html():
    return (HTML_TEMPLATE
        .replace("__BG__",                t["bg"])
        .replace("__CARD_BG__",           t["card_bg"])
        .replace("__CARD_BORDER__",       t["card_border"])
        .replace("__CARD_BORDER_HOVER__", t["card_border_hover"])
        .replace("__BADGE_BG__",          t["badge_bg"])
        .replace("__BADGE_BORDER__",      t["badge_border"])
        .replace("__BADGE_COLOR__",       t["badge_color"])
        .replace("__ACCENT__",            t["accent"])
        .replace("__ACCENT_DARK__",       t["accent_dark"])
        .replace("__METHOD_BG__",         t["method_bg"])
        .replace("__OK_COLOR__",          t["ok_color"])
        .replace("__TEXT_PRIMARY__",      t["text_primary"])
        .replace("__TEXT_MUTED__",        t["text_muted"])
        .replace("__DIVIDER__",           t["divider"])
        .replace("__FOOTER__",            t["footer"])
        .replace("__TITLE__",             TITLE)
        .replace("__SUBTITLE__",          SUBTITLE)
        .replace("__AUTHOR__",            AUTHOR)
        .replace("__PYTHON_VERSION__",    platform.python_version())
        .replace("__OS_INFO__",           f"{platform.system()} {platform.release()}")
        .replace("__STARTED_AT__",        STARTED_AT)
        .replace("__YEAR__",              str(datetime.now().year))
    )


@app.get("/", response_class=HTMLResponse)
def index():
    return render_html()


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
        "theme": THEME,
        "started_at": STARTED_AT,
    }