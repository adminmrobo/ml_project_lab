# -*- coding: utf-8 -*-
# 층별 보강: 이론 노트(근거) · 실제 모델 카드 · 실제로 돌려 본 결과 · 참고 문헌
# 결과표 숫자는 build/real_models.py (scikit-learn 1.9.1, random_state=42) 실행값이다.

REFS = {
 'erm': ('Vapnik, V. N.', 1998, 'Statistical Learning Theory', 'Wiley'),
 'goodfellow': ('Goodfellow, I., Bengio, Y., & Courville, A.', 2016, 'Deep Learning', 'MIT Press'),
 'robbins': ('Robbins, H., & Monro, S.', 1951, 'A stochastic approximation method', 'Annals of Mathematical Statistics, 22(3), 400–407'),
 'adam': ('Kingma, D. P., & Ba, J.', 2015, 'Adam: A method for stochastic optimization', 'ICLR 2015'),
 'esl': ('Hastie, T., Tibshirani, R., & Friedman, J.', 2009, 'The Elements of Statistical Learning (2nd ed.)', 'Springer'),
 'islr': ('James, G., Witten, D., Hastie, T., & Tibshirani, R.', 2021, 'An Introduction to Statistical Learning (2nd ed.)', 'Springer'),
 'sklearn': ('Pedregosa, F. et al.', 2011, 'Scikit-learn: Machine learning in Python', 'Journal of Machine Learning Research, 12, 2825–2830'),
 'coverhart': ('Cover, T., & Hart, P.', 1967, 'Nearest neighbor pattern classification', 'IEEE Transactions on Information Theory, 13(1), 21–27'),
 'svm': ('Cortes, C., & Vapnik, V.', 1995, 'Support-vector networks', 'Machine Learning, 20, 273–297'),
 'hanley': ('Hanley, J. A., & McNeil, B. J.', 1982, 'The meaning and use of the area under a receiver operating characteristic (ROC) curve', 'Radiology, 143(1), 29–36'),
 'fawcett': ('Fawcett, T.', 2006, 'An introduction to ROC analysis', 'Pattern Recognition Letters, 27(8), 861–874'),
 'saito': ('Saito, T., & Rehmsmeier, M.', 2015, 'The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets', 'PLoS ONE, 10(3), e0118432'),
 'ridge': ('Hoerl, A. E., & Kennard, R. W.', 1970, 'Ridge regression: Biased estimation for nonorthogonal problems', 'Technometrics, 12(1), 55–67'),
 'lasso': ('Tibshirani, R.', 1996, 'Regression shrinkage and selection via the lasso', 'Journal of the Royal Statistical Society B, 58(1), 267–288'),
 'stone': ('Stone, M.', 1974, 'Cross-validatory choice and assessment of statistical predictions', 'Journal of the Royal Statistical Society B, 36(2), 111–147'),
 'kohavi': ('Kohavi, R.', 1995, 'A study of cross-validation and bootstrap for accuracy estimation and model selection', 'IJCAI 1995, 1137–1145'),
 'cawley': ('Cawley, G. C., & Talbot, N. L. C.', 2010, 'On over-fitting in model selection and subsequent selection bias in performance evaluation', 'Journal of Machine Learning Research, 11, 2079–2107'),
 'rosenblatt': ('Rosenblatt, F.', 1958, 'The perceptron: A probabilistic model for information storage and organization in the brain', 'Psychological Review, 65(6), 386–408'),
 'novikoff': ('Novikoff, A. B. J.', 1962, 'On convergence proofs on perceptrons', 'Symposium on the Mathematical Theory of Automata, 12, 615–622'),
 'minsky': ('Minsky, M., & Papert, S.', 1969, 'Perceptrons', 'MIT Press'),
 'cox': ('Cox, D. R.', 1958, 'The regression analysis of binary sequences', 'Journal of the Royal Statistical Society B, 20(2), 215–242'),
 'cart': ('Breiman, L., Friedman, J., Olshen, R., & Stone, C.', 1984, 'Classification and Regression Trees', 'Wadsworth'),
 'bagging': ('Breiman, L.', 1996, 'Bagging predictors', 'Machine Learning, 24, 123–140'),
 'rf': ('Breiman, L.', 2001, 'Random forests', 'Machine Learning, 45, 5–32'),
 'adaboost': ('Freund, Y., & Schapire, R. E.', 1997, 'A decision-theoretic generalization of on-line learning and an application to boosting', 'Journal of Computer and System Sciences, 55(1), 119–139'),
 'gbm': ('Friedman, J. H.', 2001, 'Greedy function approximation: A gradient boosting machine', 'Annals of Statistics, 29(5), 1189–1232'),
 'stacking': ('Wolpert, D. H.', 1992, 'Stacked generalization', 'Neural Networks, 5(2), 241–259'),
 'imb': ('He, H., & Garcia, E. A.', 2009, 'Learning from imbalanced data', 'IEEE Transactions on Knowledge and Data Engineering, 21(9), 1263–1284'),
 'elkan': ('Elkan, C.', 2001, 'The foundations of cost-sensitive learning', 'IJCAI 2001, 973–978'),
 'smote': ('Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P.', 2002, 'SMOTE: Synthetic minority over-sampling technique', 'Journal of Artificial Intelligence Research, 16, 321–357'),
 'shift': ('Quiñonero-Candela, J., Sugiyama, M., Schwaighofer, A., & Lawrence, N. D. (Eds.)', 2009, 'Dataset Shift in Machine Learning', 'MIT Press'),
 'craven': ('Craven, M. W., & Shavlik, J. W.', 1996, 'Extracting tree-structured representations of trained networks', 'Advances in Neural Information Processing Systems 8, 24–30'),
 'debt': ('Sculley, D. et al.', 2015, 'Hidden technical debt in machine learning systems', 'Advances in Neural Information Processing Systems 28, 2503–2511'),
 'leak': ('Kaufman, S., Rosset, S., Perlich, C., & Stitelman, O.', 2012, 'Leakage in data mining: Formulation, detection, and avoidance', 'ACM Transactions on Knowledge Discovery from Data, 6(4), 15'),
 'tukey': ('Tukey, J. W.', 1977, 'Exploratory Data Analysis', 'Addison-Wesley'),
 'iforest': ('Liu, F. T., Ting, K. M., & Zhou, Z.-H.', 2008, 'Isolation forest', 'IEEE ICDM 2008, 413–422'),
 'lof': ('Breunig, M. M., Kriegel, H.-P., Ng, R. T., & Sander, J.', 2000, 'LOF: Identifying density-based local outliers', 'ACM SIGMOD 2000, 93–104'),
 'phish': ('Abdelhamid, N., Ayesh, A., & Thabtah, F.', 2014, 'Phishing detection based associative classification data mining', 'Expert Systems with Applications, 41(13), 5948–5959'),
 'lloyd': ('Lloyd, S. P.', 1982, 'Least squares quantization in PCM', 'IEEE Transactions on Information Theory, 28(2), 129–137'),
 'kpp': ('Arthur, D., & Vassilvitskii, S.', 2007, 'k-means++: The advantages of careful seeding', 'ACM-SIAM SODA 2007, 1027–1035'),
 'silh': ('Rousseeuw, P. J.', 1987, 'Silhouettes: A graphical aid to the interpretation and validation of cluster analysis', 'Journal of Computational and Applied Mathematics, 20, 53–65'),
 'ari': ('Hubert, L., & Arabie, P.', 1985, 'Comparing partitions', 'Journal of Classification, 2, 193–218'),
 'pearson': ('Pearson, K.', 1901, 'On lines and planes of closest fit to systems of points in space', 'Philosophical Magazine, 2(11), 559–572'),
 'hotelling': ('Hotelling, H.', 1933, 'Analysis of a complex of statistical variables into principal components', 'Journal of Educational Psychology, 24(6), 417–441'),
 'sutton': ('Sutton, R. S., & Barto, A. G.', 2018, 'Reinforcement Learning: An Introduction (2nd ed.)', 'MIT Press'),
 'qlearn': ('Watkins, C. J. C. H., & Dayan, P.', 1992, 'Q-learning', 'Machine Learning, 8, 279–292'),
 'bellman': ('Bellman, R.', 1957, 'Dynamic Programming', 'Princeton University Press'),
 'backprop': ('Rumelhart, D. E., Hinton, G. E., & Williams, R. J.', 1986, 'Learning representations by back-propagating errors', 'Nature, 323, 533–536'),
 'autoenc': ('Hinton, G. E., & Salakhutdinov, R. R.', 2006, 'Reducing the dimensionality of data with neural networks', 'Science, 313(5786), 504–507'),
 'lstm': ('Hochreiter, S., & Schmidhuber, J.', 1997, 'Long short-term memory', 'Neural Computation, 9(8), 1735–1780'),
}

