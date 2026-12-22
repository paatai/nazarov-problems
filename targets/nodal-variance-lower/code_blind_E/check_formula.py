"""Monte Carlo check of formula (4.4) (Proposition 4.1) on the sphere, with Omega = the whole sphere and a test function v that is not
concentrated (the formula holds for every smooth v with the symmetries (4.1)):
      E[N T] = c_* |X| E_p[ |det Hess f(p)| sigma(f,p) V(p) ],   c_* = 2 (2 pi)^{-3/2},  |X| = 4 pi n(n+1),
  v(a) = -Re(a_2^3 conj(a_3)^2)/((1+|a_2|^2)^{3/2}(1+|a_3|^2)) exp(-a_0^2/(2 s0^2)-|a_1|^2/(2 s1^2)),  theta = a_0 v - d v/d a_0 = a_0 (1+1/s0^2) v.
Several pairs (s0,s1) are tested with the same samples.   Usage: check_formula.py n samples_left samples_right seed"""
import numpy as np, sys
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
n,SL,SR=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
pairs=((.3,.5),(.3,1.),(.6,.6),(1.,1.),(1.,3.))
nu2=n*(n+1); Nt,Np=16*n+1,32*n                      # rings theta_i = pi i/(Nt-1), including the poles; p = (pi/2,0) is a grid point
th=np.pi*np.arange(Nt)/(Nt-1); ks=np.arange(-n,n+1)
Jp=np.diag(np.sqrt(n*(n+1)-ks[:-1]*(ks[:-1]+1.)),-1); Jy=(Jp-Jp.T)/2j; ew,U=np.linalg.eigh(Jy)
d=np.einsum('ij,tj,kj->tik',U,np.exp(-1j*th[:,None]*ew[None,:]),U.conj()).real     # d[t,k,m], Wigner small d-matrix
D=[d[:,:,n+m] for m in range(4)]
w=np.sin(th)*(np.pi/(Nt-1))*(2*np.pi/Np)*nu2; w[0]=w[-1]=nu2*2*np.pi*(1-np.cos(np.pi/(Nt-1)/2))/Np
S4=np.array([[0,1,0],[1,1,1],[0,1,0]]); S8=np.ones((3,3))
def fields(c):
    """a_m(x) on the grid; c[k], k=-n..n"""
    out=[]
    for m in range(4):
        z=np.zeros((Nt,Np),complex); z[:,ks%Np]=c[None,:]*D[m]; out.append(np.fft.ifft(z,axis=1)*Np)
    out[0]=out[0].real; return out
def ncomp(P,S):
    L,k=label(P,S); e=[]
    a,b=L[:,-1],L[:,0]; q=(a>0)&(b>0); e.append((a[q],b[q]))
    if S is S8:
        for sh in (1,-1):
            bb=np.roll(b,sh); 
            if sh==1: bb[0]=0
            else: bb[-1]=0
            q=(a>0)&(bb>0); e.append((a[q],bb[q]))
    for r in (0,-1):
        if P[r,0]: e.append((L[r],np.full(Np,L[r,0])))
    i=np.concatenate([x[0] for x in e]); j=np.concatenate([x[1] for x in e])
    if k==0: return 0
    return connected_components(coo_matrix((np.ones(len(i)),(i-1,j-1)),shape=(k,k)),directed=False)[0]
def N(P,flip):
    """number of components of the zero set = number of nodal domains - 1"""
    return ncomp(P,S4 if flip else S8)+ncomp(~P,S8 if flip else S4)-1
def vfuns(a):
    a0,a1,a2,a3=a; g=-(a2**3*a3.conj()**2).real/((1+abs(a2)**2)**1.5*(1+abs(a3)**2)); q0,q1=a0**2/2,abs(a1)**2/2
    return [g*np.exp(-q0/s0**2-q1/s1**2) for s0,s1 in pairs]
def sample():
    c=(rng.normal(size=2*n+1)+1j*rng.normal(size=2*n+1))/2**.5; c[n]=rng.normal()
    for k in range(1,n+1): c[n-k]=(-1)**k*np.conj(c[n+k])
    return c
