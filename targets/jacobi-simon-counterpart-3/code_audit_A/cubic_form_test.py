"""Lemma 3, Proposition 5 (written from the statements only).  Gaps are computed in two independent ways: from the N x N Floquet matrices of J(alpha), formulas (1.1), and from
the 2N x 2N unitary Floquet matrices of the periodic CMV matrix (no use of the Geronimus relations).
Test 1: gaps on both sides agree.  Test 2: | g_h/(8 sin th_h) - |a_h - T_h(a)| | / c^5 for a_h of size c^3, other amplitudes of size c, stays bounded as c -> 0; the same for the edges.
Test 3: min and max of F/M (Proposition 5) over random configurations with M fixed, M -> 0, for several weights.
   Only the ratio of the two sides matters: it must stay between positive constants as M -> 0."""
import numpy as np, itertools, sys
rng=np.random.default_rng(11)
def seq(a,N): P=2*N; n=np.arange(P); return np.real(sum(a[h]*np.exp(-1j*np.pi*h*n/N) for h in range(P)))
def edgesJ(al,N):
    P=2*N; A=lambda i:al[i%P]; p=np.array([np.sqrt((1-A(2*m-3))*(1-A(2*m-2)**2)*(1+A(2*m-1))) for m in range(N)]); q=np.array([(1-A(2*m-1))*A(2*m)-(1+A(2*m-1))*A(2*m-2) for m in range(N)])
    def ev(s):
        M=np.diag(q).astype(float)
        for m in range(1,N): M[m-1,m]+=p[m]; M[m,m-1]+=p[m]
        M[N-1,0]+=s*p[0]; M[0,N-1]+=s*p[0]
        return np.linalg.eigvalsh(M)[::-1]              # decreasing
    e0,e1=ev(1),ev(-1); g=[]
    for l in range(1,N):                                 # gap near 2cos(pi l/N): periodic if l even, antiperiodic if l odd ; eigenvalues number l, l+1 of that family counted from the top
        L=e0 if l%2==0 else e1; g.append((L[l],L[l-1]))
    top=e0[0]; bot=(e0 if N%2==0 else e1)[-1]; return top,bot,[(min(x),max(x)) for x in g]
def edgesC(al,N):
    P=2*N; out=[]
    for s in (1,-1):
        L=np.zeros((P,P)); M=np.zeros((P,P))
        for n in range(P):
            r=np.sqrt(1-al[n]**2); T=L if n%2==0 else M; i,j=n,(n+1)%P; w=s if j==0 else 1
            T[i,i]+=al[n]; T[j,j]+=-al[n]; T[i,j]+=r*w; T[j,i]+=r*w
        out.append(np.angle(np.linalg.eigvals(L@M)))
    return np.concatenate(out)
def cf(w1,w2,w3): return w1*w2/((1-w2*w3)*(1-w1*w2))
def table(N,crit=None):                                  # triples for T_h; crit: only these indices
    P=2*N; w=[np.exp(-1j*np.pi*h/N) for h in range(P)]; tb={}
    for h in range(P):
        L=[]
        for i,j in itertools.product(range(P),repeat=2):
            k=(h-i-j)%P
            if crit is None: ok=not any(x in (h,(-h)%P) for x in (i,j,k))
            else: ok=h not in crit and i in crit and j in crit and k in crit
            if ok: L.append((i,j,k,cf(w[i],w[j],w[k])))
        tb[h]=L
    return tb
def T(tb,a,h): return sum(c*a[i]*a[j]*a[k] for i,j,k,c in tb[h])
def rnd(N,f):
    P=2*N; a=np.zeros(P,complex)
    for h in range(N+1):
        z=f(h)*np.exp(2j*np.pi*rng.random()); a[h]=z if 0<h<N else f(h)*rng.choice([-1,1]); a[(-h)%P]=np.conj(a[h])
    return a
