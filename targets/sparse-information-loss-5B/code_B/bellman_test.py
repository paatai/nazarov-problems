# Curated by Paata Ivanisvili
# heuristic numerics (m=2,n=1, symmetric field): is E B(f^2, h+F[f]) - B(1,h) >= 0 for all profiles f>=0 of mean 1 ?  B = s^q 2F1(-q/2,1/4-q/2;1/2;-(V/s)^2)
import numpy as np, sys
from scipy.special import hyp2f1
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
sys.argv=[sys.argv[0]]+sys.argv[1:]
import profile_search as ps
from profile_search import field, field_grad, N, rng
q=float(sys.argv[3]) if len(sys.argv)>3 else 0.25
modes=int(sys.argv[4]) if len(sys.argv)>4 else 8
a,b=-q/2,0.25-q/2
tt=np.linspace(0,1,4001); y=1-tt**4
F1=CubicSpline(tt,hyp2f1(a,0.5-b,0.5,y)); F2=CubicSpline(tt,hyp2f1(a+1,0.5-b,1.5,y))
def B(f,V):
    r=f**4+V**2; t=np.clip(f/r**0.25,0,1); BB=r**(q/2)*F1(t); BV=q*(0.5-q)*V*r**(q/2-1)*F2(t); Bf=2/f*(q*BB-V*BV)
    return BB,Bf,BV
x=np.arange(N)/N
Phi=np.concatenate([[np.cos(2*np.pi*j*x) for j in range(1,modes+1)],[np.sin(2*np.pi*j*x) for j in range(1,modes+1)]])
def J(v,full=False):
    th=v[:-1] @ Phi; h=v[-1]; e=np.exp(th-th.max()); f=e/e.mean(); f=f+1e-9
    F=field(f); BB,Bf,BV=B(f,h+F); b0,_,b0V=B(np.array([1.0]),np.array([h]))
    var=(np.log(f+1e-3)**2).mean()*0+((f-1)**2).mean()
    nrm=((np.sqrt(f)-1)**2).mean()+1e-12
    val=BB.mean()-b0[0]
    if full: return val,nrm,f,F
    gf=(Bf+field_grad(f,BV))/N; gh=BV.mean()-b0V[0]
    S=val/nrm
    gn=(1-1/np.sqrt(f))/N
    gf=gf/nrm-val/nrm**2*gn; gh=gh/nrm
    gth=f*gf-(gf @ f)*f/N
    return S,np.concatenate([Phi @ gth,[gh]])
if __name__=='__main__':
    # small amplitude check: should be O(eps^3)
    v=np.zeros(2*modes+1); v[0]=1e-2; v[-1]=0.7; val,nrm,_,_=J(v,True); print('small step ratio',val/nrm)
    v0=rng.normal(size=2*modes+1)*0.5; g=J(v0)[1]; d=rng.normal(size=2*modes+1); e=1e-5
    print('grad',g @ d,(J(v0+e*d)[0]-J(v0-e*d)[0])/(2*e))
    for trial in range(int(sys.argv[5]) if len(sys.argv)>5 else 8):
        v=np.concatenate([rng.normal(size=2*modes)*rng.choice([0.3,1,2])/np.tile(np.arange(1,modes+1),2),[rng.normal()*rng.choice([0.2,1,4])]])
        r=minimize(J,v,jac=True,method='L-BFGS-B',options=dict(maxiter=300))
        val,nrm,f,F=J(r.x,True); fh=np.abs(np.fft.fft(f))/N
        print('trial',trial,'ratio',round(r.fun,5),'val',round(val,5),'nrm',round(nrm,4),'h',round(r.x[-1],3),'min/max f',round(f.min(),4),round(f.max(),3),'tail',round(fh[N//4:3*N//4].max(),6),flush=True)
