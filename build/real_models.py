import warnings, json
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedKFold, KFold, cross_val_score, train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression, LinearRegression, Ridge, Lasso, Perceptron
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier, VotingClassifier, StackingClassifier, IsolationForest
from sklearn.neural_network import MLPClassifier
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, adjusted_rand_score, r2_score, mean_absolute_error, mean_squared_error
R = {}
fish = pd.read_csv('../data/fish_market_full.csv')
cv5 = StratifiedKFold(5, shuffle=True, random_state=42)
def cvs(m, X, y, cv=cv5):
    s = cross_val_score(m, X, y, cv=cv); return [round(s.mean(), 3), round(s.std(), 3)]

# 2F
bp = fish[fish.species.isin(['Bream', 'Perch'])]
X = bp[['length2_cm', 'weight_g']].values; y = (bp.species == 'Bream').astype(int).values
M2 = {'KNN (K=5, 표준화)': make_pipeline(StandardScaler(), KNeighborsClassifier(5)), 'KNN (K=5, 원래 눈금)': KNeighborsClassifier(5),
      'SVC 직선 (표준화)': make_pipeline(StandardScaler(), SVC(kernel='linear')), 'SVC RBF (표준화)': make_pipeline(StandardScaler(), SVC()),
      '로지스틱 회귀 (표준화)': make_pipeline(StandardScaler(), LogisticRegression()), '의사결정나무 (깊이 3)': DecisionTreeClassifier(max_depth=3, random_state=42)}
R['f02_cls'] = {k: cvs(m, X, y) for k, m in M2.items()}
R['f02_base'] = round(1 - y.mean(), 3)
pe = fish[(fish.species == 'Perch')]
L = pe[['length2_cm']].values; W = pe['weight_g'].values
Ltr, Lte, Wtr, Wte = train_test_split(L, W, random_state=42)
lin = LinearRegression().fit(Ltr, Wtr); poly = LinearRegression().fit(np.c_[Ltr**2, Ltr], Wtr); knr = KNeighborsRegressor(5).fit(Ltr, Wtr)
R['f02_reg'] = {'평균으로 찍기': round(r2_score(Wte, np.full(len(Wte), Wtr.mean())), 3), '선형 (길이)': round(lin.score(Lte, Wte), 3), '다항 (길이², 길이)': round(poly.score(np.c_[Lte**2, Lte], Wte), 3), 'KNN 회귀 (K=5)': round(knr.score(Lte, Wte), 3)}
R['f02_coef'] = [round(lin.coef_[0], 1), round(lin.intercept_, 1)]
R['f02_extrap'] = [round(float(knr.predict([[50]])[0])), round(float(knr.predict([[100]])[0])), round(float(lin.predict([[15]])[0]))]
R['f02_ntr'] = [len(Ltr), len(Lte)]

# 3F regression metrics + overfit + regularization (농어 길이·높이·두께)
P3 = pe[['length2_cm', 'height_cm', 'width_cm']].values
Ptr, Pte, qtr, qte = train_test_split(P3, W, random_state=42)
def rmse(a, b): return float(np.sqrt(mean_squared_error(a, b)))
base = np.full(len(qte), qtr.mean())
m1 = LinearRegression().fit(Ptr, qtr); p2 = make_pipeline(PolynomialFeatures(2, include_bias=False), LinearRegression()).fit(Ptr, qtr); kn = make_pipeline(StandardScaler(), KNeighborsRegressor(5)).fit(Ptr, qtr)
R['f03_err'] = {n: [round(mean_absolute_error(qte, p)), round(rmse(qte, p)), round(r2_score(qte, p), 3)] for n, p in [('평균으로 찍기', base), ('선형 회귀', m1.predict(Pte)), ('다항 회귀 (2차)', p2.predict(Pte)), ('KNN 회귀 (K=5)', kn.predict(Pte))]}
deg = {}
for d in (1, 2, 3, 5):
    m = make_pipeline(PolynomialFeatures(d, include_bias=False), StandardScaler(), LinearRegression()).fit(Ptr, qtr)
    deg[d] = [PolynomialFeatures(d, include_bias=False).fit(Ptr).n_output_features_, round(m.score(Ptr, qtr), 3), round(m.score(Pte, qte), 2)]
