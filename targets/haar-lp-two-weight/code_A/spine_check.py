"""Evidence only: testing constants for spine weights on [0,1).

Spine: J_k=[0,2^-k), rings R_k=[2^-k-1,2^-k), k=0..N-1, bottom J_N.
<v>_{J_k}=eta*alpha^k, <w>_{J_k}=theta^k with alpha*theta^(p-1)=1 (joint A_p saturated on the chain).
Weights are constant on each ring and on J_N.
Computes, at the top interval J_0 and at every J_k, the ratios
  B2: int_J (sum |D_I w|^2 chi_I)^{p/2} v / w(J)
  B3: int_J (sum |D_I v|^2 chi_I)^{p'/2} w / v(J)
  LT: int_J (sum (1/4)|D_I w|^2 <v>_I/<w>_I chi_I)^{p/(p-2)} w / v(J)
  B1: max <v>_I <w>_I^{p-1} over chain intervals
Only chain intervals J_k have nonzero jumps (weights are constant on rings and on J_N).
"""
import sys


def spine(N, p, alpha, eta=1.0):
    theta = alpha ** (-1.0 / (p - 1))
    av = [eta * alpha**k for k in range(N + 1)]
    aw = [theta**k for k in range(N + 1)]
    ring_v = [2 * av[k] - av[k + 1] for k in range(N)]
    ring_w = [2 * aw[k] - aw[k + 1] for k in range(N)]
    dv = [av[k + 1] - ring_v[k] for k in range(N)]
    dw = [aw[k + 1] - ring_w[k] for k in range(N)]
    pp = p / (p - 1)
    rp = p / (p - 2)
    # pieces: ring k (k<N) has length 2^-(k+1), and is inside J_0..J_k; bottom J_N inside J_0..J_{N-1}
    pieces = [(2.0 ** -(k + 1), ring_v[k], ring_w[k], k) for k in range(N)]
    pieces.append((2.0**-N, av[N], aw[N], N - 1))
    res = {"B1": max(av[k] * aw[k] ** (p - 1) for k in range(N + 1)), "B2": 0.0, "B3": 0.0, "LT": 0.0}
    for top in range(N):
        vJ = av[top] * 2.0**-top
        wJ = aw[top] * 2.0**-top
        b2 = b3 = lt = 0.0
        for (ln, vv, ww, deepest) in pieces:
            if deepest < top:
                continue
            s_w = sum(dw[j] ** 2 for j in range(top, deepest + 1))
            s_v = sum(dv[j] ** 2 for j in range(top, deepest + 1))
            s_lt = sum(0.25 * dw[j] ** 2 * av[j] / aw[j] for j in range(top, deepest + 1))
            b2 += ln * vv * s_w ** (p / 2)
            b3 += ln * ww * s_v ** (pp / 2)
            lt += ln * ww * s_lt**rp
        res["B2"] = max(res["B2"], b2 / wJ)
        res["B3"] = max(res["B3"], b3 / vJ)
        res["LT"] = max(res["LT"], lt / vJ)
    return res


if __name__ == "__main__":
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    for alpha in (2.0, 1.9, 1.5):
        print(f"p={p} alpha={alpha} (alpha=2: all v-mass at the bottom)")
        for N in (8, 16, 32, 64, 128):
            r = spine(N, p, alpha)
            print(f"  N={N:4d}  B1={r['B1']:.3g}  B2={r['B2']:.4g}  B3={r['B3']:.4g}  LT={r['LT']:.4g}")
