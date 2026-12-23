# One scale of Section 5: sup over N of |mean of e^(n)(+k l)| (future) and values of the mean of e^(n)(-k l) at N l = 1, 2 (past).
import numpy as np
h = lambda r: (1 - (2 * r * r + 2 * r + 1) * np.exp(-2 * r)) / r
for n in (4, 8, 16, 32, 64, 128, 256, 512):
    s = (np.arange(1, n + 1) - .5) / n; b = -1 / np.tan(np.pi * s); v = np.exp(-2j * np.pi * s)
    M = np.conj(v)[:, None] * v[None, :] + 1 / (n - 1); np.fill_diagonal(M, 0)
    dif = b[:, None] - b[None, :]; l = 1e-7
    def mean(N, sg):
        y = sg * l * dif; np.fill_diagonal(y, 1.0)
        D = np.expm1(1j * N * y) / np.expm1(1j * y) / N; np.fill_diagonal(D, 0)
        return (M * D).sum() / n ** 2
    grid = np.unique(np.round(np.exp(np.linspace(0, np.log(3e3 / l), 260))).astype(np.int64))
    fut = max(abs(mean(int(N), 1)) for N in grid)
    print("n=%d  ||M||=%.4f  sup_N|future|=%.4f (n*sup=%.2f)  past at Nl=1,2: %.4f %.4f  (h: %.4f %.4f)" % (n, np.linalg.norm(M / n, 2), fut, n * fut, mean(round(1 / l), -1).real, mean(round(2 / l), -1).real, h(1), h(2)))
