"""Hostile audit A of constructor_A2.md: Lemma 8.2 and the constants of Section 8, computed independently.

x = (y,t), |x| = 1, z = sqrt(D)|t|, d = n-1, D = n-2, r = |y|/sqrt(d+2), K = {|y|<=sqrt(d+2), |t|<=sqrt 3}.
The sphere |y'| = rho meets B(y,|y|) in the cap {xi_1 >= rho/(2|y|)}, so with sigma = tau/rho
   A_r h(x) = d |y|^{-d} (2 sqrt3 r)^{-1} int_0^{2|y|} rho P(xi_1 >= rho/(2|y|)) int 1_{|x'|>R_*} (1+sigma^2)^{-D/2} dsigma drho .
Also: a Monte Carlo test of the three facts (i)-(iii) in low dimension, and all numerical constants of 8.2-8.4 with interval arithmetic.
"""
import numpy as np
from scipy.special import betainc, betaln
from mpmath import iv, mp

def cap(s, d):                       # P(xi_1 >= s), xi uniform on S^{d-1}, 0 <= s <= 1
    return 0.5*betainc((d-1)/2, 0.5, np.clip(1 - s*s, 0, 1))

def I(sig, D):                       # int_0^sig (1+u^2)^{-D/2} du   (odd in sig)
    c = 0.5*np.exp(betaln(0.5, (D-1)/2))
    return np.sign(sig)*c*betainc(0.5, (D-1)/2, sig*sig/(1+sig*sig))

def Arh(n, z, cut=True, cfac=1.0, m=20001):
    d, D = n-1, n-2
    t = z/np.sqrt(D); y = np.sqrt(1 - t*t); r = cfac*y/np.sqrt(d+2); w = np.sqrt(3)*r
    assert cfac == 1.0               # the cap formula is for a ball touching the origin
    Rs = 1/(10*np.sqrt(d))
    top = min(2*y, 60/np.sqrt(d))
    rho = np.linspace(0, top, m)[1:]
    a, b = (t - w)/rho, (t + w)/rho
    Phi = I(b, D) - I(a, D)
    if cut:
        q = np.where(rho < Rs, np.sqrt(np.maximum(Rs**2 - rho**2, 0))/rho, 0.0)
        Phi = Phi - np.maximum(I(np.minimum(b, q), D) - I(np.maximum(a, -q), D), 0)*(rho < Rs)
    val = np.trapezoid(rho*cap(rho/(2*y), d)*Phi, rho)
    return d/(2*w)*np.exp(-d*np.log(y))*val

def interval_constants(n):
    iv.dps = 30
    n = iv.mpf(n); d, D = n-1, n-2
    z1, z2 = iv.mpf('1.1'), iv.mpf('1.5')
    y2min = 1 - z2**2/D
    ok = {}
    b = iv.sqrt(3)*iv.sqrt(y2min)*iv.sqrt(D/(d+2)) - z2
    e1 = iv.exp(-D*b**2/200)
    E = 1 - iv.mpf(6)/100 - 1/(200*y2min)
    gain = (1-e1)*E*iv.sqrt(2*iv.pi*(d+2)/(12*D))*iv.exp(z1**2/2)
    ok['b*sqrt(D) (claimed >= 0.23)'] = b
    ok['bracket (claimed >= 0.99)'] = 1 - e1
    ok['(8.2) (claimed >= 0.93)'] = E
    ok['A_r h (claimed >= 1.2)'] = gain
    s = 2/iv.sqrt(2*iv.pi)*iv.mpf('0.4')*iv.exp(D/2*iv.log(1 - z2**2/D))
    ok['sigma(I) (claimed >= 0.1)'] = s
    L = 2*n
    k = (1 - 1/L**2)*iv.exp(-n*iv.log(1 + 1/L))
    ok['(1-L^-2)(1+1/L)^-n (claimed >= 0.6)'] = k
    Q = 20*n*iv.sqrt(d)
    delta = iv.log(iv.mpf('1.012'))/iv.log(Q)
    ok['(n-1) delta (claimed > 2)'] = (n-1)*delta
    ok['n/beta - (n-1)/(n-3) (claimed > 0)'] = n/(n-2-delta) - (n-1)/(n-3)
    return ok

def mc_facts(d, N=100000, seed=0):
    rng = np.random.default_rng(seed)
    g = rng.normal(size=(N, d)); g /= np.linalg.norm(g, axis=1)[:, None]
    u = rng.random(N)**(1/d)
    y = np.zeros(d); y[0] = 1
    rr = np.linalg.norm(y + g*u[:, None], axis=1)
    return (rr**(2.0-d)).mean(), (rr**(4.0-d)).mean(), 6/(d+2)

if __name__ == "__main__":
    for d in (3, 4, 5):
        a, b, c = mc_facts(d)
        print(f"facts (i),(ii), d={d}: E|y'|^(2-d) = {a:.4f} (claim 1),  E|y'|^(4-d) = {b:.4f} (claim {c:.4f})")
    print("A_r h(x) with cut-off (first number) and without (second number)")
    for n in (11, 51, 1001, 20000, 200000):
        print(f"  n={n:7d} ", "  ".join(f"z={z}: {Arh(n,z):.4f} {Arh(n,z,False):.4f}" for z in (0.0, 0.8, 1.1, 1.3, 1.5)))
    print("   limit    ", "  ".join(f"z={z}: {np.sqrt(np.pi/6)*np.exp(z*z/2):.4f}" for z in (0.0, 0.8, 1.1, 1.3, 1.5)))
    for n in (20000, 10**6):
        print("interval evaluation of the constants, n =", n)
        for k, v in interval_constants(n).items():
            print("    %-42s [%s, %s]" % (k, mp.nstr(mp.mpf(v.a), 8), mp.nstr(mp.mpf(v.b), 8)))
