"""Floating-point checks (evidence only, not part of any proof) for blind_reconstruction_D.md.

Checks, on test bodies h = 1 + f with f a pi-periodic trigonometric polynomial:
 (1) the once-integrated-by-parts formula
        E(theta) = -(1/(2 lam)) int_0^h (h - v) [Z(theta, lam v) - Z(theta, -lam v)] dv,  Z = cot(beta_+ - theta),
     against the paper's definition (eq. Elambda) and against (Phi_lam - Phi_0)/lam^2;
 (2) the closed formula for E'' (formula (3.3) of the write-up) against spectral differentiation of E;
 (3) the ratios ||lam^2 E''|| / (lam d3) and osc(E - Psi2) / (lam d3) against the certified constants
     C'_E3 <= 0.635647 and C'_E4 <= 0.976930 (lambda_0 = 2/5), the component bounds sum_j c_j a_j and
     sum_j e_j a_j, and the pointwise bounds for Z_thth and d_u Xi - (Xi^B)' on a (theta, u) grid;
 (4) the linearisation used for sharpness: nonlinear E'' and E - Psi2 for h = 1 + s cos(k theta), small s,
     against the multiplier prediction.
Double precision; Gauss-Legendre quadrature in v; Newton iteration for beta_+.
"""
import numpy as np

GL_N = 64
gl_x, gl_w = np.polynomial.legendre.leggauss(GL_N)


class Body:
    def __init__(self, coeffs):
        # coeffs: list of (k, a_k, b_k), f = sum a_k cos k t + b_k sin k t
        self.c = coeffs

    def fd(self, t, j):
        t = np.asarray(t, dtype=float)
        out = np.zeros_like(t)
        for k, a, b in self.c:
            # d^j/dt^j of a cos kt + b sin kt
            ph = j * np.pi / 2
            out += (k ** j) * (a * np.cos(k * t + ph) + b * np.sin(k * t + ph))
        return out

    def h(self, t, j=0):
        v = self.fd(t, j)
        return (1.0 + v) if j == 0 else v

    def d_norms(self, M=3, n=20000):
        t = np.linspace(0, np.pi, n, endpoint=False)
        return [np.max(np.abs(self.fd(t, j))) for j in range(M + 1)]


def beta_plus(B, th, u, iters=60):
    th = np.asarray(th, float)
    u = np.asarray(u, float)
    be = th + np.arccos(np.clip(u, -0.999999, 0.999999))
    for _ in range(iters):
        a = be - th
        G = B.h(be) * np.cos(a) - B.h(be, 1) * np.sin(a) - u
        r = B.h(be) + B.h(be, 2)
        dG = -r * np.sin(a)
        step = G / dG
        be = be - step
        if np.max(np.abs(step)) < 1e-15:
            break
    return be


def chord_quants(B, th, u):
    be = beta_plus(B, th, u)
    a = be - th
    S, C = np.sin(a), np.cos(a)
    h0, h1, h2, h3 = B.h(be), B.h(be, 1), B.h(be, 2), B.h(be, 3)
    P = h0 + h2
    P1 = h1 + h3
    U = h1 * C - h2 * S
    V = h2 * C + h1 * S
    b = h0 * S + h1 * C
    return dict(beta=be, S=S, C=C, P=P, P1=P1, U=U, V=V, b=b)


def E_all(B, lam, th):
    """Return E_direct, E_paper, E_mine, E''_formula, Psi2 at angles th (1-d array)."""
    th = np.asarray(th, float)
    h = B.h(th)
    h1 = B.h(th, 1)
    h2 = B.h(th, 2)
    # nodes v in [0, h(th)]
    V = 0.5 * h[:, None] * (gl_x[None, :] + 1.0)
    W = 0.5 * h[:, None] * gl_w[None, :]
    TH = np.repeat(th[:, None], GL_N, axis=1)
    qp = chord_quants(B, TH, lam * V)
    qm = chord_quants(B, TH, -lam * V)
    q0 = chord_quants(B, th, 0 * th)
    # direct
    Phil = 0.5 * np.sum(W * (qp['b'] + qm['b']), axis=1)
    Phi0 = h * q0['b']
    E_direct = (Phil - Phi0) / lam ** 2
    # paper's definition
    Xi = lambda q: -1.0 / (q['P'] * q['S'] ** 3)
    E_paper = 0.25 * np.sum(W * (h[:, None] - V) ** 2 * (Xi(qp) + Xi(qm)), axis=1)
    # once integrated by parts
    Z = lambda q: q['C'] / q['S']
    Zc = Z(qp) - Z(qm)
    E_mine = -(1.0 / (2 * lam)) * np.sum(W * (h[:, None] - V) * Zc, axis=1)

    # E'' formula
    def Zth(q):
        return -q['U'] / (q['P'] * q['S'] ** 3)

    def Zthth(q):
        P, S, C, U, Vv, P1 = q['P'], q['S'], q['C'], q['U'], q['V'], q['P1']
        bt = 1.0 + U / (P * S)
        return -Vv / (P * S ** 3) + P1 * bt / (P * S ** 2) + U * P1 * bt / (P ** 2 * S ** 3) + 3 * C * U ** 2 / (P ** 2 * S ** 5)

    I0 = np.sum(W * Zc, axis=1)
    I1 = np.sum(W * (Zth(qp) - Zth(qm)), axis=1)
    I2 = np.sum(W * (h[:, None] - V) * (Zthth(qp) - Zthth(qm)), axis=1)
    qh_p = chord_quants(B, th, lam * h)
    qh_m = chord_quants(B, th, -lam * h)
    Zc_h = Z(qh_p) - Z(qh_m)
    Epp = -(1.0 / (2 * lam)) * (h2 * I0 + h1 ** 2 * Zc_h + 2 * h1 * I1 + I2)
    # Psi2
    Psi2 = -h ** 3 / (6 * q0['P'] * q0['S'] ** 3)
    return E_direct, E_paper, E_mine, Epp, Psi2


