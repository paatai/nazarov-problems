# Curated by Paata Ivanisvili
# Sanity check of Theorem 2(b),(c),(e): E = p^{-1}(E_0); dimension of ker M(E) against the number of intervals of E_0.
import numpy as np
def run(pc, ints, n=400, name=""):
    pc=np.array(pc,complex); q=len(pc)-1
    # Gauss-Chebyshev in t on every interval: t=(a+b)/2+(b-a)/2 cos(th)
    k=q*len(ints)   # generic case: all end points of odd degree and different (no critical value in E_0)
    rows=[];wts=[]
    ends=[x for I in ints for x in I]
    for (a,b) in ints:
        th=(np.arange(n)+0.5)*np.pi/n
        t=(a+b)/2+(b-a)/2*np.cos(th); dt=(b-a)/2*np.sin(th)*np.pi/n
        for tt,d in zip(t,dt):
            c=pc.copy(); c[-1]-=tt
            w=np.roots(c)
            dp=np.polyval(np.polyder(pc),w)
            # rho_+ : t from above; branch rho_0(t+i0)
            rho=np.prod([np.sqrt(complex(tt-e,1e-300)) if tt>e else 1j*np.sqrt(e-tt) for e in ends])
            lead=pc[0]**len(ints)   # rho_0(p) ~ lead * z^k
            rho=rho/lead
            wp=1/dp; tau=wp/abs(wp); ds=abs(wp)*d
            for j in range(q):
                h=(1j/np.pi)*w[j]**np.arange(k)*tau[j]/rho
                rows.append(np.concatenate([h.imag,h.real])*np.sqrt(abs(rho)*ds[j]))
    A=np.array(rows)
    s=np.linalg.svd(A/np.maximum(np.linalg.norm(A,axis=0),1e-9),compute_uv=False)
    print(name,"k=",k,"singular values (smallest 6):",np.sort(s)[:6])
if __name__=="__main__":
    run([1,0,0.5j,0.2],[(-1,0.3),(1,2)],name="cubic, 2 intervals (expect 2):")
    run([1,0.3j,0.2+0.1j],[(-1,0.3),(1,2),(2.5,3)],name="quadratic, 3 intervals (expect 3):")
    run([1,0],[(-1,0.3),(1,2),(2.5,3)],name="identity, 3 intervals (expect 3):")
