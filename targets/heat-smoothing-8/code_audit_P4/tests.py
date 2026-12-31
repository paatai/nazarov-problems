# Curated by Paata Ivanisvili
# Own tests for constructor_P4.md and constructor_P4b.md. Functions f: {-1,1}^n -> C^h (h=1: complex, h=3: Hilbert valued; real: imaginary part 0).
# tau-derivatives are exact: jets (value, first, second derivative).
import numpy as np
rng=np.random.default_rng(0)
class Cube:
    def __init__(s,n):
        H=np.ones((1,1))
        for _ in range(n): H=np.kron(H,[[1,1],[1,-1]])
        s.n,s.N,s.H=n,2**n,H; s.lev=np.array([bin(i).count('1') for i in range(2**n)]); s.fl=[np.arange(2**n)^(1<<j) for j in range(n)]
    def P(s,t,F): return s.H @ (np.exp(-t*s.lev).reshape((-1,)+(1,)*(F.ndim-1))*(s.H @ F))/s.N
    def Nn(s,F): return s.H @ (s.lev.reshape((-1,)+(1,)*(F.ndim-1))*(s.H @ F))/s.N
    def G(s,f,g=None):
        g=f if g is None else g; ip=lambda a,b:(a*np.conj(b)).real.sum(1) if a.ndim>1 else (a*np.conj(b)).real
        return sum(ip(f-f[k],g-g[k]) for k in s.fl)/4
    def G2(s,f): return s.G(f,s.Nn(f))-.5*s.Nn(s.G(f))
    # jets in tau: list [F,F',F'']; semigroup with time rho0+c*tau acting on a jet
    def Pj(s,rho,c,J):
        a,b,d=(s.H @ x for x in J); L=s.lev.reshape((-1,)+(1,)*(a.ndim-1)); e=np.exp(-rho*L); l=c*L
        return [s.H @ (e*a)/s.N, s.H @ (e*(b-l*a))/s.N, s.H @ (e*(d-2*l*b+l*l*a))/s.N]
def mul(A,B): return [A[0]*B[0],A[1]*B[0]+A[0]*B[1],A[2]*B[0]+2*A[1]*B[1]+A[0]*B[2]]
def sq(J): f=lambda a,b:(a*np.conj(b)).real.sum(1); return [f(J[0],J[0]),2*f(J[0],J[1]),2*f(J[1],J[1])+2*f(J[0],J[2])]
def powj(M,q): return [M[0]**q,q*M[0]**(q-1)*M[1],q*M[0]**(q-1)*M[2]+q*(q-1)*M[0]**(q-2)*M[1]**2]
def rand(C,h,d,kind):
    c=rng.normal(size=(C.N,h))+(0 if kind=='real' else 1j)*rng.normal(size=(C.N,h)); c=c*(C.lev>=d)[:,None]*(rng.random((C.N,1))<rng.uniform(.2,1)); 
    if np.abs(c[1:]).max()<1e-12: c[-1]=1            # no constant functions
    return C.H @ (c*np.exp(rng.normal(size=(C.N,1))*rng.uniform(0,3)))
