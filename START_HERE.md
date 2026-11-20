# 업로드와 에이전트 연결

## GitHub에 반영
1. 압축을 해제하고 `naeun_career` 폴더를 엽니다.
2. 기존 저장소에서 직접 수정한 파일이 있다면 해당 내용을 보관하고 이번 파일과 합칩니다. 이번 묶음은 이전 제공 파일을 기준으로 수정한 버전입니다.
3. GitHub 저장소에서 Add file → Upload files를 엽니다.
4. Finder에서 `naeun_career` 안의 파일과 하위 폴더를 함께 끌어다 놓습니다. ZIP 자체나 바깥 폴더 한 겹을 추가하지 않습니다.
5. Commit changes로 저장합니다. ZIP 안의 파일을 GitHub에 자동 반영한 것은 아닙니다.
6. 저장소 루트에 `AGENTS.md`, `README.md`, `memory.md`, `manifest.json`이 있고, `docs/index.html`과 `sources/portfolio_bootcamp.pdf`가 해당 폴더 안에 있는지 확인합니다.

## 에이전트 연결: 저장소 전체를 읽을 수 있을 때
읽기 권한이 있는 GitHub 연동 도구에서 다음 지시와 저장소 정보를 전달합니다.

```text
THENAEUN/naeun_career를 자료 원본으로 사용해.
저장소 루트의 AGENTS.md → README.md → memory.md → manifest.json 순서로 읽어.
manifest의 canonical_path는 모두 저장소 루트 기준이야.
필요한 경험 원본과 sources의 근거를 같은 커밋에서 읽고,
개인 기여와 팀 성과, 미확인 항목을 구분해 작성해.
이번 지원 공고와 문항은 별도로 전달할게.
```

## 에이전트 연결: HTML 하나만 읽을 수 있을 때
GitHub API·파일 도구로 가져온 `docs/index.html`의 원문 또는 실제 게시한 HTML 페이지를 전달합니다. 비공개 GitHub의 파일 화면 URL만 전달하면 읽기 권한이나 원문 접근이 되지 않을 수 있습니다.

```text
전달한 HTML은 경험 기록 저장소의 스냅샷이야.
상단 agent-start부터 읽고 AGENTS → README → memory → 파일 지도 순서로 확인해.
HTML 내부 앵커로 필요한 기록을 찾고, data-record-id와 data-source-path를 근거에 남겨.
data-source-path는 저장소 루트 기준 경로야.
HTML만 읽었으면 저장소 최신 상태까지 확인했다고 가정하지 마.
```

이 안내는 권장 입력 방식입니다. 파일 이름만으로 모든 에이전트가 안내나 memory를 자동으로 읽는 것은 아닙니다. 실제 자동 작성 기능은 사용할 도구에 연결해야 합니다.

## 평소 수정과 자동 갱신
[EDITING.md](EDITING.md)에 수정할 파일, GitHub 웹 편집 순서, 자동화 최초 설치, 새 프로젝트 양식과 AI 활용 기록 방법을 정리했습니다.

## 수정과 동기화
- 사실은 상세 Markdown에서 수정합니다. 첫머리 메타데이터의 `record_id`는 같은 경험의 고정 ID이므로 유지합니다.
- memory는 자료 범위·맥락이 바뀔 때 수정합니다. 성과 사실을 중복 저장하지 않습니다.
- 파일 추가 시 앞부분에 다른 문서와 같은 메타데이터를 적습니다. ID는 중복되지 않게 정합니다.
- 파일 이동 시 ID를 유지하고 Markdown 상대 링크를 고칩니다.
- 자동화 설치 후 main에 저장하면 GitHub Actions가 생성 명령을 실행합니다. 수동으로는 `python3 scripts/build_html.py`를 실행합니다. Python 표준 라이브러리만 사용합니다.
- `python3 scripts/build_html.py --check`가 통과하면 원본과 생성 파일이 일치합니다. 오류가 나면 파일 누락·중복 ID·링크 오류·생성본 불일치를 확인합니다.
- 자동화 설치 전에는 변경한 Markdown과 함께 생성 파일도 업로드합니다. 자동화 설치 후에는 Markdown 저장으로 갱신되고, Actions 실행 성공을 확인합니다.

## 각 파일의 역할
| 파일 | 역할 | 경험 사실의 원본 여부 |
|---|---|---|
| AGENTS.md | 읽기·해석·작성 규칙 | 아님 |
| README.md | 전체 목록 | 요약 |
| memory.md | 자료 범위·미확인 상태 | 아님 |
| FILE_MAP.md, manifest.json | 고유 ID·위치·동기화 정보 | 아님 |
| 경험별 Markdown | 사실 기록 | 원본 |
| sources/ | 증빙 원본 | 근거 |
| docs/index.html | 안내와 원본 본문의 통합 HTML | 생성 스냅샷 |
| outputs/ | 지원처별 생성 초안 | 아님 |
