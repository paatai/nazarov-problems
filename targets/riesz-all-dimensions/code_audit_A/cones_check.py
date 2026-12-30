# Curated by Paata Ivanisvili
# Hostile audit of Theorem 4 (N041, constructor_A.md): independent numerical check.
# Written from the statement only; the program of the constructor was not used.
#
# (1) root of eta*Gamma(1/2-eta)*Gamma(k/2) = (N-1)*Gamma(1-eta)*Gamma((k+1)/2), s=k+2*eta
# (2) direct quadrature of the principal value of the own force and of the force of one other plane
#     k=1: own(s)=int_0^oo u^{-s}(|1-u|^{s-1}-(1+u)^{s-1})du, other(s)=int_R (1+y^2)^{-(s+1)/2}|y|^{s-1}dy
#     k=2: the own force is computed in polar coordinates about x (p.v. = first circle average, then radius)
# (3) weak form, k=1: <R nu,phi> by the double integral 1/2 int int K(x-y)(phi(x)-phi(y)), no principal value,
#     for phi=psi(x-p)-psi(x+p), p on the first line, so that int phi dnu=0 and R=c*x/|x| is detected.
import mpmath as mp
mp.mp.dps = 25
G = mp.gamma

def root(k, N):
    g = lambda e: e*G(mp.mpf(1)/2-e)*G(mp.mpf(k)/2)/(G(1-e)*G(mp.mpf(k+1)/2)) - (N-1)
    lo, hi = mp.mpf('1e-12'), mp.mpf(1)/2-mp.mpf('1e-12')
    for _ in range(200):
        mid = (lo+hi)/2
        if g(mid) > 0: hi = mid
        else: lo = mid
    return k+2*lo

def own_closed(k, s):
    e = (s-k)/2
    return -e*mp.pi**(mp.mpf(k+1)/2)*G(mp.mpf(1)/2-e)*G(s/2)/(G(1-e)*G(mp.mpf(k+1)/2)*G((s+1)/2))

def other_closed(k, s):
    return mp.pi**(mp.mpf(k+1)/2)*G(s/2)/(G(mp.mpf(k)/2)*G((s+1)/2))

def own_k1(s):
    f = lambda u: u**(-s)*(abs(1-u)**(s-1)-(1+u)**(s-1))
    # near u=0: substitute u=v^m to remove the singularity u^{1-s}
    m = 1/(2-s)
    near = mp.quad(lambda v: f(v**m)*m*v**(m-1), [0, (mp.mpf(1)/2)**(1/m)])
    mid = mp.quad(f, [mp.mpf(1)/2, 1]) + mp.quad(f, [1, 2])
    far = mp.quad(lambda w: f(1/w)/w**2, [0, mp.mpf(1)/2])
    return near+mid+far

def other_k1(s):
    f = lambda y: (1+y*y)**(-(s+1)/2)*y**(s-1)
    a = mp.quad(lambda v: f(v**(1/s))*(1/s)*v**(1/s-1), [0, 1])
    b = mp.quad(lambda w: f(1/w)/w**2, [0, 1])
    return 2*(a+b)

def own_k2(s):
    # x=(1,0), y=x-u(cos t, sin t): x-y=u(cos t,sin t); K_1=cos t u^{-s}; weight |y|^{s-2}, area u du dt
    al = (s-2)/2
    def A(u):
        if u <= 0.3:   # power series, no cancellation: (1-u e^{it})^al (1-u e^{-it})^al
            c = [mp.rf(-al, n)/mp.factorial(n) for n in range(40)]
            return 2*mp.pi*sum(c[n]*c[n+1]*u**(2*n+1) for n in range(39))
        h = lambda t: mp.cos(t)*(1+u*u-2*u*mp.cos(t))**al
        return 2*mp.quad(h, [0, 0.05, 0.2, 1, mp.pi])
    f = lambda u: u**(1-s)*A(u)
    m = 1/(3-s)
    near = mp.quad(lambda v: f(v**m)*m*v**(m-1), [0, (mp.mpf(3)/10)**(1/m)])
    mid = mp.quad(f, [0.3, 0.9, 1, 1.1, 2])
    far = mp.quad(lambda w: f(1/w)/w**2, [0.001, 0.01, 0.1, 0.5])
    # tail w<0.001, i.e. u>1000: A(u)=2 pi c_0 c_1 u^{2al-1}(1+O(u^-2)), f=-2 pi al u^{-2}
    tail = 2*mp.pi*(-al)*mp.mpf('0.001')
    return near+mid+far+tail

if __name__ == '__main__':
    print('(1) roots s(k,N)')
    for k, N in [(1,2),(1,3),(1,4),(2,2),(2,3),(3,2),(40,2)]:
        print(k, N, mp.nstr(root(k,N), 14))
    print('(2) k=1: own by quadrature, own closed form, other by quadrature, other closed form, sum for N=2 and 3')
    for s in [root(1,2), root(1,3), mp.mpf('1.2'), mp.mpf('1.7')]:
        o, oc, p, pc = own_k1(s), own_closed(1,s), other_k1(s), other_closed(1,s)
        print(mp.nstr(s,10), *[mp.nstr(v,14) for v in (o,oc,p,pc)], ' sums:', mp.nstr(o+p,6), mp.nstr(o+2*p,6))
    print('(2) k=2: own by quadrature, closed form, (N-1)*other closed form for N=2')
    mp.mp.dps = 15
    for s in [root(2,2), mp.mpf('2.3')]:
        print(mp.nstr(s,10), mp.nstr(own_k2(s),10), mp.nstr(own_closed(2,s),10), mp.nstr(other_closed(2,s),10))
