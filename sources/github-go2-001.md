# Go2 조난자 탐지 프로젝트 저장소 확인

- 출처 ID: github-go2-001
- 확인일: 2026-11-20 (Asia/Seoul)
- 저장소: [THENAEUN/go2-cave-survivor-detection](https://github.com/THENAEUN/go2-cave-survivor-detection)
- 확인 커밋: b9cfa1346c06c61274dd58e850c8ab5672506f8c
- 확인 방법: GitHub API에서 커밋의 전체 파일 목록과 선택한 텍스트 파일을 읽고, 받은 내용의 Git blob SHA를 목록과 대조함.
- 검증 범위: 정적 문서·코드 확인. 모델 실행, 영상 재분석, 로봇 시뮬레이션 재현, 실험 성능 재측정은 하지 않음.
- 개인 기여 범위·팀 규모·AI 개발 도구 사용 여부는 저장소 소유만으로 확정하지 않음.

## 확인한 주요 근거
| 파일·위치 | 확인 내용 |
|---|---|
| [scripts/yolo_survivor_detector.py:23-95](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L23-L95) | 토픽·모델 후보·추론 빈도·ROI·깊이·정지 설정 |
| [scripts/yolo_survivor_detector.py:308-436](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L308-L436) | Depth 픽셀 3차원 복원과 camera→base→world 변환·좌표 발행 |
| [scripts/yolo_survivor_detector.py:438-522](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L438-L522) | 중앙 ROI, Depth 필터, 중앙값 |
| [scripts/yolo_survivor_detector.py:524-764](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/scripts/yolo_survivor_detector.py#L524-L764) | 사람 클래스 탐지, 가까운 한 명 선택, 연속 탐지와 정지·반복 명령 |
| [THIRD_PARTY.md:1-24](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/THIRD_PARTY.md#L1-L24) | 상위 오픈소스와 프로젝트 수정 범위 |
| [README.md:1](https://github.com/THENAEUN/go2-cave-survivor-detection/blob/b9cfa1346c06c61274dd58e850c8ab5672506f8c/README.md#L1) | 환경·실행 절차·보고된 기능 확인 결과와 향후 과제 |

## 과장·혼동 방지
- README의 신뢰도 0.85는 정확도가 아니다. 약 0.98m는 문서가 보고한 실행 예시다.
- 3Hz는 설정 상한, 1m는 대표 Depth 기준이다. 같은 인물의 ID 연속 추적은 구현되어 있지 않다.
- Ground Truth를 쓰는 시뮬레이션이며 실물 로봇·SLAM·Nav2 자율 접근의 완료 증거가 아니다.

## 확인 커밋의 파일 목록
- .gitignore
- README.md
- THIRD_PARTY.md
- overrides/unitree-go2-ros2/champ/champ_bringup/launch/bringup.launch.py
- overrides/unitree-go2-ros2/champ/champ_description/launch/description.launch.py
- overrides/unitree-go2-ros2/champ/champ_gazebo/launch/gazebo.launch.py
- overrides/unitree-go2-ros2/robots/configs/go2_config/config/gait/gait.yaml
- overrides/unitree-go2-ros2/robots/descriptions/go2_description/xacro/rgbd_camera.xacro
- overrides/unitree-go2-ros2/robots/descriptions/go2_description/xacro/robot.xacro
- requirements.txt
- scripts/yolo_survivor_detector.py
- setup/apply_overrides.sh
- setup/dependencies.repos
- worlds/cave_world_rescue.world

## AI 활용 이력
개발 과정에 ChatGPT·Claude·Copilot 등을 사용한 이력은 확인 필요. 프로젝트에 쓰인 AI 모델과 구분한다.
