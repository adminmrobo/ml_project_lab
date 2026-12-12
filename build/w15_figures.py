import json, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LinearRegression

for f in fm.findSystemFonts():
    if "NotoSansCJK-Regular" in f:
        fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK KR"
plt.rcParams["axes.unicode_minus"] = False
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#6a4ce2"]
plt.rcParams.update({"axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "text.color": INK, "axes.grid": True, "grid.color": GRID,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 110})

df = pd.read_csv("data/fish_market_x10.csv")
df = df[df["weight_g"] > 0].drop_duplicates().reset_index(drop=True)
FEATS = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
tr, te = next(GroupShuffleSplit(1, test_size=0.2, random_state=50).split(df, df["weight_g"], df["seed_id"]))
dtr = df.iloc[tr]; y = dtr["weight_g"].to_numpy(); n = len(y)
out = {}

def prep(cols, scale):
    X = dtr[cols].to_numpy(float); X = X - X.mean(0)
    if scale: X = X / X.std(0)
    return X

def mse(X, w): return np.mean((y - y.mean() - X @ w) ** 2)

def gd(X, lr, epochs):
    w = np.zeros(X.shape[1]); path = [w.copy()]; hist = [mse(X, w)]
    for _ in range(epochs):
        g = -2 / n * X.T @ (y - y.mean() - X @ w); w = w - lr * g
        path.append(w.copy()); hist.append(mse(X, w))
    return np.array(path), np.array(hist)

cases = {"A": (["length3_cm", "height_cm"], False, "A. Length3 · Height (중심화만, cm)"),
         "B": (["length3_cm", "height_cm"], True, "B. Length3 · Height (표준화)"),
         "C": (["length1_cm", "length3_cm"], True, "C. Length1 · Length3 (표준화)")}
res = {}
for k, (cols, sc, title) in cases.items():
    X = prep(cols, sc)
    w_star = np.linalg.lstsq(X, y - y.mean(), rcond=None)[0]
    H = 2 / n * X.T @ X; eig = np.linalg.eigvalsh(H)
    lr = 0.9 / eig.max()                      # 발산하지 않는 가장 큰 쪽의 학습률
    path, hist = gd(X, lr, 100)
    tol = 0.01 * mse(X, np.zeros(2))
    reach = int(np.argmax(hist - mse(X, w_star) < 0.001 * (hist[0] - mse(X, w_star))))
    r = np.corrcoef(dtr[cols[0]], dtr[cols[1]])[0, 1]
    res[k] = dict(X=X, w=w_star, path=path, hist=hist, lr=lr, title=title, cols=cols)
    out[k] = dict(cols=cols, scaled=sc, w_star=w_star.round(2).tolist(), lr=float(f"{lr:.3g}"),
                  cond=float(eig.max() / eig.min()), corr=round(float(r), 4),
                  mse_star=round(float(mse(X, w_star)), 1), mse_100=round(float(hist[-1]), 1),
                  epochs_to_999=reach if hist[reach] - mse(X, w_star) < 0.001 * (hist[0] - mse(X, w_star)) else None,
                  path_end=path[-1].round(2).tolist())

def grid(r, pad=0.6, m=160):
    p = np.vstack([r["path"], [[0, 0]], r["w"]])
    lo, hi = p.min(0), p.max(0); span = np.maximum(hi - lo, 1e-9)
    a = np.linspace(lo[0] - pad * span[0], hi[0] + pad * span[0], m)
    b = np.linspace(lo[1] - pad * span[1], hi[1] + pad * span[1], m)
    A, B = np.meshgrid(a, b)
    W = np.stack([A.ravel(), B.ravel()], 1)
    Z = np.mean((y[:, None] - y.mean() - r["X"] @ W.T) ** 2, 0).reshape(A.shape)
    return A, B, Z

# 그림 1: 경우 B의 3차원 비용 곡면 + 경사하강 경로
r = res["B"]; A, B, Z = grid(r, pad=0.35)
fig = plt.figure(figsize=(8.6, 6.4)); ax = fig.add_subplot(projection="3d", computed_zorder=False)
ax.plot_surface(A, B, Z / 1e3, cmap="Blues_r", alpha=0.55, linewidth=0, antialiased=True, rstride=3, cstride=3)
pz = np.array([mse(r["X"], w) for w in r["path"]]) / 1e3
ax.plot(r["path"][:, 0], r["path"][:, 1], pz, color=C[1], lw=2, zorder=5)
ax.scatter(r["path"][::5, 0], r["path"][::5, 1], pz[::5], color=C[1], s=14, zorder=6)
ax.scatter([0], [0], [pz[0]], color=INK, s=40, marker="o", zorder=7)
ax.scatter([r["w"][0]], [r["w"][1]], [mse(r["X"], r["w"]) / 1e3], color=C[1], s=160, marker="*", edgecolor=INK, zorder=8)
ax.text(0, 0, pz[0] * 1.10, "출발 (0, 0)", color=INK, fontsize=9)
ax.text(r["w"][0], r["w"][1], mse(r["X"], r["w"]) / 1e3 + 0.12 * pz[0], "최적점", color=INK, fontsize=9)
ax.set_xlabel("w1 (Length3 계수, g)"); ax.set_ylabel("w2 (Height 계수, g)"); ax.set_zlabel("MSE (천 g²)")
ax.set_title("그림 1. 비용 곡면과 경사하강 경로 — Length3·Height, 표준화, 전체 배치", fontsize=11, loc="left")
ax.contour(A, B, Z / 1e3, levels=12, zdir="z", offset=0, colors=C[0], linewidths=0.6, alpha=0.7)
ax.set_zlim(0, None)
ax.view_init(elev=38, azim=-62)
fig.tight_layout(); fig.savefig("materials/w15_figures/fig1_cost_surface_3d.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# 그림 2: 세 경우의 등고선 + 경로
fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
for ax, k in zip(axs, "ABC"):
    r = res[k]; A, B, Z = grid(r)
    lv = np.quantile(Z, np.linspace(0.005, 0.9, 14))
    ax.contour(A, B, Z, levels=np.unique(lv), colors=C[0], linewidths=0.8, alpha=0.8)
    ax.plot(r["path"][:, 0], r["path"][:, 1], color=C[1], lw=1.6)
    ax.scatter(r["path"][:, 0], r["path"][:, 1], color=C[1], s=8)
    ax.scatter([0], [0], color=INK, s=30)
    ax.scatter([r["w"][0]], [r["w"][1]], color=C[1], s=170, marker="*", edgecolor=INK, zorder=5)
    ax.set_title(r["title"], fontsize=10.5, loc="left")
    ax.set_xlabel(f"w1 ({r['cols'][0]} 계수)"); ax.set_ylabel(f"w2 ({r['cols'][1]} 계수)")
    ax.grid(False)
    ax.text(0.02, 0.03, f"학습률 {out[k]['lr']:.3g} · 100에포크", transform=ax.transAxes, fontsize=8.5, color=INK2)
fig.suptitle("그림 2. 등고선과 경사하강 경로 (● 출발, ★ 최적점)", x=0.01, ha="left", fontsize=12)
fig.tight_layout(); fig.savefig("materials/w15_figures/fig2_contours_abc.png", dpi=150, bbox_inches="tight"); plt.close(fig)

# 그림 3: 학습률 5가지 학습 곡선 (특성 5개, 표준화, 전체 배치)
X5 = prep(FEATS, True)
ols = LinearRegression().fit(X5, y); mse_ols = np.mean((y - ols.predict(X5)) ** 2)
fig, ax = plt.subplots(figsize=(8.6, 4.8))
out["curves"] = {}
for c, lr in zip(C, [0.001, 0.01, 0.05, 0.1, 0.5]):
    _, h = gd(X5, lr, 200)
    h = np.where(np.isfinite(h), h, np.nan)
    ax.plot(np.arange(len(h)), h, color=c, lw=2, label=f"학습률 {lr}")
    out["curves"][str(lr)] = dict(e0=round(float(h[0])), e200=None if not np.isfinite(h[-1]) else round(float(h[-1]), 1))
ax.axhline(mse_ols, color=INK2, lw=1, ls="--"); ax.text(201, mse_ols, " LinearRegression", va="center", fontsize=8.5, color=INK2)
ax.set_yscale("log"); ax.set_ylim(mse_ols * 0.6, 1e7)
ax.set_xlabel("에포크 (전체 배치이므로 반복 횟수와 같음)"); ax.set_ylabel("학습 MSE (g², 로그 축)")
ax.set_title("그림 3. 학습률별 학습 곡선 — 특성 5개, 표준화, 전체 배치", fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9, loc="upper right")
fig.tight_layout(); fig.savefig("materials/w15_figures/fig3_learning_curves.png", dpi=150, bbox_inches="tight"); plt.close(fig)
out["mse_ols5"] = round(float(mse_ols), 1)
json.dump(out, open("materials/w15_figures/fig_numbers.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
