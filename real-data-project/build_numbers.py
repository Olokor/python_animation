"""build_numbers.py - runs the whole project once, and keeps every number the video shows in numbers.json.
You do NOT need to run this: numbers.json is already in the folder. It also writes code_along/bike_project.py for the viewers."""
import io, os, json, contextlib, warnings, numpy as np, pandas as pd, steps
warnings.filterwarnings('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
ns, OUT = {}, {}
for k, title, src in steps.STEPS:
    b = io.StringIO()
    with contextlib.redirect_stdout(b): exec(src, ns)
    OUT[k] = b.getvalue().rstrip('\n').split('\n'); print('##', k, OUT[k])
if os.path.exists('bike_model.joblib'): os.remove('bike_model.joblib')
d, tr, te, ex = ns['days'], ns['train'], ns['test'], ns['exam']; L, every = ns['LinearRegression'], ns['every']; N = {}; f = lambda v: np.asarray(v, float).round(4).tolist()
from sklearn.model_selection import cross_val_score
raw = pd.read_csv('day.csv')
N['all'] = dict(temp=f(d.temp), cnt=f(d.cnt), yr=f(d.yr)); N['tr'] = dict(temp=f(tr.temp), cnt=f(tr.cnt), yr=f(tr.yr), season=f(tr.season))
N['mean'] = float(tr.cnt.mean()); N['lines'] = {'%d,%d' % a: float((tr.cnt - a[0] - a[1] * tr.temp).abs().mean()) for a in ((1000, 100), (1000, 200), (2400, 140))}
m = L().fit(tr[['temp']], tr.cnt); N['line'] = [float(m.intercept_), float(m.coef_[0])]; N['folds'] = f(-cross_val_score(L(), tr[['temp']], tr.cnt, cv=ns['piles'], scoring='neg_mean_absolute_error'))
m = L().fit(tr[['temp', 'yr']], tr.cnt); N['two'] = [float(m.intercept_), *f(m.coef_)]; m = L().fit(tr[ns['four']], tr.cnt); N['four'] = [float(m.intercept_), *f(m.coef_)]
m = L().fit(tr[ns['clues']], tr.cnt); N['eleven'] = dict(zip(ns['clues'], f(m.coef_))); m = L().fit(tr[ns['bent']], tr.cnt); N['bent'] = dict(zip(ns['bent'], f(m.coef_))); N['bent0'] = float(m.intercept_)
N['weather'] = [float(d[d.weathersit == k].cnt.mean()) for k in (1, 2, 3)]; N['nweather'] = [int((d.weathersit == k).sum()) for k in (1, 2, 3)]; N['seasons'] = [float(d[d.season == k].cnt.mean()) for k in (1, 2, 3, 4)]
N['slopes'] = [f(np.polyfit(tr[tr.season == k].temp, tr[tr.season == k].cnt, 1)) for k in (1, 3)]
w = ns['wide'][-1].coef_; nm = ns['wide'][1].get_feature_names_out(every); o = np.argsort(-abs(w))[:2]; N['giants'] = [[nm[i], float(w[i])] for i in o]
N['widecoef'] = f(w); P = ns['mixed'](ns['Lasso'](20, max_iter=50000)).fit(tr[every], tr.cnt); N['lassocoef'] = f(P[-1].coef_); N['names'] = list(nm)
fees = [.1, .3, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000]; N['ridge'] = [fees, [ex(ns['mixed'](ns['Ridge'](alpha=a)), every) for a in fees]]
q = P.predict(te[every]); N['test'] = dict(cnt=f(te.cnt), guess=f(q), date=te.dteday.tolist()); N['lazytest'] = float((te.cnt - tr.cnt.mean()).abs().mean())
p, u = d[:-92], d[-92:]; M2 = ns['mixed'](ns['Lasso'](20, max_iter=50000)).fit(p[every], p.cnt); N['future'] = dict(cnt=f(u.cnt), guess=f(M2.predict(u[every])), lazy=float((u.cnt - p.cnt.mean()).abs().mean()))
A = ns['lasso']; day = ns['day']; g = lambda **k: float(A.predict(pd.DataFrame([{**day, **k}])[every])[0]); N['tom'] = dict(dry=g(), rain=g(rain=1, humidity=90)); hot = dict(summer=1, autumn=0)
N['hot'] = [[t, g(temp=t, feels=t, **hot)] for t in range(20, 61, 2)]
N['out'] = OUT; json.dump(N, open('numbers.json', 'w')); 0 and print({k: N[k] for k in ('mean', 'lines', 'line', 'folds', 'two', 'four', 'eleven', 'bent', 'bent0', 'weather', 'nweather', 'seasons', 'slopes', 'giants', 'ridge', 'lazytest', 'tom', 'hot')}, N['future']['lazy'])
os.makedirs('code_along', exist_ok=True)
with open('code_along/bike_project.py', 'w', newline='\n') as h:
    h.write('"""\nBUILD YOUR FIRST MACHINE LEARNING PROJECT WITH REAL DATA  -  The Code Artist\nThe full code of the video, step by step.\n\n1. Put day.csv in the same folder as this file. Get it here (Bike Sharing, UCI):\n   https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset   (Download, unzip, take day.csv)\n2. python -m pip install pandas scikit-learn\n3. python bike_project.py\nYour numbers may differ from the video by a bike or two. That is normal.\n\nData: Fanaee-T, H. (2013). Bike Sharing. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894  (CC BY 4.0)\n"""\nimport warnings\nwarnings.filterwarnings("ignore")      # keeps the screen tidy\n')
    for k, (key, title, src) in enumerate(steps.STEPS, 1): h.write('\n\n# ---------------------------------------------------------------- STEP %d: %s\nprint("\\nSTEP %d: %s")\n' % (k, title, k, title) + src.strip('\n') + '\n')
