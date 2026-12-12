# -*- coding: utf-8 -*-
# “여기서 다룬 데이터” 코너 — 데이터 카드
# 코드의 RAW 주소는 run_codes.py가 로컬 경로로 바꿔 실제로 실행해 출력을 확인한다.
RAW = 'https://raw.githubusercontent.com/adminmrobo/ml_project_lab/main/data/'

DATASETS = {}

DATASETS['fish'] = dict(
 name='Fish Market (fish_market_full.csv)', file='fish_market_full.csv', rows='159마리 × 7열', target='species (7종) · weight_g (회귀)',
 source='Kaggle 공개 Fish Market 데이터 (어시장 7종 측정값)',
 cols='species · weight_g · length1_cm · length2_cm · length3_cm · height_cm · width_cm',
 note='무게 0g인 로치 1마리가 있습니다(입력 오류 후보). 길이 세 가지는 거의 같은 정보입니다.',
 models=['KNN 분류·회귀', 'SVC', '로지스틱 회귀', '선형·다항·릿지·라쏘 회귀', '의사결정나무', '랜덤 포레스트', '그래디언트 부스팅', '보팅·스태킹', 'K-평균', 'PCA', '퍼셉트론', '다층 신경망'],
 code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier

df = pd.read_csv("RAWfish_market_full.csv")
X = df[["weight_g", "length2_cm", "length3_cm", "height_cm", "width_cm"]]
y = df["species"]
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for name, model in [("로지스틱", LogisticRegression(max_iter=5000)), ("KNN(K=5)", KNeighborsClassifier(5))]:
    s = cross_val_score(make_pipeline(StandardScaler(), model), X, y, cv=cv)
    print(f"{name}: {s.mean():.3f} ± {s.std():.3f}")''',
 result=[['7종 분류 · 로지스틱', '0.818 ± 0.031'], ['7종 분류 · 스태킹(로지스틱·KNN·SVC)', '0.880'], ['도미 vs 농어 · KNN(표준화)', '0.846'], ['농어 무게 · 다항 회귀 시험 R²', '0.978'], ['PCA 두 축 설명 비율', '96.3%']],
 prompt='fish_market_full.csv(열: species, weight_g, length1_cm, length2_cm, length3_cm, height_cm, width_cm)로 7종을 분류하는 파이썬 코드를 써 줘. 조건: scikit-learn, 표준화는 파이프라인 안에, StratifiedKFold(5, shuffle=True, random_state=42)로 로지스틱·KNN·랜덤 포레스트를 비교하고 평균±표준편차를 출력. 숫자를 지어내지 말고 코드만.',
 ai_code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("RAWfish_market_full.csv")
X = df.drop(columns="species")
y = df["species"]
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
models = {
    "LogisticRegression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)),
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier()),
    "RandomForest": RandomForestClassifier(random_state=42),
}
for name, m in models.items():
    s = cross_val_score(m, X, y, cv=cv)
    print(f"{name:20s} {s.mean():.3f} ± {s.std():.3f}")''',
 ai_check=['무게 0g 행을 그대로 두었는지 확인하기 (AI는 데이터 오류를 스스로 찾지 않음)', '표준화가 파이프라인 안에 있어 교차검증 묶음마다 다시 맞춰지는지', '길이 세 가지를 모두 넣어도 되는지(거의 같은 정보) 사람이 판단'])

DATASETS['fish10x'] = dict(
 name='Fish Market 증강판 (fish_market_10x.csv)', file='fish_market_10x.csv', rows='1,580행 × 8열', target='Species (7종) · Weight',
 source='원본 158마리 + 증강 1,422마리 (6층 실습용)', cols='fish_id · Species · Weight · Length · Diagonal · Height · Width · source',
 note='source 열로 original / augmented를 구분합니다. 증강 데이터는 원본과 분포가 조금 다릅니다(PSI 0.13~0.20).',
 models=['경사하강(SGD) 학습률·에포크 실험', '격자 탐색', '앙상블 비교', '분할 반복 신뢰도'],
 code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("RAWfish_market_10x.csv")
X = df[["Length", "Diagonal", "Height", "Width"]].to_numpy()
y = df["Species"].to_numpy()
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=40, stratify=y, random_state=42)
sc = StandardScaler().fit(Xtr)
for lr in [0.001, 0.01, 0.1, 1.0]:
    m = SGDClassifier(loss="log_loss", learning_rate="constant", eta0=lr, max_iter=1000, tol=None, random_state=42)
    m.fit(sc.transform(Xtr), ytr)
    print(f"학습률 {lr:<6} 시험 정확도 {accuracy_score(yte, m.predict(sc.transform(Xte))):.3f}")''',
 result=[['원본 대비 증강 분포 차이 (PSI)', '0.13 ~ 0.20 (주의)'], ['시험 데이터', '40마리 고정 (강의 노트북과 같음)']],
 prompt='fish_market_10x.csv에서 source가 original인 행만 시험용으로 남기고, augmented로 학습했을 때와 original로 학습했을 때의 정확도를 비교하는 코드를 써 줘.',
 ai_code='''import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("RAWfish_market_10x.csv")
