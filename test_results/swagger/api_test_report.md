# Swagger UI API 자동 테스트 결과 보고서

- **테스트 대상 URL**: `http://localhost:8000/docs` (업무 말투 변환기 API `0.1.0`, OAS `3.1`)
- **테스트 일시**: 2026-12-28 15:46 (KST)
- **테스트 도구**: Playwright MCP (`chromium`, headless, `1280x900`)
- **테스트 결과 요약**: 전체 **2건 PASS** (`GET /health`, `POST /api/convert`)

---

## 1. Swagger UI 초기 화면

`http://localhost:8000/docs` 접속 시 `GET /health` 및 `POST /api/convert` 엔드포인트와 `ConvertRequest`, `ConvertResponse` 스키마가 정상 렌더링됨을 확인했습니다.

![Swagger UI 초기 화면](./swagger_overview-2026-12-28T06-46-01-916Z.png)

---

## 2. `GET /health` 테스트 결과

| 항목 | 내용 |
|---|---|
| **요청 URL** | `http://localhost:8000/health` |
| **HTTP 메서드** | `GET` |
| **응답 상태 코드** | `200 OK` |
| **응답 본문** | `{"status": "ok"}` |
| **판정** | **PASS** |

![GET /health 테스트 결과](./swagger_health_result-2026-12-28T06-46-16-388Z.png)

---

## 3. `POST /api/convert` 테스트 결과

| 항목 | 내용 |
|---|---|
| **요청 URL** | `http://localhost:8000/api/convert` |
| **HTTP 메서드** | `POST` |
| **요청 본문** | `{"text": "내일까지 보고서 제출 어려울 것 같음", "target_audience": "boss"}` |
| **응답 상태 코드** | `200 OK` |
| **응답 헤더** | `access-control-allow-origin: *`, `content-type: application/json` |
| **응답 본문** | `{"converted_text": "내일 보고서 제출이 어려울 것 같습니다.", "target_audience": "boss", "original_text": "내일까지 보고서 제출 어려울 것 같음"}` |
| **판정** | **PASS** |

![POST /api/convert 테스트 결과](./swagger_convert_result-2026-12-28T06-46-47-110Z.png)
