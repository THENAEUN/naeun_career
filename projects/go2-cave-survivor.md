---
record_id: "project:go2-cave-survivor"
record_type: "project"
verification_status: "source_and_repository_reviewed_draft"
source_ids: ["portfolio-001", "github-go2-001"]
source_pages: [1]
source_locations: [{"source_id": "portfolio-001", "pages": [1]}, {"source_id": "github-go2-001", "repository": "THENAEUN/go2-cave-survivor-detection", "commit": "b9cfa1346c06c61274dd58e850c8ab5672506f8c", "review_path": "sources/github-go2-001.md"}]
---

# Go2 Cave Survivor Detection

## 기본 정보
- 경험 ID: project:go2-cave-survivor
- 기간: 2026년 (세부 기간 확인 필요)
- 소속·진행 맥락: 원본 포트폴리오의 2026 부트캠프 ND1·ND3 항목. 정확한 과정 연결과 팀 규모는 확인 필요.
- 진행 상태: 시뮬레이션 탐지·좌표 변환·정지 로직과 실행 절차가 공개되어 있음. 실물 로봇 검증·개인 담당 범위는 확인 필요.
- 코드 저장소: [go2-cave-survivor-detection](https://github.com/THENAEUN/go2-cave-survivor-detection)
- 환경: README 기준 Ubuntu 22.04, ROS2 Humble, Gazebo Classic 11, Python 3.
- 확인 기술: Unitree Go2, RGB-D, Ultralytics YOLO, OpenCV, NumPy, cv_bridge, tf2_ros, CameraInfo, Odometry, PointStamped, Twist.
- 모델 선택: 코드의 기본 후보는 yolo11n.pt이며 YOLO_MODEL 환경 변수나 yolov8n.pt 등 다른 후보도 지원. 실제 사용 가중치·추가 학습 여부는 확인 필요.

## 배경과 목표
Gazebo 동굴 환경에서 Go2의 RGB-D 영상으로 사람을 탐지하고, 사람의 위치를 영상 픽셀에서 동굴 World 좌표로 변환해 ROS2 토픽으로 공유하며 가까운 사람을 감지하면 로봇을 정지시키는 프로젝트다. 현재 단계의 사람 탐지는 생존 여부 판정과 구분한다.

## 전체 결과물과 개인 기여
- 결과물: 조난자 탐지·깊이 계산·좌표 변환·정지 노드, RGB-D 카메라 Xacro와 로봇 설정 수정본, 동굴 World 수정본, 의존성·설치 절차.
- 기존 오픈소스 활용: unitree-go2-ros2의 로봇 모델·CHAMP 제어·Gazebo 통합, gazebo_cave_world의 동굴 환경.
- 저장소의 THIRD_PARTY.md는 카메라 추가, launch 수정, 보행 파라미터 조정, 조난자 모델 재배치를 프로젝트 수정 사항으로 구분함.
- 해당 수정 중 본인이 직접 맡은 범위, 팀원 역할, 개인 의사결정: 확인 필요. 기존 로봇 제어·동굴 환경 전체를 직접 개발했다고 쓰지 않음.

## 입력과 출력
- 입력: RGB, Depth, Depth CameraInfo, Gazebo /odom/ground_truth.
- 출력: world frame의 /survivor_position(PointStamped), 정지용 /cmd_vel(Twist), 탐지·깊이·좌표 로그와 시각화.
- 다수 탐지 시 유효한 Depth를 가진 사람 중 대표 깊이가 가장 작은 한 명의 좌표를 선택함.

## 공개 코드에서 확인한 구현
| 단계 | 처리 내용 | 코드 설정·조건 |
|---|---|---|
| 사람 탐지 | YOLO의 사람 클래스 0만 선택 | 신뢰도 기준 0.55, 입력 크기 640, 추론 빈도 최대 3Hz 설정 |
| RGB·Depth 대응 | 영상 해상도 비율로 바운딩 박스를 Depth 좌표에 대응 | RGB·Depth가 정렬된다는 전제 |
| 대표 깊이 | 박스 중앙 가로·세로 약 30% ROI의 유효 Depth 중앙값 | 0.10~20.0m, 유효 픽셀 최소 10개 |
| 3차원 복원 | CameraInfo의 fx, fy, cx, cy로 광학 좌표 계산 | x=(u-cx)×depth/fx, y=(v-cy)×depth/fy, z=depth |
| 좌표 변환 | TF의 camera→base 회전·이동과 Ground Truth의 base→world 회전·이동 적용 | Quaternion을 정규화한 회전행렬 사용 |
| 좌표 발행 | 연속 탐지 조건을 만족하고 World 좌표가 유효하면 발행 | PointStamped의 frame_id=world |
| 정지 | 사람 감지 처리 횟수 3회 이상이며 가장 가까운 대표 Depth가 1.0m 이하이면 정지 | LATCH_STOP=True, 0.05초 타이머로 0 속도 명령 반복 |

연속 탐지는 사람 감지 유무의 누적이며 동일 인물 추적 ID를 확인하는 로직은 아니다. 정지 거리의 1m는 사용된 Depth 대표값 기준이고, World 좌표 거리 오차나 로봇 몸체와의 정확한 유클리드 거리를 뜻하지 않는다.

## 문제 해결 과정과 선택 이유
- 배경 Depth·이상치 문제: 박스 중앙 ROI, 유효 범위 필터, 최소 픽셀 수와 중앙값으로 대응. ROI 대부분이 배경이면 여전히 잘못된 깊이가 나올 수 있음.
- 원시 Odometry의 비정상적으로 큰 위치값: README는 시뮬레이션 좌표 검증을 위해 Gazebo Ground Truth로 대체했다고 설명하며 코드의 해당 토픽 구독을 확인함.
- 카메라·로봇 좌표축 차이: TF 및 회전·이동 변환으로 대응. 카메라 Xacro에 trunk 기준 전방 0.23m, 높이 0.04m의 고정 설치 위치를 명시.
- 정지 유지: 한 번 정지 조건을 만족하면 정지 상태를 유지하고 반복해서 0 속도를 발행.
- 위 선택에서 본인이 직접 수행한 판단·수정·비교 실험 범위: 확인 필요.

## 성과와 검증 상태
- 저장소 README는 사람 1명 탐지, 좌표 발행, 약 1m에서 정지하는 기능 확인을 보고함.
- README 실행 예시의 최대 신뢰도 0.85와 약 0.98m 정지는 문서에 보고된 단일 예시이며, 이번 작업에서 재현한 측정값이 아님.
- 신뢰도 0.85를 전체 정확도 85%로 바꾸지 않음. 3Hz는 설정 상한이며 측정된 실시간 성능이 아님.
- Precision, Recall, mAP, 거리·World 좌표 오차, 반복 실험 수와 통계는 미제공.

## 현재 한계와 향후 과제
- RGB·Depth 시간 동기화가 없고 최신 수신 Depth를 사용함.
- 부분 가림·누운 사람·화면 경계에서 ROI 깊이 오차가 생길 수 있음.
- World 좌표에 시뮬레이터 Ground Truth를 사용하므로 실물 로봇에는 별도 Localization이 필요함.
- 현재 가장 가까운 한 명의 좌표만 발행함.
- SLAM, Nav2 자율 접근, Frontier Exploration, 다중 조난자 관리 등은 README의 향후 과제이며 구현 완료로 쓰지 않음.
- 본인이 배운 점과 실제 후속 개선 결과: 확인 필요.

## 구현 근거
- [README와 실행·검증 설명](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/README.md)
- [탐지·깊이·정지 설정](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L23-L95)
- [3차원 복원·좌표 변환](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L308-L436)
- [ROI 깊이 추정](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L438-L522)
- [탐지·좌표 발행·정지](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L524-L764)
- [오픈소스와 수정 범위](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/THIRD_PARTY.md)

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
- 출처 ID: portfolio-001, github-go2-001
- [원본 포트폴리오 PDF](../sources/portfolio_bootcamp.pdf)
- [GitHub 확인 내역과 근거](../sources/github-go2-001.md)
- [전체 경험 목록](../README.md)
