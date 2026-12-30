# Curated by Paata Ivanisvili
# A9, 9.3: the reduction to d=8, floating point test: smallest reserve of max_k J_k+max(A,D)-(right side of (9.5)) for several d, with the region of that d;
# monotonicity of both sides in d at random points; the two numerical facts used for N_d.
import numpy as np
from math import sqrt, pi, lgamma, exp
from scipy.optimize import minimize
N = 2500; ph = (np.arange(N) + .5)/N*pi/2; S, C = np.sin(ph), np.cos(ph); KS = np.linspace(0, 1, 21); mu = np.linspace(0, .4, 4001); g = lambda d: exp(lgamma(d/2) - lgamma((d + 1)/2))/sqrt(pi); rng = np.random.default_rng(2)
def sides(c, t, y, h, d, reg=1):
    n = d - 1; th = t*y; m = h*t*sqrt(1 - y*y); P = lambda x: np.sqrt(np.maximum(0, x)); I = lambda f: .5*f.mean(-1)*pi/2; k = KS[:, None]
    J = I(np.maximum(t*C, k*th*C + P((1 - th + k*th*(y - t) - k*k*m*m)*S*S - (th - k*th*(y - t) - k*k*th*th)*C*C))).max(); A = I(np.maximum(c*C, P(S*S - th))); D = I(np.maximum(np.maximum(c*C, P(m*m/th*S*S - th*C*C)), .5*((c + y)*C + (m/t - sqrt(1 - t*t)/n)*S)))
    z = (n*c - t)/(d - 2)
    if reg == 2: return J + max(A, D), z + 2*(1 - t)/(d - 2)
    X = 1 - (1 + 1/d)*mu + (n*c - t)*t/d; N2 = (d/(d - 2))**2*(1 - mu**2 - 2/(d + 1)*X); return J + max(A, D), min(z/(1 - g(d)/(d - 2)), np.minimum(z + mu/(d - 2), np.sqrt(np.maximum(0, N2))).max())
c0 = lambda t, d: 1 - (1 + g(d) - t)/(d - 1)
