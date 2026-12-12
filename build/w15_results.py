# 15주차 기말 과제(경사하강법 · 비용 곡면) 계산 — 15층 위젯 데이터(w15_results.json)를 만든다. (과제 안내에 나눠 주는 그림 1~3은 w15_figures.py)
# 과제 안내: materials/w15_final_gd_assignment.md (공통 조건: Cost = MSE, random_state = 50, seed_id 묶음 8:2 분할)
import json, os, warnings
import numpy as np, pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
RS = 50
df = pd.read_csv(os.path.join(ROOT, 'data', 'fish_market_x10.csv'))
n_raw = len(df)
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ['length1_cm', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RS).split(df, groups=df.seed_id))
Xtr_raw, Xte_raw = df.loc[tr, F].to_numpy(float), df.loc[te, F].to_numpy(float)
ytr, yte = df.loc[tr, 'weight_g'].to_numpy(float), df.loc[te, 'weight_g'].to_numpy(float)
sc = StandardScaler().fit(Xtr_raw); Xtr, Xte = sc.transform(Xtr_raw), sc.transform(Xte_raw)
mse = lambda y, p: float(np.mean((y - p) ** 2))
OUT = {'n_raw': n_raw, 'n': len(df), 'ntr': len(tr), 'nte': len(te), 'overlap': len(set(df.seed_id[tr]) & set(df.seed_id[te]))}

# 2. 기준 모델과 계수 비율 이동
ols = LinearRegression().fit(Xtr, ytr); w, b = ols.coef_, ols.intercept_
OUT['ols'] = {'b': round(float(b), 3), 'w': [round(float(v), 3) for v in w], 'mse_tr': round(mse(ytr, ols.predict(Xtr)), 1), 'mse_te': round(mse(yte, ols.predict(Xte)), 1)}
D = [round(-0.10 + 0.01 * i, 2) for i in range(21)]
OUT['shift'] = [[d, round(mse(ytr, Xtr @ (w * (1 + d)) + b), 1), round(mse(yte, Xte @ (w * (1 + d)) + b), 1)] for d in D]

# 3-1. 학습률 (전체 배치, 200에포크, 0에서 출발)
def gd(X, y, lr, B, E, w0=None, b0=0.0, fix_b=None, rec_iter=0):
    rng = np.random.default_rng(RS); n = len(X)
    wv = np.zeros(X.shape[1]) if w0 is None else np.array(w0, float); bv = b0 if fix_b is None else fix_b
    ep_hist = [mse(y, X @ wv + bv)]; it_hist = [(0, ep_hist[0])]; path = [wv.copy()]; k = 0
    with np.errstate(all='ignore'):
        for e in range(E):
            idx = rng.permutation(n) if B < n else np.arange(n)
            for s in range(0, n, B):
                j = idx[s:s + B]; r = y[j] - (X[j] @ wv + bv)
                wv = wv + lr * 2 / len(j) * X[j].T @ r
                if fix_b is None: bv = bv + lr * 2 / len(j) * r.sum()
                k += 1
                if rec_iter and k % rec_iter == 0: it_hist.append((k, mse(y, X @ wv + bv)))
            ep_hist.append(mse(y, X @ wv + bv)); path.append(wv.copy())
    return np.array(ep_hist), it_hist, np.array(path), wv, bv
LRS = [0.001, 0.01, 0.05, 0.1, 0.5]
Hs = 2 * np.c_[np.ones(len(Xtr)), Xtr].T @ np.c_[np.ones(len(Xtr)), Xtr] / len(Xtr)
OUT['lr_limit'] = round(float(2 / np.linalg.eigvalsh(Hs)[-1]), 4)
lrc = {}
for lr in LRS:
    h, _, _, wv, bv = gd(Xtr, ytr, lr, len(Xtr), 200)
    lrc[str(lr)] = [float('%.4g' % v) if np.isfinite(v) and v < 1e300 else 1e300 for v in h]
OUT['lr_curves'] = {'lrs': LRS, 'E': 200, 'mse': lrc}

