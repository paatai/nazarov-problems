# Curated by Paata Ivanisvili
# N055, Theorem S3, second reader: recomputation of all numbers of the kernel lemma (L6) and of the radial lemma (L8).
# Parts 1-4 are rigorous (exact rationals / interval arithmetic); parts 5-7 are independent numerical tests.
import random, math
from fractions import Fraction as Fr
import sympy as sp, mpmath
from mpmath import iv, mp
iv.dps=30; mp.dps=30
ok=True
def test(name,c,info=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+name,info)
# ---------- 1. closed forms and signs used in L6 (exact, sympy)
a,t,B=sp.symbols('a t B',positive=True)
phi=t**4*(3-2*t)/(2*(1-t)**2); k=sp.simplify(sp.diff(phi,t)/(2*t)); t0=a/(1+a)
A2S=a**-4*(phi.subs(t,t0)+k.subs(t,t0)*(a**2*B-t0**2))                       # a^2 S(a,b), B=b^-2, b<=1+a
cl=((6+4*a+a**2)/(1+a)*B-(3+3*a+a**2)/(1+a)**3)/2
test('a^2 S(a,b) closed form for b<=1+a',sp.simplify(A2S-cl)==0)
d1=sp.factor(sp.together(sp.diff(cl,a).subs(B,1))*2*(1+a)**4); d0=sp.factor(sp.together(sp.diff(cl,a).subs(B,(1+a)**-2))*2*(1+a)**4)
test('d/da at B=1 and B=(1+a)^-2 has positive coefficients',all(c>0 for c in sp.Poly(sp.expand(d1),a).coeffs()+sp.Poly(sp.expand(sp.simplify(d0)),a).coeffs()),(sp.expand(d1),sp.expand(sp.simplify(d0))))
S1=cl.subs(a,1); test('S(1,1)=37/16, dS/dB=11/4',S1.subs(B,1)==sp.Rational(37,16) and sp.diff(S1,B)==sp.Rational(11,4),sp.expand(S1))
test('series: phi(t)=1/2 sum_{j>=2}(j+1)t^(j+2)',sp.series(phi-sum((j+1)*t**(j+2) for j in range(2,12))/2,t,0,13).removeO()==0)
u=sp.symbols('u',positive=True)   # t0=u in (0,1/2]: slope of phi(-t) at t=a is below k(t0)
km=(t**2*(6+8*t+3*t**2)/(1+t)**3/2); test('slope comparison',sp.expand(sp.simplify((k.subs(t,u)-km.subs(t,u/(1-u)))*2*(1-u)**3/u**2)-(8*u-12*u**2+6*u**3-u**4))==0)
c,d,x,y=sp.symbols('c d x y',positive=True)
det=(x**2*(x-y)+x**3+y**3)*(-y**2*(x-y)+x**3+y**3)-(x**3+y**3)**2
test('pair inequality: discriminant',sp.expand(det-(x-y)**2*(x**4+x**3*y-x**2*y**2+x*y**3+y**4))==0)
# ---------- 2. z(a)=a^2 int_1^infty S(a,b)(9/16)b^(5/4) db  (interval arithmetic)
def z(a):
    a=iv.mpf(a); q=1+a; q4=iv.sqrt(iv.sqrt(q)); I=((6+4*a+a*a)/q*4*(q4-1)-(3+3*a+a*a)/q**3*iv.mpf(4)/9*(q*q*q4-1))/2; s=iv.mpf(0); J=60
    for j in range(2,J): s+=(j+1)*a**(j-2)*q**(-j)*q4/(j-iv.mpf(1)/4)
    s+=iv.mpf([0,(4*iv.mpf(1)/2**J*8).b])                                    # tail: (j+1)/(j-1/4)<=2, a^(j-2)q^-j<=4*2^-j (a<=1) -> <= 32*2^-J
    return iv.mpf(9)/16*(I+s/2)
