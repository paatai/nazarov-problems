"""Sanity checks for elementary identities used in blind_reconstruction_C2.md.

1. Kernel estimate |k(w1)-k(w2)| <= 3|w1-w2|/min(|w1|,|w2|)^2 for k in {K, conj K, C, conj C}.
2. Twist identities: K(e^{it} w) = e^{-3it} K(w), K(conj w) = conj K(w), K(r w) = K(w)/r.
3. Commutator of z -> a_i (z - c_i) + c_i is a translation of length |(1-a1)(1-a2)(c1-c2)|.
4. Interval example (Hilbert kernel, E=[0,1], two halves): h(x)=log(x/(1-x)) solves h = F + h o sigma,
   and the cylinder sum Psi_{1^n}(x) is unbounded as x -> 2^{-n} from below.
"""
import cmath
import math
import random

random.seed(20261209)
out = []


def K(w):
    return w.conjugate() / w**2


kernels = {
    "K": K,
    "conjK": lambda w: K(w).conjugate(),
    "C": lambda w: 1 / w,
    "conjC": lambda w: (1 / w).conjugate(),
}

N = 200000
for name, k in kernels.items():
    worst = 0.0
    for _ in range(N):
        w1 = complex(random.gauss(0, 1), random.gauss(0, 1))
        if random.random() < 0.5:
            w2 = w1 + complex(random.gauss(0, 1), random.gauss(0, 1)) * 10 ** random.uniform(-6, 0)
        else:
            w2 = complex(random.gauss(0, 1), random.gauss(0, 1))
        if min(abs(w1), abs(w2)) < 1e-9:
            continue
        lhs = abs(k(w1) - k(w2))
        rhs = 3 * abs(w1 - w2) / min(abs(w1), abs(w2)) ** 2
        worst = max(worst, lhs / rhs)
    out.append(
        f"kernel estimate {name}: max lhs/rhs over {N} samples = {worst:.12f} (must be <= 1; "
        "the constant 3 is sharp for K, conj K: |DK(w)| = 3/|w|^2)"
    )

err = 0.0
for _ in range(10000):
    w = complex(random.gauss(0, 1), random.gauss(0, 1))
    t = random.uniform(0, 2 * math.pi)
    r = random.uniform(0.01, 1)
    err = max(err, abs(K(cmath.exp(1j * t) * w) - cmath.exp(-3j * t) * K(w)))
    err = max(err, abs(K(w.conjugate()) - K(w).conjugate()))
    err = max(err, abs(K(r * w) - K(w) / r) * r)
out.append(f"twist identities: max error = {err:.3e}")

err = 0.0
for _ in range(10000):
    a1 = complex(random.gauss(0, 1), random.gauss(0, 1))
    a2 = complex(random.gauss(0, 1), random.gauss(0, 1))
    c1 = complex(random.gauss(0, 1), random.gauss(0, 1))
    c2 = complex(random.gauss(0, 1), random.gauss(0, 1))

    def g(a, c):
        return lambda z: a * (z - c) + c

    def ginv(a, c):
        return lambda z: (z - c) / a + c

    comm = lambda z: g(a1, c1)(g(a2, c2)(ginv(a1, c1)(ginv(a2, c2)(z))))
    z0, z1 = complex(0.3, -0.7), complex(-1.1, 0.4)
    t0, t1 = comm(z0) - z0, comm(z1) - z1
    scale = 1 + abs(t0)
    err = max(err, abs(t0 - t1) / scale)
    err = max(err, abs(abs(t0) - abs((1 - a1) * (1 - a2) * (c1 - c2))) / scale)
out.append(f"commutator is translation by |(1-a1)(1-a2)(c1-c2)|: max rel. error = {err:.3e}")


def h(x):
    return math.log(x / (1 - x))


def F(x):
    if x < 0.5:
        return math.log((0.5 - x) / (1 - x))
    return math.log(x / (x - 0.5))


def sigma(x):
    return 2 * x if x < 0.5 else 2 * x - 1


err = 0.0
for _ in range(10000):
    x = random.uniform(1e-6, 1 - 1e-6)
    if abs(x - 0.5) < 1e-6:
        continue
    err = max(err, abs(h(x) - F(x) - h(sigma(x))))
out.append(f"interval example: max |h - F - h o sigma| = {err:.3e}")

for n in (1, 3, 6):
    vals = []
    for d in (1e-2, 1e-4, 1e-8):
        x = 2.0 ** (-n) * (1 - d)
        vals.append(math.log((2.0 ** (-n) - x) / (1 - x)))
    out.append(
        f"interval example: Psi_(1^{n})(x) at x = 2^-{n}(1-d), d = 1e-2, 1e-4, 1e-8: "
        + ", ".join(f"{v:.3f}" for v in vals)
    )

text = "\n".join(out) + "\n"
print(text, end="")
with open(__file__.replace("checks.py", "checks.txt"), "w") as f:
    f.write(text)
