# Curated by Paata Ivanisvili
# Lemma 7(c) with delta=1/k: f = eps * sum of real sectoral harmonics Re (nu_j.theta)^k (one derivative costs a factor k, as in Claim 1).
# Is |P-A-V/2| <= C k^4 Lambda^3 uniformly in k?  Lambda = max |f| on {t(z)<=4/k} <= e^4 * max|f|. Also at a complex g with d(g)=1/2, where the
# local size of f is Lambda ~ eps e^{k/2}: eps is chosen so that k^2*Lambda is the same small number for all k.
import numpy as np, importlib.util
sp=importlib.util.spec_from_file_location("t2","t2_lemma7_complex_g.py"); t2=importlib.util.module_from_spec(sp); sp.loader.exec_module(t2)
def data(d,k,seed):                              # returns also q of the first harmonic: its maximum on {t(z)=t} is at cosh t q0 - i sinh t q1
    rng=np.random.default_rng(seed); B=[];C=[];Kk=[];Q0=None
    for _ in range(3):
        q,_=np.linalg.qr(rng.normal(size=(d,d))); nu=q[:,0]+1j*q[:,1]; a=rng.uniform(.5,1)
        if Q0 is None: Q0=q.copy()
        B+= [nu,nu.conj()]; C+=[a/2,a/2]; Kk+=[k,k]
    return np.array(B),np.array(C),Kk,Q0
print(" d  d(g)   k    k^2*Lambda0   err/(k^4 Lambda0^3)   err/|V/2|     (Lambda0 = eps e^{k d(g)})")
for d,ks in ((3,(5,9,17,33,65)),(4,(5,9,17,33))):
    for t in (0.0,0.5):
        for k in ks:
            X,W=t2.quad_sphere(d-2,max(24,(3*k)//(1 if d==4 else 1)//(2 if d==4 else 1)+16)); res=[]
            for seed in (1,2,3):
                b,c,kk,q=data(d,k,seed)
                R=np.c_[q[:,0],q[:,2:],q[:,1]]; R[:,1]*=np.sign(np.linalg.det(R)); a=np.eye(d,dtype=complex); a[0,0]=a[-1,-1]=np.cosh(t); a[-1,0]=-1j*np.sinh(t); a[0,-1]=1j*np.sinh(t); g=R @ a      # g S passes through the maximum point
                L0=0.02/k**2; eps=L0*np.exp(-k*t)
                P,A,V,s=t2.run(d,t,eps,b,c,kk,g,X,W); res.append((abs(P-A-V/2)/(k**4*L0**3),abs(P-A-V/2)/abs(V/2)))
            r=np.array(res); print("%2d  %.1f  %3d     %.3f         %s     %s"%(d,t,k,k*k*L0,np.array2string(r[:,0],precision=2),np.array2string(r[:,1],precision=1)))
