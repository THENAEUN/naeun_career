# 동화 삽화 해설·점자 프로젝트 저장소 확인

## 확인 범위

- 검토일: 2026-12-20.
- 연결 대상: [THENAEUN/storybook-scene-braille](https://github.com/THENAEUN/storybook-scene-braille).
- 확인한 고정 커밋: [7386658eac0ef5bd8f489564a4ff377e28bac01a](https://github.com/THENAEUN/storybook-scene-braille/commit/7386658eac0ef5bd8f489564a4ff377e28bac01a). 이후 최신 main도 이 커밋과 같다고 가정하지 않는다.
- 읽은 근거: 고정 커밋의 AGENTS·README·PROJECT_RECORD·PREPARATION과 Python 코드 8개. 보조 비교 자료로 사용자가 2026-12-19 첨부한 코드 ZIP을 확인했다.
- 원본 ZIP SHA-256: `52395873433af0551a9d21eb9a8aec3665db6f3b1566ff382493b183abce89e8`.
- 원본 ZIP 이름: `202392028_이나은_소스코드 (1).zip`.
- GitHub API의 고정 커밋 트리에서 파일을 가져오고 Git blob 해시를 대조했다. 실제 Gemini 호출, 모델 학습, 점자 품질·사용자 평가는 실행하지 않았다.
- 개인 프로젝트이며 기획부터 구현까지 직접 진행했다는 범위는 2026-12-01 대화에서 사용자가 확인한 내용임.

## 파일 경로와 확인 내용

아래 경로는 외부 프로젝트의 루트 기준이며 확인한 고정 커밋에 존재한다. naeun_career 내부에 소스 코드를 복사하지 않았다.

| 파일 | 확인한 구현 |
|---|---|
| `app.py` | Streamlit 입력 화면. 같은 이름의 이미지·JSON을 묶고, 동화 문맥과 삽화로 Gemini 장면 설명을 생성한 뒤 유니코드 점자로 표시 |
| `inference.py` | 단일 이미지와 수동으로 지정한 이야기 문맥을 사용한 콘솔 시연 |
| `relabel_blip2.py` | 실제 모델은 BLIP Large. 영어 캡션을 생성한 뒤 GoogleTranslator로 한국어 번역하여 JSON 저장 |
| `preprocess_text.py` | KoNLPy Okt 토큰화, 어휘 사전, 인코딩·패딩 및 pickle 저장 |
| `dataset.py` | 이미지·캡션을 함께 읽는 PyTorch Dataset |
| `train.py` | ResNet50 인코더와 Transformer 디코더 캡셔닝 모델 학습 코드 |
| `organize_files.py` | 지정 경로의 이미지·JSON 이동·정리 |
| `resize_overwrite_all.py` | 원본 이미지 파일을 224×224로 덮어쓰는 리사이즈 |

## 해석상 주의점

- 앱은 이미지와 JSON 한 쌍을 입력으로 요구한다. OCR이나 PDF 직접 입력의 구현 근거는 없다.
- 화면의 점자 출력은 `braillify.translate_to_unicode()`가 만드는 유니코드 문자열이다. 점자 프린터나 촉각 장치 제어의 구현 근거는 없다.
- Gemini 앱과 ResNet50–Transformer 학습 코드는 별도 경로다. 앱이 자체 학습 가중치를 불러온다고 기록하지 않는다.
- 파일명과 달리 `relabel_blip2.py`는 BLIP-2가 아닌 `Salesforce/blip-image-captioning-large`를 사용한다.
- 학습 코드가 있다는 사실만으로 학습 완료, 평가 수치, 비교 실험의 시간 순서를 확정하지 않는다.
- 첨부 ZIP에는 API 키 직접 기재가 있었지만 확인한 GitHub 커밋의 코드에는 환경변수·.env 설정이 적용되어 있다. 이 문서에 키 값을 옮기지 않고 원본 ZIP도 커리어 저장소에 복사하지 않는다.

## GitHub 고정 커밋에서 읽은 파일과 식별자

| 파일 경로 | Git blob SHA | SHA-256 |
|---|---|---|
| [AGENTS.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/AGENTS.md) | `bb4200ebd30a64eebb3a1194476140d4b4694df3` | `938b75c16615a989b2d02584fffd6b2eb140bc4ed0a4c876de67f622bc3827fe` |
| [README.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/README.md) | `61f0d74a320970d0efe6ada4d5572b0b1c9769c2` | `452955624dc3c07b2aee7a5502b44665dfa6f2236ccb76acb735c00a27ec5f87` |
| [docs/PROJECT_RECORD.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/docs/PROJECT_RECORD.md) | `67906c93b9604e58d26adc6c8b59eca62aafc7fb` | `7f7f9f57b2470711de95c87f6b9ae14d0f36e18dc54c67f486d9254223ca6eee` |
| [docs/PREPARATION.md](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/docs/PREPARATION.md) | `3ce3c9b1da605412614e8b50a0c6af4be5b622c3` | `664167b5f5da11b55c849f2c38cf15e3d0e131723a68113346da52a9671caf2e` |
| [app.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/app.py) | `e8505cd12cae33df590f78b49d4fadf88abe0ff0` | `077a211e76ff3f3cb9d6aec3ec89b38b077c72fcd343ecf53d2ccc41846332a3` |
| [inference.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/inference.py) | `ebb088ca271b96927e70e1f057f9254a10c4e2f9` | `50ee78aacae669ffc201352e3ffd7f49a903e0e2a0d835c5da23b5349b63e5a2` |
| [relabel_blip2.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/relabel_blip2.py) | `cbfd7141cf12575f835eec90d1509e5edc183b1d` | `8edc2fbc6df871a017f00a8def52e1010d143e578ecb6e76e8883a53b8e8253a` |
| [train.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/train.py) | `c58707d0be8052e8fe3d04c48e2b36348165cf51` | `6d8b46c1ee95f4b195c7398be267cb999f515b606dc38fb2e588f62723db47ef` |
| [dataset.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/dataset.py) | `1eb7657e0144005395c0ac19dac0757a68a60a78` | `e8b9574aa26b71934e8ef951b9071e8abcbf1635e11a1d4b5851ade52815efa5` |
| [preprocess_text.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/preprocess_text.py) | `2e5a8496a5db6cbaa8dc629d742ef1d91399b0db` | `7f4f463d60bb4b6ad8d033051665db811f5535aaaea2ea1a731bcc2edbef467e` |
| [organize_files.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/organize_files.py) | `d5e90f2e1df7dbe9c97d852f7505d03308cfc2ca` | `d3d5b119cc83e6e9c5fbc5e234f9ae95ab43e55835c45f47b6245f5d2c504e1b` |
| [resize_overwrite_all.py](https://github.com/THENAEUN/storybook-scene-braille/blob/7386658eac0ef5bd8f489564a4ff377e28bac01a/resize_overwrite_all.py) | `b28d404a00afb8384b8e70e5edd1c536136f76c5` | `cfa47ad2786c8a37f9622e80da307485a58d79ef57d2b37c848a2a0b9b9ef5eb` |

## 첨부 파일별 식별자

| 원본 파일 | SHA-256 |
|---|---|
| `app.py` | `14f9227a7b589d585a72f910ab2b4ad7aedd2aa4a449170ffc0e425e1a906d32` |
| `dataset.py` | `e7fdef8d20a40f642905622604d088223863cb7c873dfab6a826bae142bba678` |
| `inference.py` | `a86d8915a46d32766f48c2b1b5da9fba336a0fbdb2d940dfe30d7c025d115556` |
| `train.py` | `5661c5a9700b11b51eebc9235bce8b664634fb223abe3d704c062565e15cab36` |
| `organize_files.py` | `d3d5b119cc83e6e9c5fbc5e234f9ae95ab43e55835c45f47b6245f5d2c504e1b` |
| `preprocess_text.py` | `25fad6d5ba4c1b53669055665181aef2a188ee3cc96c0bdc2f0b295e07a83296` |
| `relabel_blip2.py` | `7d00dc4e881a0d2e7982084533bd61ca36d0fd6ff080a7a4fcb4e444b8bcd702` |
| `resize_overwrite_all.py` | `5c640d432a227b4c7f7071c4d42d4943a5d93dac51f76f2e0c1f82e30d50387f` |

## 에이전트의 다음 확인 순서

1. `projects/multimodal-braille.md`의 요약과 사용자 확인 범위를 읽는다.
2. 연결된 외부 저장소에서 README를 읽고, 실제 필요한 파일만 확인한다.
3. 확인한 파일 경로·커밋 SHA·확인일을 기록한다.
4. 접근하지 못한 파일은 접근 불가로 남긴다. 위 첨부 코드의 해시를 Git 커밋 SHA로 사용하지 않는다.
5. 코드 변경이 개인 역할·성과·개발 보조 AI 사용의 추가 확인을 대체한다고 해석하지 않는다.
