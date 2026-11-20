# 닭 폐사체 프로젝트 저장소 확인

- 출처 ID: github-chicken-001
- 확인일: 2026-11-20 (Asia/Seoul)
- 저장소: [THENAEUN/Dead-Chicken-Detection](https://github.com/THENAEUN/Dead-Chicken-Detection)
- 확인 커밋: e625ed7210d48490c5e0ef55d667c04565e03263
- 확인 방법: GitHub API에서 커밋의 전체 파일 목록과 선택한 텍스트 파일을 읽고, 받은 내용의 Git blob SHA를 목록과 대조함.
- 검증 범위: 정적 문서·코드 확인. 모델 실행, 영상 재분석, 로봇 시뮬레이션 재현, 실험 성능 재측정은 하지 않음.
- 개인 기여 범위·팀 규모·AI 개발 도구 사용 여부는 저장소 소유만으로 확정하지 않음.

## 확인한 주요 근거
| 파일·위치 | 확인 내용 |
|---|---|
| [src/tracker.py:50-149](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/src/tracker.py#L50-L149) | 3×3 기준 선택 셀 처리, YOLO track, ID 누락 시 직전 박스 IoU>0.5 복구 |
| [src/movement_analysis.py:9-166](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/src/movement_analysis.py#L9-L166) | 3픽셀 이동 임계값, 150·450 정지 프레임, 직전 박스 IoU>0.45 연결, 영상·CSV 출력 |
| [README.md:1](https://github.com/THENAEUN/Dead-Chicken-Detection/blob/e625ed7210d48490c5e0ef55d667c04565e03263/README.md#L1) | 저화질·가림·휴식과 폐사 구분 문제, 개발 과정, 향후 과제 및 정량 평가 미제공 |

## 과장·혼동 방지
- README의 1~3초 재연결과 현재 코드의 직전 프레임 연결은 구분한다.
- 3×3 전영역이 아니라 selected_cell 한 영역을 처리한다.
- 실제 학습 가중치·입력 영상·정량 결과는 포함되지 않는다.

## 확인 커밋의 파일 목록
- .gitignore
- README.md
- requirements.txt
- results/movement_analysis_result.gif
- results/tracking_demo.gif
- src/movement_analysis.py
- src/tracker.py

## AI 활용 이력
개발 과정에 ChatGPT·Claude·Copilot 등을 사용한 이력은 확인 필요. 프로젝트에 쓰인 AI 모델과 구분한다.
