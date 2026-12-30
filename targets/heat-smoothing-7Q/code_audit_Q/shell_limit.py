# Curated by Paata Ivanisvili
# n -> infinity limit (1/n) log F(s) for g_0 = indicator of a thin shell |x| = ystar*sqrt(n)
import numpy as np, warnings
from scipy.optimize import minimize
warnings.filterwarnings('ignore')
def ell0(ly): return ly-np.exp(2*ly)/2+0.5
def ell(u,lv): return -u*u/2+lv-np.exp(2*lv)/2+0.5
def obj(z,s,rho,r,m,ys):
    y=np.exp(z[0]); val=ell0(z[0]); k=1
    for j in range(m,0,-1):
        e=np.exp(-rho[j]*s); sg=np.sqrt(1-e*e); u=z[k]; v=np.exp(z[k+1])
        val+=r**(m+1-j)*ell(u,z[k+1]); k+=2; y=np.sqrt((e*y+sg*u)**2+sg*sg*v*v)
    e=np.exp(-rho[0]*s); sg=np.sqrt(1-e*e); 
    sn=1/np.cosh(z[k]); cs=np.tanh(z[k])          # angle parametrised by z in R
    u=(ys*cs-e*y)/sg; v=ys*sn/sg
    out=val+r**(m+1)*ell(u,np.log(v))
    return out if np.isfinite(out) else -1e6
def polish(f,z):
    n=len(z); h=1e-3
    for _ in range(12):
        g=np.zeros(n); H=np.zeros((n,n)); I=np.eye(n)*h; f0=f(z)
        for i in range(n):
            g[i]=(8*(f(z+I[i])-f(z-I[i]))-(f(z+2*I[i])-f(z-2*I[i])))/(12*h)
            for j in range(i,n): H[i,j]=H[j,i]=(f(z+I[i]+I[j])-f(z+I[i]-I[j])-f(z-I[i]+I[j])+f(z-I[i]-I[j]))/(4*h*h)
        try: st=np.linalg.solve(H,g)
        except Exception: break
        if np.abs(st).max()>1: st=st/np.abs(st).max()
        if f(z-st)>f0+1e-12: st=st*0.3
        z=z-st
        if np.abs(st).max()<1e-13: break
    return z,H
def Lam(s,rho,r,m,ys,z0=None):
    f=lambda z:-obj(z,s,rho,r,m,ys)
    best=None
    if z0 is not None: 
        z,H=polish(f,z0); return -f(z),z,np.linalg.eigvalsh(H).min()
    for k0 in (0,0.5,1):
        for p in (0.3,1.0,2.0):
            st=np.concatenate([[k0*np.log(ys)]]+[np.array([0.0,0.0])]*m+[[p]])
            res=minimize(f,st,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12,maxiter=20000,maxfev=20000))
            z,H=polish(f,res.x); v=-f(z)
            if np.isfinite(v) and (best is None or v>best[0]+1e-12): best=(v,z,np.linalg.eigvalsh(H).min())
    return best
def second(s,rho,r,m,ys,h=None):
    h=h or 0.01*min(s,1.0)*3
    b=Lam(s,rho,r,m,ys); z=b[1]
    vals=[Lam(s+k*h,rho,r,m,ys,z)[0] for k in range(-3,4)]
    c=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90]); return b[0],(c @ np.array(vals))/h**2,b[2]
if __name__=="__main__":
    print("one average, exponent q (m=0, r=q): min over ystar, s of Lambda''")
    for q in (1.5,1.9,2.0,2.1,2.5,3.0):
        row=[(second(s,[1.0],q,0,ys)[1],ys,s) for ys in (0.3,0.7,1.5,3.0) for s in (0.05,0.2,0.6,1.5)]
        print(q,"min","%.6f at ystar=%.1f s=%.2f"%min(row),flush=True)
    print("iterated: r, m, lambda -> min Lambda''")
    for r,m in ((1.8,1),(1.9,1),(1.8,2)):
        for lam in (0.25,1.0,2.0,5.0,20.0):
            row=[(second(s,[lam**j for j in range(m+1)],r,m,ys)[1],ys,s) for ys in (0.3,0.7,1.5,3.0) for s in (0.05,0.2,0.6)]
            print(r,m,"q=%.2f"%r**(m+1),"lambda",lam,"min %.6f at ystar=%.1f s=%.2f"%min(row),flush=True)
