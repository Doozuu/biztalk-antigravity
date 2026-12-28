# AGENTS.md — 업무 말투 변환기 (`biztalk_antigravity`)

이 문서는 Antigravity 에이전트가 `biztalk_antigravity` 프로젝트를 개발·유지보수할 때 반드시 참고하고 준수해야 하는 프로젝트 개요와 작업 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (One Day 바이브 코딩 프로젝트)
- **목적**: 사용자가 편하게 입력한 문장을 수신 대상에 맞는 적절한 비즈니스 언어로 자동 변환하는 웹 서비스
- **핵심 참고 문서**:
  - [개요서_업무말투변환기.md](./개요서_업무말투변환기.md) — 서비스 배경, 대상 사용자, 핵심 흐름
  - [PRD_업무말투변환기.md](./PRD_업무말투변환기.md) — 완료 기준, 기술 스택, API 명세, 구현 순서

### 수신 대상 (4종)
| 대상 코드 | 대상 | 변환 방향 |
|---|---|---|
| `boss` | 상사 / 임원 | 격식 있는 경어체, 공손하고 간결하게 |
| `colleague` | 타팀 동료 | 정중하되 협조적인 업무 어조 |
| `client` | 고객 / 외부 | 친절하고 신뢰감을 주는 서비스 어조 |
| `team` | 팀 내 동료 | 간결하고 실무적인 어조 |

---

## 2. 기술 스택 및 아키텍처

| 영역 | 기술 | 비고 |
|---|---|---|
| 프론트엔드 | HTML5 / CSS3 / Vanilla JS (ES6+) | 별도 프레임워크 미사용 |
| 백엔드 | Python 3.11+ / FastAPI / Uvicorn / Pydantic | 정적 페이지(`index.html`) 라우팅 및 `/docs` 포함 |
| AI 연동 | 최신 `langchain`, `langchain-upstage` | Upstage `solar-pro4` 모델 사용 |
| 환경 변수 | `python-dotenv` | `.env` 내 `UPSTAGE_API_KEY` 관리 |
| 배포 | GitHub / Vercel | 프론트엔드 및 백엔드 배포 |

### 핵심 API 명세
- `GET /health` → `{"status": "ok"}`
- `POST /api/convert`
  - 요청: `{"text": string, "target_audience": "boss" | "colleague" | "client" | "team"}`
  - 성공(200): `{"converted_text": string, "target_audience": string, "original_text": string}`
  - 오류: `422` (유효성 검증 실패), `500` (LLM API 호출 오류)

---

## 3. 프로젝트 구조

### 현재 상태
현재 루트에는 기획 문서(`PRD_업무말투변환기.md`, `개요서_업무말투변환기.md`), 환경 설정(`.env`, `.gitignore`), 그리고 에이전트 설정(`.agents/`)이 위치해 있습니다.

### 목표 디렉토리 구조 (PRD 기준)
```text
biztalk_antigravity/
├── .agents/
│   ├── mcp_config.json                 # github, context7, playwright MCP 설정
│   └── skills/
│       ├── frontend-design/SKILL.md    # UI 설계 가이드라인
│       └── karpathy-guidelines/SKILL.md# 코드 작성 원칙
├── .venv/                              # Python 가상환경
├── backend/
│   ├── main.py                         # FastAPI 앱, CORS, 정적 페이지 라우팅
│   ├── routers/convert.py              # /api/convert 라우터
│   ├── services/tone_converter.py      # LangChain + solar-pro4 연동
│   ├── prompts/templates.py            # 대상별 프롬프트 템플릿
│   ├── models/schemas.py               # Pydantic 요청/응답 스키마
│   └── requirements.txt                # 패키지 최신 버전 명시
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── .env                                # API 키 (Git 제외)
├── .gitignore
├── PRD_업무말투변환기.md
└── 개요서_업무말투변환기.md
```

---

## 4. 개발 범위 제한 (In-Scope / Out-of-Scope)

### 반드시 구현할 기능 (In-Scope)
- 텍스트 입력, 수신 대상 4종 선택, 변환 요청, 로딩 상태 표시, 결과 출력, 클립보드 복사
- FastAPI 서버 구동, CORS 설정, `/health`, `POST /api/convert`, `/docs`(Swagger UI), `index.html` 정적 라우팅

