# Curated by Paata Ivanisvili
# Negative tests of the complete commands (check_parallel.py, verify2_par.py): a damaged copy of one dimension must end with "NOT PROVED" / "NOT VERIFIED" and exit code 1.
# usage: PYTHONPATH=<flint> python3 neg_drivers.py checker1 checker2 folder n
import sys, json, lzma, os, subprocess, tempfile, copy, shutil
c1,c2,D,n=sys.argv[1],sys.argv[2],os.path.abspath(sys.argv[3]),int(sys.argv[4]); L=[json.loads(z) for z in lzma.open(D+'/n%d_certs.jsonl.xz'%n,'rt')]; S=json.load(open(D+'/n%d_state.json'%n))
s=[i for i,c in enumerate(L) if c['type']=='sdp']; mid=s[len(s)//2]; ball=next(i for i,c in enumerate(L) if c['type']=='ball'); wrong=[]
def run(name,LL,SS,ok=False):
    T=tempfile.mkdtemp(); open(T+'/n%d_certs.jsonl'%n,'w').write('\n'.join(map(json.dumps,LL))+'\n'); json.dump(SS,open(T+'/n%d_state.json'%n,'w')); r=[]
    for cmd,cwd in ((['python3','check_parallel.py',str(n),'8'],c1),(['python3','verify2_par.py',T,str(n),'8'],c2)):
        p=subprocess.run(cmd,cwd=cwd,env=dict(os.environ,BP5_DATA=T,OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True); o=(p.stdout.strip().split('\n') or [''])[-1]; good=(p.returncode==0 and ('OK' in o) and 'NOT' not in o)
        r.append('%s (exit %d)'%(o[:95],p.returncode)); 
        if good!=ok: wrong.append((name,cwd))
    shutil.rmtree(T); print('%-52s | %s\n%-52s | %s'%(name,r[0],'',r[1]),flush=True)
def ch(i,f): M=copy.deepcopy(L); f(M[i]); return M
print('n = %d, files %s'%(n,D)); run('unchanged',L,S,True)
run('one certificate removed',L[:mid]+L[mid+1:],S)
def f(c): c['box'][1]='%.12f'%(float(c['box'][1])-1e-6)
run('one box shortened by 1e-6',ch(mid,f),S)
def f(c): c['type']='empty'
run('a box with certificate declared empty',ch(mid,f),S)
def f(c): c['a']='0'
run('a = 0 in one certificate',ch(mid,f),S)
def f(c): c['box'][1]='%.12f'%(float(c['box'][1])*1.02)
run('one certificate used for a longer box (H * 1.02)',ch(mid,f),S)
def f(c): c.pop('triv')
if L[ball].get('triv'): run('ball: triv removed',ch(ball,f),S)
def f(c): c['passes'][-1]['lx'][2]=-400; c['passes'][-1]['lx'][0]='1.02'
run('ball: kB = -400, B = 1.02 (P1)',ch(ball,f),S)
def f(c): c['passes'][0]['ax' if c['passes'][0].get('ax') else 'lx'][0]='-0.80'
run('ball: B < 0 (P6)',ch(ball,f),S)
def f(c): c['type']='sdp'; c.update(c['passes'][0])
run('ball record declared as exclusion',ch(ball,f),S)
S2=copy.deepcopy(S); S2['root'][1]='1.30'; run('root rectangle: C_hi = 1.30 < 1.35',L,S2)
S2=copy.deepcopy(S); S2['root'][3]='1.90'; run('root rectangle: s_hi = 1.90',L,S2)
print('DRIVER TESTS','OK' if not wrong else 'WRONG: %s'%wrong)
