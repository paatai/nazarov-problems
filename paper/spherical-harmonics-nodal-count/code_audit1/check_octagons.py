# Numerical test of Lemmas 8.5 and 8.6 of the paper (evidence only). On the four sides parallel to the axes: the sign of g. On the four cuts
# (where the main term vanishes at the midpoint, so that floating point cannot give the sign of the sum there): the sign of the main term away from
# the midpoint, and the sign of the sum of the other terms at all points. At the centre: the sign of g.
import numpy as np, math
from bisect import bisect_left
def ferrers(n,j,th):                     # (value, log-scale) of a positive multiple of P_n^j(cos th)
    x=np.cos(th); lam=j+.5; a=np.ones_like(x); s=np.zeros_like(x)
    if n==j: return a,j*np.log(np.sin(th))
    b=2*lam*x
    for k in range(2,n-j+1):
        a,b=b,(2*x*(k+lam-1)*b-(k+2*lam-2)*a)/k
        m=np.maximum(np.abs(a),np.abs(b)); f=np.where(m>1e100,1e-100,1.0); a=a*f; b=b*f; s-=np.log(f)
    return b,j*np.log(np.sin(th))+s
def setup(n,j):
    g=np.linspace(1e-3,math.pi/2,200001); v,l=ferrers(n,j,g); return (np.log(np.abs(v)+1e-300)+l).max()
def run(k,eta,ta,tb):
    n=28*k; m=14*k; nu=n+.5; mu=lambda j: math.sqrt(j*j-.25)/nu; al=lambda j: 2/math.pi*math.sqrt(mu(j))
    tB=math.pi/6+eta; delta=al(m)/(4*nu)*math.sin(math.pi/4)*math.sin(math.pi/8); logeps=math.log(delta/2)+n*math.log(math.sin(tB))
    mx={j:setup(n,j) for j in (m,k)}
    def P(j,th):                         # sign, log|p_j|
        v,l=ferrers(n,j,th); return np.sign(v),np.log(np.abs(v)+1e-300)+l-mx[j]
    def g(th,ph,ref):                    # g * exp(-ref)
        s1,l1=P(m,th); s2,l2=P(k,th)
        return s1*np.exp(np.clip(l1-ref,-700,700))*np.cos(m*ph)-delta*np.exp(np.clip(n*np.log(np.sin(th))-ref,-700,700))*np.cos(n*ph)+s2*np.exp(np.clip(l2+logeps-ref,-700,700))*np.cos(k*ph)
    def rest(th,ph,ref,band):            # the terms of g without the main term of the zone
        s1,l1=P(m,th); s2,l2=P(k,th); mid=-delta*np.exp(np.clip(n*np.log(np.sin(th))-ref,-700,700))*np.cos(n*ph)
        return mid+(s2*np.exp(np.clip(l2+logeps-ref,-700,700))*np.cos(k*ph) if band else s1*np.exp(np.clip(l1-ref,-700,700))*np.cos(m*ph))
    def zone(j,lo,hi,p,b,target,ref):
        # psi from its differential equation, on a fine grid
        G=np.linspace(lo,hi,400001); Q=nu**2*(1-mu(j)**2/np.sin(G)**2); dQ=nu**2*2*mu(j)**2*np.cos(G)/np.sin(G)**3
        assert np.all(np.sqrt(Q)>np.abs(dQ)/(4*Q)),'(A1)'
        h=G[1]-G[0]; s,l=P(j,G); u=np.sqrt(np.sin(G))*s*np.exp(l-l.max()); du=np.gradient(u,h)
        psi=np.unwrap(np.arctan2(u,du/np.sqrt(Q)))
        inv=lambda y: np.interp(y,psi,G)
        cells=[i for i in range(math.floor(psi[0]/math.pi)-1,math.ceil(psi[-1]/math.pi)+1) if i*math.pi-math.pi/4>=psi[0] and (i+1)*math.pi+math.pi/4<=psi[-1]]
        bad=0; cnt=0; worst=1e9
        for i in cells:
            for l_ in (0,1):
                f0=(l_+.5)*math.pi/p; f1=f0+math.pi/p; sg=np.sign(math.sin((i+.5)*math.pi)*math.cos(p*(f0+f1)/2))
                if sg!=target: continue
                q=math.pi/4; a0,a1=i*math.pi,(i+1)*math.pi
                V=[(a0-q,f0+b),(a0-q,f1-b),(a0+q,f1+b),(a1-q,f1+b),(a1+q,f1-b),(a1+q,f0+b),(a1-q,f0-b),(a0+q,f0-b)]
                t=np.linspace(0,1,401)
                E=[(V[c][0]+(V[(c+1)%8][0]-V[c][0])*t,V[c][1]+(V[(c+1)%8][1]-V[c][1])*t) for c in range(8)]
                sides=[E[c] for c in (0,2,4,6)]; cuts=[E[c] for c in (1,3,5,7)]
                ps,fs=np.concatenate([e[0] for e in sides]),np.concatenate([e[1] for e in sides]); val=g(inv(ps),fs,ref)*(-target)
                pc,fc=np.concatenate([e[0] for e in cuts]),np.concatenate([e[1] for e in cuts]); tc=np.tile(np.abs(t-.5)>.01,4)
                main=-target*P(j,inv(pc))[0]*np.sign(np.cos(p*fc)); rth=inv(pc); rf=float(np.max(n*np.log(np.sin(rth)))+math.log(delta)); oth=rest(rth,fc,rf,target<0)*(-target)
                c=g(np.array([inv((a0+a1)/2)]),np.array([(f0+f1)/2]),ref)[0]*target
                worst=min(worst,val.min()/np.abs(val).max(),oth.min()); bad+=(val.min()<=0) or (main[tc].min()<=0) or (oth.min()<=0) or (c<=0); cnt+=1
        return len(cells),cnt,bad,worst
    th=np.linspace(ta,tb,2001); s1,l1=P(m,th); A3=np.all(np.exp(l1-logeps)+delta*np.exp(n*np.log(np.sin(th))-logeps)<al(k)/nu*math.sin(math.pi/4)*math.sin(math.pi/112))
    b=math.pi/(8*m)
    print(f'n={n} eta={eta} (A3) {A3}; band: rows, tested, failures, min ratio =',zone(m,tB,math.pi-tB,m,b,-1,math.log(delta)),'; cap:',zone(k,ta,tb,k,b,1,logeps),flush=True)
run(20,0.02,0.042,0.080); run(40,0.01,0.040,0.086); run(41,0.01,0.040,0.086)
