---
record_id: "project:multimodal-braille"
record_type: "project"
verification_status: "source_and_repository_reviewed_draft"
source_ids: ["portfolio-001", "github-storybook-001"]
source_pages: [1]
---

# 문맥 인지형 멀티모달 AI 기반 점자 번역 파이프라인

## 기본 정보
- 경험 ID: project:multimodal-braille
- 기간: 2025.12 ~ 2026.06
- 소속·진행 맥락: 확인 필요
- 팀 규모: 1인 개인 프로젝트(사용자 확인)
- 진행 상태: 확인 필요
- 코드 저장소: [THENAEUN/storybook-scene-braille](https://github.com/THENAEUN/storybook-scene-braille)
- 기술·방법: Streamlit, Gemini, braillify. 별도 실험 코드에 BLIP Large, KoNLPy Okt, PyTorch, ResNet50–Transformer 포함(첨부 코드 정적 확인)

## 원문에 기재된 작업
사용자는 개인 프로젝트로 기획부터 구현까지 전 과정을 진행했다고 확인했다. 구현 상세는 아래 연결 저장소와 첨부 코드 보완을 따른다.

## 개인 기여와 팀 결과 구분
- 위 작업 중 직접 수행한 범위: 기획부터 구현까지 전 과정(사용자 확인)
- 팀원이 수행한 범위: 해당 없음(개인 프로젝트)
- 공동으로 결정한 사항: 해당 없음(개인 프로젝트)

## 배경과 목표
- 해결하려던 문제와 대상 사용자: 시각장애 아동이 동화책 삽화의 장면을 이해할 수 있도록 그림 묘사문과 점자 변환 결과를 제공
- 성공 기준: 확인 필요

## 문제 해결 사례
- 실제 어려움: 확인 필요
- 검토한 방법: 확인 필요
- 선택한 방법과 이유: 확인 필요
- 본인이 실행한 작업: 확인 필요
- 결과와 확인 방법: 확인 필요

## 성과와 근거
- 정량 성과: 미기재. 측정 여부 확인 필요
- 측정 조건·비교 기준: 확인 필요
- 구현 결과물: Gemini 장면 해설 및 유니코드 점자를 표시하는 Streamlit 앱 코드. 발표 자료·사용자 평가는 확인 필요
- 관련 코드: [storybook-scene-braille](https://github.com/THENAEUN/storybook-scene-braille), 확인 커밋: `7386658eac0ef5bd8f489564a4ff377e28bac01a`. PR·실행 결과는 확인 필요

## 한계와 배운 점
확인 필요

## 출처와 확인 사항
- 출처: 첨부 포트폴리오 1쪽
- 개인 기여는 사용자 진술로 확인했고, 구현은 외부 저장소 고정 커밋을 정적으로 대조했다. 현재 진행 상태·성능·개발 보조 AI 사용은 별도 확인이 필요하다.

## 개발 과정의 AI 활용 기록

이 항목은 개발을 도운 AI 도구의 사용 기록입니다. 프로젝트 기능에 적용한 AI 모델·알고리즘과 구분합니다. 아래 내용은 아직 사용자 확인 전이며, 실제 사용 여부를 추정하지 않습니다.

- 사용 여부: 확인 필요 (사용 / 미사용 / 확인 필요 중 실제 상태로 수정)
- 도구·모델과 사용 시점: 확인 필요
- AI를 사용한 목적과 맡긴 작업: 확인 필요
- 입력한 맥락·자료·요구사항·제약: 확인 필요
- 실제 프롬프트 또는 재현 가능한 요청 요약: 확인 필요
- AI가 제안·생성한 내용: 확인 필요
- 내가 직접 설계·판단·구현한 내용: 확인 필요
- AI 결과를 채택·수정·폐기한 이유: 확인 필요
- 내가 발견한 오류와 직접 수정한 과정: 확인 필요
- 검증 방법과 실제 확인 결과: 확인 필요
- 반복 개선 과정: 확인 필요
- 기여한 효과와 한계: 확인 필요 (시간·정확도 등 수치는 측정한 경우만 기록)
- 근거 자료: 확인 필요 (공개 가능한 대화 요약, 커밋·PR, 실행 기록, 테스트 결과 등)

AI를 사용하지 않았다면 사용 여부를 ‘미사용’으로 적고, 나머지 항목은 해당 없음을 명시합니다. 다른 프로젝트에서의 사용을 이 프로젝트의 경험으로 옮기지 않습니다.

## 원본 파일 위치
- 출처 ID: portfolio-001
- [출처 PDF](../sources/portfolio_bootcamp.pdf)
- [전체 경험 목록](../README.md)

<!-- storybook-repository-link:start -->
## 연결 저장소와 구현 보완 (2026-12-20)

- 코드 저장소: [THENAEUN/storybook-scene-braille](https://github.com/THENAEUN/storybook-scene-braille).
- 이 문서의 경험 ID `project:multimodal-braille`를 유지한다. 별도의 새 경험으로 중복 집계하지 않는다.
- 대상 사용자와 목표: 시각장애 아동이 동화책 삽화를 이해할 수 있도록 동화 본문 외의 시각적 요소를 설명하고, 설명문을 점자로 변환해 표시한다.
- 진행 형태와 개인 기여: 사용자는 개인 프로젝트로 기획부터 구현까지 직접 진행했다고 확인했다.
- 위 개인 기여는 사용자 확인 내용이며, 첨부 코드를 읽었다는 사실로 새로 추정한 것이 아니다.

### 저장소 코드에서 확인한 처리 흐름

1. 같은 이름의 이미지와 JSON을 함께 업로드한다. 예를 들어 `page001.jpg`와 `page001.json`을 하나의 장면으로 묶는다.
2. JSON의 `imageInfo[0].srcText` 등에서 동화 텍스트를 읽는다.
3. 장면별 버튼을 누르면 이미지와 동화 문맥을 Gemini에 전달해 그림의 표정·행동·위치·색감 등을 설명하는 문장을 생성한다.
4. 설명문을 `braillify.translate_to_unicode()`로 변환한다.
5. 화면에서 원본 이미지·동화 텍스트·장면 설명·유니코드 점자를 함께 확인한다.

### 구현 파일과 별도 실험 코드

| 외부 프로젝트 루트 기준 경로 | 역할 |
|---|---|
| [app.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/app.py) | Streamlit 앱: 이미지·JSON 매칭, 문맥 추출, Gemini 묘사, 점자 표시 |
| [inference.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/inference.py) | 단일 이미지·이야기 문맥을 입력하는 콘솔 시연 |
| [relabel_blip2.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/relabel_blip2.py) | BLIP Large 캡션 생성·한국어 번역·JSON 라벨 저장 |
| [preprocess_text.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/preprocess_text.py), [dataset.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/dataset.py) | 텍스트 전처리와 이미지·캡션 Dataset |
| [train.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/train.py) | ResNet50–Transformer 캡셔닝 학습 코드 |

Gemini 앱과 자체 학습 경로는 별개다. 앱이 자체 학습 가중치를 사용했다거나 학습 완료·성능 향상이 검증되었다고 표현하지 않는다. OCR·PDF 직접 입력과 점자 하드웨어 연동은 이번 코드에서 확인되지 않았다.

### 상세 자료 위치와 검증 범위

- 외부 자료 진입점: [README.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/README.md), [docs/PROJECT_RECORD.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/docs/PROJECT_RECORD.md), [docs/PREPARATION.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/docs/PREPARATION.md).
- 커리어 저장소 내부 근거: [고정 커밋 정적 검토와 파일 해시](../sources/github-storybook-001.md).
- 확인한 코드: [7386658eac0ef5bd8f489564a4ff377e28bac01a](https://github.com/THENAEUN/storybook-scene-braille/commit/7386658eac0ef5bd8f489564a4ff377e28bac01a)의 Python 파일 8개와 관련 문서. 사용자 첨부 ZIP은 보조 비교 자료다.
- 확인 커밋: `7386658eac0ef5bd8f489564a4ff377e28bac01a`. 확인일: 2026-12-20. 최신 내용이 필요한 경우 새로운 main 커밋을 다시 확인한다.
- 실제 API 호출·학습·묘사 및 점역 품질·사용자 평가는 이번 작업에서 재현하지 않았다.
- 개발 과정의 AI 도구 사용 여부·맡긴 작업·본인이 검증 및 수정한 내용: 확인 필요. 기능에 Gemini가 포함된 사실과 구분한다.
- 원래 포트폴리오에 기재된 기간은 기존 기록을 유지했다. 이번 연결 작업으로 새 기간이나 성과 수치를 만들지 않는다.

### 자동 작성 에이전트의 확인 방법

이 문서의 요약을 먼저 읽고, 상세 구현이 필요하면 연결된 외부 저장소의 최신 README·문서·코드를 다시 확인한다. 읽은 파일 경로와 확인 커밋을 함께 기록한다. 외부 저장소 수정이 이 문서나 커리어 HTML에 자동 동기화되었다고 가정하지 않는다.
<!-- storybook-repository-link:end -->
