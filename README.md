# 이나은 | 경험 기록

자기소개서·이력서·포트폴리오 작성에 활용할 경험과 근거 자료를 정리합니다.

첨부 포트폴리오와 사용자 지정 GitHub 저장소의 문서·코드를 바탕으로 만든 초안입니다. ‘확인 필요’ 항목은 아직 검증되지 않았으며, 개인 역할·성과·현재 상태를 추정해서 작성하지 않습니다.

## 에이전트가 처음 읽을 위치
1. [AGENTS.md](AGENTS.md): 읽는 순서와 경로·작성 규칙
2. 현재 README: 경험 목록
3. [memory.md](memory.md): 자료 범위와 미확인 상태
4. [FILE_MAP.md](FILE_MAP.md) 또는 [manifest.json](manifest.json): 고유 ID와 정확한 파일 위치
5. 필요한 경험 원본과 [출처 원본](sources/README.md)

HTML만 전달할 때는 [docs/index.html](docs/index.html)을 사용합니다. HTML 안에도 위 안내와 모든 경험 본문이 포함되어 있습니다. 경로는 저장소 루트 기준으로 표시되며, 원본 Markdown과 HTML을 같은 경험의 서로 다른 표현으로 취급합니다.

## 기본 정보
- 이름: 이나은
- 전주대학교 인공지능학과, 2023 ~ 2027.02 졸업예정(원문 표기)
- [기본 정보와 지원 방향](profile.md)
- [학습 이력과 역량 근거](skills.md)

## 프로젝트
표의 작업 설명은 원문 기재 내용입니다. 개인 담당 범위가 불명확한 항목은 상세 문서에서 확인해야 합니다.

| 프로젝트 | 기간 | 원문에 기재된 작업 |
|---|---|---|
| [실시간 꿀벌 응애 탐지 시스템](projects/bee-mite-detection.md) | 2026.03 ~ 현재(원문 표기; 종료 여부 확인 필요) | 실시간 소형 객체 탐지 모델 개발 및 데이터 수집·학습 파이프라인 전 과정 |
| [트렌드 조사 및 아이디어 구체화 활용 도우미 에이전트](projects/tourism-trend-agent.md) | 2026년(세부 기간 확인 필요) | 트렌드 분석 및 사용자 시각 웹페이지 제작 |
| [병원 배달 로봇](projects/hospital-delivery-robot.md) | 2026년(세부 기간 확인 필요) | 확인 필요 |
| [Go2 Cave Survivor Detection](projects/go2-cave-survivor.md) | 2026년(세부 기간 확인 필요) | 사람 탐지·깊이 계산·좌표 변환·정지 구현 확인, 개인 기여 확인 필요 |
| [고령자 어플 도우미 서비스 에이전트](projects/senior-app-assistant.md) | 2026년(세부 기간 확인 필요) | 사용자의 편의성을 고려한 화면 구성 |
| [Vision Transformer 기반 이미지 안개 제거](projects/vit-dehazing.md) | 2026년 1학기 | Vision Transformer 기반 이미지 안개 제거 모델 및 커스텀 손실 함수 설계 |
| [문맥 인지형 멀티모달 AI 기반 점자 번역 파이프라인](projects/multimodal-braille.md) | 2025.12 ~ 2026.06 | 개인 프로젝트: 동화 삽화 해설·유니코드 점자 변환. [코드 저장소](https://github.com/THENAEUN/storybook-scene-braille) |
| [닭 폐사체 탐지 및 추적 시스템](projects/chicken-detection-tracking.md) | 2025.03 ~ 2025.06 | YOLO 기반 객체 탐지 모델 설계 및 축사 내 폐사체 식별을 위한 개별 객체 추적 알고리즘 개발 |

## 연구·경력
- [전주대학교 빅데이터센터 학부 연구생](experience/research-assistant.md)
- [그래프 기반 스킨케어 추천 시스템](research/skincare-recommendation.md)

## 활동·실적
- [수상·선정 이력](activities/achievements.md)
- [교육·특강](activities/training.md)
- [해외연수·교류](activities/global-programs.md)

## GitHub 근거로 보완한 프로젝트
- 닭 폐사체: 영역 선택·IoU 연결·정지 프레임·CSV 구현을 확인함. 시간 기반 재연결 설명과 코드의 차이를 상세 문서에 구분함.
- Go2: RGB-D 깊이 계산·좌표 변환·정지 기능과 오픈소스 활용 범위를 확인함. 자율 탐색·Nav2는 향후 과제로 구분함.
- DEHAZE: README의 방법·평가 설명을 반영함. 소스·결과 파일이 없어 코드 검증 완료로 표현하지 않음.
- 위 확인은 개인 기여·성능 재현·AI 개발 도구 사용 확인을 대체하지 않음.

## 평소 수정과 자동 갱신
- [수정 위치·자동화 설치·AI 활용 기록 안내](EDITING.md)
- [새 프로젝트 작성 양식](templates/project.md)
- 프로젝트의 역할·성과·AI 활용은 해당 projects 문서에서 수정합니다.
- .github/workflows/update-archive.yml 설치 후에는 main 저장 시 HTML·파일 지도·manifest를 자동 갱신합니다. 설치와 실제 실행 상태는 GitHub Actions에서 확인합니다.

## 작성과 활용
- [보완할 정보 목록](CHECKLIST.md)
- [업로드·에이전트 연결 안내](START_HERE.md)
- [HTML 시작 문서](docs/index.html): 에이전트 안내·파일 지도·원본 경로·경험 본문 포함
- [출처 원본](sources/README.md): PDF 원본과 출처 ID
- [지원처별 생성 결과의 위치](outputs/README.md): 원본 경험과 구분
- 자동화 설치 후 main에 원본을 저장하면 HTML·파일 지도·manifest가 함께 갱신됩니다. 수동 생성 명령은 `python3 scripts/build_html.py`입니다.
- 동기화 검사: `python3 scripts/build_html.py --check`

## 자동 작성 시 지킬 원칙
- 경험 사실은 상세 Markdown과 근거 자료에서 읽습니다. memory는 맥락, README는 목록입니다.
- 문서에 없는 수치·수상 등급·담당 범위·기술 숙련도를 만들지 않습니다.
- 팀 전체 결과와 개인 기여를 구분합니다.
- 미확인 표시와 원문의 ‘현재’를 확정 사실로 바꾸지 않습니다.
- 자세한 해석 규칙은 [AGENTS.md](AGENTS.md)를 따릅니다.
