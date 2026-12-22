# Curated by Paata Ivanisvili
"""Theorem 4(i) on finite atomic measures mu = sum |J| R_J* R_J delta_{z_J}, z_J = (1-|J|) zeta_J, J dyadic arcs of length 2^{-1}..2^{-L}.
C(mu) = largest eigenvalue of ((|J||J'|)^{1/2} R_J R_J'* /(1 - z_J conj z_J')) (this is J J* on L^2(mu));
A(mu) = max over boxes Q of the largest generalised eigenvalue of (sum_{J,J' in Q} |J||J'| (R_J R_J'^*)/(1 - z_J conj z_J') R_J* R_J')
with respect to mu(Q); boxes over all arcs [a 2^{-L}, b 2^{-L}) for the full set of dyadic arcs and their unions with one neighbour.
Printed: iota = Int, A, C, and the quotients iota/A, A/C (<= 1), C/(A log(d+1))."""
import sys
import numpy as np


def atoms(L):
    J = [(l, s) for l in range(1, L + 1) for s in range(2 ** l)]
    z = np.array([(1 - 2.0 ** -l) * np.exp(2j * np.pi * (s + .5) / 2 ** l) for l, s in J])
    h = np.array([2.0 ** -l for l, s in J])
    c = np.array([(s + .5) / 2 ** l for l, s in J])
    return J, z, h, c


def constants(R, z, h, c, L):
    K = 1 / (1 - z[:, None] * np.conj(z)[None, :])
    RR = R @ R.conj().T
    w = np.sqrt(h)
    C = np.linalg.eigvalsh(w[:, None] * RR * K * w[None, :])[-1]
    A = iota = 0.0
    boxes = [(0.0, 1.0)] + [(s / 2 ** l, m / 2 ** l) for l in range(1, L + 1) for s in range(2 ** l) for m in (1, 2) if m / 2 ** l < 1]
    d = R.shape[1]
    for a, ln in boxes:
        q = (((c - a) % 1.0) < ln) & (h <= ln * (1 + 1e-12))
        if not q.any():
            continue
        r, hh = R[q], h[q]
        mu = (r.conj().T * hh) @ r
        iota = max(iota, np.linalg.eigvalsh(mu)[-1] / ln)
        E = (r.conj().T * hh) @ (RR[np.ix_(q, q)] * K[np.ix_(q, q)]) @ (hh[:, None] * r)
        ev, U = np.linalg.eigh(mu)
        k = ev > 1e-10 * ev[-1]
        S = U[:, k] / np.sqrt(ev[k])
        A = max(A, np.linalg.eigvalsh(S.conj().T @ E @ S)[-1])
    return iota, A, C


rng = np.random.default_rng(5)
L = 8
J, z, h, c = atoms(L)
print("kind          d   iota     A       C     iota/A   A/C   C/(A log(d+1))")
worst = 0
for d in (1, 2, 4, 8):
    kinds = {}
    G = rng.normal(size=(len(J), d)) + 1j * rng.normal(size=(len(J), d))
    kinds["random"] = G / np.linalg.norm(G, axis=1)[:, None]
    # tree of vectors: u_K attached to dyadic arcs, Hilbert weights, phases with lacunary frequencies
    U = {}
    for l, s in [(0, 0)] + J:
        v = rng.normal(size=d) + 1j * rng.normal(size=d)
        U[l, s] = v / np.linalg.norm(v)
    kinds["tree"] = np.array([sum(np.conj(U[j, s >> (l - j)]) * np.exp(-2j * np.pi * 2 ** j * (s + .5) / 2 ** l) / (l - j) for j in range(l)) for l, s in J])
    e = np.eye(d)
    kinds["lacunary"] = np.array([sum(e[j % d] * np.exp(-2j * np.pi * 1.5 * 2 ** j * (s + .5) / 2 ** l) / (l - j) for j in range(l)) for l, s in J])
    kinds["lacunary*"] = np.conj(kinds["lacunary"])
    for nm, R in kinds.items():
        i, A, C = constants(R, z, h, c, L)
        worst = max(worst, C / (A * np.log(d + 1)))
        print("%-10s %4d %7.3f %7.3f %7.3f  %6.3f  %6.3f  %6.3f" % (nm, d, i, A, C, i / A, A / C, C / (A * np.log(d + 1))), flush=True)
print("largest C/(A log(d+1)) = %.3f" % worst)
