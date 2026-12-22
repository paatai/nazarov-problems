# Tests for paper audit 2 of version 4 (evidence only; no proof depends on them).
# A. Remark 12.1(b): minimal norm of v+w and the bound (12.1).
# B. Remark 12.1(c): sets E with chi_E supported (in frequency) on {0} and long blocks: P_{j+1} = P_j + P_j(1-P_j) cos(2 pi M_j x).
# C. Theorem I, Step 2: head distances produced by random admissible intervals satisfy k_j <= eta' k_{j+1} and (11.6) with r = R(eta).
# D. The example floor((3/2)^j) and R(5/7), in rational arithmetic.
import numpy as np
from fractions import Fraction as Fr
from math import floor, ceil
import scipy.linalg as sl
rng = np.random.default_rng(4242)

def psi_coeffs(nu, m, Y, n):
    """Taylor coefficients of Omega/Omega(0) for a union of m arcs of total length nu, rho = exp(-Y)."""
    l = rng.dirichlet(np.ones(m))*nu; g = rng.dirichlet(np.ones(m))*(1-nu)
    a = np.cumsum(np.concatenate(([0.0], (l+g)[:-1]))); q = np.arange(1, n+1)
    chi = sum((np.exp(-2j*np.pi*q*s)-np.exp(-2j*np.pi*q*(s+b)))/(2j*np.pi*q) for s, b in zip(a, l))
    d = 2*Y*q*chi; u = np.zeros(n+1, complex); u[0] = 1
    for k in range(1, n+1): u[k] = np.dot(d[:k], u[k-1::-1])/k
    return u

print("A. block step (12.1): random psi, v, kappa, A, s")
worst = 0.0; cnt = 0; one = 0.0
for _ in range(600):
    kap = int(rng.integers(0, 9)); A = kap+int(rng.integers(0, 12)); s = int(rng.integers(1, 7)); n = A+s
    psi = psi_coeffs(rng.uniform(.3, .97), int(rng.integers(1, 4)), rng.uniform(.5, 6), n+2)
    v = (rng.standard_normal(kap+1)+1j*rng.standard_normal(kap+1))*rng.choice([.1, 1, 4]); v[0] = 1
    c = lambda k: psi[k] if k >= 0 else 0
    # rows j = 1..s, columns = frequencies m
    Lv = np.array([[c(A+j-m) for m in range(0, kap+1)] for j in range(1, s+1)])
    Lw = np.array([[c(A+j-m) for m in range(kap+1, n+1)] for j in range(1, s+1)])
    w = np.linalg.lstsq(Lw, -Lv@v, rcond=None)[0]
    assert np.allclose(Lw@w, -Lv@v, atol=1e-7*(1+np.abs(Lv@v).max()))
    lhs = np.sqrt((np.abs(v)**2).sum()+(np.abs(w)**2).sum())/np.linalg.norm(v)
    # Gamma_y(A+s)^2 = |y^T Lall|^2, Gamma_y(A+s-kappa-1)^2 = |y^T Lw|^2
    G1 = (np.hstack([Lv, Lw])@np.hstack([Lv, Lw]).conj().T); G2 = Lw@Lw.conj().T
    sup = np.sqrt(sl.eigh(G1, G2, eigvals_only=True)[-1])
    worst = max(worst, lhs/sup); cnt += 1
    if s == 1:
        g = np.sqrt(np.cumsum(np.abs(psi)**2)); one = max(one, abs(sup-g[A+1]/g[A-kap]))
print(f"   {cnt} cases, largest quotient left/right side of (12.1): {worst:.6f} (must be <= 1); s = 1: difference to Gamma quotient {one:.1e}")

print("B. P_0 = p, P_{j+1} = P_j + P_j(1-P_j)cos(2 pi M_j x), M_j > 2 deg P_j, blocks [M_j-2d_j, M_j+2d_j]")
for p in (0.05, 0.3):
    G = 2**22; x = (np.arange(G)+0.5)/G; P = np.full(G, p); d = 0; row = []; blocks = []
    for j in range(8):
        M = max(5, 4*(4*d+1)) if j else 5
        if 2*(M+2*d) >= G//4: break
        blocks.append((M-2*d, M+2*d)); P = P+P*(1-P)*np.cos(2*np.pi*M*x); d = M+2*d
        F = np.abs(np.fft.fft(P))/G; idx = np.minimum(np.arange(G), G-np.arange(G)); inside = np.zeros(G, bool); inside[0] = True
        for lo, hi in blocks: inside |= (idx >= lo) & (idx <= hi)
        row.append((d, float((P**2*(1-P)**2).mean()), float(F[~inside].max()), float(P.mean()), float(P.min()), float(P.max())))
    print(f"   p = {p}: blocks {blocks}")
    for t in row: print("     degree %8d  mean of P^2(1-P)^2 %.5f  largest coefficient outside {0} and the blocks %.1e  mean %.6f  range [%.3f, %.3f]" % t)

print("C. Theorem I, Step 2, exact arithmetic")
def R(eta):
    r = 1
    while eta**r >= 1-eta: r += 1
    return r
bad = tot = 0; maxheads = 0
for _ in range(400):
    eta = Fr(int(rng.integers(2, 10)), 10); r = R(eta); M = r+3; ak = Fr(int(rng.integers(1, 6))); a = M*ak
    c = Fr(1, 4*M)*Fr(99, 100); om = Fr(1, 4)/a*(1+Fr(int(rng.integers(0, 1000)), 1000)); lam = Fr(int(rng.integers(-30, 31)), 10)
    # eta' halfway as in the text
    e2 = eta
    step = (1-eta)/2
    while True:
        cand = eta+step
        if cand**r < 1-cand: e2 = cand; break
        step /= 2
    Lk = (1-eta)*abs(lam)/(e2-eta)+Fr(int(rng.integers(1, 50)), 10); Lam = Lk+abs(lam)
    t = Lk*Fr(int(rng.integers(50, 150)), 100); heads = []
    for i in range(14):
        ell = c/ak*Fr(int(rng.integers(0, 1001)), 1000)
        lo, hi = ceil((t+lam)/om), floor((t+ell+lam)/om)
        pts = [m for m in range(lo, hi+1) if m*om > Lam]
        assert hi-lo <= 0
        heads += pts
        t = (t+ell)/eta*(1+Fr(int(rng.integers(0, 30)), 100)*int(rng.integers(0, 2)))
    heads = sorted(set(heads)); maxheads = max(maxheads, len(heads))
    ok = all(heads[j] <= e2*heads[j+1] for j in range(len(heads)-1)) and all(heads[i]-heads[i-1] > heads[i-r] for i in range(r, len(heads)))
    bad += (not ok); tot += 1
print(f"   {tot} random configurations, violations: {bad}, largest number of head terms: {maxheads}")

print("D. floor((3/2)^j)")
k = [floor(Fr(3, 2)**j) for j in range(1, 400)]
print("   max of k_j/k_{j+1}, j < 399:", max(Fr(k[j], k[j+1]) for j in range(398)), " R(5/7) =", R(Fr(5, 7)), " R(1/2), R(2/3) =", R(Fr(1, 2)), R(Fr(2, 3)))
print("   separation with r = 4:", all(k[i]-k[i-1] > k[i-4] for i in range(4, 399)), "; with r = 3:", all(k[i]-k[i-1] > k[i-3] for i in range(3, 399)))
