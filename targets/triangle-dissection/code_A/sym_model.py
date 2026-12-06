"""Symmetric sub-families of F_bary / F_unit, streamed to DIMACS and solved by the standalone CaDiCaL binary.

Modes (r = rotation by 120 degrees about the centre of Delta_s, sigma = reflection in its vertical axis):
  none : same model as sat_model.py
  c3_1 : the dissection is invariant under r, P_1 is r-invariant, all other pieces lie in r-orbits of size 3
         (n = 1 mod 3; for n = 7 this is the orbit structure 1+3+3).  Encoded by x_a = x_{r a} and
         u_g -> u_{r g} for g not in {id, r, r^2}.
  c3_0 : invariant under r, all pieces in orbits of size 3 (n = 0 mod 3): u_g -> u_{r g} for all g.
  m_1  : invariant under sigma, P_1 sigma-invariant, other pieces in sigma-orbits of size 2 (n odd).
usage: python3 sym_model.py s n unitmode symmode [timelimit_s]
"""
import sys
import os
import time
import subprocess
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
import kgrid as K
from sat_model import Model

CAD = "/tmp/cadical/build/cadical"


def sym_elements(s):
    r = (2, 6 * s, 0)                        # p -> R^2 p + (6s, 0)
    sigma = (7, 0, 0)                        # D6[7] = R F : swaps e1 and e2 (reflection in the line x = y)
    return r, sigma


def write_cnf(M, symmode, path):
    s = M.s
    r, sigma = sym_elements(s)
    N, G = M.N, M.G
    gidx = {g: i for i, g in enumerate(G)}
    pool = IDPool()
    x = [pool.id(("x", a)) for a in range(N)]
    u = [pool.id(("u", gi)) for gi in range(len(G))]
    clauses = []
    cover = [[] for _ in range(N)]
    idg = gidx[K.IDENT]
    for gi in range(len(G)):
        im = M.img[gi]
        for a in range(N):
            b = im[a]
            if b is None:
                clauses.append((-u[gi], -x[a]))
            else:
                if gi == idg:
                    z = x[a]
                else:
                    z = pool.id(("z", gi, a))
                    clauses.append((-z, u[gi]))
                    clauses.append((-z, x[a]))
                    clauses.append((z, -u[gi], -x[a]))
                cover[b].append(z)
    for b in range(N):
        lits = cover[b]
        clauses.append(tuple(lits))
        # sequential-counter at-most-one
        m = len(lits)
        if m > 1:
            sv = [pool.id(("s", b, i)) for i in range(m - 1)]
            clauses.append((-lits[0], sv[0]))
            for i in range(1, m - 1):
                clauses.append((-lits[i], sv[i]))
                clauses.append((-sv[i - 1], sv[i]))
                clauses.append((-lits[i], -sv[i - 1]))
            clauses.append((-lits[m - 1], -sv[m - 2]))
    for cl in CardEnc.equals(lits=x, bound=M.size, vpool=pool, encoding=EncType.seqcounter).clauses:
        clauses.append(tuple(cl))
    for cl in CardEnc.equals(lits=u, bound=M.n, vpool=pool, encoding=EncType.seqcounter).clauses:
        clauses.append(tuple(cl))
    clauses.append((u[idg],))

    def unit_image(h, a):
        return M.img[gidx[h]][a] if h in gidx else None

    if symmode == "none":
        clauses.append((x[M.corner_unit()],))
    elif symmode in ("c3_1", "c3_0", "m_1"):
        h = r if symmode.startswith("c3") else sigma
        hpow = [K.IDENT, h, K.gmul(h, h)] if symmode.startswith("c3") else [K.IDENT, h]
        if symmode in ("c3_1", "m_1"):
            for a in range(N):
                b = unit_image(h, a)
                assert b is not None
                clauses.append((-x[a], x[b]))
                clauses.append((x[a], -x[b]))
        else:
            clauses.append((x[M.corner_unit()],))
        for gi, g in enumerate(G):
            if symmode in ("c3_1", "m_1") and g in hpow:
                continue
            hg = K.gmul(h, g)
            j = gidx.get(hg)
            if j is None:
                clauses.append((-u[gi],))
            else:
                clauses.append((-u[gi], u[j]))
    else:
        raise ValueError(symmode)
    with open(path, "w") as f:
        f.write(f"p cnf {pool.top} {len(clauses)}\n")
        for cl in clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    return pool, x, u


def run(s, n, unitmode, symmode, tl=None, keep=False):
    M = Model(s, n, unitmode, verbose=True)
    path = f"/tmp/tri/sym_s{s}_n{n}_{unitmode}_{symmode}.cnf"
    t0 = time.time()
    pool, x, u = write_cnf(M, symmode, path)
    print(f"[cnf] {path} vars={pool.top} ({time.time()-t0:.1f}s)", flush=True)
    # CaDiCaL 3.x omits some variables from the printed witness unless --modelalllits=true
    cmd = [CAD, "-q", "--modelalllits=true", path]
    if tl:
        cmd = [CAD, "-q", "--modelalllits=true", "-t", str(int(tl)), path]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    out = p.stdout
    status = "UNKNOWN"
    for line in out.splitlines():
        if line.startswith("s "):
            status = line[2:].strip()
    print(f"[cadical] exit={p.returncode} status={status} time={dt:.1f}s", flush=True)
    sol = None
    if status == "SATISFIABLE":
        vals = set()
        for line in out.splitlines():
            if line.startswith("v "):
                for t in line[2:].split():
                    v = int(t)
                    if v > 0:
                        vals.add(v)
        Sset = [a for a in range(M.N) if x[a] in vals]
        Fset = [M.G[gi] for gi in range(len(M.G)) if u[gi] in vals]
        sol = (Sset, Fset)
    if not keep:
        os.remove(path)
    return M, status, sol


if __name__ == "__main__":
    import json
    from sat_model import solution_record
    s, n, unitmode, symmode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else None
    M, status, sol = run(s, n, unitmode, symmode, tl)
    with open("sym_log.txt", "a") as f:
        f.write(f"s={s} n={n} {unitmode} {symmode} tl={tl}: {status}\n")
    if sol:
        rec = solution_record(M, sol)
        fn = f"sol_s{s}_n{n}_{unitmode}_{symmode}.json"
        json.dump(rec, open(fn, "w"))
        print("saved", fn)
