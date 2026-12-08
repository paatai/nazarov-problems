"""Paper audit 2: is the derivative of T(f) = f*O_f (O_f outer, |O_f| = min(1, s/|f|)) self-adjoint for the real
inner product Re<.,.> on H^2?  ("What does not work", item (3).)  Evidence only; single-threaded; a few seconds.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np

rng = np.random.default_rng(7)
M = 2**14
th = 2 * np.pi * np.arange(M) / M
z = np.exp(1j * th)


def analytic_completion(u):
    c = np.fft.fft(u) / M
    c[M // 2:] = 0
    c[1:M // 2] *= 2
    c[0] = c[0].real
    return np.fft.ifft(c) * M


def T(f, s):
    logw = np.log(np.minimum(1.0, s / np.maximum(np.abs(f), 1e-300)))
    return f * np.exp(analytic_completion(logw))


def Pplus(u):
    c = np.fft.fft(u) / M
    c[M // 2:] = 0
    return np.fft.ifft(c) * M


def ip(u, v):
    return np.mean(u * np.conj(v))


for trial in range(4):
    d = 6
    f = np.polyval((rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1))[::-1], z)
    s = np.quantile(np.abs(f), 0.6)          # |f| > s on 40% of the circle
    h = np.polyval((rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1))[::-1], z)
    k = np.polyval((rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1))[::-1], z)
    e = 1e-6
    Dh = (T(f + e * h, s) - T(f - e * h, s)) / (2 * e)
    Dk = (T(f + e * k, s) - T(f - e * k, s)) / (2 * e)
    a1 = np.real(ip(Pplus(Dh), k))
    a2 = np.real(ip(h, Pplus(Dk)))
    leak = np.linalg.norm(Dh - Pplus(Dh)) / np.linalg.norm(Dh)
    print(f"trial {trial}: Re<T'h,k> = {a1:+.6f}   Re<h,T'k> = {a2:+.6f}   rel.asym = {abs(a1-a2)/max(abs(a1),abs(a2)):.3e}"
          f"   (anti-analytic leakage of T'h: {leak:.1e})")