if __name__=="__main__":
    print("== Test 0 (half-line Geronimus relations (1.1): moments <e_0,J^k e_0> against <d_0,(C+C*)^k d_0>, k <= 11, random real alpha)")
    al=np.concatenate([rng.uniform(-.8,.8,40),np.zeros(6)]); X=np.concatenate([[0.,-1.],al]); m=np.arange(20); q=(1-X[2*m+1])*X[2*m+2]-(1+X[2*m+1])*X[2*m]; m=np.arange(1,20); p=np.sqrt((1-X[2*m-1])*(1-X[2*m]**2)*(1+X[2*m+1])); J=np.diag(q)+np.diag(p,1)+np.diag(p,-1)
    r=np.sqrt(1-al**2); n0=46; L=np.eye(n0); M=np.eye(n0)
    for j in range(0,n0-1): (L if j%2==0 else M)[j:j+2,j:j+2]=[[al[j],r[j]],[r[j],-al[j]]]
    C=L@M; V=C+C.T; x=np.eye(20)[0]; y=np.eye(n0)[0]; er=0
    for k in range(11): x=J@x; y=V@y; er=max(er,abs(x[0]-y[0]))
    print(" largest error %.1e"%er)
    print("== Test 1 (largest difference between the gap edges of J(alpha) and the image of the band edges on the circle)")
    for N in (2,3,4,5,7):
        d=0
        for _ in range(40):
            al=seq(rnd(N,lambda h:.25/N*rng.random()*2),N); t,b,g=edgesJ(al,N); x=np.sort(2*np.cos(edgesC(al,N))); y=np.array([t,b]+[z for G in g for z in G]); d=max(d,max(np.abs(x-v).min() for v in y))
        print(" N=%d: %.1e"%(N,d))
    print("== Test 2 (c = 0.08, 0.04, 0.02, 0.01; entry: maximum over 30 samples and all h of the error divided by c^5; right form | sign reversed | factor w_1w_2 replaced by 1 | no cubic term)")
    for N in (3,4,5,6,7):
        tb=table(N); ws=[np.exp(-1j*np.pi*h/N) for h in range(2*N)]; row=[[],[],[],[]]
        for c in (.08,.04,.02,.01):
            m=[0]*4
            for _ in range(30):
                for h in range(N+1):
                    if h in (0,N) and c<.02: continue       # 2-E_+ is of size c^6: below double precision
                    a=rnd(N,lambda j:c*(.3+.7*rng.random())/1.5); x=c**3*rng.random()*np.exp(2j*np.pi*rng.random()); a[h]=x if 0<h<N else x.real; a[-h%(2*N)]=np.conj(a[h])
                    t,b,g=edgesJ(seq(a,N),N); G=(g[h-1][1]-g[h-1][0])/(8*np.sin(np.pi*h/N)) if 0<h<N else np.arccos(min(1,(t if h==0 else -b)/2))/2
                    X=T(tb,a,h); Y=sum(cc/(ws[i]*ws[j])*a[i]*a[j]*a[k] for i,j,k,cc in tb[h])
                    for r,z in enumerate((X,-X,Y,0)): m[r]=max(m[r],abs(G-abs(a[h]-z))/c**5)
            for r in range(4): row[r].append(m[r])
        print(" N=%d:"%N," | ".join("  ".join("%.3g"%x for x in R) for R in row),flush=True)
    print("== Test 3 (min and max of F/M over 4000 random configurations; M = 1e-6, 1e-8, 1e-10, 1e-12)")
    cfg=[("mult 6 at sqrt2",4,{1:3}),("mult 6 at sqrt2, 4 at 0, 2 at -2",4,{1:3,2:2,4:3}),("mult 4 at 1, 2 at 2",3,{1:2,0:3}),("mult 6 at 2cos(pi/5), 4 at 2cos(2pi/5)",5,{1:3,2:2}),
         ("mult 6 at 2cos(2pi/7), 2 at 2, 2 at -2",7,{2:3,0:3,7:3}),("mult 4 at 2cos(pi/5), 4 at 2cos(3pi/5)",5,{1:2,3:2}),("mult 6 at 0 only",2,{1:3})]
    def FM(a,N,mk,crit,tb,mod):
        t,b,g=edgesJ(seq(a,N),N); F=abs(t-2)**(mk.get(0,1)+1)+abs(b+2)**(mk.get(N,1)+1); M=0
        for h in range(1,N):
            lo,hi=g[h-1]; x=2*np.cos(np.pi*h/N); d=max(0,lo-x,x-hi); gg=hi-lo; F+=gg**2*((gg+d)**(2*mk[h]) if h in mk else 1)
        for h in range(2*N):
            if h in crit: M+=abs(a[h])**(2*mk[min(h,2*N-h)]+2 if min(h,2*N-h) in mk else 4)
            else: M+=abs(a[h]-mod*T(tb,a,h))**2
        return F,M
    for name,N,mk in cfg:
        P=2*N; crit={0,N}|set(mk)|{(-h)%P for h in mk}; tb=table(N,crit); res=[]
        for mod in (1,):
            for M0 in (1e-6,1e-8,1e-10,1e-12):
                lo,hi=9e9,0
                for _ in range(4000):
                    x=rng.random(N+1)**3*(rng.random(N+1)<.6); s=x.sum()+1e-9; x=x/s
                    a=rnd(N,lambda h:(M0*x[h])**(1/(2*mk.get(h,1)+2)) if h in crit else 0.)
                    for h in range(1,N):
                        if h not in crit: a[h]=mod*T(tb,a,h)+np.sqrt(M0*x[h])*np.exp(2j*np.pi*rng.random()); a[-h%P]=np.conj(a[h])
                    F,M=FM(a,N,mk,crit,tb,mod)
                    if M>1e-3*M0: lo=min(lo,F/M); hi=max(hi,F/M)
                res.append("%.2g..%.2g"%(lo,hi))
        print(" %-42s N=%d: %s"%(name,N,"  ".join(res)),flush=True)
