# Curated by Paata Ivanisvili
# Audit of constructor_B_ends: own example Om = sphere minus two discs, x_0 = oo (q_0 = 1/z), x_1, x_2 finite points.
# (1) P_n, Q_n from the boundary value problems; test of (1.1), (1.2), (1.3).  (2) the systems (G_N): largest quotient rho_N of the two sides (<= 1 means (G_N) holds)
# for injective and for not injective functions f = z + O(1/z).
import numpy as np
from numpy.linalg import lstsq,eigh,svd
discs=[(0.0+0j,1.0),(2.6+.4j,.8)]; pts=[1.2+1.3j,-1.6-.7j]; M=36; L=600; th=2*np.pi*(np.arange(L)+.5)/L; Z=[c+r*np.exp(1j*th) for c,r in discs]
E=lambda z:np.concatenate([np.stack([(r/(z-c))**m for m in range(1,M+1)],-1) for c,r in discs],-1)          # basis of AA (all vanish at oo)
dE=lambda z:np.concatenate([np.stack([-m*(r/(z-c))**m/(z-c) for m in range(1,M+1)],-1) for c,r in discs],-1)
D2=lambda z:np.concatenate([np.stack([m*(m+1)/2*(r/(z-c))**m/(z-c)**2 for m in range(1,M+1)],-1) for c,r in discs],-1)   # g''/2
def principal(n,kind):                                                       # P_n (kind 0: Im = const on the circles), Q_n (kind 1: Re = const): z^n + sum c_a e_a
    A=[];b=[]
    for k,z in enumerate(Z):
        B=E(z); C=np.zeros((L,2)); C[:,k]=-1; f=z**n
        A.append(np.concatenate([B.imag,B.real,C],1) if kind==0 else np.concatenate([B.real,-B.imag,C],1)); b.append(-(f.imag if kind==0 else f.real))
    x=lstsq(np.concatenate(A),np.concatenate(b),rcond=1e-15)[0]; return x[:2*M]+1j*x[2*M:4*M]
def pair(F,G):                                                               # int_Om F' conj(G') dA for F, G in AA given on the circles: -(1/2i) oint conj(G) dF (circles counterclockwise)
    return sum(-(np.conj(g)*df*1j*(z-c)).sum()*2*np.pi/L/2j for g,df,z,(c,r) in zip(G,F,Z,discs))
Gram=np.array([[0j]*(2*M)]*(2*M)); Bz=[E(z) for z in Z]; dB=[dE(z) for z in Z]
for b_,d_,z,(c,r) in zip(Bz,dB,Z,discs): Gram+=-(b_.conj().T @ (d_*(1j*(z-c))[:,None])).T*2*np.pi/L/2j       # Gram[a,b] = <e_a,e_b>
coef0=np.zeros((M,2*M),complex)                                              # [e_a]_{0,n}: expansion at oo in 1/z, by the values on a large circle
Rb=4.5; zz=Rb*np.exp(1j*th); Eb=E(zz)
for n in range(1,13): coef0[n]=(Eb*(zz**n)[:,None]).mean(0)
N0=6; cP=[None]+[principal(n,0) for n in range(1,N0+1)]; cQ=[None]+[principal(n,1) for n in range(1,N0+1)]; S=[None]+[(a+b)/2 for a,b in zip(cP[1:],cQ[1:])]; K=[None]+[(a-b)/2 for a,b in zip(cP[1:],cQ[1:])]
rng=np.random.default_rng(1); g=(rng.normal(size=2*M)+1j*rng.normal(size=2*M))*np.tile(.7**np.arange(M),2)
print('(1.1): max|<g,K_n>-pi n [g]_{0,n}| =','%.1e'%max(abs(g @ Gram @ K[n].conj()-np.pi*n*(coef0[n] @ g)) for n in range(1,N0+1)))
def energy(R,s,k2):                                                          # int over |z|<R of |S'|^2, S = sum s_n (z^n + S_n-part): boundary integral over |z|=R minus the circles
    f=lambda z:sum(s[n]*z**n for n in s)+E(z) @ sum(s[n]*S[n] for n in s); df=lambda z:sum(n*s[n]*z**(n-1) for n in s)+dE(z) @ sum(s[n]*S[n] for n in s)
    v=lambda z,c:(np.conj(f(z))*df(z)*1j*(z-c)).sum()*2*np.pi/L/2j
    return (v(R*np.exp(1j*th),0)-sum(v(z,c) for z,(c,r) in zip(Z,discs))).real
