# Curated by Paata Ivanisvili
# accurate removal functional for E=[1-dl,1] (canonical measure) by the arctan formula; maximise over densities with D in [0,1]
import numpy as np, sys
from scipy.optimize import linprog
def grid(s,dl,k=1.0):
    a=1-dl; X=30/s+3
    g=lambda lo,hi,n:np.geomspace(lo,hi,n)
    h=dl/200
    r=np.concatenate([[0],g(h,X,int(70*k))])
    left=a-r; right=1+r; inn=a+dl*(1-np.cos(np.linspace(0,np.pi,int(40*k)+1)))/2
    return np.unique(np.concatenate([left,inn,right])),a
def run(s,dl,k=1.0,C1=False,iters=40,start=0,verbose=False):
    e,a=grid(s,dl,k); A,B=e[:-1],e[1:]; w=B-A; n=len(w); mid=(A+B)/2; c=1-dl/2; ee=dl/2
    # evaluation points: Gauss 3 points in every cell outside E
    out=(mid<a)|(mid>1); gx=np.array([-.7745966692,0,.7745966692]); gw=np.array([5,8,5])/18
    T=[];W=[];C=[]
    for i in np.where(out)[0]:
        # substitution near the end point of E: weight 1/sqrt(G^2-1)
        if abs(A[i]-1)<1e-12 or abs(B[i]-a)<1e-12:
            q=np.sqrt(w[i])*(gx+1)/2; r=q*q; jac=2*q*np.sqrt(w[i])*gw
            t=1+r if abs(A[i]-1)<1e-12 else a-r
        else: t=mid[i]+w[i]/2*gx; jac=w[i]*gw
        Gv=(t-c)/ee; T.append(t); W.append(jac*np.sign(Gv)/np.sqrt(Gv*Gv-1)/(np.pi*ee)); C+= [i]*3
    T=np.concatenate(T);W=np.concatenate(W);C=np.array(C)
    M=np.log(np.abs(T[:,None]-A))-np.log(np.abs(T[:,None]-B)); M=M/w # u'(t) from mass in the cell
    lo,hi=e[0],e[-1]; Hf=lambda t:(s/2/np.pi)*np.log((hi-t)/(t-lo))   # density s/2pi outside
    H0=Hf(T); Den=np.zeros((len(T),n)); Den[np.arange(len(T)),C]=1/w[C]
    def J(x): H=M @ x+H0; V=np.pi*(Den @ x)+s/2; return np.log(s)+(W*np.arctan(H/V)).sum(),H,V
    k0=np.argmin(abs(e-a)); TT=np.tri(len(e),n,-1); Cum=TT-TT[k0]
    AA=[np.hstack([Cum,np.ones((len(e),1))]),np.hstack([-Cum,-np.ones((len(e),1))])]; BB=[1+s*(e-a)/2/np.pi,-s*(e-a)/2/np.pi]
    AA=np.vstack(AA);BB=np.concatenate(BB)
    inE=(mid>a)&(mid<1)
    x=np.where(inE,0,s*w/2/np.pi); nE=inE.sum(); th=np.linspace(0,np.pi,nE+1); x[inE]=np.diff(th)/np.pi*(1+s*dl/2/np.pi) # arcsine start, D(a)=0
    if start==1: x=np.where(mid>1,np.where(mid<1+2*np.pi/s*.5,0,x),x)
    d=0.; v,H,V=J(x); tr=.5
    for it in range(iters):
        g=(W*V/(H*H+V*V)) @ M-(W*H/(H*H+V*V)) @ (np.pi*Den); fl=.05*s*w/2/np.pi
        r=linprog(np.concatenate([-g,[0]]),A_ub=AA,b_ub=BB,bounds=list(zip(np.maximum(0,x-tr*np.maximum(x,fl)),x+tr*np.maximum(x,fl)))+[(0,1)],method='highs')
        if r.status!=0: tr/=2; continue
        v2,H2,V2=J(r.x[:n])
        if v2>v+1e-7: x=r.x[:n];v,H,V=v2,H2,V2;d=r.x[n];tr=min(.5,tr*1.3)
        else: tr/=2
        if tr<1e-3: break
    if verbose: print([(round(float(m),3),round(float(xx/ww*2*np.pi/s),2)) for m,xx,ww in zip(mid,x,w)][::4])
    return v-np.log(4/dl)-.5*np.log(1+s*s/4), v-np.log(4/dl), x[inE].sum()
if __name__=="__main__":
    for dl in (.05,.1,.2,.3,.45,.6,.8,.98):
        L=[]
        for s in (.1,.2,.3,.5,.7,.9,1.2,1.6,2.1,2.7,3.4):
            r=max((run(s,dl,start=q) for q in (0,1)),key=lambda t:t[0]); L.append((s,round(r[0],4),round(r[1]*np.pi/(s*dl),2)))
            if r[0]<-.03 and s>.3: break
        print("delta=%.2f: (s, sup b, loss/(s delta/pi)):"%dl,L,flush=True)