### 구현하지 않을 기능 (Out-of-Scope)
- 로그인 / 회원 기능
- 변환 이력 저장 및 DB 구성
- 에러 재시도 로직 등 과도한 복잡도 추가
- 요청받지 않은 부가 기능 및 과도한 디자인 고도화

---

## 5. Antigravity 필수 준수 규칙

### 5-1. 바이브 코딩 3원칙 (PRD 기반)
1. **완료 기준 우선**: PRD 체크리스트 항목만 구현합니다. 요청되지 않은 기능을 임의로 추가하지 않습니다.
2. **조사 먼저, 구현 나중**: `langchain-upstage`, `solar-pro4`, `fastapi` 등 외부 라이브러리·API 연동 전에는 반드시 **`context7` MCP** 또는 공식 문서를 먼저 조회해 최신 패키지 버전과 사용법을 확인한 뒤 코드를 작성합니다.
3. **버그 분석 먼저, 수정 나중**: 오류 발생 시 임의로 코드를 고치지 말고, 먼저 원인을 분석·설명한 후 수정을 진행합니다.

### 5-2. 코드 품질 및 변경 원칙 (`karpathy-guidelines` 준수)
- **Think Before Coding**: 모호한 요구사항이나 가정이 필요할 때는 임의로 추측하지 말고 먼저 질문하거나 가정을 명시합니다.
- **Simplicity First**: 단일 목적의 단순한 코드를 작성하고, 불필요한 추상화나 과도한 방어 코드를 넣지 않습니다.
- **Surgical Changes**: 요청된 작업과 직접 관련된 파일과 코드만 수정하며, 무관한 기존 코드나 주석을 임의로 변경하지 않습니다.
- **Goal-Driven Execution**: 작업 전 검증 가능한 완료 기준(예: 서버 기동, `/health` 응답, `/api/convert` 호출 확인)을 세우고 확인합니다.

### 5-3. UI/UX 설계 원칙 (`frontend-design` 준수)
- PRD의 "프레임워크 없는 HTML/CSS/JS, 핵심 기능 우선" 원칙을 유지하되, UI 작성·수정 시에는 [frontend-design 스킬](./.agents/skills/frontend-design/SKILL.md)을 따릅니다.
- 뻔한 AI 템플릿 스타일(불필요한 `ALL-CAPS` 라벨, 의미 없는 `01/02/03` 번호, 장식용 그라데이션 등)을 피하고, 색상·타이포그래피·레이아웃을 간결하게 계획한 뒤 구현합니다.
- 버튼·안내 문구는 사용자 관점의 명확한 능동 표현을 사용합니다(예: `변환하기`, `복사하기`).

### 5-4. 보안 및 환경 관리
- `.env` 파일의 내용을 읽거나 출력하거나 Git에 커밋하지 않습니다.
- `.gitignore`에는 `.env` 외에 `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`가 포함되도록 관리합니다.
- 패키지는 `.venv` 가상환경에 설치하며, `backend/requirements.txt`에 버전을 명시합니다.

### 5-5. MCP 도구 활용 및 검증
- **Context7**: 패키지(`fastapi`, `langchain-upstage` 등) 최신 API 및 버전 확인 시 사용합니다.
- **Playwright**: 프론트엔드 UI 렌더링, 수신 대상 선택, 변환 및 복사 동작 검증 시 활용할 수 있습니다.
- **GitHub**: 저장소 연동 및 푸시가 필요할 때 사용자 확인 후 사용합니다.

---

## 6. 실행 및 테스트 (Running & Testing)

### 6.1. 환경 설정
```bash
# Python venv를 사용한 가상환경 생성 및 의존성 설치
python -m venv .venv
.venv\Scripts\activate  # macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt
```

### 6.2. 백엔드 실행
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 6.3. 프론트엔드 확인
- `frontend/index.html`은 `http://localhost:8000` 으로 확인합니다. 

---

## 7. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
* 모든 변경사항이 발생하면 (예를 들어 기능이나 요구사항이 변경 되거나, 화면명세가 변경되거나, Source Code가 변경 되거나 라이브러리 버전이 변경되면) 관련된 markdown 문서들도 반드시 업데이트 합니다. 
* 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
* `@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 단계별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.

---

## 8. Plan을 수립한 결과를 plans/ 폴더에 md 형식으로 저장하세요.
* 단계별 구현을 요청하면 먼저 단계별 plan markdown 문서를 @plans/ 폴더 아래에 작성하세요.