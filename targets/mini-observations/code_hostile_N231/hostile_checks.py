"""Hostile-audit numerics for constructor_B_N231.md (evidence only, never proof).

(A) Corollary 2.2 for a limit-periodic sequence with infinitely many frequencies, non-even, complex:
    M_k(a_{k+n} a_{-k}) = sum_lambda a_lambda^2 e^{i n lambda}, and it differs from
    M_k(a_{k+n} a_k) = sum_lambda a_lambda a_{-lambda} e^{i n lambda}.
(B) Remark 8.4: psi_l(z) = ((1 + conj(w_l) z)/2)^{l^4}, w_l = e^{i/l}: sup norm 1 (at w_l), psi_l -> 0 on T,
    ||psi_l||_{L^2(T)} -> 0, so the 2^M are L^2 almost periods (Theorem A(a)) but not H^infty almost periods.
(C) Theorem B construction for Phi(t) = sqrt(t), l <= 3, s in {0, log 2}: |phi_l| = e^{h_l} on T,
    phi_l(0) = e^{ls}, int h_l dm = ls, h_l <= 2 beta l / mu_l, int Phi(log+ sup_l |phi_l|) dm <= Phi(0) + sum 2^{-l}.
(D) Divisibility obstruction behind Proposition 3.3: rho_zeta = w(zeta) delta_{theta(zeta)}, e^{i theta} = B (Blaschke
    factor), w = B^N: zeta -> w e^{-i n theta} = B^{N-n} has a nonzero negative Fourier coefficient exactly when n > N.
"""
import numpy as np

out = []

# ---------- (A)
rng = np.random.default_rng(20261208)
Lmax = 40   # no lumping in range: nu2(k) <= 22 for |k| <= 2^22; a_k = e^{ik theta0} c_{nu2(k)} (k != 0), a_0 = 0
c = rng.normal(size=Lmax + 1) + 1j * rng.normal(size=Lmax + 1)
c *= 0.3 ** np.arange(Lmax + 1)
theta0 = 0.7317


def nu2(k):
    k = np.abs(k)
    v = np.zeros_like(k)
    m = k.copy()
    mask = m != 0
    while mask.any():
        even = mask & (m % 2 == 0)
        v[even] += 1
        m[even] //= 2
        mask = even
    return v


def seq(k):
    k = np.asarray(k)
    lev = np.minimum(nu2(k), Lmax)
    val = c[lev] * (k != 0)
    return val * np.exp(1j * k * theta0)


K = 2 ** 21
kk = np.arange(-K, K + 1)
lhs = {}
lhs_bar = {}
for n in [0, 1, 3, -5]:
    lhs[n] = np.mean(seq(kk + n) * seq(-kk))
    lhs_bar[n] = np.mean(seq(kk + n) * seq(kk))

# Bohr coefficients: seq = e^{ik theta0} * b_k with b 2^{Lmax+1}-periodic-up-to-the-last-level; compute b's
# coefficients from one period of the 2^P-periodic truncation (levels >= Lmax lumped together).
P = 16
per = 2 ** P
kp = np.arange(per)
lev = np.minimum(nu2(kp), Lmax)
bvals = c[lev] * (kp != 0)
bhat = np.fft.fft(bvals) / per          # bhat[j] = coefficient of b at frequency 2 pi j / per
lams = 2 * np.pi * np.arange(per) / per + theta0
for n in [0, 1, 3, -5]:
    rhs_sq = np.sum(bhat ** 2 * np.exp(1j * n * lams))
    # a_{-lambda}: coefficient at -lambda = -(2 pi j/per + theta0); a has frequencies only in theta0 + 2 pi Z/per,
    # so a_{-lambda} != 0 only if -lambda in that set, i.e. 2 theta0 in 2 pi Z/per (false here) -> sum = 0.
    out.append(f"(A) n={n:3d}  M(a_(k+n) a_(-k))={lhs[n]:.6f}  sum a_l^2 e^(in l)={rhs_sq:.6f}  "
               f"diff={abs(lhs[n]-rhs_sq):.1e}   M(a_(k+n) a_k)={lhs_bar[n]:.2e} (predicted 0)")
out.append("    (a is limit-periodic: sup|a - S_P| <= max_(l>=P)|c_l| ~ 0.3^P, P = %d; symmetric means with K = 2^21)" % P)