cols = ["Length", "Diagonal", "Height", "Width"]
orig, aug = df[df.source == "original"], df[df.source == "augmented"]
o_tr, o_te = train_test_split(orig, test_size=0.3, stratify=orig.Species, random_state=42)
for name, train in [("원본으로 학습", o_tr), ("증강으로 학습", aug)]:
    m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)).fit(train[cols], train.Species)
    print(name, round(m.score(o_te[cols], o_te.Species), 3))''',
 ai_check=['시험 데이터를 원본(실제 측정)으로만 두었는지', '증강 데이터가 원본 시험 생선을 복제한 것은 아닌지(누수) 확인'])

DATASETS['parts2'] = dict(
 name='공장 부품 2범주 (parts_2class.csv)', file='parts_2class.csv', rows='90개 × 6열', target='label (OK 54 · NG 36)',
 source='강의용 품질검사 데이터 (목표 규격 두께 5.00 · 지름 20.00 · 높이 12.00 · 무게 45.0)',
 cols='sample_id · thickness_mm · diameter_mm · height_mm · weight_g · label',
 note='허용 편차(0.15 · 0.60 · 0.40 · 1.50)로 만든 이탈도 = √Σz² 하나면 정상(최대 1.08)과 불량(최소 2.00)이 완전히 갈립니다.',
 models=['KNN', 'SVC', '로지스틱 회귀', '의사결정나무', '문턱값 규칙', 'Isolation Forest'],
 code='''import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy()
y = (df["label"] == "NG").astype(int)
T, TOL = np.array([5.00, 20.00, 12.00, 45.0]), np.array([0.15, 0.60, 0.40, 1.50])
dev = np.sqrt((((X - T) / TOL) ** 2).sum(axis=1))          # 규격 이탈도
cv = StratifiedKFold(5, shuffle=True, random_state=42)
knn = make_pipeline(StandardScaler(), KNeighborsClassifier(5))
print("두께·지름      ", cross_val_score(knn, X[:, :2], y, cv=cv).mean().round(3))
print("두께·지름+이탈도", cross_val_score(knn, np.c_[X[:, :2], dev], y, cv=cv).mean().round(3))''',
 result=[['KNN · 두께·지름 2개', '0.811'], ['KNN · 두께·지름 + 이탈도', '0.989'], ['로지스틱 · 이탈도 확률 0.5 경계', '1.53'], ['나무 · 이탈도 질문 하나', '정확도 1.000']],
 prompt='parts_2class.csv로 불량(NG)을 찾는 모델을 만들어 줘. 목표 규격과 허용 편차는 두께 5.00±0.15, 지름 20.00±0.60, 높이 12.00±0.40, 무게 45.0±1.50이야. 허용 편차의 배수로 바꾼 z값과 이탈도 √Σz²를 특성으로 만들고, 놓친 불량 1건 = 10점, 과잉 폐기 1건 = 1점일 때 손실이 가장 작은 이탈도 문턱을 찾는 코드를 써 줘.',
 ai_code='''import numpy as np, pandas as pd

