# Curated by Paata Ivanisvili
# Abstract laminar families for the audit of constructor_A2.md. Numerical evidence only.
# A node Q has a relative volume, children covering at most half of it (condition (S)), and a remainder on
# which u is a step function. The best v for given bounds v(Q) <= c_Q |Q| is found exactly (greedy LP).
import numpy as np

class Node:
    __slots__ = ("vol", "kids", "atoms", "uQ", "mass", "parent", "depth", "x")

def build(rng, vol, dens, depth, params):
    """vol: volume, dens: target average of u. Splits the mass between children and remainder."""
    q = Node(); q.vol = vol; q.kids = []; q.parent = None; q.depth = depth; q.x = None
    mass = vol * dens
    kidmass = 0.0; kidvol = 0.0
    if depth > 0:
        k = rng.integers(1, params["kmax"] + 1)
        frac = rng.uniform(0.02, 0.5) if rng.random() < params["thin"] else rng.uniform(0.3, 0.5)
        w = rng.dirichlet(np.ones(k)); m = rng.dirichlet(np.ones(k))
        keep = rng.choice(params["keep"])
        for a, b in zip(w, m):
            v = max(frac * a, 1e-6) * vol; mm = max(keep * b, 1e-9) * mass
            c = build(rng, v, mm / v, depth - 1, params); c.parent = q; q.kids.append(c)
            kidmass += mm; kidvol += v
    rem_v = vol - kidvol; rem_m = max(mass - kidmass, 0.0)
    n = rng.integers(1, 4)                       # step function on the remainder
    h = np.exp(rng.normal(0, params["spread"], n)); s = rng.dirichlet(np.ones(n)) * rem_v
    tot = (h * s).sum()
    q.atoms = [(sv, hv * rem_m / tot if tot > 0 else 0.0) for sv, hv in zip(s, h)]
    q.mass = kidmass + rem_m; q.uQ = q.mass / vol
    return q

def nodes(q):
    out = [q]
    for c in q.kids: out += nodes(c)
    return out

def steps(q):
    """all (volume, value) pairs of u on Q"""
    out = list(q.atoms)
    for c in q.kids: out += steps(c)
    return out

def best_v(root, c, p):
    """max of int (sum_Q u_Q 1_Q)^p v subject to v(Q) <= c[Q]|Q|; returns (value, dict of v(Q))"""
    seg = {}
    def rec(q, A):
        A1 = A + q.uQ; L = []
        for k in q.kids: L += rec(k, A1)
        L.sort(key=lambda t: -t[0])
        cap = c[q] * q.vol; out = []; used = 0.0
        for g, m, who in L:
            if used >= cap: break
            t = min(m, cap - used); out.append((g, t, who)); used += t
        if used < cap: out.append((A1 ** p, cap - used, q))
        return out
    L = rec(root, 0.0)
    val = sum(g * m for g, m, _ in L)
    own = {}
    for g, m, who in L: own[who] = own.get(who, 0.0) + m
    vm = {}
    def tot(q):
        s = own.get(q, 0.0) + sum(tot(k) for k in q.kids); vm[q] = s; return s
    tot(root)
    return val, vm