s={1:.7-.2j,2:.3+.5j,3:-.2+.1j}; KJ=sum(np.conj(s[n])*K[n] for n in s); k2=(KJ @ Gram @ KJ.conj()).real
print('(1.3): int_{|z|<R}|S\'|^2 - pi sum n|s_n|^2R^{2n} + ||K||^2 for R = 5, 10, 20:',' '.join('%.2e'%(energy(R,s,k2)-np.pi*sum(n*abs(s[n])**2*R**(2*n) for n in s)+k2) for R in (5.,10.,20.)),' (||K||^2 = %.4f)'%k2)
fun=[('0',n) for n in range(1,N0+1)]+[(j,i) for j in (0,1) for i in (0,1,2)]
ell={('0',n):np.pi*n*coef0[n] for n in range(1,N0+1)}; ell.update({(j,i):(E,dE,D2)[i](np.array(pts[j]))for j in (0,1) for i in (0,1,2)})
Gi=np.linalg.inv(Gram+1e-18*np.eye(2*M))
def rho(f,N):                                                                # f: function on large circle and Taylor jets at pts; J = w^d, d=1..N
    al=[('0',n) for n in range(1,N+1)]+[(j,i) for j in (0,1) for i in (0,1,2)]; Lm=np.array([ell[a] for a in al]); GK=(Lm @ Gi.T @ Lm.conj().T)            # <K_b,K_a>-type Gram matrix of the test functions
    B=np.zeros((len(al),N),complex); GJ=np.zeros((N,N),complex); sJ=[]
    for d in range(1,N+1):
        Fb=f(zz)**d; co=lambda m:(Fb*zz**(-m)).mean(); sn={n:co(n) for n in range(1,N+1)}; s0=co(0); SJ=sum(sn[n]*S[n] for n in sn); sJ.append([sn[n] for n in range(1,N+1)])
        for a,l in enumerate(al):
            if l[0]=='0': B[a,d-1]=np.pi*l[1]*(co(-l[1])-coef0[l[1]] @ SJ)
            else:
                p=pts[l[0]]; t=p+.05*np.exp(1j*th); Jc=((f(t)**d)*np.exp(-1j*l[1]*th)).mean()/.05**l[1]; Sp=(sum(sn[n]*t**n for n in sn)*np.exp(-1j*l[1]*th)).mean()/.05**l[1]
                B[a,d-1]=Jc-(s0 if l[1]==0 else 0)-Sp-ell[l] @ SJ
    sJ=np.array(sJ); KK=np.array([[K[n] @ Gram @ K[k].conj() for k in range(1,N+1)] for n in range(1,N+1)]); GJ=sJ.conj() @ KK @ sJ.T                                # ||K_J||^2 = sum conj(s_n)s_k<K_n,K_k>
    def isq(A): w,U=eigh((A+A.conj().T)/2); return U @ np.diag(1/np.sqrt(np.maximum(w,w.max()*1e-13))) @ U.conj().T
    return svd(isq(GK) @ B @ isq(GJ),compute_uv=False)[0]      # |zeta^* B alpha| <= (alpha^* GJ alpha)^(1/2) (zeta^* GK zeta)^(1/2)
if __name__=='__main__':
    (c1,r1),(c2,r2)=discs
    tests={'z':lambda z:z,'Joukowski a=0.9e^{0.4i} at disc 1':lambda z:z+.9*np.exp(.4j)*r1**2/(z-c1),'P_1':lambda z:z+E(z) @ cP[1],'(P_1+Q_1)/2':lambda z:z+E(z) @ S[1],'(P_1+Q_1)/2+0.7i(P_1-Q_1)/2':lambda z:z+E(z) @ (S[1]+.7j*K[1]),
     'NOT injective: a=1.15 at disc 1':lambda z:z+1.15*r1**2/(z-c1),'NOT injective: S_1+1.1 K_1':lambda z:z+E(z) @ (S[1]+1.1*K[1]),'NOT injective: z+0.62/(z-c1)^2':lambda z:z+.62*r1**3/(z-c1)**2}
    for nm,f in tests.items(): print('   %-36s rho_N, N=1..%d: '%(nm,N0),' '.join('%.4f'%rho(f,N) for N in range(1,N0+1)))
