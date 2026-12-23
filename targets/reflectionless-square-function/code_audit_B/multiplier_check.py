# Curated by Paata Ivanisvili
# Hostile audit B: formula (3.1) of constructor_A.md, tested from the definition of alpha in 3.2 (own code, mpmath).
# (1-s') alpha^_l(xi) = int_R [a_l(t) - |S| delta_{l0}] exp(-(1-kappa/2+i xi)t) dt should equal C_1 k_l(xi).
# a_l(t) = |S^{d-2}| int_{-1}^1 (e^{2t}-2ce^t+1)^{(1-s')/2} P_l(c) (1-c^2)^{(d-3)/2} dc  (Funk-Hecke, P_l Gegenbauer with P_l(1)=1); closed form by 2F1, itself tested by quadrature.
import mpmath as mp, random
mp.mp.dps = 20
def area(d): return 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)                 # |S^{d-1}|
def a_quad(l, x, p, d):
    lam = mp.mpf(d-2)/2; P = lambda c: mp.gegenbauer(l, lam, c)/mp.gegenbauer(l, lam, 1)
    f = lambda th: (x*x-2*x*mp.cos(th)+1)**(-p/2)*P(mp.cos(th))*mp.sin(th)**(d-2)
    return area(d-1)*mp.quad(f, [0, mp.pi/8, mp.pi/3, mp.pi])
def a_l(l, x, p, d):
    if x > 1: return x**(-p)*a_l(l, 1/x, p, d)
    return area(d)*mp.rf(p/2, l)/mp.rf(mp.mpf(d)/2, l)*x**l*mp.hyp2f1(l+p/2, p/2-mp.mpf(d)/2+1, l+mp.mpf(d)/2, x*x)
def k_l(l, xi, s, ka, d):
    si = s+ka/2; i = mp.mpc(0, 1)*xi
    return mp.gamma((l+si+i)/2)*mp.gamma((l-1+ka/2-i)/2)/(mp.gamma((l+d-si-i)/2)*mp.gamma((l+d+1-ka/2+i)/2))
random.seed(7); worst = 0
for (d, l, x) in [(3, 0, .3), (3, 2, .7), (4, 1, .5), (5, 3, 1.6), (6, 2, 2.5)]:
    p = mp.mpf(random.uniform(.2, 1.7)); A, B = a_quad(l, mp.mpf(x), p, d), a_l(l, mp.mpf(x), p, d); worst = max(worst, abs(A-B)/abs(A))
print("closed form of the Funk-Hecke coefficients against quadrature: max rel. error", mp.nstr(worst, 3))
worst = 0
for trial in range(40):
    d = random.choice([3, 3, 4, 5, 7]); s = mp.mpf(random.uniform(1.02, d-1.05)); ka = mp.mpf(random.uniform(.05, min(1.95, float(d-s)-.03))); sp = s+ka; p = sp-1
    l = random.choice([0, 0, 1, 2, 3, 5]); xi = mp.mpf(random.choice([.2, .7, 1.5, 4, 9])); C1 = mp.pi**(mp.mpf(d)/2)*mp.gamma((d+1-sp)/2)/mp.gamma((sp-1)/2)
    c0 = 1-ka/2+1j*xi                                                                    # for t>0 the constant -|S| (only l=0) is integrated exactly
    gm = lambda t: (a_l(l, mp.e**t, p, d)-(area(d) if l == 0 else 0))*mp.e**(-c0*t); gp = lambda t: a_l(l, mp.e**t, p, d)*mp.e**(-c0*t)
    L, U = -60/(ka/2+(1 if l != 1 else 0)), 60/(p+1-ka/2)
    P1 = sorted(set(q for q in [L, L/2, L/4, -8, -4, -2, -1, -.3, -.05, 0] if L <= q)); P2 = sorted(set(q for q in [0, .05, .3, 1, 2, 4, 8, U/4, U/2, U] if q <= U))
    I = mp.quad(gm, P1, maxdegree=9)+mp.quad(gp, P2, maxdegree=9)-(area(d)/c0 if l == 0 else 0)
    E = C1*k_l(l, xi, s, ka, d); r = abs(I-E)/abs(E); worst = max(worst, r)
    print(f"d={d} s={float(s):.3f} kappa={float(ka):.3f} l={l} xi={float(xi)}: rel. error {mp.nstr(r, 3)}")
print("max rel. error of (3.1):", mp.nstr(worst, 3))
