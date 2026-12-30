# Curated by Paata Ivanisvili
# Test of the Claim in Theorem G for A = M_n (Hermitian part), psi = tr(rho .), f(t) = 1-(1-t^2)^{1/2}:
#  U(y) = sup{ tr(Y a) - psi(f(a)) : ||a|| <= 1 } = sup{ tr(Y a) + tr(rho s) : a^2 + s^2 <= 1 } - 1
# Steps 2, 3, 4, 5 of the proof are tested separately at the maximiser a.
import sys, warnings
import numpy as np, cvxpy as cp
warnings.filterwarnings('ignore')
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
H = lambda x: (x + x.conj().T) / 2
def fun(a, g):
    w, v = np.linalg.eigh(a); return (v * g(np.clip(w, -1, 1))) @ v.conj().T
f = lambda t: 1 - np.sqrt(np.maximum(1 - t * t, 0))
def solveU(Y, rho):
    n = len(Y); a = cp.Variable((n, n), hermitian=True); s = cp.Variable((n, n), hermitian=True); I = np.eye(n); O = np.zeros((n, n))
    M = cp.bmat([[I, a, s], [a, I, O], [s, O, I]])
    p = cp.Problem(cp.Maximize(cp.real(cp.trace(Y @ a)) + cp.real(cp.trace(rho @ s))), [M >> 0])
    p.solve(solver=cp.CLARABEL, tol_gap_abs=1e-11, tol_gap_rel=1e-11, tol_feas=1e-11)
    a0 = H(a.value); nr = np.linalg.norm(a0, 2)
    if nr > 1: a0 = a0 / nr
    # evaluate the original functional at a0 (lower bound) and compare with the SDP value
    val = np.trace(Y @ a0).real - np.trace(rho @ fun(a0, f)).real
    return p.value - 1, val, a0
worst = 9; bad = 0
for trial in range(24):
    n = int(rng.choice([2, 3])); cplx = rng.random() < .5
    G = rng.normal(size=(n, n)) + (1j * rng.normal(size=(n, n)) if cplx else 0)
    q, _ = np.linalg.qr(G); ev = np.exp(-rng.choice([0, 1, 3, 6]) * np.arange(n) * rng.random(n)); ev /= ev.sum()
    rho = H((q * ev) @ q.conj().T); rr = H((q * np.sqrt(ev)) @ q.conj().T)
    # real-orthonormal system H_j in M_n with Re tr(x y^*): y_j(b) = Re tr(b rho^{1/2} H_j^*), so (G1) holds with K = 1 <= 2 = 2C_0, C_0 = 1
    J = int(rng.integers(2, n * n + 1)); R = rng.normal(size=(2 * n * n if cplx else n * n, J)); Q, _ = np.linalg.qr(R)
    Ys = []
    for j in range(J):
        h = (Q[:n * n, j] + 1j * Q[n * n:, j]).reshape(n, n) if cplx else Q[:, j].reshape(n, n)
        Ys.append(H(rr @ h.conj().T))
    s = rng.normal(size=J); s /= np.linalg.norm(s); Y = sum(si * yi for si, yi in zip(s, Ys))
    j = int(rng.integers(J)); Yj = Ys[j]; nj = np.abs(np.linalg.eigvalsh(Yj)).sum()
    c = min(1., nj); C0 = 1.; K = 2 * C0; kap = c * c / (256 * C0 ** 6); k0 = c * c * kap ** 2 / (256 * C0 ** 2)
    U0, v0, a = solveU(Y, rho)
    w, v = np.linalg.eigh(a)
    st2 = np.trace(rho @ fun(a, lambda t: t * t / np.maximum(1 - t * t, 1e-14))).real
    # direction d
    e = (v * (np.abs(w) <= 1 - kap)) @ v.conj().T; ep = np.eye(n) - e
    wy, vy = np.linalg.eigh(Yj); d0 = (vy * np.sign(wy)) @ vy.conj().T; d = d0 - ep @ d0 @ ep; ydj = np.trace(Yj @ d).real
    out = []
    for t in (kap / 4, kap / 40):
        r = 1 / (1 + 8 * t * t / kap); nn = max(np.linalg.norm(r * (a + t * d), 2), np.linalg.norm(r * (a - t * d), 2))
        sec = (np.trace(rho @ (fun(r * (a + t * d), f) + fun(r * (a - t * d), f))).real / 2 - np.trace(rho @ fun(a, f)).real) / t ** 2
        out.append((nn, sec * kap ** 2))
    rat = 9
    for tau in (1., .5, .2):
        Up = solveU(Y + tau * Yj, rho)[0]; Um = solveU(Y - tau * Yj, rho)[0]; rat = min(rat, ((Up + Um) / 2 - U0) / tau ** 2)
    ok = st2 <= K * K + 1e-6 and ydj >= c / (2 * C0) - 1e-9 and all(o[0] <= 1 + 1e-12 and o[1] <= 3 + 1e-6 for o in out) and rat >= k0
    bad += (not ok); worst = min(worst, rat / c ** 2)
    print(f'n={n} cplx={cplx} J={J} minev={ev.min():.1e} ||y_j||={nj:.3f} ||a||={np.abs(w).max():.4f} SDP-functional={U0-v0:.1e} psi(f\'(a)^2)={st2:.3f}(<=4) y_j(d)/(c/2)={ydj/(c/2):.2f} '
          f'norms={out[0][0]:.6f},{out[1][0]:.6f} 2nd diff*kappa^2={out[0][1]:.1e},{out[1][1]:.1e}(<=3) gain/tau^2={rat:.4f} gain/(tau c)^2={rat/c**2:.3f} claimed={k0:.1e} ok={ok}', flush=True)
print('failures:', bad, ' smallest gain/(tau^2 c^2):', worst)
