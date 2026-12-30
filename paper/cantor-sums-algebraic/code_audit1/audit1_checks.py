# Curated by Paata Ivanisvili
# paper audit 1 (N189/N190): brute-force attempts to refute Lemmas 2.4(b), 6.1, 6.4 (schedule and decoder), 8.1 and (9.8)
import math, random
random.seed(7)
dz=lambda x: abs(x-math.floor(x+.5)); rnd=lambda x: math.floor(x+.5)
Phi=lambda u: 2*math.sin(math.pi*u)**2
def setup(be,ga,lam,d,n):
    th=math.log(be)/math.log(ga); k=lambda h: math.floor(h*th+1e-12)
    ld=lam*be**d*ga**(-k(d))
    x=lambda i,z: be**(i-n)*z
    x2=lambda i,z: ld*ga**(-k(n-i))*z
    de=lambda i,z: max(dz(x(i,z)),dz(x2(i,z)))
    return th,k,ld,x,x2,de
def lemma24(be,ga,lam,d,n,ka):
    th,k,ld,x,x2,de=setup(be,ga,lam,d,n); t=ka/2
    phi=lambda u:(2*ka+(1-2*ka)*math.cos(math.pi*u)**2)*math.exp(-t*Phi(u))
    def F(y):
        p=1.
        for j in range(1,n+1): p*=phi(be**-j*y)
        for q in range(k(d)+1,k(d+n)+1): p*=phi(lam*be**d*ga**-q*y)
        return p
    N=math.floor(be**n); Z=sum(F(z) for z in range(-N,N+1)); w=0
    for _ in range(40):
        c=random.randint(-10**9,10**9); w=max(w,sum(F(z) for z in range(c,c+math.floor(be**n)+1))/Z)
    return Z,w
print('Lemma 2.4(b), D=1: Z and the largest ratio found (the proof allows 16e^{2C})')
for p in ((2.5,5,1.,0,7),(3,10**.5,1.4142,3,5),(1+2**.5,5,1.,5,6)): print(p,['%.3f'%v for v in lemma24(*p,1/18)])

def coding(be,ga,lam,d,n,r,extra):
    th,k,ld,x,x2,de=setup(be,ga,lam,d,n)
    N=math.floor(be**n); ZZ=range(-N,N+1); NB=-(-n//r); s=[min(a*r,n) for a in range(NB+1)]
    D={z:[de(i,z)**2 for i in range(n+1)] for z in ZZ}
    E=lambda z,i,j: sum(D[z][i:j+1])
    auto={NB,NB-1}|set(extra); bp=lambda b:min(NB,b+1)
    from functools import lru_cache
    @lru_cache(None)
    def pred(a,b,q):
        C=[z for z in ZZ if abs(x(s[a-1],z)-q)<=2/3+1e-12]
        if not C: return 0
        zs=min(C,key=lambda z:(round(E(z,s[a-1]+1,s[bp(b)]),12),z)); return rnd(x(s[a],zs))
    bad=0; steps=0; viol=0
    for z in random.sample(list(ZZ),min(len(ZZ),400)):
        def fail(a,b):
            y=x(s[a-1],z); return any(abs(q-y)<=2/3 and abs(pred(a,b,q)-x(s[a],z))>2/3 for q in range(rnd(y)-2,rnd(y)+3))
        b=NB; pay=set(auto); bof={}; Ms=[]
        while b>0:
            f=[a for a in range(1,b+1) if a not in auto and fail(a,b)]
            if not f:
                for a in range(1,b+1): bof[a]=b
                break
            a=max(f); M=E(z,s[a-1]+1,s[bp(b)]); Ms.append(M); steps+=1
            # Claim: some stage i of the block has 1/6<|Delta_i|<=2beta for z and a z' of energy <= M
            ok=False
            for zp in ZZ:
                if E(zp,s[a-1]+1,s[bp(b)])<=M+1e-12:
                    for i in range(s[a-1]+1,s[a]+1):
                        if 1/6-1e-12<abs(x(i,z)-x(i,zp))<=2*be+1e-9: ok=True;break
                if ok: break
            viol+= not ok
            pay.add(a)
            for aa in range(a,b+1): bof[aa]=b
            b=a-1
        q=rnd(x(0,z))
        for a in range(1,NB+1):
            q=rnd(x(s[a],z)) if a in pay else pred(a,bof[a],q)
            if abs(q-x(s[a],z))>2/3+1e-9: bad+=1
        if q!=z: bad+=1
        if sum(Ms)>2*E(z,1,n)+1e-9: viol+=1
    return bad,viol,steps
print('Lemma 6.4: (decoder errors, violations of the Claim or of sum M<=2E, recorded steps)')
for p in ((2.5,5,1.,0,7,1,()),(2.5,5,1.4142,4,8,1,(3,)),(3,10**.5,1.,2,6,1,()),(1+2**.5,5,1.,1,8,2,()),(7/3,9,1.,0,8,1,(2,))): print(p,coding(*p))

w=0
for _ in range(200000):
    c=[random.gauss(0,1) for _ in range(4)]; psi=lambda u:sum(cj*(1-math.cos(2*math.pi*(j+1)*u)) for j,cj in enumerate(c))
    B=sum(abs(cj)*(2*math.pi*(j+1))**4 for j,cj in enumerate(c)); u,v=random.uniform(-.5,.5),random.uniform(-.5,.5)
    w=max(w,abs(.5*(psi(u+v)+psi(u-v))-psi(u)-psi(v))/(.25*B*u*u*v*v+1e-300))
print('(9.8): largest ratio lhs/rhs (must be <=1): %.4f'%w)
w=0;w2=0
for _ in range(4000):
    be,ga=random.choice([(2.5,5.),(3.,10**.5),(1+2**.5,5.),(7/3,9.)]); lam=random.choice([1.,.37,2**.5]); d=random.randint(0,12); n=random.randint(3,14)
    th,k,ld,x,x2,de=setup(be,ga,lam,d,n); z=random.randint(-int(be**n),int(be**n)); zp=random.randint(-int(be**n),int(be**n))
    En=sum(Phi(be**-j*z) for j in range(1,n+1))+sum(Phi(lam*be**d*ga**-q*z) for q in range(k(d)+1,k(d+n)+1))
    w=max(w,sum(de(i,z)**2 for i in range(1,n+1))/(1+En)/(1+1/th))
    i=random.randint(1,n); s=random.randint(i,n); u=x(i,z)-x(i,zp); v=x2(i,z)-x2(i,zp)
    T=.5*(s-i)*math.log(be); e=sum(dz(be**j*u)**2 for j in range(int(T/math.log(be)+1e-9)+1))+sum(dz(ga**j*v)**2 for j in range(int(T/math.log(ga)+1e-9)+1))
    r=4*sum(de(q,z)**2+de(q,zp)**2 for q in range(i,s+1)); w2=max(w2,e-r)
print('Lemma 8.1: max E_z/((1+E)(1+1/theta)) = %.3f;  Lemma 6.1: max(energy-bound) = %.2e (must be <=0 up to rounding)'%(w,w2))