# 각 이론 노트: (제목, 말로 먼저, 식, 근거·함정, 참고 문헌 키들)
# 각 모델 카드: (모델, scikit-learn 이름, 핵심 설정(기본값), 배우는 것, 강점, 약점)
# 각 결과표: (제목, 머리줄, 행들, 해설)
T = {}

T[1] = dict(
 notes=[('학습 = 평균 손실을 가장 작게 만드는 숫자 찾기', '모델이 “배운다”는 말은, 훈련 데이터에서 틀린 정도의 평균(경험적 위험)을 가장 작게 만드는 가중치를 찾는다는 뜻입니다.', 'ŵ = argmin_w (1/n) Σᵢ L(yᵢ, f(xᵢ; w))', '경험적 위험이 작아도 처음 보는 데이터의 위험이 작다는 보장은 없습니다. 이 차이(일반화 오차)를 재려고 3·4층에서 시험 데이터와 교차검증을 씁니다.', ['erm', 'esl']),
        ('학습률이 2를 넘으면 왜 발산하나', '손실이 L(w) = ½·a·w² 모양이면 기울기는 a·w입니다. 한 걸음 뒤 w는 (1 − η·a)배가 되므로, 이 배수의 크기가 1보다 작아야 바닥으로 다가갑니다.', '|1 − η·a| < 1  ⇔  0 < η < 2/a', '이 페이지의 그릇은 a = 1이라 경계가 2.0입니다. 실제 모델에서는 가장 가파른 방향의 곡률이 a 역할을 하므로, 손실이 폭발하면 학습률부터 낮춥니다.', ['goodfellow']),
        ('확률적 경사하강과 Adam', '데이터 전체가 아니라 일부(배치)로 기울기를 어림해 더 자주 걷는 방법이 확률적 경사하강입니다. Adam은 축마다 지난 기울기의 크기를 기억해 걸음 크기를 따로 맞춥니다.', 'w ← w − η · m̂ / (√v̂ + ε)', '배치로 어림한 기울기는 흔들리지만, 걸음 크기를 점점 줄이면 바닥 근처로 모인다는 것이 확률적 근사의 출발점입니다.', ['robbins', 'adam'])],
 models=[('선형 회귀', 'LinearRegression', 'fit_intercept=True', '가중치·절편 (정규방정식으로 한 번에 풂)', '빠르고 해석이 쉬움', '곡선 관계를 못 따라감'),
         ('확률적 경사하강 분류기', 'SGDClassifier', "loss='hinge', learning_rate='optimal', eta0=0.01", '가중치를 걸음마다 고침', '데이터가 커도 돌아감', '학습률·반복 수에 민감'),
         ('딥러닝 최적화기', 'torch.optim.Adam', 'lr=0.001, betas=(0.9, 0.999)', '축마다 걸음 크기 조절', '대부분의 신경망 기본값', '규제와 함께 써야 일반화가 좋아짐')],
 real=[('강의안 예제 재계산: 손실 w², 출발 w = 3에서 걸음별 w', ['학습률', '배수 (1 − 2η)', '10걸음 뒤 w', '해석'],
        [['0.05', '0.9', '1.05', '바닥(0)에 아직 못 닿음'], ['0.3', '0.4', '0.0003', '7걸음이면 거의 바닥 (3 × 0.4⁷ ≈ 0.005)'], ['1.05', '−1.1', '7.78', '부호가 바뀌며 커짐 → 발산']],
        '강의안의 “0.05는 1.05에 머묾, 0.3은 7걸음에 도착, 1.05는 7.8로 발산”과 같은 값입니다. 손실이 w²이면 a = 2라서 경계는 η < 1입니다.')],
 refs=['erm', 'goodfellow', 'robbins', 'adam', 'esl'])

