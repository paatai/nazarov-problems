# Curated by Paata Ivanisvili
# test for the audit of n050 D2 (n=1, d=2): energy int|R mu|^2 dmu of homogeneous hierarchical measures whose density D(r)=mu(B)/r has dips.
# Letters (first = largest scale): S = 4 subcells (dimension 2, D falls by 2 when one zooms in), L = 2 cells side by side (D constant), P = 1 cell (dimension 0 = n-1, D rises by 2).
# (L) holds with k_1=1/2 for ranges PL PL ..., but only with k_1=0 for P^b. For comparison the kernel conj(z)/z^2, for which discs are reflectionless (Jaye-Nazarov): there dips can be cheap.
import numpy as np
pat={'S':np.array([[1,1],[1,1.]]),'L':np.array([[1,0],[1,0.]]),'P':np.array([[1,0],[0,0.]])}; cache={}
def kern(n):
    if n not in cache:
        g=np.concatenate([np.arange(0,n+1),np.arange(-n+1,0)]).astype(float); X,Y=np.meshgrid(g,g,indexing='ij'); z=X+1j*Y; z[0,0]=1; r=np.abs(z); K1=(z/r**2); K3=np.conj(z)**3/r**4; K1[0,0]=K3[0,0]=0
        cache.clear(); cache[n]=(np.fft.fft2(K1),np.fft.fft2(K3))
    return cache[n]
def en(word):
    A=np.ones((1,1))
    for c in word: A=np.kron(A,pat[c])
    A=A/A.sum(); n=A.shape[0]; F=np.fft.fft2(A,(2*n,2*n)); l=float(n); m=1.; D=[1/l]
    for c in word: m/={'S':4,'L':2,'P':1}[c]; l/=2; D.append(m/l)
    D=np.array(D); out=[(np.abs(np.fft.ifft2(F*K)[:n,:n])**2*A).sum()/D.max()**2 for K in kern(n)]; return out[0],out[1],D.min()/D.max()
print('word: energy/(max D)^2 for the Riesz kernel; for conj(z)/z^2; min D/max D')
for name,W in (('no dip',['L'*9,'L'*11]),('dips, k_1=1/2, more and more cycles',['SPL'*c for c in (1,2,3)]+['SSPLPL'*c for c in (1,)]+['LSSPLPLL','LSSSPLPLPLL'],),('dips, k_1=0, more cycles',['SP'*c for c in (1,2,3,4,5)]),('dips, k_1=0, deeper',['S'*b+'P'*b for b in (1,2,3,4,5)]),('dips, k_1=0, two cycles',['SSPPSSPP','SPLSPL','LSSPPLSSPPL'])):
    print(' '+name)
    for w in W: a,b,c=en(w); print('   %-14s %.3f   %.3f   %.1e'%(w,a,b,c))
