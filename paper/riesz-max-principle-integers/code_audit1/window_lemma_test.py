# Curated by Paata Ivanisvili
# Paper audit 1 of riesz-max-principle-integers (N047): test of Lemma 4.4, step (2) "Freezing a".
# lambda = clusters of radius rho = h/K_0 and of mass h^n psi(log 1/|y|) at the points y of the lattice h Z^n in an
# n-plane L of R^d; so lambda converges to a smooth multiple of H^n on L as h -> 0, its densities theta stay bounded,
# and by the symmetry y -> -y we have P_lambda = 0. For the pure power w=r^{-2a} the form is
#     Q_a(lambda) = -int int T_a dlambda dlambda   (T_a from (3.2), P_lambda=0).
# For a>1/2 it grows like rho^{1-2a}: the part of the kernel with |v-u| << |v| is not controlled by the energy.
# With the average over dilations and rotations of size kappa (the repair) the form stays bounded as h -> 0.
import numpy as np
from math import gamma

d, n = 4, 2
s = 2.0
K0 = 8.0


def bump(t):  # smooth window in t=log 1/|v|, support (0,2.4)
    x = (t - 1.2) / 1.2
    return np.where(np.abs(x) < 1, np.exp(1 - 1 / np.maximum(1 - x * x, 1e-12)), 0.0)


def minus_T(a, V, U):
    # -T_a(v,u) symmetrized
    D = V[:, None, :] - U[None, :, :]
    q = np.sqrt((D ** 2).sum(-1))
    q[q < 1e-9] = 1.0  # diagonal, removed below
    rv = np.sqrt((V ** 2).sum(-1))[:, None]
    ru = np.sqrt((U ** 2).sum(-1))[None, :]
    g = 1 / (s - 1 + 2 * a)
    vd = (V[:, None, :] * D).sum(-1)
    ud = -(U[None, :, :] * D).sum(-1)
    p = 1 - s - 2 * a
    A = q ** (-2 * a - s - 1) * (vd * rv ** (-s - 1) + ud * ru ** (-s - 1))
    B = (1 - a) * g * (rv ** (-s - 1) * (q ** p - ru ** p) + ru ** (-s - 1) * (q ** p - rv ** p))
    return .5 * (A + B)


def Q_clusters(a, h):
    N = int(1 / h) + 1
    ax = h * np.arange(-N, N + 1)
    Y = np.stack(np.meshgrid(ax, ax, indexing="ij"), -1).reshape(-1, 2)
    r = np.sqrt((Y ** 2).sum(1))
    Y = Y[(r > 0.0907) & (r < 1)]
    r = np.sqrt((Y ** 2).sum(1))
    m = h ** n * bump(np.log(1 / r))
    V = np.hstack([Y, np.zeros((len(Y), d - n))])
    cross = 0.0
    for i in range(0, len(V), 400):
        M = minus_T(a, V[i:i + 400], V)
        for j in range(M.shape[0]):
            M[j, i + j] = 0
        cross += m[i:i + 400] @ M @ m
    # self-energy of a Gaussian cluster of standard deviation rho: |v-u| = sqrt(2) rho |Z|
    rho = h / K0
    p = 1 - s - 2 * a
    EZ = 2 ** (p / 2) * gamma((d + p) / 2) / gamma(d / 2)
    c = .5 * (1 - (s + 1) / d) + (1 - a) / (s - 1 + 2 * a)
    selfe = (m ** 2 * r ** (-s - 1)).sum() * c * (np.sqrt(2) * rho) ** p * EZ - (m ** 2 * r ** (-s - 1) * (1 - a) / (s - 1 + 2 * a) * r ** p).sum()
    return cross, selfe


rng = np.random.default_rng(1)


def Q_averaged(a, h, kappa, reps=3):
    # the form for lambda^kappa: v -> e^{kappa h_1} exp(kappa X)v with independent random (h_1,X) for the two variables
    N = int(1 / h) + 1
    ax = h * np.arange(-N, N + 1)
    Y = np.stack(np.meshgrid(ax, ax, indexing="ij"), -1).reshape(-1, 2)
    r = np.sqrt((Y ** 2).sum(1))
    Y = Y[(r > 0.0907) & (r < 1)]
    r = np.sqrt((Y ** 2).sum(1))
    m = h ** n * bump(np.log(1 / r))
    V = np.hstack([Y, np.zeros((len(Y), d - n))])

    def move():
        H = kappa * rng.uniform(-1, 1, len(V))
        X = rng.normal(size=(len(V), d))
        X -= (X * V).sum(1)[:, None] * V / (r ** 2)[:, None]
        X = X / np.sqrt((X ** 2).sum(1))[:, None] * rng.uniform(0, 1, len(V))[:, None] ** (1 / (d - 1))
        W = V + kappa * r[:, None] * X
        return W * (np.exp(H) * r / np.sqrt((W ** 2).sum(1)))[:, None]
    out = []
    for _ in range(reps):
        A, B = move(), move()
        tot = 0.0
        for i in range(0, len(V), 400):
            tot += m[i:i + 400] @ minus_T(a, A[i:i + 400], B) @ m
        out.append(tot)
    return np.mean(out), np.std(out) / np.sqrt(reps)


for a in (0.9, 0.75, 0.3):
    print("a = %.2f (d=4, n=s=2), prediction for the growth per halving of h: 2^{2a-1} = %.3f" % (a, 2 ** (2 * a - 1)))
    last = None
    for h in (1 / 12, 1 / 24, 1 / 48):
        c, e = Q_clusters(a, h)
        av, sd = Q_averaged(a, h, 0.12)
        print("  h=1/%-4d Q_a(lambda) = %9.4f (pairs %9.4f, self-energy %9.4f)   averaged, kappa=0.12: %7.4f +- %.4f"
              % (round(1 / h), c + e, c, e, av, sd), flush=True)
