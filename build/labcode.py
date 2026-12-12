# -*- coding: utf-8 -*-
# 층별 「파이썬 실험 노트」 — 모든 코드는 run_codes.py로 실제 실행해 출력을 페이지에 싣는다.
LAB = {}

LAB[1] = [
 ('실험 1 · 학습률 세 개로 같은 그릇 내려가기', '손실 L = w², 출발 w = 3. 강의안 예제를 그대로 계산합니다.', '''w0 = 3.0
for lr in [0.05, 0.3, 1.05]:
    w, path = w0, []
    for step in range(10):
        w = w - lr * 2 * w           # 기울기 dL/dw = 2w
        path.append(round(w, 3))
    print(f"학습률 {lr:<5} → {path[:4]} ... 10걸음 뒤 {path[-1]}")'''),
 ('실험 2 · 측정표를 텐서로 보기', '물고기 측정표의 축 개수(계급)와 모양을 확인합니다.', '''import numpy as np, pandas as pd
df = pd.read_csv("RAWfish_market_full.csv")
one = df.loc[0, ["length2_cm", "height_cm", "width_cm"]].to_numpy()
table = df[["length2_cm", "height_cm", "width_cm"]].to_numpy()
by_species = np.stack([table[df.species == s][:6] for s in ["Bream", "Perch", "Smelt"]])
for name, t in [("한 마리(1계)", one), ("측정표(2계)", table), ("종별 6마리 묶음(3계)", by_species)]:
    print(f"{name:14s} 축 {t.ndim}개, 모양 {t.shape}")'''),
 ('실험 3 · 모멘텀과 Adam을 직접 구현해 좁은 골짜기 내려가기', '한 축은 가파르고 한 축은 완만한 손실 L = 0.06x² + 1.6y² (1층 대시보드와 같은 지형).', '''import numpy as np
grad = lambda p: np.array([0.12 * p[0], 3.2 * p[1]])
loss = lambda p: 0.06 * p[0]**2 + 1.6 * p[1]**2
def run(kind, lr=0.06, steps=150):
    p, v, m, s = np.array([-2.5, 1.35]), np.zeros(2), np.zeros(2), np.zeros(2)
    for t in range(1, steps + 1):
        g = grad(p)
        if kind == "SGD": p = p - lr * g
        elif kind == "모멘텀": v = 0.9 * v - lr * g; p = p + v
        else:
            m = 0.9 * m + 0.1 * g; s = 0.999 * s + 0.001 * g * g
            p = p - lr * 3 * (m / (1 - 0.9**t)) / (np.sqrt(s / (1 - 0.999**t)) + 1e-8)
    return loss(p)
for k in ["SGD", "모멘텀", "Adam"]:
    print(f"{k:4s} 150걸음 뒤 손실 {run(k):.5f}")'''),
]

LAB[2] = [
 ('실험 1 · 같은 새 생선, 이웃 수 K에 따라 바뀌는 판정', '도미·농어 91마리, 표준화한 (길이, 무게). 1단계 대시보드와 같은 계산입니다.', '''import numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
df = pd.read_csv("RAWfish_market_full.csv")
bp = df[df.species.isin(["Bream", "Perch"])]
X, y = bp[["length2_cm", "weight_g"]].to_numpy(), bp.species.to_numpy()
sc = StandardScaler().fit(X)
for k in [1, 3, 5, 9]:
    m = KNeighborsClassifier(k).fit(sc.transform(X), y)
    print(f"K={k}: 새 생선(26.5cm, 330g) → {m.predict(sc.transform([[26.5, 330]]))[0]}")'''),
 ('실험 2 · 직선 vs 곡선 축 — 농어 무게 회귀', '훈련 42 / 시험 14. 길이² 축 하나를 더했을 때.', '''import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
df = pd.read_csv("RAWfish_market_full.csv")
p = df[df.species == "Perch"]
L, W = p[["length2_cm"]].to_numpy(), p["weight_g"].to_numpy()
Ltr, Lte, Wtr, Wte = train_test_split(L, W, random_state=42)
lin = LinearRegression().fit(Ltr, Wtr)
poly = LinearRegression().fit(np.c_[Ltr**2, Ltr], Wtr)
print("직선 R²", round(lin.score(Lte, Wte), 3), " 15cm 예측", round(lin.predict([[15]])[0]), "g")
print("곡선 R²", round(poly.score(np.c_[Lte**2, Lte], Wte), 3), " 15cm 예측", round(poly.predict([[225, 15]])[0]), "g")'''),
 ('실험 3 · SVC 마진 — C를 바꾸면 서포트 벡터 수가 바뀐다', '두께·지름 + 이탈도 세 축의 부품 데이터.', '''import numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = df.label
T, TOL = np.array([5, 20, 12, 45.]), np.array([.15, .6, .4, 1.5])
dev = np.sqrt((((X - T) / TOL) ** 2).sum(1))
Z = StandardScaler().fit_transform(np.c_[X[:, :2], dev])
for C in [0.01, 0.1, 1, 100]:
    m = SVC(kernel="linear", C=C).fit(Z, y)
    print(f"C={C:<5} 서포트 벡터 {m.n_support_.sum():2d}개, 훈련 정확도 {m.score(Z, y):.3f}")'''),
]