i0=(Nt-1)//2
# test of the sign conventions: a_2 = (1/4)*... compare with second differences of f at a point
c=sample(); a=fields(c); f=a[0]; hx=np.pi/(Nt-1); i,j=i0,5*n
f11=(f[i+1,j]-2*f[i,j]+f[i-1,j])/hx**2/nu2; f22=(f[i,j+1]-2*f[i,j]+f[i,j-1])/hx**2/nu2; f12=(f[i+1,j+1]-f[i+1,j-1]-f[i-1,j+1]+f[i-1,j-1])/(4*hx**2)/nu2
print("a_2 (Wigner)",a[2][i,j]," from second differences at the equator: |f11-f22-2i f12| =",abs(f11-f22-2j*f12),"  f11-f22=",f11-f22," -2f12=",-2*f12)
sgn2=np.sign((a[2][i,j]/(f11-f22-2j*f12)).real) if abs((a[2][i,j]/(f11-f22-2j*f12)).imag)<.2 else np.sign((a[2][i,j]/(f11-f22+2j*f12)).real)
print("sign of a_2 relative to the convention of the text:",sgn2)
# right side: f conditioned on f(p)=0, grad f(p)=0, p=(pi/2,0): project the coefficients
E=np.stack([D[0][i0],D[1][i0]]);  # a_0(p)=sum c_k d_{k0}, a_1(p)=sum c_k d_{k1}
Kp=fields(np.array(D[0][i0],complex))[0]                    # K(x,p)
NN=[]; TT=[]; val=[]; sig=[]; cs=2*(2*np.pi)**-1.5*4*np.pi*nu2; q=Np//2; s=(-1)**n; B=5000
for batch in range(1,max(SL,SR)//B+1):
    for _ in range(B if batch*B<=SL else 0):
        a=fields(sample()); a0w=a[0]*w[:,None]*sgn2
        TT.append([(1+1/s0**2)*(a0w*v).sum() for (s0,s1),v in zip(pairs,vfuns(a))]); NN.append(N(a[0]>0,rng.random()<.5))
    for _ in range(B if batch*B<=SR else 0):
        c=sample(); c=c-(c@D[0][i0])*D[0][i0]-(c@D[1][i0])*D[1][i0]-(c@d[i0,:,n-1])*d[i0,:,n-1]
        a=fields(c); V=np.array([(v*Kp*w[:,None]).sum()*sgn2 for v in vfuns(a)]); det=abs(a[2][i0,0])**2/4*(1-2/nu2)
        P=a[0]>0; fl=rng.random()<.5
        P1=P.copy(); P1[i0,0]=True; P1[i0,q]=(s>0); P0=P.copy(); P0[i0,0]=False; P0[i0,q]=(s<0)
        sg=(N(P1,fl)-N(P0,fl))/2; val.append(det*sg*V); sig.append(sg)
    n1,t1,v1=np.array(NN,float),np.array(TT),np.array(val); pr=(n1-n1.mean())[:,None]*t1; m1,m2=len(n1)**.5,len(v1)**.5
    print("n=%d, %d + %d samples: E N=%.3f Var N=%.3f, frequencies of sigma=-1,-1/2,0,1/2,1:"%(n,len(n1),len(v1),n1.mean(),n1.var()),[round(float(np.mean(np.array(sig)==x)),3) for x in (-1,-.5,0,.5,1)])
    for k,(s0,s1) in enumerate(pairs):
        l,le,r,re=pr[:,k].mean(),pr[:,k].std()/m1,cs*v1[:,k].mean(),cs*v1[:,k].std()/m2
        print("   s0=%.1f s1=%.1f: E T=%.3f+-%.3f Var T=%.1f | E[NT]=%.3f+-%.3f   right side=%.3f+-%.3f   difference/std.err.=%.2f"%(s0,s1,t1[:,k].mean(),t1[:,k].std()/m1,t1[:,k].var(),l,le,r,re,(l-r)/np.hypot(le,re)),flush=True)
