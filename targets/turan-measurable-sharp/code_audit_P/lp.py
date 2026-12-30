# Curated by Paata Ivanisvili
# hostile audit of N129 Theorem P: exact best ratio sup_I|p|/sup_E|p| by linear programming (extremal p may be taken real after
# multiplication by exp(-iNht/2) and passing to the real part), compared with (4|I|/|E|)^N and with (1/2)(4|I|/|E|)^N
import numpy as np, sys
from scipy.optimize import linprog
def basis(N,h,t):
    w=[(N/2-j)*h for j in range(N//2+1)]; c=[]
    for o in w:
        if abs(o)<1e-14: c.append(np.ones_like(t))
        else: c+= [np.cos(o*(t-.5)), np.sin(o*(t-.5))/ (o if o<1 else 1)]
    return np.array(c).T
def ratio(N,h,E,nx=33,ng=260):
    tot=sum(b-a for a,b in E); g=[]
    for a,b in E:
        k=max(8,int(ng*(b-a)/tot)); g.append((a+b)/2-(b-a)/2*np.cos(np.pi*np.arange(k+1)/k))
    A=basis(N,h,np.concatenate(g)); sc=np.abs(A).max(0); A=A/sc; best=0
    for x in np.linspace(0,1,nx):
        r=linprog(-(basis(N,h,np.array([x]))/sc)[0],A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(A)),bounds=(None,None),method='highs')
        if r.status==0: best=max(best,-r.fun)
        elif r.status==3: return np.inf,tot
    return best,tot
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); out=[]
    for k in range(int(sys.argv[2])):
        N=int(rng.integers(1,6)); hL=float(rng.choice([rng.uniform(.3,2),rng.uniform(2,2.3),rng.uniform(2,2*np.pi),2*np.pi*(1+rng.random()*.1),rng.uniform(6.3,30)]))
        q=int(rng.integers(1,5)); pts=np.sort(rng.random(2*q)); E=[(pts[2*i],pts[2*i+1]) for i in range(q)]
        if rng.random()<.35 and hL>6.3:   # periodic sets (resonance)
            T=2*np.pi/hL; w=T*rng.uniform(.05,.5); o=rng.random()*T; E=[(max(0,o+i*T),min(1,o+i*T+w)) for i in range(-1,int(1/T)+1) if min(1,o+i*T+w)-max(0,o+i*T)>1e-3]
        if rng.random()<.2: d=rng.uniform(.02,.4); E=[(0,d*rng.random()*.5+1e-3),(1-d/2,1)]
        E=[(a,b) for a,b in E if b-a>2e-3]
        if not E: continue
        r,d=ratio(N,hL,E); base=r**(1/N)*d; out.append((r/(.5*(4/d)**N),base,N,hL,d,len(E)))
    out.sort(reverse=True)
    print('cases',len(out),'max of ratio/(1/2 (4L/delta)^N):',out[0]); print('largest effective constants A=ratio^(1/N)*delta/L:',sorted([(round(o[1],3),o[2],round(o[3],2),round(o[4],3)) for o in out],reverse=True)[:6])
