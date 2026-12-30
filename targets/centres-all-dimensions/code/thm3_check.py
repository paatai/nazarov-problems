# Curated by Paata Ivanisvili
"""Theorem 3 (Steiner point and incentre, 3<=d<=7), ball arithmetic (python-flint).
(1) enclosures of E_m = max_alpha E_m(alpha) (circumradius) and E'_m (diameter), 2<=m<=7;
(2) for all q>=0: E_{d-1}(sqrt(1+q^2)-1) - (E_d-E_{d-1})(S_d m(q)-1-q) > 0,
    m(q)=3q/4+E max(|G1G2|,q)/4 = 3q/4 + q K_1(q)/(2 pi) + (q/4)(1-(2/pi) int_q^oo K_0)."""
from flint import arb, acb, ctx
ctx.prec=80
PI=arb.pi()
def J(m,x):              # int_0^x sin^{m-2}
    n=m-2
    if n==0: return x
    if n==1: return 1-x.cos()
    return (-(x.sin()**(n-1))*x.cos()+(n-1)*J(m-2,x))/n
def cm(m): return 1/J(m,PI)
def ER(m,a):             # s_e+1 for conv({-e} u cap of radius a)
    c=cm(m); return c*(a.sin()**(m-1)/(m-1)+J(m,a)+(1+a.cos())*(J(m,(PI+a)/2)-J(m,a)))
def ED(m,a):             # s_e for conv({0} u cap of radius a), a<=pi/6
    c=cm(m); return c*(a.sin()**(m-1)/(m-1)+a.cos()*(J(m,a+PI/2)-J(m,a)))
def maxenc(F,hi,n=20000):
    # lower bound: value at the best grid point; upper bound: |F'|<=1 (see text), distance to the grid <= h/2
    h=hi/n
    vals=[]
    for k in range(n+1):
        x=arb(k)*h; v=F(x); vals.append(v)
    lo=max(float(v.lower()) for v in vals)
    up=max(float(v.upper()) for v in vals)+float((h/2).upper())
    return lo,up
def m_upper(q):          # q>0 a python float; upper bound of m(q)
    q=arb(q); K1=q.bessel_k(1)
    # P(|G1G2|>q) = (2/pi) int_q^oo K_0 ; int_q^oo K0 = pi/2 - int_0^q K0, K0 integrated with the power series
    t=arb(0); term=arb(1); g=arb.const_euler(); H=arb(0); L=(q/2).log()
    # int_0^q z^{2k}(-(ln(z/2)+g)+H_k) dz /(4^k k!^2) = q^{2k+1}/(2k+1) (-(L+g)+H_k+1/(2k+1))/(4^k k!^2)
    fac=arb(1)
    for k in range(0,60):
        if k>0: H+=arb(1)/k; fac*=arb(4)*k*k
        t+=q**(2*k+1)/(2*k+1)*(-(L+g)+H+arb(1)/(2*k+1))/fac
    t+=arb(0,1e-20)
    P=1-2*t/PI
    return (3*q/4+q*K1/(2*PI)+q*(1-P)/4)
if __name__=="__main__":
    R={};D={}
    for m in range(2,8):
        R[m]=maxenc(lambda a:ER(m,a),PI/2); D[m]=maxenc(lambda a:ED(m,a),PI/6)
        print('m=%d  E_m in [%.6f, %.6f]   E\'_m in [%.6f, %.6f]'%(m,*R[m],*D[m]),flush=True)
    for d in range(3,8):
        S=2*arb(d).sqrt() if d%2 else 2*arb(d+1)/arb(d+2).sqrt()
        for nm,E in (('R',R),('D',D)):
            e=arb(E[d-1][0]); De=arb(E[d][1])-arb(E[d-1][0]); worst=1e9; h=1/1024; k=0
            while k*h<8:
                q0,q1=k*h,(k+1)*h
                val=e*((1+arb(q0)**2).sqrt()-1)-De*(S*m_upper(q1)-1-arb(q0)); worst=min(worst,float(val.lower())); k+=1
            # q>=8: m(q)<=q+1/(2 pi), sqrt(1+q^2)-1>=q-1
            tail=(e*7-De*((S-1)*8+S/(2*PI)-1)); slope=e-De*(S-1)
            print('d=%d %s: min over [0,8] >= %.6f ; tail at 8: %.3f, slope %.3f'%(d,nm,worst,float(tail.lower()),float(slope.lower())),flush=True)
