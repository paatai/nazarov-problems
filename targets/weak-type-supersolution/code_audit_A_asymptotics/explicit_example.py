# Curated by Paata Ivanisvili
"""Audit check of the meaning of the dynamic program: explicit weights and functions.

The policy found by dp_original.c is expanded into a finite dyadic tree.  The weight omega, the function phi and the signs eps_J are written down on the
leaves, and everything is recomputed from the definitions with rational numbers: [omega]_{A_1} = max_J <omega>_J / min_J omega over ALL dyadic J, phi has the
mean 0, T phi = sum eps_J (phi,h_J) h_J from the averages of phi, and the ratio  omega{T phi >= 1} / <|phi| omega>, a lower bound of C(Q).
usage: python3 explicit_example.py Q S N depth    (needs the binary DP=/path/dp_original)
"""
import os
import subprocess
import sys
from fractions import Fraction as Fr

import numpy as np

Q, S, N, DEPTH = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
DP = os.environ.get("DP", "/tmp/dpt2")
out = subprocess.run([DP, str(Q), str(S), str(N), str(S)], env=dict(os.environ, DUMP="/tmp/policy.bin"), capture_output=True, text=True).stdout.strip()
raw = np.fromfile("/tmp/policy.bin", dtype=np.int32)
S_, P, EX, N_ = (int(t) for t in raw[:4])
code = raw[4:].reshape(S + 1, P, P)
w_of = [Fr(1) + Fr(s * (Q - 1), S) for s in range(2 * S + 1)]
E = 7                                                            # phi is put on a piece of relative size 2^-E at terminal nodes
leaves = []                                                      # (depth, omega, phi) in order; eps by node index
eps = {}


def emit(d, om, ph):
    leaves.append((d, om, ph))


def terminal(d, idx, x, w, m):
    """phi has mean x, omega mean w and minimum m: omega = m, phi = x 2^E on the first piece of size 2^-E, omega constant and phi = 0 elsewhere.
    All signs such that T phi moves to y + |x| off the small piece."""
    c = (w - m * Fr(1, 2 ** E)) / (1 - Fr(1, 2 ** E))
    sgn = -1 if x >= 0 else 1
    j = idx
    for i in range(E):
        eps[(d + i, j)] = sgn
        j *= 2
    emit(d + E, m, x * 2 ** E)
    for i in range(E - 1, -1, -1):
        emit(d + i + 1, c, Fr(0))


def expand(d, idx, x, p, s, scale):
    """x = N phi, p = N (1-psi) (integers), omega has mean scale*w_s and minimum scale"""
    w, m = scale * w_of[s], scale
    ax, sx = abs(x), (1 if x >= 0 else -1)
    cd = int(code[s, ax, p - 1]) if (ax < p <= P and ax < P) else 0
    if ax >= p or cd == 0 or d >= DEPTH:
        terminal(d, idx, Fr(x, N), w, m)
        return
    e = 1 if cd & (1 << 30) else -1
    D, X = (cd >> 16) & 0xFFF, (cd & 0xFFFF) - P - EX
    # state (ax,p,s) -> (ax+X, p-eX, s+D), (ax-X, p+eX, s-D); reflect if x < 0: phi -> -phi, eps -> -eps
    eps[(d, idx)] = e * sx if X != 0 else 1
    sp, sc = (s + D, scale) if s + D <= S else (S, scale * w_of[s + D] / Q)
    expand(d + 1, 2 * idx, sx * (ax + X), p - e * X, sp, sc)
    expand(d + 1, 2 * idx + 1, sx * (ax - X), p + e * X, s - D, scale)


sys.setrecursionlimit(10000)
expand(0, 0, 0, N, S, Fr(1))
# recompute from the leaves
nodes = {}
pos = Fr(0)
data = []
for d, om, ph in leaves:
    i = pos * 2 ** d
    assert i.denominator == 1
    data.append((d, int(i), om, ph)); pos += Fr(1, 2 ** d)
assert pos == 1
for d, i, om, ph in data:
    nodes[(d, i)] = (om, om, ph, om * abs(ph))                   # mean of omega, minimum, mean of phi, mean of |phi| omega
dmax = max(d for d, *_ in data)
for d in range(dmax - 1, -1, -1):
    for (dd, i) in [k for k in nodes if k[0] == d + 1 and k[1] % 2 == 0]:
        a, b = nodes[(d + 1, i)], nodes[(d + 1, i + 1)]
        nodes[(d, i // 2)] = ((a[0] + b[0]) / 2, min(a[1], b[1]), (a[2] + b[2]) / 2, (a[3] + b[3]) / 2)
A1 = max(v[0] / v[1] for v in nodes.values())
level, stack = Fr(0), [(0, 0, Fr(0))]
while stack:                                                     # T phi = sum over ancestors of eps_J * (mean of phi on the half - mean on J)
    d, i, t = stack.pop()
    if (d + 1, 2 * i) in nodes:
        f = nodes[(d, i)][2]
        for j in (0, 1):
            stack.append((d + 1, 2 * i + j, t + eps.get((d, i), 1) * (nodes[(d + 1, 2 * i + j)][2] - f)))
    elif t >= 1:
        level += nodes[(d, i)][0] / 2 ** d
r = nodes[(0, 0)]
print(out)
print("tree: %d leaves, depth %d; mean of phi = %s, <omega> = %s, min omega = %s, [omega]_A1 = %s = %.6f (Q = %d)" % (len(leaves), dmax, r[2], r[0], r[1], A1, float(A1), Q))
print("omega{T phi >= 1} = %.6f, <|phi| omega> = %.6f, ratio = %.4f, ratio/Q = %.5f" % (float(level), float(r[3]), float(level / r[3]), float(level / r[3] / Q)))