T[2] = dict(
 notes=[('KNN의 이론적 근거', '데이터가 충분히 많으면, 가장 가까운 한 이웃의 답을 따르는 규칙도 오류율이 “가능한 최선(베이즈 오류)”의 두 배를 넘지 않는다는 결과가 있습니다.', '오류(1-NN) ≤ 2 × 베이즈 오류  (표본이 무한히 많을 때)', '데이터가 적고 측정값이 많으면 이 보장은 약해집니다. 그래서 K와 표준화를 교차검증으로 확인합니다.', ['coverhart']),
        ('SVM은 가장 넓은 길을 낸다', '두 무리를 가르는 직선이 여럿이면, 가장 가까운 점들(서포트 벡터)과의 간격이 가장 넓은 직선을 고릅니다. 간격이 넓을수록 새 데이터에 덜 흔들린다는 생각입니다.', 'min ½‖w‖² + C Σ ξᵢ   조건: yᵢ(w·xᵢ + b) ≥ 1 − ξᵢ', 'C가 크면 훈련 데이터를 더 맞추려 하고(과적합 위험), 작으면 간격을 넓게 둡니다. 곡선 경계는 커널(RBF)로 만듭니다.', ['svm']),
        ('최소제곱 회귀', '회귀는 실제값과 예측값 차이의 제곱합이 가장 작은 직선을 찾습니다. 제곱을 쓰면 위아래 오차가 서로 지워지지 않고, 해를 식 하나로 구할 수 있습니다.', 'min Σ (yᵢ − ŷᵢ)²,  ŷ = w·x + b', '제곱 때문에 큰 오차 하나가 직선을 크게 끌어당깁니다(이상치 민감). 3층의 MAE·RMSE와 함께 봅니다.', ['esl', 'islr'])],
 models=[('K-최근접 이웃 분류', 'KNeighborsClassifier', 'n_neighbors=5, metric=유클리드', '훈련 데이터 자체를 저장', '단순, 경계 모양 자유', '표준화 필수, 축이 많으면 약함'),
         ('서포트 벡터 분류', 'SVC', "C=1.0, kernel='rbf', gamma='scale'", '서포트 벡터와 그 가중치', '작은 데이터에서 강함', '확률 해석이 약하고 대용량에 느림'),
         ('선형 회귀', 'LinearRegression', '—', '가중치·절편', '해석 쉬움', '곡선은 축을 만들어야 함'),
         ('K-최근접 이웃 회귀', 'KNeighborsRegressor', 'n_neighbors=5', '이웃의 평균', '곡선을 자연스럽게', '훈련 범위 밖을 못 맞힘')],
 real=[('도미 vs 농어 91마리, (길이, 무게) · 층화 5겹 교차검증 정확도', ['모델', '평균', '흔들림(표준편차)'],
        [['전부 농어라고 찍기', '0.615', '—'], ['KNN (K=5, 원래 눈금)', '0.747', '0.030'], ['KNN (K=5, 표준화)', '0.846', '0.065'], ['SVC RBF (표준화)', '0.812', '0.068'], ['의사결정나무 (깊이 3)', '0.791', '0.026'], ['SVC 직선 (표준화)', '0.649', '0.023'], ['로지스틱 회귀 (표준화)', '0.605', '0.062']],
        '표준화만으로 KNN이 0.747 → 0.846이 됩니다. 직선 경계(SVC 직선·로지스틱)는 찍기 수준에 머뭅니다. 길이·무게 평면에서 두 종이 직선으로 갈리지 않기 때문입니다. 강의안의 KNN 83%·SVC 81%와는 나누는 방식이 달라 소수점이 조금 다릅니다.'),
       ('농어 56마리 무게 회귀 · 훈련 42 / 시험 14 · 시험 R²', ['모델', '시험 R²'],
        [['평균으로 찍기', '−0.055'], ['선형 (길이)', '0.825'], ['다항 (길이², 길이)', '0.978'], ['KNN 회귀 (K=5)', '0.993']],
        '선형 직선은 무게 ≈ 39.0 × 길이 − 709.0이라 15cm 농어를 −124g으로 예측합니다. KNN 회귀는 시험 R²가 가장 높지만 50cm·100cm 농어를 모두 1,010g으로 답합니다(외삽 불가).')],
 refs=['coverhart', 'svm', 'esl', 'islr', 'sklearn'])

T[3] = dict(
 notes=[('F1은 왜 조화평균인가', '정밀도와 재현율 중 한쪽만 높고 다른 쪽이 낮으면, 산술평균은 높게 나오지만 조화평균은 낮은 쪽에 끌려갑니다. 둘 다 높아야 F1이 높습니다.', 'F1 = 2PR/(P + R),  예: P = 1.0, R = 0.1 → 산술평균 0.55, F1 0.18', '불균형 데이터에서 “찾고 싶은 쪽”을 양성으로 정해야 F1이 뜻을 가집니다.', ['fawcett']),
        ('AUC는 줄 세우기 확률이다', '양성 하나와 음성 하나를 무작위로 뽑았을 때 양성의 점수가 더 높을 확률이 AUC입니다(맨-휘트니 통계량과 같음).', 'AUC = P(점수(양성) > 점수(음성))', '양성이 아주 드물면 ROC는 낙관적으로 보입니다. 이때는 정밀도-재현율 곡선을 함께 봅니다.', ['hanley', 'fawcett', 'saito']),
        ('회귀 성적표: MAE · RMSE · R² · 수정 R²', 'MAE는 평균 몇 g 틀리나, RMSE는 큰 실수에 더 벌점을 준 오차, R²는 평균으로 찍기보다 오차를 얼마나 줄였나입니다.', 'R² = 1 − SSE/SST,  수정 R² = 1 − (1 − R²)(n − 1)/(n − k − 1)', 'RMSE ≥ MAE는 항상 성립합니다. 시험 데이터의 R²는 음수가 될 수 있습니다(평균보다 못함).', ['islr']),
        ('과적합과 규제(릿지·라쏘)', '특성이 데이터보다 많으면 모델이 훈련 데이터를 외웁니다. 가중치 크기에 벌점을 더하면 모델이 겸손해집니다.', '릿지: SSE + α Σ wⱼ²   라쏘: SSE + α Σ |wⱼ|', '라쏘는 일부 가중치를 정확히 0으로 만들어 특성 선택 효과가 있습니다. 규제 전에는 표준화가 필수입니다. 규제(regularization)와 정규화(normalization)는 다른 개념입니다.', ['ridge', 'lasso', 'esl'])],
 models=[('릿지 회귀', 'Ridge', 'alpha=1.0', '작게 눌린 가중치', '과적합 완화, 안정적', '특성을 없애지는 않음'),
         ('라쏘 회귀', 'Lasso', 'alpha=1.0', '일부가 0인 가중치', '특성 선택 효과', '상관 높은 특성 중 하나만 고름'),
         ('다항 특성', 'PolynomialFeatures', 'degree=2', '제곱·곱 항 만들기', '곡선을 선형 모델로', '차수가 높으면 특성 폭증'),
         ('지표 계산', 'classification_report · roc_auc_score', '—', '정밀도·재현율·F1·AUC', '한 번에 계산', '양성 번호를 꼭 확인')],
 real=[('농어 무게 회귀 · 길이·높이·두께 · 시험 14마리', ['모델', 'MAE (g)', 'RMSE (g)', '시험 R²'],
        [['평균으로 찍기', '291', '325', '−0.055'], ['선형 회귀', '78', '110', '0.880'], ['다항 회귀 (2차)', '33', '54', '0.971'], ['KNN 회귀 (K=5)', '25', '36', '0.987']],
        '평균 찍기 RMSE 325g은 강의안의 기준선과 같습니다. 모델의 RMSE는 “기준선보다 얼마나 줄였나”로 읽습니다.'),
       ('다항 차수를 올리면 · 훈련 42마리', ['차수', '특성 수', '훈련 R²', '시험 R²'],
        [['1', '3', '0.956', '0.88'], ['2', '9', '0.990', '0.97'], ['3', '19', '0.996', '0.94'], ['5', '55', '1.000', '−4.37']],
        '훈련 R²는 1.00으로 오르는데 시험 R²는 무너집니다. 강의안은 차수 5에서 −340이었습니다. 이 페이지는 표준화를 넣어 다시 돌려 −4.37이 나왔고, 결론(과적합)은 같습니다.'),
       ('같은 55개 특성에 규제를 더하면 · 시험 R²', ['alpha', '릿지', '라쏘', '라쏘가 0으로 만든 특성'],
        [['0.001', '0.956', '0.944', '2 / 55'], ['0.1', '0.983', '0.982', '42 / 55'], ['1', '0.979', '0.980', '47 / 55'], ['10', '0.972', '0.983', '48 / 55'], ['100', '0.962', '0.909', '52 / 55']],
        '강의안의 “릿지 alpha 0.1에서 0.983, 라쏘 alpha 10에서 0.983, 55개 중 48개를 0으로”가 그대로 재현됩니다. alpha는 실제로는 교차검증으로 고릅니다.')],
 refs=['fawcett', 'hanley', 'saito', 'ridge', 'lasso', 'islr', 'esl'])

