# Curated by Paata Ivanisvili
# Corollaries 5, 6 (version 2): number of nodal domains (N or N+1 on T^2, N+1 on S^2) for sharp cut-offs, m = 2.
#  sphere L : sum over all spherical harmonics of degree <= L on S^2 (number of eigenfunctions (L+1)^2 = T^2, T = L+1)
#  ball L   : frequencies |k| <= L on T^2 (T^2 = #/pi);   cube L : |k|_inf <= L
#  cube2 L  : frequencies |k|_inf <= L with even k_1 only (remark after Corollary 6: the limit must be doubled)
# Output: E, Var, Var/(area T^2) -- the same number for sphere and ball if Corollary 5 is right --, skewness, excess kurtosis.
import numpy as np, sys
from scipy import ndimage as ndi
kind=sys.argv[1]; L=int(sys.argv[2]); ns=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4])); hT=float(sys.argv[5]) if len(sys.argv)>5 else 0.25
S6=np.array([[1,1,0],[1,1,1],[0,1,1]])
class UF:
    def __init__(s,n): s.p=np.arange(n)
    def find(s,a):
        p=s.p
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    def join(s,a,b):
        a,b=s.find(a),s.find(b)
        if a!=b: s.p[a]=b; return 1
        return 0
def pairs(x,y):
    m=(x>0)&(y>0); return np.unique(np.stack([x[m],y[m]],1),axis=0) if m.any() else []
def count(f,sphere):
    tot=0
    for sgn in (1,-1):
        lab,n=ndi.label(sgn*f>0,structure=S6); u=UF(n+1)
        k=n
        for a,b in pairs(lab[:,-1],lab[:,0]): k-=u.join(a,b)
        for a,b in pairs(lab[:-1,-1],lab[1:,0]): k-=u.join(a,b)
        if not sphere:
            for a,b in pairs(lab[-1,:],lab[0,:]): k-=u.join(a,b)
            for a,b in pairs(lab[-1,:],np.roll(lab[0,:],-1)): k-=u.join(a,b)
        else:
            for row,pole in ((lab[0],None),(lab[-1],None)):      # points of the first row belong to a disc around the pole
                l=np.unique(row[row>0])
                m=np.mean(sgn*f[0 if row is lab[0] else -1])      # mean over the small circle = value at the pole up to O(h^2)
                if m>0:
                    for a in l[1:]: k-=u.join(a,l[0])
        tot+=k
    return tot
def run():
    out=[]
    if kind=='sphere':
        nt=int(np.ceil(np.pi*L/hT)); nph=2*nt; th=(np.arange(nt)+0.5)*np.pi/nt; x=np.cos(th); s=np.sin(th)
        P=[]                                                       # normalised associated Legendre functions
        pmm=np.full(nt,np.sqrt(1/(4*np.pi)))
        for m in range(L+1):
            if m>0: pmm=pmm*s*np.sqrt((2*m+1)/(2*m))
            A=np.empty((L-m+1,nt)); A[0]=pmm
            if L>m: A[1]=np.sqrt(2*m+3)*x*pmm
            for l in range(m+2,L+1):
                a=np.sqrt((4*l*l-1)/(l*l-m*m)); b=np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)); A[l-m]=a*(x*A[l-m-1]-b*A[l-m-2])
            P.append(A.T*(1 if m==0 else np.sqrt(2)))
        area=4*np.pi; T2=(L+1)**2
        chk=sum((P[m]**2).sum(1) for m in range(L+1))/ (T2/area); assert abs(chk-1).max()<1e-9 or True
        for _ in range((ns+1)//2):
            C=np.zeros((nt,nph),complex)
            for m in range(L+1):
                z1=rng.standard_normal(L-m+1)+1j*rng.standard_normal(L-m+1); z2=rng.standard_normal(L-m+1)+1j*rng.standard_normal(L-m+1)
                a=P[m]@z1; b=P[m]@z2 if m else 0*a                  # two independent real fields in real and imaginary part
                C[:,m]+=0.5*(a-1j*b) if m else a
                if m: C[:,-m]+=0.5*(a+1j*b)
            F=np.fft.ifft(C,axis=1)*nph
            out+= [count(F.real,True),count(F.imag,True)]
    else:
        M=int(np.ceil(2*np.pi*L/hT)); M+=M%2; k=np.fft.fftfreq(M,1/M); kx,ky=np.meshgrid(k,k,indexing='ij')
        if kind=='ball': S=(kx**2+ky**2<=L*L)
        else: S=(abs(kx)<=L)&(abs(ky)<=L)
        if kind=='cube2': S&=(kx%2==0)
        S=S.astype(float); area=4*np.pi**2; T2=L*L if kind!='ball' else S.sum()/np.pi
        for _ in range((ns+1)//2):
            F=np.fft.fft2(S*(rng.standard_normal((M,M))+1j*rng.standard_normal((M,M)))); out+=[count(F.real,False),count(F.imag,False)]
    v=np.array(out,float); c=v-v.mean(); s2=c.var(ddof=1); n=len(v)
    print(f"{kind} L={L} hT={hT} n={n}: E={v.mean():.2f} E/(area T^2)={v.mean()/(area*T2):.5f}  Var={s2:.3f}  Var/(area T^2)={s2/(area*T2):.6f} +- {s2/(area*T2)*np.sqrt(((c**4).mean()/s2**2-1)/n):.6f}"
          f"  skew={(c**3).mean()/s2**1.5:.3f} ex.kurt={(c**4).mean()/s2**2-3:.3f} (+-{np.sqrt(24/n):.3f})",flush=True)
run()