# 3-2. 배치 크기 (학습률 0.01, 100에포크)
bc = {}
for name, B, rec in [('1', 1, 100), ('32', 32, 5), ('full', len(Xtr), 1)]:
    h, it, _, wv, bv = gd(Xtr, ytr, 0.01, B, 100, rec_iter=rec)
    bc[name] = {'B': B, 'per_epoch': int(np.ceil(len(Xtr) / B)), 'epoch': [round(float(v), 1) for v in h], 'iter': [[int(a), round(float(v), 1)] for a, v in it]}
OUT['batch'] = bc

# 3-3. 수렴 에포크와 계수 비교 (전체 배치, 학습률 0.1)
h, _, _, wv, bv = gd(Xtr, ytr, 0.1, len(Xtr), 200)
OUT['gd_vs_ols'] = {'lr': 0.1, 'E': 200, 'b': round(float(bv), 3), 'w': [round(float(v), 3) for v in wv], 'mse_tr': round(float(h[-1]), 1)}

# 4. 두 특성 비용 곡면 (중심화, b = 무게 평균 고정, 0에서 출발, 전체 배치, 100에포크, 학습률 = 0.9 / λmax)
dtr = df.loc[tr]
CASES = [('A', 'length3_cm', 'height_cm', False), ('B', 'length3_cm', 'height_cm', True), ('C', 'length1_cm', 'length3_cm', True)]
OUT['cases'] = {}
for nm, f1, f2, std in CASES:
    X = dtr[[f1, f2]].to_numpy(float); X = X - X.mean(0)
    if std: X = X / X.std(0)
    ym = ytr.mean(); H = 2 * X.T @ X / len(X); ev = np.linalg.eigvalsh(H)
    lr = float('%.3g' % (0.9 / ev[-1]))
    wopt = np.linalg.solve(X.T @ X, X.T @ (ytr - ym)); jopt = mse(ytr, X @ wopt + ym)
    h, _, path, wv, _ = gd(X, ytr, lr, len(X), 100, fix_b=ym)
    reach = next((e for e, p in enumerate(path) if np.linalg.norm(p - wopt) <= 0.01 * np.linalg.norm(wopt)), None)
    S = X.T @ X / len(X)
    OUT['cases'][nm] = {'f1': f1, 'f2': f2, 'std': std, 'lr': lr, 'lr_limit': round(float(2 / ev[-1]), 5), 'eig': [round(float(v), 4) for v in ev], 'corr': round(float(np.corrcoef(X.T)[0, 1]), 3),
                        'wopt': [round(float(v), 3) for v in wopt], 'jopt': round(jopt, 1), 'S': [[float('%.6g' % v) for v in r] for r in S], 'ym': round(float(ym), 3),
                        'path': [[round(float(a), 3), round(float(c), 3)] for a, c in path], 'mse': [round(float(v), 1) for v in h], 'reach_1pct': reach,
                        'end_gap': round(float(np.linalg.norm(path[-1] - wopt) / np.linalg.norm(wopt)), 4)}
json.dump(OUT, open(os.path.join(HERE, 'w15_results.json'), 'w'), separators=(',', ':'))

O = OUT
print('ols', O['ols']); print('lr_limit', O['lr_limit'], 'lr ends', {k: v[-1] for k, v in O['lr_curves']['mse'].items()}, 'lr ep10', {k: v[10] for k, v in O['lr_curves']['mse'].items()})
print('batch ends', {k: (v['epoch'][1], v['epoch'][10], v['epoch'][-1]) for k, v in O['batch'].items()})
print('gd_vs_ols', O['gd_vs_ols'])
for k, c in O['cases'].items(): print(k, {x: c[x] for x in ['lr', 'lr_limit', 'eig', 'corr', 'wopt', 'jopt', 'reach_1pct', 'end_gap']}, 'mse ends', c['mse'][0], c['mse'][10], c['mse'][-1])
print('shift', O['shift'][0], O['shift'][10], O['shift'][20], 'min te', min(O['shift'], key=lambda r: r[2]))