T[4] = dict(
 notes=[('K겹 교차검증의 근거', '데이터를 K묶음으로 나눠 한 묶음씩 시험지로 쓰면, 모든 데이터가 한 번씩 평가에 쓰여 점수의 운이 줄어듭니다. 분류에서는 정답 비율을 맞춰 나누는(층화) 방식이 권장됩니다.', '교차검증 점수 = (1/K) Σₖ 점수ₖ', '작은 데이터에서는 5겹·10겹이 편향과 흔들림 사이의 무난한 선택으로 알려져 있습니다.', ['stone', 'kohavi']),
        ('고르기와 평가를 섞으면 점수가 부푼다', '여러 설정 중 교차검증 최고점을 고르면, 그 최고점 자체가 운 좋은 쪽으로 치우칩니다. 그래서 최종 성능은 고를 때 쓰지 않은 시험 데이터로 한 번만 잽니다.', '바깥 겹: 성능 평가 / 안쪽 겹: 설정 고르기 (중첩 교차검증)', '강의안의 “나눌 때마다 1등 K가 바뀐다”가 이 현상입니다.', ['cawley']),
        ('차원의 저주', '축이 늘면 점들 사이 거리가 모두 비슷하게 멀어져 “가까운 이웃”의 뜻이 흐려집니다. 같은 밀도를 유지하려면 데이터가 축 수에 따라 기하급수로 필요합니다.', '한 변 길이 r 안에 데이터 10%를 담으려면, d차원에서 r = 0.1^(1/d)  (d = 10 → r ≈ 0.79)', '측정값을 늘리기보다 뜻 있는 축을 만드는 것이 이 문제의 실용적 해법입니다.', ['esl'])],
 models=[('층화 K겹', 'StratifiedKFold', 'n_splits=5, shuffle=False', '정답 비율 유지한 묶음', '분류 평가 표준', '시간 순서 데이터에는 부적합'),
         ('교차검증 점수', 'cross_val_score', 'cv=5', '묶음별 점수 5개', '한 줄로 평가', '전처리는 파이프라인 안에 넣어야 누수가 없음'),
         ('격자 탐색', 'GridSearchCV', 'cv=5, refit=True', '최고 설정', '설정 고르기 자동화', '최고점은 낙관적 → 시험 데이터로 확인')],
 real=[('부품 90개 · 층화 5겹 교차검증 정확도 (축 × 모델)', ['입력 축', 'KNN (K=5)', '로지스틱', 'SVC 직선', '의사결정나무'],
        [['두께·지름 2개', '0.811', '0.733', '0.756', '0.756'], ['두께·지름 + 이탈도', '0.989', '1.000', '1.000', '1.000'], ['원자료 4개', '0.833', '0.722', '0.700', '0.856'], ['z값 4개', '0.833', '0.722', '0.700', '0.867']],
        '이탈도 축이 들어가면 네 모델 모두 0.99~1.00입니다. 원자료 4개를 z값으로 바꿔도 거의 같습니다. 단위 맞추기만으로는 부족하고, 네 이탈을 “거리 하나로 합치는” 설계가 핵심이었습니다. 실험판의 81.1%·100%·75.6%는 묶음을 번호 순서로 나눈 값이라 조금 다릅니다.')],
 refs=['stone', 'kohavi', 'cawley', 'esl', 'sklearn'])

T[5] = dict(
 notes=[('로지스틱 회귀 = 로그 오즈의 직선', '확률 p를 바로 직선으로 두면 0~1을 벗어납니다. 대신 오즈 p/(1 − p)의 로그를 직선으로 두면 어떤 값이든 시그모이드로 확률이 됩니다.', 'log(p/(1 − p)) = w·x + b,   오즈비 = e^w', '계수 w는 “x가 1 늘 때 오즈가 e^w배”라고 읽습니다. 축의 단위에 따라 크기가 바뀌므로 비교하려면 표준화합니다.', ['cox', 'islr']),
        ('로그 손실 = 최대우도', '정답에 준 확률의 로그를 평균해 음수를 붙인 것이 로그 손실입니다. 이것을 최소화하는 것은 데이터가 나올 가능성(우도)을 최대화하는 것과 같습니다.', '로그 손실 = −(1/n) Σ [y log p + (1 − y) log(1 − p)]', '자신 있게 틀리면(p ≈ 0인데 정답 1) 벌점이 무한히 커집니다. 그래서 확률을 내는 모델 비교에 씁니다.', ['goodfellow']),
        ('CART: 지니와 엔트로피', '나무는 매번 “나눈 뒤 섞임이 가장 많이 줄어드는 질문”을 고릅니다. 섞임은 지니 또는 엔트로피로 잽니다.', '지니 = 1 − Σ pₖ²,   엔트로피 = −Σ pₖ log₂ pₖ', '두 기준은 대부분 같은 질문을 고릅니다. 깊이 제한·가지치기가 없으면 과적합하기 쉽습니다.', ['cart'])],
 models=[('로지스틱 회귀', 'LogisticRegression', "C=1.0 (L2 규제), solver='lbfgs'", '가중치와 절편 → 확률', '확률과 오즈비로 설명', '경계가 직선'),
         ('의사결정나무', 'DecisionTreeClassifier', "criterion='gini', max_depth=None", '질문(특성·기준값)의 나무', '규칙으로 옮기기 쉬움', '깊으면 과적합, 데이터에 민감')],
 real=[('부품 90개 · 이탈도 하나로 로지스틱 회귀 (규제 거의 없음)', ['항목', '값', '읽는 법'],
        [['기울기 w', '14.63', '이탈도 0.1 증가 → 불량 오즈 e^1.463 ≈ 4.3배'], ['절편 b', '−22.44', '—'], ['확률 0.5 경계', '1.53', '22.44 ÷ 14.63, 정상 최댓값 1.08과 불량 최솟값 2.00 사이']],
        '실험판에서 손으로 맞춘 “가운데 c”가 모델이 스스로 찾은 경계 1.53과 같은 자리입니다.'),
       ('원자료 4개로만 나무를 키우면 (깊이 2)', ['항목', '결과'],
        [['첫 질문', '높이 ≤ 12.36'], ['둘째 질문', '높이 ≤ 11.85'], ['5겹 교차검증 정확도', '0.800 (이탈도 질문 하나는 1.000)']],
        '원자료만 주면 나무는 “높이” 한 축에서만 질문합니다. 네 방향 이탈을 합친 축이 있어야 질문 하나로 끝납니다.'),
       ('7종 생선 159마리 · 다항 로지스틱 회귀', ['입력', '5겹 교차검증 정확도'], [['무게·길이 두 가지·높이·폭 (표준화)', '0.818 ± 0.031']], '어종이 7개여도 로지스틱은 종마다 확률을 내는 방식(소프트맥스)으로 확장됩니다.')],
 refs=['cox', 'cart', 'islr', 'goodfellow', 'sklearn'])