df = pd.read_csv("RAWparts_2class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy()
y = (df["label"] == "NG").to_numpy()
T, TOL = np.array([5.00, 20.00, 12.00, 45.0]), np.array([0.15, 0.60, 0.40, 1.50])
dev = np.sqrt((((X - T) / TOL) ** 2).sum(axis=1))
best = None
for t in np.arange(0.3, 4.0, 0.01):
    miss = int((y & (dev <= t)).sum()); over = int((~y & (dev > t)).sum())
    cost = miss * 10 + over
    if best is None or cost < best[0]:
        best = (cost, round(t, 2), miss, over)
print("손실 최소 문턱:", best[1], "손실", best[0], "놓침", best[2], "과잉 폐기", best[3])''',
 ai_check=['문턱을 전체 데이터로 고르면 시험 점수가 낙관적 — 실제로는 학습 데이터로만 고르기', '손실이 0인 구간이 넓다면(1.09~1.99) 어디에 둘지 업무 기준으로 정하기'])

DATASETS['parts3'] = dict(
 name='공장 부품 3범주 (parts_3class.csv)', file='parts_3class.csv', rows='150개 × 6열', target='label (OK · NG · ERR 판정오류)',
 source='강의용 품질검사 데이터 (2범주판에 판정오류 추가)', cols='sample_id · thickness_mm · diameter_mm · height_mm · weight_g · label',
 note='이탈도 1.52 이하 정상, 4.13 이하 불량, 그 위 판정오류(재측정)로 SVM과 같은 답을 내는 규칙이 나옵니다(8층 대리모델).',
 models=['SVC(RBF)', '대리모델 의사결정나무', '다중 분류 KNN'],
 code='''import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, export_text

df = pd.read_csv("RAWparts_3class.csv")
X = df[["thickness_mm", "diameter_mm", "height_mm", "weight_g"]].to_numpy(); y = df["label"].to_numpy()
T, TOL = np.array([5.00, 20.00, 12.00, 45.0]), np.array([0.15, 0.60, 0.40, 1.50])
dev = np.sqrt((((X - T) / TOL) ** 2).sum(axis=1))
Xtr, Xte, dtr, dte, ytr, yte = train_test_split(X, dev, y, test_size=0.3, stratify=y, random_state=42)
svm = make_pipeline(StandardScaler(), SVC(C=10)).fit(Xtr, ytr)
tree = DecisionTreeClassifier(max_depth=2, random_state=42).fit(dtr.reshape(-1, 1), svm.predict(Xtr))
print("충실도:", (tree.predict(dte.reshape(-1, 1)) == svm.predict(Xte)).mean())
print(export_text(tree, feature_names=["이탈도"]))''',
 result=[['SVM(RBF) 시험 정확도', '1.000'], ['대리모델(원자료 4개, 깊이 4) 충실도', '0.800'], ['대리모델(이탈도, 깊이 2) 충실도', '1.000']],
 prompt='parts_3class.csv의 SVM 판정을 현장 기준서에 붙일 수 있는 3줄짜리 규칙으로 바꾸고 싶어. 대리모델 방식으로 코드를 써 주고, 원래 모델과의 일치율(충실도)을 시험 데이터로 출력해 줘.',
 ai_code=None, ai_check=['충실도를 훈련 데이터로 재면 낙관적 — 시험 데이터로', '규칙의 기준값이 기준서 단위(mm·g)로 읽히는지 확인'])

DATASETS['newparts'] = dict(
 name='신규 부품 (new_samples.csv)', file='new_samples.csv', rows='8개 × 5열', target='없음 (정답이 없는 판정 대상)',
 source='강의용', cols='sample_id · thickness_mm · diameter_mm · height_mm · weight_g', note='학습한 규칙·모델로 판정만 해 보는 “배포 연습용” 데이터입니다.',
 models=['학습한 모델의 predict', '이탈도 규칙'], code=None, result=None, prompt=None, ai_code=None, ai_check=None)

DATASETS['travel'] = dict(
 name='여행자 보험 청구 (Travel Insurance)', file=None, url='https://raw.githubusercontent.com/fintech-data/Revolution/main/data/travel%20insurance.csv',
 rows='63,326행 × 11열', target='Claim (Yes 927 · No 62,399, 1.46%)', source='GitHub fintech-data/Revolution 공개 데이터 (중간 과제)',
 cols='Agency · Agency Type · Distribution Channel · Product Name · Duration · Destination · Net Sales · Commision (in value) · Gender · Age · Claim',
 note='Gender 결측 71.23%, Age = 118이 984건, Duration < 0이 5건, Net Sales < 0이 678건. 모델 점수는 중간 과제의 답이라 싣지 않습니다.',
 models=['클래스 가중 로지스틱', '클래스 가중 나무·숲', 'KNN', 'SVC', '부스팅 (증강 금지)'],
 code='''import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/fintech-data/Revolution/main/data/travel%20insurance.csv")
print(df.shape)
print(df["Claim"].value_counts())
print((df.isna().mean() * 100).round(2).sort_values(ascending=False).head(3))
print("Age == 118:", (df["Age"] == 118).sum(), " Duration < 0:", (df["Duration"] < 0).sum(), " Net Sales < 0:", (df["Net Sales"] < 0).sum())''',
 result=[['청구 비율', '1.46% (927 / 63,326)'], ['“전부 미청구” 정확도', '98.54%'], ['class_weight="balanced" 가중치', '청구 34.16 · 미청구 0.507']],
 prompt='과제 안내의 「코드 완성용 프롬프트」를 그대로 씁니다(7층 자료). 핵심 제약: 증강 금지, StratifiedKFold(5), 누수 금지, 문턱은 학습 데이터로만, 숫자를 지어내지 말 것.',
 ai_code=None, ai_check=['SMOTE·오버샘플링 코드가 섞이지 않았는지', '정확도만 보고하지 않았는지', '보고서 숫자가 내 노트북 출력과 같은지'], skip_run=True)

DATASETS['phish'] = dict(
 name='Website Phishing (website_phishing_uci379.csv)', file='website_phishing_uci379.csv', rows='1,353행 × 10열', target='Result (−1: 702 · 0 의심: 103 · 1: 548)',
 source='UCI Machine Learning Repository 379, Abdelhamid (2014)',
 cols='SFH · popUpWidnow · SSLfinal_State · Request_URL · URL_of_Anchor · web_traffic · URL_Length · age_of_domain · having_IP_Address · Result',
 note='모든 값이 −1·0·1입니다. 완전 중복 629행(46%), 라벨 충돌 48개 조합 때문에 정확도 상한은 96.0%입니다.',
 models=['로지스틱', 'KNN', 'SVC', '의사결정나무', 'RandomForest', 'GradientBoosting', 'AdaBoost', 'SMOTE(분할 뒤)', 'Isolation Forest'],
 code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score
from imblearn.over_sampling import SMOTE          # pip install imbalanced-learn

df = pd.read_csv("RAWwebsite_phishing_uci379.csv")
X, y = df.drop(columns="Result"), df["Result"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)   # ① 먼저 나누고
Xtr, ytr = SMOTE(random_state=42).fit_resample(Xtr, ytr)                                   # ② 학습용에만 늘린다
m = GradientBoostingClassifier(random_state=42).fit(Xtr, ytr)
p = m.predict(Xte)
print("정확도", round(accuracy_score(yte, p), 4), " macro F1", round(f1_score(yte, p, average="macro"), 4))''',
 result=[['GradientBoosting (누수 순서)', '0.9313'], ['GradientBoosting (올바른 순서)', '0.9188 · macro F1 0.8817'], ['라벨 충돌로 인한 정확도 상한', '96.0%']],
 prompt='website_phishing_uci379.csv에서 같은 특성 9개를 가졌는데 Result가 다른 행 묶음(라벨 충돌)을 찾아 개수와 예시를 보여 주고, 그 때문에 어떤 모델도 넘을 수 없는 정확도 상한을 계산하는 코드를 써 줘.',
 ai_code='''import pandas as pd

df = pd.read_csv("RAWwebsite_phishing_uci379.csv")
feats = [c for c in df.columns if c != "Result"]
g = df.groupby(feats)["Result"]
conflict = g.nunique()
print("완전 중복 행:", df.duplicated().sum())
print("라벨 충돌 조합:", (conflict > 1).sum())
ceiling = g.agg(lambda s: s.value_counts().iloc[0]).sum() / len(df)
print("정확도 상한:", round(ceiling, 4))''',
 ai_check=['중복 행이 학습·평가에 나뉘어 들어가면 누수 — 중복 제거 후 다시 평가해 보기', 'SSLfinal_State의 부호가 설명서와 반대인지 값별 비율로 직접 확인'])

