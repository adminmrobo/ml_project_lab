# 15주차 기말 과제 Colab 노트북의 셀 내용 — w15_notebook.py가 notebooks/w15_final_gd_3d.ipynb로 만든다.
CELLS = []
CELLS.append(('md', '''# 15주차 기말 과제 — 경사하강법으로 물고기 무게 예측하기

먼저 **선형회귀 모델**의 방정식을 구해 계수를 일괄로 올리고 내리며 RMSE 변화를 보고, 이어서 같은 모델을 **경사하강법(미니배치, Cost = RMSE)**으로 직접 학습시켜 학습률 5가지의 학습 곡선을 그린 뒤, 학습시키며 **학습률 · 배치 · 에포크**를 바꿔 보고, 그 결과를 **3차원 좌표**에 찍습니다.

- 데이터: ahnboat.xyz 연구실 「Fish Market Data로 쉽게 따라하는 머신러닝」의 증강 데이터 `fish_market_x10.csv` (1,590행)
  - 원자료: Kaggle Fish Market (물고기 7종 159마리) → 종별 평균·분산을 유지하는 정규분포 증강
  - 이 저장소에 함께 올려 두어, 아래 셀이 GitHub에서 바로 불러옵니다 (업로드 필요 없음)
- 맞힐 것: `weight_g` (무게, g)
- 입력: `length1_cm`, `length2_cm`, `length3_cm`, `height_cm`, `width_cm`
- `random_state = 50` (과제 고정값 — 바꾸지 마세요)

## 사용 방법
- 위에서부터 순서대로 실행하세요 (Shift+Enter).
- 그래프의 제목과 축 라벨은 영어입니다 (폰트 깨짐 방지). 설명은 주석에 있습니다.
- 함수(def)와 들여쓰기 없이, 한 줄씩 따라 읽을 수 있게 썼습니다.'''))
CELLS.append(('code', '''# ===== 0. 도구 불러오기 =====
import numpy as np  # 숫자 계산
import pandas as pd  # 표(데이터프레임) 처리
import matplotlib.pyplot as plt  # 그래프
import warnings  # 경고 메시지 다루기
warnings.filterwarnings("ignore")  # 에포크가 짧을 때 나오는 '아직 수렴 안 됨' 경고를 숨김
from sklearn.model_selection import GroupShuffleSplit  # 같은 원본에서 나온 물고기를 한쪽으로만 보내는 분할
from sklearn.preprocessing import StandardScaler  # 표준화 (평균 0, 표준편차 1)
from sklearn.linear_model import LinearRegression  # 정규방정식으로 푸는 선형회귀 (기준선)
from sklearn.neural_network import MLPRegressor  # 은닉층 없는 MLP = 경사하강법으로 학습하는 선형회귀
from sklearn.metrics import root_mean_squared_error, r2_score  # 평가 지표 RMSE, R²
RS = 50  # random_state — 과제 고정값
URL = "https://raw.githubusercontent.com/adminmrobo/ml_project_lab/main/data/fish_market_x10.csv"  # 증강 데이터 주소 (GitHub)'''))
CELLS.append(('code', '''# ===== 1. 데이터 불러오기와 정리 =====
df = pd.read_csv(URL)  # GitHub에서 CSV를 바로 읽기
print("원본 행 수:", len(df))  # 1,590행이 나와야 함
print("무게 0g 행:", (df.weight_g <= 0).sum(), " 완전 중복 행:", df.duplicated().sum())  # 정리할 행 세기
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)  # 무게 0g 행과 완전 중복 행 빼기
print("정리 후 행 수:", len(df))  # 1,554행
df.head()  # 앞 5행 보기 (열 이름은 영어)'''))
CELLS.append(('code', '''# ===== 2. 훈련/시험 분할과 표준화 =====
# 증강된 물고기는 원본과 같은 seed_id를 가짐 → 같은 seed_id가 훈련과 시험에 나뉘면 '쌍둥이'를 보고 시험 보는 누수가 생김
FEATS = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]  # 입력 5개
gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RS)  # seed_id 묶음째 80:20으로 나누는 도구
tr, te = next(gss.split(df, groups=df.seed_id))  # 훈련/시험 행 번호 받기
sc = StandardScaler().fit(df.loc[tr, FEATS])  # 표준화 기준값은 훈련 데이터로만 정함 (시험을 보면 누수)
Xtr, Xte = sc.transform(df.loc[tr, FEATS]), sc.transform(df.loc[te, FEATS])  # 훈련·시험 입력 표준화
ytr, yte = df.loc[tr, "weight_g"].to_numpy(), df.loc[te, "weight_g"].to_numpy()  # 정답(무게, g)
print("훈련", len(tr), "마리 / 시험", len(te), "마리")  # 1,241 / 313
print("훈련·시험에 함께 있는 seed_id 수:", len(set(df.seed_id[tr]) & set(df.seed_id[te])))  # 0이어야 누수 없음'''))
CELLS.append(('code', '''# ===== 3. 기준선 — 정규방정식으로 한 번에 푼 선형회귀 =====
# 경사하강법이 도착해야 할 '정답 계수'에 해당. 이 RMSE보다 크게 나쁘면 아직 덜 배운 것
ols = LinearRegression().fit(Xtr, ytr)  # 정규방정식(최소제곱)으로 계수 구하기
base = root_mean_squared_error(yte, ols.predict(Xte))  # 시험 RMSE (g)
print("기준선 시험 RMSE:", round(base, 1), "g   R²:", round(r2_score(yte, ols.predict(Xte)), 3))  # 약 134.0g, 0.886'''))
CELLS.append(('code', '''# ===== 3-1. 회귀 모델 방정식 출력 (원래 단위 cm의 계수) =====
Xtr_cm, Xte_cm = df.loc[tr, FEATS].to_numpy(), df.loc[te, FEATS].to_numpy()  # 표준화하기 전, 원래 단위(cm)의 입력
lin = LinearRegression().fit(Xtr_cm, ytr)  # 같은 선형회귀를 cm 단위로 다시 학습 (예측값은 3번 셀과 같음)
coef, b0 = lin.coef_, lin.intercept_  # 특성 계수 5개와 절편
print("weight_g = " + " ".join("%+.3f*%s" % (c, f) for c, f in zip(coef, FEATS)) + " %+.3f" % b0)  # 회귀 방정식 한 줄
print("확인 — 시험 RMSE:", round(root_mean_squared_error(yte, lin.predict(Xte_cm)), 1), "g (3번 셀 기준선과 같아야 함)")  # 같은 모델인지 확인
pd.DataFrame({"feature": FEATS, "coef": coef.round(3)})  # 계수 표 (열 이름 영어)'''))
CELLS.append(('code', '''# ===== 3-2. 계수 5개를 일괄로 0.01씩 올리기 (0.00 → 0.10) =====
# 절편은 그대로 두고, 특성 계수 5개에 같은 값 d를 한꺼번에 더한 뒤 RMSE를 다시 잼
STEPS = np.round(np.arange(0, 0.1001, 0.01), 2)  # 0.00, 0.01, …, 0.10 (11단계)
up_tr = [root_mean_squared_error(ytr, Xtr_cm @ (coef + d) + b0) for d in STEPS]  # 계수 + d일 때 훈련 RMSE
up_te = [root_mean_squared_error(yte, Xte_cm @ (coef + d) + b0) for d in STEPS]  # 계수 + d일 때 시험 RMSE
print(pd.DataFrame({"shift": STEPS, "train_rmse": np.round(up_tr, 3), "test_rmse": np.round(up_te, 3)}).to_string(index=False))  # 단계별 표
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.2))  # 왼쪽 훈련, 오른쪽 시험 (눈금을 따로 두어 작은 변화도 보이게)
a1.plot(STEPS, up_tr, "o-", color="tab:blue")  # 훈련 RMSE 변화
a1.set_title("train RMSE")  # 왼쪽 제목
a2.plot(STEPS, up_te, "s-", color="tab:orange")  # 시험 RMSE 변화
a2.set_title("test RMSE")  # 오른쪽 제목
a1.set_xlabel("shift added to every coefficient")  # 왼쪽 x축
a2.set_xlabel("shift added to every coefficient")  # 오른쪽 x축
a1.set_ylabel("RMSE (g)")  # y축
a1.grid(alpha=0.3)  # 옅은 격자
a2.grid(alpha=0.3)  # 옅은 격자
fig.suptitle("All 5 coefficients increased by 0.01 steps (0 to +0.1)")  # 전체 제목
plt.show()  # 그리기'''))
CELLS.append(('code', '''# ===== 3-3. 계수 5개를 일괄로 0.01씩 내리기 (0.00 → −0.10) =====
dn_tr = [root_mean_squared_error(ytr, Xtr_cm @ (coef - d) + b0) for d in STEPS]  # 계수 − d일 때 훈련 RMSE
dn_te = [root_mean_squared_error(yte, Xte_cm @ (coef - d) + b0) for d in STEPS]  # 계수 − d일 때 시험 RMSE
print(pd.DataFrame({"shift": -STEPS + 0.0, "train_rmse": np.round(dn_tr, 3), "test_rmse": np.round(dn_te, 3)}).to_string(index=False))  # 단계별 표
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.2))  # 왼쪽 훈련, 오른쪽 시험 (눈금을 따로 두어 작은 변화도 보이게)
a1.plot(-STEPS, dn_tr, "o-", color="tab:blue")  # 훈련 RMSE 변화
a1.set_title("train RMSE")  # 왼쪽 제목
a2.plot(-STEPS, dn_te, "s-", color="tab:orange")  # 시험 RMSE 변화
a2.set_title("test RMSE")  # 오른쪽 제목
a1.set_xlabel("shift added to every coefficient")  # 왼쪽 x축
a2.set_xlabel("shift added to every coefficient")  # 오른쪽 x축
a1.set_ylabel("RMSE (g)")  # y축
a1.grid(alpha=0.3)  # 옅은 격자
a2.grid(alpha=0.3)  # 옅은 격자
fig.suptitle("All 5 coefficients decreased by 0.01 steps (0 to -0.1)")  # 전체 제목
plt.show()  # 그리기'''))
CELLS.append(('code', '''# ===== 4. 경사하강법 직접 구현 — Cost = RMSE, 학습률(폭) 5가지 =====
# Cost(w) = RMSE = √( 평균((Xw − y)²) )  … 단위가 g이라 "평균적으로 몇 g 빗나가나"로 읽음 (작을수록 좋음)
# 기울기 ∂Cost/∂w = Xᵀ(Xw − y) ÷ (배치 크기 × RMSE)  →  w ← w − 학습률 × 기울기
LRS = np.array([0.1, 1, 5, 20, 100])  # 학습률 = 한 걸음의 폭, 작은 폭에서 큰 폭으로 임의로 5가지 선정
B, E = 32, 100  # 배치 32마리, 에포크 100번
rng = np.random.default_rng(RS)  # 섞는 순서를 random_state 50으로 고정
Xb, Xt = np.c_[np.ones(len(Xtr)), Xtr], np.c_[np.ones(len(Xte)), Xte]  # 맨 앞에 1을 붙여 절편 b도 가중치처럼 다룸
W = np.zeros((Xb.shape[1], len(LRS)))  # 학습률마다 가중치 한 벌씩(6행 × 5열), 모두 0에서 출발 → 다섯 학습률을 한꺼번에 학습
nb = int(np.ceil(len(Xb) / B))  # 한 에포크의 묶음 수 = 업데이트 수 (1,241 ÷ 32 → 39)
batches = [p[s:s + B] for p in [rng.permutation(len(Xb)) for _ in range(E)] for s in range(0, len(Xb), B)]  # 에포크마다 섞고 32마리씩 자른 묶음 목록 (100 × 39 = 3,900개)
cost_tr = [np.sqrt(((Xb @ W - ytr[:, None]) ** 2).mean(0))]  # 에포크 0(학습 전) 훈련 Cost
cost_te = [np.sqrt(((Xt @ W - yte[:, None]) ** 2).mean(0))]  # 에포크 0(학습 전) 시험 Cost
for k, j in enumerate(batches): Er = Xb[j] @ W - ytr[j][:, None]; W = W - LRS * (Xb[j].T @ Er) / (len(j) * np.sqrt((Er ** 2).mean(0))); (cost_tr.append(np.sqrt(((Xb @ W - ytr[:, None]) ** 2).mean(0))), cost_te.append(np.sqrt(((Xt @ W - yte[:, None]) ** 2).mean(0)))) if (k + 1) % nb == 0 else None  # 묶음마다 한 걸음, 에포크가 끝날 때마다 Cost 기록
cost_tr, cost_te = np.array(cost_tr), np.array(cost_te)  # 모양 (101, 5): 에포크 0~100 × 학습률 5가지
floor_tr = root_mean_squared_error(ytr, ols.predict(Xtr))  # 정규방정식의 훈련 RMSE = 훈련 Cost가 내려갈 수 있는 바닥
print("훈련 Cost의 바닥(정규방정식):", round(floor_tr, 1), "g")  # 약 121.2g
pd.DataFrame(cost_tr[[0, 1, 5, 10, 20, 50, 100]].round(1), index=[0, 1, 5, 10, 20, 50, 100], columns=["lr=%g" % l for l in LRS]).rename_axis("epoch")  # 에포크별 훈련 Cost 표'''))
CELLS.append(('code', '''# ===== 4-1. 학습에 따른 Cost(RMSE) 변화 그래프 =====
fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.6), sharey=True)  # 왼쪽 훈련 Cost, 오른쪽 시험 Cost
_ = [a1.plot(range(E + 1), cost_tr[:, i], label="lr=%g" % l) for i, l in enumerate(LRS)]  # 학습률별 훈련 Cost 곡선 5개
_ = [a2.plot(range(E + 1), cost_te[:, i], label="lr=%g" % l) for i, l in enumerate(LRS)]  # 학습률별 시험 Cost 곡선 5개
a1.axhline(floor_tr, color="gray", ls="--", label="normal equation (train) %.1f g" % floor_tr)  # 훈련 Cost의 바닥
a2.axhline(base, color="gray", ls="--", label="normal equation (test) %.1f g" % base)  # 시험 기준선
a1.set_title("train cost (RMSE)")  # 왼쪽 제목
a2.set_title("test cost (RMSE)")  # 오른쪽 제목
a1.set_xlabel("epoch (1 epoch = all 1,241 training fish seen once = 39 updates)")  # x축 = 에포크
a2.set_xlabel("epoch (1 epoch = all 1,241 training fish seen once = 39 updates)")  # x축 = 에포크
a1.set_ylabel("cost = RMSE (g)")  # y축 = Cost
a1.legend()  # 범례
a2.legend()  # 범례
a1.grid(alpha=0.3)  # 옅은 격자
a2.grid(alpha=0.3)  # 옅은 격자
fig.suptitle("Gradient descent with cost = RMSE, five learning rates (batch=32, random_state=50)")  # 전체 제목
plt.show()  # 그리기
print("100에포크 뒤 시험 Cost:", dict(zip(["lr=%g" % l for l in LRS], cost_te[-1].round(1).tolist())))  # 학습률별 최종 시험 RMSE'''))
CELLS.append(('md', '''### 이 그래프의 x축은 무엇인가?
- **x축은 에포크(epoch)** 입니다. 1에포크는 훈련 물고기 **1,241마리를 한 바퀴 모두 본 것**입니다.
- 배치가 32마리이므로 한 에포크 안에서 묶음 39개를 차례로 보고, **가중치를 39번 고칩니다**. 그래서 x = 100은 업데이트 100 × 39 = **3,900번** 뒤입니다.
- x = 0은 학습 전(가중치가 모두 0)이라 모든 물고기를 0g으로 예측하는 상태입니다.
- 즉 x축은 **"학습이 얼마나 진행됐는가"를 데이터를 본 바퀴 수로 잰 눈금**이고, y축은 그때의 Cost(RMSE, g)입니다. RMSE는 오차이므로 **낮을수록 정확한 모델**입니다.
- 참고: 업데이트 한 번마다 점을 찍으면 x축은 "반복(iteration) 횟수"가 되고, 배치 크기가 달라지면 같은 에포크라도 반복 횟수가 달라집니다.'''))
CELLS.append(('code', '''# ===== 5. scikit-learn으로 — 학습률 · 배치 · 에포크를 손잡이로 =====
# 주의: scikit-learn의 Cost는 RMSE가 아니라 (1/2) × 평균(오차²)라서, 같은 학습률이라도 한 걸음의 폭이 4번 셀과 다름
# MLPRegressor에서 은닉층 없음 + 항등 활성화 = 선형회귀 ŷ = Xw + b, solver="sgd" = 미니배치 경사하강법
# learning_rate_init = 학습률, batch_size = 배치, max_iter = 에포크 수
one = MLPRegressor(hidden_layer_sizes=(), activation="identity", solver="sgd", learning_rate_init=0.01, batch_size=32, max_iter=20, momentum=0, alpha=0, tol=0, n_iter_no_change=10**9, random_state=RS).fit(Xtr, ytr)  # 모멘텀·규제 없이 순수 경사하강법
print("scikit-learn 시험 RMSE:", round(root_mean_squared_error(yte, one.predict(Xte)), 1), "g")  # 학습률 0.01·배치 32·20에포크의 결과'''))
CELLS.append(('code', '''# ===== 6. 학습률 × 배치 × 에포크 격자 실험 (5 × 4 × 6 = 120번 학습) =====
LRS = [0.0001, 0.001, 0.01, 0.1, 0.5]  # 학습률 후보
BATCHES = [8, 32, 128, 512]  # 배치 크기 후보
EPOCHS = [1, 5, 10, 20, 50, 100]  # 에포크 후보
grid = [(lr, b, ep) for lr in LRS for b in BATCHES for ep in EPOCHS]  # 120개 조합
fits = [MLPRegressor(hidden_layer_sizes=(), activation="identity", solver="sgd", learning_rate_init=lr, batch_size=b, max_iter=ep, momentum=0, alpha=0, tol=0, n_iter_no_change=10**9, random_state=RS).fit(Xtr, ytr) for lr, b, ep in grid]  # 조합마다 학습 (1분 안팎)
res = pd.DataFrame(grid, columns=["lr", "batch", "epoch"])  # 결과 표 만들기 (열 이름 영어)
res["test_rmse"] = [root_mean_squared_error(yte, np.nan_to_num(m.predict(Xte), nan=1e12, posinf=1e12, neginf=-1e12)) for m in fits]  # 시험 RMSE (발산해 무한대가 나오면 아주 큰 값으로)
res["diverged"] = res.test_rmse > 1000  # 1,000g 넘게 빗나가면 '발산'으로 표시
print("발산한 조합:", res.diverged.sum(), "개")  # 학습률 0.5에서 발산
res.assign(test_rmse=res.test_rmse.where(~res.diverged)).pivot_table(index=["lr", "batch"], columns="epoch", values="test_rmse", dropna=False).round(1)  # 학습률·배치(행) × 에포크(열) 표 (발산은 NaN)'''))
CELLS.append(('code', '''# ===== 7. 3차원 좌표에 출력 =====
# x축 = log10(학습률), y축 = log2(배치), z축 = 에포크, 점 색 = 시험 RMSE (노랑일수록 좋음), × = 발산
ok, bad = res[~res.diverged], res[res.diverged]  # 수렴/발산 나누기
best = ok.loc[ok.test_rmse.idxmin()]  # 시험 RMSE가 가장 작은 조합
fig = plt.figure(figsize=(10, 8))  # 그림 크기
ax = fig.add_subplot(projection="3d")  # 3차원 좌표축
p = ax.scatter(np.log10(ok.lr), np.log2(ok.batch), ok.epoch, c=ok.test_rmse.clip(upper=600), cmap="viridis_r", s=60, depthshade=False)  # 수렴한 점 (600g 이상은 같은 색)
ax.scatter(np.log10(bad.lr), np.log2(bad.batch), bad.epoch, marker="x", color="red", s=60, label="diverged (RMSE > 1000 g)")  # 발산한 점
ax.scatter([np.log10(best.lr)], [np.log2(best.batch)], [best.epoch], s=300, facecolors="none", edgecolors="black", linewidths=2, label="best: lr=%g, batch=%d, epoch=%d, RMSE=%.1f g" % (best.lr, best.batch, best.epoch, best.test_rmse))  # 최적점 동그라미
ax.set_xlabel("log10(learning rate)")  # x축 이름
ax.set_ylabel("log2(batch size)")  # y축 이름
ax.set_zlabel("epochs")  # z축 이름
ax.set_title("Linear regression by mini-batch gradient descent (random_state=50)")  # 제목
fig.colorbar(p, shrink=0.6, label="test RMSE (g)")  # 색 막대
ax.legend(loc="upper left")  # 범례
plt.show()  # 그리기 (마우스로 돌려 보려면 %matplotlib widget 등 사용)
print("기준선(정규방정식)", round(base, 1), "g  vs  격자 최적", round(best.test_rmse, 1), "g")  # 경사하강법이 기준선에 얼마나 다가갔나'''))
CELLS.append(('md', '''## 제출할 것 (해석 문항)
1. **회귀 방정식** — 3-1의 방정식을 적고, 길이 계수 세 개의 부호가 서로 다른 이유를 생각해 보세요. (힌트: 세 길이는 거의 같은 정보)
2. **계수 일괄 이동** — 3-2·3-3 그래프에서 훈련 RMSE와 시험 RMSE는 각각 어떻게 변했나요? 둘의 방향이 다르다면 왜 그럴까요? (힌트: 정규방정식은 '훈련' 오차가 가장 작은 계수)
3. **Cost = RMSE 학습 곡선** — 4-1 그래프에서 학습률 0.1 · 1 · 5 · 20 · 100은 각각 어떻게 내려갔나요? 가장 큰 폭(100)이 바닥에 닿지 못하고 튀는 이유는? 그리고 **x축이 무엇인지** 기술하세요.
4. **학습률 (scikit-learn 격자)** — 0.0001, 0.01, 0.5에서 각각 무슨 일이 일어났나요? (느림 · 알맞음 · 발산) 4번 셀(Cost = RMSE)에서는 큰 학습률이 '튀기만' 하고, 여기서는 '발산'하는 차이는 왜 생길까요?
5. **배치** — 같은 학습률·에포크에서 배치가 커지면 왜 결과가 나빠지나요? (힌트: 4번 셀 설명의 '한 에포크 = 업데이트 39번' — 배치 512면 몇 번?)
6. **에포크** — 에포크를 늘리면 RMSE가 계속 줄어드나요? 어디서 멈추고, 그 값은 기준선(정규방정식)과 몇 g 차이인가요?
7. **3차원 좌표** — 그림에서 "좋은 영역"은 어디에 모여 있나요? 학습률과 배치를 함께 바꾸면 어떻게 이동하나요?
8. **random_state = 50** — 이 값을 고정한 이유는 무엇이고, 최적 조합을 고를 때 이 값을 바꿔 가며 가장 좋은 번호를 고르면 왜 안 되나요?

※ 제출 형식과 채점 기준은 강의 공지를 따릅니다.'''))
