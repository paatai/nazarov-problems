# Curated by Paata Ivanisvili
# Numbers of the text (Sections 7.1, 7.5, Tables 1, 2, Remark 7.1) computed from the certificate files.
import json, math, numpy as np
from collections import Counter
import os; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', '')
C=json.load(open(D+'p8_n5_certificates.json')); print('n=5 entries',len(C)); print(Counter('empty' if 'empty' in c else 'ntop' if 'Ntop' in c else 'region' if 'region' in c else 'cell' for c in C))
reg=[c for c in C if 'region' in c][0]; print('region params',{k:reg['region'][k] for k in reg['region']}, 'cell',reg['cell']); print('N1 cert m0',reg['N1'][0],'b',reg['b'][0],'far m0',[f[0] for f in reg['far']],'v',reg['v'][0])
nt=[c for c in C if 'Ntop' in c]; print('ntop lambda range',min(c['cell'][0] for c in nt),max(c['cell'][1] for c in nt),len(nt))
ce=[c for c in C if not any(k in c for k in('empty','Ntop','region'))]; em=[c for c in C if 'empty' in c]
print('cells',len(ce),'empty',len(em),'full empties',[c['cell'] for c in em if c['cell'][3] is None])
print('steps',Counter(bool(c['steps']) for c in ce),'final',Counter(c['final'][0][0] for c in ce),'D1 cert missing',Counter((c['final'][0][0],'D1' in c) for c in ce))
print('keys of a cell',list(ce[0].keys()),'g',ce[0]['g'],'st len',Counter(len(c['st']) for c in ce),'st negative?',min(min(c['st']) for c in ce if c['st']), 'st decreasing?',any(any(b<a for a,b in zip(c['st'],c['st'][1:])) for c in ce))
def nz(e): return sum(1 for t in e if t!=0)
def walk(o,out):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,out)
    elif isinstance(o,list):
        if len(o)==3 and isinstance(o[2],list) and all(isinstance(t,(int,float)) for t in o[2]) and len(o[2]) in (12,13,18,19): out.append(nz(o[2]))
        else:
            for v in o: walk(v,out)
o=[]; walk(C,o); print('n=5: multipliers nonzero max',max(o),Counter(o),'eta in final', max(nz(c['final'][0][2]['eta']) for c in ce if c['final'][0][0]!='D1>DT'))
print('N- for n=5: all Na min per lambda', set(min(c['cell'][2] for c in ce+em if c['cell'][0]==t['cell'][0]) for t in nt))
C=json.load(open(D+'p8_n6_certificates.json')); print('n=6 entries',len(C)); ty=lambda c:'range' if 'range' in c else 'empty' if 'empty' in c else 'cell'; print(Counter(map(ty,C)))
rg=[c for c in C if ty(c)=='range']; ce=[c for c in C if ty(c)=='cell']; em=[c for c in C if ty(c)=='empty']; print('range lambda',min(c['cell'][0] for c in rg),max(c['cell'][1] for c in rg),len(rg)); print('empties',[c['cell'][:4] for c in em])
print('keys',list(ce[0].keys())); mj=np.array([c['maj'] for c in ce]); print('maj (delta,beta,C?) min',mj.min(0),'max',mj.max(0),'C=0 count',(mj[:,2]==0).sum()); print('rr',Counter(c['cell'][4] for c in ce)); print('broad',Counter(c['broad'] for c in ce))
def cts(o,out):
    if isinstance(o,dict):
        for v in o.values(): cts(v,out)
    elif isinstance(o,list):
        if len(o)>=2 and isinstance(o[1],list) and len(o[1])==18: out.append(nz(o[1]))
        else:
            for v in o: cts(v,out)
o=[]; cts(C,o); print('n=6: multipliers nonzero max',max(o),Counter(o))
z=json.load(open(D+'second_n6_certificates.json')); print('second: strips',len(z['strips']),'cells',len(z['cells']),Counter(r['kind'] for r in z['cells'])); b=[r for r in z['cells'] if r['kind']=='ball']; print([(r['l1'],r['l2'],r['N1'],r['N2'],r['t0']) for r in b]); s=[r for r in z['cells'] if r['kind']=='cell']; g=np.array([r['g'] for r in s]); print('g (delta,beta,C)',g.min(0),g.max(0)); print('levels len',Counter(len(r['lev']) for r in z['cells'] if 'lev' in r)); print('w_i0: om sum max',max(sum(r['om']) for r in z['cells'] if 'om' in r)); print([ (r['l1'],r['l2'],r['N1'],r['N2']) for r in z['cells'] if r['kind']=='empty'])
print('nonzero in second b', max(nz(r['b']) for r in s))