DATASETS['airline'] = dict(
 name='항공 승객 수 (airline_passengers.csv)', file='airline_passengers.csv', rows='144개월 × 2열 (1949-01 ~ 1960-12)', target='Passengers (월별 승객 수, 천 명)',
 source='Box & Jenkins의 고전 시계열 (항공 승객 데이터, 공개 사본)', cols='Month · Passengers',
 note='추세(늘어남)와 계절성(12개월 주기)이 함께 있는 시계열입니다. 순서를 섞으면 안 되므로 마지막 24개월을 시험용으로 씁니다.',
 models=['직전 값 그대로(나이브)', '계절 나이브(12개월 전)', '창(lookback) 선형 회귀', 'LSTM', 'GRU'],
 code='''import numpy as np, pandas as pd, torch, torch.nn as nn

s = pd.read_csv("RAWairline_passengers.csv")["Passengers"].to_numpy(dtype="float32")
L = 12                                                   # 창 크기: 지난 12개월을 보고 다음 달을 맞힌다
lo, hi = s[:-24].min(), s[:-24].max()                    # 정규화 기준은 학습 구간으로만
z = (s - lo) / (hi - lo)
X = np.stack([z[i:i + L] for i in range(len(z) - L)])[..., None]; y = z[L:]
ntr = len(z) - 24 - L                                    # 마지막 24개월이 시험
torch.manual_seed(42)
class Net(nn.Module):
    def __init__(s): super().__init__(); s.lstm = nn.LSTM(1, 32, batch_first=True); s.out = nn.Linear(32, 1)
    def forward(s, x): h, _ = s.lstm(x); return s.out(h[:, -1]).squeeze(-1)
net = Net(); opt = torch.optim.Adam(net.parameters(), lr=0.01)
Xt, yt = torch.tensor(X[:ntr]), torch.tensor(y[:ntr])
for epoch in range(300):
    opt.zero_grad(); loss = ((net(Xt) - yt) ** 2).mean(); loss.backward(); opt.step()
pred = net(torch.tensor(X[ntr:])).detach().numpy() * (hi - lo) + lo
true = s[L + ntr:]
print("LSTM 시험 RMSE (천 명):", round(float(np.sqrt(((pred - true) ** 2).mean())), 1))''',
 result=[['나이브(지난달 그대로)', 'RMSE 51.8'], ['계절 나이브(12개월 전)', 'RMSE 50.0'], ['창 12개월 선형 회귀', 'RMSE 18.5 (가장 좋음)'], ['LSTM · GRU (은닉 32, 300 에포크)', 'RMSE 48.8 · 25.2']], prompt='airline_passengers.csv로 다음 달 승객 수를 예측하는 LSTM 코드를 PyTorch로 써 줘. 마지막 24개월을 시험으로 남기고, 정규화 기준은 학습 구간으로만 정하고, 나이브·계절 나이브 예측과 RMSE를 비교해 줘.',
 ai_code=None, ai_check=['시험 구간의 값으로 정규화하지 않았는지(누수)', '순서를 섞어(shuffle) 나누지 않았는지', '계절 나이브보다 실제로 나은지 — 복잡한 모델이 늘 이기지는 않음'])

DATASETS['env'] = dict(
 name='꽃밭·격자 환경 (시뮬레이션)', file=None, rows='데이터 파일 없음 — 행동할 때마다 보상이 생기는 환경', target='보상 (꿀 +1, 거미줄 −1)',
 source='이 페이지의 실험판과 아래 코드가 만드는 가상 환경', cols='상태(위치) · 행동(상하좌우 / 꽃 선택) · 보상', note='강화학습은 정해진 데이터 대신 환경과 주고받으며 데이터를 스스로 모읍니다.',
 models=['ε-탐욕 밴딧', '낙관적 초기화', 'Q-러닝', 'SARSA'],
 code='''import numpy as np
rng = np.random.default_rng(42)
P = np.array([0.30, 0.50, 0.40, 0.75])        # 꽃마다 꿀이 나올 확률 (에이전트는 모름)
def run(eps, q0=0.0, T=300):
    Q, N, total = np.full(4, q0), np.zeros(4), 0
    for t in range(T):
        a = rng.integers(4) if rng.random() < eps else int(np.argmax(Q))
        r = float(rng.random() < P[a]); total += r
        N[a] += 1; Q[a] += (r - Q[a]) / N[a]
    return total
for eps in [0.0, 0.1, 0.3]:
    print(f"ε={eps}: 평균 꿀 {np.mean([run(eps) for _ in range(500)]):.1f} / 300번")''',
 result=[['기대 0 · ε = 0 (500번 평균)', '90.2방울'], ['기대 0 · ε = 0.1', '195.3방울'], ['낙관 · ε = 0.1', '205.7방울'], ['이론상 최고(늘 0.75 꽃)', '225.0방울']],
 prompt='4×4 격자에서 출발점(0,0)부터 꿀(3,3)까지 가는 Q-러닝 코드를 넘파이로 써 줘. 거미줄 위치는 (1,1)과 (2,3), 보상은 꿀 +1, 거미줄 −1, 한 걸음 −0.01. 학습 뒤 위치마다 가장 좋은 행동을 화살표로 출력해 줘.',
 ai_code=None, ai_check=['에피소드가 끝나는 조건(꿀·거미줄)에서 다음 상태 가치를 0으로 두었는지', 'ε를 학습 뒤에도 그대로 두고 정책을 평가하지 않았는지'])

