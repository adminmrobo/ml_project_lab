# 보완 2차: 9층 피싱 재현 · 4/6층 신뢰구간과 보정 t검정 · 8층 분포 이동(PSI)
import warnings, json, math
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from scipy import stats
from sklearn.model_selection import train_test_split, RepeatedStratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier, StackingClassifier
from sklearn.metrics import accuracy_score, f1_score
from imblearn.over_sampling import SMOTE
R = {}

# ---------- 9층: 피싱 (UCI 379) ----------
ph = pd.read_csv('../data/website_phishing_uci379.csv')
X = ph.drop(columns='Result').values; y = ph.Result.values
M = lambda: {'로지스틱': make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)), 'KNN (K=5)': KNeighborsClassifier(5), 'SVC': SVC(random_state=42),
             '의사결정나무': DecisionTreeClassifier(random_state=42), 'RandomForest': RandomForestClassifier(random_state=42),
             'GradientBoosting': GradientBoostingClassifier(random_state=42), 'AdaBoost': AdaBoostClassifier(random_state=42)}
Xs, ys = SMOTE(random_state=42).fit_resample(X, y)
Xa, Xb, ya, yb = train_test_split(Xs, ys, test_size=0.2, stratify=ys, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
Xtr2, ytr2 = SMOTE(random_state=42).fit_resample(Xtr, ytr)
bad, good = {}, {}
for k, m in M().items():
    m.fit(Xa, ya); p = m.predict(Xb); bad[k] = [round(accuracy_score(yb, p), 4), round(f1_score(yb, p, average='macro'), 4)]
for k, m in M().items():
    m.fit(Xtr2, ytr2); p = m.predict(Xte); good[k] = [round(accuracy_score(yte, p), 4), round(f1_score(yte, p, average='macro'), 4), round(f1_score(yte, p, labels=[0], average='macro'), 4)]
R['f09'] = {'bad': bad, 'good': good, 'n_test_bad': len(yb), 'n_test_good': len(yte), 'n_smote': len(ys)}
# 상한: 라벨 충돌 때문에 넘을 수 없는 최대 정확도 (같은 입력은 다수 정답으로 답할 때)
F = list(ph.columns[:-1]); g = ph.groupby(F)['Result'].agg(lambda s: s.value_counts().iloc[0]).sum()
R['f09_ceiling'] = round(g / len(ph), 4)

# ---------- 보정 t검정 (Nadeau & Bengio 2003) ----------
def corrected_t(a, b, n_train, n_test):
    d = np.array(a) - np.array(b); k = len(d); m = d.mean(); v = d.var(ddof=1)
    t = m / math.sqrt((1 / k + n_test / n_train) * v) if v > 0 else float('inf')
    p = 2 * stats.t.sf(abs(t), k - 1)
    return round(m, 3), round(t, 2), (round(p, 4) if p >= 1e-4 else '<0.0001')
def ci(a, n_train, n_test):
    a = np.array(a); k = len(a); se = math.sqrt((1 / k + n_test / n_train) * a.var(ddof=1)); h = stats.t.ppf(0.975, k - 1) * se
    return [round(a.mean(), 3), round(a.mean() - h, 3), round(min(1, a.mean() + h), 3)]
rcv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=42)

# 4층: 부품 2D vs 2D+이탈도 (KNN)
pa = pd.read_csv('../data/parts_2class.csv')
T = np.array([5, 20, 12, 45.]); TOL = np.array([.15, .6, .4, 1.5])
Xr = pa[['thickness_mm', 'diameter_mm', 'height_mm', 'weight_g']].values; yp = (pa.label == 'NG').astype(int).values
dev = np.sqrt((((Xr - T) / TOL) ** 2).sum(1))
knn = lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(5))
s2 = cross_val_score(knn(), Xr[:, :2], yp, cv=rcv); s3 = cross_val_score(knn(), np.c_[Xr[:, :2], dev], yp, cv=rcv); s4 = cross_val_score(knn(), Xr, yp, cv=rcv)
ntr, nte = 72, 18
R['f04_ci'] = {'두께·지름 2개': ci(s2, ntr, nte), '두께·지름 + 이탈도': ci(s3, ntr, nte), '원자료 4개': ci(s4, ntr, nte)}
R['f04_t'] = {'이탈도 추가 − 2개': corrected_t(s3, s2, ntr, nte), '원자료 4개 − 2개': corrected_t(s4, s2, ntr, nte)}

# 6층: 7종 생선 (로지스틱 vs 스태킹 vs 랜덤 포레스트)
fish = pd.read_csv('../data/fish_market_full.csv')
X6 = fish[['weight_g', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']].values; yf = fish.species.values
base = [('lr', make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))), ('knn', make_pipeline(StandardScaler(), KNeighborsClassifier(5))), ('svc', make_pipeline(StandardScaler(), SVC(probability=True, random_state=42)))]
lr = cross_val_score(make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)), X6, yf, cv=rcv)
st = cross_val_score(StackingClassifier(base, final_estimator=LogisticRegression(max_iter=5000), cv=5), X6, yf, cv=rcv)
rf = cross_val_score(RandomForestClassifier(200, random_state=42), X6, yf, cv=rcv)
ntr, nte = 127, 32
R['f06_ci'] = {'로지스틱 회귀': ci(lr, ntr, nte), '스태킹': ci(st, ntr, nte), '랜덤 포레스트': ci(rf, ntr, nte)}
R['f06_t'] = {'스태킹 − 로지스틱': corrected_t(st, lr, ntr, nte), '랜덤 포레스트 − 로지스틱': corrected_t(rf, lr, ntr, nte)}

# ---------- 8층: PSI (원본 158마리 vs 증강 1,422마리) ----------
f10 = pd.read_csv('../data/fish_market_10x.csv')
def psi(ref, new, bins=10):
    q = np.quantile(ref, np.linspace(0, 1, bins + 1)); q[0], q[-1] = -np.inf, np.inf
    q = np.unique(q)
    a = np.histogram(ref, q)[0] / len(ref); b = np.histogram(new, q)[0] / len(new)
    a = np.clip(a, 1e-4, None); b = np.clip(b, 1e-4, None)
    return round(float(((b - a) * np.log(b / a)).sum()), 3)
o = f10[f10.source == 'original']; au = f10[f10.source == 'augmented']
R['f08_psi_aug'] = {c: psi(o[c].values, au[c].values) for c in ['Weight', 'Length', 'Diagonal', 'Height', 'Width']}
# 가상의 배포 상황: 큰 생선만 들어오는 시장(길이 상위 절반)으로 바뀌면
big = fish[fish.length2_cm > fish.length2_cm.median()]
R['f08_psi_shift'] = {c: psi(fish[c].values, big[c].values) for c in ['weight_g', 'length2_cm', 'height_cm', 'width_cm']}
# 그 시장에서 7종 분류기의 정확도 변화 (전체로 학습한 로지스틱, 큰 생선만 평가)
Xall = fish[['weight_g', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']].values
Xtr, Xte, ytr, yte = train_test_split(Xall, yf, test_size=0.3, stratify=yf, random_state=42)
m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)).fit(Xtr, ytr)
med = fish.length2_cm.median(); te_big = Xte[:, 1] > med; te_small = ~te_big
R['f08_shift_acc'] = [round(m.score(Xte, yte), 3), round(m.score(Xte[te_big], yte[te_big]), 3), int(te_big.sum()), round(m.score(Xte[te_small], yte[te_small]), 3), int(te_small.sum())]
json.dump(R, open('real_results_2.json', 'w'), ensure_ascii=False, indent=1, default=str)
for k, v in R.items(): print(k, v)
