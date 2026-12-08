"""Hostile-audit special case (evidence only): mu = sigma_1 + M sigma_R in R^3
(normalised surface measures of concentric spheres of radii 1 < R/2), centre p = 0, cluster
C = unit sphere, gap (1, R).  Trace of the pairing identity of Prop. 3.2:

   tr <R(f_k mu),1>  =  -1/2 E(sigma_1) - tr N,   tr N = M * ∫∫ K(y-x).y dsigma_R(x) dsigma_1(y).

For y on S(0,1), x on S(0,R): (y-x).y/|y-x|^{s+1} = (1-Rc)/(1+R^2-2Rc)^{(s+1)/2}, c = cos(angle)
uniform on [-1,1] (d=3).  E(sigma_1) = ∫_0^2 t^{1-s} (t/2) dt = 2^{2-s}/(3-s).
Expected: tr N > 0 for s < d-1 = 2 (far shell is anti-confining, (K3)/div K > 0), = 0 for s = 2
(Newton's shell theorem), < 0 for s > 2.  For s < 2 the trace is < 0 for every M > 0, so no such
two-shell measure balances, consistent with Thm 5.1 (isotropic cluster) and Cor. 6.2.
Also compares |tr N| with the Thm 4.1 bound  2 * s 2^{s+1} * I(0,R) * ∫|y-m|^2  (I = M R^{-s-1}).
"""
import numpy as np
from scipy import integrate

for s in [1.2, 1.5, 1.9, 2.0, 2.5]:
    for R in [3.0, 10.0, 100.0]:
        val = 0.5 * integrate.quad(lambda c: (1 - R * c) / (1 + R * R - 2 * R * c) ** ((s + 1) / 2), -1, 1,
                                   epsabs=1e-14, epsrel=1e-12)[0]
        E1 = 2 ** (2 - s) / (3 - s)
        bound = 2 * s * 2 ** (s + 1) * R ** (-s - 1) * 1.0  # per unit M, ∫|y|^2 dsigma_1 = 1
        # leading term tr(A M): M = I/3, A = R^{-s-1}(1-(s+1)/3) I per unit far mass -> (2-s)/3
        print("s=%.1f R=%6.1f  trN/M=% .3e  R^{s+1}trN/M=% .5f (limit (2-s)/3=% .5f)  -E/2=% .4f  |trN|/(M*bound)=%.3e"
              % (s, R, val, val * R ** (s + 1), (2 - s) / 3, -0.5 * E1, abs(val) / bound))