LAB[3] = [
 ('실험 1 · 문턱을 움직이며 정밀도·재현율 표 만들기', '부품 90개, 점수 = 이탈도.', '''import numpy as np, pandas as pd
from sklearn.metrics import precision_score, recall_score, f1_score, roc_auc_score
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = (df.label == "NG").astype(int)
dev = np.sqrt((((X - [5, 20, 12, 45.]) / [.15, .6, .4, 1.5]) ** 2).sum(1))
for t in [0.8, 1.5, 2.5, 3.5]:
    p = (dev > t).astype(int)
    print(f"문턱 {t}: 정밀도 {precision_score(y, p):.3f} 재현율 {recall_score(y, p):.3f} F1 {f1_score(y, p):.3f}")
print("AUC (이탈도를 점수로):", roc_auc_score(y, dev))'''),
 ('실험 2 · 차수를 올리면 생기는 과적합과 규제', '농어 길이·높이·폭, 훈련 42 / 시험 14.', '''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
df = pd.read_csv("RAWfish_market_full.csv"); p = df[df.species == "Perch"]
X, y = p[["length2_cm", "height_cm", "width_cm"]], p["weight_g"]
Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=42)
for name, reg in [("규제 없음", LinearRegression()), ("릿지 α=0.1", Ridge(alpha=0.1)), ("라쏘 α=10", Lasso(alpha=10, max_iter=100000))]:
    m = make_pipeline(PolynomialFeatures(5, include_bias=False), StandardScaler(), reg).fit(Xtr, ytr)
    print(f"{name:9s} 훈련 R² {m.score(Xtr, ytr):.3f}  시험 R² {m.score(Xte, yte):.3f}")'''),
 ('실험 3 · MAE와 RMSE가 갈리는 순간', '같은 평균 오차, 다른 큰 실수.', '''import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error
y = np.full(10, 100.0)
a = y + 10                                # 모두 10씩 틀림
b = y.copy(); b[0] += 100                 # 한 개만 100 틀림
for name, p in [("고르게 틀림", a), ("한 번 크게", b)]:
    print(f"{name}: MAE {mean_absolute_error(y, p):.1f}, RMSE {np.sqrt(mean_squared_error(y, p)):.1f}")'''),
]

LAB[4] = [
 ('실험 1 · 나눌 때마다 바뀌는 점수 — 한 번 나누기 vs 5겹', '같은 KNN을 분할 씨앗만 바꿔 20번 평가합니다.', '''import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm"]].to_numpy(); y = df.label
knn = make_pipeline(StandardScaler(), KNeighborsClassifier(5))
once = [knn.fit(*s[::2]).score(*s[1::2]) for s in (train_test_split(X, y, test_size=0.2, stratify=y, random_state=r) for r in range(20))]
cvs = [cross_val_score(knn, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=r)).mean() for r in range(20)]
print(f"한 번 나누기 20회: {min(once):.2f} ~ {max(once):.2f} (흔들림 {np.std(once):.3f})")
print(f"5겹 평균 20회   : {min(cvs):.2f} ~ {max(cvs):.2f} (흔들림 {np.std(cvs):.3f})")'''),
 ('실험 2 · 차원의 저주 — 축이 늘면 가까운 점과 먼 점의 차이가 사라진다', '무작위 점 500개에서 가장 가까운 거리 ÷ 가장 먼 거리.', '''import numpy as np
rng = np.random.default_rng(42)
for d in [2, 10, 100, 1000]:
    P = rng.random((500, d)); q = rng.random(d)
    dist = np.sqrt(((P - q) ** 2).sum(1))
    print(f"{d:4d}차원: 가장 가까움 ÷ 가장 멂 = {dist.min() / dist.max():.3f}")'''),
 ('실험 3 · 격자 탐색은 교차검증 안에서', '설정 고르기와 성능 재기를 나눕니다(중첩 교차검증).', '''import pandas as pd
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
df = pd.read_csv("RAWfish_market_full.csv")
X, y = df[["weight_g", "length2_cm", "height_cm", "width_cm"]], df.species
inner, outer = StratifiedKFold(3, shuffle=True, random_state=0), StratifiedKFold(5, shuffle=True, random_state=42)
gs = GridSearchCV(make_pipeline(StandardScaler(), KNeighborsClassifier()), {"kneighborsclassifier__n_neighbors": [1, 3, 5, 7, 9]}, cv=inner)
gs.fit(X, y)
print("고르는 데 쓴 점수(낙관적):", round(gs.best_score_, 3), gs.best_params_)
print("중첩 교차검증 점수(정직):  ", round(cross_val_score(gs, X, y, cv=outer).mean(), 3))'''),
]

