"""Independent numerical checks for the hostile audit of constructor_A.md (analytic-upper-tail, N095(a)).

Run:  PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 audit_checks.py

Checks (all explicit inequalities or identities used in the audited file):
  A1  Example (E3): Re(1+z.z) >= 1-tau^2+|x|^2 on T_tau, the bound |q(z)| <= (2/(1-tau^2))^gamma (1+|x|)^(-2 gamma),
      and the blow-up of q at z=(0, i t), t -> 1 (so tau<1 cannot be improved).
  A2  Remark 1.1 for (E3): closed form of hat q, the contour shift with the COMPLEX shift x -> x+iy
      (the identity I(1)=I(0) that the proof needs), the bound |hat q(lambda)| <= A c_beta e^{-tau'|lambda|},
      and that hat q(lambda) e^{tau'|lambda|} is unbounded for tau'>1.
  A3  Lemma P on the triangular lattice of spacing D (the densest D-separated set) and on jammed random sets.
  A4  Lemma D on families with N_0 points per closed unit square; Lemma Col (greedy colouring) on such families.
"""
import numpy as np
from scipy import special, integrate

rng = np.random.default_rng(20261221)
np.set_printoptions(linewidth=150)


def hdr(s):
    print("\n" + "=" * 100 + "\n" + s + "\n" + "=" * 100)


# ---------------------------------------------------------------- A1
hdr("A1  Example (E3): q(z) = (1+z.z)^(-gamma) on the tube T_tau = {|Im z| < tau}")
for gamma in (1.2, 2.0, 3.5):
    for tau in (0.5, 0.9, 0.99):
        n = 200000
        r = 10 ** rng.uniform(-2, 3, n)
        ang = rng.uniform(0, 2 * np.pi, n)
        x = np.stack([r * np.cos(ang), r * np.sin(ang)], 1)
        ry = tau * np.sqrt(rng.uniform(0, 1, n)) * (1 - 1e-12)
        angy = rng.uniform(0, 2 * np.pi, n)
        y = np.stack([ry * np.cos(angy), ry * np.sin(angy)], 1)
        z = x + 1j * y
        w = 1 + z[:, 0] ** 2 + z[:, 1] ** 2
        lowRe = 1 - tau ** 2 + (x ** 2).sum(1)
        ok_re = np.all(w.real >= lowRe * (1 - 1e-12))
        q = np.exp(-gamma * np.log(w))  # principal branch; Re w > 0
        b1 = lowRe ** (-gamma)
        b2 = (2 / (1 - tau ** 2)) ** gamma * (1 + np.sqrt((x ** 2).sum(1))) ** (-2 * gamma)
        print(f"gamma={gamma:4.1f} tau={tau:5.2f}: Re w >= 1-tau^2+|x|^2: {ok_re};  max |q|/bound1 = {np.max(np.abs(q) / b1):.6f};"
              f"  max bound1/bound2 = {np.max(b1 / b2):.6f}")
gamma = 2.0
for t in (0.9, 0.99, 0.999, 0.9999):
    z = np.array([0.0, 1j * t])
    print(f"z=(0, i*{t}): |q(z)| = {abs((1 + z @ z) ** (-gamma)):.4e}  (= (1-t^2)^(-gamma) = {(1 - t * t) ** (-gamma):.4e})")
print("=> q is singular at z=(0,i): (E3) is in class A exactly for tau<1, as stated.")

# ---------------------------------------------------------------- A2
hdr("A2  Remark 1.1 for (E3): hat q(lambda) = int q(x) e^{-i lambda.x} dx")


def qhat_closed(rho, gamma):
    rho = np.asarray(rho, float)
    nu = gamma - 1
    out = np.empty_like(rho)
    small = rho < 1e-12
    out[small] = np.pi / (gamma - 1)
    rr = rho[~small]
    out[~small] = 2 * np.pi * (rr / 2) ** nu * special.kv(nu, rr) / special.gamma(gamma)
    return out


