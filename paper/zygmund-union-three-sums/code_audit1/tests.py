# Curated by Paata Ivanisvili
"""Paper audit 1 of zygmund-union-three-sums: numerical tests (evidence only). One thread, fixed seeds."""
import itertools
import math
import numpy as np

rng = np.random.default_rng(3)
def isB(A,h):
    s=set()
    for c in itertools.combinations_with_replacement(A,h):
        t=sum(c)
        if t in s: return False
        s.add(t)
    return True
def greedyB(h,n,top):
    A=[]; cand=list(rng.permutation(top))
    for x in cand:
        if isB(A+[int(x)],h): A.append(int(x))
        if len(A)==n: break
    return sorted(A)
def Rmax(B):
    d={}
    for x in B:
        for y in B:
            if x!=y: d[x-y]=d.get(x-y,0)+1
    return max(d.values()) if d else 0

# (1) Prop. 5.1, properties (a) and the bound; growth conditions
# Prop. 5.1 and (a),(b)
bad=0; mx=0
for _ in range(60):
    A=greedyB(3,int(rng.integers(6,15)),6000); B=sorted({a-int(k) for a in A for k in rng.integers(-3000,3000,12)}); n=max(len(A),len(B)); nu={}
    for a in A:
        for b in B: nu[a-b]=nu.get(a-b,0)+1
    for K in range(2,8): v=sum(x*x for x in nu.values() if K<=x<=n/K); mx=max(mx,v*K/n**2); bad+= v>20*n*n/K
    D={x-y for x in A for y in A}
    for z in set(rng.integers(-3000,9000,300))-set(A): bad+= sum((int(z)-a) in D for a in A)>2
print("Prop 5.1: violations %d, largest K*sum/n^2 = %.3f (bound 20)"%(bad,mx))
print("Lambda_1 =",[-22,-12,-4,0,2,28],"R =",Rmax([-22,-12,-4,0,2,28]))
# growth a_{k+1}>3a_k is enough, =3a_k is not
print("a_{k+1}=3a_k+1:",isB([1,4,13,40,121,364],3)," a_{k+1}=3a_k:",isB([1,3,9,27],3))

# (2) Prop. 3.1 in its internal form, Lemma 4.1
rng=np.random.default_rng(11)
w3=w2=wm=wmass=-9; tight=0; cnt=0
for _ in range(500):
    A=greedyB(3,int(rng.integers(3,10)),1500); ks=rng.choice(np.arange(3000,9000),int(rng.integers(1,5)),replace=False)
    B=sorted({a-int(k) for a in A for k in ks if rng.random()<.8}); R=max(1,Rmax(B)); L=A+B; n=len(L); N=int(rng.integers(1,n+1)); idx={x:i for i,x in enumerate(L)}
    M=.3*rng.normal(size=(n,N))+0j
    for l in range(N):
        a=A[int(rng.integers(len(A)))]; M[idx[a],l]+=2
        for k in ks[:int(rng.integers(1,len(ks)+1))]:
            if a-int(k) in idx: M[idx[a-int(k)],l]+=1
    Q,_=np.linalg.qr(M); rho=Q @ Q.conj().T/N; rA=np.array([rho[i,i].real for i in range(len(A))])
    D=sorted({a-b for a in A for b in B}); kid={k:i for i,k in enumerate(D)}; s=np.zeros(len(D)); Y=np.zeros((len(B),len(D)),complex)
    for i,a in enumerate(A):
        for j,b in enumerate(B): s[kid[a-b]]+=rA[i]; Y[j,kid[a-b]]=rho[i,len(A)+j]/math.sqrt(rho[len(A)+j,len(A)+j].real)
    for tau in (.05,.15,.4,1.):
        K=s<tau; Yk=Y*K; Z=Yk @ Yk.conj().T; Z-=np.diag(np.diag(Z)); t3=np.trace(Z @ Z @ Z).real; t2=np.trace(Z @ Z).real; u=np.sqrt(np.array([rho[len(A)+j,len(A)+j].real for j in range(len(B))])); y=(u @ Z @ u).real
        w3=max(w3,t3/(R*(tau+1/N))); w2=max(w2,t2/R); wm=max(wm,(y**3-R/N-t3) if y>0 else -9); cnt+=1
    # Lemma 4.1 with E = the set where the density is smallest, on a grid
    G=8192; x=np.arange(G)/G; F=np.exp(2j*np.pi*np.outer(np.array(L)%G,np.arange(G))/G)  # aliasing-free enough: use exact exponent mod G
    dens=(np.abs(Q.T @ F)**2).mean(0)
    for m in (.1,.3,.6):
        E=np.sort(dens)[:int(m*G)]; IE=E.sum()/G; b=np.pi/(2*m*m)*(math.sqrt(IE)+math.sqrt(2*R/N)); wmass=max(wmass,s.max()/b)
