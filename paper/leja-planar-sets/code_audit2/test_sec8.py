# Curated by Paata Ivanisvili
# desc = Lemma 8.2, blockI = Lemma 8.3, g_inf and sum = Lemma 8.1; all inequalities are lhs <= rhs, so max(lhs/rhs) must be at most 1.
# Lemmas 8.1-8.3 for real Leja sequences: Green functions of unions of tiny discs (discs as charges; relative error O(eps/sigma) ~ 1/n)
import numpy as np
from leja_num import poly,cantor,leja
def solve(xs,eps,y):
    # charges q_j (harmonic measure of the discs at y) and c with -log|x_i-y| + sum q_j log|x_i-x_j| + q_i log eps + c = 0
    n=len(xs);D=np.abs(xs[:,None]-xs[None]);np.fill_diagonal(D,eps);M=np.ones((n+1,n+1));M[:n,:n]=np.log(D);M[n,n]=0
    r=np.append(np.log(np.abs(xs-y)),1.0); s=np.linalg.solve(M,r); return s[:n],s[n]
def green(xs,eps,y,x):
    q,c=solve(xs,eps,y); return -np.log(np.abs(x-y))+(np.log(np.abs(x[:,None]-xs[None])) @ q)+c,q
s2=np.sqrt(2)
m=20001;sq=np.array([0,1,1+1j,1j])/s2;tr=np.array([0,1,.5+np.sqrt(3)/2*1j])
sets={'square':poly(sq,m),'triangle':poly(tr,m),'bent 60':poly(np.array([np.exp(1j*np.pi/3),0,1]),m,False),'square, one side Cantor':np.concatenate([poly(sq[[1,2,3,0]],m,False),cantor(12)*(sq[1]-sq[0])+sq[0]])}
for nm,Z in sets.items():
    n=96; x=leja(Z,n+1,Z[137]); d=.05/n**2; sig=d/(3*np.e); eps=sig**2/n; k1=np.log(2*n/sig);k2=np.log2(2*n);l=np.log(np.e*n/d)
    sepmin=min(np.abs(x[:j]-x[j]).min() for j in range(1,n+1))
    # T: sup over points of K and circles |z-x_j|=eps of log(||w_N||/|w_N|)
    LZ=np.zeros(len(Z));T=0
    for N in range(1,n+1):
        LZ=LZ+np.log(np.abs(Z-x[N-1])+1e-300);top=LZ.max(); xs=x[:N];D=np.abs(xs[:,None]-xs[None]);np.fill_diagonal(D,eps);T=max(T,(top-np.log(D).sum(1)).max())
    N=n; w=np.log(np.abs(Z[:,None]-x[None,:N])+1e-300).sum(1); top=w.max(); worst={k:-np.inf for k in ('desc','blockI','g_inf','sum')}; ratio=dict(worst); cnt=dict.fromkeys(worst,0)
    def upd(k,l_,r_): worst[k]=max(worst[k],l_-r_); ratio[k]=max(ratio[k],l_/r_); cnt[k]+=1
    ys=[x[3]+eps*1.0001,x[N//2]+eps*1.0001j,x[N-2]-eps*1.0001,(x[5]+x[6])/2,Z[777]]
    info=[]
    for y in ys:
        lhs=top-np.log(np.abs(y-x[:N])).sum(); gam=[];viol=0
        for mm in range(N):
            g,q=green(x[mm+1:N+1],eps,y,x[mm:mm+1]); gam.append(g[0])
        gam=np.array(gam); 
        upd('desc',lhs,gam.sum()+1)       # tau=1: l=0
        for r in range(1,int(k2)+1):
            a=max(0,N-2**r);b=N-2**(r-1)
            if b<=0: break
            upd('blockI',gam[a:b].sum(),64*np.sqrt(k1*k2*(T+1))+8*k1*k2)
            J=x[b:N];gi,_=green(J,eps,y,x[a:b]); ginf=-0; q,c=solve(J,eps,y); upd('g_inf',c,(2*T+2)/len(J)); upd('sum',gi.sum(),(2*T+2)*(1+(b-a)/len(J)))
        info.append('%.1f/%.1f'%(lhs,gam.sum()))
    print('%-24s n %d sep/(3 sigma) %.1f  T %.1f  C l^4: l^4=%.0f  log(||w||/|w(y)|) / sum gamma: %s   max(lhs-rhs): %s  max(lhs/rhs): %s  evaluations: %s'%(nm,n,sepmin/(3*sig),T,l**4,' '.join(info),{k:round(float(v),2) for k,v in worst.items()},{k:round(float(v),3) for k,v in ratio.items()},cnt),flush=True)
