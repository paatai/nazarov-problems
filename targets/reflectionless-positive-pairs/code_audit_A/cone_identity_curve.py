# Curated by Paata Ivanisvili
# Independent check of the general form of (9.1) (right side int_link u instead of 0; (4.5) in the first draft) in codimension two, n = 2, d = 4, with a non-uniform density:
# cone over the closed curve g(f) = (a cos f, a sin f, b cos 2f, b sin 2f) in S^3, a^2 + b^2 = 1, mu = r dr (1 + 0.5 cos 3f) df, int g dsigma = 0.
#   int_0^oo s (1+s^2)^(-3/2) int_{link} [ D + h . grad u_s ] dH^1 ds  =  int_{link} u dH^1 .
# Potential in closed form (n = 2):  U(X) = int [ |X| + X.g log(|X| - X.g) ] dsigma, X in R^5.
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(8)
def nodes(e): return np.concatenate([(u + v)/2 + (v - u)/2*gx for u, v in zip(e[:-1], e[1:])]), np.concatenate([(v - u)/2*gw for u, v in zip(e[:-1], e[1:])])
def J(B, A):              # int_0^oo r^3 (r^2 - 2 B r + A)^(-5/2) dr
    D = A - B*B; q = np.sqrt(D); x = -B/q; W = np.sqrt(A/D)
    return (B**3*(2/3 - x/(3*W**3) - 2*x/(3*W)) + B*B*q/W**3 + B*D*(1 - x**3/W**3) + D*q*(1/W - 1/(3*W**3)))/D**2
def curve(a, f):
    b = np.sqrt(1 - a*a); v = np.sqrt(a*a + 4*b*b)
    g = np.array([a*np.cos(f), a*np.sin(f), b*np.cos(2*f), b*np.sin(2*f)]).T
    t = np.array([-a*np.sin(f), a*np.cos(f), -2*b*np.sin(2*f), 2*b*np.cos(2*f)]).T/v
    h = np.array([-a*np.cos(f), -a*np.sin(f), -4*b*np.cos(2*f), -4*b*np.sin(2*f)]).T/v**2 + g
    return g, t, h, v
def run(a, M=12):
    fb = 2*np.pi*(np.arange(M) + 0.3)/M; gb, tb, hb, v = curve(a, fb); D_ = H_ = 0
    S, WS = nodes(np.concatenate([10.0**np.arange(-3, 0.01, 0.2), np.linspace(1, 6, 10)[1:], 6*1.7**np.arange(1, 22)]))
    def fields(s):
        N = int(max(400, 60/s)); f = 2*np.pi*np.arange(N)/N; w = (1 + 0.5*np.cos(3*f))*2*np.pi/N; g, _, _, _ = curve(a, f)
        B = gb @ g.T; X = np.sqrt(1 + s*s)
        r2 = 2*(1 - B); del2 = np.maximum(1 - B**2 - (tb @ g.T)**2, 0); den = X - B
        D = 3*np.sum(w*del2*J(B, 1 + s*s), 1)
        gu = (np.sum(w)/X)*gb + (w*np.log(den)) @ g + (np.sum(w*B/den, 1)/X)[:, None]*gb - (w*B/den) @ g
        F = np.sum(w*(X + B*np.log(den)), 1)
        return np.mean(D), np.mean(np.sum(hb*gu, 1)), np.mean(F)
    for s, ws in zip(S, WS):
        D, H, _ = fields(s); k = s*(1 + s*s)**-1.5*ws*2*np.pi*v; D_ += k*D; H_ += k*H
    s0 = 1e-3; D, H, F0 = fields(s0); small = (D + H)*s0**2/2*2*np.pi*v
    F1 = fields(2*s0)[2]; rhs = (2*F0 - F1)*2*np.pi*v               # u on the link by extrapolation s -> 0
    print("a=%.2f: D-part %.6f, curvature part %.6f, sum %.6f; right side %.6f" % (a, D_, H_, D_ + H_ + small, rhs), flush=True)
for a in (0.95, 0.8, 0.5, 0.3): run(a)
