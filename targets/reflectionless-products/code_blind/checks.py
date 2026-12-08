"""Numerical sanity checks for the blind reconstruction (evidence only, not proofs)."""
import mpmath as mp
import numpy as np

mp.mp.dps = 30


def c_ds(d, s):
    beta = s - d + 1
    return mp.pi ** ((d - 1) / mp.mpf(2)) * mp.gamma((beta + 1) / 2) / mp.gamma((s + 1) / mp.mpf(2))


def check_H1_constant():
    print("H1: x'-integral of the d-th kernel component vs c_{d,s} h^{-beta}")
    for d, s in [(2, 1.3), (2, 1.8), (3, 2.5), (3, 2.1)]:
        beta = s - d + 1
        for h in [0.3, 1.0, 2.7]:
            if d == 2:
                val = mp.quad(lambda z: h / (z * z + h * h) ** ((s + 1) / 2), [-mp.inf, 0, mp.inf])
            else:
                # radial integral in R^2: 2 pi int_0^inf r h/(r^2+h^2)^{(s+1)/2} dr
                val = 2 * mp.pi * mp.quad(lambda r: r * h / (r * r + h * h) ** ((s + 1) / 2), [0, mp.inf])
            pred = c_ds(d, s) * h ** (-beta)
            print(f"  d={d} s={s} h={h}: integral={mp.nstr(val, 15)}  c*h^-b={mp.nstr(pred, 15)}")


def S_N(y, N, beta):
    """Paired lattice sum sum_{n>=0} [(y0+Nn)^-b - (N-y0+Nn)^-b], y0 = y mod N; S_N(0)=0."""
    y0 = mp.mpf(y) % N
    if abs(y0) < mp.mpf(10) ** (-25) or abs(y0 - N) < mp.mpf(10) ** (-25):
        return mp.mpf(0)
    return N ** (-beta) * (mp.zeta(beta, y0 / N) - mp.zeta(beta, 1 - y0 / N))


def S_N_direct(y, N, beta, R=4000.0):
    """Symmetric smooth-cutoff truncation around the evaluation point (checks S_N)."""
    y0 = float(mp.mpf(y) % N)
    ms = np.arange(-int(3 * R / N) - 2, int(3 * R / N) + 3)
    u = y0 - N * ms
    u = u[np.abs(u) > 1e-12]
    a = np.abs(u) / R
    psi = np.clip(2 - a, 0, 1)  # even, =1 on [-1,1], 0 outside [-2,2], Lipschitz
    return float(np.sum(np.sign(u) * np.abs(u) ** (-beta) * psi))


def A1(delta, beta):
    return S_N(1 + delta, 3, beta)


def A2(delta, beta):
    return S_N(2 + 2 * delta, 3, beta)


def check_H3():
    print("H3: A1>0>A2 and the symmetric field at the three atoms of a period")
    for beta in [0.15, 0.5, 0.85]:
        for delta in [-0.24, -0.1, 0.0, 0.2, 0.45]:
            a1 = A1(delta, beta)
            a2 = A2(delta, beta)
            # direct paired sums as in the statement
            d1 = mp.nsum(lambda n: (3 * n + 1 + delta) ** (-beta) - (3 * n + 2 - delta) ** (-beta), [0, mp.inf])
            d2 = mp.nsum(lambda n: (3 * n + 2 + 2 * delta) ** (-beta) - (3 * n + 1 - 2 * delta) ** (-beta), [0, mp.inf])
            a, b = -a2, a1
            pts = [(0.0, a), (1 + delta, b), (2 - delta, b)]
            fields = []
            for p, _ in pts:
                E = sum(w * S_N(p - q, 3, beta) for q, w in pts)
                fields.append(E)
            print(f"  beta={beta} delta={delta}: A1={mp.nstr(a1,10)} (direct {mp.nstr(d1,10)}) "
                  f"A2={mp.nstr(a2,10)} (direct {mp.nstr(d2,10)}) fields={[mp.nstr(f,5) for f in fields]}")
    # cross-check S_N against a brute-force symmetric truncation
    print("  S_3(1.2) zeta form vs brute force:", mp.nstr(S_N(1.2, 3, 0.5), 10), S_N_direct(1.2, 3, 0.5))


def E_vec(x, y, N, beta):
    p = [r + x[r] for r in range(N)]
    w = [1 + y[r] for r in range(N)]
    return [sum(w[s] * S_N(p[r] - p[s], N, beta) for s in range(N)) for r in range(N)]


