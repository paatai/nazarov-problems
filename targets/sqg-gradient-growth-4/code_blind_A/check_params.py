# Curated by Paata Ivanisvili
# Exponent bookkeeping for blind_reconstruction_A.md. A quantity kappa^x is stored as x (Fraction).
# "X << Y" means x > y. Powers of log(1/kappa) are ignored, so every inequality must be strict.
from fractions import Fraction as F
def run(eps):
    nu = eps/1000
    a = F(1,3)-4*eps; r = a-2*nu; b = a-nu
    eT = -F(2,3)+9*eps                      # exp(sigma T)
    K0 = -F(2,3)+10*eps
    bad = []
    def lt(name,x,y):                       # kappa^x << kappa^y
        if not x > y: bad.append((name,x,y))
    # u = exponent of exp(sigma t): from 0 to eT ; all exponents are affine or max/min of affine in u: test a grid
    for i in range(0,401):
        u = eT*F(i,400)
        h = r-u
        Xout = nu - u/2                     # exp(-sigma t/2) has exponent -u/2
        Bt = min(F(0), a-2*nu+u)            # B = 1 + a kappa^{-2nu} e^{sigma t}
        h1 = min(h, 1-2*nu)
        lt('b<<r',b,r); lt('r<<Xout',r,Xout)
        lt('Xout^2 e^t << 1', 2*Xout+u, F(0))
        lt('r << e^-t/Xout', r, -u-Xout)
        lt('a/Xout<<1', a-Xout, F(0)); lt('aB<<1', a+Bt, F(0))
        lt('slope<<1', Bt+min(r,a), F(0))
        # A(t)/h(t), four terms
        for nm,x in (('t1',a+r-u/2),('t2',2*a-2*nu+r),('t3',1-2*nu+a+Bt),('t4',1-7*eps)):
            lt('A/h '+nm, x-h, eps/2-nu-nu/10)   # A <= kappa^{eps/2-nu} h up to logs (nu/10 margin for equality case)
        # sources that must be below kappa^{1-7eps} or a B h1
        lt('a sqrt(kappa a)', a+(1+a)/2, 1-7*eps)
        lt('a B r sqrt(kappa a)', a+Bt+r+(1+a)/2, 1-7*eps)
        lt('kappa', F(1), 1-7*eps); lt('K0 kappa^2', K0+2, 1-7*eps)
    hT = r-eT
    lt('K0 << a/h(T)', K0, a-hT) if K0>a-hT else bad.append('final')
    lt('kappa << a', F(1), a)
    lt('exceptional set', F(15), hT)
    return bad, dict(a=float(a),hT=float(hT),grad=float(a-hT),K0=float(K0),a2eT=float(2*a+eT),aB=float(a+a-2*nu+eT))
for e in (F(1,500),F(1,1000),F(1,10**5)):
    print('eps =',e, *run(e))