FLOOR_DATA = {1: ['fish'], 2: ['fish', 'parts2', 'parts3', 'newparts'], 3: ['fish', 'parts2'], 4: ['parts2', 'fish'], 5: ['parts2', 'fish'], 6: ['fish', 'fish10x'],
              7: ['travel'], 8: ['parts3', 'fish10x'], 9: ['phish'], 10: ['fish'], 11: ['env'], 12: ['phish', 'parts2'], 13: ['fish'], 14: ['airline'], 15: ['fish', 'parts2', 'phish', 'airline']}

# ---------------- 금융 공개 데이터 (adminmrobo/fintech_data_analysis 저장소 파일) ----------------
FIN = 'https://raw.githubusercontent.com/adminmrobo/fintech_data_analysis/main/data/'

DATASETS['bank'] = dict(
 name='신용카드 고객 이탈 (Bank_customers_data.csv)', url=FIN + 'Revolution/Bank_customers_data.csv', rows='10,127명 × 21열', target='Attrition_Flag (이탈 고객 16.1%)',
 source='GitHub fintech-data/Revolution 공개 데이터 · fintech_data_analysis 저장소 사본', cols='Customer_Age · Gender · Income_Category · Card_Category · Months_on_book · Credit_Limit · Total_Trans_Amt · Total_Trans_Ct · Avg_Utilization_Ratio 등 20개',
 note='CLIENTNUM은 고객 번호라 특성에서 빼야 합니다. 이탈 고객이 16%라 정확도만 보면 “전부 유지”도 84%입니다.',
 models=['로지스틱 회귀', 'KNN', '의사결정나무', '랜덤 포레스트', '그래디언트 부스팅', 'K-평균 고객 군집'],
 code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("FINRevolution/Bank_customers_data.csv")
y = (df["Attrition_Flag"] == "Attrited Customer").astype(int)
X = pd.get_dummies(df.drop(columns=["CLIENTNUM", "Attrition_Flag"]), drop_first=True)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
print("이탈 비율:", round(y.mean(), 3))
for name, m in [("로지스틱", make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000))), ("랜덤 포레스트", RandomForestClassifier(random_state=42))]:
    s = cross_validate(m, X, y, cv=cv, scoring=["accuracy", "recall", "roc_auc"])
    print(f"{name}: 정확도 {s['test_accuracy'].mean():.3f}  재현율 {s['test_recall'].mean():.3f}  AUC {s['test_roc_auc'].mean():.3f}")''',
 result=[['이탈 비율', '16.1%'], ['로지스틱 · 5겹', '정확도 0.904 · 재현율 0.580 · AUC 0.924'], ['랜덤 포레스트 · 5겹', '정확도 0.955 · 재현율 0.785 · AUC 0.987'], ['중요도 1·2위', '총 거래 금액 0.177 · 총 거래 횟수 0.156']],
 prompt='Bank_customers_data.csv로 신용카드 고객 이탈(Attrition_Flag)을 예측하는 코드를 써 줘. CLIENTNUM은 빼고, 범주형은 원-핫 인코딩, StratifiedKFold(5)로 로지스틱과 랜덤 포레스트를 비교해 정확도·재현율·AUC를 출력하고, 랜덤 포레스트의 중요 특성 상위 5개도 보여 줘.',
 ai_code='''import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("FINRevolution/Bank_customers_data.csv")
y = (df["Attrition_Flag"] == "Attrited Customer").astype(int)
X = pd.get_dummies(df.drop(columns=["CLIENTNUM", "Attrition_Flag"]), drop_first=True)
rf = RandomForestClassifier(random_state=42).fit(X, y)
print(pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False).head(5).round(3).to_string())''',
 ai_check=['중요도는 전체 데이터로 학습한 값이라 “이 특성이 이탈의 원인”이라는 뜻이 아님(상관과 인과)', '거래 횟수·금액처럼 이탈 뒤에 줄어드는 값이 섞였는지(시점 누수) 업무 담당자와 확인', '정확도 대신 재현율·AUC로 비교했는지'])

DATASETS['medins'] = dict(
 name='의료 보험료 (insurance.csv)', url=FIN + 'Revolution/insurance.csv', rows='1,338명 × 7열', target='charges (연간 보험료, 달러)',
 source='GitHub fintech-data/Revolution 공개 데이터 · fintech_data_analysis 저장소 사본', cols='age · sex · bmi · children · smoker · region · charges',
 note='흡연 여부 하나가 보험료를 크게 가릅니다. 보험료는 오른쪽으로 긴 꼬리라 평균보다 중앙값이 작습니다.',
 models=['선형 회귀', '다항·상호작용 회귀', '릿지·라쏘', '결정나무 회귀', '그래디언트 부스팅 회귀'],
 code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("FINRevolution/insurance.csv")
X = pd.get_dummies(df.drop(columns="charges"), drop_first=True); y = df["charges"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
X2tr, X2te = Xtr.assign(smk_bmi=Xtr.smoker_yes * Xtr.bmi), Xte.assign(smk_bmi=Xte.smoker_yes * Xte.bmi)   # 흡연 × BMI
for name, m, a, b in [("선형", LinearRegression(), Xtr, Xte), ("선형 + 흡연×BMI", LinearRegression(), X2tr, X2te), ("부스팅", GradientBoostingRegressor(random_state=42), Xtr, Xte)]:
    p = m.fit(a, ytr).predict(b)
    print(f"{name:12s} R² {r2_score(yte, p):.3f}  MAE {mean_absolute_error(yte, p):,.0f}달러")''',
 result=[['선형 회귀 · 시험 20%', 'R² 0.784 · MAE 4,181달러'], ['선형 + 흡연×BMI', 'R² 0.865 · MAE 2,757달러'], ['그래디언트 부스팅', 'R² 0.879 · MAE 2,446달러']],
 prompt='insurance.csv로 보험료(charges)를 예측하는 회귀 코드를 써 줘. 범주형은 원-핫 인코딩, 시험 20%, 선형 회귀와 그래디언트 부스팅을 R²와 MAE로 비교하고, 흡연 여부별 잔차 평균도 보여 줘.',
 ai_code=None, ai_check=['흡연자와 비흡연자의 잔차를 따로 보았는지(한 직선으로 두 무리를 맞히면 체계적으로 틀림)', 'MAE를 달러로 말할 수 있는지 — 업무 말로 바꾸기'])

