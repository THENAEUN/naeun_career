---
record_id: "project:vit-dehazing"
record_type: "project"
verification_status: "source_and_repository_reviewed_draft"
source_ids: ["portfolio-001", "github-dehaze-001"]
source_pages: [1]
source_locations: [{"source_id": "portfolio-001", "pages": [1]}, {"source_id": "github-dehaze-001", "repository": "THENAEUN/DEHAZE", "commit": "e77eb3aeba7a2e445759241c82159554147da37c", "review_path": "sources/github-dehaze-001.md"}]
---

# Vision Transformer 기반 이미지 안개 제거

## 기본 정보
- 경험 ID: project:vit-dehazing
- 기간: 2026년 1학기 (원본 포트폴리오)
- 소속·진행 맥락: 안개제거프로젝트
- 팀 규모와 본인 담당 범위: 확인 필요
- 코드 저장소: [DEHAZE](https://github.com/THENAEUN/DEHAZE)
- 공개 상태: 확인한 커밋에는 README.md만 존재함. 아래 방법·문제 해결·평가 절차는 README에 서술된 내용이며 소스 코드·결과 파일을 직접 대조하지 못함.
- 원문 기술: Vision Transformer, README에서 AdvancedDehazeFormer로 명명한 구조, 색상 보존 손실, 패치 기반 추론, PSNR·SSIM·Runtime 평가.

## 배경과 목표
안개로 시야가 저하된 단일 이미지에서 가시성과 색감을 복원하는 프로젝트다. README는 기존 복원 과정의 색상 왜곡과 고해상도 추론 시 GPU 메모리 초과를 문제로 제시하며, 단일 이미지에서 실제 야외 이미지와 영상으로 적용 범위를 확장하는 목표를 설명한다.

## 전체 결과물과 개인 기여
- 원본 포트폴리오: Vision Transformer 기반 안개 제거 모델과 커스텀 손실 함수 설계로 기재됨.
- README: 모델 구조 도입, 색상 보존 손실 추가, 패치 추론, 평가 리포트 저장 파이프라인을 구현했다고 서술함.
- 현재 공개 저장소에서 직접 확인한 결과물: 프로젝트 설명 README.
- 본인이 직접 구현·설계한 범위, 기존 모델·팀원 작업과의 구분: 확인 필요.

## 입력과 출력
- README의 입력: 안개가 낀 고해상도 이미지.
- README의 목표 출력: 색상 왜곡을 줄인 복원 이미지.
- README의 평가 출력: summary_results.csv, per_image_results.csv에 PSNR·SSIM·Runtime 저장.
- 현재 커밋에는 위 이미지·CSV·평가 스크립트가 없어 실제 생성 결과는 확인 필요.

## README에 기재된 문제 해결 과정
| 문제 | 기재된 대응 | 근거 수준 |
|---|---|---|
| L1 손실만 사용할 때 색감이 흐려지는 현상 | 정답·예측 이미지의 RGB 벡터 각도를 비교하는 Color Loss 추가 | README 서술. 수식·가중치·코드·색상 개선 수치 미제공 |
| 초고해상도 이미지의 CUDA OOM | 이미지를 패치로 나누어 순차 추론 후 재조합 | README 서술. 패치 크기·겹침·이음새 처리·메모리 사용량 미제공 |
| 모델 구조의 복원 품질 보완 | Vision Transformer 기반 AdvancedDehazeFormer 도입 | README 명칭. 구조·기존 모델과의 변경점·학습 코드 미제공 |
| Hazy·GT 파일 대응과 평가 자동화 | 정규표현식으로 숫자 식별자를 매칭하고 평가 결과를 두 CSV로 저장 | README 서술. 매칭·평가 코드와 CSV 미제공 |

이 항목은 문서에 보고된 프로젝트 작업을 정리한 것이며, 현재 공개 코드로 검증된 구현이라고 표현하지 않는다. 본인이 실제로 겪은 상황·선택한 이유·검증 결과는 추가 자료로 확인해야 한다.

## 평가 계획·조건과 성과
- README의 평가 조건: O-HAZE 43장을 고정 테스트셋으로 사용한다고 기재함. 데이터 목록·분할 근거·코드는 미제공이므로 표준 공식 분할로 단정하지 않음.
- 평가 항목: PSNR, SSIM, Runtime(초).
- 정량 성과: 실제 평균값·이미지별 값·비교 기준·실험 횟수 미제공.
- GPU 메모리 40GB 이상에서도 OOM이 발생했다는 설명은 README의 문제 보고이며, 확인된 하드웨어 사양·측정 로그가 아님.
- 색감 복원·OOM 해결·속도 향상의 정도를 확정하려면 코드·시각 결과·CSV·실험 조건이 추가로 필요함.

## 적용 범위와 향후 과제
- README의 단계: 단일 이미지 → 실제 안개 사진 → 영상 안개 제거.
- 각 단계의 완료 여부와 영상 실시간 처리 성능은 확인 필요. 향후 목표를 구현 완료 성과로 바꾸지 않음.
- 주관적 배운 점, 손실 함수 비교 실험, 패치 적용 전후 검증 자료: 확인 필요.

## 확인 근거
- [현재 커밋 README](https://github.com/THENAEUN/DEHAZE/blob/e77eb3aeba7a2e445759241c82159554147da37c/README.md)
- [확인 커밋의 파일 목록](https://github.com/THENAEUN/DEHAZE/tree/e77eb3aeba7a2e445759241c82159554147da37c)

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
- 출처 ID: portfolio-001, github-dehaze-001
- [원본 포트폴리오 PDF](../sources/portfolio_bootcamp.pdf)
- [GitHub 확인 내역과 근거](../sources/github-dehaze-001.md)
- [전체 경험 목록](../README.md)