R['f03_deg'] = deg
reg = {}
for a in (0.001, 0.1, 1, 10, 100):
    rr = make_pipeline(PolynomialFeatures(5, include_bias=False), StandardScaler(), Ridge(alpha=a)).fit(Ptr, qtr)
    la = make_pipeline(PolynomialFeatures(5, include_bias=False), StandardScaler(), Lasso(alpha=a, max_iter=100000)).fit(Ptr, qtr)
    reg[a] = [round(rr.score(Pte, qte), 3), round(la.score(Pte, qte), 3), int((la[-1].coef_ == 0).sum())]
R['f03_reg'] = reg
R['f03_split'] = [len(Ptr), len(Pte)]

# 4F parts
pa = pd.read_csv('../data/parts_2class.csv')
T = np.array([5, 20, 12, 45.]); TOL = np.array([.15, .6, .4, 1.5])
Xr = pa[['thickness_mm', 'diameter_mm', 'height_mm', 'weight_g']].values; yp = (pa.label == 'NG').astype(int).values
dev = np.sqrt((((Xr - T) / TOL) ** 2).sum(1))
FS = {'두께·지름 2개': Xr[:, :2], '두께·지름+이탈도': np.c_[Xr[:, :2], dev], '원자료 4개': Xr, 'z값 4개': (Xr - T) / TOL}
M4 = {'KNN (K=5)': lambda: make_pipeline(StandardScaler(), KNeighborsClassifier(5)), '로지스틱': lambda: make_pipeline(StandardScaler(), LogisticRegression()), 'SVC 직선': lambda: make_pipeline(StandardScaler(), SVC(kernel='linear')), '의사결정나무': lambda: DecisionTreeClassifier(max_depth=3, random_state=42)}
R['f04'] = {f: {m: cvs(M4[m](), Fx, yp)[0] for m in M4} for f, Fx in FS.items()}

# 5F logistic odds + tree
lg = LogisticRegression(C=1e6, max_iter=10000).fit(dev.reshape(-1, 1), yp)
R['f05_logit'] = [round(lg.coef_[0][0], 2), round(lg.intercept_[0], 2)]
lg1 = LogisticRegression().fit(StandardScaler().fit_transform(Xr), yp)
R['f05_raw_coef'] = [round(c, 2) for c in lg1.coef_[0]]
tr = DecisionTreeClassifier(max_depth=2, random_state=42).fit(Xr, yp)
R['f05_tree_raw'] = export_text(tr, feature_names=['두께', '지름', '높이', '무게'])
R['f05_tree_raw_acc'] = cvs(DecisionTreeClassifier(max_depth=2, random_state=42), Xr, yp)[0]
F5 = ['weight_g', 'length1_cm', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']
Xf = fish[F5[1:] + ['weight_g']].values; yf = fish.species.values
R['f05_multi'] = cvs(make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)), fish[['length2_cm', 'height_cm', 'width_cm', 'weight_g', 'length3_cm']].values, yf)

# 6F ensembles on 7 species, 5 features (lecture style)
X6 = fish[['weight_g', 'length2_cm', 'length3_cm', 'height_cm', 'width_cm']].values
base_l = [('lr', make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))), ('knn', make_pipeline(StandardScaler(), KNeighborsClassifier(5))), ('svc', make_pipeline(StandardScaler(), SVC(probability=True, random_state=42)))]
M6 = {'의사결정나무': DecisionTreeClassifier(random_state=42), '랜덤 포레스트 (나무 200)': RandomForestClassifier(200, random_state=42), '그래디언트 부스팅': GradientBoostingClassifier(random_state=42),
      'AdaBoost (깊이 3 ×50)': AdaBoostClassifier(DecisionTreeClassifier(max_depth=3), n_estimators=50, random_state=42), '로지스틱 회귀': make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)),
      '소프트 보팅 (LR·KNN·SVC)': VotingClassifier(base_l, voting='soft'), '스태킹 (반장 = LR)': StackingClassifier(base_l, final_estimator=LogisticRegression(max_iter=5000), cv=5)}
