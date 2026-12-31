# Curated by Paata Ivanisvili
# test of Lemma 4 (first phase) on comb continua over a C-shaped tube, with prescribed non-constant level beta
import numpy as np, sys
N=int(sys.argv[1]); amp=float(sys.argv[2]); C0=float(sys.argv[3]); seed=int(sys.argv[4]); gap=float(sys.argv[5])
m=3000; rng=np.random.default_rng(seed)
# boundary of tube around the arc |z|=1, angle gap..2pi-gap, half width w, rounded ends; arclength parametrization
w=float(sys.argv[6]); a=gap; b=2*np.pi-gap
def curve(n):
    L=[(b-a)*(1+w),np.pi*w,(b-a)*(1-w),np.pi*w]; T=sum(L); s=(np.arange(n)+.5)/n*T; z=np.zeros(n,complex)
    c=np.cumsum([0]+L)
    i=(s<c[1]); t=a+(s[i])/(1+w); z[i]=(1+w)*np.exp(1j*t)
    i=(s>=c[1])&(s<c[2]); ph=(s[i]-c[1])/w; z[i]=np.exp(1j*b)*(1+w*np.exp(1j*ph))
    i=(s>=c[2])&(s<c[3]); t=b-(s[i]-c[2])/(1-w); z[i]=(1-w)*np.exp(1j*t)
    i=(s>=c[3]); ph=np.pi+(s[i]-c[3])/w; z[i]=np.exp(1j*a)*(1+w*np.exp(1j*ph))
    return z,T/n
z,h=curve(m)
D=np.abs(z[:,None]-z[None,:]); np.fill_diagonal(D,1); A=np.log(D)*h; A[range(m),range(m)]=h*(np.log(h/2)-1)
B=np.block([[A,-np.ones((m,1))],[h*np.ones((1,m)),np.zeros((1,1))]])
om=np.linalg.solve(B,np.r_[np.zeros(m),1.0])[:m]
beta=amp*np.cos(3*np.angle(-z))*1.0
nu=np.linalg.solve(B,np.r_[-beta,0.0])[:m]
tau=N*om+nu; print("min N om/|nu| ratio",round((N*om/np.maximum(abs(nu),1e-9)).min(),2),"min tau",tau.min())
S=np.concatenate([[0],np.cumsum(tau*h)]); S*=N/S[-1]; edge=np.arange(m+1)*h
fine,hf=curve(40*m); sf=(np.arange(40*m)+.5)*hf; Sf=np.interp(sf,edge,S)
off=rng.random(); idx=np.searchsorted(Sf,np.arange(N)+off); idx=np.minimum(idx,40*m-1)
tips=fine[idx]; tg=np.roll(fine,-1)-np.roll(fine,1); tg/=abs(tg); nin=1j*tg      # inner normal (counterclockwise curve)
dl=1/np.interp(sf,(np.arange(m)+.5)*h,tau)
dep=np.concatenate([np.linspace(0,1,25)[1:],np.linspace(1,C0,12)[1:]])
hairs=(tips[:,None]+dep[None,:]*(dl[idx]*nin[idx])[:,None]).ravel()
inner=fine[::4]+C0*(dl*nin)[::4]
pts=np.concatenate([tips,hairs,inner]); print("N",N,"spacing min/max",dl.min(),dl.max(),"half width",w)
u=np.zeros(len(pts)); k=int(rng.integers(N)); seen=np.zeros(N,bool); bad=0; margin=[]
for t in range(N):
    if k>=N:
        bad+=1; q=np.abs(pts[k]-tips); j=int(np.argmin(q)); r=np.where(seen,9e9,q).min(); print('  non-tip at t=%d: nearest missing tip %.1f spacings away, missing tips %d, beta here %.2f, beta at missing %.2f'%(t,r/dl[idx][j],(~seen).sum(),np.interp(sf[idx[j]],(np.arange(m)+.5)*h,beta),np.interp(sf[idx[int(np.argmin(np.where(seen,9e9,q)))]],(np.arange(m)+.5)*h,beta)))
    else:
        bad+=seen[k]; seen[k]=True
    with np.errstate(divide='ignore'): u+=np.log(np.abs(pts-pts[k]))
    if t<N-1:
        k=int(np.argmax(u)); margin.append(u[:N].max()-u[N:].max())
print("wrong selections among the first N:",bad,"all tips visited:",bool(seen.all()),"min margin tips - rest: %.4f (t=%d), last margins %s"%(min(margin),int(np.argmin(margin))+1,np.round(margin[-3:],2)))
lev=u[N:]; near=np.concatenate([hairs*0+1,inner*0]).real
print("level error of complete crystal on inner curve:",np.round(np.std(u[N+len(hairs):]+np.interp(sf[::4],(np.arange(m)+.5)*h,beta)),3))
