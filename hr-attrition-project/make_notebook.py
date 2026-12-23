"""make_notebook.py - runs every cell for real, prints the outputs, saves nb.json, nb_img/ and the two viewer notebooks."""
import os, sys, io, json, contextlib, warnings
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, ast, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import cells as C
os.makedirs(HERE + '/nb_img', exist_ok=True); os.chdir(HERE + '/code_along')
plt.rcParams.update({'figure.figsize': (8.6, 4.4), 'figure.dpi': 120, 'font.size': 14}); warnings.filterwarnings('ignore')
g = {}; out = {}
def table(d):
    n = list(d.columns); cut = len(n) > 7; f = n[:4] + n[-1:] if cut else n; dots = lambda r: r[:-1] + ['...'] + r[-1:] if cut else r
    return [[''] + dots([str(x) for x in f])] + [[str(i)] + dots([str(x) for x in r]) for i, r in zip(d.index, d[f].values.tolist())]
for k, _, s, tag in C.CELLS:
    s = s.strip('\n'); t = ast.parse(s); last = t.body.pop() if isinstance(t.body[-1], ast.Expr) else None; b = io.StringIO(); t0 = time.time(); err = None; tab = None
    with contextlib.redirect_stdout(b):
        try:
            exec(compile(t, k, 'exec'), g); v = eval(compile(ast.Expression(last.value), k, 'eval'), g) if last else None
            if type(v).__name__ == 'DataFrame': tab = table(v)
            elif v is not None and not any(x in type(v).__name__ for x in ('Display', 'Axes', 'Regression')): print(v)
        except Exception as e:
            assert tag == 'oops', (k, e); err = type(e).__name__ + ': ' + str(e)
    img = None
    if plt.get_fignums(): img = 'nb_img/%s.png' % k; plt.savefig(HERE + '/' + img, bbox_inches='tight'); plt.close('all')
    out[k] = dict(text=[l for l in b.getvalue().rstrip().split('\n') if l], table=tab, img=img, error=err); print('##', k, '%.1fs' % (time.time() - t0), img or '', err or ''); print(b.getvalue().rstrip())
cm = g['ConfusionMatrixDisplay']; import sklearn.metrics as M
for n, y, r in (('plain', g['y_train'], g['risk']), ('fair', g['y_train'], g['fair_risk']), ('best', g['y_train'], g['best_risk']), ('final', g['y_test'], g['final_risk'])):
    h = r >= .5; out['cm_' + n] = [int(x) for x in M.confusion_matrix(y, h).ravel()]
    print('CM', n, 'TN FP FN TP', out['cm_' + n], 'acc prec rec', [round(float(f(y, h)), 3) for f in (M.accuracy_score, M.precision_score, M.recall_score)])
json.dump(out, open(HERE + '/nb.json', 'w'), indent=1); os.remove('leaver_model.joblib')
def nb(cs): return dict(cells=cs, metadata=dict(kernelspec=dict(display_name='Python 3', language='python', name='python3')), nbformat=4, nbformat_minor=4)
def md(x): return dict(cell_type='markdown', metadata={}, source=x)
def code(x): return dict(cell_type='code', metadata={}, source=x, outputs=[], execution_count=None)
full = [md(C.INTRO)]; empty = [md(C.INTRO + '\n\n**This is the empty one: pause the video and type each step yourself.**')]
full.append(code(C.SNIPPET.strip('\n'))); empty.append(code(C.SNIPPET.strip('\n')))
for k, title, s, tag in C.CELLS:
    if tag == 'oops': empty.append(md('*The next cell fails on purpose. That is part of the lesson.*')); empty.append(code('')); continue
    done = 'from sklearn.linear_model import LogisticRegression\n' + s.strip('\n') if k == 'first' else s.strip('\n')   # the video imports it in the cell that fails
    if title: full.append(md('## ' + title)); empty.append(md('## ' + title))
    full.append(code(done)); empty.append(code(''))
for n, c in (('finished', full), ('empty', empty)): json.dump(nb(c), open('%s_%s.ipynb' % (C.NAME, n), 'w'), indent=1)
