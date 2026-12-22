# extrapolation of the output of lattice_d3 (series mode): limit of <X^2>_n against the product of the limits of the two point-to-line second moments
import sys, numpy as np
G=[];X=[]
for l in open(sys.argv[1]):
    a=l.split()
    if a and a[0]=='G': G.append([float(v) for v in a[1:]])
    if a and a[0]=='X': X.append([float(v) for v in a[1:]])
G=np.array(G);X=np.array(X)
def fit(n,y,pw,lo,hi=10**9):
    m=(n>=lo)&(n<=hi); A=np.stack([n[m]**(-p) for p in pw],1); return np.linalg.lstsq(A,y[m],rcond=None)[0][0]
for lo in (20,40):
    print("point-to-line limits (M>=%d): forward %.6f backward %.6f product %.6f"%(lo,fit(G[:,0],G[:,1],[0,.5,1.5,2.5],lo),fit(G[:,0],G[:,2],[0,.5,1.5,2.5],lo),fit(G[:,0],G[:,1],[0,.5,1.5,2.5],lo)*fit(G[:,0],G[:,2],[0,.5,1.5,2.5],lo)))
# the Fourier grid (16 points) and the box (33 points) make a relative error of about 1e-4 at n=96 and below 1e-8 for n<=50, so only n<=hi is used
for hi in (40,50,60):
    for k in (3,4,5):
        print("n<=%d, powers n^{-j/2}, j=0..%d: limit of <X^2> ="%(hi,k),["%.5f"%fit(X[:,0],X[:,1],[j/2 for j in range(k+1)],lo,hi) for lo in (6,8,12,16)])
