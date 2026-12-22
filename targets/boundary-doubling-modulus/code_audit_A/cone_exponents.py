# Curated by Paata Ivanisvili
# Consistency with targets/lipschitz-cone-nodal-count: smallest change delta of the half-angle of a circular cone (from pi/2) that reverses the order of the two exponents used in a stage,
# (a) nu(Z_j)>nu(S_j) in the cone pi/2-delta (degrees N=2j+1 -> N+1), (b) nu(S_j)>nu(Z_{j+1}) in the cone pi/2+delta (N=2j+2 -> N+1).  Theorem 1 requires slope*degree >= const.
from mpmath import mp, mpf, hyp2f1, pi, sin, findroot, tan
mp.dps=60
def f(m,nu,g): return hyp2f1(m-nu,m+nu+1,m+1,sin(g/2)**2)
def nu(m,j,g,guess):
    lo,hi=guess-mpf('0.35'),guess+mpf('0.35')
    if f(m,lo,g)*f(m,hi,g)>0: raise ValueError((m,j,float(guess)))
    for _ in range(60):
        c=(lo+hi)/2
        if f(m,lo,g)*f(m,c,g)<=0: hi=c
        else: lo=c
    return (lo+hi)/2
def track(m,j,d,sgn,steps=6):                                     # continuation in delta from the half-space value m+2j+1
    v=mpf(m+2*j+1); p=v; h=d/steps
    for i in range(1,steps+1):
        x=nu(m,j,pi/2-sgn*h*i,v+(v-p)); p,v=v,x
    return v
def crit(j,which):
    N=2*j+1 if which=='a' else 2*j+2; sgn=1 if which=='a' else -1
    A,B=((0,j),(2*j+1,0)) if which=='a' else ((2*j+1,0),(0,j+1))
    n=12+N//3
    g=lambda d: track(*A,d,sgn,n)-track(*B,d,sgn,n)
    lo=mpf(1)/N; hi=None
    if g(lo)>=0: raise ValueError('reversal below 1/N')
    x=lo
    while x<mpf('0.5'):                                           # first sign change; for small degrees there is none
        y=x+mpf('0.25')/N
        if g(y)>0: lo,hi=x,y; break
        x=y
    if hi is None: return N,None
    for _ in range(22):
        c=(lo+hi)/2
        if g(c)<0: lo=c
        else: hi=c
    return N,lo
for which in 'ab':
    for j in (3,6,12,24,40,60):
        N,d=crit(j,which)
        if d is None: print('(%s) j=%2d degree N=%2d: no reversal for delta<=0.5'%(which,j,N)); continue
        print('(%s) j=%2d degree N=%2d: delta_crit=%.5f, slope*degree=%.4f (pi/2=1.5708), tan(delta)*mu_N=%.3f'%(which,j,N,float(d),float(tan(d)*N),float(tan(d)*(2*N+4)*mp.log(2))))