def check_H4():
    print("H4: rank of D(E_r - E_0) at (0,0); eigenvalues lambda^x_j, lambda^y_j")
    for beta in [0.3, 0.7]:
        for N in [1, 2, 3, 4, 5, 6]:
            h = mp.mpf(10) ** (-10)
            z = [mp.mpf(0)] * N
            J = mp.matrix(N, 2 * N)
            for c in range(2 * N):
                xp = list(z); yp = list(z); xm = list(z); ym = list(z)
                if c < N:
                    xp[c] += h; xm[c] -= h
                else:
                    yp[c - N] += h; ym[c - N] -= h
                Ep = E_vec(xp, yp, N, beta); Em = E_vec(xm, ym, N, beta)
                for r in range(N):
                    J[r, c] = (Ep[r] - Em[r]) / (2 * h)
            DF = np.array([[float(J[r, c] - J[0, c]) for c in range(2 * N)] for r in range(1, N)]) if N > 1 else np.zeros((0, 2))
            rank = np.linalg.matrix_rank(DF, tol=1e-8) if N > 1 else 0
            Sp = [float(mp.diff(lambda t: S_N(t, N, beta), u)) for u in range(1, N)]
            Sv = [float(S_N(u, N, beta)) for u in range(N)]
            lamx = [sum(Sp[u - 1] * (1 - np.cos(2 * np.pi * j * u / N)) for u in range(1, N)) for j in range(N)]
            lamy = [sum(Sv[u] * np.sin(2 * np.pi * j * u / N) for u in range(N)) for j in range(N)]
            print(f"  beta={beta} N={N}: rank DF={rank} (expect {N-1}); lambda^x={np.round(lamx,5)}; "
                  f"Im-part of lambda^y (up to -i)={np.round(lamy,5)}")


def find_nonAP_point(N=3, beta=0.5, eps=1e-2):
    """Newton: fix y and x_0=0, solve E_r=E_0 for x_1..x_{N-1}; report gaps."""
    y = [mp.mpf(0)] * N
    y[1] = mp.mpf(eps)
    xs = [mp.mpf(0)] * (N - 1)

    def F(xs_):
        x = [mp.mpf(0)] + list(xs_)
        E = E_vec(x, y, N, beta)
        return [E[r] - E[0] for r in range(1, N)]

    sol = mp.findroot(lambda *v: F(v), xs)
    sol = [sol] if N == 2 else list(sol)
    x = [mp.mpf(0)] + sol
    p = [r + x[r] for r in range(N)]
    gaps = [p[r + 1] - p[r] for r in range(N - 1)] + [N + p[0] - p[N - 1]]
    print(f"H4 Newton (N={N}, beta={beta}, y={[float(v) for v in y]}): x={[mp.nstr(v,8) for v in x]}, "
          f"gaps={[mp.nstr(g,8) for g in gaps]}, residual={[mp.nstr(v,3) for v in F(sol)]}")


def check_H6():
    print("H6: half-line measure t_+^{beta/2-1} dt")
    for beta in [0.2, 0.5, 0.9]:
        a = beta / 2
        # field at t=1 and t=2.5
        for t in [1.0, 2.5]:
            f = mp.quad(lambda u: (t - u) ** (-beta) * u ** (a - 1), [0, t]) - \
                mp.quad(lambda u: (u - t) ** (-beta) * u ** (a - 1), [t, 2 * t, mp.inf])
            print(f"  beta={beta}: field at t={t}: {mp.nstr(f, 8)}")
        theta_closed = mp.pi * mp.cot(mp.pi * a) * mp.beta(a, 1 - beta)
        theta_log = mp.quad(lambda c: (1 - c) ** (-beta) * c ** (a - 1) * mp.log(1 / c), [0, 0.5, 1])
        inner = lambda bb: bb ** (a - 1) * mp.quad(lambda aa: (bb - aa) ** (-beta) * aa ** (a - 1), [0, 1])
        theta_dbl = mp.quad(inner, [1, 2, 10, mp.inf])
        print(f"  beta={beta}: Theta closed={mp.nstr(theta_closed,12)}, log-form={mp.nstr(theta_log,12)}, "
              f"double integral={mp.nstr(theta_dbl,12)}")


def check_H7_khat():
    print("H7: khat(n) = -2i sign(n) Gamma(1-b) cos(pi b/2) (2 pi |n|)^{b-1}")
    for beta in [0.3, 0.7]:
        for n in [1, 2]:
            num = 2 * mp.quadosc(lambda v: v ** (-beta) * mp.sin(2 * mp.pi * n * v), [0, mp.inf], omega=2 * mp.pi * n)
            closed = 2 * mp.gamma(1 - beta) * mp.cos(mp.pi * beta / 2) * (2 * mp.pi * n) ** (beta - 1)
            print(f"  beta={beta} n={n}: 2*int v^-b sin = {mp.nstr(num,12)}, closed = {mp.nstr(closed,12)}")


if __name__ == "__main__":
    check_H1_constant()
    check_H3()
    check_H4()
    find_nonAP_point(3, 0.5, 1e-2)
    find_nonAP_point(4, 0.3, 1e-2)
    check_H6()
    check_H7_khat()