DATASETS['dmkt'] = dict(
 name='쇼핑몰 연간 소비액 (DirectMarketing.csv)', url=FIN + 'Revolution/DirectMarketing.csv', rows='1,000명 × 10열', target='AmountSpent (연간 소비액)',
 source='GitHub fintech-data/Revolution 공개 데이터 · fintech_data_analysis 저장소 사본', cols='Age · Gender · OwnHome · Married · Location · Salary · Children · History · Mailing · AmountSpent',
 note='History에 결측이 있습니다(신규 고객). 결측을 “기록 없음” 범주로 둘지 지울지가 첫 판단입니다.',
 models=['선형 회귀', '릿지', '결정나무 회귀', 'K-평균 고객 군집'],
 code='''import pandas as pd
from sklearn.model_selection import cross_val_score, KFold
from sklearn.linear_model import LinearRegression

df = pd.read_csv("FINRevolution/DirectMarketing.csv")
print("History 결측:", df["History"].isna().sum())
df["History"] = df["History"].fillna("None")                 # 결측을 하나의 범주로
X = pd.get_dummies(df.drop(columns="AmountSpent"), drop_first=True); y = df["AmountSpent"]
cv = KFold(5, shuffle=True, random_state=42)
print("연봉 하나 R²:", cross_val_score(LinearRegression(), X[["Salary"]], y, cv=cv).mean().round(3))
print("전체 특성 R²:", cross_val_score(LinearRegression(), X, y, cv=cv).mean().round(3))''',
 result=[['History 결측', '303명'], ['연봉 하나 · 5겹 R²', '0.478'], ['전체 특성 · 5겹 R²', '0.736']], prompt=None, ai_code=None, ai_check=None)

DATASETS['claims'] = dict(
 name='자동차 보험 사기 (insurance_claims.csv)', url=FIN + 'Revolution2/insurance_claims.csv', rows='1,000건 × 39열', target='fraud_reported (사기 Y 24.7%)',
 source='GitHub fintech-data/Revolution2 공개 데이터 · fintech_data_analysis 저장소 사본', cols='months_as_customer · age · policy_annual_premium · incident_type · incident_severity · total_claim_amount · insured_hobbies 등 38개',
 note='충돌 유형·재물 피해·경찰 보고서 여부에 “?”로 표시된 결측이 178~360건 있습니다. 증권 번호·날짜는 그대로 특성으로 쓰면 안 됩니다. 7층 중간 과제와 같은 “드문 청구” 문제를 미리 연습하기 좋습니다(과제 데이터와는 다름).',
 models=['클래스 가중 로지스틱', '결정나무', '랜덤 포레스트', 'Isolation Forest(라벨 없이)'],
 code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("FINRevolution2/insurance_claims.csv").replace("?", "unknown")
y = (df["fraud_reported"] == "Y").astype(int)
drop = ["fraud_reported", "policy_number", "policy_bind_date", "incident_date", "incident_location", "insured_zip"]
X = pd.get_dummies(df.drop(columns=drop), drop_first=True)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
print("사기 비율:", round(y.mean(), 3))
for d in [2, 4, None]:
    t = DecisionTreeClassifier(max_depth=d, class_weight="balanced", random_state=42)
    print(f"깊이 {d}: 재현율 {cross_val_score(t, X, y, cv=cv, scoring='recall').mean():.3f}  AUC {cross_val_score(t, X, y, cv=cv, scoring='roc_auc').mean():.3f}")
print(pd.Series(DecisionTreeClassifier(max_depth=2, class_weight="balanced", random_state=42).fit(X, y).feature_importances_, index=X.columns).sort_values().tail(2).round(3).to_string())''',
 result=[['사기 비율', '24.7%'], ['균형 가중 나무 깊이 4 · 5겹', '재현율 0.826 · AUC 0.836'], ['깊이 제한 없음', '재현율 0.555 · AUC 0.704 (과적합)'], ['깊이 2 나무의 핵심 단서', '사고 심각도']],
 prompt='insurance_claims.csv로 보험 사기(fraud_reported)를 찾는 모델을 만들어 줘. "?"는 결측으로 보고, 증권 번호·날짜·우편번호·빈 열은 빼고, class_weight="balanced" 결정나무를 깊이별로 StratifiedKFold(5) 재현율과 AUC로 비교해 줘. 깊이 2 나무의 규칙도 글로 보여 줘.',
 ai_code=None, ai_check=['식별자(증권 번호·우편번호)를 특성으로 넣지 않았는지', '“?”를 결측으로 처리했는지', '눈에 띄는 단서(예: 사고 심각도)가 사기 판정 뒤에 기록된 값은 아닌지'])

DATASETS['bankrupt'] = dict(
 name='기업 부도 (company_bankruptcy.csv)', url=FIN + 'Revolution5/company_bankruptcy.csv', rows='6,819개사 × 96열', target='Bankrupt? (부도 3.2%)',
 source='GitHub fintech-data/Revolution5 공개 데이터 · fintech_data_analysis 저장소 사본', cols='ROA · 영업이익률 · 부채비율 등 재무 비율 95개 (열 이름 앞에 공백이 있음)',
 note='열이 95개이고 부도가 3.2%라, 특성 고르기·불균형·차원의 저주를 한꺼번에 연습할 수 있습니다. 열 이름 앞 공백을 먼저 지우세요.',
 models=['클래스 가중 로지스틱', '랜덤 포레스트', '그래디언트 부스팅', 'PCA 뒤 분류', 'Isolation Forest'],
 code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("FINRevolution5/company_bankruptcy.csv"); df.columns = df.columns.str.strip()
y = df["Bankrupt?"]; X = df.drop(columns="Bankrupt?")
cv = StratifiedKFold(5, shuffle=True, random_state=42)
print("부도 비율:", round(y.mean(), 4), " 특성", X.shape[1], "개")
for cw in [None, "balanced"]:
    m = make_pipeline(StandardScaler(), LogisticRegression(class_weight=cw, max_iter=5000))
    s = cross_validate(m, X, y, cv=cv, scoring=["accuracy", "recall", "precision"])
    print(f"class_weight={cw}: 정확도 {s['test_accuracy'].mean():.3f}  재현율 {s['test_recall'].mean():.3f}  정밀도 {s['test_precision'].mean():.3f}")''',
 result=[['부도 비율', '3.23%'], ['로지스틱 · 가중 없음', '정확도 0.967 · 재현율 0.214'], ['로지스틱 · balanced', '정확도 0.870 · 재현율 0.800 · 정밀도 0.173']],
 prompt='company_bankruptcy.csv로 부도 예측 모델을 만들어 줘. 열 이름 공백을 지우고, 표준화는 파이프라인 안에, StratifiedKFold(5)로 class_weight 없음/balanced 로지스틱을 정확도·재현율·정밀도로 비교해 줘. SMOTE는 쓰지 마.',
 ai_code=None, ai_check=['정확도 96.8%가 “전부 정상”과 같은 수준인지 먼저 비교', '표준화를 교차검증 밖(전체)에서 하지 않았는지', '재현율을 올린 대신 정밀도가 얼마나 떨어졌는지 함께 보고'])