# ---------- (B)
N = 2 ** 16
th = 2 * np.pi * (np.arange(N) + 0.5) / N - np.pi
z = np.exp(1j * th)
for l in [1, 2, 3, 4, 6, 8]:
    w = np.exp(1j / l)
    Nl = l ** 4
    base = np.abs(1 + np.conj(w) * z) / 2
    L2 = np.sqrt(np.mean(base ** (2 * Nl)))
    at1 = np.cos(1 / (2 * l)) ** Nl
    out.append(f"(B) l={l}: |psi_l(w_l)|=1, |psi_l(1)|={at1:.3e} (bound e^(-l^2/8)={np.exp(-l*l/8):.3e}), "
               f"||psi_l||_L2={L2:.3e}, |psi_l(-1)|={np.cos((np.pi - 1/l)/2)**Nl:.1e}")
out.append("    => sup_k ||f_(k+2^M)-f_k||_L2 <= 2 sup_(l>M) ||psi_l||_L2 -> 0, while ||f_q - f_0||_inf = 1 for all q >= 1")

# ---------- (C)
N = 2 ** 22
th = 2 * np.pi * np.arange(N) / N
Phi = np.sqrt
for s in [0.0, np.log(2.0)]:
    beta = 1 + s
    logs = []
    tot_bound = Phi(0.0)
    for l in [1, 2, 3]:
        # mu Phi(2 beta l / mu) = sqrt(2 beta l mu) <= 2^-l  <=>  mu <= 4^-l / (2 beta l)
        mu = min(4.0 ** -l, 4.0 ** -l / (2 * beta * l))
        a0 = 2 * np.pi * 2.0 ** -l
        a1 = 2 * np.pi * (2.0 ** -l + mu)
        x = (th - a0) / (a1 - a0)          # in [0,1] on J_l
        # smooth plateau: 1 on middle half, smooth decay to 0 at the ends (C^infty bump ramps)
        def ramp(t):
            t = np.clip(t, 0, 1)
            f = lambda u: np.where(u > 0, np.exp(-1 / np.maximum(u, 1e-300)), 0.0)
            return f(t) / (f(t) + f(1 - t))
        psi = np.where((x >= 0) & (x <= 1), ramp(x / 0.25) * ramp((1 - x) / 0.25), 0.0)
        ipsi = psi.mean()
        cl = l * (1 + s) / ipsi
        h = -l + cl * psi
        hh = np.fft.fft(h) / N
        F = hh.copy()
        F[1:N // 2] *= 2
        F[N // 2:] = 0
        Fz = np.fft.ifft(F) * N                # boundary values of F_l (analytic part); log|phi_l| = Re F_l
        err = np.max(np.abs(Fz.real - h))
        logs.append(np.maximum(h, 0))
        tot_bound += mu * Phi(2 * beta * l / mu)
        out.append(f"(C) s={s:.3f} l={l}: mu_l={mu:.3e}  int psi >= mu/2: {ipsi >= mu/2}  int h dm={h.mean():+.6f} "
                   f"(ls={l*s:+.6f})  max h={h.max():.2f} <= 2bl/mu={2*beta*l/mu:.2f}  "
                   f"max|log|phi|-h|={err:.1e}  phi(0)=e^{hh[0].real:.6f} (e^(ls)={np.exp(l*s):.6f})")
    M = np.max(np.stack(logs), axis=0)           # log+ sup_l |phi_l| over l <= 3 (others are < 1)
    val = np.mean(Phi(M))
    mus = [min(4.0 ** -l, 4.0 ** -l / (2 * beta * l)) for l in [1, 2, 3]]
    cons = sum(l * s + l * (1 - m_) for l, m_ in zip([1, 2, 3], mus))
    out.append(f"(C) s={s:.3f}: int Phi(log+ max_(l<=3)|phi_l|) dm = {val:.4f} <= Phi(0)+sum mu Phi(.) = {tot_bound:.4f}"
               f" (<= 1 - 2^-3 = 0.875); int log+ max = {np.mean(M):.4f} >= sum_(l<=3) (ls + l(1-mu_l)) = {cons:.4f}")

# ---------- (D)
N = 4096
th = 2 * np.pi * np.arange(N) / N
z = np.exp(1j * th)
a = 0.5
B = (z - a) / (1 - a * z)
Nexp = 3
for n in [0, 2, 3, 4, 5]:
    g = B ** Nexp * np.conj(B) ** n           # w e^{-i n theta} with e^{i theta} = B (|B| = 1 on T)
    coef = np.fft.fft(g) / N                  # coef[j] = int g zeta^{-j} dm
    neg = np.max(np.abs(coef[N // 2 + 1:]))   # indices j < 0
    out.append(f"(D) w=B^{Nexp}, n={n}: max_(j<0) |hat(w e^(-in theta))(j)| = {neg:.2e}")

text = "\n".join(out)
print(text)
with open(__file__.replace(".py", "_out.txt"), "w") as fh:
    fh.write(text + "\n")
