"""Runs the notebooks for real and saves every output. Only needed when cells.py changes. Put the unpacked Images folder in run/ first."""
import nbformat as nf, json, base64, os, sys
from nbclient import NotebookClient
from cells import WARM, DOG
os.environ['TF_CPP_MIN_LOG_LEVEL']='3'
OUT={}
def go(cells,fn,tag):
    nb=nf.v4.new_notebook(); nb.cells=[nf.v4.new_code_cell('%config InlineBackend.figure_formats=["png"]\nimport warnings; warnings.filterwarnings("ignore")')]+[nf.v4.new_code_cell('pass' if '#norun' in s else s.replace('page.launch()','_=page.launch(prevent_thread_lock=True)')) for _,s in cells]
    H={'modeltest':'model.save("../before.keras")','probs':'np.savez("../before.npz",guess=guess,truth=truth)','tunetest':'model.save("../after.keras"); np.savez("../after.npz",guess=model.predict(test,verbose=0).argmax(1),truth=truth)','smalltest':'import json; json.dump(history.history,open("../h_small.json","w"))','modelfit':'import json; json.dump(history.history,open("../h_model.json","w"))','tune':'json.dump(history.history,open("../h_tune.json","w"))'}
    for (n,_),c in zip(cells,nb.cells[1:]):
        if n in H: c.source+='\n\n_h=1\n'+H[n]+'\n' if n not in('modeltest','tunetest','smalltest') else ''
    EX=[(n,H[n]) for n,_ in cells if n in('modeltest','tunetest','smalltest')]
    out=[nb.cells[0]]
    for (n,_),c in zip(cells,nb.cells[1:]):
        out.append(c); c.metadata['n']=n
        if n in('modeltest','tunetest','smalltest'): out.append(nf.v4.new_code_cell(H[n]))
    nb.cells=out
    NotebookClient(nb,timeout=900,kernel_name='python3',resources={'metadata':{'path':'run'}}).execute()
    for (n,s),c in zip(cells,[c for c in nb.cells if 'n' in c.metadata]):
        t='';png=None
        for o in c.outputs:
            if o.output_type=='stream' and o.name=='stdout': t+=o.text
            elif o.output_type in('execute_result','display_data'):
                if 'image/png' in o.data: png='nb_%s.png'%n; open(png,'wb').write(base64.b64decode(o.data['image/png']))
                elif 'text/plain' in o.data: t+=o.data['text/plain']+'\n'
            elif o.output_type=='error': t+=o.ename+o.evalue
        OUT[n]=dict(nb=tag,text=t.rstrip(),png=png); print('=====',n); print(t.rstrip()[:3000])
    json.dump(OUT,open('outputs_raw.json','w'))
w=sys.argv[1]
if w in('warm','all'): go(WARM,'w',1)
if w in('dog','all'):
    if os.path.exists('outputs_raw.json'): OUT.update(json.load(open('outputs_raw.json')))
    go(DOG,'d',2)