DATASETS['portfolio'] = dict(
 name='주가 포트폴리오 (portfolio_data.csv)', url=FIN + 'Revolution3/portfolio_data.csv', rows='1,520거래일 × 5열 (2013-05 ~ 2019-05)', target='일별 종가 AMZN · DPZ · BTC · NFLX',
 source='GitHub fintech-data/Revolution3 공개 데이터 · fintech_data_analysis 저장소 사본', cols='Date · AMZN · DPZ · BTC · NFLX',
 note='가격 자체보다 수익률(전날 대비 변화율)을 맞히는 편이 정직합니다. 가격을 맞히면 “어제 가격 그대로”가 거의 이기기 때문입니다. 교육용이며 투자 자문이 아닙니다.',
 models=['나이브(어제 그대로)', '창 선형 회귀', 'LSTM', 'GRU'],
 code='''import numpy as np, pandas as pd
from sklearn.linear_model import LinearRegression

s = pd.read_csv("FINRevolution3/portfolio_data.csv")["AMZN"].to_numpy()
r = np.diff(np.log(s))                                          # 로그 수익률
L, test = 5, 250                                                # 지난 5거래일로 다음 날, 마지막 250일 시험
X = np.array([r[i:i + L] for i in range(len(r) - L)]); y = r[L:]
lr = LinearRegression().fit(X[:-test], y[:-test]); p = lr.predict(X[-test:])
rmse = lambda a: np.sqrt(((a - y[-test:]) ** 2).mean())
print(f"수익률 0으로 예측 RMSE {rmse(np.zeros(test)):.5f}")
print(f"창 5일 선형 회귀  RMSE {rmse(p):.5f}")
print(f"방향(오름/내림) 맞힌 비율 {np.mean(np.sign(p) == np.sign(y[-test:])):.3f}")''',
 result=[['수익률 0 기준선 · 시험 250일 RMSE', '0.02192'], ['창 5일 선형 회귀 RMSE', '0.02194 (기준선과 같음)'], ['방향 적중률', '0.548']],
 prompt='portfolio_data.csv의 AMZN 종가로 다음 날 로그 수익률을 예측하는 코드를 써 줘. 마지막 250거래일을 시험으로 남기고, “수익률 0” 기준선과 창 5일 선형 회귀를 RMSE와 방향 적중률로 비교해 줘.',
 ai_code=None, ai_check=['가격이 아니라 수익률을 맞혔는지', '시험 구간을 섞지 않았는지(시간 순서)', '방향 적중률 50% 언저리는 동전 던지기와 다르지 않음 — 과장하지 않기'])

