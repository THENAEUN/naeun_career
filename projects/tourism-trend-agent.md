---
record_id: "project:tourism-trend-agent"
record_type: "project"
verification_status: "source_and_repository_reviewed_draft"
source_ids: ["portfolio-001"]
source_pages: [1]
source_locations: [{"source_id":"portfolio-001","pages":[1]},{"repository":"THENAEUN/trend-system-public","commit":"93faa78f2d6f9dfda3f709a6a059a335b98be348","repository_url":"https://github.com/THENAEUN/trend-system-public","reviewed_at":"2026-11-30","review_scope":"static_code_review_and_offline_unit_tests"}]
user_confirmation: {"date":"2026-11-30","basis":"user_statement_in_current_conversation","confirmed_fields":["duration_months","team_size","role_split","development_difficulties","qualitative_improvement","chatgpt_use_for_analysis_method_design"]}
---

# 트렌드 조사 및 아이디어 구체화 활용 도우미 에이전트

## 기본 정보

- 경험 ID: project:tourism-trend-agent
- 기간: 2개월(사용자 확인). 연도는 원본 문서의 2026년 표기를 유지하며, 실제 시작·종료 날짜는 확인 필요.
- 소속·진행 맥락: 2026 관광데이터 활용 공모전 웹·앱 부문(원본 문서 표기)
- 팀 규모: 2인(사용자 확인)
- 본인 담당: 트렌드 분석 시스템 개발. 트렌드 수집부터 분석, 백엔드, 웹 화면 제작까지 담당(사용자 확인).
- 진행 상태: 공개 저장소에서 트렌드 수집·검토·집계 파이프라인, API, 웹 화면, 테스트와 예약 실행 설정을 확인함. 실제 서비스 운영·공모전 제출·전체 프로젝트 완료 여부는 확인 필요.
- 코드 저장소: [trend-system-public](https://github.com/THENAEUN/trend-system-public)
- 확인 커밋: `93faa78f2d6f9dfda3f709a6a059a335b98be348`
- 저장소 검토일: 2026.11.30
- 코드에서 확인한 기술: Python, FastAPI, Uvicorn, React, Vite, 네이버 블로그·뉴스 검색 API, OpenAI Responses API, JSON 파일 저장, Python unittest, systemd 서비스·타이머 설정.

## 프로젝트 개요와 확인 범위

카페(음료·디저트), 요식업, 숙박업, 체험·관광업, 축제의 5개 업종에서 트렌드 후보와 근거를 수집하고, 최근 정보의 반복 등장과 확산 단서에 따라 관심 신호를 보여주는 시스템이다. 저장소 README는 전국 흐름을 전주 관광상품 기획에 참고하는 용도로 설명하며, 전주 지역에서의 실제 유행은 별도 자료로 확인해야 한다고 명시한다.

전체 서비스는 사용자가 자신의 상권과 분위기에 맞는 상품 아이디어를 구체화하도록 돕는 에이전트를 목표로 한다. 사용자 설명에 따르면 본인은 트렌드 분석 시스템을 맡고, 팀원은 그 결과 중 사용자가 선택한 트렌드를 주변 상권과 연결하여 아이디어로 발전시키는 후속 에이전트를 맡는 것으로 역할을 나눴다.

이번 공개 코드에서 확인한 범위는 본인 담당 분야인 업종별 트렌드 모니터링 기능이다. 후속 에이전트의 실제 구현·연동·완료 여부와 저장소 위치는 확인 필요하다. 상권 분석, 상품 예산 계산, 한국관광공사 API 연동, 맞춤형 상품 아이디어 생성 기능은 이번 확인 커밋에서 구현 근거를 찾지 못했으며, 전체 서비스에서 미구현이라고 단정하지 않는다.

## 원문에 기재된 작업

트렌드 분석 및 사용자 시각 웹페이지 제작.

아래 구성표는 공개 코드의 구현 설명이다. 개인 담당 범위는 별도의 사용자 확인 내용으로 기록하며, 저장소의 각 줄을 누가 작성했는지나 AI가 생성한 코드의 범위까지 확정한 것은 아니다.

## 코드에서 확인한 구성과 처리 흐름

| 단계 | 확인한 구현 | 근거 파일 |
|---|---|---|
| 업종 구분 | 카페·요식업·숙박업·체험·관광업·축제의 5개 업종을 ID로 관리 | `server/trend_pipeline/storage.py`, `server/src/TrendDashboard.jsx` |
| 자료 수집 | 네이버 블로그·뉴스 검색 결과를 수집하고 URL, 게시일, 수집일, 제목·요약 등 정보를 정규화하여 저장 | `server/trend_pipeline/corpus.py` |
| 후보 발굴 | 제공된 수집 문서에서 후보 명칭을 추출하고 실제 문서 ID·명칭과 대조 | `server/trend_pipeline/research_provider.py`의 `discover()` |
| 추가 조사 | 자료가 부족한 경우 OpenAI 웹 검색 도구를 사용하는 조사 단계와 원문 확인 로직을 연결 | `server/trend_pipeline/market_research.py`, `server/trend_pipeline/research_provider.py`, `server/trend_pipeline/evidence.py` |
| 근거 검토 | 제공 문서만 대상으로 의미를 검토하고, 존재하지 않는 문서 ID·원문과 맞지 않는 인용·제목만으로 작성된 행동 근거 등을 걸러냄 | `server/trend_pipeline/research_provider.py`의 `judge()`, `server/trend_pipeline/market_research.py` |
| 기간별 집계 | 게시일 기준 최근 30일 근거와 최근 7일 상태를 각각 계산 | `server/trend_pipeline/signals.py`, `server/trend_pipeline/rolling_market.py` |
| 중복·별칭 처리 | 동일 원문·복제 기사 등을 묶고, 같은 업종의 동일 개념 별칭을 통합해 재집계 | `server/trend_pipeline/signals.py`, `server/trend_pipeline/topics.py` |
| 저장과 조회 | 최신 결과, 날짜별 이력, 수집 문서, 단계 캐시, 요청 기록을 JSON으로 저장·조회 | `server/trend_pipeline/storage.py`, `server/trend_pipeline/market_research.py` |
| API와 화면 | FastAPI로 업종별 결과를 제공하고 React 화면에서 상태, 판정 이유, 근거 출처, 이력을 표시 | `server/api/market.py`, `server/src/TrendDashboard.jsx` |
| 실행 관리 | 당일 수집 결과 재사용, AI 단계 캐시, 요청 상한, 파일 잠금, 매일 07:00 한국 시간 예약 설정 제공 | `server/trend_pipeline/corpus.py`, `server/trend_pipeline/market_research.py`, `server/deploy/jeonju-trends.timer` |

### 입력과 출력

- 입력: 업종별 검색 결과, 저장된 조사 문서·기존 후보, 분석 기준일, 신규 수집 시 필요한 API 설정.
- 출력: 키워드별 상승·유지·관찰 상태, 판정 이유, 30일 근거 목록, 7일 판정 근거, 게시일별 건수, 출처 링크, 저장된 상태 변화 이력.
- 조회 API: `GET /api/trend-market?industry=cafe-dessert`
- 상태 API: `GET /api/market-health`
- API 조회와 저장 자료 재집계는 신규 검색·AI 조사와 분리되어 있다. 미수집 날짜의 자료나 새로운 후보가 조회만으로 생성되지는 않는다.

### 화면에 표시하는 판정 기준

다음 값은 `signals.py`의 규칙이며 정확도나 개선 성과를 뜻하지 않는다.

| 상태 | 최근 7일 판정 기준 |
|---|---|
| 상승 | 독립 정보 7건 이상, 2일 이상 등장, 서로 다른 사업자·행사·장소 2곳 이상 또는 독립 소비 후기 2건 이상 등 확산 조건 충족 |
| 유지 | 독립 정보 3~6건. 단일 사업자의 발표에 집중된 경우에는 관찰 |
| 관찰 | 정보 0~2건, 단일 사업자 발표에 집중, 또는 건수가 충분해도 날짜·확산 조건 부족 |

화면의 상태는 수집 정보에 대한 규칙 기반 신호다. 시장 전체의 검색량·매출 증가율이나 실제 유행의 정확도를 측정한 결과로 쓰지 않는다. 내부의 AI 의미 검토·후보 상태와 화면의 7일 신호 판정도 구분한다.

## 개인 기여와 팀 결과 구분

- 원문에 기재된 작업: 트렌드 분석 및 사용자 시각 웹페이지 제작.
- 본인 담당(사용자 확인): 트렌드 분석 시스템 개발. 트렌드 수집·분석, 백엔드 개발, 웹 화면 제작을 담당했다.
- 본인이 설명한 개선 작업: 최신 트렌드를 추출하는 방법을 개선하기 위해 네이버 API 기반 수집에 ChatGPT API 활용을 더하고, 동일한 의미의 다른 표현을 최대한 통합하여 안내하도록 했다.
- 팀원 담당으로 분담한 범위(사용자 확인): 사용자가 선택한 트렌드를 주변 상권과 연결하고 상품 아이디어로 발전시키는 후속 에이전트 개발. 실제 완료 범위와 연동 결과는 확인 필요.
- 확인된 역할 분담: 본인의 트렌드 분석 시스템과 팀원의 후속 아이디어 발전 에이전트로 구분했다. 분담 외의 공동 의사결정은 확인 필요.
- 개별 파일·커밋별 작성자, AI 코드 생성 범위, 공동 수정 범위는 아직 확인되지 않았다. 담당 분야 전체와 코드 한 줄 단위의 작성 이력을 동일하게 취급하지 않는다.

## 배경과 목표

- 확인한 활용 목적: 5개 업종의 전국 트렌드 흐름과 근거를 관광상품 기획의 참고 자료로 제공.
- 사용자 설명의 목표: 자신의 상권과 분위기에 맞는 상품 아이디어 구체화 지원.
- 기획 당시 겪은 문제(사용자 설명): 공공데이터·API를 활용해야 하는 조건에서 수집 범위에 한계가 있었고, 조회 시점·검색에 따라 정보가 크게 달라지거나 오래된 정보·근거가 부족한 결과·동일 의미의 중복 후보가 나타났다.
- 정확한 대상 사용자와 사전에 정한 성공 기준: 확인 필요.
- 지역 상권의 실제 수요·매출 개선이나 상품 출시로 이어졌는지: 확인 필요.

## 문제 해결 사례

### 사용자 설명에 따른 개발 과정

1. 초기 접근: 공공데이터와 API를 활용해야 하는 조건에서 네이버 블로그·검색 API를 이용해 업종별 트렌드를 추출했다.
2. 발견한 어려움: 검색 시점과 검색 방식에 따라 결과가 크게 달라졌고, 오래된 정보를 가져오거나 최신 트렌드를 뒷받침할 근거가 부족했다. 같은 의미를 다른 단어로 표현한 결과가 별도 항목으로 반복되는 문제도 있었다.
3. 방법 검토: ChatGPT에 업종별 최근 트렌드를 질문하여 추출 결과를 살펴본 뒤, 트렌드를 추출하는 과정을 설명해 달라고 질문했다. 그 설명을 설계 참고 자료로 삼아 분석 방법을 수정했다.
4. 변경한 방법: 네이버 API 기반 접근에 ChatGPT API 활용을 더해 최신 검색 자료를 이용한 후보 발굴·검토 방식을 적용하고, 동일 의미의 서로 다른 표현을 최대한 통합하여 안내하도록 했다.
5. 선택 이유: 초기 접근에서 나타난 최신성·근거 부족·동일 의미 후보의 중복 문제를 개선하기 위해 분석 방법을 변경했다.
6. 결과: 사용자는 변경 후 트렌드 추출 결과가 많이 개선되었다고 설명했다. 정성적 평가이며, 개선율·정확도·중복 감소율·비교 표본 수는 측정 자료가 없어 확인 필요다.

사용자의 ‘사용자들의 최신 검색 기반’이라는 표현은 기록상 ‘최신 웹 자료를 검색·검토하는 방식’으로 정리한다. 공개 코드에서는 웹 검색 도구 호출과 문서 검토를 확인했으며, 이용자들의 실제 검색 로그를 제공받거나 분석한 것으로 표현하지 않는다.

### 공개 코드에서 확인한 관련 대응

아래는 현재 코드와 테스트에 존재하는 구현이다. 각 세부 규칙을 본인이 어느 시점에 어떤 대안과 비교하여 도입했는지는 별도 확인이 필요하다.

| 코드에서 확인한 문제 대응 주제 | 구현 내용 | 근거 |
|---|---|---|
| 오래된 자료가 최근 상태 판정에 섞이는 문제 | 30일 표시 범위와 7일 판정 범위를 분리하고 게시일을 기준으로 집계 | `signals.py`, `tests/test_information_windows.py` |
| 복제 기사·다른 이름의 동일 후보가 중복 집계되는 문제 | 원문 유사도·출처·별칭을 고려하여 중복을 묶고 원자료에서 재집계 | `signals.py`, `topics.py`, `tests/test_topics.py` |
| AI가 실제 자료에 없는 근거를 반환하는 문제 | 문서 ID 존재 여부, 후보 명칭, 연속 원문 인용 등을 검사하고 부족한 근거는 불충분으로 처리 | `research_provider.py`, `market_research.py`, `tests/test_research_provider.py` |
| 재실행으로 API 요청이 반복되는 문제 | 당일 검색 배치와 단계 입력 캐시를 재사용하고 실패·중단을 포함한 AI 요청 기록으로 상한 관리 | `corpus.py`, `market_research.py`, `tests/test_corpus.py`, `tests/test_market_research.py` |

- 아직 필요한 추가 근거: 변경 전후의 실제 후보·출처 예시, 같은 의미의 어떤 표현을 통합했는지 보여주는 사례, 당시 비교 기준과 실행 기록.

## 성과와 검증 상태

- 구현 근거: 수집·발굴·근거 검토·중복 처리·기간별 판정·API·웹 화면·예약 실행 설정 코드와 관련 테스트가 공개되어 있다.
- 사용자 설명의 결과: 분석 방법 변경 후 트렌드 추출 결과가 많이 개선되었다는 정성적 평가. 성능 수치나 독립 검증 결과로 바꾸지 않는다.
- 이번 확인 결과: 2026.11.30에 고정 커밋의 기존 Python 테스트 258개를 실행하여 모두 통과했다. 실패 0개, 오류 0개, 건너뛴 테스트 0개다.
- 검증 조건: 공개 트리의 Python 코드와 12개 `tests/test_*.py` 파일을 가져와 `unittest`로 실행했다. 외부 네트워크 연결을 차단한 검토용 실행 환경에서 실행했으며, 테스트 도중 차단된 네트워크 연결 시도는 0회였다. 테스트의 가짜 응답·임시 자료를 이용한 로직 검증 결과다.
- 검증 항목 예: 기간 경계와 30일·7일 분리, 중복·별칭, 문서·인용의 근거 일치, 광고 표시, 당일 수집 재사용, 단계 캐시, 요청 상한.
- 검증 한계: 실제 네이버·OpenAI 유료 호출, 실데이터 수집, 프런트엔드 빌드·브라우저 동작, 배포 서버와 타이머의 활성 상태는 이번 확인에서 검증하지 않았다.
- 정량 성과: 실제 유행 판정 정확도, 처리 시간, 비용 절감률, 사용자 수, 매출·상품 기획 개선 수치는 확인 필요. 테스트 개수를 모델 정확도나 개인 성과 수치로 바꾸지 않는다.
- 발표 자료·공모전 제출 결과·수상 여부: 확인 필요.

## 한계와 배운 점

- 네이버 검색 결과의 제목·요약과 원문 전체를 확인한 자료는 증거 범위가 다르다. 코드도 이를 구분하며, 검색 요약만으로 원문 전체를 검증했다고 쓰지 않는다.
- 유사도 기반 복제 기사 판별, 별칭 매칭, 게시일·홍보 여부 확인에는 누락과 오판 가능성이 남는다.
- 수집 문서의 증가를 실제 소비·매출 증가로 해석하지 않는다. 전국 자료의 흐름을 전주 지역 수요로 곧바로 확정하지 않는다.
- 고정 커밋에는 README가 언급하는 `docs/VALIDATION-2026-09-08.md`, `docs/FILE-ORGANIZATION.md`, `docs/history/README-before-organization.md`가 없다. 과거 검증 문서의 내용을 확인한 근거로 사용하지 않는다.
- 고정 커밋에는 README가 설명하는 `server/data/`의 운영 데이터와 `server/dist/`의 빌드 결과가 없다. 저장된 실데이터의 품질·최신성이나 기존 운영 화면을 재현한 것으로 쓰지 않는다.
- README의 2026.09.10 정리 기록과 2026.09.08 수집 기록 언급은 문서 작성 당시 설명이며, 현재 실제 운영 상태를 증명하지 않는다.
- 사용자 설명에서 확인한 개선 과정: 초기 추출 결과를 살펴보고 최신성·근거 부족·중복 표현의 문제를 발견한 뒤, ChatGPT의 방법 설명을 참고하여 분석 방식을 수정했다.
- 본인이 직접 정리한 배운 점, 이후의 추가 개선, 대안별 비교 결과: 확인 필요.

## 프로젝트 기능에 적용한 AI

- OpenAI Responses API를 이용해 수집 문서에서 후보를 발굴하고, 필요한 경우 웹 검색을 수행하며, 제공 근거에 대한 의미 검토를 수행하도록 구현되어 있다.
- 발굴·추가 조사·검토의 입력과 JSON 출력 형식을 구분하고, 문서 ID·인용·출처 등 후처리 검사를 둔다.
- 조사 기본 모델은 코드상 `gpt-5.4-mini`, 검토 기본 모델은 `gpt-5.4`로 설정되어 있으나 설정 변경이 가능하다. 기본값의 존재만으로 실제 실행에 사용한 모델을 확정하지 않는다.
- 최종 화면의 상승·유지·관찰 표시는 `signals.py`의 최근 7일 규칙으로 계산한다. AI 설명문 자체를 시장의 확정 사실로 사용하지 않는다.

## 개발 과정의 AI 활용 기록

아래는 서비스 내부의 AI API 호출과 별도로, 개발 방법을 검토하는 데 사용한 ChatGPT의 활용 기록이다. 사용자가 2026.11.30 현재 대화에서 설명한 내용을 근거로 작성했다.

- 사용 여부: 사용.
- 도구와 시점: ChatGPT를 트렌드 분석 방법 검토·개선 과정에 사용. 당시 모델과 정확한 사용 날짜는 확인 필요.
- 목적: 업종별 최근 트렌드의 추출 결과를 살펴보고 분석 방법을 개선할 참고 절차를 얻는 것.
- 맡긴 작업: 업종별 최근 트렌드 제시, 트렌드 추출 과정에 대한 설명.
- 입력 내용: 아래의 두 질문. 공공데이터·API 제약이나 기존 결과를 당시 프롬프트에 함께 제공했는지는 확인 필요.
- AI가 제공한 내용: 업종별 트렌드 응답과 추출 과정에 대한 설명을 받았다고 사용자가 보고했다. 실제 답변 원문과 세부 제안 내용은 아직 확보하지 않았다.
- 본인 판단과 행동: 초기 네이버 API 기반 결과의 최신성·근거 부족·중복 표현 문제를 발견했고, ChatGPT의 결과와 방법 설명을 참고해 트렌드 분석 방법을 수정했다. 트렌드 수집·분석·백엔드·화면을 담당했다.
- AI 제안의 채택·수정 이유: 기존 트렌드 추출의 한계를 개선하기 위한 참고 자료로 활용했다. 개별 제안을 어떤 기준으로 채택·폐기했는지는 확인 필요.
- 검증과 결과: ChatGPT가 트렌드를 얼마나 잘 추출하는지 결과를 살펴봤고, 방법 수정 후 많이 개선되었다고 정성적으로 평가했다. 확인한 구체 사례·평가 기준·표본·측정 수치는 확인 필요.
- 반복 과정: 트렌드 질문 → 추출 결과 확인 → 방법 설명 질문 → 분석 방법 수정 → 결과의 정성적 개선 확인.
- 효과와 한계: 사용자가 분석 결과의 개선을 보고했으나, 정량 비교나 ChatGPT 설명 자체의 정확도 검증 근거는 아직 없다.
- 코드 생성·디버깅에 사용했는지, 사용했다면 생성 범위와 직접 수정한 범위: 확인 필요. 방법 검토에 사용했다는 설명을 코드 전체를 AI가 생성했다는 주장으로 확대하지 않는다.
- 근거: 현재 대화의 사용자 설명. 원래 ChatGPT 대화·수정 이력·변경 전후 결과를 추가하면 보완 가능하다.

### 사용자가 설명한 질문

첫 질문:

```text
요즘 (카페, 요식업, 숙박업, 행사, 축제)트렌드 알려줘
```

후속 질문:

```text
지피티가 트렌드를 뽑아내는 프로세스가 어떻게 돼?
```

첫 질문의 괄호 안 업종은 사용자가 기억하여 제공한 질문 표현을 그대로 남겼다. 현재 코드의 최종 5개 업종 목록은 이 문서의 프로젝트 개요와 `storage.py`를 기준으로 한다.

ChatGPT가 답한 ‘추출 과정’은 설계 참고용 설명으로 기록한다. 실제 모델 내부의 추론 과정이나 검색 알고리즘을 확인·검증한 사실로 취급하지 않는다. 이번 외부 검토의 테스트 258개 통과도 사용자가 당시 수행한 검증으로 바꾸지 않는다.

## 외부 저장소와 구현 근거

모든 외부 경로는 `THENAEUN/trend-system-public` 저장소 루트 기준이다. `naeun_career` 내부 경로로 해석하지 않는다.

- 저장소: [trend-system-public](https://github.com/THENAEUN/trend-system-public)
- 확인 커밋: [93faa78f2d6f9dfda3f709a6a059a335b98be348](https://github.com/THENAEUN/trend-system-public/commit/93faa78f2d6f9dfda3f709a6a059a335b98be348)
- 검토일: 2026.11.30
- 범위: 고정 커밋의 문서·코드 정적 검토와 외부 통신 없는 기존 Python 테스트 실행. 최신 `main`과 고정 커밋이 같다고 앞으로도 가정하지 않는다.
- GitHub API에서 고정 커밋의 전체 파일 트리를 확인하고, 내려받은 검토 파일은 Git blob 해시와 대조했다.
- 기존 `source_ids`에는 등록된 PDF 출처만 유지했다. 외부 저장소 근거는 위 메타데이터의 `source_locations`와 아래 고정 커밋 링크에 기록한다.

| 확인 내용 | 고정 커밋의 파일 |
|---|---|
| 목적·구조·운영 설명·한계 | [README.md](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/README.md) |
| 5개 업종·JSON 저장·조회 응답 | [server/trend_pipeline/storage.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/storage.py) |
| 네이버 검색 수집·당일 재사용 | [server/trend_pipeline/corpus.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/corpus.py#L518-L622) |
| 발굴·추가 조사·근거 검토·출력 검사 | [server/trend_pipeline/research_provider.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/research_provider.py#L292-L565) |
| 조사 조정·요청 기록·캐시·기본 모델 | [server/trend_pipeline/market_research.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/market_research.py) |
| 원문과 게시일 등 출처 대조 | [server/trend_pipeline/evidence.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/evidence.py) |
| 30일·7일 근거 분리와 상태 판정 | [server/trend_pipeline/signals.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/signals.py#L430-L469) |
| 동일 개념·별칭 통합 | [server/trend_pipeline/topics.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/topics.py) |
| 저장 자료 재집계·이력 저장 | [server/trend_pipeline/rolling_market.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/rolling_market.py) |
| 실행 옵션과 기본 실행 경로 | [server/trend_pipeline/run_daily.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/trend_pipeline/run_daily.py#L210-L266) |
| API 경로와 화면 제공 | [server/api/market.py](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/api/market.py) |
| 업종별 React 화면·근거·이력 표시 | [server/src/TrendDashboard.jsx](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/src/TrendDashboard.jsx) |
| 프런트엔드·API 의존성 | [server/package.json](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/package.json), [server/requirements.txt](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/requirements.txt) |
| 한국 시간 오전 7시 예약 설정 | [server/deploy/jeonju-trends.timer](https://github.com/THENAEUN/trend-system-public/blob/93faa78f2d6f9dfda3f709a6a059a335b98be348/server/deploy/jeonju-trends.timer) |
| 기존 Python 테스트 12개 파일 | [tests/](https://github.com/THENAEUN/trend-system-public/tree/93faa78f2d6f9dfda3f709a6a059a335b98be348/tests) |

테스트 파일은 `test_corpus.py`, `test_daily_pipeline.py`, `test_evidence.py`, `test_information_windows.py`, `test_lifecycle.py`, `test_market_research.py`, `test_provider.py`, `test_research_provider.py`, `test_saved_review.py`, `test_signal_market.py`, `test_signals.py`, `test_topics.py`이며 모두 외부 저장소의 `tests/` 아래에 있다.

### 에이전트가 추가로 확인할 때의 규칙

1. 먼저 이 문서의 확인 범위와 개인 기여의 미확인 상태를 읽는다.
2. 당시 구현은 위 고정 커밋 링크로 확인한다. 최신 변경을 요청받으면 새 커밋을 별도로 확인하고 차이를 기록한다.
3. 필요한 문서·코드·실험 결과만 확인하고 파일 경로와 커밋을 근거로 남긴다.
4. 접근하지 못한 자료, 공개되지 않은 데이터, 원문에만 기재된 운영 상태를 검증된 사실로 보완하지 않는다.
5. 현재 문서와 외부 자료가 다르면 차이를 표시하고 개인 기여·성과를 임의로 확정하지 않는다.

## 보완을 위한 질문

1. 실제 시작·종료 연월은 언제인가? 현재 확인된 기간은 2개월이다.
2. 개선 전후의 실제 트렌드 결과와 중복 표현 통합 사례, 당시의 평가 기준이나 실행 기록이 있는가?
3. 원래 ChatGPT 답변에서 어떤 절차를 실제 설계에 반영했는가? 코드 생성·디버깅에도 AI를 사용했다면 어떤 부분인가?
4. 팀원 담당 후속 에이전트의 저장소·구현 범위·연동 상태는 무엇인가? 상품 예산 계산·한국관광공사 API 연동도 그쪽에 포함되는가?
5. 실제 운영·공모전 제출 여부와 결과를 확인할 수 있는 자료가 있는가?

## 출처와 기록 기준

- 기존 문서의 기본 정보·작업 설명: 사용자 제공 프로젝트 Markdown 및 그 문서가 지정한 포트폴리오 1쪽.
- 전체 서비스 목표·API 활용과 기간 2개월·팀 2인·개인 담당·역할 분담·문제 해결·ChatGPT 활용에 대한 추가 설명: 사용자가 2026.11.30 현재 대화에서 제공한 내용. 공개 코드에서 확인한 범위와 구분했다.
- 구현 설명: 2026.11.30에 위 고정 커밋의 공개 문서·코드를 확인한 결과.
- 258개 테스트 통과: 이번 검토 환경에서 실행한 결과이며 사용자의 개발 당시 검증 실적으로 대체하지 않는다.
- 개인 담당 분야, 초기 문제와 변경 이유, 방법 검토를 위한 ChatGPT 사용은 사용자 설명으로 확인했다. 세부 코드 작성 이력·AI 생성 범위·정량 개선·실제 운영 성과는 추가 확인이 필요하다.

## 원본 파일 위치

- 이 문서의 저장 위치: `naeun_career` 저장소의 `projects/tourism-trend-agent.md`
- PDF 출처 ID: portfolio-001
- [출처 PDF](../sources/portfolio_bootcamp.pdf)
- [전체 경험 목록](../README.md)
