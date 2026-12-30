# Curated by Paata Ivanisvili
# All explicit families: factor = all k-subsets of {1..m1} (cubes [a,b]^k), all orthants (parity=0) or even number of minus signs (parity=1), n2-fold product.
# s=k n2, d=m1 n2 (+ unused dimensions allowed).
import numpy as np, sys
from scipy.special import gammaln
from codes import ab, funs, L, DL
_c={}
def F_of_g(g):
    key=round(g,12)
    if key not in _c:
        a,b=ab(1.0/g); _c[key]=(a,b,funs(a,b))
    return _c[key]
lC=lambda n,k: gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
def fac(k,m1,parity,eta=1.0,planes=None):
    """planes=None: all k-subsets; planes=p: p mutually orthogonal k-planes (then m1=pk)"""
    lnN=(lC(m1,k) if planes is None else np.log(planes))+(k-parity)*np.log(2)
    g=np.exp(-(lnN+np.log(eta))/k)
    if g>=0.4999: return None
    a,b,(S,D,Sm,Dm,So,Do)=F_of_g(g)
    P=S+Sm;Q=S-Sm;DP=D+Dm;DQ=D-Dm;B=2*So;DB=2*Do
    if parity==0: w=P**k; M=k*DP*P**(k-1)
    else: w=0.5*(P**k+Q**k); M=0.5*k*(DP*P**(k-1)+DQ*Q**(k-1))
    f=0.5 if parity else 1.0
    if planes is None:
        for j in range(max(0,2*k-m1),k):
            c=np.exp(lC(k,j)+lC(m1-k,k-j))*f
            w=w+c*P**j*B**(k-j)
            M=M+c*((j*DP*P**(j-1)*B**(k-j) if j>0 else 0)+(k-j)*DB*P**j*B**(k-j-1))
    else:
        w=w+(planes-1)*f*B**k; M=M+(planes-1)*f*k*DB*B**(k-1)
    return eta*w,eta*M,a,b
def best(s,d):
    r=[]
    for n2 in range(1,s+1):
        if s%n2: continue
        k=s//n2
        for parity in (0,1):
            if parity and k<3: continue
            for m1 in range(k+1,d//n2+1):
                q=fac(k,m1,parity)
                if q: r.append((n2*np.sum(q[1]*q[0]**(n2-1))*DL,k,m1,n2,parity,'sub',q[2],q[3]))
            for p in range(2,d//(n2*k)+1):
                q=fac(k,p*k,parity,planes=p)
                if q: r.append((n2*np.sum(q[1]*q[0]**(n2-1))*DL,k,p*k,n2,parity,'orth',q[2],q[3]))
    r.sort(key=lambda z:z[0]); return r[0]
if __name__=="__main__":
    d=int(sys.argv[1])
    for s in range(18,d-14):
        q=best(s,d); print('d',d,'s',s,'e',d-s,'T %.4f k %d m1 %d n2 %d parity %d %s a %.3f b %.3f'%q,flush=True)
