# Curated by Paata Ivanisvili : test of the flux inequality (Theorem 1), of the steps (1.3), (1.4) of its proof and of Theorem 2, with the exact formulas
#   u_T' = Q/|prod(x-a_i)(x-b_i)|^{1/2} on T, X_T = |Q|/|prod|^{1/2} off T (Q monic of degree n, mean 0 over every component), tanh-sinh quadrature. No code of line A.
import numpy as np,sys,time
_t=np.arange(-3.3,3.3001,1/24.); _s=np.pi/2*np.sinh(_t); LO=1/(1+np.exp(-2*_s)); HI=1/(1+np.exp(2*_s)); WW=np.pi/2*np.cosh(_t)*2*LO*HI/24.      # x=lo+(hi-lo)*LO
def integ(lo,hi,ends,num):                                              # integral over (lo,hi) of num(x)/prod|x-e|^{1/2}
    L=hi-lo; x=lo+L*LO; lg=np.zeros_like(x)
    for e in ends: lg+=np.log(L*LO if e==lo else L*HI if e==hi else np.abs(x-e))
    return (num(x)*np.exp(-.5*lg)*WW).sum(axis=-1)*L
class Mart:
    def __init__(s,comps):
        s.c=[(float(a),float(b)) for a,b in comps]; s.ends=[e for ab in s.c for e in ab]; n=len(s.c); s.mid=np.array([(a+b)/2 for a,b in s.c])
        A=np.zeros((n,n)); r=np.zeros(n)
        for i,(a,b) in enumerate(s.c):
            for j in range(n): A[i,j]=integ(a,b,s.ends,lambda x:np.prod([x-m for k,m in enumerate(s.mid) if k!=j],axis=0) if n>1 else np.ones_like(x))
            r[i]=-integ(a,b,s.ends,lambda x:np.prod([x-m for m in s.mid],axis=0))
        s.co=np.linalg.solve(A,r)
    def Q(s,x):
        n=len(s.mid); return np.prod([x-m for m in s.mid],axis=0)+sum(s.co[j]*(np.prod([x-m for k,m in enumerate(s.mid) if k!=j],axis=0) if n>1 else np.ones_like(x)) for j in range(n))
    def u(s,x):
        for a,b in s.c:
            if a<x<b:
                return abs(integ(a,x,s.ends,s.Q)) if x-a<b-x else abs(integ(x,b,s.ends,s.Q))
        return 0.
    def flux(s,lo,hi):                                                  # integral of X_T over (lo,hi) minus T
        tot=0.; ln=0.; gaps=[(-np.inf,s.c[0][0])]+[(s.c[i][1],s.c[i+1][0]) for i in range(len(s.c)-1)]+[(s.c[-1][1],np.inf)]
        for g,h in gaps:
            l=max(g,lo); r=min(h,hi)
            if r>l: tot+=integ(l,r,s.ends,lambda x:np.abs(s.Q(x))); ln+=r-l
        return tot,ln
def comparison(M,p,d):                                                  # M(p)^2 and J_M^2 for the comparison function of 1.1 (window (p-d,p)); f'=(1/2)q/( (z-e_0)..)^{1/2}
    lo=p-d; E=[]; gaps=[(-np.inf,M.c[0][0])]+[(M.c[i][1],M.c[i+1][0]) for i in range(len(M.c)-1)]+[(M.c[-1][1],np.inf)]
    for g,h in gaps:
        l=max(g,lo); r=min(h,p)
        if r>l: E.append((l,r))
    att=E[0][0]==lo; ends=([E[0][1]] if att else [lo])+[e for ab in (E[1:] if att else E) for e in ab]      # finite end points of K_1
    k=(len(ends)-1)//2; bg=[(ends[2*i],ends[2*i+1]) for i in range(k)]                                   # bounded gaps of K_1
    mid=[(a+b)/2 for a,b in bg]; pr=lambda x,j:np.prod([x-m for i,m in enumerate(mid) if i!=j],axis=0) if len(mid)-(j>=0)>0 else np.ones_like(x)
    c=np.zeros(k)
    if k:
        A=np.array([[integ(a,b,ends,lambda x:pr(x,j)) for j in range(k)] for a,b in bg]); c=np.linalg.solve(A,-np.array([integ(a,b,ends,lambda x:pr(x,-1)) for a,b in bg]))
    q=lambda x:.5*(pr(x,-1)+sum(c[j]*pr(x,j) for j in range(k)))
    Mp=abs(integ(ends[-1],p,ends,q)); J=sum(integ(a,b,ends if not(att and i==0) else ends,lambda x:np.abs(q(x))) for i,(a,b) in enumerate(E))
    return Mp**2,J**2,E
