# Curated by Paata Ivanisvili
# Fifth report, Lemma 29, one orbit at a time (m = 8): the density of t = <u_eps,g x>, h(eps,t) = (ab(a+b))^-7 int int W^3 (p-k)_+^3 dx dy, computed directly,
# minus the polynomial part (int int W^3 (p-k)^3, exact inner integrals), against 2/(2^(7/2)) theta^8/(1120 p), theta = t+2 eta eps.   Also (3.4) for several ell.
from mpmath import mp, mpf, quad, sin, cos, sqrt
mp.dps=40
def part(eps,t,eta,p):
    # int int W^3 (k-p)_+^3, polar form x=(1+c)r/2, y=(1-c)r/2, k-p = ((T+l c r)^2-(p+l^2) r^2)/r^2 >0 iff r < r0(c)
    u1=cos(eps)/sqrt(2)-sin(eps)/sqrt(6); u2=2*sin(eps)/sqrt(6); u3=-cos(eps)/sqrt(2)-sin(eps)/sqrt(6)
    a=u1-u2; b=u2-u3; l=sqrt(mpf(3)/2)*eta; T=t+2*l*u2; R=sqrt(p+l*l)
    def inner(c):
        r0=max(T/(R-l*c),-T/(R+l*c),mpf(0)); assert r0*(1+c)/2<a and r0*(1-c)/2<b
        f=lambda r: ((1+c)*(1-c)/4*(a-(1+c)*r/2)*(a+(1-c)*r/2)*(b+(1+c)*r/2)*(b-(1-c)*r/2)*((T+l*c*r)**2-R*R*r*r))**3*r/2      # W^3 (k-p)^3 = ((xy/r^2)(...)((..)^2-R^2r^2))^3
        return quad(f,[0,r0]) if r0>0 else mpf(0)
    return quad(inner,[-1,0,1])/(a*b*(a+b))**7
for eta,p in ((mpf('0.2'),mpf('0.35')),(mpf('-0.31'),mpf('0.2')),(mpf('0.05'),mpf('0.05'))):
    for tau in (mpf('0.7'),mpf('-1.1')):
        row=[part(e,tau*e,eta,p)/e**8/(2/mpf(2)**mpf('3.5')*(tau+2*eta)**8/(1120*p)) for e in (mpf('0.02'),mpf('0.01'),mpf('0.005'))]
        print('eta',eta,'p',p,'tau',tau,'| (part (k-p)_+^3)/(predicted eps^8 term):',[mp.nstr(q,8) for q in row],flush=True)