z1=z(1); test('1 < z(1) < 1.02',z1.a>1 and z1.b<1.02,z1)
M=200; mar=min((iv.mpf(6)/10+iv.mpf(9)/10*(iv.mpf(i)/M)**2-z(iv.mpf(i+1)/M)).a for i in range(M)); test('z(a_(i+1)) <= 0.6+0.9 a_i^2 on the grid of 200 (z is non-decreasing)',mar>0,'smallest margin %s'%mpmath.nstr(mar,6))
# ---------- 3. first variation at P=r^(1/4)
co=iv.mpf(7)/4*(iv.mpf(71)/32-iv.mpf(15)/4*(1+z1+iv.mpf(37)/64+iv.mpf(11)/2))+44; test('coefficient of int a^(-11/4) D negative',co.b<0,co)
# ---------- 4. table in n
A=lambda n: Fr(6,5)+Fr(3,2)*n+Fr(37,16)*(Fr(1,4)-n)*(2+n)+Fr(102,100)*(Fr(5,8)-n)+Fr(53,32)*(Fr(1,4)-n)**2
def En(n,u):  # 4 (psi(log u)-1)^2/log u
    psi=(1+n/2)*u-n/2*u**3; return 4*iv.mpf((psi-1).numerator)**2/iv.mpf((psi-1).denominator)**2/iv.log(iv.mpf(u.numerator)/u.denominator)
for lo,hi,low,txt in ((Fr(1,5),Fr(1,4),iv.mpf(3)/4,'3/4'),(Fr(3,20),Fr(1,5),En(Fr(1,5),Fr(7,4)),'u=7/4'),(Fr(1,10),Fr(3,20),En(Fr(3,20),Fr(2)),'u=2'),(Fr(0),Fr(1,10),En(Fr(1,10),Fr(2)),'u=2')):
    v=A(lo)-Fr(3,2); test('n in [%s,%s]: A(n)-3/2 <= %.4f < E >= %.4f (%s)'%(lo,hi,float(v),float(low.a),txt),iv.mpf(v.numerator)/v.denominator<low)
s=sp.symbols('s'); X=sp.symbols('X',positive=True); e=sp.integrate(sp.expand((sp.Rational(9,8)-sp.Rational(3,8)*X)**2),(X,1,3))/2; test('int psi_{1/4}\'^2 = 3/16',sp.simplify(e-sp.Rational(3,16))==0,e)
# ---------- 5. L6(a),(b) by brute force
def S(a,b):
    T=a/b
    if b>=1+a: return a**-6*T**4*(3-2*T)/(2*(1-T)**2)
    return a**-2*((6+4*a+a*a)/(1+a)/b**2-(3+3*a+a*a)/(1+a)**3)/2
def So(a,b): a,b=min(a,b),max(a,b); return a**-6*S(1.,b/a)
random.seed(5); w=1e9; w2=1e9
for _ in range(400000):
    a_=random.random()**.7; b_=1+random.random()**2*random.choice([.3,2,10]); c_=random.choice([-1,1,random.uniform(-1,1)]); r2=a_*a_+b_*b_-2*a_*b_*c_
    if a_<.02: continue
    if random.random()<.3 and abs(a_*a_+b_*b_-1)<=2*a_*b_: c_=(a_*a_+b_*b_-1)/(2*a_*b_); r2=1.
    l=a_**-4*(.5*min(1,1/max(r2,1e-9))-.5/b_**2-a_*c_/b_**3); w=min(w,(S(a_,b_)-l)*a_**2)
    al=1+3*random.random(); be=al*b_; r2=al*al+be*be-2*al*be*c_; l=al**-4*(.5*min(al**-2,1/max(r2,1e-9))-.5/be**2)-al*be*c_/(al*be)**4; w2=min(w2,(So(al,be)-l))
