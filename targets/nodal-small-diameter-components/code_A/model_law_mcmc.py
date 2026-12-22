# Curated by Paata Ivanisvili
# Markov chain for the comparison law D_{S_0,eta} of Sections 5-6 (numerical evidence only, not used in the proof).
# Prints the mean of 3*Phi directly from X^4-12X^2Y+12Y^2, the value of formula (6.1), and the moments of the threshold modes.
import numpy as np, sys
from scipy.special import gammaln, jn_zeros
j=jn_zeros(0,1)[0]
def lJ(k):
    s=0.;t=1.
    for i in range(60):
        s+=t; t*=-(j/2)**2/((i+1)*(k+i+1))
    return k*np.log(j/2)-gammaln(k+1)+np.log(s)
lJ1=lJ(1); Lam=lambda k:k/j-np.exp(lJ(k+1)-lJ(k))
lmu=lambda k:np.log(2*np.pi/j)+np.log(k*k+1+2*j*Lam(k))+2*(lJ(k)-lJ1)
def run(L,chains,burn,sweeps,seed):
    rng=np.random.default_rng(seed); K=2
    while lJ(K+1)>=-L: K+=1
    lK=np.log(K)
    ke=max(k for k in range(2,3*K+20,2) if lJ(k)>=-L-1.9*lK); ko=max(k for k in range(3,3*K+20,2) if lmu(k)>=-L-5.9*lK)
    E=list(range(2,ke+1,2)); O=list(range(3,ko+1,2)); S=E+O; n=len(S)
    e=.5+len(E); o=1+len(O); Y=e+o
    # scaled variables: d_k=eta*b_k (even), sqrt(eta)*b_k (odd); |a_k|^2=a0^2*r_k*|b_k|^2
    r=np.array([np.exp(2*(lJ1-lJ(k))-(2*L if k%2==0 else L)) for k in S])
    M=8*max(ke,2*ko); th=np.pi*np.arange(M)/M
    ex=np.exp(1j*np.outer(S,th)); lam=np.array([Lam(k) for k in S])
    b=np.zeros((chains,n),complex); a2=rng.chisquare(2*Y,chains)
    f=np.zeros((chains,M)); d=np.zeros((chains,M)); dp=np.zeros((chains,M)); dl=np.zeros((chains,M))
    step=np.array([min(.3/len(E),1/np.sqrt(2*Y*x)) if k%2==0 else min(.5/k/np.sqrt(len(O)),1/np.sqrt(2*Y*x)) for k,x in zip(S,r)]); acc=np.zeros(n)
    out=[]
    for it in range(burn+sweeps):
        for i,k in enumerate(S):
            p=step[i]*(rng.normal(size=chains)+1j*rng.normal(size=chains)); z=2*np.real(p[:,None]*ex[i][None])
            lr=-a2*r[i]*(np.abs(b[:,i]+p)**2-np.abs(b[:,i])**2)
            if k%2==0:
                nf=f+z; con=nf+d*dl+(d*d+dp*dp)/(2*j)
                ok=(2*con.max(1)<=1)&(np.log(rng.random(chains))<lr); f[ok]=nf[ok]
            else:
                zp=2*np.real(1j*k*p[:,None]*ex[i][None]); nd,ndp,ndl=d+z,dp+zp,dl+lam[i]*z
                con=f+nd*ndl+(nd*nd+ndp*ndp)/(2*j)
                ok=(2*con.max(1)<=1)&(np.log(rng.random(chains))<lr); d[ok]=nd[ok];dp[ok]=ndp[ok];dl[ok]=ndl[ok]
            b[ok,i]+=p[ok]; acc[i]+=ok.mean()
        if it<burn and it%25==24:
            step*=np.exp((acc/25-.35)); acc[:]=0
        # a0^2 (1/2+sum r|b|^2) is Gamma(Y)
        a2=rng.gamma(Y,1,chains)/(.5+(r*np.abs(b)**2).sum(1))
        if it>=burn and it%2==0:
            a0=np.sqrt(a2); R=a2[:,None]*r*np.abs(b)**2; A=a0[:,None]*np.sqrt(r)*b
            val=0
            for al in rng.uniform(0,2*np.pi,4):
                re=2*np.real(A*np.exp(1j*al*np.array(S)))
                U=a0+sum(re[:,i]*(-1)**(k//2) for i,k in enumerate(S) if k%2==0); V=sum(re[:,i]*(-1)**((k+1)//2) for i,k in enumerate(S) if k%2)
                for ph in np.pi*np.arange(5)/5:
                    c,s=np.cos(ph),np.sin(ph); X=c*U+s*V; Yp=c*c*e+s*s*o; val=val+(X**4-12*X**2*Yp+12*Yp**2)/20
            Ro=R[:,len(E):].sum(1); Re=R[:,:len(E)].sum(1)
            fm=3*(3/8*(a2+2*Re-2*e)**2+3/8*(2*Ro-2*o)**2+2/8*(a2+2*Re-2*e)*(2*Ro-2*o))-.75*a2**2-2.25*(R**2).sum(1)
            out.append([val.mean(),fm.mean(),a2.mean(),R[:,E.index(ke)].mean(),R[:,-1].mean(),R[:,-2].mean(),Ro.mean()])
    out=np.array(out); B=out[:len(out)//10*10].reshape(10,-1,out.shape[1]).mean(1); m=B.mean(0); s=B.std(0)/3
    print("log(1/eta)=%g K=%d ke=%d ko=%d e=%.1f o=%d acc %.2f..%.2f"%(L,K,ke,ko,e,o,(acc/sweeps).min(),(acc/sweeps).max()))
    for nm,x,y in zip(["3Phi direct","3Phi formula (6.1)","a0^2","R(ke)","R(ko)","R(ko-2)","sum of odd R"],m,s): print("   %-20s %10.2f +- %.2f"%(nm,x,y))
    print("   3Phi/o^2 = %.2f, bound p(0)/o^2 = %.2f"%(m[0]/o**2,6-9/7*(Y/o)**2),flush=True)
print("Curated by Paata Ivanisvili")
for L,ch,bu,sw in [(20,200,1500,2500),(50,150,1500,2000)]: run(L,ch,bu,sw,int(L))
