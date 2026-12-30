# Curated by Paata Ivanisvili
# (2.4), (2.5): R(X) for k=2 by quadrature on the sphere; is phi(X)=0!1! det(f_i(x_j))/Delta(x) an eigenvalue with an eigenvector w that does not depend on X?
import numpy as np, sys
sys.path.insert(0,'/tmp/n129t')
P=np.polynomial.polynomial
exec(open('t1.py').read().split('def test')[0])
rng=np.random.default_rng(5)
gl,wl=np.polynomial.legendre.leggauss(40); ph=2*np.pi*np.arange(80)/80
def R(x,mus,t):
    d=len(t); out=np.zeros((2**d,2**d),complex)
    for c,w in zip(gl,wl):
        s=np.sqrt(1-c*c)
        for f in ph:
            v=np.array([np.sqrt((1+c)/2),np.sqrt((1-c)/2)*np.exp(1j*f)])
            H=x[1]*np.eye(2)+(x[0]-x[1])*np.outer(v,v.conj())
            e=np.exp(1j*(mus[0]*H[0,0]+mus[1]*H[1,1]))
            T=np.array([[1.0+0j]])
            for tt in t: T=np.kron(T,H-tt*np.eye(2))
            out+=w/2/len(ph)*e*T
    return out
for degs in [(1,0),(1,1),(2,1),(0,3)]:
    polys=[P.polyfromroots(rng.normal(size=d)+1j*rng.normal(size=d)).astype(complex) if d else np.array([1+0j]) for d in degs]
    mus=np.array([0.7,-0.4])
    g=wr_poly(polys,mus)[:sum(degs)+1]; C=g[-1]; t=P.polyroots(g)
    def phi(x):
        M=np.array([[P.polyval(xx,p)*np.exp(1j*m*xx) for xx in x] for p,m in zip(polys,mus)])
        return np.linalg.det(M)/C/(x[1]-x[0])
    mats=[]
    for _ in range(5):
        x=rng.normal(size=2)+1j*rng.normal(size=2)*0.5
        mats.append(R(x,mus,t)-phi(x)*np.eye(2**sum(degs)))
    A=np.vstack(mats); s=np.linalg.svd(A,compute_uv=False)
    print(degs,'smallest singular value of the stacked matrices (5 different X):',s[-1],' next:',s[-2],' largest:',s[0])
