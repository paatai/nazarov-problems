"""Sanity check: direct Phi(j^N k) vs the asymptotic formula
Phi(j^N k) ~ f(v_j)(lam^N-1)/(lam-1) + lam^N [ sum_m lam^{-m}(f(S_j^m p)-f(v_j)) + f(p) ],  p = S_k v_j."""
import numpy as np
from phi_fixed import phi, apply, fixed_point
from theta_irrational import make_maps, f_with_err

maps = make_maps()
j, k = 0, 1
lam = np.exp(-3j * maps[j][1])
vj = fixed_point(maps, [j]); p = apply(maps[k], vj)
fv, _ = f_with_err(maps, vj, j, 7); fp, _ = f_with_err(maps, p, k, 7)
S = 0j; q = p
for m in range(1, 40):
    q = apply(maps[j], q); fq, _ = f_with_err(maps, q, j, 7); S += lam ** (-m) * (fq - fv)
for N in (10, 20, 43):
    v, val, err = phi(maps, [j] * N + [k], depth=6)
    asym = fv * (lam ** N - 1) / (lam - 1) + lam ** N * (S + fp)
    print(f"N={N}: direct Phi={val:.6f} (err<={err:.1e})  asymptotic={asym:.6f}  |1-Lambda_w|={abs(1 - lam ** (N + 1)):.3f}")

# exact symbolic identity Phi(w) = sum_l Lambda_{w|l} f(sigma^l v_w), evaluated in O(1)-scale coordinates
def phi_symbolic(maps, w, depth=7):
    lamj = [np.exp(-3j * m[1]) for m in maps]  # rotations only
    tot, tw = 0j, 1.0 + 0j
    for l in range(len(w)):
        rot = w[l:] + w[:l]
        x = fixed_point(maps, rot)
        fx, _ = f_with_err(maps, x, rot[0], depth)
        tot += tw * fx
        tw *= lamj[w[l]]
    return tot
for N in (10, 20, 43, 85):
    w = [j] * N + [k]
    asym = fv * (lam ** N - 1) / (lam - 1) + lam ** N * (S + fp)
    print(f"N={N}: symbolic Phi={phi_symbolic(maps, w):.6f}  asymptotic={asym:.6f}  |1-Lambda_w|={abs(1 - lam ** (N + 1)):.4f}  Theta=lam^-1 Xi={(S + fp - fv) / lam:.6f}")
