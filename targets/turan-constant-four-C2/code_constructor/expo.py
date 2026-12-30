# Curated by Paata Ivanisvili
# exponential weight: R(s)=sup over densities with D in [0,1] of int_0^inf e^{-x} log|Phi_+| dx ; need R(s) < C+0.5 log(C^2+s^2/4) at C=log 4. Also the solution C1(s) of C+0.5log(C^2+s^2/4)=R(s)
import numpy as np
from scipy.optimize import linprog, brentq
def setup(s,k=1.):
    X=20/s+15; r=np.geomspace(3e-3,X,int(120*k)); e=np.unique(np.concatenate([-r,[0],r,np.linspace(0,6,int(90*k)+1)])); e=e[np.concatenate([[True],np.diff(e)>1e-9])]; a,b=e[:-1],e[1:]; w=b-a;n=len(a);mid=(a+b)/2;lo,hi=e[0],e[-1];c=(lo+hi)/2;H=(hi-lo)/2
    gx=np.array([-.8611363116,-.3399810436,.3399810436,.8611363116]);gw=np.array([.3478548451,.6521451549,.6521451549,.3478548451])/2
    inn=np.where((mid>0)&(mid<14))[0]; t=np.concatenate([mid[i]+w[i]/2*gx for i in inn]); W=np.concatenate([w[i]*gw for i in inn])*np.exp(-t); W/=W.sum(); C=np.repeat(inn,4)
    G=(np.log(np.abs(t[:,None]-a)+1e-300)-np.log(np.abs(t[:,None]-b)+1e-300))/w; Gf=(s/2/np.pi)*np.log((H-(t-c))/(H+(t-c))); Den=np.zeros((len(t),n)); Den[np.arange(len(t)),C]=1/w[C]
    k0=np.argmin(abs(e)); T=np.tri(len(e),n,-1); Cum=T-T[k0]
    A=np.vstack([np.hstack([Cum,np.ones((len(e),1))]),np.hstack([-Cum,-np.ones((len(e),1))])]); B=np.concatenate([1+s*e/2/np.pi,-s*e/2/np.pi])
    return dict(n=n,w=w,mid=mid,W=W,G=G,Gf=Gf,Den=Den,A=A,B=B,s=s,e=e)
def R(P,x): Z=-(P['G'] @ x+P['Gf'])+1j*(np.pi*(P['Den'] @ x)+P['s']/2); return (P['W']*np.log(abs(Z))).sum(),Z
def supR(s,starts=(.3,.6,1.,1.6),iters=50,k=1.):
    P=setup(s,k);n=P['n'];best=(-9,None)
    for z in starts:
        j=np.argmin(abs(P['mid']-z)); c=np.zeros(n+1); c[max(0,j-1):j+2]=-1; r=linprog(c,A_ub=P['A'],b_ub=P['B'],bounds=[(0,None)]*n+[(0,1)],method='highs'); x=r.x[:n]; v,Z=R(P,x);tr=.5
        for it in range(iters):
            g=((np.conj(Z)/abs(Z)**2)[:,None]*(-P['G']+1j*np.pi*P['Den'])).real.T @ P['W']; d=tr*np.maximum(x,.1*np.minimum(P['w'],.1)*max(s,1)/2/np.pi)
            r=linprog(np.concatenate([-g,[0]]),A_ub=P['A'],b_ub=P['B'],bounds=list(zip(np.maximum(0,x-d),x+d))+[(0,1)],method='highs')
            if r.status!=0: tr/=2;continue
            v2,Z2=R(P,r.x[:n])
            if v2>v+1e-6: x,v,Z=r.x[:n],v2,Z2;tr=min(.6,tr*1.3)
            else: tr/=2
            if tr<2e-3: break
        if v>best[0]: best=(v,x)
    return best,P
if __name__=="__main__":
    c4=np.log(4)
    for s in (.1,.3,.6,1.,1.5,2.,3.,4.,6.,9.,14.):
        (v,x),P=supR(s); need=c4+.5*np.log(c4**2+s*s/4); C1=brentq(lambda C:C+.5*np.log(C*C+s*s/4)-v,1e-6,20)
        print("s=%.1f R(s)=%.4f need<%.4f margin %.4f ; removal alone gives C<=%.4f ; mass in (0,3): %.3f"%(s,v,need,need-v,C1,x[(P['mid']>0)&(P['mid']<3)].sum()),flush=True)
