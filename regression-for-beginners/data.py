"""data.py - every number in the video is computed here. Nothing on the board is typed by hand."""
import numpy as np, warnings
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
warnings.filterwarnings('ignore')
rmse = lambda a, b: float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))
# ---- 1 simple: rooms -> rent (hundreds)
x = np.array([1., 2., 3.]); y = np.array([2., 4., 5.]); DXs, DYs = x - x.mean(), y - y.mean()
TOP, BOT = float(DXs @ DYs), float(DXs @ DXs); W1 = TOP / BOT; B1 = float(y.mean() - W1 * x.mean()); PRED = W1 * x + B1; RES = y - PRED
SSE, SST = float(RES @ RES), float(DYs @ DYs); R2 = 1 - SSE / SST
# a bad first guess: w = 1, b = 1
GP = x + 1; GE = y - GP; GSSE = float(GE @ GE); GMSE = GSSE / 3; MSE1 = SSE / 3
# ---- 2 multiple: rooms, km from the centre -> rent
XM = np.array([[1., 2.], [2., 6.], [3., 2.], [4., 8.]]); YM = np.array([4., 4., 8., 7.]); MM = LinearRegression().fit(XM, YM)
# ---- 3 polynomial: cups of coffee -> focus score
cx = np.arange(5.); cy = np.array([1., 4., 5., 4., 1.]); CL = LinearRegression().fit(cx[:, None], cy); CP = LinearRegression().fit(np.c_[cx, cx ** 2], cy)
# ---- 4 overfitting: 10 noisy people to learn from, 30 new ones
from numpy.polynomial import Polynomial
def people(n, seed): r = np.random.default_rng(seed); a = np.sort(np.linspace(.1, 3.9, n) + r.uniform(-.12, .12, n)); return a, 1 + 4 * a - a ** 2 + r.normal(0, .5, n)
px, py = people(10, 2); qx, qy = people(30, 99); DEG = list(range(1, 10)); PM = {d: Polynomial.fit(px, py, d) for d in DEG}
CURVE = [(rmse(py, PM[d](px)), rmse(qy, PM[d](qx))) for d in DEG]; PW9 = PM[9].convert().coef; PW2 = PM[2].convert().coef; BIG9 = float(np.abs(PW9[1:]).max()); AT4 = float(PM[9](4.))
RP = make_pipeline(PolynomialFeatures(9, include_bias=False), StandardScaler(), Ridge(.1)).fit(px[:, None], py); PR9 = lambda v: RP.predict(np.atleast_1d(v)[:, None]); RERR = rmse(qy, PR9(qx))
# ---- 5 twins: size in square metres, and the same size in square feet, each measured a little roughly
r = np.random.default_rng(3); m2 = r.uniform(30, 120, 12); s1 = (m2 + r.normal(0, .4, 12)); s2 = (m2 * 10.764 + r.normal(0, 4, 12)); rent = .1 * m2 + 2 + r.normal(0, .5, 12)
TX = np.c_[s1, s2]; TS = StandardScaler().fit(TX); TZ = TS.transform(TX)
def jig(seed): rr = np.random.default_rng(seed); return rent + rr.normal(0, .3, 12)
TW = [LinearRegression().fit(TZ, jig(k)).coef_ for k in range(8)]; TR = [Ridge(1.).fit(TZ, jig(k)).coef_ for k in range(8)]; TCORR = float(np.corrcoef(s1, s2)[0, 1])
# ---- 6 one weight by hand:  simple 3/2,  ridge 3/(2+L),  lasso (3-L)/2,  elastic (3-L1)/(2+L2)
ridge = lambda l: TOP / (BOT + l); lasso = lambda l: max(0., TOP - l) / BOT; enet = lambda a, b: max(0., TOP - a) / (BOT + b)
Z = DXs[:, None]
assert abs(Ridge(1.).fit(Z, DYs).coef_[0] - ridge(1)) < 1e-6 and abs(Lasso(1 / 3).fit(Z, DYs).coef_[0] - lasso(1)) < 1e-3 and abs(ElasticNet(alpha=2 / 3, l1_ratio=.5).fit(Z, DYs).coef_[0] - enet(1, 1)) < 1e-3
assert abs(Lasso(1.).fit(Z, DYs).coef_[0]) < 1e-9
# ---- 7 ten clues about a flat, only three matter
NAMES = ['rooms', 'distance', 'floor', 'door number', 'shoe size', 'street letters', 'lucky number', 'pigeons', 'weekday', 'doorbell']
TRUE = np.array([3., -2., 1.] + [0.] * 7); r = np.random.default_rng(33); A = r.normal(size=(24, 10)); b = 10 + A @ TRUE + r.normal(0, 1.5, 24); AT = r.normal(size=(400, 10)); bT = 10 + AT @ TRUE + r.normal(0, 1.5, 400)
SA = StandardScaler().fit(A); AZ, ATZ = SA.transform(A), SA.transform(AT)
M10 = dict(plain=LinearRegression().fit(AZ, b), ridge=Ridge(3.).fit(AZ, b), lasso=Lasso(.4).fit(AZ, b)); ERR10 = {k: rmse(bT, m.predict(ATZ)) for k, m in M10.items()}
ALPH = np.logspace(-2, .6, 40); PATHL = np.array([Lasso(a).fit(AZ, b).coef_ for a in ALPH]); RLAM = np.logspace(-1, 4, 40); PATHR = np.array([Ridge(a).fit(AZ, b).coef_ for a in RLAM])
# ---- 8 elastic net and twins
EL = Lasso(.5).fit(TZ, rent).coef_; EE = ElasticNet(alpha=.5, l1_ratio=.5).fit(TZ, rent).coef_; ER = Ridge(1.).fit(TZ, rent).coef_
# ---- 9 cross validation for lambda (the ten clue data, lasso)
from sklearn.model_selection import KFold
CVA = np.array([.01, .03, .1, .3, 1., 2.]); CVE = np.array([np.mean([rmse(b[te], Lasso(a).fit(AZ[tr], b[tr]).predict(AZ[te])) for tr, te in KFold(5, shuffle=True, random_state=0).split(AZ)]) for a in CVA])
# ---- 10 other regressors on the coffee people
gx = np.linspace(0, 4, 200); TREE = DecisionTreeRegressor(max_depth=2).fit(px[:, None], py); KNN = KNeighborsRegressor(3).fit(px[:, None], py)
if __name__ == '__main__':
    np.set_printoptions(precision=3, suppress=True)
    print('simple', W1, B1, PRED, RES, 'SSE', SSE, 'SST', SST, R2, 'guess', GP, GE, GSSE, GMSE, MSE1)
    print('multi', MM.coef_, MM.intercept_, MM.predict(XM), MM.score(XM, YM)); print('coffee line', CL.coef_, CL.intercept_, CL.score(cx[:, None], cy), 'poly', CP.coef_, CP.intercept_)
    print('deg', np.array(CURVE).T, 'big', BIG9, 'at4', AT4, PW9, PW2, 'ridge9', RERR, PR9(4.))
    print('twins', TCORR, TW, TR); print('ten', {k: m.coef_ for k, m in M10.items()}, ERR10); print('elastic', EL, EE, ER); print('cv', CVA, CVE, 'tree', TREE.predict(np.array([[1.], [2.], [4.]])))