T[6] = dict(
 notes=[('편향–분산 분해', '시험 오차는 “모델이 늘 어긋나는 정도(편향)”와 “데이터가 바뀔 때 흔들리는 정도(분산)”와 줄일 수 없는 잡음으로 나뉩니다.', '기대 오차 = 편향² + 분산 + 잡음', '배깅은 분산을, 부스팅은 편향을 주로 줄입니다. 그래서 흔들리는 깊은 나무에는 배깅, 약한 얕은 나무에는 부스팅이 어울립니다.', ['esl']),
        ('배깅과 랜덤 포레스트', '데이터를 중복 허용으로 다시 뽑아 같은 모델을 여러 개 학습시키고 평균합니다. 랜덤 포레스트는 질문할 특성도 무작위로 골라 나무끼리 덜 닮게 만듭니다.', '분산(평균) = ρσ² + (1 − ρ)σ²/B   (ρ: 나무끼리 상관, B: 나무 수)', '나무 수 B를 늘려도 ρσ²는 남습니다. 서로 덜 닮게 만드는 것이 핵심인 이유입니다.', ['bagging', 'rf']),
        ('부스팅과 스태킹', '부스팅은 앞 모델이 틀린 곳에 무게를 두거나(AdaBoost) 남은 오차를 다음 모델이 배우게(그래디언트 부스팅) 합니다. 스태킹은 여러 모델의 답을 입력으로 받는 “반장 모델”을 둡니다.', '그래디언트 부스팅: F_m(x) = F_{m−1}(x) + ν · h_m(x)', '스태킹의 반장은 조원이 보지 않은 데이터의 답(교차검증 예측)으로 배워야 누수가 없습니다.', ['adaboost', 'gbm', 'stacking']),
        ('다수결 계산의 가정', '모델 n개가 서로 독립으로 각각 p > 0.5의 확률로 맞히면, 다수결은 n이 늘수록 더 정확해집니다(콩도르세 배심원 정리). 실제 모델은 같은 데이터로 배워 독립이 아니라서 이득이 줄어듭니다.', 'P(다수결 정답) = Σ_{k > n/2} C(n, k) pᵏ (1 − p)ⁿ⁻ᵏ', '실험판의 78.4%는 독립을 가정한 계산값입니다. 실제 이득은 아래 결과표로 확인합니다.', ['esl'])],
 models=[('랜덤 포레스트', 'RandomForestClassifier', "n_estimators=100, max_features='sqrt'", '서로 덜 닮은 나무 여러 그루', '튜닝 없이도 무난', '해석이 어렵고 무거움'),
         ('그래디언트 부스팅', 'GradientBoostingClassifier', 'n_estimators=100, learning_rate=0.1, max_depth=3', '오차를 차례로 메우는 얕은 나무들', '표 데이터에서 강함', '설정이 많고 과적합 주의'),
         ('보팅', 'VotingClassifier', "voting='hard'", '모델별 답의 다수결/확률 평균', '서로 다른 모델 섞기 쉬움', '같이 틀리면 효과 없음'),
         ('스태킹', 'StackingClassifier', 'cv=5, final_estimator=LogisticRegression', '조원 답을 보고 고르는 반장', '서로 다른 장점 결합', '느리고 누수 관리 필요')],
 real=[('7종 생선 159마리 · 5특성 · 층화 5겹 교차검증 정확도', ['모델', '평균', '흔들림'],
        [['의사결정나무', '0.749', '0.032'], ['AdaBoost (깊이 3 × 50)', '0.735', '0.060'], ['랜덤 포레스트 (나무 200)', '0.780', '0.034'], ['그래디언트 부스팅', '0.798', '0.028'], ['로지스틱 회귀 (단일)', '0.818', '0.031'], ['소프트 보팅 (로지스틱·KNN·SVC)', '0.861', '0.038'], ['스태킹 (조원 로지스틱·KNN·SVC, 반장 로지스틱)', '0.880', '0.038']],
        '나무끼리 합친 앙상블(랜덤 포레스트·부스팅)은 단일 로지스틱(0.818)을 넘지 못했습니다. 강의안의 0.77 → 0.79 → 0.82와 같은 결론입니다. 반면 계열이 다른 모델(선형·거리·커널)을 섞자 0.861·0.880으로 앞섰습니다. “다양한 모델을 섞을 때 앙상블이 이득”이라는 이론과 맞습니다.'),
       ('같은 데이터 · 격자 탐색 결과', ['탐색', '최고 설정', '교차검증 점수'],
        [['KNN의 K (1~29 홀수)', 'K = 1', '0.812'], ['SVC의 kernel × C', '직선, C = 100', '0.943']],
        'K = 1이 뽑힌 것은 159마리에 7종이라 종마다 데이터가 적기 때문입니다. 교차검증 최고점은 낙관적이므로 따로 떼어 둔 시험 데이터로 다시 확인합니다.')],
 refs=['esl', 'bagging', 'rf', 'adaboost', 'gbm', 'stacking', 'sklearn'])

T[7] = dict(
 notes=[('불균형 학습의 세 갈래', '드문 클래스를 다루는 방법은 데이터를 바꾸기(오버·언더샘플링), 손실을 바꾸기(클래스 가중치), 판정을 바꾸기(문턱 이동)로 나뉩니다. 이번 과제는 데이터를 바꾸는 방법을 금지했습니다.', '—', '데이터를 바꾸는 방법은 평가 데이터에 섞이면 누수가 됩니다(9층).', ['imb']),
        ('클래스 가중치의 계산', "class_weight='balanced'는 클래스마다 전체 수 ÷ (클래스 수 × 그 클래스 수)를 가중치로 씁니다. 드문 청구를 틀리면 그만큼 큰 벌점을 받습니다.", '가중치_c = n / (K · n_c)  →  청구 63,326 / (2 × 927) ≈ 34.16, 미청구 ≈ 0.507', '청구 한 건을 틀리는 벌점이 미청구 한 건의 약 67배가 됩니다. 클래스 비율과 같은 배수입니다.', ['imb', 'sklearn']),
        ('비용으로 정하는 문턱', '놓침(위음성)의 비용 C_FN과 헛경보(위양성)의 비용 C_FP가 다르면, 확률이 잘 맞는 모델에서 최적 문턱은 0.5가 아닙니다.', '청구라고 판정: p > C_FP / (C_FP + C_FN)', '예: 놓침이 헛경보보다 9배 비싸면 문턱 0.1. 문턱은 학습 데이터의 교차검증 확률로만 정합니다(과제 제약 4).', ['elkan'])],
 models=[('클래스 가중 로지스틱', 'LogisticRegression', "class_weight='balanced'", '드문 쪽에 큰 벌점', '증강 없이 불균형 대응', '확률이 위로 치우침 → 문턱 재조정'),
         ('클래스 가중 나무·숲', 'RandomForestClassifier', "class_weight='balanced'", '같은 원리', '범주형 많아도 무난', '희소 범주에 과적합 주의'),
         ('정밀도-재현율 곡선', 'precision_recall_curve · average_precision_score', '—', '문턱별 정밀도·재현율', '불균형에서 ROC보다 정직', '양성 비율이 기준선')],
 real=[('과제 데이터 사실 확인 (원본 파일을 직접 열어 센 값)', ['항목', '값'],
        [['크기', '63,326행 × 11열'], ['청구(Yes) / 미청구(No)', '927건 / 62,399건 (1.46%)'], ['Gender 결측', '45,107건 (71.23%)'], ['Age = 118', '984건 (최댓값, 같은 값이 반복 → 입력 기본값 의심)'], ['Duration < 0', '5건'], ['Net Sales < 0', '678건 (환불 등 업무 의미 확인 필요)']],
        '모델 점수는 중간 과제의 답이 되므로 싣지 않습니다. 위 사실은 과제 안내의 “착수 전 본인 코드로 다시 확인”에 해당합니다. 음수·118세가 오류인지 업무상 있을 수 있는 값인지는 각자 근거를 들어 정합니다.')],
 refs=['imb', 'elkan', 'saito', 'sklearn'])

