# 수정과 자동 갱신 안내

## 평소 수정할 위치
| 바꾸려는 내용 | 수정할 파일 | 방법 |
|---|---|---|
| 프로젝트의 역할·과정·성과·AI 활용 | projects 안의 해당 프로젝트 .md | 해당 항목의 확인 필요를 실제 내용으로 수정 |
| 연구·논문 | research 안의 해당 .md | 서지정보·개인 기여·결과와 근거 추가 |
| 연구생 등 경력 | experience 안의 해당 .md | 기간·업무·기여 범위 추가 |
| 교육·연수 | activities 안의 해당 .md | 활동·결과·증빙 추가 |
| 학력·지원 방향 | profile.md | 실제 상태로 수정 |
| 기술·학습·수행 가능 작업 | skills.md | 실제 사용 사례와 근거를 연결 |
| 수상·선정 | activities/achievements.md | 상명·날짜·증빙 추가 |
| 새 경험의 전체 목록 | README.md | 새 상세 문서의 상대 링크 추가 |
| 자료 범위·장기 작업 맥락 | memory.md | 맥락이 바뀐 경우만 수정 |
| 읽기·작성 규칙 | AGENTS.md | 규칙이 바뀐 경우만 수정 |

docs/index.html, FILE_MAP.md, manifest.json은 생성 결과입니다. 이 세 파일을 직접 고치면 다음 자동 생성에서 덮어씁니다. 실제 내용은 원본 Markdown에서 고칩니다.

## 기존 파일을 GitHub에서 수정
1. 저장소에서 해당 파일을 엽니다.
2. 연필 아이콘을 눌러 본문을 수정합니다.
3. Preview로 확인한 뒤 Commit changes로 저장합니다.
4. 맨 위 메타데이터의 record_id는 같은 경험의 고정 ID이므로 유지합니다. 본문 내용과 미확인 상태를 실제 정보로 바꿉니다.
5. 자동화 설치 후에는 Actions의 Update career archive가 성공했는지 확인합니다. 실패한 경우 HTML은 이전 상태일 수 있습니다.

## 새 프로젝트 추가
1. [프로젝트 양식](templates/project.md)의 전체 내용을 복사합니다. GitHub의 Raw 화면을 사용하면 맨 위 메타데이터도 함께 복사할 수 있습니다.
2. Add file → Create new file에서 projects/my-new-project.md처럼 파일 이름을 입력합니다.
3. 붙여넣은 뒤 record_id를 project:my-new-project처럼 고유한 값으로 바꿉니다. 파일 이름은 바꿀 수 있지만 같은 경험의 ID는 나중에도 유지합니다.
4. 실제 내용과 AI 활용 기록을 채웁니다. 기존 PDF에 없는 기록은 source_ids와 source_pages를 빈 목록으로 유지하고 새 근거 링크를 본문에 적습니다.
5. 저장한 뒤 README에 새 문서 링크를 추가합니다. 아래 예시를 실제 파일명에 맞춰 사용합니다.
6. 자동화가 HTML·파일 지도·manifest를 갱신합니다. README의 요약 행은 사용자가 추가하는 항목입니다.

```markdown
[새 프로젝트](projects/my-new-project.md)
```

## HTML 자동 갱신: 한 번 설치
압축에는 .github/workflows/update-archive.yml이 포함되어 있습니다. 이 경로에 파일이 있어야 GitHub Actions가 인식합니다.

### Finder에서 함께 올리기
1. 압축을 푼 폴더에서 Command + Shift + . 을 눌러 숨김 파일·폴더 표시를 켭니다.
2. .github 폴더까지 포함해 기존 파일과 함께 GitHub 업로드 영역에 끌어다 놓습니다.
3. 업로드 경로가 .github/workflows/update-archive.yml인지 확인하고 저장합니다.

### GitHub에서 직접 만들기
숨김 폴더 업로드가 어렵다면 Add file → Create new file을 누르고 파일 이름에 .github/workflows/update-archive.yml을 적습니다. 아래 YAML 전체를 붙여넣고 main에 저장합니다.

```yaml
name: Update career archive

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: write

concurrency:
  group: career-archive-main
  cancel-in-progress: false

jobs:
  refresh:
    runs-on: ubuntu-latest
    steps:
      - name: Read the current main branch
        uses: actions/checkout@v6
        with:
          ref: main
          fetch-depth: 0

      - name: Generate HTML and indexes
        run: python3 scripts/build_html.py

      - name: Check generated files
        run: python3 scripts/build_html.py --check

      - name: Save generated files
        shell: bash
        run: |
          set -euo pipefail
          git add -- docs/index.html FILE_MAP.md manifest.json
          if git diff --cached --quiet -- docs/index.html FILE_MAP.md manifest.json; then
            echo "Generated files are already current."
            exit 0
          fi
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git commit -m "chore: update generated career archive"
          git push origin HEAD:main
```

