# 15주차 기말 과제(경사하강법 · 비용 곡면) 계산 — 과제 안내의 그림 1~3과 15층 위젯 데이터(w15_results.json)를 만든다.
# 과제 안내: materials/w15_final_gd_assignment.md (공통 조건: Cost = MSE, random_state = 50, seed_id 묶음 8:2 분할)
import json, os, warnings
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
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

# ---------- 그림 1~3 (과제 2의 2부 해석용) ----------
def surf_grid(c, k=60, pad=0.35):
    wo = np.array(c['wopt']); P = np.array(c['path']); lo = np.minimum(P.min(0), wo); hi = np.maximum(P.max(0), wo); sp = hi - lo
    a = np.linspace(lo[0] - pad * sp[0], hi[0] + pad * sp[0], k); bb = np.linspace(lo[1] - pad * sp[1], hi[1] + pad * sp[1], k)
    A, Bm = np.meshgrid(a, bb); S = np.array(c['S']); d0, d1 = A - wo[0], Bm - wo[1]
    J = c['jopt'] + S[0][0] * d0 ** 2 + 2 * S[0][1] * d0 * d1 + S[1][1] * d1 ** 2
    return A, Bm, J
def path_j(c):
    wo = np.array(c['wopt']); S = np.array(c['S']); P = np.array(c['path']) - wo
    return c['jopt'] + np.einsum('ij,jk,ik->i', P, S, P)
lab = {'length1_cm': 'w1 (Length1)', 'length3_cm': 'w (Length3)', 'height_cm': 'w (Height)'}
c = OUT['cases']['B']; A, Bm, J = surf_grid(c); P = np.array(c['path'])
fig = plt.figure(figsize=(9, 7)); ax = fig.add_subplot(projection='3d')
ax.plot_surface(A, Bm, J, cmap='viridis', alpha=0.75, linewidth=0)
ax.plot(P[:, 0], P[:, 1], path_j(c), 'o-', color='red', ms=3, lw=1.5, label='gradient descent path (lr=%g, 100 epochs)' % c['lr'])
ax.scatter([c['wopt'][0]], [c['wopt'][1]], [c['jopt']], marker='*', s=350, color='gold', edgecolors='black', label='optimum (LinearRegression) MSE=%.0f' % c['jopt'])
ax.set_xlabel('w1 (Length3, standardized)'); ax.set_ylabel('w2 (Height, standardized)'); ax.set_zlabel('MSE (g^2)')
ax.set_title('Figure 1. MSE cost surface - case B (Length3, Height, standardized)'); ax.legend(loc='upper left')
fig.savefig(os.path.join(ROOT, 'materials', 'img', 'w15_fig1_cost_surface_B.png'), dpi=110, bbox_inches='tight'); plt.close(fig)
fig, axs = plt.subplots(1, 3, figsize=(17, 5.2))
for ax, nm in zip(axs, 'ABC'):
    c = OUT['cases'][nm]; A, Bm, J = surf_grid(c); P = np.array(c['path'])
    cs = ax.contour(A, Bm, J, levels=np.geomspace(c['jopt'] * 1.02, J.max(), 14), cmap='viridis')
    ax.plot(P[:, 0], P[:, 1], 'o-', color='red', ms=2.5, lw=1.2, label='GD path (lr=%g)' % c['lr'])
    ax.plot(*c['wopt'], marker='*', ms=18, color='gold', mec='black', ls='none', label='optimum')
    unit = 'standardized' if c['std'] else 'centered, cm'
    ax.set_title('%s: %s & %s (%s)\ncorr=%.2f, lr=%g, 100 epochs' % (nm, c['f1'].replace('_cm', ''), c['f2'].replace('_cm', ''), unit, c['corr'], c['lr']))
    ax.set_xlabel('w1 (%s)' % c['f1'].replace('_cm', '')); ax.set_ylabel('w2 (%s)' % c['f2'].replace('_cm', '')); ax.legend(loc='best', fontsize=8)
fig.suptitle('Figure 2. Contours of the MSE cost and gradient descent paths from (0, 0)', y=1.04)
fig.savefig(os.path.join(ROOT, 'materials', 'img', 'w15_fig2_contours_ABC.png'), dpi=100, bbox_inches='tight'); plt.close(fig)
fig, ax = plt.subplots(figsize=(9, 5.2))
for lr in LRS:
    v = np.array(OUT['lr_curves']['mse'][str(lr)], float); v[v >= 1e300] = np.nan
    ax.plot(range(len(v)), v, label='lr=%g' % lr)
ax.axhline(OUT['ols']['mse_tr'], color='gray', ls='--', label='LinearRegression train MSE %.0f' % OUT['ols']['mse_tr'])
ax.set_yscale('log'); ax.set_ylim(1e4, 1e7); ax.set_xlabel('epoch (full batch: 1 epoch = 1 update)'); ax.set_ylabel('train MSE (g^2, log scale)')
ax.set_title('Figure 3. Learning curves for five learning rates (full batch, 200 epochs)'); ax.legend(); ax.grid(alpha=0.3, which='both')
fig.savefig(os.path.join(ROOT, 'materials', 'img', 'w15_fig3_learning_rates.png'), dpi=110, bbox_inches='tight'); plt.close(fig)
O = OUT
print('ols', O['ols']); print('lr_limit', O['lr_limit'], 'lr ends', {k: v[-1] for k, v in O['lr_curves']['mse'].items()}, 'lr ep10', {k: v[10] for k, v in O['lr_curves']['mse'].items()})
print('batch ends', {k: (v['epoch'][1], v['epoch'][10], v['epoch'][-1]) for k, v in O['batch'].items()})
print('gd_vs_ols', O['gd_vs_ols'])
for k, c in O['cases'].items(): print(k, {x: c[x] for x in ['lr', 'lr_limit', 'eig', 'corr', 'wopt', 'jopt', 'reach_1pct', 'end_gap']}, 'mse ends', c['mse'][0], c['mse'][10], c['mse'][-1])
print('shift', O['shift'][0], O['shift'][10], O['shift'][20], 'min te', min(O['shift'], key=lambda r: r[2]))