test('L6(a) and L6(b) on 400000 samples',w>-1e-9 and w2>-1e-9,'min %.2e %.2e'%(w,w2))
# ---------- 6. L8 on random admissible data, every term computed from its definition
def data(rng,mode):
    while True:
        k=rng.randint(1,4); pos=sorted(rng.uniform(.05,.75) for _ in range(k)); ms=[rng.random() for _ in pos]; P1=sum(mm*(p**-2-1)/2 for p,mm in zip(pos,ms)); ms=[mm/P1 for mm in ms]; n=sum(ms)
        if n<=.25: break
    out=[]; N=n; c=1+n/2; b=1.0      # P=c-N/(2r^2)
    grid=[1.*1.01**i for i in range(1500)]          # up to 3e6; all atoms are below 2e3
    fine=lambda c,N,b: all(c-N/(2*r*r)<=r**.25+1e-12 for r in [b*(1+1e-6),b*1.003,b*1.006]+[g for g in grid if g>b])
    while b<2e3:
        hi=1.0; 
        while fine(c+hi/(2*b*b),N+hi,b): hi*=2
        lo=0.
        for _ in range(40):
            mid=(lo+hi)/2
            if fine(c+mid/(2*b*b),N+mid,b): lo=mid
            else: hi=mid
        M=lo*(1. if mode==0 else rng.random()**(.3 if mode==1 else 2)); out.append((b,M)); N+=M; c+=M/(2*b*b); b*=1.06 if mode==0 else 1+rng.random()*.5
    return list(zip(pos,ms)),out,n
def energy(pts):   # 4 int r p'^2 with N piecewise constant
    E=0; N=0; c=0; F=lambda r,N,c: -(9*N*N/24)*r**-6+(3*N*c/4)*r**-4-(c*c/2)*r**-2
    for i,(p,mm) in enumerate(pts):
        N+=mm; c+=mm/(2*p*p); r2=pts[i+1][0] if i+1<len(pts) else None; E+=(F(r2,N,c) if r2 else 0)-F(p,N,c)
    return 4*E
worst=1e9; best=-1e9; rng=random.Random(11)
for trial in range(60):
    I,O,n=data(rng,trial%3); Pf=lambda r: sum(mm*(p**-2-r**-2)/2 for p,mm in I+O if p<r)
    RL=sum(M*b**-4*(b**.25-Pf(b)) for b,M in O)+sum(mm*M*S(p,b) for p,mm in I for b,M in O)+.5*sum(M*M2*So(b,b2) for b,M in O for b2,M2 in O)+.5*O[0][1]**2-energy(I+O)
    ein=energy(I+[(1.,0.)])-energy([(1.,n)])-4*0; r=1.; c=1+n/2; tail=4*(9*n*n/24-3*n*c/4+c*c/2); Ein=energy(I)-tail   # inner energy = total with N=n outside minus the part r>1
    bound=float(A(Fr(n).limit_denominator(10**9)))-1.5-Ein; worst=min(worst,bound-RL); best=max(best,RL)
    if any(Pf(1.0037**i)>1.0037**(i/4)+1e-3 for i in range(0,3000,7)): ok=False; print('FAIL inadmissible data')
    if trial<3:
        s_=[-4+20*i/200000 for i in range(200001)]; q_=0; N_=c_=0.; j_=0; X_=I+O
        for s0 in s_:
            r_=math.exp(s0)
            while j_<len(X_) and X_[j_][0]<r_: N_+=X_[j_][1]; c_+=X_[j_][1]/(2*X_[j_][0]**2); j_+=1
            q_+=(N_/r_**3-(c_-N_/(2*r_*r_))/r_)**2*1e-4
        test('energy formula against quadrature',abs(4*q_-energy(X_))<2e-2*energy(X_),'%.4f %.4f'%(4*q_,energy(X_)))
    if Ein<.75-1e-9: ok=False; print('FAIL inner energy',n,Ein)
