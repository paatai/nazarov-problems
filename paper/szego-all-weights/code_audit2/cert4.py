# Curated by Paata Ivanisvili
from core import *
import random,time
mp.dps=30; random.seed(5); W=Weight([1,1]);k=2;w=mpf(0);ok=0;bad=0;t0=time.time(); mi=1
for tr in range(8):
    e=mpf(10)**(-random.uniform(.9,3)); s=[ (e*mpf(random.gauss(0,1)) if i%2==0 else 1+e*mpf(random.gauss(0,1))/2) for i in range(4)]
    try: st=solve(W,s)
    except RuntimeError as ex: bad+=1; print(ex); continue
    c=moments(s,4); ok+=1; mi=min(mi,min(l.imag for l in st.lams))
    P=[]
    for l in st.lams:
        a0=M.acos(l.real/2); h=l.imag/(2*M.sin(a0))
        P+=[a0]+[a0+sg*h*10**i for i in range(0,14) for sg in (1,-1) if 0<a0+sg*h*10**i<M.pi]
    pts=sorted(set([mpf(0),M.pi]+P))
    for j in range(5):
        I=quad(lambda t:(2*M.cos(t))**j*peval(W.A,2*M.cos(t))/peval(st.rho,2*M.cos(t))*2/M.pi*M.sin(t)**2,pts,maxdegree=7)
        w=max(w,abs(I-c[j]))
print('(x-1)^4: %d solved, %d failed, max moment error %s, smallest Im lambda %s [%.0f s]'%(ok,bad,M.nstr(w,3),M.nstr(mi,3),time.time()-t0))
