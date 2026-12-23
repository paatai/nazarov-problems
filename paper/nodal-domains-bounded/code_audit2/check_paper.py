# Curated by Paata Ivanisvili
# Independent numerical and algebraic checks for the second paper audit of
# "On the boundedness of nodal domains of planar Gaussian fields".
# Evidence only; the proofs were checked by hand (see AUDIT_paper_2.md).
import numpy as np
from fractions import Fraction as Fr
from scipy import integrate, special, stats

ok = True
def report(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("OK   " if cond else "FAIL ") + name + ("   " + info if info else ""))

# 1. Lemma A.2: norm of T on the circle |omega|=tau.  T is a convolution, its
#    symbol is sum_{|k|<=n} <J_{m-k}(tau|z|)^2>, the average over |z|<ell.
def mean_J2(j, A):          # average of J_j(tau|z|)^2 over the disc, A=tau*ell
    r = np.linspace(0, A, max(4000, int(40*A)))
    return np.trapezoid(special.jv(j, r)**2*r, r)*2/A**2
worst = 0
for n in (1, 3, 10, 30):
    for A in (n, 3*n, 10*n, 40*n):
        c = np.array([mean_J2(j, A) for j in range(0, 2*n+1)])
        full = lambda j: c[abs(j)] if abs(j) <= 2*n else mean_J2(abs(j), A)
        norm = max(sum(full(m-k) for k in range(-n, n+1)) for m in range(0, n+1))
        worst = max(worst, norm*A/n)
report("Lemma A.2: ||T|| <= C n/(tau ell)", worst < 6, "largest value of ||T|| tau ell/n = %.3f" % worst)

# 2. Theorem 7 for two coordinates.  K0 with entries r>=0, K with correlation -s.
bad = 0
for s in np.linspace(0.05, 0.9, 12):
    for r in (0.0, 0.2, 0.5):
        K, K0 = np.array([[1, -s], [-s, 1]]), np.array([[1, r], [r, 1]])
        ev = np.linalg.eigvals(np.linalg.solve(K0, K)).real
        chi = ev.max()/ev.min()
        for t in (-1.0, 0.0, 0.7, 1.5):
            both = stats.multivariate_normal([0, 0], K).cdf([-t, -t])
            one = stats.norm.cdf(-t)
            bad += both < one**(2*chi)*(1-1e-6) - 1e-12
report("Theorem 7: two quadrant events, 144 cases", bad == 0)

# 3. Remark 6.2: the signs J_0(1)>0>J_0(3).
report("Remark 6.2: J_0(1)>0>J_0(3)", special.j0(1) > 0 > special.j0(3))

# 4. Corollary 5 (iii): Fourier transform of (b-|x|^2)exp(-|x|^2/2), and the bounds for g*g.
def ft(w, b):
    f = lambda R: (b-R*R)*np.exp(-R*R/2)*special.j0(w*R)*R
    return integrate.quad(f, 0, 40, limit=400)[0]*2*np.pi/(2*np.pi)**2
err = max(abs(ft(w, b) - (b-2+w*w)*np.exp(-w*w/2)/(2*np.pi)) for w in (0, .5, 1, 2, 3) for b in (2, 2.5, 4))
report("Corollary 5(iii): Fourier transform", err < 1e-9, "max error %.1e" % err)
u = np.linspace(0, 200, 200001)
report("Corollary 5(iii): max(1,r^2/8) >= (1+r^2)/9 and 1+(r/2-1)^2 >= r^2/8",
       np.all(np.maximum(1, u*u/8) - (1+u*u)/9 >= -1e-12) and np.all(1+(u/2-1)**2 - u*u/8 >= -1e-9))

# 5. Constants in Section 8 (exponents of the constants as rational functions of chi).
for chi in (Fr(1), Fr(3, 2), Fr(7)):
    c1 = -(16 + 1)*chi                                     # log2 a_1: four events >= 1/16, one = 1/2
    report("Lemma 8.1: log2 a1 = -17 chi, chi=%s" % chi, c1 == -17*chi)
    f43 = min(5*chi*c1, chi*(c1-6))                        # log2 of the two lower bounds for f_s(4/3)
    report("Lemma 8.3: a1^(5 chi) is the smaller bound, exponent 340 chi^2", f43 == 5*chi*c1 and 68*chi*f43 == 340*chi**2*c1)

# 6. Appendix A: the two cases of the final recursion.
rng = np.random.default_rng(1)
bad = 0
for _ in range(200000):
    C6 = 1+rng.exponential(5); d = rng.uniform(1e-4, 1/16); e = d/(2*C6)
    V = rng.exponential(1); L = rng.exponential(1); Phi = L+e*V
    first = (1-d)*L + e*(C6*L+V/4)
    bad += first > (1-d/2)*Phi*(1+1e-12)
    L2 = rng.uniform(0, 1)*V/(4*C6)
    second = L2 + e*(C6*L2+V/4)
    bad += second > (1-d/2)*(L2+e*V)*(1+1e-12)
report("Appendix A: Phi_{Kr} <= (1-delta/2) Phi_r in both cases", bad == 0)

# 7. Appendix A, Lemma A.8: parameters with p, L.
for p in (2, 10, 100):
    eps = 1/(1e4*p)
    report("Lemma A.8, p=%d: angles and sizes" % p,
           np.pi/(4*p)-2*eps >= np.pi/(5*p) and 3*np.pi/(8*p) < np.pi/(2*p)
           and np.pi/p-4*eps >= np.pi/(2*p) and 12*p*eps < 1/200
           and (1-3*eps)-1/50 >= .5 and 300*p-1 >= 60*p)

# 8. Section 4: P_n(cos t) = sum a_k cos(kt) with a_k >= 0, sum a_k = 1.
okk = True
for n in (1, 5, 20, 60):
    c = np.array([special.binom(2*k, k)/4.0**k for k in range(n+1)])
    a = c*c[::-1]                                            # coefficient of exp(i(n-2k)t)
    t = np.linspace(0, np.pi, 50)
    val = sum(a[k]*np.cos((n-2*k)*t) for k in range(n+1))
    okk &= np.allclose(val, special.eval_legendre(n, np.cos(t))) and abs(a.sum()-1) < 1e-12 and np.all(a >= 0)
report("Section 4: positive cosine expansion of P_n", okk)
print("ALL OK" if ok else "SOME CHECK FAILED")