T[8] = dict(
 notes=[('데이터셋 이동', '학습 때와 배포 때 입력 분포가 달라지면(공변량 이동), 같은 모델이라도 문턱의 뜻과 성능이 바뀝니다.', 'P_학습(x) ≠ P_배포(x)  (P(y | x)는 같다고 가정해도)', '배포 뒤에도 입력 분포와 재현율을 주기적으로 재는 이유입니다.', ['shift']),
        ('대리모델과 충실도', '어려운 모델의 답을 정답 삼아 단순한 모델(얕은 나무)을 학습시키면, 그 나무의 질문을 규칙으로 옮길 수 있습니다. 얼마나 같은 답을 내는지(충실도)를 꼭 잽니다.', '충실도 = (1/n) Σ 1[대리모델(xᵢ) = 원래 모델(xᵢ)]', '충실도가 낮으면 규칙이 원래 모델을 설명하지 못합니다. 아래 결과표처럼 좋은 축이 있으면 충실도가 크게 오릅니다.', ['craven']),
        ('학습–서빙 불일치와 기술 부채', '모델 파일만 옮기고 전처리 규칙·사전·문턱을 빠뜨리면 같은 입력에 다른 답이 나옵니다. ML 시스템의 부채 대부분은 모델 밖의 연결부에서 생긴다는 지적이 있습니다.', '배포 묶음 = 가중치 + 전처리 기준값 + 인코딩 사전 + 문턱 + 버전', '버전과 기준값을 함께 기록해야 6개월 뒤에도 같은 판정을 재현할 수 있습니다.', ['debt'])],
 models=[('대리모델 나무', 'DecisionTreeClassifier', 'max_depth=2~4', '원래 모델의 답을 흉내 낸 질문', '규칙으로 옮기기 쉬움', '충실도를 재야 함'),
         ('모델 → 자바스크립트', 'm2cgen (외부 라이브러리)', '—', '예측식을 코드로 번역', '서버 없이 실행', '지원 모델에 제한'),
         ('브라우저 파이썬', 'Pyodide (외부)', '—', '브라우저에서 파이썬 실행', '원래 코드 재사용', '파일이 무겁고 첫 실행이 느림')],
 real=[('3범주 부품 150개 · SVM(RBF)을 얕은 나무로 흉내 내기 (훈련 105 / 시험 45)', ['대리모델', '충실도 (시험)', '시험 정확도'],
        [['SVM (RBF, C=10) 자체', '—', '1.000'], ['나무 깊이 2 · 원자료 4개', '0.622', '0.622'], ['나무 깊이 3 · 원자료 4개', '0.689', '0.689'], ['나무 깊이 4 · 원자료 4개', '0.800', '0.800'], ['나무 깊이 2 · 원자료 + 이탈도', '1.000', '1.000']],
        '원자료만으로는 깊이 4에서도 충실도 0.80입니다. 이탈도 축을 주면 질문 두 개(이탈도 ≤ 1.52 → 정상, ≤ 4.13 → 불량, 그 위 → 판정오류)로 SVM과 똑같은 답을 냅니다. 품질검사 대시보드의 문턱 1.54·4.15와 같은 자리입니다.')],
 refs=['shift', 'craven', 'debt'])

T[9] = dict(
 notes=[('정보 누수', '평가 시점에는 알 수 없는 정보(평가 데이터의 분포, 정답과 얽힌 열)가 학습에 섞이면 점수가 부풀고 배포에서 무너집니다.', '나누기 → (학습 데이터로만) 전처리·증강·선택 → 학습 → 평가', '전처리·증강·특성 선택을 모두 파이프라인 안에 넣어 교차검증 묶음마다 다시 맞추는 것이 기본 방어입니다.', ['leak']),
        ('SMOTE의 원리', '소수 클래스의 한 점과 그 이웃 사이 선분 위에 새 점을 찍어 늘립니다.', 'x_new = xᵢ + λ (x_이웃 − xᵢ),  λ ~ 균등(0, 1)', '값이 −1·0·1뿐인 범주형 단서에서는 0.37 같은 “있을 수 없는 값”이 생깁니다. 범주형에는 SMOTENC 같은 변형을 검토합니다.', ['smote']),
        ('IQR 규칙과 다변량 이상탐지', '상자그림 규칙은 Q1 − 1.5·IQR과 Q3 + 1.5·IQR 밖을 표시합니다. 여러 변수의 조합은 빨리 고립되는 점(Isolation Forest)이나 이웃보다 성긴 점(LOF)으로 찾습니다.', '울타리 = [Q1 − 1.5·IQR, Q3 + 1.5·IQR]', 'IQR 규칙은 연속형·대칭에 가까운 분포를 가정합니다.', ['tukey', 'iforest', 'lof'])],
 models=[('SMOTE', 'imblearn.over_sampling.SMOTE (외부)', 'k_neighbors=5', '소수 클래스 합성 점', '소수 클래스 늘리기', '범주형·누수에 주의'),
         ('파이프라인(증강 포함)', 'imblearn.pipeline.Pipeline (외부)', '—', '묶음마다 증강을 다시', '교차검증 누수 방지', '외부 라이브러리 필요'),
         ('그래디언트 부스팅', 'GradientBoostingClassifier', 'n_estimators=100', '오차를 메우는 나무들', '올바른 절차에서 1위', '느림')],
 real=[('강의안 보고값 (Website Phishing 1,353행 · 평가 271행)', ['모델', 'SMOTE 먼저 → 나누기', '나누기 → 학습용에만 SMOTE'],
        [['GradientBoosting', '0.9313', '0.9188'], ['RandomForest', '0.9431', '0.8967'], ['AdaBoost', '0.7370', '강의안 표에 없음']],
        '이 표는 강의안의 보고값이며 이 페이지에서 다시 돌리지 않았습니다. 같은 데이터에서 중복 629행(46%), 라벨 충돌 48개 조합이 함께 보고되었습니다.')],
 refs=['leak', 'smote', 'tukey', 'iforest', 'lof', 'phish'])

