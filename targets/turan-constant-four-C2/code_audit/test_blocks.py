# Curated by Paata Ivanisvili
# Hostile audit, addition: is C_0 needed in Theorem H?  (1) exact single-scale value for n=2 against C_0 (quadrature control for checkH2.py);
# (2) C_k = max_theta int_0^infty k^+(s e^{i theta}) ds/s, k(z)=log|z|-int_0^1 log|t-z|dt; (3) adversarial average of D_X(p)/m over X in [1e-6,1] (E=I), 400 bits.
import numpy as np, random, math, sys
from scipy.integrate import quad
from multiprocessing import Pool
def D2(S, z):
    f = lambda t: np.log(abs(np.sin(S * (t - z) / 2)))
    return np.log(abs(np.sin(S * z / 2))) - (quad(f, 0, z, limit=200)[0] + quad(f, z, 1, limit=200)[0])
C0 = 1.2784645427610738
if __name__ == "__main__":
    for S in (.1, .65, 1., 2., 4., 6.28, 10.): print("n=2, S=%.2f: max over real z of D_1 = %.5f (C_0=%.5f)" % (S, max(D2(S, z) for z in np.linspace(.05, .98, 187)), C0))
    k = lambda z: math.log(abs(z)) - (lambda F: (F(1 - z) - F(-z)).real)(lambda w: w * np.log(w) - w if w != 0 else 0)
    I = [quad(lambda u: max(k(np.exp(u + 1j * th)), 0.), -3, 12, limit=400)[0] for th in np.linspace(1e-6, np.pi, 13)]
    print("C_k (theta from 0 to pi):", np.round(I, 3))
from test_DX_adversarial import Dvals
def job(seed):
    rng = random.Random(1000 + seed); m = rng.randint(1, 3); Xs = [10 ** (-6 + 6 * i / 15) for i in range(16)]
    f = lambda L, T: sum(Dvals(L, T, Xs, 30)) / len(Xs)
    # spreads and zeros at many scales: frequencies log-uniform up to 10^7, zeros log-uniform in [1e-6,1]
    L = [0.] + [10 ** rng.uniform(0, 7) for _ in range(m)]; T = [10 ** (-6 * rng.random()) for _ in range(m)]; cur = f(L, T)
    for i in range(90):
        s = rng.choice([.01, .1, .5, 2.]); L2 = [l * math.exp(s * rng.gauss(0, 1)) for l in L]; T2 = [t * math.exp(s * rng.gauss(0, 1)) for t in T]
        if m > 1 and min(abs(p - q) for i1, p in enumerate(L2) for q in L2[:i1]) < 1e-6 * max(L2): continue
        v = f(L2, T2)
        if v > cur: cur, L, T = v, L2, T2
    return sum(Dvals(L, T, Xs, 400)) / len(Xs), m, max(L) / m, T
if __name__ == "__main__":
    with Pool(8) as P: R = sorted(P.map(job, range(int(sys.argv[1]))), key=lambda r: -r[0])
    print("average over 16 scales in [1e-6,1], largest D/m (log 2 = 0.6931, C_0 = 1.2785), %d runs:" % len(R))
    for r in R[:5]: print("   value %.4f  m=%d  S/m=%.3g  zeros" % r[:3], ["%.2g" % t for t in r[3]])
