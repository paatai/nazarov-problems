# Curated by Paata Ivanisvili
# [MC], Lemma 1 / Theorem 1(c): H_i(x) := exponent of sup|F_i(x)|^2/(2 pi t) over F with leak <= 1 must be <= Omega(x) (r,kappa -> 0), in particular 0 off Z.
import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','abn-exponent-4','P_point_reflection','code_audit_PR')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from tq import blocks
from island import lam,solve,XS
def run(nm,S,h1,M,g,ts=(14,18,22,26,30)):
    Sig=[(-(h1+g+M)/2,-(h1+g+M)/2+h1),((h1+g+M)/2-M,(h1+g+M)/2)]; mS=sum(b-a for a,b in S); V=np.sqrt((g+h1)/(g+M)); zz=V*(g+M)/g
    n=2400; B=max(abs(S[0][0]),abs(S[-1][1]))+zz*mS*.6+.3; dx=2*B/n; x=-B+(np.arange(n)+.5)*dx; inS=np.zeros(n,bool)
    for a,b in S: inS|=(x>a)&(x<b)
    p=np.full(n,np.inf); p[~inS]=.5*(h1-M)*(XS(S,x[~inS])-1); f=np.minimum(g+M,p)-g; Om,act,it=solve(lam(n,dx),f)
    ch=np.diff(np.r_[0,act.astype(int),0]); iv=[(round(x[i],3),round(x[j-1],3)) for i,j in zip(np.where(ch==1)[0],np.where(ch==-1)[0])]
    c0=(S[0][0]+S[-1][1])/2; pts=[]
    for a,b in S: pts+=[a+(b-a)*q for q in (.137,.4871)]
    for (a,b),(c,d) in zip(S[:-1],S[1:]): pts+=[b+(c-b)*q for q in (.11,.5)]
    R=S[-1][1]; pts+=[R+.02,R+.06,R+.15,R+.4]
    L=np.array([blocks(S,Sig,[[1],[0]],float(t),pts) for t in ts]); T=2*np.pi*np.array(ts,float)
    H2=np.array([np.polyfit(T,L[:,0,i],1)[0] for i in range(len(pts))]); H1=np.array([np.polyfit(T,L[:,1,i],1)[0] for i in range(len(pts))])
    O=np.interp(pts,x,Om); print(f"{nm}: h1={h1} M={M} g={g}; Z={iv}, |Z|/|S|={act.sum()*dx/mS:.2f} (V(g+M)/g={zz:.2f})")
    print('   x     ',np.round(pts,3)); print('   H_2   ',np.round(H2,3),' (short cluster)'); print('   H_1   ',np.round(H1,3),' (long cluster; claim only: 0 off Z)'); print('   Omega ',np.round(O,3),' max(H_2-Omega)=%.3f'%(H2-O).max(),flush=True)
run('S one interval',[(-.5,.5)],1.,.4,.3)
run('S two, gap .5',[(-.75,-.25),(.25,.75)],1.,.4,.3)
run('S two, gap .1',[(-.55,-.05),(.05,.55)],1.,.4,.5)
run('S .8+.2, gap .3',[(-.65,.15),(.45,.65)],1.,.2,.2)
