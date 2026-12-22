# Curated by Paata Ivanisvili
"""Lukic's sequence alpha_n=(1+(-1)^n)/(3(n+1)^{1/4}): H for the multiplicities (2,1), and for the simple weight (1,1) and for (2,1) with (S-1)^2 alpha in l^4."""
import numpy as np
from audit_circle import H_int, Qf
for n in (250, 500, 1000, 2000, 4000):
    k = np.arange(n); r = (k + 1.0) ** -0.25; a = (1 + (-1.0) ** k) * r / 3; b = r / 3
    print(n, "Lukic (2,1): %.5f" % H_int(a, [0, 0, np.pi], 1 << 14), " beta^(1) only, (2,1): %.5f" % H_int(b, [0, 0, np.pi], 1 << 14), " (1,1): %.5f" % H_int(a, [0, np.pi], 1 << 14))
print("predicted slopes per factor 2: (2,1): %.5f ; (1,1): %.5f" % (16 / 81 * np.log(2), 2 * 4 / 81 * np.log(2)))
