"""make_notebook.py - runs the project notebook for real and keeps everything it prints, every table and every chart (nb.json, nb_img/).
The video shows exactly that. It also writes the two notebooks for the viewers (code_along/). You do NOT need to run this to render."""
import os, re, json, base64, html, nbformat as nf
from nbclient import NotebookClient
import cells as C
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); os.makedirs('nb_img', exist_ok=True); os.makedirs('code_along', exist_ok=True)
setup = "%matplotlib inline\nimport warnings; warnings.filterwarnings('ignore')\nimport matplotlib.pyplot as plt\nplt.rcParams.update({'figure.figsize': (8.6, 3.7), 'figure.dpi': 120, 'font.size': 14})"
nb = nf.v4.new_notebook(); nb.cells = [nf.v4.new_code_cell(setup)] + [nf.v4.new_code_cell(s.strip('\n'), metadata=dict(tags=['raises-exception'] if 'oops' in t else [])) for _, _, s, t in C.CELLS] + [nf.v4.new_code_cell(C.EXTRA)]
NotebookClient(nb, timeout=900).execute(); out = {}
def table(h):
    rows = [[html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, re.S)] for r in re.findall(r'<tr.*?>(.*?)</tr>', h, re.S)]; return [r for r in rows if r]
for (k, _, s, t), cell in zip(C.CELLS, nb.cells[1:-1]):
    o = dict(text=[], table=None, img=None, error=None)
    for q in cell.outputs:
        if q.output_type == 'stream' and q.name == 'stdout': o['text'] += q.text.rstrip('\n').split('\n')
        elif q.output_type == 'error': o['error'] = q.ename + ': ' + q.evalue.strip('"').replace('\\', ''); assert 'oops' in t, q.evalue
        elif q.output_type in ('execute_result', 'display_data'):
            d = q.data
            if 'image/png' in d: o['img'] = 'nb_img/%s.png' % k; open(o['img'], 'wb').write(base64.b64decode(d['image/png']))
            elif 'text/html' in d: o['table'] = table(d['text/html'])
            elif 'LinearRegression' not in d['text/plain'] and '<Axes' not in d['text/plain']: o['text'] += d['text/plain'].split('\n')
    out[k] = o; print('##', k, o['text'] or o['table'] or o['img'] or o['error'])
json.dump(out, open('nb.json', 'w')); print(''.join(q.get('text', '') for q in nb.cells[-1].outputs if q.output_type == 'stream'))
md = nf.v4.new_markdown_cell; full = [md(C.INTRO)]; empty = [md(C.INTRO + '\n\n**This is the empty one: watch, pause, and type each step yourself.**')]
for n, (k, title, s, t) in enumerate([q for q in C.CELLS if 'oops' not in q[3]], 1):
    if title: full.append(md('## ' + title)); empty.append(md('## ' + title))
    full.append(nf.v4.new_code_cell(s.strip('\n'))); empty.append(nf.v4.new_code_cell(''))
for name, cs in (('finished', full), ('empty', empty)): q = nf.v4.new_notebook(); q.cells = cs; q.metadata = dict(kernelspec=dict(display_name='Python 3', language='python', name='python3')); nf.write(q, 'code_along/%s_%s.ipynb' % (C.NAME, name))