LAB[5] = [
 ('실험 1 · 로지스틱의 계수를 오즈비로 읽기', '부품 이탈도 하나로 불량 확률을 냅니다.', '''import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = (df.label == "NG").astype(int)
dev = np.sqrt((((X - [5, 20, 12, 45.]) / [.15, .6, .4, 1.5]) ** 2).sum(1)).reshape(-1, 1)
m = LogisticRegression(C=1e6, max_iter=10000).fit(dev, y)
w, b = m.coef_[0][0], m.intercept_[0]
print(f"w = {w:.2f}, b = {b:.2f}, 확률 0.5 경계 = {-b / w:.2f}")
print(f"이탈도 0.1 증가 → 불량 오즈 {np.exp(w * 0.1):.1f}배")
for d in [1.0, 1.5, 2.0]: print(f"이탈도 {d}: 불량 확률 {m.predict_proba([[d]])[0, 1]:.3f}")'''),
 ('실험 2 · 나무의 질문을 글로 꺼내기', '원자료 4개만 준 나무 vs 이탈도를 준 나무.', '''import numpy as np, pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = df.label
dev = np.sqrt((((X - [5, 20, 12, 45.]) / [.15, .6, .4, 1.5]) ** 2).sum(1))
print(export_text(DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y), feature_names=["두께", "지름", "높이", "무게"]))
print(export_text(DecisionTreeClassifier(max_depth=1, random_state=42).fit(dev.reshape(-1, 1), y), feature_names=["이탈도"]))'''),
 ('실험 3 · 지니와 엔트로피를 손으로', '정상 54 · 불량 36인 무리.', '''import numpy as np
p = np.array([54, 36]) / 90
print("지니    :", round(1 - (p ** 2).sum(), 4))
print("엔트로피:", round(-(p * np.log2(p)).sum(), 4), "비트")'''),
]

LAB[6] = [
 ('실험 1 · 다수결 정확도 계산과 시뮬레이션', '독립인 70% 모델 n개.', '''import numpy as np
from math import comb
rng = np.random.default_rng(42)
for n in [1, 3, 5, 7]:
    exact = sum(comb(n, k) * 0.7**k * 0.3**(n - k) for k in range(n // 2 + 1, n + 1))
    sim = (rng.random((20000, n)) < 0.7).sum(1) > n / 2
    print(f"모델 {n}개: 계산 {exact:.3f}, 시뮬레이션 {sim.mean():.3f}")'''),
 ('실험 2 · 나무 수를 늘리면 — 배깅의 흔들림 줄이기', '7종 생선, 5겹 교차검증.', '''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.ensemble import RandomForestClassifier
df = pd.read_csv("RAWfish_market_full.csv")
X, y = df[["weight_g", "length2_cm", "length3_cm", "height_cm", "width_cm"]], df.species
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for n in [1, 10, 50, 200]:
    s = cross_val_score(RandomForestClassifier(n, random_state=42), X, y, cv=cv)
    print(f"나무 {n:3d}그루: {s.mean():.3f} ± {s.std():.3f}")'''),
 ('실험 3 · 부스팅은 남은 오차를 한 단계씩 메운다', '1차원 곡선 y = sin(x)를 깊이 1 나무로.', '''import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
rng = np.random.default_rng(0)
x = np.sort(rng.uniform(0, 6, 80)).reshape(-1, 1); y = np.sin(x).ravel() + rng.normal(0, 0.1, 80)
m = GradientBoostingRegressor(n_estimators=200, max_depth=1, learning_rate=0.1, random_state=0).fit(x, y)
for k, pred in enumerate(m.staged_predict(x), 1):
    if k in (1, 10, 50, 200): print(f"나무 {k:3d}개: 훈련 RMSE {np.sqrt(((pred - y) ** 2).mean()):.3f}")'''),
]