T[10] = dict(
 notes=[('K-평균의 목적함수', 'K-평균은 각 점과 자기 무리 중심 사이 거리 제곱의 합(SSE, 관성)을 줄이는 방향으로 배정과 중심 이동을 번갈아 합니다. 매 단계 SSE가 줄거나 그대로라 반드시 멈춥니다.', 'min Σⱼ Σ_{x ∈ Cⱼ} ‖x − μⱼ‖²', '멈춘 곳이 가장 좋은 답이라는 보장은 없습니다. 그래서 첫 중심을 똑똑하게 고르고(k-means++), 여러 번 시작합니다(n_init).', ['lloyd', 'kpp']),
        ('실루엣과 ARI', '실루엣은 점마다 내 무리 평균 거리 a와 가장 가까운 옆 무리 평균 거리 b로 계산합니다. ARI는 찾은 무리가 실제 이름표와 얼마나 같은지를 우연 수준(0)에서 완전 일치(1)까지로 잽니다.', 's = (b − a) / max(a, b),   ARI: 0 = 우연 수준, 1 = 완전 일치', '실루엣은 이름표 없이 쓰고, ARI는 이름표가 있을 때 사후 점검에 씁니다.', ['silh', 'ari']),
        ('PCA = 공분산의 고유분해', '표준화한 데이터의 공분산 행렬을 고유분해하면, 고유벡터가 퍼짐이 큰 방향(주성분), 고유값이 그 방향의 분산입니다.', 'Σ v = λ v,   설명 비율ₖ = λₖ / Σ λ', '주성분은 원래 축의 가중합이라, 가중치(적재값)를 보고 “크기 축”, “통통함 축”처럼 해석합니다.', ['pearson', 'hotelling'])],
 models=[('K-평균', 'KMeans', "n_clusters=8, init='k-means++', n_init='auto'", '중심 k개', '빠르고 단순', '둥근 무리 가정, k를 정해야 함'),
         ('주성분 분석', 'PCA', 'n_components=None', '주성분 방향과 분산', '시각화·잡음 줄이기', '직선 방향만'),
         ('실루엣 점수', 'silhouette_score', '—', '갈림 정도', '이름표 없이 평가', '계산량 n²')],
 real=[('Fish Market 159마리 · 측정값 6개 표준화 · KMeans(n_init=10)', ['k', 'SSE (관성)', '실루엣', 'ARI (실제 어종과 일치)'],
        [['2', '345.1', '0.553', '0.141'], ['3', '249.8', '0.447', '0.146'], ['4', '176.0', '0.464', '0.177'], ['5', '131.5', '0.444', '0.198'], ['6', '96.5', '0.498', '0.324'], ['7', '75.0', '0.462', '0.307']],
        '여섯 축을 모두 쓰면 실루엣은 k = 2에서 가장 높습니다(작은 생선 / 큰 생선). 실험판(길이·높이 두 축)에서는 k = 3이 가장 높았습니다. 무엇으로 묶느냐(축 선택)가 결론을 바꿉니다. ARI가 0.33 이하라 크기로 뭉친 무리는 어종과 잘 일치하지 않습니다.'),
       ('같은 데이터 · PCA', ['주성분', '설명 비율', '적재값으로 본 뜻'],
        [['PC1', '87.8%', '무게·길이 셋·높이·폭이 모두 약 0.34~0.43 → “전체 크기” 축'], ['PC2', '8.5%', '높이 +0.84, 길이 −0.20~−0.34 → “길이에 비해 통통한가” 축'], ['PC3~PC6', '3.6%', '나머지']],
        '두 축이 96.3%를 담습니다. 길이 세 가지가 거의 같은 정보라서 여섯 축이 사실상 두 축으로 접힙니다.')],
 refs=['lloyd', 'kpp', 'silh', 'ari', 'pearson', 'hotelling', 'sklearn'])

T[11] = dict(
 notes=[('마르코프 결정 과정(MDP)', '강화학습 문제는 상태 S, 행동 A, 상태 전이 P, 보상 R, 할인율 γ로 적습니다. 목표는 앞으로 받을 할인된 보상 합의 기댓값을 가장 크게 하는 정책 π를 찾는 것입니다.', 'G_t = r_{t+1} + γ r_{t+2} + γ² r_{t+3} + …', '밴딧은 상태가 하나뿐인 가장 단순한 MDP입니다.', ['sutton']),
        ('벨만 방정식과 Q-러닝', '지금 행동의 가치는 “받은 보상 + 다음 상태에서 가장 좋은 행동의 가치”로 쪼갤 수 있습니다(벨만). Q-러닝은 이 관계를 표본 하나씩으로 고쳐 갑니다.', 'Q(s, a) ← Q(s, a) + α [ r + γ max_{a′} Q(s′, a′) − Q(s, a) ]', '조건(모든 상태·행동을 충분히 방문, 학습률 감소)을 만족하면 최적 Q로 수렴한다는 결과가 있습니다.', ['bellman', 'qlearn']),
        ('탐험–활용과 낙관적 초기화', 'ε-탐욕은 확률 ε로 무작위 행동을 합니다. 기대값을 높게 시작하면 안 가 본 행동이 좋아 보여 초반에 저절로 탐험합니다.', '행동 = 확률 ε: 무작위 / 확률 1 − ε: argmax_a Q(a)', 'ε = 0에 기대 0으로 시작하면 첫 행동에 갇힐 수 있습니다(아래 결과표).', ['sutton'])],
 models=[('강화학습 환경', 'gymnasium (외부)', '—', '상태·보상을 주는 시뮬레이터', '표준 실험 환경', '현실과 차이'),
         ('정책 학습', 'stable-baselines3 PPO·DQN (외부)', '—', '정책·가치 신경망', '복잡한 제어', '시행착오가 매우 많이 필요'),
         ('밴딧', '직접 구현(이 페이지)', 'ε, 초기 Q', '행동별 평균 보상', '광고·추천 실험에 바로 적용', '상태(문맥)가 없음')],
 real=[('꽃 네 송이(꿀 확률 0.30·0.50·0.40·0.75) · 300번 비행 · 2,000번 반복 평균', ['설정', '평균 꿀 (300번 중)', '라벤더에 간 비율'],
        [['기대 0 시작 · ε = 0', '90.0', '0.0%'], ['기대 0 시작 · ε = 0.01', '127.3', '22.4%'], ['기대 0 시작 · ε = 0.1', '195.3', '71.5%'], ['기대 0 시작 · ε = 0.3', '194.3', '70.4%'], ['낙관 시작 · ε = 0', '191.5', '66.4%'], ['낙관 시작 · ε = 0.1', '206.0', '80.0%'], ['낙관 시작 · ε = 0.3', '196.5', '72.2%'], ['(이론상 최고: 늘 라벤더)', '225.0', '100%']],
        '기대 0·ε = 0이면 첫 꽃(민들레)에만 머물러 꿀이 0.30 × 300 = 90방울입니다. 모험이 너무 많아도(ε = 0.3) 좋은 꽃을 덜 써서 손해입니다. 낙관 시작 + ε = 0.1이 이 실험에서 가장 좋았습니다. 실험판은 난수 한 번이라 이 평균과 다를 수 있습니다.')],
 refs=['sutton', 'bellman', 'qlearn'])