def rndT(rng,n):
    x=0.; c=[]
    for i in range(n):
        L=np.exp(rng.normal()*1.2); c.append((x,x+L)); x+=L+np.exp(rng.normal()*1.2-.3)
    return c
def ratio1(c,i,fr,d):
    M=Mart(c); a,b=c[i]; p=a+fr*(b-a); I,m=M.flux(p-d,p)
    if m<=1e-9*d: return -1,None
    return M.u(p)*np.sqrt(m/(d-m))/I,(M,p,d,I,m)
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); t0=time.time()
    # checks of the formulas
    M=Mart([(0,2.)]); print('formula checks: u of (0,2) at .3: %.3e'%(M.u(.3)-np.sqrt(.3*1.7)),' flux (-.7,0): %.3e'%(M.flux(-.7,0)[0]-np.sqrt(.7*2.7)))
    c=rndT(rng,4); M=Mart(c); R=3e4; I=M.flux(-R,R+c[-1][1]); print('integral of X_T-1 over a large interval / |T| = %.5f'%((I[0]-I[1])/sum(b-a for a,b in c)))
    w=-1; w3=-9; w4=9; k=0; wsum=-9
    for _ in range(N):
        n=int(rng.integers(1,7)); c=rndT(rng,n); i=int(rng.integers(0,n)); a,b=c[i]; fr=rng.random(); d=(fr*(b-a))+np.exp(rng.normal()*1.3)
        r,D=ratio1(c,i,fr,d)
        if D is None: continue
        k+=1; w=max(w,r); M,p,d,I,m=D; Mp2,J2,E=comparison(M,p,d); w3=max(w3,(Mp2+J2)/d-1); w4=min(w4,J2/m); wsum=max(wsum,Mp2/(d-m))
    print('Theorem 1: %d random (T,p,delta), 1..6 components: largest ratio of the two sides of (1.1) %.6f ; (1.3): max (M(p)^2+J^2)/delta-1 = %.2e ; (1.4): min J^2/m = %.8f, max M(p)^2/s = %.8f   (%.0f s)'%(k,w,w3,w4,wsum,time.time()-t0),flush=True)
    # Theorem 2
    t0=time.time(); w1=w2=-1; w5=-1; k=0
    for _ in range(N):
        n=int(rng.integers(1,8)); c=rndT(rng,n); M=Mart(c); T=sum(b-a for a,b in c); 
        tops=[max(M.u(x) for x in np.linspace(a,b,41)[1:-1]) for a,b in c]; v=max(tops)*rng.random()**1.5; P=[]
        for (a,b),t in zip(c,tops):
            if t<=v: continue
            xs=np.linspace(a,b,41); us=[M.u(x) if a<x<b else 0 for x in xs]; j=int(np.argmax(us))
            def root(lo,hi):                                            # u(lo)<v<u(hi)
                for _ in range(45):
                    md=(lo+hi)/2
                    if M.u(md)<v: lo=md
                    else: hi=md
                return hi
            P.append((root(a,xs[j]),root(b,xs[j])))
        if not P: continue
        d=v*np.exp(rng.normal()*1.0); iv=[]                             # thickened P
        for a,b in P:
            if iv and a-d<=iv[-1][1]: iv[-1][1]=max(iv[-1][1],b+d)
            else: iv.append([a-d,b+d])
        I=ln=0.
        for a,b in iv: q=M.flux(a,b); I+=q[0]; ln+=q[1]
        k+=1; w1=max(w1,v*ln/(d/2*I)); w2=max(w2,v*ln/(d/2*(ln+T))); 
        if d<2*v: w5=max(w5,(sum(b-a for a,b in iv))/(T*2*v/(2*v-d)))
    print('Theorem 2: %d random (T,v,delta), 1..7 components: largest v|N|/((delta/2) int_N X_T) = %.5f, largest v|N|/((delta/2)(|N|+|T|)) = %.5f, largest |P+[-delta,delta]|/bound = %.5f   (%.0f s)'%(k,w1,w2,w5,time.time()-t0),flush=True)