LAB[7] = [
 ('실험 1 · 과제 데이터 사실부터 세기 (모델 점수는 과제라 생략)', '원본 파일을 직접 엽니다. 인터넷 연결이 필요합니다.', '''import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/fintech-data/Revolution/main/data/travel%20insurance.csv")
print(df.shape, "청구 비율", round((df.Claim == "Yes").mean() * 100, 2), "%")
print("Gender 결측", round(df.Gender.isna().mean() * 100, 2), "%")
print(pd.crosstab(df.Gender.isna(), df.Claim, normalize="index").round(4))'''),
 ('실험 2 · class_weight="balanced"의 실제 값', 'scikit-learn이 쓰는 식으로 직접 계산합니다.', '''import numpy as np
from sklearn.utils.class_weight import compute_class_weight
y = np.array(["No"] * 62399 + ["Yes"] * 927)
w = compute_class_weight("balanced", classes=np.array(["No", "Yes"]), y=y)
print(dict(zip(["No", "Yes"], w.round(3))), "비율", round(w[1] / w[0], 1), "배")'''),
 ('실험 3 · 비용으로 정하는 문턱', '놓침이 헛경보보다 몇 배 비싼지에 따라.', '''for ratio in [1, 4, 9, 19, 67]:
    print(f"놓침 비용 = 헛경보 × {ratio:2d} → 청구로 판정할 확률 문턱 {1 / (1 + ratio):.3f}")'''),
]

LAB[8] = [
 ('실험 1 · 배포 묶음을 JSON으로 내보내기', '표준화 기준값·계수·문턱을 함께 저장해 브라우저에서 같은 계산을 합니다.', '''import json, numpy as np, pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = (df.label == "NG").astype(int)
sc = StandardScaler().fit(X); m = LogisticRegression().fit(sc.transform(X), y)
bundle = {"version": "parts-lr-1", "mean": sc.mean_.round(4).tolist(), "scale": sc.scale_.round(4).tolist(),
          "coef": m.coef_[0].round(4).tolist(), "intercept": round(float(m.intercept_[0]), 4), "threshold": 0.5}
print(json.dumps(bundle, ensure_ascii=False))
x = np.array([5.373, 20.08, 12.75, 45.7])                  # 부품 P010
z = (x - np.array(bundle["mean"])) / np.array(bundle["scale"])
p = 1 / (1 + np.exp(-(z @ np.array(bundle["coef"]) + bundle["intercept"])))
print("브라우저와 같은 식으로 계산한 불량 확률:", round(float(p), 4), " 모델:", round(m.predict_proba(sc.transform([x]))[0, 1], 4))'''),
 ('실험 2 · PSI로 입력 분포 감시하기', '원본 158마리 vs 증강 1,422마리.', '''import numpy as np, pandas as pd
def psi(ref, new, bins=10):
    q = np.quantile(ref, np.linspace(0, 1, bins + 1)); q[0], q[-1] = -np.inf, np.inf
    a = np.histogram(ref, q)[0] / len(ref); b = np.histogram(new, q)[0] / len(new)
    a, b = np.clip(a, 1e-4, None), np.clip(b, 1e-4, None)
    return ((b - a) * np.log(b / a)).sum()
df = pd.read_csv("RAWfish_market_10x.csv")
o, a = df[df.source == "original"], df[df.source == "augmented"]
for c in ["Weight", "Length", "Height", "Width"]:
    v = psi(o[c], a[c]); print(f"{c:7s} PSI {v:.3f} → {'안정' if v < 0.1 else '주의' if v < 0.25 else '큰 변화'}")'''),
]