test('L8: RL <= A(n)-3/2-En and RL<0 on 60 random data',worst>-1e-6 and best<0,'min(bound-RL)=%.3f, max RL=%.3f'%(worst,best))
# ---------- 7. identity (c) of the one-centre lemma for a random profile U(r)
mp.dps=20
t1,t2=mpmath.mpf('.05'),mpmath.mpf('.7'); L=mpmath.log(t2/t1); U=lambda r: r**1.3/(1+r**1.1)*(1+.3*mpmath.sin(2*mpmath.log(1+3*r))); Up=lambda r: mpmath.diff(U,r); q=lambda r: U(r)/r; qp=lambda r: Up(r)/r-U(r)/r**2
xi=lambda r: 0 if r<=t1 else (1 if r>=t2 else mpmath.log(r/t1)/L); dxi=lambda r: 1/(r*L) if t1<r<t2 else 0
b=lambda r: r**-2 if r>=t2 else (xi(r)*r**-2+(r**-2-t2**-2)/(2*L) if r>=t1 else (t1**-2-t2**-2)/(2*L))
g=lambda r: xi(r)*r**-4; dg=lambda r: dxi(r)*r**-4-4*xi(r)*r**-5; Q=lambda f,p: mpmath.quad(f,p)
pts=[0,.01,t1,.2,t2,2,10,100,1e4,1e7]
lhs=Q(lambda r:((2*b(r)/r**2+2*g(r))*Up(r)**2+dg(r)*U(r)*Up(r))*r**3,pts); H=lambda t:2/t**2*Q(lambda r:U(r)**2/r,[0,t/50,t/5,t]); hh=lambda t:(U(t)/t)**2
rhs=((hh(t2)+H(t2))-(hh(t1)+H(t1)))/(2*L)+Q(lambda r:(2*b(r)*r**3+2*xi(r)*r)*qp(r)**2,pts)
test('identity (c) of L3',abs(lhs-rhs)<1e-5*abs(rhs),'%s %s'%(mpmath.nstr(lhs,10),mpmath.nstr(rhs,10)))
# ---------- 8. L7(d): II'+III'-Gt.Go <= intint S + (1/2)intint S_o + (1/2)Nout((1,kap])^2 for point masses (eta = delta at kap)
rng=random.Random(3); w=1e9; tight=1e9
tau=lambda r,k: .5*max(r,k)**-2
for trial in range(3000):
    kap=1+rng.choice([.001,.02,.05]); pts=[]
    for _ in range(rng.randint(2,9)):
        e=[rng.gauss(0,1) for _ in range(4)] if trial%2 else [rng.choice([-1,1]),.02*rng.gauss(0,1),0,0]
        l=math.sqrt(sum(c*c for c in e)); r=rng.choice([rng.uniform(.1,1),rng.uniform(1,1.06),rng.uniform(1,2.2),rng.uniform(1,9)]); pts.append(([r*c/l for c in e],r,rng.random()**2))
    dot=lambda x,z: sum(p*q for p,q in zip(x,z)); dist=lambda x,z: math.sqrt(sum((p-q)**2 for p,q in zip(x,z)))
    II=sum(m1*r1**-4*m2*(tau(dist(x,z),r1)-tau(r2,r1)) for x,r1,m1 in pts if r1>1 for z,r2,m2 in pts)
    III=sum(m1*r1**-4*m2*(tau(dist(x,z),kap)-tau(r2,kap)-(dot(x,z)*r2**-4 if r2>kap else 0)) for x,r1,m1 in pts if r1<=1 for z,r2,m2 in pts)
    Gt=[sum(m2*z[i]*r2**-4 for z,r2,m2 in pts if r2>kap) for i in range(4)]; Go=[sum(m2*z[i]*r2**-4 for z,r2,m2 in pts if r2>1) for i in range(4)]
    rhs=sum(m1*m2*S(r1,r2) for x,r1,m1 in pts if r1<=1 for z,r2,m2 in pts if r2>1)+.5*sum(m1*m2*So(r1,r2) for x,r1,m1 in pts if r1>1 for z,r2,m2 in pts if r2>1)+.5*sum(m2 for z,r2,m2 in pts if 1<r2<=kap)**2
    w=min(w,rhs-(II+III-dot(Gt,Go)))
test('L7(d) on 3000 random point configurations',w>-1e-9,'min(rhs-lhs)=%.2e'%w)
print('ALL PARTS:','ALL PASS' if ok else 'FAILURE')