def pointwise_bounds(B, lam0=0.4, nth=256, nu=64):
    """Check |Z_thth| <= z3 a3 + z2 a2 + z1 a1 and |d_u Xi - (Xi^B)'| <= p3(a1+a3) + p2(a0+a2) + p1(C+ a0 + a1)
    on a grid of (theta, u), |u| <= u0 (certified coefficients for lambda_0 = 2/5)."""
    z3, z2, z1 = 1.246244, 0.574703, 0.047481
    p3, p2, p1, Cp = 1.501068, 4.034937, 9.764659, 0.414
    a = B.d_norms(3)
    u0 = lam0 * 1.01
    th = np.linspace(0, np.pi, nth, endpoint=False)
    uu = np.linspace(-u0, u0, nu)
    TH, UU = np.meshgrid(th, uu, indexing='ij')
    q = chord_quants(B, TH, UU)
    P, S, C, U, Vv, P1 = q['P'], q['S'], q['C'], q['U'], q['V'], q['P1']
    bt = 1.0 + U / (P * S)
    Zthth = -Vv / (P * S ** 3) + P1 * bt / (P * S ** 2) + U * P1 * bt / (P ** 2 * S ** 3) + 3 * C * U ** 2 / (P ** 2 * S ** 5)
    duXi = -(P1 * S + 3 * P * C) / (P ** 3 * S ** 5)
    duXiB = -3 * UU / (1 - UU ** 2) ** 2.5
    r1 = np.max(np.abs(Zthth)) / (z3 * a[3] + z2 * a[2] + z1 * a[1])
    r2 = np.max(np.abs(duXi - duXiB)) / (p3 * (a[1] + a[3]) + p2 * (a[0] + a[2]) + p1 * (Cp * a[0] + a[1]))
    return r1, r2


def spectral_d2(vals, period):
    n = len(vals)
    k = np.fft.fftfreq(n, d=period / n) * 2 * np.pi
    return np.real(np.fft.ifft(-(k ** 2) * np.fft.fft(vals)))


def m_k(k, lam):
    b0 = np.arcsin(lam)
    return np.sqrt(1 - lam ** 2) - np.sin(k * np.arccos(lam)) / (k * lam)