LAB[9] = [
 ('실험 1 · SMOTE가 만드는 “있을 수 없는 값”', '값이 −1·0·1뿐인 단서에 SMOTE를 쓰면?', '''import pandas as pd
from imblearn.over_sampling import SMOTE
df = pd.read_csv("RAWwebsite_phishing_uci379.csv")
X, y = df.drop(columns="Result").astype(float), df["Result"]   # 실수로 바꾸면 숨어 있던 소수점이 드러난다
Xs, ys = SMOTE(random_state=42).fit_resample(X, y)
new = Xs.iloc[len(X):]
odd = (~new.isin([-1, 0, 1])).any(axis=1).mean()
print("합성 행", len(new), "개 중 −1·0·1이 아닌 값을 가진 비율:", round(odd, 3))
print(new.head(3).round(2).to_string())'''),
 ('실험 2 · 누수 있는 순서와 올바른 순서', '같은 GradientBoosting.', '''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from imblearn.over_sampling import SMOTE
df = pd.read_csv("RAWwebsite_phishing_uci379.csv"); X, y = df.drop(columns="Result"), df["Result"]
Xs, ys = SMOTE(random_state=42).fit_resample(X, y)
a = train_test_split(Xs, ys, test_size=0.2, stratify=ys, random_state=42)
bad = GradientBoostingClassifier(random_state=42).fit(a[0], a[2]).score(a[1], a[3])
b = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
Xtr, ytr = SMOTE(random_state=42).fit_resample(b[0], b[2])
good = GradientBoostingClassifier(random_state=42).fit(Xtr, ytr).score(b[1], b[3])
print(f"SMOTE → 나누기: {bad:.4f} (평가 {len(a[3])}행)\\n나누기 → SMOTE: {good:.4f} (평가 {len(b[3])}행)")'''),
 ('실험 3 · 설명서와 데이터의 부호 확인', 'SSLfinal_State 값별 정답 비율.', '''import pandas as pd
df = pd.read_csv("RAWwebsite_phishing_uci379.csv")
print(pd.crosstab(df.SSLfinal_State, df.Result, normalize="index").round(3))'''),
]

LAB[10] = [
 ('실험 1 · K-평균을 손으로 두 바퀴', '점 6개, 중심 2개.', '''import numpy as np
P = np.array([[1, 1], [1.5, 2], [3, 4], [5, 7], [3.5, 5], [4.5, 5]], float)
C = P[[0, 3]].copy()
for it in range(2):
    a = np.argmin(((P[:, None] - C[None]) ** 2).sum(2), 1)
    C = np.array([P[a == j].mean(0) for j in range(2)])
    print(f"{it + 1}바퀴: 배정 {a.tolist()}, 중심 {C.round(2).tolist()}")'''),
 ('실험 2 · 엘보와 실루엣, 그리고 실제 어종과의 일치(ARI)', '여섯 측정값 표준화.', '''import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score
df = pd.read_csv("RAWfish_market_full.csv")
Z = StandardScaler().fit_transform(df.drop(columns="species"))
for k in range(2, 8):
    km = KMeans(k, n_init=10, random_state=42).fit(Z)
    print(f"k={k}: SSE {km.inertia_:6.1f}  실루엣 {silhouette_score(Z, km.labels_):.3f}  ARI {adjusted_rand_score(df.species, km.labels_):.3f}")'''),
 ('실험 3 · PCA 적재값 읽기', '주성분이 어떤 축의 가중합인지.', '''import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
df = pd.read_csv("RAWfish_market_full.csv"); cols = df.columns[1:]
pca = PCA(2).fit(StandardScaler().fit_transform(df[cols]))
print("설명 비율:", pca.explained_variance_ratio_.round(3))
print(pd.DataFrame(pca.components_.round(2), columns=cols, index=["PC1", "PC2"]).to_string())'''),
]

