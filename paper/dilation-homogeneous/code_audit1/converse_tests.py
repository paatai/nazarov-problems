# Curated by Paata Ivanisvili
# Paper audit 1 of dilation-homogeneous: explicit checks for Propositions 6.2, 2.3 (second case), 1.4, Theorem 1.3 (b).
from mpmath import mp, mpf, quad, log, exp, sqrt, cos, tan, pi, findroot, diff
mp.dps=30
print('Prop 6.2 for |x|^d on narrow cones: smallest second difference defect of h=(int_a^tau u^(n-1)|w+uv|^d du)^(1/alpha), v=e1, w=e2')
for (n,d,eps) in ((2,1,.3),(2,mpf('.5'),.05),(3,2,.01),(2,7,.1)):
    al=n+d; a=mpf(1)/tan(eps*mpf('.9')); F=lambda x: quad(lambda u:u**(n-1)*(1+u*u)**(mpf(d)/2),[a,x]); h=lambda x:F(x)**(1/mpf(al))
    out=[]
    for dl in (mpf('.02'),mpf('.5'),mpf('.98')):
        best=None
        for q in range(1,14):
            for r in (2,8,64):
                eta=a*mpf(2)**q; tau=eta*r; g=h(dl*eta+(1-dl)*tau)-dl*h(eta)-(1-dl)*h(tau); g/=h(tau)
                best=g if best is None or g<best else best
        out.append(mp.nstr(best,3))
    print('  n=%s d=%s eps=%s: smallest h(z)-delta h(eta)-(1-delta)h(tau) over h(tau), delta=.02,.5,.98:'%(n,d,eps),out,'(negative = (1.8) violated by a cap)')
print('Prop 2.3, second case: S with a small dip; hypothesis with delta0=1/2, delta\'=0.9, any c_N^(1/N)->1')
S=lambda t: 1-mpf('.05')*(4*t*(1-t))**2           # log S < 0 inside, = 0 at the ends: l=0
d0=mpf('.5'); dp=mpf('.9')
for sg in (mpf('.3'),mpf('.1'),mpf('.03'),mpf('.01')):
    r=400; g=lambda t: log(S(t))+r*log(1+sg*t/r); m1=max(g(mpf(i)/2000*(1-d0)) for i in range(2001)); m0=g(mpf(0)); m2=max(g(mpf(i)/2000) for i in range(2001))
    print('  sigma=%s: max_[0,1-d0] g_r = %s, needed (delta\' g(0)+(1-delta\')max) = %s -> %s'%(mp.nstr(sg,3),mp.nstr(m1,4),mp.nstr(dp*m0+(1-dp)*m2,4),'violated' if m1<dp*m0+(1-dp)*m2 else 'not violated'))
print('Prop 1.4: beta Q(0)-1 for N = C_d eps^-2 log^2(1/eps), and smallest N at which some beta gives beta Q(0)>1')
def val(d,eps,N,be):
    a=eps/2; f=lambda u: mpf(d)/2*log(1+u*u)+(N-1)*log(1+be*u/(N-1)); L=min(a,60/be); return be*quad(lambda r:exp(f(-r)),[0,L/8,L/2,L])-1
for d in (mpf('.5'),1,3):
    for eps in (mpf('.1'),mpf('.03'),mpf('.01')):
        lam=log(1/eps); N=int((1+256/mpf(d))*lam**2/eps**2)+1; v=val(d,eps,N,8*lam/eps)
        lo=1; hi=N
        def ok(N):
            return any(val(d,eps,N,c*lam/eps)>0 for c in (2,3,4,5,6,8,10))
        if ok(N):
            while hi>lo*1.05:
                m=int(sqrt(mpf(lo)*hi)); (lo,hi)=(lo,m) if ok(max(m,2)) else (m,hi)
        print('  d=%s eps=%s: N=%d, beta Q(0)-1 = %s ; threshold N* ~ %d, N* eps^2/log^2 = %s, c_d eps^-2 = %s'%(mp.nstr(mpf(d),2),mp.nstr(eps,2),N,mp.nstr(v,3),hi,mp.nstr(hi*eps**2/lam**2,3),mp.nstr((250*(1+mpf(d)))**-2/eps**2,2)))