def qhat_hankel(rho, gamma, rmax=400.0):
    f = lambda r: r * (1 + r * r) ** (-gamma) * special.j0(rho * r)
    pts = np.linspace(0, rmax, 801)
    s = sum(integrate.quad(f, a, b, limit=200, epsabs=1e-13, epsrel=1e-11)[0] for a, b in zip(pts[:-1], pts[1:]))
    return 2 * np.pi * s


for gamma in (2.0, 2.5, 3.5):
    for rho in (0.5, 2.0, 5.0):
        a = qhat_closed(np.array([rho]), gamma)[0]
        b = qhat_hankel(rho, gamma)
        print(f"gamma={gamma}: rho={rho}: closed form {a:.10e}, Hankel quadrature {b:.10e}, rel. diff {abs(a - b) / abs(a):.1e}")


def shifted_integral(rho, taup, gamma, L=2000.0):
    """I(1) = int_{R^2} q(x+iy) e^{-i lambda.(x+iy)} dx with lambda=(rho,0), y=(-taup,0) (complex shift).
    The x_2-integral is done in closed form: int_R (a^2+s^2)^(-gamma) ds = sqrt(pi) Gamma(gamma-1/2)/Gamma(gamma) (a^2)^(1/2-gamma),
    valid for Re a^2 > 0 (analytic continuation from a^2>0); here a^2 = 1+(x_1 - i taup)^2."""
    cst = np.sqrt(np.pi) * special.gamma(gamma - 0.5) / special.gamma(gamma)

    def g(x1, part):
        a2 = 1 + (x1 - 1j * taup) ** 2
        val = cst * np.exp((0.5 - gamma) * np.log(a2)) * np.exp(-1j * rho * x1)
        return val.real if part == 0 else val.imag

    pts = np.linspace(-L, L, 4001)
    re = sum(integrate.quad(g, a, b, args=(0,), limit=200, epsabs=1e-14)[0] for a, b in zip(pts[:-1], pts[1:]))
    im = sum(integrate.quad(g, a, b, args=(1,), limit=200, epsabs=1e-14)[0] for a, b in zip(pts[:-1], pts[1:]))
    return np.exp(-taup * rho) * (re + 1j * im)  # factor e^{lambda.y} = e^{-taup rho}


print("\nContour shift (corrected form x -> x+iy): I(1) should equal hat q(lambda) = I(0).")
for gamma in (2.0, 3.5):
    for rho, taup in ((1.0, 0.5), (3.0, 0.9), (6.0, 0.9)):
        I1 = shifted_integral(rho, taup, gamma)
        q0 = qhat_closed(np.array([rho]), gamma)[0]
        print(f"gamma={gamma} rho={rho} tau'={taup}: I(1) = {I1.real:+.10e} {I1.imag:+.1e}i ; hat q = {q0:+.10e} ; rel. diff {abs(I1 - q0) / abs(q0):.1e}")

print("\nBound |hat q(lambda)| <= A c_beta e^{-tau'|lambda|} with q in A(tau, (2/(1-tau^2))^gamma, 2 gamma), tau' < tau < 1:")
rhos = np.linspace(0, 80, 8001)
for gamma in (1.2, 2.0, 3.5):
    for tau, taup in ((0.5, 0.45), (0.95, 0.9), (0.999, 0.99)):
        A = (2 / (1 - tau ** 2)) ** gamma
        beta = 2 * gamma
        cb = 2 * np.pi / ((beta - 1) * (beta - 2))
        ratio = np.max(np.abs(qhat_closed(rhos, gamma)) * np.exp(taup * rhos) / (A * cb))
        print(f"gamma={gamma} tau={tau} tau'={taup}: max_rho |hat q| e^(tau' rho)/(A c_beta) = {ratio:.3e}")
print("\nFor tau'>1 the weighted transform is unbounded (so the strip width 1 is sharp):")
for gamma in (2.0,):
    for taup in (1.0, 1.05, 1.2):
        with np.errstate(over="ignore"):
            vals = [qhat_closed(np.array([r]), gamma)[0] * np.exp(taup * r) for r in (10, 40, 160, 640)]
        print(f"gamma={gamma} tau'={taup}: hat q(rho) e^(tau' rho) at rho=10,40,160,640: " + ", ".join(f"{v:.3e}" for v in vals))