LAB[11] = [
 ('실험 1 · 4×4 격자 Q-러닝', '출발 (0,0), 꿀 (3,3) +1, 거미줄 (1,1)·(2,3) −1, 한 걸음 −0.01.', '''import numpy as np
rng = np.random.default_rng(42)
N, GOAL, WEB = 4, (3, 3), {(1, 1), (2, 3)}
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]; ARROW = "↑↓←→"
Q = np.zeros((N, N, 4))
def step(s, a):
    r, c = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    s2 = (min(max(r, 0), N - 1), min(max(c, 0), N - 1))
    if s2 == GOAL: return s2, 1.0, True
    if s2 in WEB: return s2, -1.0, True
    return s2, -0.01, False
for ep in range(2000):
    s, done = (0, 0), False
    while not done:
        a = rng.integers(4) if rng.random() < 0.2 else int(np.argmax(Q[s]))
        s2, r, done = step(s, a)
        target = r if done else r + 0.9 * Q[s2].max()
        Q[s][a] += 0.1 * (target - Q[s][a]); s = s2
for r in range(N):
    print(" ".join("★" if (r, c) == GOAL else "✕" if (r, c) in WEB else ARROW[int(np.argmax(Q[r, c]))] for c in range(N)))'''),
 ('실험 2 · 모험 확률 ε에 따른 평균 꿀 (500번 반복)', '데이터 카드의 모범 코드를 반복 횟수만 늘려 실행합니다.', '''import numpy as np
P = np.array([0.30, 0.50, 0.40, 0.75])
def run(eps, q0, rng, T=300):
    Q, Nn, tot = np.full(4, q0), np.zeros(4), 0
    for t in range(T):
        a = rng.integers(4) if rng.random() < eps else int(np.argmax(Q))
        r = float(rng.random() < P[a]); tot += r; Nn[a] += 1; Q[a] += (r - Q[a]) / Nn[a]
    return tot
rng = np.random.default_rng(0)
for q0, name in [(0.0, "기대 0"), (1.0, "낙관")]:
    print(name, {e: round(np.mean([run(e, q0, rng) for _ in range(500)]), 1) for e in [0.0, 0.1, 0.3]})'''),
]

LAB[12] = [
 ('실험 1 · 베이즈 갱신 — 청구율을 믿음으로 고쳐 가기', '사전 믿음 Beta(1, 1)에서 100건 중 3건 청구를 본 뒤.', '''from scipy import stats
prior_a, prior_b = 1, 1
for n, k in [(10, 0), (100, 3), (1000, 15)]:
    post = stats.beta(prior_a + k, prior_b + n - k)
    lo, hi = post.ppf([0.025, 0.975])
    print(f"{n:5d}건 중 {k:2d}건 청구 → 사후 평균 {post.mean():.4f}, 95% 구간 {lo:.4f} ~ {hi:.4f}")'''),
 ('실험 2 · Isolation Forest로 부품 이상 후보 찾기', '정답을 보지 않고 찾은 후보가 실제 불량과 얼마나 겹치나.', '''import pandas as pd
from sklearn.ensemble import IsolationForest
df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]]
flag = IsolationForest(contamination=0.4, random_state=42).fit_predict(X) == -1
print(pd.crosstab(flag, df.label, rownames=["이상 후보"], colnames=["실제"]))'''),
 ('실험 3 · Z점수와 IQR이 다른 답을 내는 변수', 'IP 주소 접속(값 0·1).', '''import pandas as pd
df = pd.read_csv("RAWwebsite_phishing_uci379.csv"); x = (df.having_IP_Address == 1).astype(int)
q1, q3 = x.quantile([.25, .75]); iqr = q3 - q1
print("IQR 규칙 이상치:", ((x < q1 - 1.5 * iqr) | (x > q3 + 1.5 * iqr)).sum())
z = (x - x.mean()) / x.std(ddof=0)
print("Z > 3 이상치:", (z.abs() > 3).sum(), " 값 1의 Z:", round(z.max(), 2))'''),
]