R['f06'] = {k: cvs(m, X6, yf) for k, m in M6.items()}
gs = GridSearchCV(make_pipeline(StandardScaler(), KNeighborsClassifier()), {'kneighborsclassifier__n_neighbors': list(range(1, 30, 2))}, cv=cv5).fit(X6, yf)
R['f06_grid'] = [gs.best_params_['kneighborsclassifier__n_neighbors'], round(gs.best_score_, 3)]
gs2 = GridSearchCV(make_pipeline(StandardScaler(), SVC()), {'svc__kernel': ['linear', 'rbf'], 'svc__C': [0.1, 1, 10, 100]}, cv=cv5).fit(X6, yf)
R['f06_grid_svc'] = [gs2.best_params_['svc__kernel'], gs2.best_params_['svc__C'], round(gs2.best_score_, 3)]

# 10F kmeans + PCA (std 6 features)
Z = StandardScaler().fit_transform(fish[F5].values)
km = {}
for k in range(2, 8):
    m = KMeans(k, n_init=10, random_state=42).fit(Z)
    km[k] = [round(m.inertia_, 1), round(silhouette_score(Z, m.labels_), 3), round(adjusted_rand_score(yf, m.labels_), 3)]
R['f10_km'] = km
pca = PCA().fit(Z); R['f10_pca'] = [round(v, 3) for v in pca.explained_variance_ratio_]
R['f10_pc1'] = dict(zip(F5, [round(v, 2) for v in pca.components_[0]]))
R['f10_pc2'] = dict(zip(F5, [round(v, 2) for v in pca.components_[1]]))

# 11F bandit averages
def bandit(eps, opt, runs=2000, T=300, seed=0):
    rng = np.random.default_rng(seed); M = np.array([.3, .5, .4, .75]); tot = 0; best = 0
    for _ in range(runs):
        Q = np.full(4, 1.0 if opt else 0.0); N = np.zeros(4)
        for t in range(T):
            a = rng.integers(4) if rng.random() < eps else int(np.argmax(Q))
            r = float(rng.random() < M[a]); tot += r; N[a] += 1; Q[a] += (r - Q[a]) / N[a]
        best += N[3] / T
    return round(tot / runs, 1), round(best / runs * 100, 1)
R['f11'] = {('낙관' if o else '0시작') + ' ε=' + str(e): bandit(e, o) for e in (0, 0.01, 0.1, 0.3) for o in (False, True)}
R['f11_ideal'] = 0.75 * 300

# 13F perceptron vs MLP on perch/roach
pr = fish[fish.species.isin(['Perch', 'Roach'])]
Xp = pr[['length2_cm', 'weight_g']].values; yp2 = (pr.species == 'Perch').astype(int).values
Xp3 = np.c_[Xp, pr.height_cm / pr.length2_cm]
R['f13'] = {'많은 쪽 찍기': round(yp2.mean(), 3),
            '퍼셉트론 (길이·무게)': cvs(make_pipeline(StandardScaler(), Perceptron(random_state=42)), Xp, yp2)[0],
            '로지스틱 (길이·무게)': cvs(make_pipeline(StandardScaler(), LogisticRegression()), Xp, yp2)[0],
            '다층 신경망 16 (길이·무게)': cvs(make_pipeline(StandardScaler(), MLPClassifier((16,), max_iter=3000, random_state=42)), Xp, yp2)[0],
            '퍼셉트론 (+높이/길이 비율)': cvs(make_pipeline(StandardScaler(), Perceptron(random_state=42)), Xp3, yp2)[0],
            '다층 신경망 16 (+높이/길이 비율)': cvs(make_pipeline(StandardScaler(), MLPClassifier((16,), max_iter=3000, random_state=42)), Xp3, yp2)[0]}
json.dump(R, open('real_results.json', 'w'), ensure_ascii=False, indent=1, default=str)
for k, v in R.items(): print(k, v)
