# 15층 기말 과제 — 경사하강법 선형회귀 격자(학습률 × 배치 × 에포크) 결과를 gd3d_results.json으로 저장한다.
# 노트북 notebooks/w15_final_gd_3d.ipynb와 같은 계산 (random_state = 50).
import json, os, warnings
import numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import root_mean_squared_error, r2_score
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
RS = 50
df = pd.read_csv(os.path.join(HERE, '..', 'data', 'fish_market_x10.csv'))
n_raw = len(df)
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ['length1_cm', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RS).split(df, groups=df.seed_id))
sc = StandardScaler().fit(df.loc[tr, F])
Xtr, Xte = sc.transform(df.loc[tr, F]), sc.transform(df.loc[te, F])
ytr, yte = df.loc[tr, 'weight_g'].to_numpy(), df.loc[te, 'weight_g'].to_numpy()
ols = LinearRegression().fit(Xtr, ytr)
base = root_mean_squared_error(yte, ols.predict(Xte))
LRS, BS, EPS = [0.0001, 0.001, 0.01, 0.1, 0.5], [8, 32, 128, 512], [1, 5, 10, 20, 50, 100]
pts = []
for lr in LRS:
    for b in BS:
        for ep in EPS:
            m = MLPRegressor(hidden_layer_sizes=(), activation='identity', solver='sgd', learning_rate_init=lr, batch_size=b, max_iter=ep,
                             momentum=0, alpha=0, tol=0, n_iter_no_change=10**9, random_state=RS).fit(Xtr, ytr)
            r = root_mean_squared_error(yte, np.nan_to_num(m.predict(Xte), nan=1e12, posinf=1e12, neginf=-1e12))
            pts.append([lr, b, ep, round(min(r, 1e9), 1), int(r > 1000)])
Xtr_cm, Xte_cm = df.loc[tr, F].to_numpy(), df.loc[te, F].to_numpy()
lin = LinearRegression().fit(Xtr_cm, ytr)
coef, b0 = lin.coef_, lin.intercept_
D = [round(-0.1 + 0.01 * i, 2) for i in range(21)]
shift = [[d, round(root_mean_squared_error(ytr, Xtr_cm @ (coef + d) + b0), 3), round(root_mean_squared_error(yte, Xte_cm @ (coef + d) + b0), 3)] for d in D]
resid_te = float(np.mean(yte - lin.predict(Xte_cm))); resid_tr = float(np.mean(ytr - lin.predict(Xtr_cm)))
sum_te = float(Xte_cm.sum(1).mean())
LRC = [0.1, 1, 5, 20, 100]; B, E = 32, 100
rng = np.random.default_rng(RS)
Xb, Xt = np.c_[np.ones(len(Xtr)), Xtr], np.c_[np.ones(len(Xte)), Xte]
W = np.zeros((Xb.shape[1], len(LRC))); nb = int(np.ceil(len(Xb) / B))
batches = [p[s:s + B] for p in [rng.permutation(len(Xb)) for _ in range(E)] for s in range(0, len(Xb), B)]
ctr = [np.sqrt(((Xb @ W - ytr[:, None]) ** 2).mean(0))]; cte = [np.sqrt(((Xt @ W - yte[:, None]) ** 2).mean(0))]
for k, j in enumerate(batches):
    Er = Xb[j] @ W - ytr[j][:, None]
    W = W - np.array(LRC) * (Xb[j].T @ Er) / (len(j) * np.sqrt((Er ** 2).mean(0)))
    if (k + 1) % nb == 0:
        ctr.append(np.sqrt(((Xb @ W - ytr[:, None]) ** 2).mean(0))); cte.append(np.sqrt(((Xt @ W - yte[:, None]) ** 2).mean(0)))
floor_tr = root_mean_squared_error(ytr, ols.predict(Xtr))
curve = {'lrs': LRC, 'batch': B, 'nb': nb, 'floor_tr': round(float(floor_tr), 1), 'tr': np.round(np.array(ctr).T, 1).tolist(), 'te': np.round(np.array(cte).T, 1).tolist()}
out = {'curve': curve, 'feats': F, 'coef': [round(float(c), 3) for c in coef], 'b0': round(float(b0), 3), 'shift': shift, 'resid_te': round(resid_te, 2), 'resid_tr': round(resid_tr, 4), 'sum_te': round(sum_te, 2),
       'base': round(base, 1), 'r2': round(r2_score(yte, ols.predict(Xte)), 3), 'n_raw': n_raw, 'n': len(df), 'ntr': len(tr), 'nte': len(te), 'pts': pts}
json.dump(out, open(os.path.join(HERE, 'gd3d_results.json'), 'w'), separators=(',', ':'))
ok = [p for p in pts if not p[4]]
best = min(ok, key=lambda p: p[3])
print('curve ep100 tr', [c[-1] for c in curve['tr']], 'te', [c[-1] for c in curve['te']]); print('resid_te', out['resid_te'], 'resid_tr', out['resid_tr'], 'sum_te', out['sum_te']); print('base', out['base'], 'r2', out['r2'], 'best', best, 'diverged', sum(p[4] for p in pts))
