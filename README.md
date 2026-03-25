# gcube Extension Guide

VSCode gcube Extension 튜토리얼 실습용 컨테이너 이미지입니다.  
워크로드 배포 후 서비스 URL에 접속하면 배포 성공 화면을 바로 확인할 수 있습니다.

## 프로젝트 구조

```
.
├── .github/
│   └── workflows/
│       └── build.yml        # GitHub Actions 빌드 & GHCR 푸시
├── Dockerfile               # python:3.11-slim 기반 경량 이미지
├── main.py                  # FastAPI 앱
├── .dockerignore
└── README.md
```

## 패키지 스펙

| 항목 | 버전 |
|------|------|
| Base Image | `python:3.11-slim` |
| Python | 3.11 |
| FastAPI | latest |
| Uvicorn | latest |

## 포트

| 포트 | 용도 |
|------|------|
| `8080` | FastAPI 서버 (외부 노출) |

## 화면 구성

서비스 URL 접속 시 아래 항목을 확인할 수 있습니다.

- **배포 성공 배지** — 컨테이너가 정상 실행 중임을 표시
- **컨테이너 정보** — Python 버전, OS, 포트, 시작 시각
- **API 상태** — 각 엔드포인트 응답 상태
- **실습 패널** — `WELCOME_MESSAGE` 환경변수 실습 안내
- **API 엔드포인트 목록** — 클릭하면 바로 응답 확인 가능

## API 엔드포인트

| 엔드포인트 | 설명 |
|-----------|------|
| `GET /` | 배포 성공 웹 화면 |
| `GET /health` | 헬스체크 (`{"status": "ok"}`) |
| `GET /info` | 컨테이너 상세 정보 (Python, OS, 시작 시각 등) |
| `GET /echo?text=hello` | 입력한 텍스트를 그대로 돌려주는 에코 API |
| `GET /docs` | Swagger UI (API 직접 실행 가능) |

## 환경변수

| 변수 | 기본값 | 설명 |
|------|--------|------|
| `WELCOME_MESSAGE` | `VSCode gcube Extension 튜토리얼용 컨테이너가 정상적으로 실행 중입니다.` | 메인 화면에 표시되는 문구 |

## 사용 방법

### 1 — 환경변수로 화면 문구 바꾸기

gcube 워크로드 배포 시 컨테이너 환경변수에 아래 값을 추가합니다.

```
WELCOME_MESSAGE=안녕하세요! 제가 직접 배포한 컨테이너입니다.
```

재배포 후 서비스 URL에 접속하면 메인 화면의 문구가 바뀐 것을 확인할 수 있습니다.

### 2 — Swagger UI에서 API 직접 실행해보기

1. 서비스 URL 뒤에 `/docs` 를 붙여 접속합니다.  
   예: `https://xxxx.service.gcube.ai:24999/docs`
2. `/echo` 엔드포인트를 클릭합니다.
3. **Try it out** → `text` 파라미터에 원하는 텍스트 입력 → **Execute** 클릭
4. 응답으로 입력한 텍스트의 에코, 길이, 대문자, 역순이 반환됩니다.

```json
{
  "echo": "hello",
  "length": 5,
  "upper": "HELLO",
  "reversed": "olleh"
}
```

## gcube 워크로드 배포 설정

| 항목 | 값 |
|------|-----|
| 컨테이너 이미지 | `ghcr.io/chaeyoon-08/gcube-extension-guide-2:latest` |
| 컨테이너 포트 | `8080` |
| GPU | 불필요 (가장 저렴한 Tier3 스펙으로 충분) |

## 버전 히스토리

| 버전 | 내용 |
|------|------|
| latest | 최초 릴리즈 - FastAPI 배포 성공 화면, WELCOME_MESSAGE 환경변수, /echo 엔드포인트 |