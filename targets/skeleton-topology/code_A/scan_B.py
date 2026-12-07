"""Directed random search for a conjugation-symmetric loop saddle.
Base: zeros sqrt(pi)(k+i(j+1/2)) (real axis = ridge line). Remove the pairs at k*sqrt(pi) +- i sqrt(pi)/2, k in KREM,
add real zeros and conjugate pairs.  A real saddle with w>1 has vertical descending separatrices delta, conj(delta);
if delta ends at a REAL zero, the saddle is a loop saddle (by symmetry).  Evidence only."""
import numpy as np, sys, json
from lattice_model import Model, SP

C0 = 0.5j * SP


def real_critical(m, x0, x1, n=3000):
    x = np.linspace(x0, x1, n)
    G, w = m.G(x + 0j)
    g = G.real
    zs = m.zeros_near(abs(x1) + abs(x0) + 5)
    rz = np.sort(zs[np.abs(zs.imag) < 1e-12].real)
    out = []
    for i in range(n - 1):
        if g[i] == 0 or g[i] * g[i + 1] < 0:
            a, b = x[i], x[i + 1]
            if rz.size and np.min(np.abs(rz - 0.5 * (a + b))) < 2 * (x[1] - x[0]):
                continue  # sign change across a pole of G (a real zero of g)
            ga = m.G(a + 0j)[0].real
            for _ in range(60):
                c = 0.5 * (a + b)
                gc = m.G(c + 0j)[0].real
                if ga * gc <= 0:
                    b = c
                else:
                    a, ga = c, gc
            c = 0.5 * (a + b)
            _, wc = m.G(c + 0j)
            wc = wc.real
            typ = 'max' if abs(wc) < 1 else ('saddle_v' if wc > 1 else 'saddle_h')
            out.append((c, typ, wc))
    return out, rz


def evaluate(params, verbose=False, window=(-4.0, 6.0)):
    r1, r2, bx, by = params
    remove = []
    for k in (0, 1):
        remove += [k * SP + 0.5j * SP, k * SP - 0.5j * SP]
    add = [r1, r2, bx + 1j * by, bx - 1j * by]
    m = Model(c=C0, add=add, remove=remove)
    crit, rz = real_critical(m, *window)
    zeros = m.zeros_near(12.0, center=1.0)
    res = []
    for (x, typ, w) in crit:
        if typ != 'saddle_v':
            continue
        s = x + 0j
        z0 = s + 1e-5j
        hit, zend, path = m.trace(z0, sign=-1, zeros=zeros, smax=40)
        endpoint = hit[1] if hit else None
        loop = endpoint is not None and abs(endpoint.imag) < 1e-9
        res.append((x, w, endpoint, loop, path))
        if verbose:
            print("   saddle_v at %.4f w=%.4f -> %s %s" % (x, w, endpoint, "LOOP" if loop else ""))
    if verbose:
        print("   real crit:", [(round(c[0], 4), c[1]) for c in crit])
        print("   real zeros:", np.round(rz[(rz > window[0]) & (rz < window[1])], 4))
    return res, m


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    ntr = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    found = []
    for it in range(ntr):
        p = [rng.uniform(-1.5, 3.3), rng.uniform(-1.5, 3.3), rng.uniform(-1.0, 3.0), rng.uniform(0.25, 2.2)]
        try:
            res, _ = evaluate(p)
        except Exception as e:
            continue
        for (x, w, e, loop, path) in res:
            if loop:
                found.append((p, x, w, e))
                print("LOOP", it, np.round(p, 4), "s=%.4f w=%.3f end=%s" % (x, w, e), flush=True)
    print("done; loops found:", len(found))