## 설치 후 동작
- main에 수정 커밋이 들어오면 GitHub가 생성 스크립트와 동기화 검사를 실행합니다.
- 변경이 있으면 docs/index.html, FILE_MAP.md, manifest.json 세 파일만 자동 커밋합니다.
- 변경이 없으면 추가 커밋을 만들지 않습니다.
- 사용자는 경험 원본을 수정하고 저장하면 됩니다. 로컬에서 매번 Python을 실행하거나 HTML을 다시 업로드할 필요가 없습니다.
- GITHUB_TOKEN으로 만든 자동 커밋은 이 push 워크플로를 다시 실행하지 않아 반복 갱신을 피합니다.
- 수동으로 다시 실행하려면 Actions → Update career archive → Run workflow를 사용합니다.
- 이 ZIP을 만든 단계에서는 실제 GitHub 저장소의 자동화가 활성화된 상태가 아닙니다. 업로드와 첫 실행 성공을 확인해야 합니다.

## 실행이 실패하면
- Actions에서 실패한 실행과 단계를 열어 오류를 확인합니다.
- `No module named 'archive_builder'`: `scripts/build_html.py`와 `scripts/archive_builder.py`가 같은 폴더에 있어야 합니다. 다운로드 중 붙은 `(1)` 등의 접미사가 있는 파일을 정식 파일 대신 올리지 않습니다.
- Duplicate record_id: 새 프로젝트 ID가 기존 기록과 겹치는지 확인합니다.
- Missing targets: 출력된 모든 문서와 경로를 확인합니다. Markdown 링크는 문서 위치를 기준으로 하므로 `activities/` 안에서 루트 README는 `../README.md`, PDF는 `../sources/portfolio_bootcamp.pdf`입니다. 미작성 링크를 `(링크)`처럼 실제 경로 자리에 남기지 않습니다.
- 사진 경로에 공백·괄호가 있으면 `![설명](<../sources/awards/실제 파일명.jpeg>)`처럼 꺾쇠로 감쌉니다. URL로 인코딩한 경로와 한글 자모 조합 차이도 생성기에서 처리합니다. 파일이 없으면 사진 확인 안내를 표시하면서 나머지 HTML 생성은 계속합니다.
- Missing metadata: 새 경험 문서의 맨 위 메타데이터가 빠졌는지 확인합니다.
- git push의 쓰기 권한 오류: 워크플로의 contents: write 선언이 유지되는지와 저장소·조직의 Actions 권한 정책을 확인합니다.
- main이 직접 쓰기 금지된 보호 브랜치이면 이 직접 커밋 방식은 차단될 수 있습니다. 해당 환경에서는 PR 방식으로 바꿔야 합니다.
- 일반 main 커밋과 자동 커밋이 겹쳐 push가 거절되면 다음 실행이 끝나는지 확인하거나 Run workflow로 다시 실행합니다. 강제 push는 사용하지 않습니다.

## HTML 파일 갱신과 사이트 공개의 차이
이 자동화는 저장소의 HTML 파일을 갱신합니다. GitHub Pages 배포를 설정하는 작업은 별도입니다. GITHUB_TOKEN의 자동 커밋은 기본 Pages 빌드를 자동으로 시작하지 않으므로, 추후 사이트까지 자동 게시하려면 별도 배포 작업을 붙입니다. 에이전트가 저장소의 HTML 원문을 읽는 경우에는 사이트 게시가 필요하지 않습니다.

## AI 활용 기록 작성 방법
프로젝트 자체에 AI 모델을 넣은 경험과, 개발 과정에서 ChatGPT·Claude·Copilot 등으로 도움받은 경험을 구분합니다. 도구를 썼다는 사실뿐 아니라 아래 내용을 실제 사례로 남깁니다.

| 항목 | 작성할 내용 |
|---|---|
| 목적 | 어떤 문제 때문에 AI를 사용했는지 |
| 입력 설계 | 어떤 코드·오류·자료·요구사항·제약을 전달했는지 |
| AI의 작업 | 생성·분석·추천한 범위 |
| 나의 작업 | 직접 판단·설계·수정·검증한 범위 |
| 검증 | 테스트·실험·원문 대조로 어떤 결과를 확인했는지 |
| 개선 | 잘못된 답을 찾아 어떻게 재질문·수정·폐기했는지 |
| 효과·근거 | 결과가 무엇이며 어떤 기록으로 확인할 수 있는지 |

### 형식 설명용 가상 예시
실제 사용자 경험으로 취급하지 않습니다.

- 상황: 입력 형식이 달라 일부 문서에서 파싱 오류가 발생했다.
- AI 활용: 실패한 입력 예시, 오류 로그, 원하는 출력 구조를 전달하고 원인 후보와 수정안을 요청했다.
- 본인 판단: 제안 중 정규식만 바꾸는 방식은 예외 처리에 부족하다고 판단해 입력 검사 단계를 직접 추가했다.
- 검증: 정상·누락·형식 오류 입력을 실행해 필수 값이 조용히 빠지지 않는지 확인했다.
- 근거: 수정 커밋, 재현 입력과 실행 결과.
- 효과: 실제 측정이 없는 시간 절감률이나 정확도 향상 수치는 작성하지 않았다.

평가 기준은 지원처마다 다르므로 이 양식이 특정 기업의 평가 점수를 보장하지는 않습니다. 실제 사용과 검증 근거에 맞게 기록합니다.

[전체 경험 목록](README.md)
