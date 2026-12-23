# Curated by Paata Ivanisvili
"""One and two steps of the construction, numerically (evidence only).
K0 = {e^{it}: |t|<=al}, balanced density g0, normal component n = 1/2.  Step 1 adds short arcs on |z|=1+d1 with
masses (n/pi)*cell.  Then the balanced density on the new set is computed (Im A = 0 on all arcs, given masses),
and the normal component Re A is printed on K0 and on the new arcs, also relative to pi*g."""
import numpy as np

def solve(arcs, masses, n0, n1):
    """arcs: list of (r, centre, half length); Gauss-Chebyshev collocation; first arc n0 nodes, others n1."""
    ns = [n0] + [n1] * (len(arcs) - 1)
    off = np.concatenate([[0], np.cumsum(ns)])
    N = off[-1]
    src = np.zeros(N, complex)
    for (r, c, l), n, o in zip(arcs, ns, off):
        t = np.cos((np.arange(n) + .5) * np.pi / n)
        src[o:o + n] = r * np.exp(1j * (c + l * t))
    A = np.zeros((N, N)); b = np.zeros(N)
    for i, ((r, c, l), n, o) in enumerate(zip(arcs, ns, off)):
        s = np.cos(np.arange(1, n) * np.pi / n)
        x = r * np.exp(1j * (c + l * s))
        A[o:o + n - 1] = l * np.imag(x[:, None] / (x[:, None] - src[None, :]))
        A[o + n - 1, o:o + n] = 1; b[o + n - 1] = masses[i]
    u = np.linalg.solve(A, b)                       # masses at the nodes
    out = []
    for i, ((r, c, l), n, o) in enumerate(zip(arcs, ns, off)):
        s = np.cos(np.arange(1, n) * np.pi / n)
        x = r * np.exp(1j * (c + l * s))
        nn = np.real(x[:, None] / (x[:, None] - src[None, :])) @ u
        q = u[o:o + n] * n / np.pi                  # g = q / sqrt(l^2-(t-c)^2)
        g = np.interp(s[::-1], np.cos((np.arange(n) + .5) * np.pi / n)[::-1], q[::-1])[::-1] / (l * np.sqrt(1 - s * s))
        out.append((c + l * s, nn, g))
    return out

al = .1
base = solve([(1., 0., al), ], [1.], 80, 0)[0]
print(f'K0 alone: n in [{base[1].min():.4f}, {base[1].max():.4f}] (expected 1/2), max n/(pi g) = {np.max(base[1] / np.pi / base[2]):.3f}')
for d, J in ((.02, 24), (.01, 60), (.005, 120)):
    cut = al - 3 * d if d > .01 else al - 4 * d
    ed = np.linspace(-cut, cut, J + 1); mid = (ed[1:] + ed[:-1]) / 2; h = ed[1] - ed[0]
    m = .5 / np.pi * h
    for sign in (1, -1):
      for q in ((200, 20000) if sign > 0 else (200,)):
        arcs = [(1., 0., al)] + [(1 + sign * d, c, h / q) for c in mid]
        res = solve(arcs, [1 - J * m] + [m] * J, 160, 4)
        th, n, g = res[0]
        core = abs(th) < cut - 2 * d
        nl = max(abs(r[1]).max() for r in res[1:]); rel = max((abs(r[1]) / np.pi / r[2]).max() for r in res[1:])
        print(f'd={d}, l=h/{q}, {"outside" if sign > 0 else "inside "}: n on the core of K0 in [{n[core].min():+.4f}, {n[core].max():+.4f}], max |n| on K0 {abs(n).max():.3f}; '
              f'on L: max |n| {nl:.2f}, max |n|/(pi g) {rel:.4f}; min g/g0 on K0 {np.min(g / np.interp(th[::-1], base[0][::-1], base[2][::-1])[::-1]):.3f}')
