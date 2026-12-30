# Curated by Paata Ivanisvili
import numpy as np, sys
from scipy.optimize import linprog
from obst import grid, opD
def lpgen(r,g,b,h0=8e-3,a=1.0,s1=1.0,obj='H1',useF=True,B=None):
    s2=r*s1; L=s1+s2+g
    B=B or max(3*b,3)
    ints=[(-a,a)] if b<=a*1.0001 else [(-b,-a),(-a,a),(a,b)]
    E=grid(ints,B,h0,1.12); x,h,A=opD(E); n=len(x); inS=np.abs(x)<a; inR=(np.abs(x)>a)&(np.abs(x)<b)
    pos=np.where(x>-1e-9)[0]; iS=pos[inS[pos]]; iR=pos[inR[pos]]; nS=len(iS); nR=len(iR); m=len(pos)
    def col(idx):
        f=np.where(idx==n-1-idx,0.5,1.0); return (A[:,idx]+A[:,n-1-idx])*f
    CS=col(iS)[pos]; CR=col(iR)[pos] if nR else np.zeros((m,0)); Z=np.zeros_like(CS)
    rows=[np.hstack([CS,Z,CR]),np.hstack([Z,CS,CR])]; rhs=[np.full(m,s1),np.full(m,s2)]
    if useF:
        rows.append(np.hstack([CS,Z,0*CR]));rhs.append(np.full(m,L)); rows.append(np.hstack([Z,CS,0*CR]));rhs.append(np.full(m,L))
    if nR:
        sel=np.isin(pos,iR); rows.append(np.hstack([CS,CS,2*CR])[sel]);rhs.append(np.full(sel.sum(),-2*g))
    c=np.zeros(2*nS+nR)
    if obj=='H1': c[0]=-1
    elif obj=='H2': c[nS]=-1
    res=linprog(c,A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=[(None,None)]*(2*nS)+[(0,None)]*nR,method='highs')
    return -res.fun if res.status==0 else np.nan
def Theta1(Y2,r,g,ell=2.0,s1=1.0):
    xi=np.linspace(-.5,.5,4001)[1:-1]*s1; u=np.sqrt(.25*s1**2-xi**2)
    # harmonic measure from xi of (b,b+l), b=s1/2, in complement of R\(-b,b): map w
    b=s1/2; c=b+g+r*s1
    # density (1/pi) sqrt(b^2-xi^2)/sqrt(y^2-b^2)/|y-xi| ; integrate y from b to c with y=b cosh(v)
    v=np.linspace(0,np.arccosh(c/b),2001); vm=(v[1:]+v[:-1])/2; dv=v[1]-v[0]; y=b*np.cosh(vm)
    om=(u[:,None]/np.pi/(y[None,:]-xi[:,None])).sum(1)*dv
    val=ell*u+Y2*om; return val.max(), om[len(om)//2]
if __name__=="__main__":
    for r in (1.0,.7,.5,.35,.2,.1,.05,.02,.01):
        for g in (.002,.005,.01,.02,.04,.08,.15,.3,.5):
            if g>(1+r)/2: continue
            bs=(1.0,1.03,1.1,1.3,1.6,2,2.6,3.5,5,8,14)
            H1=max(v for v in [lpgen(r,g,b) for b in bs] if v==v); H2=max(v for v in [lpgen(r,g,b,obj='H2') for b in bs] if v==v)
            th,om=Theta1(H2,r,g); fin=max(min(H1,th),H2)
            print(f"r={r} g={g}: LP H1={H1:.4f} H2={H2:.4f} Theta1(H2)={th:.4f} | final {fin:.4f} / {1+r:.3f} ratio {fin/(1+r):.4f}  slack/r {(1+r-fin)/r:.3f}",flush=True)
