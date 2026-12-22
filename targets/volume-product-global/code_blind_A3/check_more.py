"""Curated by Paata Ivanisvili
Further bodies for Theorem 4 (evidence only): l_r-sums with r from 1 to 8, random unconditional meridians; O(p) x O(q) symmetry, n = p+q.  Formulas as in check_ratio.py.
D(M) and delta(K,M) are invariant under diag(I_p, tau I_q).  The quadrature is reliable only near the position (P) (r_2 = 0): in a first run without normalization very flat positions
gave wrong values for n = 200 (n^2 D/delta up to 3*10^4 for a double cone; the same body in other positions gives 7.50).  So every body is first put into the position (P), and
is computed a second time after the additional map tau -> 1.3 tau; a value counts only if the two results for D and delta agree within 2 %."""
import numpy as np
from scipy.optimize import brentq
from check_ratio import run, gl, lse
rng = np.random.default_rng(3)
def lsum(r, c): return (lambda x: -np.log(np.sin(x)**r+(np.cos(x)/c)**r)/r), (lambda x: -(np.sin(x)**(r-1)*np.cos(x)-np.cos(x)**(r-1)*np.sin(x)/c**r)/(np.sin(x)**r+(np.cos(x)/c)**r))
def mix(cs, al):                                   # gauge = l_4 combination of l_{r_i}-sums with sizes c_i (convex, unconditional)
    fs = [lsum(r, c) for r, c in cs]
    def lr(x): return -0.25*np.log(sum(a*np.exp(-4*f[0](x)) for a, f in zip(al, fs)))
    def dl(x): w = [a*np.exp(-4*f[0](x)) for a, f in zip(al, fs)]; return sum(wi*f[1](x) for wi, f in zip(w, fs))/sum(w)
    return lr, dl
def scaled(f, df, tau):
    ang = lambda x: np.arctan2(np.sin(x), np.cos(x)/tau); N = lambda x: np.sin(x)**2+(np.cos(x)/tau)**2
    return (lambda x: f(ang(x))-0.5*np.log(N(x))), (lambda x: df(ang(x))/(tau*N(x))-np.sin(x)*np.cos(x)*(1-1/tau**2)/N(x))
def balanced(p, q, f, df):
    n = p+q; th, w = gl([0, np.pi/2], 4000); lm = (p-1)*np.log(np.sin(th))+(q-1)*np.log(np.cos(th))+np.log(w)
    def b(x): z = lm+(n-1)*scaled(f, df, np.exp(x))[0](th); z -= lse(z); return np.exp(z)@np.cos(th)**2-q/n
    return np.exp(brentq(b, -8, 8, xtol=1e-12))
def main():
    for n in (12, 20, 50, 100, 200):
        best = (0, None); good = bad = 0; tab = {}
        for q in (1, 2, n//2):
            rows = [(f"l_{r}-sum", lsum(r, 1.0)) for r in (1.0, 1.1, 1.2, 1.5, 2.5, 4.0, 8.0)]
            for t in range(8 if n < 100 else 4):
                m = rng.integers(2, 4); cs = [(rng.uniform(1.0, 6.0), np.exp(rng.normal()*0.7)) for _ in range(m)]; rows.append(("random mix", mix(cs, rng.dirichlet(np.ones(m)))))
            for nm, (f, df) in rows:
                tau = balanced(n-q, q, f, df); A = run(n-q, q, *scaled(f, df, tau)); B = run(n-q, q, *scaled(f, df, 1.3*tau)); ok = abs(A[0]/B[0]-1) < .02 and abs(A[1]/B[1]-1) < .02
                good += ok; bad += not ok; v = n*n*A[0]/A[1]
                if ok and v > best[0]: best = (v, f"q={q} {nm}")
                if nm in ("l_1.0-sum", "l_1.2-sum"): tab[(q, nm)] = f"{v:.2f}" if ok else "-"
        print(f"n={n:3d}: {good} bodies pass the invariance test, {bad} do not; largest n^2 D(M)/delta = {best[0]:.2f} ({best[1]}); l_1-sum, q=1, 2, n/2: {', '.join(tab[(q, 'l_1.0-sum')] for q in (1, 2, n//2))}; near the ball, degree 4: {6*n*n/((n+3)*(n+4)):.2f}", flush=True)
def limit():                                        # l_1-sum with q = n/2; formal limits: n^2 D(M) -> 9/2, delta -> (log 2)/2, quotient -> 9/log 2
    for n in (200, 400, 800):
        D, d, _ = run(n//2, n//2, *lsum(1.0, 1.0)); print(f"l_1-sum, q=n/2, n={n:3d}: n^2 D(M) = {n*n*D:.4f} (limit 4.5), delta = {d:.4f} (limit {np.log(2)/2:.4f}), n^2 D/delta = {n*n*D/d:.3f} (limit {9/np.log(2):.3f})", flush=True)
if __name__ == "__main__": main(); limit()
