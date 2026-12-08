"""Is the derivative of the analytic truncation T(f) = f*O_f self-adjoint on H^2?

O_f is the outer function with |O_f| = min(1, s/|f|) on T and O_f(0) > 0. If T were the gradient of a
functional on the real Hilbert space (H^2, Re<.,.>), its derivative would satisfy
Re<DT(f)[h], k> = Re<h, DT(f)[k]>. Metric projections onto closed convex sets are such gradients.
Single-threaded numpy (FFT only). Run: python3 analytic_truncation_symmetry.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

M = 4096
theta = 2 * np.pi * np.arange(M) / M
z = np.exp(1j * theta)
s = 1.0


def analytic_completion(u):
    """Boundary values of the analytic function with real part u and imaginary part 0 at the origin."""
    c = np.fft.fft(u) / M
    c[1 : M // 2] *= 2
    c[M // 2 :] = 0
    return np.fft.ifft(c) * M


def T(f):
    w = np.minimum(1.0, s / np.abs(f))
    return f * np.exp(analytic_completion(np.log(w)))


def ip(u, v):
    return np.mean(u * np.conj(v))


def poly(coeffs):
    return sum(c * z**n for n, c in enumerate(coeffs))


rng = np.random.default_rng(0)
f = poly([1.2, 0.9, 0.4j])
print(f"measure of {{|f| > s}}: {np.mean(np.abs(f) > s):.3f}")
eps = 1e-6
worst = 0.0
for trial in range(6):
    h = poly(rng.normal(size=5) + 1j * rng.normal(size=5))
    k = poly(rng.normal(size=5) + 1j * rng.normal(size=5))
    DTh = (T(f + eps * h) - T(f - eps * h)) / (2 * eps)
    DTk = (T(f + eps * k) - T(f - eps * k)) / (2 * eps)
    a, b = ip(DTh, k).real, ip(h, DTk).real
    rel = abs(a - b) / max(abs(a), abs(b))
    worst = max(worst, rel)
    print(f"trial {trial}: Re<DT h,k> = {a:+.6f}, Re<h,DT k> = {b:+.6f}, relative asymmetry {rel:.3e}")

f0 = poly([0.5, 0.3])
h = poly([0.2, 0.1j, 0.3])
k = poly([0.1j, 0.4, -0.2])
DTh = (T(f0 + eps * h) - T(f0 - eps * h)) / (2 * eps)
DTk = (T(f0 + eps * k) - T(f0 - eps * k)) / (2 * eps)
print(f"control (|f| < s everywhere, T = identity near f): asymmetry {abs(ip(DTh, k).real - ip(h, DTk).real):.2e}")
print(f"largest relative asymmetry with |f| > s on a set of positive measure: {worst:.3e}")
