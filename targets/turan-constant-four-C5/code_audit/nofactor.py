# Curated by Paata Ivanisvili
# Hostile audit of n129_C5: is the factor n in (5.1) needed?  D_E(p;x*) = log|p(x*)|-int log|p| dw_E is maximised over ALL p in H_Lambda
# (not only over p with m zeros in E) by hill climbing; E = P^{-1}([-1,1]) (equilibrium measure = pull back of the arcsine law), I = [0,1], S = .44 m.
# Prediction (maximiser has m zeros in E): D_E(p;x*) <= m log(1/cap E)+log C, no factor n; for polynomials D_E(p;x*) = m g_E(x*) at most.
import sys
sys.path.insert(0, '/tmp/pylib')
import random, math
import numpy as np
from capa5 import rand_E
def quad(P, M):
    """equilibrium measure of P^{-1}([-1,1]) with M nodes for every branch"""
    out = []
    for k in range(M):
        w = np.roots((P-math.cos((2*k+1)*math.pi/(2*M))).coeffs); out += list(np.real(w))
    return np.array(out)
rnd = random.Random(int(sys.argv[1])); rng = np.random.default_rng(int(sys.argv[1])); runs = int(sys.argv[2])
worst = -9; out = {}
for t in range(runs):
    m = rnd.randint(1, 6); n = m+1; S = .44*m
    l = np.sort(rng.random(n)) if rnd.random() < .6 else np.linspace(0, 1, n); l = S*(l-l[0])/(l[-1]-l[0])
    if n > 2 and np.min(np.diff(l)) < .02*S: continue
    pts, cap, P, d = rand_E(rnd); pts = np.array(pts); x0 = rnd.choice([0.0, 1.0, rnd.random()])
    g = np.linspace(0, 1, 400); A = np.exp(1j*np.outer(g, l)); Q, R = np.linalg.qr(A); Ri = np.linalg.inv(R)
    if np.linalg.cond(R) > 1e11: continue
    E = np.exp(1j*np.outer(pts, l)) @ Ri; X = np.exp(1j*x0*l) @ Ri
    fine = quad(P, 6000//d+1); fineE = np.exp(1j*np.outer(fine, l)) @ Ri
    f = lambda c: math.log(abs(X @ c))-np.mean(np.log(np.abs(E @ c)+1e-300))
    best = -9
    for r in range(4):
        c = rng.normal(size=n)+1j*rng.normal(size=n); v = f(c); sig = .5; fail = 0
        for _ in range(2500):
            c2 = c+sig*(rng.normal(size=n)+1j*rng.normal(size=n))*np.linalg.norm(c)/math.sqrt(n); w = f(c2)
            if w > v: c, v = c2/np.linalg.norm(c2), w; fail = 0; sig = min(1, sig*1.3)
            else:
                fail += 1
                if fail > 20: sig = max(1e-6, sig*.6); fail = 0
        cf = c; vals = np.log(np.abs(fineE @ cf)+1e-300); best = max(best, math.log(abs(X @ cf))-np.mean(vals))   # value with the fine quadrature
    q = best-m*math.log(1/cap)
    if q > out.get(m, (-9,))[0]: out[m] = (q, round(x0, 3), d, round(cap, 4))
for m in sorted(out): print('m=%d: largest D_E(p;x*)-m log(1/cap E) over all p found: %.4f  (x*, components, cap) = %s;  log n = %.3f' % (m, out[m][0], out[m][1:], math.log(m+1)))
