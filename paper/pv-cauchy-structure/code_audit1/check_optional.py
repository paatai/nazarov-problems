"""Check of the identity used in optional_additions.diff:
for E = finite union of intervals [a_j,b_j],
  iint (h(z)-h(w))/(z-w) dnu_E dnu_E = int h drho,
where rho = rho_1 - rho_2, exp(b)-1 = C rho_1, 1-exp(-b) = C rho_2 (point masses at b_j and a_j)."""
import numpy as np

def nodes(a, b, n):
    """Quadrature on the intervals; x = c - r cos(t) removes the endpoint singularities."""
    X, W, J = [], [], []
    for j in range(len(a)):
        c, r = (a[j]+b[j])/2, (b[j]-a[j])/2
        t = (np.arange(n)+0.5)*np.pi/n
        X.append(c-r*np.cos(t)); W.append(r*np.sin(t)*np.pi/n); J.append(np.full(n, j))
    return np.concatenate(X), np.concatenate(W), np.concatenate(J)

def test(a, b, h, dh, n=600):
    a, b = np.array(a, float), np.array(b, float)
    x, w, _ = nodes(a, b, n)
    ratio = np.ones_like(x)
    for aj, bj in zip(a, b):
        ratio *= np.abs((x-aj)/(x-bj))
    hp = np.log(ratio)                                  # p.v. int_E dt/(x-t)
    m = 2/np.pi*np.cosh(hp/2)*w                         # nu_E
    mass_err = m.sum()-np.sum(b-a)
    D = x[:, None]-x[None, :]
    H = h(x)[:, None]-h(x)[None, :]
    np.fill_diagonal(D, 1.0)
    K = H/D
    K[np.arange(len(x)), np.arange(len(x))] = dh(x)
    lhs = m@K@m
    r1 = [np.prod(b[j]-a)/np.prod(np.delete(b[j]-b, j)) for j in range(len(b))]
    r2 = [-np.prod(a[j]-b)/np.prod(np.delete(a[j]-a, j)) for j in range(len(a))]
    rhs = np.dot(r1, h(b))-np.dot(r2, h(a))
    return mass_err, min(r1), min(r2), lhs, rhs, lhs-rhs

h = lambda x: np.sin(2*x)+x**3
dh = lambda x: 2*np.cos(2*x)+3*x**2
for a, b in (([-1], [1]), ([-1, 0.5], [0, 2]), ([-2, -0.9, 0.3, 1.0], [-1, 0.2, 0.9, 1.1])):
    e, p1, p2, l, r, d = test(a, b, h, dh)
    print(f"E = {list(zip(a,b))}: mass error {e:.1e}, min masses of rho_1, rho_2: {p1:.3f}, {p2:.3f}, "
          f"left {l:.10f}, right {r:.10f}, difference {d:.1e}")
