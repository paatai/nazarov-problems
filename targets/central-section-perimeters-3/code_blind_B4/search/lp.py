# exploration: linear program for the multipliers (floating point)
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.special import iv, modstruve
M0=np.sqrt(np.pi**2/4-1)
N=48; ph=np.arange(N)*np.pi/N          # directions on [0,pi)
frq=np.abs(np.fft.fftfreq(N,1/N))*2.   # |D| on functions with period pi: frequencies 2j
absD=lambda G: np.real(np.fft.ifft(np.fft.fft(G,axis=-1)*frq,axis=-1))
mean=lambda G: np.mean(G,axis=-1)
c_,s_=np.cos(ph),np.sin(ph)
class Basis:
    """list of multipliers; for given (rho,x) returns arrays loc[k,comp], ker[k,comp,phi]; comps: const, Q=e(om)xe(om) for each om, det"""
    def __init__(self,TD,F,Phi,Th,oms):
        self.TD,self.F,self.Phi,self.Th=TD,F,Phi,Th; self.oms=np.array(oms); self.n=2+len(TD)+len(F)+len(Phi)+len(Th)
        self.names=['c1','c2']+[f'TD{t}' for t in TD]+[f'F{t}' for t in F]+[f'Phi{t}' for t in Phi]+[f'Th{t}' for t in Th]
    def comp(self,rho,x):
        om=self.oms; no=len(om); nc=no+2; n=self.n+1
        loc=np.zeros((n,nc)); G=np.zeros((n,nc,N)); X=x*x; a=x*c_; b=-x*s_; s=np.sqrt(1+a*a)
        C=np.cos(ph[None,:]-om[:,None]); S_=np.sin(om[:,None]-ph[None,:])   # <tau,e>, <n,e>
        tt=C*C; nt=C*S_; nn=S_*S_; q11=np.cos(om)**2; q22=np.sin(om)**2; t=rho-1
        # index 0: -E2 (normalization)
        G[0,0]=-rho*b*b*(2+3*a*a)/s; G[0,1:1+no]=-rho*((1+b*b)/s**3*tt-2*a*b*(1/s+1/s**3)*nt); G[0,-1]=rho/s**3
        loc[1,0]=rho*mean(s)-1
        G[2,0]=rho*s-1
        k=3
        for (i,m,j) in self.TD:     # rho^i a s^-m b^(2j)
            r=rho**i; g=r*a*s**-m*b**(2*j); ga=r*b**(2*j)*(s**-m-m*a*a*s**(-m-2)); gb=r*a*s**-m*(2*j*b**(2*j-1) if j>0 else 0*b)
            G[k,0]=i*g*a+ga*(1+a*a)+gb*a*b; G[k,1:1+no]=-ga*tt-gb*nt; k+=1
        for i in self.F:            # F=rho^i
            f=rho**i; f1=i*f; f2=i*i*f
            G[k,0]=(f2+3*f1)*a*a*b*b-f1*a*a-2*f; G[k,1:1+no]=-4*f1*a*b*nt+f1*a*a*nn; 
            loc[k,1:1+no]+=t*2*f*(1+X*q22)+f*rho*X*q22; loc[k,0]+=-f*(2*rho-1)*X; loc[k,-1]=-2*f*t; k+=1
        for (i,j,m) in self.Phi:    # t^i X^j (1+X)^-m/2
            P=t**i*X**j*(1+X)**(-m/2); Py=rho*(i*t**(i-1) if i>0 else 0)*X**j*(1+X)**(-m/2)
            PX=t**i*((j*X**(j-1) if j>0 else 0)*(1+X)**(-m/2)-m/2*X**j*(1+X)**(-m/2-1))
            loc[k,0]=Py*X+2*PX*X*(1+X)+P*(2+X); loc[k,1:1+no]=-2*PX*X*q11-P; k+=1
        for (i,j,m) in self.Th:
            P=t**i*X**j*(1+X)**(-m/2); Py=rho*(i*t**(i-1) if i>0 else 0)*X**j*(1+X)**(-m/2)
            PX=t**i*((j*X**(j-1) if j>0 else 0)*(1+X)**(-m/2)-m/2*X**j*(1+X)**(-m/2-1))
            loc[k,1:1+no]=(2*P+Py+2*(1+X)*PX)*X*q22+P; loc[k,-1]=-2*(P+X*PX); k+=1
        loc=loc+t*mean(G); ker=absD(G)/(2*np.pi)*(np.pi/N)      # sum over phi in [0,pi) of ker*A  = (1/4pi) int_0^{2pi} |D|G A
        return loc,ker
def solve(B,pts,Abox,rounds=12,cap=1e3,verbose=True,tol=1e-6,wt=None):
    """maximize t.  pts: list of (rho,x). Abox(rho,a)->(lo,hi) arrays"""
    data=[]
    for rho,x in pts:
        loc,ker=B.comp(rho,x); lo,hi=Abox(rho,x*c_,x); data.append((loc,ker,lo,hi))
    nc=len(B.oms)+2; rows=[];rhs=[]; n=B.n
    def add(ip,ic,A):
        loc,ker,lo,hi=data[ip]; r=loc[:,ic]+ker[:,ic]@A; rho,x=pts[ip]
        sc=(x*x+(rho-1)**2+1e-3) if ic==0 else 1.
        tt=x*x if ic==0 else 0.
        rows.append(np.r_[-r[1:],tt]/sc); rhs.append(r[0]/sc)
    for ip in range(len(pts)):
        for ic in range(nc):
            lo,hi=data[ip][2:]; add(ip,ic,(lo+hi)/2)
    # equalities at (1,0): handled by including points near (1,0)
    c=np.zeros(n+1); c[-1]=-1
    for it in range(rounds):
        res=linprog(c,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=[(-cap,cap)]*n+[(None,10)],method='highs')
        if res.status!=0: print('LP status',res.status,res.message); return None
        z=np.r_[1.,res.x[:-1]]; worst=0; new=0
        for ip in range(len(pts)):
            loc,ker,lo,hi=data[ip]; L=z@loc; K=np.tensordot(z,ker,1); val=L+np.where(K>0,K*lo,K*hi).sum(-1)
            val[0]-=res.x[-1]*pts[ip][1]**2
            for ic in np.nonzero(val<-tol)[0]:
                add(ip,ic,np.where(K[ic]>0,lo,hi)); new+=1; worst=min(worst,val[ic])
        if verbose: print(f'  round {it}: t={res.x[-1]:.4f} new={new} worst={worst:.2e} rows={len(rows)}',flush=True)
        if new==0: break
    return res.x[-1],z,data
# ---- planar bounds (numerical tables)
def upper_sym(rho0,mu=np.linspace(.2,6,1200)):
    J1=np.pi*(iv(1,mu)+modstruve(-1,mu)); return np.min(mu*np.pi-2*rho0*np.log(mu*J1))
def lower_rh(rho0): return 2*rho0*np.log(np.sqrt(np.pi**2/4-rho0**2)/(2*rho0))
if __name__=='__main__':
    for r in (.57,.6,.7,.8,.9,1,1.1,1.2,M0): print(r,upper_sym(r),lower_rh(r))
