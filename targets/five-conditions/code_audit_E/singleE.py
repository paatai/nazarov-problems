# Curated by Paata Ivanisvili
# Single examples without gluing, with a.e. positive weights (auditor's simplification of Section A).  W_k = w([0,2^-k)) = 1/(k+1), V_k = v([0,2^-k)) = exp(-sqrt k);
# v, w constant on R_j = [2^-j-1,2^-j), v = w = 1 off [0,1) (the averages over [0,1) are 1, so Delta_J = 0 for all J that are not one of I_k = [0,2^-k)).
#  Example 1': v = 1, a_J = <w>_J^(-1/2) for all J.        Example 2': a_{I_k} = 2^-k exp(sqrt(k)/2) (= (k+1)^(-1/2) (<v><w>)^(-1/2)), a_J = (<v>_J <w>_J)^(-1/2) for the other J.
# All dyadic test intervals: brute force (truncated, depth D); I_m and R_j and their subintervals by direct sums without cancellation for large depth.
import numpy as np
from exE import consts, show, spine
def direct(Vm,Wm,c,ms):
    """tests at I_m: relaxed, middle, full, for X=w,Y=v and X=v,Y=w; direct sums, no differences of large numbers"""
    n=len(c); Av=np.abs(2*Vm[1:]/Vm[:-1]-1); Aw=np.abs(2*Wm[1:]/Wm[:-1]-1); out={}
    for nm,X,Y in (('Sw',Wm,Vm),('Sv',Vm,Wm)):
        g=c*Aw*Av*np.sqrt(X[:-1]/Y[:-1])                     # a|AA|<X>_{I_k}
        u=c*Aw*Av/np.sqrt(X[:-1]*Y[:-1])                     # a|AA|/|I_k| : factor of X(I) for I_k containing I
        dY=np.concatenate([Y[:-1]-Y[1:],[Y[-1]]]); Cu=np.cumsum(u); r=[]
        for m in ms:
            G=np.cumsum(g[m:]); G=np.concatenate([G,[G[-1]]]) if m<n else np.zeros(1); d=dY[m:]
            up=Cu[m-1]*X[m] if m else 0.0
            rel=(G**2*d).sum()/X[m]; mid=((G+up)**2*d).sum()/X[m]; full=mid+((Cu[:m]*X[m])**2*dY[:m]).sum()/X[m]
            r.append((rel,mid,full))
        # subintervals I of R_j: T(X chi_I) = X(I) Cu[j'] on I_j'\I_{j'+1}, j'<j, and X(I) Cu[j] on I_j;  X(I) <= X(R_j)
        F=np.concatenate([[0],np.cumsum(Cu**2*dY[:-1])]); xR=X[:-1]-X[1:]
        out[nm]=(np.array(r).max(0),r,(xR*(F[:-1]+Cu**2*Y[:-1])).max())
    t=lambda s:np.cumsum(s[::-1])[::-1]
    out['c2w']=(t(c**2*Aw**2*Wm[:-1])/Wm[:-1]).max(); out['c2v']=(t(c**2*Av**2*Vm[:-1])/Vm[:-1]).max(); out['c1']=(c**2).max(); return out
if __name__=='__main__':
    for D in (6,9,12):
        k=np.arange(D+1.0); W=1/(k+1); V=np.exp(-np.sqrt(k)); one=2.0**-k
        v,w=spine(one,W,D); show("Ex 1' depth %d"%D,consts(v,w,lambda l,i,V_,W_: W_**-0.5,D))
        v,w=spine(V,W,D); show("Ex 2' depth %d"%D,consts(v,w,lambda l,i,V_,W_: np.where((i==0)&(l<D),(l+1.0)**-0.5,1.0)*(V_*W_)**-0.5,D))
    k=np.arange(200001.0); print("Ex 1': sum in (2w) at [0,1), partial sums over k<10^2,..,10^5:",[round(float(((k[:n]/(k[:n]+2))**2/(k[:n]+1)).sum()),3) for n in (100,1000,10000,100000)],'(grows like log n)')
    n=40000; k=np.arange(n+1.0); W=1/(k+1); V=np.exp(-np.sqrt(k)); c=(k[:-1]+1)**-0.5; ms=[0,1,2,3,5,10,30,100,300,1000,3000,10000]
    o=direct(V,W,c,ms); print("Ex 2', depth %d: (1) %.3f  (2w) %.3f  (2v) %.3f"%(n,o['c1'],o['c2w'],o['c2v'])); 
    print('   (Sv) at I_m, m =',ms); 
    for j,q in enumerate(('relaxed','middle','full')): print('      ',q,[round(float(r[j]),3) for r in o['Sv'][1]])
    print('      subintervals of R_j, full:',round(float(o['Sv'][2]),3))
    print('   (Sw) at I_m relaxed:',[round(float(r[0]),3) for r in o['Sw'][1]],'; divided by sqrt(m+1):',[round(float(r[0]/(m+1)**.5),3) for m,r in zip(ms,o['Sw'][1])])
    print('   bounds of the text: (2w)<=2, (2v)<=13, (Sv) relaxed<=169')
    print('=== Example 2 of the forward audit, direct sums'); 
    for L in (2,3,8,16,32,64):
        n=L*L; k=np.arange(n+1.0); o=direct(2.0**(-k/L),np.ones(n+1)*1.0,np.full(n,1.0/L),list(range(0,n,max(1,n//200)))); print('L=%-3d (1) %.4f (2w) %.4f (2v) %.4f | (Sw) relaxed %.3f | (Sv) relaxed, middle, full: %.3f %.3f %.3f, subintervals %.3f'%((L,o['c1'],o['c2w'],o['c2v'],o['Sw'][0][0])+tuple(o['Sv'][0])+(o['Sv'][2],)))
    # the coefficients of one common sequence: bounded?
    j=np.arange(0,400.0); wR=2.0**(j+1)/((j+1)*(j+2)); vR=2.0**(j+1)*(np.exp(-np.sqrt(j))-np.exp(-np.sqrt(j+1))); print('min of w on [0,1): %.4f, min of v (Ex 2\'): %.4f; sup of the coefficients: Ex 1\' %.4f, Ex 2\' %.4f'%(wR.min(),vR.min(),wR.min()**-.5,max((wR*vR).min()**-.5,(2.0**-j*np.exp(np.sqrt(j)/2)).max())))