DATASETS['sentiment'] = dict(
 name='금융 뉴스 감성 (Financial_Sentiment_Analysis.csv)', url=FIN + 'Revolution6/Financial_Sentiment_Analysis.csv', rows='5,842문장 × 3열', target='Sentiment (positive · neutral · negative)',
 source='GitHub fintech-data/Revolution6 공개 데이터 · fintech_data_analysis 저장소 사본', cols='Sentence (영문 금융 뉴스 문장) · Sentiment',
 note='중립이 절반 이상입니다. 같은 문장이 다른 라벨로 두 번 나오는 경우가 있어 라벨 잡음이 있습니다. 계획서 13주차의 원래 주제(자연어 모델)를 연습하기 좋습니다.',
 models=['TF-IDF + 로지스틱 회귀', 'TF-IDF + 선형 SVM', '나이브 베이즈', 'LSTM(문장)'],
 code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

df = pd.read_csv("FINRevolution6/Financial_Sentiment_Analysis.csv")
print(df["Sentiment"].value_counts(normalize=True).round(3).to_string())
Xtr, Xte, ytr, yte = train_test_split(df["Sentence"], df["Sentiment"], test_size=0.2, stratify=df["Sentiment"], random_state=42)
m = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2), LogisticRegression(max_iter=3000, class_weight="balanced")).fit(Xtr, ytr)
p = m.predict(Xte)
print("정확도", round(accuracy_score(yte, p), 3), " macro F1", round(f1_score(yte, p, average="macro"), 3))''',
 result=[['라벨 비율', '중립 53.6% · 긍정 31.7% · 부정 14.7%'], ['TF-IDF + 로지스틱 · 시험 20%', '정확도 0.696 · macro F1 0.637'], ['중복 문장 · 라벨 엇갈림', '520 · 514']],
 prompt='Financial_Sentiment_Analysis.csv의 문장으로 감성(positive/neutral/negative)을 분류하는 코드를 써 줘. TF-IDF(1~2그램) + 로지스틱 회귀, 층화 80:20, 정확도와 macro F1, 그리고 같은 문장인데 라벨이 다른 경우가 몇 개인지도 세어 줘.',
 ai_code='''import pandas as pd

df = pd.read_csv("FINRevolution6/Financial_Sentiment_Analysis.csv")
g = df.groupby("Sentence")["Sentiment"].nunique()
print("중복 문장:", df["Sentence"].duplicated().sum(), " 라벨이 엇갈리는 문장:", (g > 1).sum())''',
 ai_check=['중복 문장이 학습·시험에 나뉘어 들어가면 점수가 부풀려짐', '라벨이 엇갈리는 문장 때문에 정확도 상한이 100%보다 낮음(9층 피싱과 같은 문제)'])

DATASETS['phish']['also'] = FIN + 'Revolution2/Website%20Phishing.csv'

FLOOR_DATA.update({2: ['fish', 'parts2', 'parts3', 'newparts', 'medins', 'dmkt'], 3: ['fish', 'parts2', 'bank', 'medins'], 4: ['parts2', 'fish', 'bank'], 5: ['parts2', 'fish', 'bank'],
                   6: ['fish', 'fish10x', 'bank'], 7: ['travel', 'claims', 'bankrupt'], 8: ['parts3', 'fish10x', 'claims'], 9: ['phish', 'bankrupt'], 10: ['fish', 'bank', 'dmkt'],
                   12: ['phish', 'parts2', 'claims', 'bankrupt'], 13: ['fish', 'sentiment'], 14: ['airline', 'portfolio'], 15: ['fishx10']})

# 15층 기말 과제 데이터 — ahnboat.xyz 연구실 「Fish Market Data로 쉽게 따라하는 머신러닝」(adminmrobo/Fish_Market_Data_Machine_Learning)의 data/fish_market_x10.csv
_x10 = dict(
 name='증강 Fish Market — 기말 과제 (fish_market_x10.csv)', file='fish_market_x10.csv', rows='1,590행 × 9열 (무게 0g 1행 · 완전 중복 35행 정리 → 1,554마리)', target='weight_g (무게, g)',
 source='ahnboat.xyz 연구실 「Fish Market Data로 쉽게 따라하는 머신러닝」 · 원자료 Kaggle Fish Market 159마리를 종별 평균·분산을 유지하는 정규분포로 증강',
 cols='species · weight_g · length1_cm · length2_cm · length3_cm · height_cm · width_cm · source · seed_id',
 note='같은 원본에서 증강된 물고기는 같은 seed_id를 가집니다. 무작위 분할로 쌍둥이가 훈련과 시험에 갈리면 누수이므로 seed_id 묶음째 8:2로 나눕니다(GroupShuffleSplit, random_state = 50).',
 models=['LinearRegression (기준 모델)', '경사하강법 선형회귀 (Cost = MSE, NumPy 직접 구현)', '두 특성 모델의 비용 곡면'],
 code='''import pandas as pd
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("RAWfish_market_x10.csv")
print("원본", len(df), "행")
df = df[df.weight_g > 0].drop_duplicates().reset_index(drop=True)
F = ["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=50).split(df, groups=df.seed_id))
m = LinearRegression().fit(df.loc[tr, F], df.loc[tr, "weight_g"])
p = m.predict(df.loc[te, F])
print("정리 후", len(df), "마리 · 학습", len(tr), "· 평가", len(te))
print("평가 MSE", round(mean_squared_error(df.loc[te, "weight_g"], p), 1), "g²  (RMSE", round(mean_squared_error(df.loc[te, "weight_g"], p) ** 0.5, 1), "g)  R²", round(r2_score(df.loc[te, "weight_g"], p), 3))''',
 result=[['LinearRegression 학습 MSE', '14,680 g²'], ['LinearRegression 평가 MSE', '17,952 g² (RMSE 134.0g, R² 0.886)'], ['학습 · 평가', '1,241 · 313마리 (seed_id 겹침 0)']],
 prompt=None, ai_code=None, ai_check=None)
_items = list(DATASETS.items()); DATASETS.clear()
for _k, _v in _items:
    DATASETS[_k] = _v
    if _k == 'fish10x': DATASETS['fishx10'] = _x10
