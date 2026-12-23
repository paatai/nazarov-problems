# Curated by Paata Ivanisvili
# Remark 5.3(d), d=2: is there a non-negative measure sigma_0 on the circle whose autocorrelation is c|sin d|^{s-2}?
# Try the symmetric choice hat sigma_0(n) = sqrt(a_n), a_n = Fourier coefficients of |sin d|^{s-2} (n even, > 0).
import numpy as np
from scipy.special import gammaln
def minimum(s, N=2**16):
    b = s - 2.0
    n = np.arange(2, N, 2)
    # int_0^{2pi} |sin d|^b cos(n d) dd = 2 pi 2^{-b} Gamma(1+b) cos(n pi/2) (-1)^{n/2} / (Gamma(1+(b+n)/2)Gamma(1+(b-n)/2)),
    # for b in (-1,0) positive; use the reflection formula: = 2^{1-b} Gamma(1+b) sin(-pi b/2)... computed as below
    # a_n / a_0 = prod_{k=0}^{n/2-1} (k - b/2)/(k + 1 + b/2)
    k = np.arange(0, N // 2)
    logr = np.cumsum(np.log((k - b / 2) / (k + 1 + b / 2)))
    a = np.exp(logr[: len(n)])             # a_n/a_0 for n = 2,4,...
    x = np.linspace(0, np.pi, 4001)
    # Cesaro (Fejer) means keep positivity if the limit is positive
    w = 1 - n / N
    sig = 1 + 2 * (np.sqrt(a) * w) @ np.cos(np.outer(n, x))
    j = np.argmin(sig)
    return sig.min(), x[j]
for s in (1.05, 1.2, 1.5, 1.8, 1.95):
    m, at = minimum(s)
    print(f"s={s}: min of sigma_0 (normalized mean 1) = {m:.4f} at angle {at:.3f}")
