# Curated by Paata Ivanisvili
# Hostile audit A of N233: exact enumeration of the expectations in Lemma 9, (6.3), Lemma 11, Lemma 12(iii)
import numpy as np, itertools
rng=np.random.default_rng(11)
def sq(F): return np.sum(np.abs(F)**2,axis=1)
def ip(U,V): return np.sum(U*np.conj(V),axis=1)
rat=dict(h3=[],h5=[],h4=[],Eh=[],L11=[],L12=[])
for trial in range(200):
    n=14; L=2*n+int(rng.integers(3,9)); M=int(rng.integers(1,4)); x=np.arange(L); e=lambda a: np.exp(2j*np.pi*a*x/L)
    A=rng.choice(np.arange(1,n+1),size=int(rng.integers(4,10)),replace=False).tolist()
    f={a:(rng.standard_normal(M)+1j*rng.standard_normal(M))*rng.uniform(0.1,0.6) for a in A}
    P=lambda I: sum((e(a)[:,None]*f[a][None,:] for a in I),np.zeros((L,M),complex))
    nr=int(rng.integers(2,min(6,len(A)))); R=A[:nr]; S=A[nr:]; r=int(rng.integers(1,6))
    rho=lambda a,b: np.vdot(f[b],f[a])   # <f_a,f_b>, linear in the first
    pR=sum(np.linalg.norm(f[b])**2 for b in R)
    FS=P(S); FR=P(R)
    E3=E5=E4=0; Eh=np.zeros(L)
    for D in itertools.product([0,1],repeat=nr):
        pr=np.prod([1/r if d else 1-1/r for d in D])
        if pr==0: continue
        z={b:d-1/r for b,d in zip(R,D)}
        h3=2*np.real(sum(z[b]*ip(FS,e(b)[:,None]*f[b][None,:]) for b in R))
        h5=sum((z[b]*z[c]*rho(b,c)*e(b-c) for b in R for c in R if b!=c),np.zeros(L,complex))
        assert np.max(np.abs(h5.imag))<1e-12
        h5=h5.real+2/r*np.real(sum(z[b]*ip(e(b)[:,None]*f[b][None,:],FR-e(b)[:,None]*f[b][None,:]) for b in R))
        E3+=pr*np.mean(h3**2); E5+=pr*np.mean(h5**2); pD=sum(np.linalg.norm(f[b])**2 for b,d in zip(R,D) if d); E4+=pr*pD**2
        FD=P([b for b,d in zip(R,D) if d]); Eh+=pr*(sq(FS+FD)-sq(FS))
    b3=4/r*sum(abs(rho(a,b))**2 for b in R for a in S)
    off=sum(abs(rho(b,c))**2 for b in R for c in R if b!=c); al=sum(abs(rho(b,c))**2 for b in R for c in R)
    b5=4/r**2*off+8/r**3*al
    if r>1: rat['h3'].append(E3/b3); rat['h5'].append(E5/b5)
    rat['h4'].append(E4/((pR/r)**2+sum(np.linalg.norm(f[b])**4 for b in R)/r))
    rat['Eh'].append(np.max(np.abs(Eh-(2/r*np.real(ip(FS,FR))+pR*(1/r-1/r**2)+sq(FR)/r**2))))
    # Lemma 11 with T=R, f_{<l1}=P(S)
    kap=float(rng.uniform(0.05,0.5)); G=P(A); E11=0
    for D in itertools.product([0,1],repeat=nr):
        pr=np.prod([kap if d else 1-kap for d in D]); I=[b for b,d in zip(R,D) if d]
        g=sq(FS+P(I)/kap)-(kap**-2-1/kap)*sum(np.linalg.norm(f[b])**2 for b in I)
        E11+=pr*np.mean((g-sq(G))**2)
    # 4/M replaced by the actual sup_a sum_c |rho(a,c)|^2/|f_a|^2
    fourM=max(sum(abs(rho(a,c))**2 for c in A)/np.linalg.norm(f[a])**2 for a in A)
    rat['L11'].append(E11/(21*fourM*kap**-2*pR))
    # Lemma 12(iii): phi' arbitrary real function
    phi=rng.uniform(-1,1,L); ph=np.fft.fft(phi)/L; E12=0
    for D in itertools.product([0,1],repeat=nr):
        pr=np.prod([kap if d else 1-kap for d in D]); I=[b for b,d in zip(R,D) if d]
        diff=phi[:,None]*(P(I)/kap-P(R)); c=np.fft.fft(diff,axis=0)/L
        E12+=pr*sum(np.sum(np.abs(c[b%L])**2) for b in A)
    b12=1/kap*sum(np.linalg.norm(f[a])**2*sum(abs(ph[(b-a)%L])**2 for b in A) for a in R)
    rat['L12'].append(E12/b12)
for k in rat: print(k,"max",max(rat[k]),"tests",len(rat[k]))
