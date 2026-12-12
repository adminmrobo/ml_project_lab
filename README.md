# 기계학습 프로젝트 AI 소프트웨어 연구소 — 15층 강의 해설

국민대학교 소프트웨어융합대학원 인공지능전공 「기계학습프로젝트」(7176301-01, 2026학년도 2학기) 강의를 **15층짜리 AI 소프트웨어 연구소**로 옮긴 해설 사이트입니다. 한 주에 한 층씩 올라가며, 층마다 연구소 식구들이 토의·토론·시험·개발을 하면서 개념을 풉니다.

- **보기** https://adminmrobo.github.io/ml_project_lab/
- **진행 방식** 검증팀(초파리 연구원 · 인턴 시아 · X1 · X2)과 개발팀(주판봇 · 인턴 모아 · 조수 하루 · X3)이 층마다 작업판(개발 · 시험·검증 · 토의 · 토론 · 문서)을 나눠 맡고, 마지막에 팀 대항전을 벌입니다. 심판은 박사입니다.
- **저자** 안상선 ((주)M-Robo 대표) · [소개](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **라이선스** CC BY-NC 4.0 (캐릭터 그림 제외)

## 15층

| 층 | 주차 | 페이지 | 활동 |
|---|---|---|---|
| 1F | 1 | [연구소 첫날 — AI 소프트웨어는 무엇으로 움직이나](floors/f01_ai_model_overview.html) | 신입 연수 · 토의 |
| 2F | 2 | [첫 제품 개발 — 생선 판별기와 무게 예측기](floors/f02_supervised_classification_regression.html) | 개발 스프린트 · 시험 |
| 3F | 3 | [품질 보증실 — 성적표를 의심하는 법](floors/f03_model_evaluation.html) | 품질 감사 · 토론 |
| 4F | 4 | [실험실 — 축을 바꾸고 시험지를 돌려 쓰기](floors/f04_features_cross_validation.html) | 쪽지시험 · 실험 |
| 5F | 5 | [설명 회의실 — 확률을 내는 직선과 질문의 나무](floors/f05_logistic_decision_tree.html) | 코드 리뷰 · 토론 |
| 6F | 6 | [튜닝 공방 — 손잡이 · 투표 · 몇 바퀴](floors/f06_hyperparameter_ensemble_epoch.html) | 해커톤 · 개발 |
| 7F | 7 | [**중간 점검실** — 여행자 보험금 청구 예측 과제](floors/f07_midterm_insurance_claim.html) | 시험 · 과제 상담 |
| 8F | 8 | [배포 회의실 — 드문 청구를 잡고, 브라우저로 내보내기](floors/f08_anomaly_case_assignment_help.html) | 과제 상담 · 배포 회의 |
| 9F | 9 | [보안팀 — 가짜 사이트를 잡아라](floors/f09_phishing_site_detection.html) | 보안 감사 · 토론 |
| 10F | 10 | [탐사팀 — 이름표 없이 무리 찾기](floors/f10_unsupervised_kmeans_pca.html) | 토의 · 탐사 실험 |
| 11F | 11 | [로봇 훈련장 — 정답 대신 꿀 한 방울](floors/f11_reinforcement_learning.html) | 개발 · 실험 |
| 12F | 12 | [연구 발표회 — 수상한 것을 찾는 세 가지 눈](floors/f12_review_phishing_unsupervised.html) | 연구 발표 · 토의 |
| 13F | 13 | [총정리 세미나 — 이름표를 덮어도 물고기는 무리를 짓는다](floors/f13_supervised_unsupervised_perceptron.html) | 세미나 · 쪽지시험 |
| 14F | 14 | [시간 연구실 — 지난 열두 달이 다음 달을 말해 줄까](floors/f14_lstm_sequence.html) | 개발 · 실험 |
| 15F | 15 | [**기말 점검실** — 경사하강법으로 물고기 무게 맞히기](floors/f15_final_gd_linear_regression.html) | 실험 · 과제 |
| B1 | — | [**지하 실전 연습장**](practice/index.html) — 생선가게 · 부품 공장 · 어장 | 미션 자동 판정 |

실제 강의는 강의계획서와 몇 주가 다릅니다(3주차 인슈어테크 → 7층 중간 과제, 12주차 베이지안 → 피싱·비지도 이어서, 13주차 자연어 → 지도·비지도·퍼셉트론 총정리, 15주차 기말 과제 앱 개발 → 경사하강법 선형회귀 실험). 층마다 첫머리 「강의계획서와의 관계」에 적어 두었습니다.

## 층마다 있는 실험 코너

- **여기서 다룬 데이터** (층 맨 위) — 데이터마다 개요 · 실습할 수 있는 모델 · 모범 코드와 실제 실행 결과 · 분석 결과 · 생성 AI 프롬프트와 확인할 점. 코드는 복사해 Colab에 붙이면 GitHub에서 데이터를 바로 읽습니다.
- **실험실 대시보드** — 층마다 1~2개 (최적화 경로, 다항 회귀, ROC, 차원의 저주, 결정나무, 부스팅, 비용 문턱, PSI, SMOTE, PCA, Q-러닝, 베이즈 갱신, 은닉층, 시계열 창, LSTM 게이트, 앱 점검 레이더).
- **파이썬 실험 노트** — 층마다 2~3개. 모든 코드와 출력은 `build/run_codes.py`로 실제 실행한 값입니다.
- **지식 그래프** — 개념 · 방법 · 모델 · 데이터를 눌러서 연결을 보는 그래프 (건물 안내도에는 층 ↔ 데이터 전체 그래프).
- **더 깊이 — 연결된 연구실** — ahnboat.xyz 연구실.

## 15주차 기말 과제 — 경사하강법 선형회귀

- 데이터: [`data/fish_market_x10.csv`](data/fish_market_x10.csv) (1,590행 × 9열) — ahnboat.xyz 연구실 [Fish Market Data로 쉽게 따라하는 머신러닝](https://adminmrobo.github.io/Fish_Market_Data_Machine_Learning/)의 증강 데이터. 코드에서는 `https://raw.githubusercontent.com/adminmrobo/ml_project_lab/main/data/fish_market_x10.csv`로 바로 불러옵니다.
- 노트북: [`notebooks/w15_final_gd_3d.ipynb`](notebooks/w15_final_gd_3d.ipynb) · [Colab에서 열기](https://colab.research.google.com/github/adminmrobo/ml_project_lab/blob/main/notebooks/w15_final_gd_3d.ipynb)
- 내용: 무게 예측 선형회귀(random_state = 50) → 회귀 방정식 출력 → 계수 5개를 0.01씩 ±0.1까지 일괄 이동하며 RMSE 그래프 → Cost = RMSE 경사하강법, 학습률 5가지 학습 곡선(x축 = 에포크) → 학습률 × 배치 × 에포크 120개 조합을 3차원 좌표에 출력.
- 과제 안내문(MSE 기준, 택1 — 과제 1 알고리즘 / 과제 2 제안서): [`materials/w15_final_gd_assignment.md`](materials/w15_final_gd_assignment.md)
- 과제 2 제안서 예시: [`materials/w15_final_gd_proposal_example.md`](materials/w15_final_gd_proposal_example.md) · 나눠 주는 그림: `materials/w15_figures/` (다시 만들기: `python3 build/w15_figures.py`)
- 시작 코드(데이터 불러오기 · 정리 · 변수 정의 · 분할까지): [`notebooks/w15_final_gd_starter.ipynb`](notebooks/w15_final_gd_starter.ipynb) · [Colab에서 열기](https://colab.research.google.com/github/adminmrobo/ml_project_lab/blob/main/notebooks/w15_final_gd_starter.ipynb)
- 다시 만들기: `python3 build/w15_notebook.py` (노트북) · `python3 build/gd3d_grid.py` (사이트 위젯 결과)

## 금융 공개 데이터

금융 데이터 7종(카드 고객 이탈 · 의료 보험료 · 쇼핑몰 소비액 · 보험 사기 · 기업 부도 · 주가 포트폴리오 · 금융 뉴스 감성)은 GitHub 저장소 [adminmrobo/fintech_data_analysis](https://github.com/adminmrobo/fintech_data_analysis)의 `data/` 파일을 바로 읽습니다.

## 구성

```
index.html                  건물 안내도 (강좌 안내 · 15층 · 연구소 식구 · 공부하는 법 · 실습 도구)
floors/fNN_*.html           층 페이지 (CSS·JS·캐릭터 그림이 한 파일에 들어 있음)
practice/index.html         지하 실전 연습장 (세 장면, 미션 자동 판정)
materials/                  강의 HTML 자료 (텐서 대시보드, 품질검사 실습, Fish 2종 대시보드, 중간 과제 안내, 13주차 강의안)
data/                       실습 데이터 CSV (Fish Market, 공장 부품, 피싱, 항공 승객)
notebooks/                  실습 노트북
assets/img/                 표지(16비트 픽셀아트, 원본은 assets/img/src)와 공유 미리보기
docs/                       표지 그림 지시문 (16비트 픽셀아트)
```

## 참고

- 페이지 속 실험은 브라우저에서 계산하는 교육용 모형입니다. 강의 노트북(Colab) 결과와 소수점이 조금 다를 수 있습니다.
- 강의안 PDF와 이캠퍼스 영상은 수강생 전용이라 올리지 않았습니다.
- Fish Market 데이터: Kaggle 공개 데이터. Website Phishing 데이터: Abdelhamid, N. (2014), UCI Machine Learning Repository, https://doi.org/10.24432/C5B301 (data/website_phishing_uci379.csv).
- 페르소나 검사 보고서: docs/PERSONA_REVIEW.md

## 다시 만들기

`build/` 폴더의 스크립트로 모든 페이지를 다시 만듭니다(Python 3, Pillow, 시스템에 Noto Sans CJK 글꼴 필요).

```
cd build
python3 run_codes.py  # 데이터 코너·실험 노트의 코드를 모두 실행해 출력 저장 (torch · imbalanced-learn 필요, 핀테크 저장소를 ../../fintech_data_analysis에 받아 둘 것)
python3 practice.py   # 층 페이지 15개 + 건물 안내도 + 실전 연습장 + 임시 표지
python3 docs_gen.py   # 표지 그림 지시문
python3 real_models.py    # 층별 실제 모델 결과 (scikit-learn, random_state=42)
python3 real_models_2.py  # 피싱 재현 · 신뢰구간과 보정 t검정 · PSI (imbalanced-learn 필요)
```

층 내용은 `build/content.py`(1~13F)와 `build/extra.py`(14·15F, 대시보드, 연결 연구실), 데이터 코너는 `build/datasets.py`, 실험 노트는 `build/labcode.py`에 있습니다.