# ---------------------------------------------------------------- A3
hdr("A3  Lemma P: sum_{y != x} (1+|x-y|)^(-beta) <= S_beta(D) = 64 D^(-beta)/(1-2^(2-beta)), and the b-version")


def S_beta(D, beta):
    return 64 * D ** (-beta) / (1 - 2 ** (2 - beta))


def tri_lattice(D, Rmax):
    n = int(Rmax / D) + 2
    i, j = np.meshgrid(np.arange(-n, n + 1), np.arange(-2 * n, 2 * n + 1), indexing="ij")
    pts = np.stack([D * (i + 0.5 * j), D * (np.sqrt(3) / 2) * j], -1).reshape(-1, 2)
    d = np.sqrt((pts ** 2).sum(1))
    return d[(d > 0) & (d <= Rmax)]


worst1 = 0.0
worst2 = 0.0
for D in (1.0, 1.5, 3.0, 10.0):
    Rmax = 300 * D
    d = tri_lattice(D, Rmax)
    dens = 2 / (np.sqrt(3) * D * D)
    for beta in (2.05, 2.2, 2.5, 3.0, 4.0, 8.0):
        tail = dens * 2 * np.pi * (Rmax - D) ** (2 - beta) / (beta - 2)  # upper bound for the omitted part
        s = np.sum((1 + d) ** (-beta)) + tail
        r1 = s / S_beta(D, beta)
        worst1 = max(worst1, r1)
        line = f"D={D:5.1f} beta={beta:4.2f}: lattice sum (+tail bound) {s:.4e}, S_beta(D) {S_beta(D, beta):.4e}, ratio {r1:.3f}"
        for b in (0.5, 2.0, 5.0):
            s2 = np.sum((1 + np.maximum(d - b, 0)) ** (-beta)) + dens * 2 * np.pi * (Rmax - D - b) ** (2 - beta) * (Rmax / (Rmax - b)) / (beta - 2)
            bound2 = (4 * b + 1) ** 2 + 2 ** beta * S_beta(D, beta)
            worst2 = max(worst2, s2 / bound2)
            line += f" | b={b}: ratio {s2 / bound2:.3f}"
        print(line)
print(f"worst ratio, first inequality: {worst1:.3f};  second inequality: {worst2:.3f}  (must be <= 1)")


def rsa(D, box, tries):
    pts = []
    grid = {}
    cs = D
    for _ in range(tries):
        p = rng.uniform(-box / 2, box / 2, 2)
        k = (int(np.floor(p[0] / cs)), int(np.floor(p[1] / cs)))
        ok = True
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for qq in grid.get((k[0] + dx, k[1] + dy), ()):
                    if (p[0] - qq[0]) ** 2 + (p[1] - qq[1]) ** 2 < D * D:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            pts.append(p)
            grid.setdefault(k, []).append(p)
    return np.array(pts)


print("\nJammed random sequential adsorption sets (D-separated), centre point x = nearest point to 0:")
for D in (1.0, 2.0):
    P = rsa(D, 120 * D, 60000)
    x0 = P[np.argmin((P ** 2).sum(1))]
    d = np.sqrt(((P - x0) ** 2).sum(1))
    d = d[d > 0]
    for beta in (2.2, 3.0, 5.0):
        s = np.sum((1 + d) ** (-beta))
        print(f"D={D} ({len(P)} points) beta={beta}: sum {s:.4e} vs S_beta(D) {S_beta(D, beta):.4e}, ratio {s / S_beta(D, beta):.3f} (finite box)")

# ---------------------------------------------------------------- A4
hdr("A4  Lemma D: sum_i (1+(|x-x_i|-b)_+)^(-beta) <= N_0 Sigma_beta(b);  Lemma Col: P = N_0 (floor(2D)+2)^2 classes suffice")


