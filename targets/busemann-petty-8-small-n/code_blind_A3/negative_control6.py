# Curated by Paata Ivanisvili
"""Negative control: small wrong changes of the certificate must be rejected by both programs.
usage: python3 negative_control6.py <path of the compiled verify6.cpp>"""
import json,copy,subprocess,sys,tempfile,os
z=json.load(open('certificate6.json')); C=z['cells']; ce=[i for i,r in enumerate(C) if r['kind']=='cell']; em=[i for i,r in enumerate(C) if r['kind']=='empty'][0]
i,j,k=ce[3],ce[40],ce[80]; T=[]
def ch(name,rec,f): w=copy.deepcopy(z); f(w,w['cells'][rec]); T.append((name,rec,w))
def st(l,p,v): l[p]=v
ch('unchanged',i,lambda w,r:None)
ch('F: mu + 0.05',i,lambda w,r:st(r['F'],3,r['F'][3]+.05))
ch('F: all beta_i times 0.9',j,lambda w,r:st(r,'b',[.9*v for v in r['b']]))
ch('phi: delta - 1e-4',j,lambda w,r:st(r['g'],0,r['g'][0]-1e-4))
ch('phi: gamma 1% smaller',k,lambda w,r:st(r['g'],2,r['g'][2]*.99))
ch('g: one step 1e-3 larger',i,lambda w,r:st(r,'gl',[v+(1e-3 if v>0 else 0) for v in r['gl']]))
ch('omega: sum above 1',i,lambda w,r:st(r,'om',[v*1.02 for v in r['om']]))
ch('bound of E X_f 2% smaller',k,lambda w,r:st(r['cX'],0,r['cX'][0]*.98))
ch('bound of E|Y_f| 2% smaller',j,lambda w,r:st(r['cY'],0,r['cY'][0]*.98))
ch('bound M_j 2% smaller',i,lambda w,r:st(r['cM'][0],0,r['cM'][0][0]*.98))
ch('eta 5% smaller',k,lambda w,r:st(r,'hh',r['hh']*.95))
ch('ball: k times 3',0,lambda w,r:st(r,'k',r['k']*3))
ch('ball: C 1% smaller',0,lambda w,r:st(r,'C',r['C']*.99))
ch('ball: B_1 larger by 1e-3',1,lambda w,r:st(r['cd'],0,r['cd'][0]-1e-3))
ch('empty cell: signs changed',em,lambda w,r:st(r,'E',[-v if q==0 else v for q,v in enumerate(r['E'])]))
ch('one cell deleted',i,lambda w,r:w['cells'].pop(j))
ch('N+ of an interval 1e-3 smaller',i,lambda w,r:st(w['strips'][10]['hi'],0,w['strips'][10]['hi'][0]-1e-3))
ch('moment constant A_8 1% smaller',i,lambda w,r:[st(q,0,q[0]-.01*abs(q[0])) for q in w['K']['8']])
ch('last interval ends at 2.6666',i,lambda w,r:(st(w['strips'][-1],'l2',2.6666),[st(q,'l2',2.6666) for q in w['cells'] if q['l1']==w['strips'][-1]['l1']]))
d=tempfile.mkdtemp(); last=lambda t:(t.strip().split('\n') or [''])[-1]
for n,r,w in T:
    p=os.path.join(d,'c.json'); json.dump(w,open(p,'w')); t=subprocess.run([sys.executable,'to_text6.py',p],capture_output=True,text=True).stdout; a=subprocess.run([sys.argv[1]],input=t,capture_output=True,text=True).stdout; r=min(r,len(w['cells'])-1); b=subprocess.run([sys.executable,'verify6.py',p,str(r),str(r+1)],capture_output=True,text=True).stdout
    print('%-32s verify6.cpp: %-18s verify6.py (this cell): %s'%(n,last(a),last(b)),flush=True)
