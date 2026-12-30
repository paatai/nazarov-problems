# Curated by Paata Ivanisvili
# own test for the audit of n041 D, Theorem 2. Homogeneous hierarchical measures in R^2, s=1.5, m=1.
# Word: S = all 4 subcells (dimension 2), L = 2 subcells side by side (dimension 1), D = 2 on the diagonal, P = 1 subcell (dimension 0). First letter = largest scale.
# All have (G2) with a uniform constant. Point masses on the finest grid, eps = grid step. D(r)=mu(B(x,r))r^(-s): 'S' lowers D towards small scales, 'L','D','P' raise it.
import numpy as np
s=1.5; cache={}
def kern(n):
    if n not in cache:
        g=np.concatenate([np.arange(0,n+1),np.arange(-n+1,0)]).astype(np.float64); X,Y=np.meshgrid(g,g,indexing='ij'); r2=X*X+Y*Y; r2[0,0]=1; k=r2**(-(s+1)/2); k[0,0]=0
        cache.clear(); cache[n]=(np.fft.rfft2(X*k),np.fft.rfft2(Y*k))
    return cache[n]
pat={'S':np.array([[1,1],[1,1.]]),'L':np.array([[1,0],[1,0.]]),'D':np.eye(2),'P':np.array([[1,0],[0,0.]])}; cnt={'S':4,'L':2,'D':2,'P':1}
def test(word):
    A=np.ones((1,1))
    for c in word: A=np.kron(A,pat[c])
    A=A/A.sum(); n=A.shape[0]; F=np.fft.rfft2(A,(2*n,2*n)); e=0
    for K in kern(n): e=e+np.fft.irfft2(F*K,(2*n,2*n))[:n,:n]**2
    a=[]; m=1.; l=float(n)
    for c in word+' ':
        a.append(m*l**(-s))
        if c!=' ': m/=cnt[c]; l/=2
    a=np.array(a); return (e*A).sum(),(a**2).sum(),a.max()**2,a
if __name__=='__main__':
    print('word: quotient sum a_k^2/(energy+Lambda^2); energy/sum a_k^2; min D/max D; number of scales with D>max D/2')
    fam=[['LS'*k for k in (1,2,3,4,5)],['LLSS'*k for k in (1,2)],['LLLSSS','LLLLSSSS','LLLLLSSSSS'],['SL'*k for k in (1,2,3,4,5)],['SSSLLL','SSSSLLLL','SSSSSLLLLL'],
         ['SSLL'*k for k in (1,2)],['DS'*k for k in (1,2,3,4,5)],['DDDSSS','DDDDSSSS','DDDDDSSSSS'],['PSSS'*k for k in (1,2)],['PPSSSSSS','SSSSSSPP','PSSPSSPSS'],['L'*k for k in (4,7,10)],['S'*k for k in (4,7,10)],['SSLLLLSS','LLSSSSLL','SSSLLSSSLL','LSLLSSLLSS']]
    worst=0
    for f in fam:
        for w in f:
            E,A2,L2,a=test(w); q=A2/(E+L2); worst=max(worst,q); print('  %-12s %.3f   %.4f   %.1e   %d'%(w,q,E/A2,a.min()/a.max(),(a>a.max()/2).sum()))
    import random; random.seed(1); R=[]
    for _ in range(150):
        w=''.join(random.choice('SSLDLSP') for _ in range(9)); E,A2,L2,a=test(w); R.append((A2/(E+L2),w,E/A2))
    R.sort(); print('150 random words of length 9: largest quotient',['%.3f %s'%(q,w) for q,w,_ in R[-3:]],' smallest energy/sum:',['%.4f %s'%(e,w) for e,w in sorted((r[2],r[1]) for r in R)[:3]]); print('largest quotient of all',max(worst,R[-1][0]))
