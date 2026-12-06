"""Figure 1 of the paper (illustration only).

(a) Basins of U_g = log|g| - |z|^2/2 for the model polynomial g(z) = z (z^N - r^N), N = 12, r = 1/2,
    computed by integrating the unit-speed field -grad U / |grad U| (RK2, step 0.004) from a 500 x 500 grid.
    White: points that escape to infinity (g is a polynomial of degree N + 1).
(b) The regions of Section 3 in the coordinate z = r exp(v/N) for N = 100: the saddle box Q, the channel T,
    the disc Delta, the line x = ell - 1 (the circle |z| = rho_1), the model saddle, and the model separatrices
    (the real axis); arrows indicate the direction of the descending flow across the boundaries.

Writes fig_flower.pdf and prints a few facts about the model (saddle radius, Hessian, basin areas).
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
from scipy.optimize import brentq

r = 0.5
N = 12
L = 4.0
M = 500

zeros = np.concatenate([[0j], r * np.exp(2j * np.pi * np.arange(N) / N)])


def field(z):
    g = z ** (N + 1) - r ** N * z
    gp = (N + 1) * z ** N - r ** N
    X = z - np.conj(gp / g)                     # = -grad U
    return X / np.maximum(np.abs(X), 1e-300)


def basins():
    xs = np.linspace(-L, L, M)
    Z0 = xs[None, :] + 1j * xs[:, None]
    z = Z0.ravel().copy()
    lab = -np.ones(z.size, dtype=int)            # -1 undecided, -2 escaped
    act = np.ones(z.size, dtype=bool)
    h = 0.004
    for step in range(4000):
        idx = np.nonzero(act)[0]
        if idx.size == 0:
            break
        w = z[idx]
        k1 = field(w)
        w = w + h * field(w + 0.5 * h * k1)
        z[idx] = w
        d = np.abs(w[:, None] - zeros[None, :])
        j = d.argmin(axis=1)
        hit = d[np.arange(idx.size), j] < 0.006
        lab[idx[hit]] = j[hit]
        esc = np.abs(w) > 1.25 * L
        lab[idx[esc]] = -2
        act[idx[hit | esc]] = False
    return xs, lab.reshape(M, M)


def saddle_facts():
    U = lambda x, y: np.log(np.abs((x + 1j * y) ** (N + 1) - r ** N * (x + 1j * y))) - 0.5 * (x * x + y * y)
    t = brentq(lambda t: ((N + 1) * t ** N - r ** N) - t * (t ** (N + 1) - r ** N * t), 1e-6, r - 1e-9)
    e = 1e-5
    uxx = (U(t + e, 0) - 2 * U(t, 0) + U(t - e, 0)) / e ** 2
    uyy = (U(t, e) - 2 * U(t, 0) + U(t, -e)) / e ** 2
    return t, uxx, uyy


def main():
    t, uxx, uyy = saddle_facts()
    print(f"model N = {N}: saddle on the ray at |z| = {t:.4f}; U_xx = {uxx:.3f} (radial), U_yy = {uyy:.3f} (tangential)")
    xs, lab = basins()
    cell = (xs[1] - xs[0]) ** 2
    print(f"grid {M} x {M} on [-{L},{L}]^2: undecided points {np.sum(lab == -1)}, escaped {np.sum(lab == -2)}")
    print(f"area of the central basin  ~ {np.sum(lab == 0) * cell:.3f}  (pi = {np.pi:.3f})")
    pet = [np.sum(lab == k) * cell for k in range(1, N + 1)]
    print(f"areas of the petals        ~ min {min(pet):.3f}, max {max(pet):.3f}")
    print("(areas are computed on a grid, so they are accurate only to a few percent)")

    img = np.ones((M, M, 3))
    col_c = np.array([0.45, 0.62, 0.85])
    col_p = [np.array([0.98, 0.80, 0.55]), np.array([0.70, 0.88, 0.65])]
    img[lab == 0] = col_c
    for k in range(1, N + 1):
        img[lab == k] = col_p[k % 2]
    img[lab == -1] = 0.6

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw={'width_ratios': [1, 1.25]})
    ax1.imshow(img, origin='lower', extent=[-L, L, -L, L], interpolation='nearest')
    ax1.plot(zeros.real, zeros.imag, 'k.', ms=3)
    s = t * np.exp(2j * np.pi * np.arange(N) / N)
    ax1.plot(s.real, s.imag, 'x', color='crimson', ms=3, mew=0.8)
    ax1.set_xlim(-L, L)
    ax1.set_ylim(-L, L)
    ax1.set_aspect('equal')
    ax1.tick_params(labelsize=7)
    ax1.set_title(r'(a) basins for $g(z)=z(z^{12}-2^{-12})$', fontsize=8)

    Nb = 100
    ell = np.log(0.75 / Nb)
    xs_ = ell + 0.0228
    ax2.add_patch(Rectangle((ell - 1, -0.5), 2, 1, fc=(0.85, 0.85, 0.85), ec='k', lw=0.8))
    ax2.add_patch(Rectangle((ell + 1, -0.5), -0.7 - ell - 1, 1, fc=(0.93, 0.93, 0.93), ec='k', lw=0.8))
    ax2.add_patch(Circle((0, 0), 1, fc=(0.93, 0.93, 0.93), ec='k', lw=0.8))
    ax2.axvline(ell - 1, color='k', ls=':', lw=0.8)
    ax2.annotate('', xy=(-7.6, 0), xytext=(xs_, 0), arrowprops=dict(arrowstyle='->', color='crimson', lw=1.0))
    ax2.annotate('', xy=(-0.03, 0), xytext=(xs_, 0), arrowprops=dict(arrowstyle='->', color='crimson', lw=1.0))
    ax2.plot([xs_], [0], 'x', color='crimson', ms=5, mew=1.0)
    ax2.plot([0], [0], 'k.', ms=5)
    kw = dict(arrowstyle='->', color='k', lw=0.6, mutation_scale=6)
    for xx in [ell - 0.4, ell + 0.4]:
        ax2.add_patch(FancyArrowPatch((xx, 0.85), (xx, 0.55), **kw))
        ax2.add_patch(FancyArrowPatch((xx, -0.85), (xx, -0.55), **kw))
    for xx in [-3.0, -1.8]:
        ax2.add_patch(FancyArrowPatch((xx, 0.85), (xx, 0.55), **kw))
        ax2.add_patch(FancyArrowPatch((xx, -0.85), (xx, -0.55), **kw))
    ax2.add_patch(FancyArrowPatch((ell - 1 + 0.05, 0.3), (ell - 1 - 0.35, 0.3), **kw))
    ax2.add_patch(FancyArrowPatch((ell - 1 + 0.05, -0.3), (ell - 1 - 0.35, -0.3), **kw))
    for ang in [0.75, 1.5, 2.25]:
        for sg in [1, -1]:
            p = np.exp(1j * sg * ang)
            ax2.add_patch(FancyArrowPatch((1.35 * p.real, 1.35 * p.imag), (1.02 * p.real, 1.02 * p.imag), **kw))
    ax2.text(ell, 0.62, r'$Q$', ha='center', fontsize=8)
    ax2.text(-2.3, 0.15, r'$T$', ha='center', fontsize=8)
    ax2.text(0.35, 0.35, r'$\Delta$', ha='center', fontsize=8)
    ax2.text(ell - 1.1, -1.35, r'$x=\ell-1$', ha='center', fontsize=7)
    ax2.text(-7.5, 0.12, r'to $z=0$', fontsize=7)
    ax2.text(0.05, -0.25, r'$v=0$', fontsize=7)
    ax2.set_xlim(-7.8, 1.6)
    ax2.set_ylim(-1.6, 1.6)
    ax2.set_aspect('equal')
    ax2.tick_params(labelsize=7)
    ax2.set_xlabel(r'$x=\mathrm{Re}\,v$', fontsize=7, labelpad=1)
    ax2.set_title(r'(b) the regions of Section 3, $N=100$', fontsize=8)
    fig.tight_layout(pad=0.4)
    fig.savefig('fig_flower.pdf', metadata={'Creator': None, 'Producer': None, 'CreationDate': None})


if __name__ == '__main__':
    main()