def main():
    rng = np.random.default_rng(12345)
    out = []
    CE3, CE4 = 0.635647, 0.976930
    c3, c2, c1 = 0.635647, 0.566350, 0.056680
    e3, e2, e1, e0 = 0.130168, 0.349898, 0.976930, 0.862919
    # (1)-(3) random bodies
    out.append("(1)-(3): random bodies, f = sum over even k in [4, kmax] with random coefficients, d2 <= 0.01")
    out.append("        last two columns: the same quantities divided by the component bounds sum_j c_j a_j, sum_j e_j a_j"
               " (a_j = ||f^(j)||), and the pointwise checks of the bounds for Z_thth and d_u Xi - (Xi^B)' (all must be <= 1)")
    worst3, worst4, worstc = 0.0, 0.0, 0.0
    for trial in range(16):
        kmax = int(rng.choice([8, 16, 30, 60, 100]))
        ks = list(range(4, kmax + 1, 2))
        coeffs = [(k, rng.normal() / k ** 3, rng.normal() / k ** 3) for k in ks]
        B0 = Body(coeffs)
        d = B0.d_norms(3)
        scale = 0.009 / (d[0] + d[1] + d[2])
        coeffs = [(k, a * scale, b * scale) for k, a, b in coeffs]
        B = Body(coeffs)
        d = B.d_norms(3)
        d2, d3 = sum(d[:3]), sum(d)
        lam = float(rng.choice([0.4, 0.2, 0.1, 0.05]))
        N = 512
        th = np.linspace(0, np.pi, N, endpoint=False)
        Ed, Ep, Em, Epp, Psi2 = E_all(B, lam, th)
        e12 = np.max(np.abs(Ed - Ep))
        e13 = np.max(np.abs(Ed - Em))
        Epp_spec = spectral_d2(Ed, np.pi)
        e_pp = np.max(np.abs(Epp - Epp_spec)) / max(np.max(np.abs(Epp_spec)), 1e-300)
        r3 = lam ** 2 * np.max(np.abs(Epp)) / (lam * d3)
        r4 = (np.max(Ed - Psi2) - np.min(Ed - Psi2)) / (lam * d3)
        q3 = lam ** 2 * np.max(np.abs(Epp)) / (lam * (c3 * d[3] + c2 * d[2] + c1 * d[1]))
        q4 = (np.max(Ed - Psi2) - np.min(Ed - Psi2)) / (lam * (e3 * d[3] + e2 * d[2] + e1 * d[1] + e0 * d[0]))
        pz, pu = pointwise_bounds(B)
        worst3, worst4 = max(worst3, r3), max(worst4, r4)
        worstc = max(worstc, q3, q4, pz, pu)
        out.append(f"  trial {trial:2d}: kmax={kmax:3d} lam={lam:5.3f} d2={d2:.2e} d3={d3:.2e} | "
                   f"|Edir-Epap|={e12:.1e} |Edir-Emine|={e13:.1e} rel|E''form-E''spec|={e_pp:.1e} | "
                   f"||lam^2E''||/(lam d3)={r3:.4f}  osc(E-Psi2)/(lam d3)={r4:.4f} | comp {q3:.3f} {q4:.3f} | pw {pz:.3f} {pu:.3f}")
    out.append(f"  worst ratios: (E3') {worst3:.4f} (bound {CE3}),  (E4') {worst4:.4f} (bound {CE4});"
               f" worst component/pointwise ratio {worstc:.3f} (must be <= 1)")

    # (4) linearisation / sharpness
    out.append("")
    out.append("(4) h = 1 + s cos(k t): nonlinear ratios vs. linear prediction (s -> 0)")
    for lam in [0.4, 0.2, 0.1, 0.05]:
        # sup over k of linear ratios
        ks = np.arange(4, int(12 / lam) + 1, 2)
        mk = m_k(ks, lam)
        ik = (-1.0) ** (ks // 2)
        lin3 = ks ** 2 * np.abs(mk - 1 - ik) / (1 + ks + ks ** 2 + ks ** 3)
        nk = mk - 1 - ik + lam ** 2 / 6 * (3 + ik * (ks ** 2 - 1))
        lin4 = 2 * np.abs(nk) / (lam ** 2 * (1 + ks + ks ** 2 + ks ** 3))
        k3 = int(ks[np.argmax(lin3)])
        k4 = int(ks[np.argmax(lin4)])
        line = (f"  lam={lam:5.3f}: sup_k ||lam^2E''||/(lam d3) (linear) = {lin3.max() / lam:.4f} at k={k3};"
                f" sup_k osc(E-Psi2)/(lam d3) (linear) = {lin4.max() / lam:.4f} at k={k4}")
        out.append(line)
        # nonlinear check at k3, k4
        for (kk, lab) in [(k3, "E3"), (k4, "E4")]:
            s = 1e-6
            B = Body([(kk, s, 0.0)])
            d3 = s * (1 + kk + kk ** 2 + kk ** 3)
            N = max(256, 16 * kk)
            th = np.linspace(0, np.pi, N, endpoint=False)
            Ed, Ep, Em, Epp, Psi2 = E_all(B, lam, th)
            if lab == "E3":
                val = lam ** 2 * np.max(np.abs(Epp)) / (lam * d3)
                pred = lin3[np.argmax(lin3)] / lam
            else:
                val = (np.max(Ed - Psi2) - np.min(Ed - Psi2)) / (lam * d3)
                pred = lin4[np.argmax(lin4)] / lam
            out.append(f"      nonlinear s=1e-6, k={kk}: ratio {lab}' = {val:.5f}  (linear {pred:.5f}, rel.diff {abs(val - pred) / pred:.1e})")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace('.py', '_output.txt'), 'w') as fh:
        fh.write(txt + "\n")


if __name__ == '__main__':
    main()
