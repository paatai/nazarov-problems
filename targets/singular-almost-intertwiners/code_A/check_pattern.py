# Curated by Paata Ivanisvili
# Floating point checks (evidence only) for constructor_A.md, target singular-almost-intertwiners (N013).
# One level of the construction: semicircle quantiles s_j on [-2,2], y_j=(-1)^j s_j,
#   a=y^2+y, b=y^2-y, c=-y^4/2+y^2/2-y^3+2y,  k_jl=c_l-c_j+b_j(a_l-a_j),  T_jl=k_jl/(M(s_l-s_j)).
import numpy as np
from scipy.optimize import brentq

def quantiles(M):
    G = lambda s: 0.5+s*np.sqrt(max(4-s*s, 0))/(4*np.pi)+np.arcsin(s/2)/np.pi
    return np.array([brentq(lambda s: G(s)-(j+.5)/M, -2, 2, xtol=1e-15) for j in range(M)])

def pattern(M):
    s = quantiles(M); y = s*(-1.0)**np.arange(M)
    a, b, c = y**2+y, y**2-y, -y**4/2+y**2/2-y**3+2*y
    k = c[None, :]-c[:, None]+b[:, None]*(a[None, :]-a[:, None])
    d = s[None, :]-s[:, None]; np.fill_diagonal(d, 1.0)
    T = k/(M*d); np.fill_diagonal(T, 0.0)
    return s, k, T

if __name__ == "__main__":
    print("target energy 64/(15 pi) =", 64/(15*np.pi))
    for M in (20, 60, 200, 600, 1800):
        s, k, T = pattern(M); one = np.ones(M)
        R = np.sqrt(M); v = s[None, :]-s[:, None]
        KR = R*np.sinc(R*v/2/np.pi)**2; np.fill_diagonal(KR, 0)
        print(f"M={M:5d} min spacing*M={M*np.min(np.diff(s)):.3f} (>=pi)  ||T||={np.linalg.norm(T, 2):.4f}  "
              f"|T1|/sqrt(M)={np.linalg.norm(T@one)/np.sqrt(M):.4f}  |T^t 1|/sqrt(M)={np.linalg.norm(T.T@one)/np.sqrt(M):.4f}  "
              f"energy={np.sum(KR*k)/M**2:.4f}")
