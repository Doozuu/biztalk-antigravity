# STEP 3. 프론트엔드 구현 — 계획 문서

- **상태**: 구현 및 Playwright E2E 검증 완료
- **참고 문서**: [PRD_업무말투변환기.md](../PRD_업무말투변환기.md), [AGENTS.md](../AGENTS.md), [frontend-design SKILL.md](../.agents/skills/frontend-design/SKILL.md)

---

## 1. 목표 및 완료 기준
`PRD_업무말투변환기.md`의 프론트엔드 완료 체크리스트(F-01 ~ F-06)를 충족하는 정적 웹 UI를 프레임워크 없이(HTML5 / CSS3 / Vanilla JS) 구현한다.

- 텍스트 입력창 제공
- 수신 대상 4종(`boss`: 상사/임원, `colleague`: 타팀 동료, `client`: 고객/외부, `team`: 팀 내 동료) 단일 선택 버튼 제공
- `[변환하기]` 버튼 클릭 시 `POST /api/convert` 호출 및 처리 중 로딩 상태 표시
- 변환 결과 화면 출력 및 `[복사하기]` 버튼으로 클립보드 복사 동작
- FastAPI 서버(`http://localhost:8000/`)에서 정적 페이지 렌더링 및 Playwright로 E2E 동작 검증

---

## 2. 디자인 계획 (`frontend-design` 2단계 설계)

### 2-1. 디자인 토큰 및 컨셉
- **주제 및 톤**: 한국어 비즈니스 메신저·이메일 작성 보조 도구. 가볍고 빠르게 쓸 수 있는 차분한 종이·잉크 계열의 단정한 편집실(Editorial Desk) 감성으로, 장식용 그라데이션이나 과한 카드 그림자 없이 타이포그래피와 여백으로 계층을 나눈다.
- **Color (5개 핵심 토큰)**:
  - `--bg-canvas`: `#F7F8FA` (차분한 미색 쿨 그레이 바탕)
  - `--bg-surface`: `#FFFFFF` (입력/출력 작업면)
  - `--text-primary`: `#161B26` (본문·제목 잉크색)
  - `--text-muted`: `#5C6475` (보조 안내 문구)
  - `--accent-primary`: `#1D4ED8` (선택 상태·핵심 실행 버튼용 신뢰감 있는 코발트 블루, hover `#1E40AF`)
  - `--border-subtle`: `#DCE1EA` (1px 구조 구분선)
- **Type**:
  - 본문/UI: `"Pretendard Variable", "Pretendard", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif`
  - 한 줄 최대 너비 `680px` 내외로 유지해 가독성을 확보하고, `line-height: 1.6`으로 한국어 문장이 답답하지 않게 구성한다.
- **Layout (좌측 정렬 기반 2열 나란히 배치 워크스페이스, 모바일 세로 전환)**:
  ```text
  +------------------------------------------------------------------------+
  | 업무 말투 변환기                                                       |
  | 하고 싶은 말을 적고 받는 사람을 고르면 업무 문장으로 다듬어 드립니다.  |
  +-----------------------------------+------------------------------------+
  | 받는 사람                         | 변환 결과                          |
  | [상사/임원][타팀동료][고객][팀내] | +--------------------------------+ |
  |                                   | | 내일 보고서 제출이 어려울 것   | |
  | 원문                              | | 같습니다.                      | |
  | +-------------------------------+ | |                                | |
  | | 내일까지 보고서 제출 어려울   | | |                                | |
  | | 것 같음                       | | |                                | |
  | +-------------------------------+ | +--------------------------------+ |
  |                      [ 변환하기 ] |                       [ 복사하기 ] |
  +-----------------------------------+------------------------------------+
  ```
- **Principles & Self-Review (브리프 대조)**:
  - 뻔한 `ALL-CAPS` 영문 라벨, 의미 없는 `01/02/03` 번호, 장식용 `→` 화살표, 과한 `box-shadow`를 배제했다.
  - 버튼 문구는 능동형 한국어(`변환하기`, `변환 중...`, `복사하기`, `복사됨`)로 통일하고, 키보드 포커스(`:focus-visible`)와 모바일 반응형(`<= 600px`에서 2x2 대상 버튼 그리드)을 기본 보장한다.

---

## 3. 구현 대상 파일 및 순서

1. **[frontend/index.html](../frontend/index.html)**
   - 시맨틱 마크업(`main`, `header`, `section`), 접근성 라벨(`aria-pressed`, `aria-live="polite"`)
   - 수신 대상 4종 버튼(`.target-btn[data-target="boss|colleague|client|team"]`)
   - 원문 `<textarea id="inputText">`, `[변환하기]` 버튼(`#convertBtn`), 로딩 상태 표시, 결과 `<textarea id="outputText" readonly>`, `[복사하기]` 버튼(`#copyBtn`)
2. **[frontend/css/style.css](../frontend/css/style.css)**
   - 위 디자인 토큰 기반 스타일링, 선택 상태(`.target-btn.active`), 로딩/비활성 상태, 모바일 반응형 미디어 쿼리, `prefers-reduced-motion` 존중
3. **[frontend/js/app.js](../frontend/js/app.js)**
   - 동일 출처(`API_BASE = ""`) 기준 `fetch("/api/convert", ...)` 호출 (FastAPI 정적 서빙 및 통합 배포 호환)
   - 수신 대상 단일 선택 토글, 입력/선택 검증, 로딩 상태 제어(`setLoading`), 에러 안내, 클립보드 복사(`navigator.clipboard.writeText`) 및 피드백 표시

---

## 4. 검증 계획 및 결과
1. `http://localhost:8000/` 접속 시 `index.html`, `css/style.css`, `js/app.js` 정상 로드 확인 완료.
2. Playwright MCP E2E 검증 완료:
   - `상사 / 임원` (`boss`) 선택 및 원문 입력 후 `[변환하기]` 클릭 → `POST /api/convert` 호출 및 결과(`"죄송합니다만, 내일 보고서 제출이 어려울 것 같습니다."`) 출력 확인
   - 스크린샷 검수 결과 헤드리스 환경의 `navigator.clipboard` 권한 제한을 확인해 `document.execCommand("copy")` 폴백을 추가함
3. `PRD_업무말투변환기.md`의 프론트엔드 체크리스트(6개 항목) 및 `STEP 3` 완료(`- [x]`) 반영 완료.
