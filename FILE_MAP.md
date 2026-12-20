# 파일 지도

자동 생성 파일입니다. 모든 경로는 저장소 루트 기준입니다. 대소문자를 유지합니다.

## 읽는 순서
1. [AGENTS.md](AGENTS.md)
2. [README.md](README.md)
3. [memory.md](memory.md)
4. 현재 파일 지도 또는 [manifest.json](manifest.json)
5. 필요한 원본 기록과 출처 자료

## 기록별 위치
| 고유 ID | 역할 | 원본·안내 경로 | HTML 위치 |
|---|---|---|---|
| guide:agents | instructions | [AGENTS.md](AGENTS.md) | [HTML](docs/index.html#guide-agents) |
| guide:readme | index | [README.md](README.md) | [HTML](docs/index.html#guide-readme) |
| guide:memory | context | [memory.md](memory.md) | [HTML](docs/index.html#guide-memory) |
| guide:file-map | generated_index | [FILE_MAP.md](FILE_MAP.md) | [HTML](docs/index.html#guide-file-map) |
| guide:checklist | checklist | [CHECKLIST.md](CHECKLIST.md) | [HTML](docs/index.html#guide-checklist) |
| guide:start | workflow | [START_HERE.md](START_HERE.md) | [HTML](docs/index.html#guide-start) |
| guide:editing | workflow | [EDITING.md](EDITING.md) | [HTML](docs/index.html#guide-editing) |
| guide:project-template | template_not_experience | [templates/project.md](templates/project.md) | [HTML](docs/index.html#guide-project-template) |
| guide:sources | source_index | [sources/README.md](sources/README.md) | [HTML](docs/index.html#guide-sources) |
| guide:outputs | output_guidance | [outputs/README.md](outputs/README.md) | [HTML](docs/index.html#guide-outputs) |
| evidence:github-chicken-001 | evidence_review_not_experience | [sources/github-chicken-001.md](sources/github-chicken-001.md) | [HTML](docs/index.html#evidence-github-chicken-001) |
| evidence:github-go2-001 | evidence_review_not_experience | [sources/github-go2-001.md](sources/github-go2-001.md) | [HTML](docs/index.html#evidence-github-go2-001) |
| evidence:github-dehaze-001 | evidence_review_not_experience | [sources/github-dehaze-001.md](sources/github-dehaze-001.md) | [HTML](docs/index.html#evidence-github-dehaze-001) |
| evidence:github-storybook-001 | evidence_review_not_experience | [sources/github-storybook-001.md](sources/github-storybook-001.md) | [HTML](docs/index.html#evidence-github-storybook-001) |
| achievements:main | achievements | [activities/achievements.md](activities/achievements.md) | [HTML](docs/index.html#achievements-main) |
| activity:global-programs | activity | [activities/global-programs.md](activities/global-programs.md) | [HTML](docs/index.html#activity-global-programs) |
| activity:training | activity | [activities/training.md](activities/training.md) | [HTML](docs/index.html#activity-training) |
| experience:research-assistant | experience | [experience/research-assistant.md](experience/research-assistant.md) | [HTML](docs/index.html#experience-research-assistant) |
| profile:main | profile | [profile.md](profile.md) | [HTML](docs/index.html#profile-main) |
| project:bee-mite-detection | project | [projects/bee-mite-detection.md](projects/bee-mite-detection.md) | [HTML](docs/index.html#project-bee-mite-detection) |
| project:chicken-detection-tracking | project | [projects/chicken-detection-tracking.md](projects/chicken-detection-tracking.md) | [HTML](docs/index.html#project-chicken-detection-tracking) |
| project:go2-cave-survivor | project | [projects/go2-cave-survivor.md](projects/go2-cave-survivor.md) | [HTML](docs/index.html#project-go2-cave-survivor) |
| project:hospital-delivery-robot | project | [projects/hospital-delivery-robot.md](projects/hospital-delivery-robot.md) | [HTML](docs/index.html#project-hospital-delivery-robot) |
| project:multimodal-braille | project | [projects/multimodal-braille.md](projects/multimodal-braille.md) | [HTML](docs/index.html#project-multimodal-braille) |
| project:senior-app-assistant | project | [projects/senior-app-assistant.md](projects/senior-app-assistant.md) | [HTML](docs/index.html#project-senior-app-assistant) |
| project:tourism-trend-agent | project | [projects/tourism-trend-agent.md](projects/tourism-trend-agent.md) | [HTML](docs/index.html#project-tourism-trend-agent) |
| project:vit-dehazing | project | [projects/vit-dehazing.md](projects/vit-dehazing.md) | [HTML](docs/index.html#project-vit-dehazing) |
| research:skincare-recommendation | research | [research/skincare-recommendation.md](research/skincare-recommendation.md) | [HTML](docs/index.html#research-skincare-recommendation) |
| skills:main | skills | [skills.md](skills.md) | [HTML](docs/index.html#skills-main) |

## 근거 자료
| 출처 ID | 경로 | 근거 범위 |
|---|---|---|
| portfolio-001 | [sources/portfolio_bootcamp.pdf](sources/portfolio_bootcamp.pdf) | 3쪽 PDF |
| github-chicken-001 | [sources/github-chicken-001.md](sources/github-chicken-001.md) | GitHub 고정 커밋 정적 확인 |
| github-go2-001 | [sources/github-go2-001.md](sources/github-go2-001.md) | GitHub 고정 커밋 정적 확인 |
| github-dehaze-001 | [sources/github-dehaze-001.md](sources/github-dehaze-001.md) | GitHub 고정 커밋 정적 확인 |
| github-storybook-001 | [sources/github-storybook-001.md](sources/github-storybook-001.md) | GitHub 고정 커밋 정적 확인 |

## 생성·작성 결과 구분
- `docs/index.html`: 안내와 경험 원본 본문을 합친 읽기 스냅샷
- `manifest.json`: 같은 입력의 ID·경로·출처·SHA-256 정보
- `scripts/build_html.py`: HTML·manifest·파일 지도를 함께 재생성
- `outputs/`: 지원처별 생성 초안. 기본 경험 검색에서 제외

## 동기화 식별자
생성 입력 묶음 ID(깃 커밋 번호가 아님):
bd46fe9dabad9e52c49008aa1705a48b2879e9af2166ea67350b730df1ba4131

원본 변경 후 `python3 scripts/build_html.py`를 실행하고 생성 파일을 함께 반영합니다.
