# Curated by Paata Ivanisvili
"""Negative control: small wrong changes of the certificate must be rejected by both verifiers.
usage: python3 negative_control5.py <path of the compiled verify5.cpp>"""
import json,copy,subprocess,sys,tempfile,os
z=json.load(open('certificate5.json')); cells=[i for i,r in enumerate(z['cells']) if r['kind']=='cell']; T=[]
def ch(name,f): w=copy.deepcopy(z); f(w); T.append((name,w))
i,j,k=cells[20],cells[150],cells[300]
def f1(w): w['cells'][i]['F'][4]+=2e-3
def f2(w): w['cells'][j]['g'][0]-=5e-5
def f3(w): w['cells'][k]['Q'][0]*=.98
def f4(w): w['cells'][k]['P'][0]-=2e-4
def f5(w): del w['cells'][j]
def f6(w): w['cells'][1]['F'][0]*=3
def f7(w): w['strips'][-1]['l2']=2.2190; [r.__setitem__('l2',2.2190) for r in w['cells'] if r['l1']==w['strips'][-1]['l1']]
def f8(w): w['strips'][10]['hi'][0]-=1e-4
def f9(w): w['cells'][1]['Cs']-=.02
def f10(w): w['cells'][i]['hh']*=.99
def f11(w): w['cells'][0]['E'][5]*=-1
for n,f in [('unchanged',lambda w:None),('F: mu+0.002',f1),('Gamma: delta-5e-5',f2),('Q: 2% smaller',f3),('P: 2e-4 smaller',f4),('one record deleted',f5),('ball: k times 3',f6),('lambda ends at 2.2190',f7),('strip: N+ smaller by 1e-4',f8),('ball: C smaller by 0.02',f9),('eta 1% smaller',f10),('empty: a multiplier negative',f11)]: ch(n,f)
d=tempfile.mkdtemp()
for n,w in T:
    p=os.path.join(d,'c.json'); json.dump(w,open(p,'w')); t=subprocess.run([sys.executable,'to_text5.py',p],capture_output=True,text=True).stdout; a=subprocess.run([sys.argv[1]],input=t,capture_output=True,text=True).stdout; b=subprocess.run([sys.executable,'verify5.py',p],capture_output=True,text=True).stdout
    print('%-32s verify5.cpp: %-18s verify5.py: %s'%(n,a.strip().split('\n')[-1],b.strip().split('\n')[-1]),flush=True)
