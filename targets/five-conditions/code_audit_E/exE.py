# Curated by Paata Ivanisvili
# Published version of Nazarov-Treil-Volberg (JAMS 12 (1999), Section 4): five conditions with arbitrary coefficients a_J > 0.
#  Delta_J f = (<f>_{J+} - <f>_{J-})/2,  A^w_J = Delta_J w/<w>_J,  T f = sum_J a_J |A^w_J| |A^v_J| <f>_J chi_J
#  (1) a_J^2 <v>_J <w>_J <= C;  (2w) sum_{J in I} a_J^2 (Delta_J w)^2 <v>_J |J| <= C w(I);  (2v) dual;
#  (Sw) testing of T on w: relaxed  int_I (sum_{J in I} a|AA|<w>_J chi_J)^2 v <= C w(I);  middle  int_I (T(w chi_I))^2 v;  full  int_R (T(w chi_I))^2 v;  (Sv) dual.
# Brute force: weights are step functions on [0,1) with 2^D equal cells, ALL dyadic test intervals inside [0,1) are used (floating point).
import numpy as np, sys
def haar_levels(f):
    """averages on all dyadic intervals: list, level l -> array of 2^l averages"""
    L=[np.asarray(f,dtype=float)]
    while len(L[-1])>1: L.append((L[-1][0::2]+L[-1][1::2])/2)
    return L[::-1]
def consts(v,w,a,D):
    """a: function(level, index array, <v>, <w>) -> coefficients.  returns the best constants of the five conditions (three forms of the testing conditions)"""
    V,W=haar_levels(v),haar_levels(w); A=[];AA=[];dv=[];dw=[]
    for l in range(D):
        dv.append((V[l+1][1::2]-V[l+1][0::2])/2); dw.append((W[l+1][1::2]-W[l+1][0::2])/2)
    a=[a(l,np.arange(2**l),V[l],W[l]) for l in range(D+1)]
    c1=max((a[l]**2*V[l]*W[l]).max() for l in range(D+1))
    b=[a[l]*np.abs(dv[l]/V[l])*np.abs(dw[l]/W[l]) for l in range(D)]
    def carl(d,X,Y):         # sup_I (1/<Y>_I) (1/|I|) sum_{J in I} a^2 d^2 <X>_J |J|
        s=np.zeros(2**D); best=0; 
        for l in range(D,-1,-1):
            if l<D: s=(s[0::2]+s[1::2])/2+a[l]**2*d[l]**2*X[l]
            best=max(best,(s/Y[l]).max())
        return best
    def test(X,Y):           # testing on X, integration against Y; X, Y lists of averages
        rel=mid=full=0
        for l in range(D+1):
            for i in range(2**l):
                n=2**(D-l); g=np.zeros(n)
                for m in range(l,D):
                    k=2**(m-l); g+=np.repeat(b[m][i*k:(i+1)*k]*X[m][i*k:(i+1)*k],n//k)
                y=Y[D][i*n:(i+1)*n]; h=2.0**-D; mass=X[l][i]*2.0**-l
                rel=max(rel,(g**2*y).sum()*h/mass)
                up=[b[m][i>>(l-m)]*mass*2.0**m for m in range(l)]          # J strictly containing I: a|AA| X(I)/|J|
                s=sum(up); mid=max(mid,((g+s)**2*y).sum()*h/mass)
                # full: outside I the value on K_m minus K_{m+1} (K_m the ancestor of level m) is up[0]+...+up[m]
                tot=((g+s)**2*y).sum()*h; c=0
                for m in range(l):
                    c+=up[m]; tot+=c**2*(Y[m][i>>(l-m)]*2.0**-m-Y[m+1][i>>(l-m-1)]*2.0**-(m+1))
                full=max(full,tot/mass)
        return rel,mid,full
    return dict(c1=c1,c2w=carl(dw,V,W),c2v=carl(dv,W,V),Sw=test(W,V),Sv=test(V,W))
def show(name,r): print('%-34s (1) %.4f | (2w) %.4f | (2v) %.4f | (Sw) rel %.4f mid %.4f full %.4f | (Sv) rel %.4f mid %.4f full %.4f'%((name,r['c1'],r['c2w'],r['c2v'])+r['Sw']+r['Sv']),flush=True)
def spine(Vm,Wm,D):
    """weights with masses Vm[k], Wm[k] on [0,2^-k), k<=D, constant on [2^-k-1,2^-k)"""
    N=2**D; v=np.empty(N); w=np.empty(N)
    for k in range(D): s=slice(N>>(k+1),N>>k); v[s]=(Vm[k]-Vm[k+1])*2.0**(k+1); w[s]=(Wm[k]-Wm[k+1])*2.0**(k+1)
    v[0]=Vm[D]*N; w[0]=Wm[D]*N; return v,w
if __name__=='__main__':
    eps=1e-9
    print('=== Example 1 (v=1, w=2^n on [0,2^-n), a=<w>^(-1/2)); off the support w=eps=1e-9, so that w is a weight')
    for n in (1,2,3,5,7,9):
        w=np.full(2**n,eps); w[0]=2.0**n; v=np.ones(2**n); show('n=%d'%n,consts(v,w,lambda l,i,V,W: W**-0.5,n))
    print('=== Example 2 (L, n=L^2), w=eps off I_n')
    for L in (2,3):
        n=L*L; D=n; s=2.0**(-np.arange(n+1)/L); v,_=spine(s,s,D); w=np.full(2**D,eps); w[0]=2.0**n
        a=lambda l,i,V,W: np.where((i==0)&(l<n),1.0/L,1.0)*(V*W)**-0.5
        show('L=%d'%L,consts(v,w,a,D))
    print('    L = 8, 16, 32, 64: direct sums in singleE.py')
    print('=== pair for (1): v=w=k+1 on [2^-k-1,2^-k), 2 off [0,1), a=1 (truncated at depth D: last cell has the average D+2)')
    for D in (6,9,11):
        N=2**D; v=np.empty(N)
        for k in range(D): v[N>>(k+1):N>>k]=k+1
        v[0]=D+2; show('D=%d'%D,consts(v,v,lambda l,i,V,W: np.ones(len(i)),D))
    print('    expected in this normalisation: (2w)=(2v)=12/4=3, relaxed testing (96 ln2-48)/16=%.4f'%((96*np.log(2)-48)/16))
