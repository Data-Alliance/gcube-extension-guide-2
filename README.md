# gcube Extension Guide

VSCode gcube Extension 튜토리얼 실습용 컨테이너 이미지입니다.  
`config.yaml`을 수정하고 push하면 빌드된 이미지에 반영되며, 워크로드 배포 시 `THEME` 환경변수로 화면 테마를 바꿀 수 있습니다.

## 프로젝트 구조

```
.
├── .github/
│   └── workflows/
│       └── build.yml     # GitHub Actions 빌드 & GHCR 푸시
├── Dockerfile
├── main.py               # FastAPI 앱
├── config.yaml           # 화면에 표시될 내용 설정 (직접 수정)
├── .dockerignore
└── README.md
```

## 사용 방법

### 1 — config.yaml 수정 후 push

`config.yaml`을 열어 원하는 내용으로 수정합니다.

```yaml
title: "gcube Extension Guide"
subtitle: "VSCode gcube Extension 튜토리얼용 컨테이너가 정상적으로 실행 중입니다."
author: "your-name"
```

| 항목 | 설명 | 화면 위치 |
|------|------|-----------|
| `title` | 메인 제목 | 화면 상단 h1 |
| `subtitle` | 설명 문구 | 제목 아래 |
| `author` | 이름 또는 팀명 | 하단 footer |

수정 후 push하면 GitHub Actions가 자동으로 이미지를 빌드합니다.

```bash
git add config.yaml
git commit -m "config: update title and subtitle"
git push
```

### 2 — THEME 환경변수로 테마 변경

gcube 워크로드 배포 시 컨테이너 환경변수에 `THEME` 값을 설정합니다.

| 값 | 설명 |
|----|------|
| `gcube` | 기본값 — 보라색/검정 그라데이션 |
| `dark` | 순수 검정 다크 테마 |
| `light` | 흰 배경 라이트 테마 |

값을 설정하지 않으면 `gcube` 테마가 적용됩니다.

## API 엔드포인트

| 엔드포인트 | 설명 |
|-----------|------|
| `GET /` | 메인 화면 |
| `GET /health` | 헬스체크 |
| `GET /info` | 컨테이너 상세 정보 |
| `GET /docs` | Swagger UI |

## gcube 워크로드 배포 설정

| 항목 | 값 |
|------|-----|
| 컨테이너 이미지 | `ghcr.io/chaeyoon-08/gcube-extension-guide-2:latest` |
| 컨테이너 포트 | `8080` |
| GPU | 불필요 |

## 버전 히스토리

| 버전 | 내용 |
|------|------|
| latest | config.yaml 커스터마이징, THEME 환경변수 지원 (gcube / dark / light) |