---
record_id: "project:chicken-detection-tracking"
record_type: "project"
verification_status: "source_and_repository_reviewed_draft"
source_ids: ["portfolio-001", "github-chicken-001"]
source_pages: [1, 2]
source_locations: [{"source_id": "portfolio-001", "pages": [1, 2]}, {"source_id": "github-chicken-001", "repository": "THENAEUN/Dead-Chicken-Detection", "commit": "e625ed7210d48490c5e0ef55d667c04565e03263", "review_path": "sources/github-chicken-001.md"}]
---

# 닭 폐사체 탐지 및 추적 시스템

## 기본 정보
- 경험 ID: project:chicken-detection-tracking
- 기간: 2025.03 ~ 2025.06 (원본 포트폴리오)
- 소속·진행 맥락: 전주대학교
- 팀 규모: 확인 필요
- 진행 상태: 공개 코드와 GIF 데모 파일 존재. 개인 작업의 완료·운영 여부는 확인 필요.
- 코드 저장소: [Dead-Chicken-Detection](https://github.com/THENAEUN/Dead-Chicken-Detection)
- 확인 기술: Python, Ultralytics YOLO, OpenCV, NumPy, pandas, Pillow. README에는 YOLOv8로 기재되어 있으나 모델 가중치와 학습 코드는 공개되지 않아 실제 가중치의 세부 구조는 확인 필요.

## 배경과 목표
양계장 영상에서 닭을 탐지·추적하고 움직임이 적은 개체를 표시하여 관리자가 폐사 의심 개체를 확인하도록 돕는 프로젝트다. README는 저화질·작은 객체, 휴식과 폐사의 유사성, 다른 닭에 의한 가림을 문제로 제시한다. Dead는 내부 상태명이며 실제 폐사를 확정하지 않는다.

## 원문에 기재된 작업
원본 포트폴리오에는 YOLO 기반 객체 탐지 모델 설계와 개별 객체 추적 알고리즘 개발이 기재되어 있다. 아래 구현 설명은 저장소의 현재 공개 코드를 추가로 대조한 내용이다.

## 전체 결과물과 개인 기여
- 프로젝트 결과물: 탐지·추적 스크립트, 움직임 분석 스크립트, 영상 시각화·저장과 CSV 기록 로직, GIF 데모 2개.
- 본인이 직접 수행한 코드·데이터·학습·실험 범위: 확인 필요.
- 팀원 수행 범위와 공동 의사결정: 확인 필요.

## 입력과 출력
- 입력: 영상 video.mp4와 학습된 모델 best.pt. 실제 파일은 공개 저장소에 포함되지 않음.
- 출력: 선택 영역의 바운딩 박스·ID·상태를 그린 MP4와 Frame, Chicken_ID, Status 열을 가진 chicken_status_log.csv.
- GIF 데모는 저장소에 존재함. 이번 확인에서는 실제 영상·가중치 실행이나 성능 재측정을 하지 않음.

## 공개 코드에서 확인한 구현
| 부분 | 구현 내용 | 해석 시 주의 |
|---|---|---|
| 영역 분할 | 프레임을 3×3 기준으로 나누고 selected_cell=(2,0) 영역을 잘라 처리 | 공개 스크립트는 선택한 한 영역을 처리하며 9개 영역 전체를 동시에 처리하지 않음 |
| tracker.py | model.track(persist=True), ID가 없으면 직전 탐지와 IoU>0.5로 ID 복구 시도 | 추적기 종류와 1~3초 장기 재연결을 확정하지 않음 |
| movement_analysis.py | YOLO predict 후 직전 프레임 박스 중 최대 IoU를 고르고 0.45 초과이면 ID 연결 | 두 스크립트의 추적 방식이 다름. 밀집 상황의 동일 개체 연결 성능은 미측정 |
| 움직임 계산 | 중심점의 프레임 간 유클리드 거리 3픽셀 미만이면 정지 카운트 증가 | 픽셀 기준 고정 임계값이며 현장 조건별 검증 필요 |
| 상태 분류 | 정지 150프레임 이상 Stationary, 450프레임 이상 Dead, 이동하면 카운트 초기화·Active 복구 | 실제 시간은 FPS와 처리 방식에 따라 달라짐 |
| 결과 저장 | MP4 출력과 프레임·ID·상태 CSV 저장 | CSV 생성 코드가 확인된 것이며 정량 평가 CSV가 공개된 것은 아님 |

## 문제 해결 과정과 선택 이유
- README의 문제 제기: 한 프레임만으로 휴식·폐사를 구분하기 어렵고 가림으로 탐지 이력이 끊김.
- 코드에서 확인되는 대응: 선택 영역에 대한 탐지, IoU 기반 ID 연결, 중심 이동량 누적에 따른 상태 분류, 재이동 시 상태 복구.
- 방법 선택의 의도: README에 서술된 맥락은 확인되지만 본인이 비교한 대안·개인 결정 과정은 확인 필요.
- 초기 5초 연속 탐지와 1~3초 이내 재연결은 README의 개발 설명이다. 현재 공개 코드에 별도의 시간 캐시·해당 시간창 구현은 확인되지 않아 코드로 검증된 기능과 구분한다.

## 성과와 검증 상태
- 코드 존재와 저장소의 GIF 결과물 존재를 확인함.
- Precision, Recall, 오탐률, 재연결 성공률, 처리 FPS, 기존 방식 대비 개선 수치는 공개되지 않아 확인 필요.
- 프레임 임계값 150·450은 설정값이며 탐지 정확도나 개선 성과가 아님.
- 학습 데이터 구성·모델 학습 범위·실험 환경·재현 결과: 확인 필요.

## 한계와 향후 과제
- 장시간 쉬는 닭을 폐사 의심으로 분류할 수 있음.
- IoU 연결은 가림·밀집·개체 교차에서 동일 개체를 보장하지 못함.
- 공개 코드의 메모리는 직전 탐지 목록을 사용하며 장시간 가림 이후 복구는 추가 확인 필요.
- Optical Flow, Re-ID, 시간대별 동적 임계값은 README의 향후 과제이며 구현 완료로 쓰지 않음.
- 개인이 배운 점과 이후 실제 개선 결과: 확인 필요.

## 구현 근거
- [README](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/README.md)
- [영역 선택과 추적·IoU 복구](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/src/tracker.py#L50-L149)
- [이동량·상태·로그 구현](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/src/movement_analysis.py#L9-L166)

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
- 출처 ID: portfolio-001, github-chicken-001
- [원본 포트폴리오 PDF](../sources/portfolio_bootcamp.pdf)
- [GitHub 확인 내역과 근거](../sources/github-chicken-001.md)
- [전체 경험 목록](../README.md)
