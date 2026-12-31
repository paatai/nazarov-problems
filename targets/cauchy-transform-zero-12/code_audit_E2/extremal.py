# Curated by Paata Ivanisvili
# Audit of constructor_A_ends: independent maximization over univalent functions on the outside of |w-1|<r (compositions of slit maps, Loewner), x_1=0, x_2=oo.
# f = q+c_1q^2+.. at 0 (q=w), 1/f = kap(1/w+c_2/w^2+..) at oo.  (1) range of c_1 against the disc of Theorem E1; (2) range of J = c_1c_2/kap (6.1).
import sys, numpy as np, torch
torch.set_num_threads(1); torch.set_default_dtype(torch.float64)
def jet(par,r,n):                                                               # g on |zeta|>1: value, g', g'' at zeta0=-1/r; g = A zeta+B+O(1/zeta) at oo
    z=torch.tensor(-1/r+0j,dtype=torch.complex128); z1=torch.tensor(1+0j,dtype=torch.complex128); z2=0*z1; A=z1; B=0*z1
    for k in range(n):
        e=torch.exp(1j*par[2*k]); a=1+par[2*k+1]**2; b=2*a-2; x=z/e
        u=a*(x+1/x)+b; y=(u+torch.sqrt(u-2)*torch.sqrt(u+2))/2; y=torch.where(abs(y)<1,1/y,y)
        J1=1-1/x**2; J2=2/x**3; Y1=1-1/y**2; Y2=2/y**3; y1=a*J1/Y1; y2=(a*J2-Y2*y1**2)/Y1/e          # derivatives of e*k(z/e)
        z2=y2*z1**2+y1*z2; z1=y1*z1; z=e*y; A,B=a*A,a*B+b*e
    t=torch.exp(2j*par[2*n]); z2=(2*t/z**3)*z1**2+(1-t/z**2)*z2; z1=(1-t/z**2)*z1; z=z+t/z
    return z,z1,z2,A,B
def data(par,r,n):
    z,z1,z2,A,B=jet(par,r,n); c1=z2/(2*r*z1); s=r/z1; f1=s*A/r; f0=s*(-A/r+B-z); return c1,-f0/f1,1/f1                # c_1, c_2, kap
def best(fun,r,n,tries,rng):
    b=None
    for _ in range(tries):
        x0=np.empty(2*n+1); x0[0:2*n:2]=rng.uniform(0,2*np.pi)+np.linspace(0,rng.uniform(-3,3),n); x0[1:2*n:2]=rng.exponential(.35,n)+.05; x0[2*n]=rng.uniform(0,np.pi)
        p=torch.tensor(x0,requires_grad=True); o=torch.optim.LBFGS([p],lr=1,max_iter=400,history_size=20,line_search_fn='strong_wolfe',tolerance_grad=1e-11,tolerance_change=1e-14)
        def cl():
            o.zero_grad(); v=-fun(*data(p,r,n)); v.backward(); return v
        try: o.step(cl)
        except Exception: continue
        with torch.no_grad(): d=[complex(t) for t in data(p,r,n)]; v=float(fun(*[torch.tensor(t) for t in d]))
        if np.isfinite(v) and (b is None or v>b[0]): b=(v,d)
    return b
if __name__=='__main__':
    from two_discs import Dom
    rng=np.random.default_rng(5); n=12
    for r in (.8,.5):
        D=Dom([(1+0j,r)]); cP,_=D.solve(0); cQ,_=D.solve(1); p,pp=D.dh0(cP),D.dh0(cQ); cs,R=-(p+pp),(p-pp).real; dev=[]
        for a in np.arange(8)*np.pi/4:
            v,d=best(lambda c1,c2,k:(np.exp(-1j*a)*c1).real,r,n,4,rng); dev.append(v-((np.exp(-1j*a)*cs).real+R))
        print('r=%.1f (1) support function of the range of c_1 in 8 directions minus that of the disc (c_*=%.6f, R=%.6f):'%(r,cs.real,R),' '.join('%.1e'%t for t in dev),flush=True)
        h=[]; ex=[]
        for a in np.arange(12)*np.pi/6:
            v,d=best(lambda c1,c2,k:(np.exp(-1j*a)*c1*c2/k).real,r,n,8,rng); h.append(v); ex.append(d[0]*d[1]/d[2])
        h=np.array(h); print('      (2) support function of J in 12 directions:',np.round(h,4)); print('          widths in 6 directions:',np.round(h[:6]+h[6:],4),' extreme points:',np.round(ex[:7],3),flush=True)
