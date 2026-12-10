"""Exact re-verification of a shipped plain-text certificate, without any LP (constructor B).

    python3 verify_certificate.py cert_inside_L128_g16_h1.txt
    python3 verify_certificate.py cert_cross_L128_g16_h1.txt

Re-reads V and w_int, rebuilds w = w_int / 2^K / (T / 2^E), and runs the exact integer check of every admissible
lattice-corner square (certify_dual.max_violation_int; inside mode: squares in V touching dV; crossing mode: all
squares not inside int V, on a grid padded by a non-V margin wider than V).  Prints the exact rational lower bound
sum(w) and the margin sum(w) - |V|.  Exit code 0 iff the certificate is valid and sum(w) > |V|."""
import sys, json
from fractions import Fraction
import numpy as np
import certify_dual as D
from crosscheck_certificate import load_cert

if __name__ == "__main__":
    V, w_int, info = load_cert(sys.argv[1])
    K, E, T, inside = info["K"], info["E"], info["T"], info.get("inside", True)
    assert V.shape == w_int.shape and (w_int >= 0).all() and (w_int[~V] == 0).all()
    Vc, wc = V, w_int
    if not inside:
        k = max(V.shape) + 2
        Vc = np.zeros((V.shape[0] + 2 * k, V.shape[1] + 2 * k), bool); Vc[k:-k, k:-k] = V
        wc = np.zeros(Vc.shape, np.int64); wc[k:-k, k:-k] = w_int
    ok, worst = D.max_violation_int(Vc, wc, T, K, E, inside=inside)
    area = int(V.sum())
    LB = Fraction(sum(int(v) for v in w_int.ravel()), 1 << K) / Fraction(T, 1 << E)
    valid = bool(ok and LB > area)
    print(json.dumps(dict(file=sys.argv[1], mode="inside" if inside else "crossing", all_constraints_exact=bool(ok),
                          worst_scaled=worst, area=area, sum_w=f"{LB.numerator}/{LB.denominator}",
                          margin=float(LB - area), valid=valid)))
    sys.exit(0 if valid else 1)
