# STEP 2. 백엔드 구현 — 계획 문서

- **상태**: 구현 및 실제 `solar-pro4` API 호출 검증 완료
- **참고 문서**: [PRD_업무말투변환기.md](../PRD_업무말투변환기.md), [AGENTS.md](../AGENTS.md)

---

## 1. 목표 및 완료 기준
`PRD_업무말투변환기.md`의 백엔드 완료 체크리스트 및 API 명세를 충족하는 FastAPI 백엔드를 구현한다.

- `GET /health` → `{"status": "ok"}` 반환
- `POST /api/convert` → `text`(1자 이상)와 `target_audience`(`boss` / `colleague` / `client` / `team`) 검증 후 Upstage `solar-pro4`로 변환 결과 반환
  - 성공(200): `{"converted_text": ..., "target_audience": ..., "original_text": ...}`
  - 유효성 검증 실패(422) / LLM 호출 오류(500) 처리
- `.env`에서 `UPSTAGE_API_KEY` 로드 (`python-dotenv`)
- CORS 설정 및 Swagger UI(`/docs`) 확인
- `frontend/` 정적 페이지(`index.html`) 라우팅 설정
- 로컬 실행(`uvicorn main:app --reload --port 8000`) 및 엔드포인트 동작 검증

---

## 2. 사전 조사 결과 (`context7` MCP 확인)
- **`langchain-upstage` (`0.7.7`)**: `ChatUpstage(model="solar-pro4")`를 사용하며, 환경 변수 `UPSTAGE_API_KEY`를 자동 참조한다. `SystemMessage`와 `HumanMessage` 리스트를 `chat.invoke([...])`에 전달하고 `response.content`로 결과를 추출한다.
- **`fastapi` (`0.169.1`)**: `CORSMiddleware`로 CORS를 허용하고, API 라우터(`/api/convert`, `/health`) 등록 후 `StaticFiles(directory=..., html=True)`를 `/`에 마운트하면 `index.html`, `css/`, `js/` 정적 서빙과 `/docs` Swagger UI가 함께 동작한다.

---

## 3. 구현 대상 파일 및 순서

1. **[backend/models/schemas.py](../backend/models/schemas.py)**
   - `TargetAudience = Literal["boss", "colleague", "client", "team"]`
   - `ConvertRequest(BaseModel)`: `text: str = Field(..., min_length=1)`, `target_audience: TargetAudience` (공백만 있는 입력도 방지)
   - `ConvertResponse(BaseModel)`: `converted_text: str`, `target_audience: TargetAudience`, `original_text: str`
2. **[backend/prompts/templates.py](../backend/prompts/templates.py)**
   - `PROMPTS: dict[str, str]` — `boss`, `colleague`, `client`, `team` 4종 수신 대상별 시스템 프롬프트 정의
3. **[backend/services/tone_converter.py](../backend/services/tone_converter.py)**
   - `load_dotenv()`로 `.env` 로드
   - `ChatUpstage(model="solar-pro4")` 초기화 및 `convert_tone(text: str, target_audience: str) -> str` 함수 구현
4. **[backend/routers/convert.py](../backend/routers/convert.py)**
   - `APIRouter()` 생성 및 `@router.post("/convert", response_model=ConvertResponse)` 구현
   - 서비스 호출 실패 시 `HTTPException(status_code=500, detail="LLM API 호출 중 오류가 발생했습니다.")` 반환
5. **[backend/main.py](../backend/main.py)**
   - `FastAPI` 앱 생성, `CORSMiddleware` 설정
   - `GET /health` 엔드포인트 구현
   - `convert.router`를 `prefix="/api"`로 등록
   - `frontend/` 디렉토리 정적 파일(`html=True`) 마운트

---

## 4. 검증 계획 및 결과
1. `import main` 및 `FastAPI TestClient` 검증 완료:
   - `GET /health` → `200`, `{"status": "ok"}`
   - `GET /docs` → `200` (Swagger UI 확인)
   - `POST /api/convert` 빈 문자열 입력 → `422` 유효성 검증 확인
   - `OPTIONS /api/convert` CORS 헤더(`Access-Control-Allow-Origin: *`) 확인
2. 실제 Upstage `solar-pro4` 외부 API 호출 검증 완료:
   - `POST /api/convert` (`target_audience: "boss"`, `text: "내일까지 보고서 제출 어려울 것 같음"`) → `200 OK` 및 변환 결과 반환 확인
3. `PRD_업무말투변환기.md`의 백엔드 체크리스트 및 `STEP 2` 완료(`- [x]`) 반영 완료.
