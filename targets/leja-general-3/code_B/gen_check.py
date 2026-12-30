# Curated by Paata Ivanisvili
# numerical check of the generator A = A_C + b d^2/ds^2 + psi_z on polygons: positivity of the jump density P + psi_z and (G)
import numpy as np, sys
def mesh(V,closed=True,q=0.12,hmin=1e-5):
    a=[];b=[];E=[]
    n=len(V); m=n if closed else n-1
    for e in range(m):
        A,B=V[e],V[(e+1)%n]; Lh=abs(B-A)/2; u=(B-A)/abs(B-A)
        t=[0.0]; h=hmin
        while t[-1]<Lh:
            h=max(hmin,q*(t[-1]+hmin)); h=min(h,0.03); t.append(min(Lh,t[-1]+h))
        t=np.array(t)
        for i in range(len(t)-1): a.append(A+u*t[i]); b.append(A+u*t[i+1]); E.append(e)
        for i in range(len(t)-1,0,-1): a.append(B-u*t[i]); b.append(B-u*t[i-1]); E.append(e)
    return np.array(a),np.array(b),np.array(E)
def logint(x,a,b):
    # average of log|x-z| over the panel [a,b] (exact)
    L=np.abs(b-a); u=(b-a)/L; w=(x-a)/u; s=w.real; y=np.abs(w.imag)
    def F(t): 
        r2=t*t+y*y
        return np.where(r2>0,0.5*t*np.log(np.where(r2>0,r2,1)),0)-t+y*np.arctan2(t,np.where(y>0,y,1e-300))*(y>0)
    return (F(s)-F(s-L))/L
def build(V,closed=True,**k):
    a,b,E=mesh(V,closed,**k); mid=(a+b)/2; L=np.abs(b-a)
    M=logint(mid[:,None],a[None,:],b[None,:])   # M_ij = mean of log|x_i - .| over panel j ; unknown = panel masses
    Mi=np.linalg.inv(M); one=np.ones(len(mid)); mu=Mi @ one; mu/=mu.sum()
    A=2*np.pi*(Mi-np.outer(Mi @ one,one @ Mi)/(one @ Mi @ one))   # (A R)_j = 2 pi * mass of psi on panel j
    P=A.T/L[None,:]*0+A/ L[None,:].T*0 if False else A/(L[:,None]*L[None,:])  # P(z_i,z_j) density per ds ds
    return a,b,E,mid,L,mu,A,P
def test(V,closed,zs,p,cst=0.5,c1=0.05,**k):
    a,b,E,mid,L,mu,A,P=build(V,closed,**k); Vv=np.array(V); off=P-np.diag(np.diag(P))
    print('panels',len(mid),' min offdiag P',off[~np.eye(len(mid),dtype=bool)].min(),' mu min',mu.min())
    out=[]
    for z0 in zs:
        i=np.argmin(np.abs(mid-z0)); z=mid[i]; d=np.min(np.abs(z-Vv)); tau=(b[i]-a[i])/L[i]
        r=np.abs(mid-z); r[i]=1e-300; q=np.real(tau**2/np.where(r>1e-200,mid-z,1)**2)
        x=np.clip((r/d-cst/2)/(cst/2),0,1); chi=x*x*x*(10-15*x+6*x*x); chi[i]=0
        S=np.minimum(1/np.maximum(r,1e-9)**2,d**(p-2)/np.maximum(r,1e-9)**p)
        num=np.sum(chi*(q-c1*S)*mu); az=d*d*num/np.sum((1-chi)*mu)
        R=chi*(q-c1*S)-az/d**2*(1-chi)          # for b = 1
        psi=(A @ R)/(2*np.pi)/L                    # density in z'
        far=r>cst*d/4
        ratio=(psi[far]*d/P[i][far])             # b = eps d : psi*eps d / P = eps*ratio
        # local part r<cst d/4 : P ~ 2/(pi r^2)
        near=(~far)&(np.arange(len(mid))!=i); rn=(psi[near]*d*np.pi*r[near]**2/2).min() if near.any() else 0
        j=np.argmin(np.where(far,psi*d/P[i],np.inf)); out.append((z,d,az,ratio.min(),mid[j],rn))
        print('z=%s d=%.4g a_z=%.2f min psi/P (eps=1) = %.3f at z\'=%s ; near part %.3f'%(np.round(z,4),d,az,ratio.min(),np.round(mid[j],4),rn),flush=True)
    return out
if __name__=="__main__":
    Lsh=[0,1,1-1j,-1-1j,-1+1j,1j]
    test(Lsh,True,[0.3,0.1,0.03,0.01,0.001,0.01j,1-0.01j,1-0.1j,-1-0.5j,-1-0.99j,0.99],3.0)
