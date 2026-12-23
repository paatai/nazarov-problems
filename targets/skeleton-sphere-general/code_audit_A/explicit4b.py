# Curated by Paata Ivanisvili
# Audit: one explicit configuration of four points for Theorem 4. Second program, independent of skel.hpp: numpy Newton for all critical points, polished with mpmath (30 digits); separatrices with DOP853 in arc length.
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
mp.mp.dps=30
def run(A,rtol):
    n=len(A); Aa=np.array(A)
    def g(p): z=complex(p[0],p[1]); s=np.sum(1/(z-Aa)); return np.array([s.real,-s.imag])-n*np.array(p)/(1+abs(z)**2)
    def H(p):
        z=complex(p[0],p[1]); s=-np.sum(1/(z-Aa)**2); q=1+abs(z)**2; return np.array([[s.real,-s.imag],[-s.imag,-s.real]])-n*(np.eye(2)/q-2*np.outer(p,p)/q**2)
    rng=np.random.default_rng(1); st=list(rng.normal(size=(1500,2)))+[np.array([i*.01,j*.01]) for i in range(-8,9) for j in range(-8,9)]; C=[]
    for p in st:
        p=np.array(p,float)
        for _ in range(60):
            try: h=np.linalg.solve(H(p),g(p))
            except np.linalg.LinAlgError: break
            m=np.hypot(*h); p=p-h*min(1,.2/m) if m>0 else p
            if m<1e-14 or np.hypot(*p)>1e3: break
        if np.hypot(*p)<50 and np.hypot(*g(p))<1e-9 and all(np.hypot(*(p-c))>1e-8 for c in C): C.append(p)
    Am=[mp.mpc(a) for a in A]
    G=lambda x,y: [mp.re(sum(1/(mp.mpc(x,y)-a) for a in Am))-n*x/(1+x*x+y*y), -mp.im(sum(1/(mp.mpc(x,y)-a) for a in Am))-n*y/(1+x*x+y*y)]
    C=[(lambda r: np.array([float(r[0]),float(r[1])]))(mp.findroot(G,(mp.mpf(c[0]),mp.mpf(c[1])),tol=1e-40)) for c in C]
    Uv=lambda p: float(sum(mp.log(abs(mp.mpc(*p)-a)) for a in Am)-mp.mpf(n)/2*mp.log(1+mp.mpf(p[0])**2+mp.mpf(p[1])**2))
    mx=[c for c in C if np.linalg.det(H(c))>0]; print('  %d critical points in the chart (and possibly infinity): %d maxima'%(len(C),len(mx)))
    for c in sorted(C,key=lambda c:-Uv(c)):
        ev,V=np.linalg.eigh(H(c)); sad=ev[1]>0; e=[]
        if sad:
            for k,sg,nm in ((0,1,'down'),(0,-1,'down'),(1,1,'up'),(1,-1,'up')):
                s=-1 if nm=='down' else 1; tg=Aa if nm=='down' else np.array([complex(*m) for m in mx])
                if nm=='down':
                    f=lambda l,p: -g(p)/np.hypot(*g(p)); hit=lambda l,p: np.min(np.abs(complex(p[0],p[1])-tg))-1e-4; T=50; ms=.05
                else:
                    f=lambda l,p: g(p)*(1+p[0]**2+p[1]**2)**2; hit=lambda l,p: min(np.min(np.abs(complex(p[0],p[1])-tg))-1e-3,1e3-np.hypot(p[0],p[1])); T=1e5; ms=np.inf
                hit.terminal=True
                sol=solve_ivp(f,[0,T],c+1e-5*sg*V[:,k],method='DOP853',rtol=rtol,atol=rtol*1e-2,events=hit,max_step=ms); q=complex(*sol.y[:,-1]); j=int(np.argmin(np.abs(q-tg)))
                if sol.status!=1: nm+='(no end)'
                e.append(nm+':'+('infinity' if abs(q)>5e2 else (('a%d' if nm=='down' else 'max%d')%(j+1))))
        print('  %-6s (%.10f, %.10f) U=%.12f  eigenvalues %.4g, %.4g  %s'%('saddle' if sad else 'max',c[0],c[1],Uv(c),ev[0],ev[1],' '.join(e)))
A=[.6644069049-.4297964097j,-.6644069049+.4297964097j,.6508126892+.2854272901j,-.6508126892-.2854272901j]
print('a1..a4 =',A)
for r in (1e-9,1e-12): print(' tolerance',r); run(A,r)
