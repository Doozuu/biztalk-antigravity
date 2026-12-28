# 업무 말투 변환기 (`biztalk_antigravity`)

하고 싶은 말을 편하게 입력하면, 메시지를 받는 상대방에 맞는 적절한 비즈니스 말투로 자동 변환해 주는 웹 서비스입니다.

![업무 말투 변환기 화면](./test_results/frontend/layout_side_by_side-2026-12-28T07-31-59-652Z.png)

---

## 주요 기능

- **수신 대상 4종 맞춤 변환**
  - `boss` (**상사 / 임원**): 격식 있는 경어체, 공손하고 간결한 보고 어조
  - `colleague` (**타팀 동료**): 정중하되 협조적인 업무 어조
  - `client` (**고객 / 외부**): 친절하고 신뢰감을 주는 서비스 어조
  - `team` (**팀 내 동료**): 간결하고 실무적인 어조
- **2열 나란히 배치 UI**: 원문 입력 영역과 변환 결과 영역을 한눈에 비교할 수 있는 반응형 레이아웃
- **상태 안내 및 클립보드 복사**: API 요청 중 로딩 표시(`변환 중...`) 및 원클릭 `[복사하기]` 지원

---

## 기술 스택

| 영역 | 기술 |
|---|---|
| 프론트엔드 | HTML5, CSS3, Vanilla JavaScript (ES6+) |
| 백엔드 | Python 3.12, FastAPI, Uvicorn, Pydantic |
| AI 연동 | LangChain, `langchain-upstage`, Upstage `solar-pro4` |
| 환경 변수 | `python-dotenv` (`.env` 내 `UPSTAGE_API_KEY`) |
| 배포 | GitHub, Vercel (`@vercel/python` + `@vercel/static`) |

---

## 디렉토리 구조

```text
biztalk_antigravity/
├── backend/
│   ├── main.py                 # FastAPI 앱, CORS, /health, 정적 파일 서빙
│   ├── routers/convert.py      # POST /api/convert 라우터
│   ├── services/tone_converter.py  # LangChain + solar-pro4 연동
│   ├── prompts/templates.py    # 수신 대상별 시스템 프롬프트
│   ├── models/schemas.py       # Pydantic 요청/응답 스키마
│   └── requirements.txt        # Python 패키지 의존성
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── plans/                      # 단계별 구현 계획 문서
├── test_results/               # Swagger UI 및 프론트엔드 E2E 테스트 보고서
├── vercel.json                 # Vercel 배포 설정
├── AGENTS.md                   # 프로젝트 작업 규칙
├── PRD_업무말투변환기.md        # 제품 요구사항 명세서
└── 개요서_업무말투변환기.md     # 프로젝트 개요서
```

---

## 로컬 실행 방법

### 1. 가상환경 생성 및 패키지 설치
```bash
python -m venv .venv
.venv\Scripts\activate  # macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt
```

### 2. 환경 변수 설정
프로젝트 루트에 `.env` 파일을 만들고 Upstage API 키를 입력합니다.
```env
UPSTAGE_API_KEY=your_api_key_here
```

### 3. 서버 실행
```bash
uvicorn main:app --reload --port 8000 --app-dir backend
```
- 웹 서비스: `http://localhost:8000`
- Swagger UI (로컬 API 문서): `http://localhost:8000/docs`
- 헬스 체크: `http://localhost:8000/health`

---

## API 명세

### `GET /health`
- 응답 (`200 OK`): `{"status": "ok"}`

### `POST /api/convert`
- 요청 본문:
  ```json
  {
    "text": "내일까지 보고서 제출 어려울 것 같음",
    "target_audience": "boss"
  }
  ```
- 응답 (`200 OK`):
  ```json
  {
    "converted_text": "내일 보고서 제출이 어려울 것으로 예상됩니다. 불편을 끼쳐드려 죄송합니다.",
    "target_audience": "boss",
    "original_text": "내일까지 보고서 제출 어려울 것 같음"
  }
  ```
- 오류 응답: `422` (입력 유효성 검증 실패), `500` (LLM API 호출 오류)

---

## Vercel 배포

[vercel.json](./vercel.json)을 통해 정적 프론트엔드(`frontend/`)와 FastAPI 백엔드(`backend/main.py`)를 함께 배포합니다.

1. Vercel 프로젝트 **Settings → General → Root Directory**를 프로젝트 루트(`./`)로 설정합니다.
2. **Settings → Environment Variables**에 `UPSTAGE_API_KEY`를 등록합니다.
3. GitHub에 푸시하면 `/api/*`, `/health`는 Python 서버리스 함수로, 나머지 경로는 `frontend/` 정적 페이지로 배포됩니다.
