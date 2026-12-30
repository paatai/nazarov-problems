# Curated by Paata Ivanisvili
# test for the audit of n050 D3 with n=2, d=3 (Coulomb kernel z/|z|^3): homogeneous hierarchical measures on the grid 2^N x 2^N x 2^N, point masses at the finest level (self-interaction omitted).
# Letters, first = largest scale: V = 8 subcells (dim 3), Q,R,T = 4 subcells in the xy-, yz-, xz-plane (dim 2=n), X,Y,Z = 2 subcells in the direction x,y,z (dim 1=n-1).
# D(r)=mu(B)/r^2: V halves it when one zooms in, Q,R,T keep it, X,Y,Z double it. P(r)=mu(B)/r: X,Y,Z keep it ((n-1)-flat ranges).
# (a) energy int |R mu|^2 dmu/(max D)^2: Theorem 5* says that infinitely many dips are impossible for a bounded transform. (b) Lemma 6.1: min over lines W of int int |v-v'|^2 |y-z|^-3 = tr M - lambda_max(M).
import numpy as np
def pat(c):
    A=np.zeros((2,2,2)); s={'V':(2,2,2),'Q':(2,2,1),'R':(1,2,2),'T':(2,1,2),'X':(2,1,1),'Y':(1,2,1),'Z':(1,1,2)}[c]; A[:s[0],:s[1],:s[2]]=1; return A
cache={}
def grids(n):
    if n not in cache:
        g=np.concatenate([np.arange(0,n+1),np.arange(-n+1,0)]).astype(np.float32); X=np.meshgrid(g,g,g,indexing='ij'); r2=X[0]**2+X[1]**2+X[2]**2; r2[0,0,0]=1; k=r2**-1.5; k[0,0,0]=0
        cache.clear(); cache[n]=(X,k)
    return cache[n]
def run(word):
    A=np.ones((1,1,1))
    for c in word: A=np.kron(A,pat(c))
    A/=A.sum(); n=A.shape[0]; X,k=grids(n); F=np.fft.rfftn(A,(2*n,)*3,axes=(0,1,2)); e=0
    for i in range(3): e=e+np.fft.irfftn(F*np.fft.rfftn(X[i]*k),(2*n,)*3,axes=(0,1,2))[:n,:n,:n]**2
    M=np.zeros((3,3));
    for i in range(3):
        for j in range(i,3): M[i,j]=M[j,i]=(np.fft.irfftn(F*np.fft.rfftn(X[i]*X[j]*k),(2*n,)*3,axes=(0,1,2))[:n,:n,:n]*A).sum()
    D=[1./n**2]; P=[1./n]; m=1.; l=float(n)
    for c in word: m/={'V':8,'Q':4,'R':4,'T':4,'X':2,'Y':2,'Z':2}[c]; l/=2; D.append(m/l**2); P.append(m/l)
    D=np.array(D); w=np.linalg.eigvalsh(M); return (e*A).sum()/D.max()**2,D.min()/D.max(),(w[0]+w[1])/P[0],np.trace(M)/P[0]
if __name__=='__main__':
    print('(a) word: energy/(max D)^2, min D/max D')
    for w in ['QQQQQQQ','VX','VXVY','VXVYVZ','VXVXVX','VVXX','VVVXXX','VVXXVY','VVYYVX','QVXQVY','QQVVXXQ','VVXXQQQ','VXQVYRV']: r=run(w); print('   %-9s %.3f   %.2e'%(w,r[0],r[1]))
    print('(b) word: (tr M-lambda_max)/(P h), tr M/(P h) (~ the energy A of the small scales)')
    for w in ['VVVV','XVVV','XXVVV','XXXVVV','XXXXVVV','XXQQQ','XXXQQQ','XXXRRR','XYXYVV','XXXYYYV','XXXXVXV','VXXXXVV']: r=run(w); print('   %-9s %.3f   %.3f'%(w,r[2],r[3]))