def Sigma_beta(b, beta, tmax=200000):
    t = np.arange(tmax + 1, dtype=float)
    w = np.maximum(1.0, 8 * t)
    return np.sum(w * (1 + np.maximum(t - 1 - b, 0)) ** (-beta))


worstD = 0.0
for N0 in (1, 3):
    half = 60
    ks = np.arange(-half, half)
    KX, KY = np.meshgrid(ks, ks, indexing="ij")
    base = np.stack([KX.ravel(), KY.ravel()], 1).astype(float)
    for layout in ("centres", "random-interior", "clustered-near-corners"):
        if layout == "centres":
            pts = np.repeat(base + 0.5, N0, axis=0)
        elif layout == "random-interior":
            pts = np.repeat(base, N0, axis=0) + rng.uniform(1e-9, 1 - 1e-9, (len(base) * N0, 2))
        else:
            # each square's N0 points sit just inside the corner nearest to the origin square: maximal crowding
            # around lattice vertices while each closed unit square still contains exactly N0 points
            off = np.where(base >= 0, 1e-6, 1 - 1e-6)
            pts = np.repeat(base + off, N0, axis=0)
        for beta in (2.2, 3.0):
            for b in (0.0, 0.5, 2.0):
                best = 0.0
                for x in ((0.0, 0.0), (0.5, 0.5), (0.0, 0.5), (1e-6, 1e-6)):
                    d = np.sqrt(((pts - np.array(x)) ** 2).sum(1))
                    s = np.sum((1 + np.maximum(d - b, 0)) ** (-beta))
                    # tail beyond the finite box, bounded by N0 * sum_{t > half-2} 8t (t-1-b)^(-beta)
                    t = np.arange(half - 2, 200000, dtype=float)
                    s += N0 * np.sum(8 * t * (1 + np.maximum(t - 1 - b, 0)) ** (-beta))
                    best = max(best, s)
                ratio = best / (N0 * Sigma_beta(b, beta))
                worstD = max(worstD, ratio)
                print(f"N0={N0} {layout:24s} beta={beta} b={b}: max_x sum {best:.4e}, N0*Sigma_beta(b) {N0 * Sigma_beta(b, beta):.4e}, ratio {ratio:.3f}")
print(f"worst ratio for Lemma D: {worstD:.3f} (must be <= 1)")

print("\nLemma Col (greedy colouring, classes must be D-separated, at most P classes):")
from scipy.spatial import cKDTree
for N0 in (1, 2, 4):
    half = 25
    ks = np.arange(-half, half)
    KX, KY = np.meshgrid(ks, ks, indexing="ij")
    base = np.stack([KX.ravel(), KY.ravel()], 1).astype(float)
    pts = np.repeat(base, N0, axis=0) + rng.uniform(1e-9, 1 - 1e-9, (len(base) * N0, 2))
    tree = cKDTree(pts)
    for D in (1.0, 1.7, 3.0):
        P = N0 * (int(np.floor(2 * D)) + 2) ** 2
        colour = -np.ones(len(pts), int)
        maxdeg = 0
        for i in range(len(pts)):
            nb = [j for j in tree.query_ball_point(pts[i], D * (1 - 1e-12)) if j != i]
            maxdeg = max(maxdeg, len(nb))
            used = {colour[j] for j in nb if colour[j] >= 0}
            c = 0
            while c in used:
                c += 1
            colour[i] = c
        ncol = colour.max() + 1
        sep_ok = True
        for c in range(ncol):
            Q = pts[colour == c]
            if len(Q) > 1:
                dd, _ = cKDTree(Q).query(Q, k=2)
                if dd[:, 1].min() < D * (1 - 1e-9):
                    sep_ok = False
        print(f"N0={N0} D={D}: points {len(pts)}, max #neighbours within D = {maxdeg} (<= P-1 = {P - 1}), colours used {ncol} <= P = {P}: {ncol <= P}, classes D-separated: {sep_ok}")
print("\nDone.")
