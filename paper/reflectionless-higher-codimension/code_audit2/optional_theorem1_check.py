# Scratch check for optional_theorem1.md, Part 2 (no proof uses it).
# At a point x near which Sigma and the density of mu are smooth, for every such mu (reflectionless or not),
#   (n+1) int dist(y,x+T_x)^2 |x-y|^(-n-3) dmu(y)
#      = (n+1) int_0^oo (mu(B(x,r)) - Theta(x) r^n) r^(-n-2) dr + (Laplacian of u on Sigma)(x) - h . grad u(x),
# where h is the mean curvature vector and grad u(x) the limit of grad u_s(x), s -> 0.  The last two terms vanish for reflectionless mu.
# Test: the unit sphere S^n in R^(n+1) with mu = H^n.  There u is constant on Sigma, h = -n x, and
# grad u(x) = (1/2) x int |x-y|^(1-n) dmu(y).
# With rho = |x-y| the measure H^n on the sphere is H^(n-1)(S^(n-1)) rho^(n-1) (1-rho^2/4)^((n-2)/2) d rho, 0 < rho < 2, and
# Theta = H^(n-1)(S^(n-1))/n.  So mu(B(x,r)) - Theta r^n = H^(n-1)(S^(n-1)) int_0^r rho^(n-1) ((1-rho^2/4)^((n-2)/2) - 1) d rho
# for r <= 2; the integral over r is then done exactly, which avoids the cancellation at r = 0.
from mpmath import mp, mpf, quad, pi, gamma, expm1, log1p
mp.dps = 30
def H(k): return 2*pi**(mpf(k+1)/2)/gamma(mpf(k+1)/2)                      # H^k(S^k)
for n in (2, 3, 4, 5, 8):
    c = H(n-1); p = mpf(n-2)/2; Theta = c/n
    I = lambda f: c*quad(lambda r: f(r)*r**(n-1)*(1-r*r/4)**p, [0, 1, 2])   # int f(|x-y|) dH^n(y)
    left = (n+1)*I(lambda r: (r*r/2)**2*r**(-n-3))                          # dist(y,x+T_x) = |x-y|^2/2
    inner = c*quad(lambda r: r**(n-1)*expm1(p*log1p(-r*r/4))*(r**(-n-1)-mpf(2)**(-n-1)), [0, 1, 2])
    outer = H(n)*mpf(2)**(-n-1) - (n+1)*Theta/2                             # r > 2, where mu(B(x,r)) = H^n(S^n)
    curv = n*I(lambda r: r**(1-n))/2                                        # - h . grad u
    print("n =", n, " left", mp.nstr(left, 15), " right", mp.nstr(inner+outer+curv, 15),
          " (density term", mp.nstr(inner+outer, 10), ", curvature term", mp.nstr(curv, 10), ")")