T[12] = dict(
 notes=[('Z점수 규칙의 가정', '|Z| > 3 규칙은 분포가 종 모양(정규)일 때 약 0.27%만 밖에 있다는 성질에 기댑니다. 값이 0·1뿐인 변수에서는 이 해석이 성립하지 않습니다.', 'Z = (x − μ)/σ,  0·1 변수: σ = √(p(1 − p))', 'p = 155/1,353 ≈ 0.115 → σ ≈ 0.319 → 값 1의 Z ≈ 2.78.', ['tukey']),
        ('Isolation Forest의 점수', '무작위로 축과 기준값을 골라 자르기를 반복하면, 드문 점은 적은 횟수 만에 혼자 남습니다. 평균 경로 길이가 짧을수록 이상 점수가 1에 가깝습니다.', 's(x) = 2^(−E[h(x)] / c(n))', '0.5 근처면 평범, 1에 가까우면 이상 후보입니다. contamination은 “후보로 표시할 비율”일 뿐 진짜 이상 비율이 아닙니다.', ['iforest']),
        ('LOF와 라벨 충돌의 한계', 'LOF는 이웃들의 밀도에 비해 내 밀도가 얼마나 낮은지 비율로 잽니다. 같은 입력에 다른 정답이 붙은 데이터는 어떤 모델로도 넘을 수 없는 오류 하한을 만듭니다.', 'LOF ≈ 1: 이웃과 비슷 / LOF ≫ 1: 이상 후보', '라벨 충돌은 모델이 아니라 데이터 수집·정의를 고쳐야 줄어듭니다.', ['lof', 'esl'])],
 models=[('Isolation Forest', 'IsolationForest', "n_estimators=100, contamination='auto'", '고립 나무들', '빠르고 축 많아도 무난', '후보일 뿐, 이유 설명 약함'),
         ('LOF', 'LocalOutlierFactor', 'n_neighbors=20', '이웃 대비 밀도', '무리마다 밀도가 달라도 됨', '표준화 필수, 큰 데이터에 느림'),
         ('단변량 규칙', 'pandas quantile · std', '—', 'IQR 울타리·Z', '쉽고 설명이 쉬움', '조합을 못 봄')],
 real=[('Website Phishing의 “IP 주소 접속” 변수 (1,353곳 중 155곳이 1)', ['규칙', '계산', '이상치로 걸린 수'],
        [['상자그림(IQR)', 'Q1 = Q3 = 0 → IQR = 0 → 울타리 [0, 0]', '155곳'], ['Z점수 |Z| > 3', 'Z(1) = (1 − 0.115) ÷ 0.319 ≈ 2.78', '0곳'], ['의미로 판단', 'IP 접속 = 피싱 신호(입력 오류 아님)', '지우지 않음']],
        '강의안 보고값(155곳)을 식으로 다시 계산해 확인했습니다.')],
 refs=['tukey', 'iforest', 'lof', 'phish', 'esl'])

T[13] = dict(
 notes=[('퍼셉트론 수렴 정리', '두 무리가 간격(마진) γ 이상으로 직선 분리되고, 모든 점이 반지름 R 안에 있으면, 퍼셉트론은 많아야 (R/γ)²번 고친 뒤 멈춥니다.', '고친 횟수 ≤ (R / γ)²', '분리되지 않으면 이 보장이 사라지고 직선이 계속 흔들립니다. XOR처럼 직선으로 못 가르는 문제는 단층 퍼셉트론의 근본 한계입니다.', ['rosenblatt', 'novikoff', 'minsky']),
        ('다층 신경망과 역전파', '퍼셉트론을 층으로 쌓고 사이에 비선형 활성화(시그모이드·ReLU)를 넣으면 곡선 경계를 만듭니다. 오차를 출력에서 입력 쪽으로 연쇄법칙으로 나눠 주는 것이 역전파입니다.', '∂L/∂w = (∂L/∂a) · (∂a/∂z) · (∂z/∂w)', '층이 깊을수록 표현력은 커지지만 데이터·규제·학습률 관리가 더 중요해집니다.', ['backprop', 'goodfellow']),
        ('오토인코더와 그다음', '입력을 좁은 층으로 접었다가 다시 펴서 원래 입력과 같아지도록 배우면, 가운데 층이 데이터의 요약(비선형 차원 축소)이 됩니다. 순서가 있는 데이터는 LSTM 같은 순환 구조가 다룹니다(14층).', 'min ‖x − 복원(요약(x))‖²', '선형 활성화만 쓴 오토인코더는 PCA와 같은 공간을 찾습니다.', ['autoenc', 'lstm'])],
 models=[('퍼셉트론', 'Perceptron', 'eta0=1.0, max_iter=1000', '직선 하나', '가장 단순한 신경 단위', '분리 불가 데이터에서 흔들림'),
         ('다층 퍼셉트론', 'MLPClassifier', "hidden_layer_sizes=(100,), activation='relu', solver='adam'", '층별 가중치', '곡선 경계', '표준화·설정 민감'),
         ('오토인코더', 'MLPRegressor(X → X) 또는 딥러닝 도구', '좁은 가운데 층', '압축 표현', '비선형 축 줄이기', '해석이 어려움')],
 real=[('농어 56 vs 로치 20 · 층화 5겹 교차검증 정확도 (처음 보는 생선 기준)', ['모델 · 입력', '정확도'],
        [['많은 쪽(농어) 찍기', '0.737'], ['퍼셉트론 · 길이·무게', '0.552'], ['로지스틱 · 길이·무게', '0.723'], ['다층 신경망(16) · 길이·무게', '0.737'], ['퍼셉트론 · + 높이/길이 비율', '0.738'], ['다층 신경망(16) · + 높이/길이 비율', '0.842']],
        '길이·무게만으로는 층을 쌓아도 찍기(0.737)를 못 넘습니다. “통통함(높이/길이)” 축을 더하자 다층 신경망이 0.842가 됩니다. 실험판의 73.7%는 훈련 데이터로 잰 값이고, 이 표는 처음 보는 생선으로 잰 값입니다.')],
 refs=['rosenblatt', 'novikoff', 'minsky', 'backprop', 'autoenc', 'lstm', 'goodfellow'])


def bib(key):
    a, y, t, v = REFS[key]
    return '%s (%d). %s. %s.' % (a, y, t, v)