LAB[13] = [
 ('실험 1 · 퍼셉트론 학습 규칙을 직접 구현', '쉬운 짝(도미 vs 빙어)과 어려운 짝(농어 vs 로치).', '''import numpy as np, pandas as pd
df = pd.read_csv("RAWfish_market_full.csv")
def perceptron(a, b, epochs=20):
    d = df[df.species.isin([a, b])]
    X = d[["length2_cm", "weight_g"]].to_numpy(); X = (X - X.mean(0)) / X.std(0)
    y = np.where(d.species == a, 1, -1); w, bias = np.zeros(2), 0.0
    for _ in range(epochs):
        for xi, yi in zip(X, y):
            if yi * (xi @ w + bias) <= 0: w += 0.1 * yi * xi; bias += 0.1 * yi
    return ((np.sign(X @ w + bias) == y).mean(), max((y == 1).mean(), (y == -1).mean()))
for a, b in [("Bream", "Smelt"), ("Perch", "Roach")]:
    acc, base = perceptron(a, b); print(f"{a} vs {b}: 훈련 정확도 {acc:.3f} (많은 쪽 찍기 {base:.3f})")'''),
 ('실험 2 · XOR — 직선 하나로는 안 되고, 층을 쌓으면 된다', '점 네 개.', '''import numpy as np
from sklearn.linear_model import Perceptron
from sklearn.neural_network import MLPClassifier
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]); y = np.array([0, 1, 1, 0])
print("퍼셉트론:", Perceptron(max_iter=1000, random_state=0).fit(X, y).score(X, y))
mlp = MLPClassifier((4,), activation="tanh", solver="lbfgs", max_iter=2000, random_state=1).fit(X, y)
print("은닉층 4개 신경망:", mlp.score(X, y), mlp.predict(X))'''),
 ("실험 3 · 축을 더하면 층이 산다 — 농어 vs 로치", "5겹 교차검증. 본문 표(0.842)와 학습 횟수 설정이 달라 값이 조금 다릅니다 — 신경망 점수는 설정에 따라 흔들린다는 예이기도 합니다.", '''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
df = pd.read_csv("RAWfish_market_full.csv"); d = df[df.species.isin(["Perch", "Roach"])].copy()
d["ratio"] = d.height_cm / d.length2_cm
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for cols in [["length2_cm", "weight_g"], ["length2_cm", "weight_g", "ratio"]]:
    m = make_pipeline(StandardScaler(), MLPClassifier((16,), max_iter=3000, random_state=42))
    print(cols, round(cross_val_score(m, d[cols], d.species, cv=cv).mean(), 3))'''),
]

LAB[14] = [
 ('실험 1 · 기준선부터 — 나이브, 계절 나이브, 창 선형 회귀', '마지막 24개월이 시험. 복잡한 모델은 이 기준선을 넘어야 의미가 있습니다.', '''import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression
s = pd.read_csv("RAWairline_passengers.csv")["Passengers"].to_numpy(float)
test = s[-24:]
rmse = lambda p: np.sqrt(((p - test) ** 2).mean())
print("나이브(지난달 그대로)      ", round(rmse(s[-25:-1]), 1))
print("계절 나이브(12개월 전 그대로)", round(rmse(s[-36:-12]), 1))
L = 12; X = np.array([s[i:i + L] for i in range(len(s) - L)]); y = s[L:]
lr = LinearRegression().fit(X[:-24], y[:-24])
print("창 12개월 선형 회귀        ", round(rmse(lr.predict(X[-24:])), 1))'''),
 ('실험 2 · LSTM과 GRU (PyTorch)', '같은 창 12개월, 같은 학습 구간 정규화, 은닉 32, 300 에포크.', '''import numpy as np, pandas as pd, torch, torch.nn as nn
s = pd.read_csv("RAWairline_passengers.csv")["Passengers"].to_numpy("float32")
L = 12; lo, hi = s[:-24].min(), s[:-24].max(); z = (s - lo) / (hi - lo)
X = np.stack([z[i:i + L] for i in range(len(z) - L)])[..., None]; y = z[L:]; ntr = len(y) - 24
class Net(nn.Module):
    def __init__(s, cell): super().__init__(); s.rnn = cell(1, 32, batch_first=True); s.out = nn.Linear(32, 1)
    def forward(s, x): h, _ = s.rnn(x); return s.out(h[:, -1]).squeeze(-1)
for name, cell in [("LSTM", nn.LSTM), ("GRU", nn.GRU)]:
    torch.manual_seed(42); net = Net(cell); opt = torch.optim.Adam(net.parameters(), lr=0.01)
    Xt, yt = torch.tensor(X[:ntr]), torch.tensor(y[:ntr])
    for ep in range(300):
        opt.zero_grad(); loss = ((net(Xt) - yt) ** 2).mean(); loss.backward(); opt.step()
    p = net(torch.tensor(X[ntr:])).detach().numpy() * (hi - lo) + lo
    print(f"{name}: 시험 RMSE {np.sqrt(((p - s[-24:]) ** 2).mean()):.1f}")'''),
 ('실험 3 · LSTM의 기억 — 잊음 게이트 값에 따라 남는 기억', '세포 상태 c는 매 시점 잊음 게이트 f만큼 곱해집니다(입력이 없을 때).', '''for f in [0.5, 0.9, 0.99]:
    c, keep = 1.0, []
    for t in range(1, 31):
        c *= f
        if t in (1, 5, 10, 30): keep.append(f"{t}걸음 {c:.3f}")
    print(f"잊음 게이트 {f}: " + " · ".join(keep))'''),
]

