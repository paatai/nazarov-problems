# Curated by Paata Ivanisvili
# Integrator's check, in ball arithmetic (python-flint), of all numerical values that are used in Theorems 13, 15 and 16 of constructor_B.md.
# For S = union of p intervals: theta'(x) = Q(x)/prod|x-e|^(1/2), Q monic of degree p with integral 0 over each component; max u_S = largest |integral from an end to the zero of Q|.
from flint import arb, acb, arb_mat, ctx
ctx.prec=140; PI=arb.pi(); A=lambda x: x if isinstance(x,arb) else arb(x)
def sigma(lengths,gaps):                     # ball that contains 1-2 max u_S
    e=[]; x=arb(0)
    for i,l in enumerate(lengths): e+=[x,x+A(l)]; x=x+A(l)+(A(gaps[i]) if i<len(gaps) else 0)
    p=len(lengths); HP=PI/2
    def data(j):
        a,b=e[2*j],e[2*j+1]; m,R=(a+b)/2,(b-a)/2; oth=[(q,1 if q>m else -1) for i,q in enumerate(e) if i//2!=j]
        def w(t,analytic):                   # 1/sqrt(prod over the other end points), t complex
            X=m+R*t.sin(); r=acb(1)
            for q,s in oth: r*=((q-X)*s).sqrt(analytic=analytic)
            return X,1/r
        return w
    W=[data(j) for j in range(p)]; tol=arb(2)**(-90)
    I=lambda f,a,b: acb.integral(f,acb(a),acb(b),abs_tol=2.0**-100,rel_tol=2.0**-100).real
    def mom(j,k,a,b):
        def f(t,an): X,r=W[j](t,an); return X**k*r
        return I(f,a,b)
    M=arb_mat(p,p,[mom(j,k,-HP,HP) for j in range(p) for k in range(p)]); r=arb_mat(p,1,[-mom(j,p,-HP,HP) for j in range(p)]); c=M.solve(r); C=[c[k,0] for k in range(p)]
    H=[]
    for j in range(p):
        m,R=(e[2*j]+e[2*j+1])/2,(e[2*j+1]-e[2*j])/2; Q=lambda t: sum((C[k]*(m+R*t.sin())**k for k in range(p)),(m+R*t.sin())**p)
        lo,hi=-HP,HP; s=1 if Q(lo)>0 else -1; assert (Q(lo)>0 or Q(lo)<0) and s*Q(hi)<0
        for _ in range(400):
            if hi-lo<arb(2)**(-70): break
            z=arb(((lo+hi)/2).mid()); v=s*Q(z)
            if v>0: lo=z
            elif v<0: hi=z
            else:                            # z is (nearly) the zero itself: symmetric sets
                d=arb((hi-lo).mid())/8; l,h=arb((z-d).mid()),arb((z+d).mid()); assert s*Q(l)>0 and s*Q(h)<0; lo,hi=l,h
        assert hi-lo<arb(2)**(-70)
        def f(t,an): X,r=W[j](t,an); return sum((C[k]*X**k for k in range(p)),X**p)*r
        a=abs(I(f,-HP,lo)); box=acb(lo.union(hi)); H.append(a+arb(0,1)*abs(f(box,False).real)*(hi-lo))      # maximum in [lo,hi]: |difference| <= |f|(hi-lo)
    top=H[0]
    for h in H[1:]: top=top.max(h)
    return 1-2*top
def D(v,s,h):
    v,s,h=A(v),A(s),A(h); g=(s-2*(1+h)*v)/(2*(1-s)); H0=1/(2*(1+h)); G=H0+g; assert g>v*v/G and g*(2*H0+g)>v*v and v<s/(2*(1+h))
    return 2*v*(1-1/(1+2*g)**2).sqrt()*(1-(v*(g*(2*H0+g)).sqrt()/((G-v*v/G)*(g-v*v/G))).atan()/PI)
kap=lambda b,h: 2*(b+h)*(PI*h/(4*(b+h))).cot().log(); r=lambda t: (1+2*t)/PI*(PI*t/(2*(1+2*t))).cot().log()
f=lambda x,n=7: x.str(n,radius=False); q='0.25'
print('THEOREM 13: h-, h+, sigma_*(h-), s, D(v,s,h+), quotient D(1+h+)/h+')
for a,b,s,v in (('0.03','0.0366','0.193','0.055'),('0.02','0.03','0.183','0.053'),('0.008','0.02','0.164','0.048'),('0.0002','0.008','0.108','0.032')):
    S=sigma([q,'0.75'],[a]); d=D(v,s,b); assert S>=A(s) and d>A(b)/(1+A(b)); print(a,b,f(S,10),s,f(d),f(d*(1+A(b))/A(b),5))
s6=sigma([q,'0.75'],['1e-6']); print('sigma_*(1e-6) =',f(s6,10)); assert s6>arb('0.0721')
assert r(arb('0.0366'))<1; print('r(.0366) =',f(r(arb('0.0366'))))
print('THEOREM 15: D(.031,.104,.0083) =',f(D('0.031','0.104','0.0083')),' D(.02,.066,.0018) =',f(D('0.02','0.066','0.0018')))
assert D('0.031','0.104','0.0083')>arb('0.0083')/arb('1.0083') and D('0.02','0.066','0.0018')>arb('0.0018')/arb('1.0018')
for n in (2,3,4,5):
    lo,hi=arb(1e-6),arb(1)
    for _ in range(80):
        m=arb(((lo+hi)/2).mid()); lo,hi=(lo,m) if kap(arb(1),m)<n*PI else (m,hi)
    print('t_%d = %s'%(n,f(hi)),end='  ')
print(); tau=arb('0.00062'); L2=['0.2497','0.7503']; L3=['0.2498','0.5004','0.2498']
print('THEOREM 16: gamma-, gamma+, delta-, delta+, lower bound, s, D(v,s,e+), quotient D(1+e+)/e+'); mn=9
T=[('0','0.0002',[('0.0313','0.0369','0.193','0.055'),('0.014','0.0313','0.174','0.05'),('0.0042','0.014','0.150','0.045'),('0.0012','0.0042','0.129','0.0375'),('0.0003','0.0012','0.112','0.0325'),('0.0001','0.0003','0.101','0.03')]),
('0.0002','0.002',[('0.0112','0.0376','0.283','0.08'),('0.0033','0.0112','0.259','0.075'),('0.0009','0.0033','0.238','0.07'),('0.0002','0.0009','0.220','0.065')]),
('0.002','0.01',[('0.0123','0.0411','0.315','0.0875'),('0.0036','0.0123','0.291','0.0825'),('0.002','0.0036','0.281','0.0825')]),
('0.01','0.038',[('0.0167','0.0558','0.353','0.095'),('0.01','0.0167','0.341','0.095')])]
for g1,g2,rows in T:
    eps=tau+A(g2); Lp=1+eps; top=A(rows[0][1]); assert Lp*r(top/Lp)<=1-3*eps/2      # case (iii) of Step 2 covers delta >= delta+ of the first row
    for d1,d2,s,v in rows:
        low=sigma(L2,[A(d1)/Lp])-eps if g1=='0' else sigma(L3,[A(g1)/(1+tau),A(d1)/(1+tau)])-tau
        ep=eps+A(d2); d=D(v,s,ep); quo=d*(1+ep)/ep; assert low>=A(s) and quo>=arb('1.05'); mn=min(mn,float(quo.lower())); print(g1,g2,d1,d2,f(low,8),s,f(d),f(quo,6))
print('smallest quotient %.4f'%mn)
assert kap(arb(q),tau)<PI and kap(arb('0.5')+tau,arb('0.038'))<PI; print('kappa(1/4,tau)/pi = %s, kappa(1/2+tau,.038)/pi = %s'%(f(kap(arb(q),tau)/PI),f(kap(arb('0.5')+tau,arb('0.038'))/PI)))
s7=sigma(L2,[arb('1e-6')/arb('1.0002')])-arb('0.0002'); assert s7>arb('0.071') and D('0.0225','0.071','0.0003')>arb('0.0003'); print('sigma_2(1e-6/1.0002)-.0002 =',f(s7,8),' D(.0225,.071,.0003) =',f(D('0.0225','0.071','0.0003')))
s0=lambda h: (1/(arb('1.025')/h).log()).atan()/(4*PI); n=0
st=[(1e-9*(9.4e6)**(i/8000),1e-9*(9.4e6)**((i+1)/8000)) for i in range(8000)]
for a,b in st:                               # D(s/4,s,e) >= .48 s^(3/2): D decreases in e, so e = 2e-4 (e <= 2e-4)
    x=arb((a+b)/2,(b-a)/2*1.0001); g=(x-2*(1+arb('0.0002'))*x/4)/(2*(1-x)); H0=1/(2*(1+arb('0.0002'))); G=H0+g; v=x/4
    d=2*v*(1-1/(1+2*g)**2).sqrt()*(1-(v*(g*(2*H0+g)).sqrt()/((G-v*v/G)*(g-v*v/G))).atan()/PI); assert d>=arb('0.48')*x*x.sqrt(),(a,b,d); n+=1
h=arb('0.0002'); S=s0(h); assert D(S/4,S,h)>h; dl=arb('1e-6'); S=s0(dl)-3*dl; assert D(S/4,S,3*dl)>6*dl
print('D(s/4,s,e) >= .48 s^1.5 for 1e-9 <= s <= .0094, e <= 2e-4: verified on',n,'balls; crude bounds at h = 2e-4 and delta = 1e-6: verified'); print('ALL CHECKS PASSED')
