# (S): checks of |D_b(theta)| <= (5T/(bD)) e^{b|beta|/2}, |Im theta|<=|beta|, sharpfar, first factor, and (3.10)
import numpy as np
rng=np.random.default_rng(2)
def cplx_point(m,T,sc,cprime,O):
    s=rng.normal(size=m)+1j*rng.normal(size=m); s*=sc*rng.random()/np.linalg.norm(s)
    v=cprime+O@(s/T); return v/np.sqrt(1+np.sum((s/T)**2)),s
def frame(c):
    m=len(c)-1
    q,_=np.linalg.qr(np.column_stack([c,rng.normal(size=(m+1,m))])); q=q*np.sign(q[:,0]@c); return q[:,1:]
bad=0; w=[0,0,0,0]
for m in (2,3):
  for it in range(40000):
    T=10**rng.uniform(2.5,5); c0=1/2000; r=10**rng.uniform(0,np.log10(c0*T)) if c0*T>1 else 1; rp=10**rng.uniform(0,np.log10(max(1.0001,c0*T)))
    c=rng.normal(size=m+1); c/=np.linalg.norm(c)
    # c' at distance D from c
    Dmin=240*(r+rp)/T
    if Dmin>np.pi: continue
    ang=rng.uniform(Dmin,np.pi); e=rng.normal(size=m+1); e-=e@c*c; e/=np.linalg.norm(e)
    cp=np.cos(ang)*c+np.sin(ang)*e; O=frame(cp)
    z,s=cplx_point(m,T,12*rp,cp,O); D=ang*T
    a,be=z.real,z.imag; B=np.linalg.norm(be)
    th=np.arccos(complex(c@z)); 
    N=int(np.ceil(100*r)); b=int(np.ceil(0.1*T/N))
    Db=np.sin(b*th/2)/(b*np.sin(th/2))
    w[0]=max(w[0],abs(th.imag)/(B+1e-300))
    w[1]=max(w[1],abs(Db)*b*D/(5*T)*np.exp(-b*B/2))
    Oc=frame(c); 
    w[2]=max(w[2],max(abs(c@z),T*np.linalg.norm(Oc.T@z)/r)/(4*D/r))
    cs=Oc[:,0]; w[3]=max(w[3],np.log(abs(c@z+1j*(cs@z)))/ (B+1e-300) if B>1e-9 else 0)
print('max |Im th|/|beta|, D_b ratio, sharpfar ratio, log|first|/|beta| :',w,'(all must be <=1)')
