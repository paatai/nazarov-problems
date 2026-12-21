"""Paired comparison of the d=80 runs at 6 and 12 points per correlation length (same seeds)."""
import numpy as np

MC = '/tmp/avl_audit/mc'
D = 80
rng = np.random.default_rng(5)


def boot_sd(f, a, B=1000):
    n = len(a)
    return np.std([f(a[rng.integers(0, n, n)]) for _ in range(B)])


def var_n(a):
    return a[:, 0].var(ddof=1) / D


hi = {}
for b in (1, 2):
    lo = np.loadtxt(f'{MC}/b{b}_d80.txt')
    h = np.loadtxt(f'{MC}/hi_b{b}_d80.txt')
    hi[b] = h
    ratio = h[:, 1].var(ddof=1) / h[:, 0].var(ddof=1)
    print(f'b={b} ppl12: VarN/d {var_n(h):.4f} ({boot_sd(var_n, h):.4f})  VarNt/VarN {ratio:.3f}  '
          f'Var(2N-Nt) {(2 * h[:, 0] - h[:, 1]).var(ddof=1):.3f}  VarN4/d {h[:, 2].var(ddof=1) / D:.3f}')
    diff = h[:, 0] - lo[:, 0]
    n = len(lo)
    dv = lambda idx: var_n(lo[idx]) - var_n(h[idx])
    sd = np.std([dv(rng.integers(0, n, n)) for _ in range(1000)])
    print(f'      N(12)-N(6): mean {diff.mean():.3f}, P(!=0) {np.mean(diff != 0):.3f};  '
          f'VarN/d(6) - VarN/d(12) = {dv(np.arange(n)):.4f} +- {sd:.4f}')

r = hi[2][:, 0].var(ddof=1) / hi[1][:, 0].var(ddof=1)
rs = [hi[2][rng.integers(0, 3000, 3000), 0].var(ddof=1) / hi[1][rng.integers(0, 3000, 3000), 0].var(ddof=1)
      for _ in range(1000)]
print(f'VarN(b=2)/VarN(b=1), ppl12: {r:.3f} +- {np.std(rs):.3f} (sqrt 2 = 1.414)')
print(f'implied sigma^2_BF(2): b=1 {var_n(hi[1]) / np.pi ** 2:.4f}, b=2 {var_n(hi[2]) / (np.pi ** 2 * np.sqrt(2)):.4f}')