kap=lambda r:1/np.expm1(2*r)
if __name__=="__main__":
    e1=e2=0; low=9
    for t in range(3000):
        C=[Cube(2),Cube(3),Cube(4)][t%3]; h=[1,1,3][t%3]; f=rand(C,h,0,['real','cplx'][t%2]); s=10.**rng.uniform(-3,.5); x=rng.integers(C.N)
        d=np.array([bin(x^y).count('1') for y in range(C.N)]); mu=((1+np.exp(-s))/2)**(C.n-d)*((1-np.exp(-s))/2)**d
        Nm=sum((1+mu[k]/mu)[:,None]*(f-f[k]) for k in C.fl)/4; g2=C.G2(f); ex=sum((np.abs((f-f[a])-(f-f[a])[b])**2).sum(1) for a in C.fl for b in C.fl if a is not b)/16+C.G(f) if C.n>1 else C.G(f)
        A=mu @ (np.abs(Nm)**2).sum(1); B=mu @ g2+kap(s)*(mu @ C.G(f)); e1=max(e1,abs(A-B)/A,np.abs(g2-ex).max()/g2.max(),abs(mu @ C.G(f)-mu @ (f*np.conj(Nm)).real.sum(1))/(mu @ C.G(f)))
        low=min(low,((mu @ (np.abs(f)**2).sum(1))*B-(mu @ C.G(f))**2)/((mu @ (np.abs(f)**2).sum(1))*B))
    print("Lemma 1 (local Bochner), 3000 cases, s from 1e-3 to 3: max relative error of the identities %.1e; min slack of the inequality %.1e"%(e1,low))
    e=0; m3=9; f1=f2=9; l5=9; T1=9; P2=9
    for t in range(6000):
        C=[Cube(2),Cube(3),Cube(4)][t%3]; h=[1,1,3][t%3]; f=rand(C,h,0,['real','cplx'][t%2]); r0=10.**rng.uniform(-3,.5); cc=10.**rng.uniform(-1,1.3)
        u=[f,-C.Nn(f),C.Nn(C.Nn(f))]; v=sq(u); Pv=C.Pj(r0,cc,v); J=[z.mean() for z in mul(v,Pv)]
        G=C.G(f); W=(2+cc)*C.Nn(v[0])+4*G; br=lambda a,b:(a*C.P(r0,b)).mean(); J1=-br(W,v[0]); J2=br(W,W)+8*(br(v[0],C.G2(f))-br(G,G)); e=max(e,abs(J[1]-J1)/abs(J1),abs(J[2]-J2)/(abs(J2)+br(W,W)))
        k=1/np.expm1(r0); M=-J1/J[0]; M1=-J2/J[0]+M*M; m3=min(m3,(2*k*M-M1)/(2*k*M+M*M))
        # P4b: flows M_1..M_3, (F1),(F2),(4.2)
        A_=10.**rng.uniform(-1,1); K=1+t%3; q=[2.,1.5,1.05,1.9,1.3][t%5]; M_=C.Pj(r0,A_,v); Gm=C.P(r0,G); a=1+A_; ep=kap(r0)
        for i in range(K):
            NM=C.Nn(M_[0]); s1=np.abs(M_[1]+a*NM+2*Gm).max()/(np.abs(a*NM)+2*Gm+1e-9*M_[0]).max(); f1=min(f1,-s1)
            rhs=a*a*M_[0]*C.Nn(NM)+4*a*M_[0]*C.Nn(Gm)+4*Gm**2-4*ep*M_[0]*Gm; sc=np.abs(M_[0]*M_[2])+np.abs(rhs)+4*ep*M_[0]*Gm+1e-9*M_[0]**2; f2=min(f2,((M_[0]*M_[2]-rhs)/sc).min())
            if i<K-1: g=a*C.G(M_[0])+2*M_[0]*Gm; Gm=C.P(a*r0,g); M_=C.Pj(a*r0,a*A_,mul(M_,M_)); a*=1+A_
        Jq=[z.mean() for z in powj(M_,q)]; R=-Jq[1]/Jq[0]; R1=-Jq[2]/Jq[0]+R*R; l5=min(l5,(2*ep*R-R1)/(2*ep*R+R*R))
    print("P4 Lemma 2: max relative error of J', J'' against exact jets %.1e (6000 cases, r from 1e-3)"%e)
    print("P4 Lemma 3: min of (2 kappa M - M')/(2 kappa M + M^2) = %.2e (>= 0 claimed)"%m3)
    print("P4b (F1): max relative error %.1e; (F2) for M_1,M_2,M_3: min relative slack %.2e (>= 0 claimed)"%(-f1,f2))
    print("P4b Lemma 5 / 4.2: min of (2 kappa R - R')/(2 kappa R + R^2) = %.2e (>= 0 claimed)"%l5)
    w=9
    for t in range(60000):
        C=[Cube(1),Cube(2),Cube(3)][t%3]; M=np.exp(rng.normal(size=C.N)*10.**rng.uniform(-2,1.2)); M/=M.max(); s=rng.uniform(.001,.999); B=M**s; a,b=C.Nn(M),C.Nn(B); T=np.array([(s*M**(s-1)*a*a).mean(),((1-s)*a*b).mean(),-(M**(1-s)*b*b).mean()]); w=min(w,T.sum()/np.abs(T).sum())
    print("P4b Lemma 4: min relative value %.2e over 60000 random M>0 (sizes up to e^40), s in (0,1)"%w)
