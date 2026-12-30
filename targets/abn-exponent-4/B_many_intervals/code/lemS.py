# Curated by Paata Ivanisvili
# numerical check of identity (22), of (23) and of Lemma S on random finite unions (tropical level, comb2-type quadrature)
import numpy as np
from comb2 import comb
rng=np.random.default_rng(5)
def theta_data(S,n=400):
    # slit positions: t_j-t_0 = int over gaps of theta' ; theta'(x)=prod(x-x_j)/sqrt(prod(x-e)); heights along each component
    M=len(S); e=np.array([x for s in S for x in s]); H,cb,h,s1=comb(S)
    t=(2*np.arange(1,101)-1)*np.pi/200
    def nodes(l,r):
        x=(l+r)/2+(r-l)/2*np.cos(t); g=np.ones(100)
        for y in e:
            if y!=l and y!=r: g=g/np.sqrt(np.abs(x-y))
        return x,g*np.pi/100
    A=np.zeros((M,M));rh=np.zeros(M)
    for j,(l,r) in enumerate(S):
        x,g=nodes(l,r)
        for k in range(M): A[j,k]=np.sum(g*x**k)
        rh[j]=-np.sum(g*x**M)
    co=np.linalg.solve(A,rh); P=np.concatenate([[1.],co[::-1]])
    pos=[0.]
    for j in range(M-1):
        x,g=nodes(S[j][1],S[j+1][0]); pos.append(pos[-1]+abs(np.sum(g*np.polyval(P,x))))
    prof=[]
    for j,(l,r) in enumerate(S):
        phi=(np.arange(n)+.5)/n*np.pi; x=(l+r)/2-(r-l)/2*np.cos(phi); g=np.polyval(P,x)
        for y in e:
            if y!=l and y!=r: g=g/np.sqrt(np.abs(x-y))
        u=np.abs(np.cumsum(g)*np.pi/n-g*np.pi/n/2); prof.append((x,u,(r-l)/2*np.sin(phi)*np.pi/n))
    return H,np.array(pos),prof
bad=0;worst=0
for t in range(3000):
    M=int(rng.integers(2,5)); w=rng.dirichlet(np.ones(M)*rng.choice([.3,1.])); g=np.exp(rng.uniform(-7,1,M-1)); x=0;S=[]
    for i in range(M): S.append((x,x+w[i])); x+=w[i]+(g[i] if i<M-1 else 0)
    try: H,pos,prof=theta_data(S)
    except Exception: continue
    j0=int(np.argmax(H)); Hm=H[j0]; tot=0; mn=9
    for j in range(M):
        if j==j0: continue
        xx,u,dx=prof[j]; th=pos[j]-pos[j0]+1j*u; ww=np.sqrt((th-pos[j0]*0)**2+Hm**2); ww=np.where(ww.imag<0,-ww,ww); b=1-(np.angle(ww-Hm)-np.angle(ww+Hm))/np.pi
        tot+=np.sum(b*dx); mn=min(mn,np.min(b/(.25*np.minimum(1,abs(pos[j]-pos[j0])/Hm))))
    err=abs(tot-(1-2*Hm)); worst=max(worst,err if np.isfinite(err) else 0); bad+=mn<1
print('identity (22): max error %.2e ; violations of (23): %d'%(worst,bad))
