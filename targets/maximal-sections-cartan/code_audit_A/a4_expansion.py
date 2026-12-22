# Curated by Paata Ivanisvili
# Fourth report, Lemma 22, one orbit at a time (m = 4): D(eps,t) = h(eps,t)-h(eps,0), h = (ab(a+b))^{-3} int int W (p-k)_+ dx dy,
# against  -(t^2+2 eta t sin eps)/(12 (a+b)^3) + 2/(2 sqrt2) * (theta^4-(2 eta eps)^4)/(24 p),  theta = t+2 eta eps.
# The integral is computed with the split (p-k)_+ = p-k + (k-p)_+ NOT used: direct integration over {k<p} in polar form.
from mpmath import mp, mpf, quad, sin, cos, sqrt
mp.dps=30
def h(eps,t,eta,p):
    u1=cos(eps)/sqrt(2)-sin(eps)/sqrt(6); u2=2*sin(eps)/sqrt(6); u3=-cos(eps)/sqrt(2)-sin(eps)/sqrt(6)
    a=u1-u2; b=u2-u3; l=sqrt(mpf(3)/2)*eta; T=t+2*l*u2; R=sqrt(p+l*l)
    # x=(1+c)r/2, y=(1-c)r/2, dx dy = r/2 dr dc ; k<p iff |T+l c r|<R r iff r>T/(R-lc) (T>0) resp r>-T/(R+lc) (T<0)
    def inner(c):
        r0=max(T/(R-l*c),-T/(R+l*c),mpf(0))
        r1=min(2*a/(1+c) if c>-1 else mpf(10), 2*b/(1-c) if c<1 else mpf(10))
        if r1<=r0: return mpf(0)
        def f(r):
            x=(1+c)*r/2; y=(1-c)*r/2
            W=x*y*(a-x)*(a+y)*(b+x)*(b-y)
            return W*(p-((T+l*c*r)**2-l*l*r*r)/(r*r))*r/2
        return quad(f,[r0,r1])         # polynomial plus r^{-..}: Gauss-type rule of mpmath, 30 digits
    c0=(a-b)/(a+b)
    return quad(inner,[-1,c0,1])/(a*b*(a+b))**3
for eta,p in ((mpf('0.2'),mpf('0.35')),(mpf('-0.31'),mpf('0.2')),(mpf('0.05'),mpf('0.05'))):
    for tau in (mpf('0.7'),mpf('-1.1')):
        row=[]
        for eps in (mpf('0.02'),mpf('0.01'),mpf('0.005')):
            t=tau*eps; D=h(eps,t,eta,p)-h(eps,mpf(0),eta,p)
            quadr=-(t*t+2*eta*t*sin(eps))/(12*(2*sqrt(mpf(2))*cos(eps)**3))
            pred=2/(2*sqrt(mpf(2)))*((tau+2*eta)**4-(2*eta)**4)/(24*p)
            row.append((D-quadr)/eps**4/pred)
        print('eta',eta,'p',p,'tau',tau,'| (D - quadratic part)/(predicted eps^4 term):',[mp.nstr(v,8) for v in row],'| extrapolated',mp.nstr(2*row[2]-row[1],8),flush=True)
