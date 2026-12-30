# Curated by Paata Ivanisvili
# Hostile audit A of N233: (A.1) and the greedy procedure in Lemma A (on Z_L)
import numpy as np
rng=np.random.default_rng(5)
n4=lambda v: np.mean(np.abs(v)**4)**0.25
def G(v):
    s=n4(v); return np.abs(v)**2*v/s**2 if s>0 else 0*v
w=-9
for t in range(200000):
    L=int(rng.integers(1,6)); v=(rng.standard_normal(L)+1j*rng.standard_normal(L))*rng.exponential(1); h=(rng.standard_normal(L)+1j*rng.standard_normal(L))*rng.exponential(1)
    if rng.random()<0.3: h=-v*rng.uniform(0.2,3)+0.01*h*rng.integers(0,2)
    lhs=0.5*n4(v+h)**2; rhs=0.5*n4(v)**2+np.real(np.mean(G(v)*np.conj(h)))+1.5*n4(h)**2
    w=max(w,(lhs-rhs)/(n4(h)**2+1e-300))
print("(A.1): max (LHS-RHS)/||h||^2 =",w)
# greedy procedure
res=[]
for t in range(30):
    n=64; L=2*n+1; x=np.arange(L); J=int(np.ceil(np.log2(n)))
    g=np.zeros(L,complex); 
    typ=t%3
    if typ==0: g=rng.standard_normal(L)+1j*rng.standard_normal(L)
    if typ==1: g[:int(rng.integers(1,6))]=1
    if typ==2: g=np.exp(2j*np.pi*5*x/L)+0.3*rng.standard_normal(L)
    g/=np.mean(np.abs(g)**(4/3))**0.75
    gh=np.fft.fft(g)/L; v=np.zeros(L,complex); tot=0; ok=True; ks=[]; k=0
    pot=lambda v: 0.5*n4(v)**2-np.real(np.mean(g*np.conj(v)))+0.5
    for j in range(1,J+1):
        ej=2.0**-j; eta=ej/(3*2**0.5)
        while True:
            d=(gh-np.fft.fft(G(v))/L)[1:n+1]; b=int(np.argmax(np.abs(d)))
            if abs(d[b])<=ej: break
            om=[1,1j,-1,-1j]; o=max(om,key=lambda o: np.real(np.conj(o)*d[b])); assert np.real(np.conj(o)*d[b])>=ej/2**0.5-1e-12
            p0=pot(v); v=v+eta*o*np.exp(2j*np.pi*(b+1)*x/L); p1=pot(v)
            ok&= p1-p0<=-ej**2/12+1e-12 and p1>=-1e-12; tot+=ej**2; k+=1
        ks.append(k)
        Gh=np.abs(np.fft.fft(G(v))/L)[1:n+1]; I=Gh>2*ej; a=np.abs(gh[1:n+1])
        ok&= bool(np.all(I[a>3*ej])) and bool(np.all(a[I]>ej))
    res.append((ok,tot,sum(4.0**-(j+1)*ks[j] for j in range(J))))
print("greedy: all steps ok:",all(r[0] for r in res)," max sum n_j eps_j^2 =",max(r[1] for r in res),"(bound 6), max sum eps_j^2 k_j =",max(r[2] for r in res),"(bound 8)")