LAB[15] = [
 ('실험 1 · 회귀 방정식 출력과 계수 5개 일괄 이동', '정규방정식 계수에 같은 값 d를 더하고 빼며 훈련·시험 RMSE를 잽니다 (random_state = 50, seed_id 묶음 분할).', '''import numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LinearRegression
from sklearn.metrics import root_mean_squared_error as rmse
df = pd.read_csv("RAWfish_market_x10.csv")
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=50).split(df, groups=df.seed_id))
Xtr, Xte = df.loc[tr, F].to_numpy(), df.loc[te, F].to_numpy()
ytr, yte = df.loc[tr, "weight_g"].to_numpy(), df.loc[te, "weight_g"].to_numpy()
lin = LinearRegression().fit(Xtr, ytr)
coef, b0 = lin.coef_, lin.intercept_
print("weight_g = " + " ".join(f"{c:+.3f}*{f}" for c, f in zip(coef, F)) + f" {b0:+.3f}")
for d in [-0.10, -0.05, 0.0, 0.05, 0.10]:
    print(f"d = {d:+.2f}  훈련 RMSE {rmse(ytr, Xtr @ (coef + d) + b0):.3f}  시험 RMSE {rmse(yte, Xte @ (coef + d) + b0):.3f}")'''),
 ('실험 2 · Cost = RMSE 경사하강법 — 학습률 5가지', 'Cost를 RMSE로 정의하고 학습률 0.1 · 1 · 5 · 20 · 100을 배치 32로 100에포크 학습합니다. 에포크마다 훈련 Cost를 기록합니다.', '''import numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
df = pd.read_csv("RAWfish_market_x10.csv")
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=50).split(df, groups=df.seed_id))
sc = StandardScaler().fit(df.loc[tr, F])
X = np.c_[np.ones(len(tr)), sc.transform(df.loc[tr, F])]
y = df.loc[tr, "weight_g"].to_numpy()
LRS, B, E = np.array([0.1, 1, 5, 20, 100]), 32, 100
W, rng = np.zeros((X.shape[1], len(LRS))), np.random.default_rng(50)
cost = lambda W: np.sqrt(((X @ W - y[:, None]) ** 2).mean(0))
hist = [cost(W)]
for ep in range(E):
    p = rng.permutation(len(X))
    for s in range(0, len(X), B):
        j = p[s:s + B]
        e = X[j] @ W - y[j][:, None]
        W = W - LRS * (X[j].T @ e) / (len(j) * np.sqrt((e ** 2).mean(0)))   # RMSE의 기울기
    hist.append(cost(W))
hist = np.array(hist)
for ep in [0, 1, 10, 50, 100]:
    print(f"에포크 {ep:>3}: " + "  ".join(f"lr={l:g} {c:6.1f}" for l, c in zip(LRS, hist[ep])))'''),
 ('실험 3 · 학습률 × 배치 × 에포크 격자 (scikit-learn)', '은닉층 없는 MLPRegressor는 미니배치 경사하강법으로 학습하는 선형회귀입니다. 120개 조합 중 일부를 출력합니다.', '''import warnings, numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import root_mean_squared_error as rmse
warnings.filterwarnings("ignore")
df = pd.read_csv("RAWfish_market_x10.csv")
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=50).split(df, groups=df.seed_id))
sc = StandardScaler().fit(df.loc[tr, F])
Xtr, Xte = sc.transform(df.loc[tr, F]), sc.transform(df.loc[te, F])
ytr, yte = df.loc[tr, "weight_g"].to_numpy(), df.loc[te, "weight_g"].to_numpy()
for lr, b in [(0.0001, 32), (0.01, 32), (0.01, 512), (0.1, 32), (0.5, 8)]:
    row = []
    for ep in [1, 20, 100]:
        m = MLPRegressor(hidden_layer_sizes=(), activation="identity", solver="sgd", learning_rate_init=lr, batch_size=b,
                         max_iter=ep, momentum=0, alpha=0, tol=0, n_iter_no_change=10**9, random_state=50).fit(Xtr, ytr)
        r = rmse(yte, np.nan_to_num(m.predict(Xte), nan=1e12, posinf=1e12, neginf=-1e12))
        row.append("발산" if r > 1000 else f"{r:.1f}")
    print(f"학습률 {lr:<6} 배치 {b:<4} 에포크 1·20·100 → " + " · ".join(row))'''),
]