print("%d tests: max trZ^3/(R(tau+1/N)) = %.3f, max trZ^2/R = %.3f, max(y^3-R/N-trZ^3) = %.2e, max s_k/bound(4.1) = %.3f  (all must be <= 1, <=1, <=0, <=1)"%(cnt,w3,w2,wm,wmass))

# (3) Z(q,S), Lemma 7.3, Remark 7.4
rng=np.random.default_rng(5); G=5040
def Zq(q,S):
    for z in range(q,0,-1):
        for J in itertools.combinations(range(q),z):
            F=np.array([[np.exp(2j*np.pi*j*r/q) for r in S] for j in J]).reshape(z,len(S)); one=-np.ones(z)
            if len(S)==0: return 0
            c=np.linalg.lstsq(F,one,rcond=None)[0]
            if np.abs(F @ c-one).max()<1e-9: return z
    return 0
# Lemma 7.3 (qualitative form): share of small values of G_0 versus theta, frequencies as in (A),(B)
bad=0
for _ in range(200):
    q1,q2=int(rng.choice([2,3,4,5])),int(rng.choice([2,3])); S1=sorted(rng.choice(np.arange(1,q1),int(rng.integers(1,q1)),replace=False)); S2=sorted(rng.choice(np.arange(1,q2),int(rng.integers(1,q2)),replace=False))
    th=1-(1-Zq(q1,S1)/q1)*(1-Zq(q2,S2)/q2); g=np.ones(G,complex); x=np.arange(G)/G; fr=[]
    for k in range(-40,41):
        if k==0: continue
        if k%q1: ok=(k%q1) in S1
        elif (k//q1)%q2: ok=((k//q1)%q2) in S2
        else: ok=k>0
        if ok and rng.random()<.25: fr.append(k)
    for k in fr: g+=(rng.normal()+1j*rng.normal())*np.exp(2j*np.pi*k*x)
    bad+= np.mean(np.abs(g)<1e-6)>th+1e-9
print("Lemma 7.3: share of zeros above theta:",bad,"of 200")
# Remark 7.4
bad=0
for _ in range(20000):
    q=int(rng.integers(2,12)); r=int(rng.choice([t for t in range(1,q) if np.gcd(t,q)==1])); a,b=rng.normal(size=2)+1j*rng.normal(size=2); m=int(rng.integers(2,q+1)); J=rng.choice(q,m,replace=False)
    bad+= sum(abs(a+np.exp(-2j*np.pi*j*r/q)*b)**2 for j in J)<(2-2*np.cos(np.pi/q))*(abs(a)**2+abs(b)**2)-1e-9
print("Remark 7.4: violations",bad,"of 20000")

print("Z(5,{1,2}) = %d, Z(7,{1,2,4}) = %d, Z(4,{2}) = %d, Z(6,{2,4}) = %d" % (Zq(5,[1,2]), Zq(7,[1,2,4]), Zq(4,[2]), Zq(6,[2,4])))
