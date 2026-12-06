"""Monte-Carlo exploration: how often do loop saddles / double edges occur for the GEF? (numerical evidence only)"""
import sys, json
import numpy as np
from ms import poly_potential, gef_coeffs, find_critical_points, find_zeros, separatrices

def run(seed, K=160, B=5.0, inner=3.5):
    rng = np.random.default_rng(seed)
    c, xi = gef_coeffs(K, rng)
    P = poly_potential(c)
    box = (-B, B, -B, B)
    crit = find_critical_points(P, (-B, B), (-B, B), h=0.12)
    zeros = find_zeros(P, (-B - 0.5, B + 0.5), (-B - 0.5, B + 0.5))
    inner_crit = [c for c in crit if abs(c["z"].real) < inner and abs(c["z"].imag) < inner]
    seps = separatrices(P, crit, zeros, box)
    loops, pairs, conn = [], {}, []
    for it in seps:
        s = it["z"]
        if abs(s.real) > inner or abs(s.imag) > inner:
            continue
        e = [d[1] for d in it["desc"]]
        if e[0][0] == "zero" and e[1][0] == "zero":
            if e[0][1] == e[1][1]:
                loops.append((s, zeros[e[0][1]]))
            else:
                key = tuple(sorted((e[0][1], e[1][1])))
                pairs.setdefault(key, []).append(s)
        elif e[0][0] == "saddle" or e[1][0] == "saddle":
            conn.append(s)
    doubles = {k: v for k, v in pairs.items() if len(v) > 1}
    nsad = sum(1 for c in inner_crit if c["kind"] == "saddle")
    nmax = sum(1 for c in inner_crit if c["kind"] == "max")
    return dict(seed=seed, nsad=nsad, nmax=nmax, nzeros=len(zeros), loops=loops, doubles=doubles, conn=conn)

if __name__ == "__main__":
    s0, n = int(sys.argv[1]), int(sys.argv[2])
    tot = dict(nsad=0, nmax=0, loops=0, doubles=0, conn=0)
    for seed in range(s0, s0 + n):
        r = run(seed)
        tot["nsad"] += r["nsad"]; tot["nmax"] += r["nmax"]
        tot["loops"] += len(r["loops"]); tot["doubles"] += len(r["doubles"]); tot["conn"] += len(r["conn"])
        print(seed, r["nsad"], r["nmax"], "loops:", [(complex(round(a.real,3),round(a.imag,3))) for a,_ in r["loops"]],
              "doubles:", {k: [complex(round(z.real,3), round(z.imag,3)) for z in v] for k, v in r["doubles"].items()},
              "conn:", len(r["conn"]), flush=True)
    print("TOTAL", tot)
