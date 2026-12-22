# Curated by Paata Ivanisvili
# Check of the identity (6.6) (Theorem 3 (a)) for a stationary V with an edge: Y = three half-planes in R^3 meeting at 120 degrees, n = 2, V = mu = H^2|Y.
# Y is stationary but mu is not reflectionless; u is homogeneous of degree one and not constant on Y, q = 0 on a cone, and the flux through spheres does
# not depend on the radius.  Then (6.6) says, per unit of log-scale (the term at s = 0 is int zeta u |x|^{-n-1} dV):
#      int_0^oo s (1+s^2)^(-3/2) int_link D(theta,s) dtheta ds = int_link u dtheta .
# If the edge gave a contribution (weights with sum w_i e_i != 0), the identity would fail; this is tested with weights in V only.
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(20)
def nodes(e): return np.concatenate([(u + v)/2 + (v - u)/2*gx for u, v in zip(e[:-1], e[1:])]), np.concatenate([(v - u)/2*gw for u, v in zip(e[:-1], e[1:])])
def J(B, A):              # int_0^oo r^3 (r^2 - 2 B r + A)^(-5/2) dr
    D = A - B*B; q = np.sqrt(D); x = -B/q; W = np.sqrt(A/D)
    return (B**3*(2/3 - x/(3*W**3) - 2*x/(3*W)) + B*B*q/W**3 + B*D*(1 - x**3/W**3) + D*q*(1/W - 1/(3*W**3)))/D**2
E = [np.array([0, np.cos(t), np.sin(t)]) for t in (0, 2*np.pi/3, 4*np.pi/3)]; ew = np.array([1.0, 0, 0])
grade = np.pi/2*2.0**-np.arange(0, 30)
al, wal = nodes(np.concatenate([[0], grade[::-1], (np.pi - grade)[1:], [np.pi]]))
G = [np.outer(np.cos(al), ew) + np.outer(np.sin(al), e) for e in E]
th, wth = nodes(np.concatenate([[0], np.pi/2*2.0**-np.arange(12, -1, -1.0)]))              # base points in (0, pi/2), symmetric
S, WS = nodes(np.concatenate([[0], 2.0**-np.arange(16, -1, -1.0), 1 + np.arange(1, 6), 6*1.6**np.arange(1, 24)]))
def test(weights):
    L = R = 0
    for i, wi in enumerate(weights):
        T = np.outer(np.cos(th), ew) + np.outer(np.sin(th), E[i]); nu = np.cross(ew, E[i])
        for s, ws in zip(S, WS):
            D = sum(3*(wal*(g @ nu)**2*J(np.clip(T @ g.T, -1, 1), 1 + s*s)).sum(1) for g in G)
            L += wi*2*ws*s*(1 + s*s)**-1.5*np.dot(wth, D)
        for j, g in enumerate(G):
            if j == i:                      # own half-plane: potential of a half-plane on itself, log singularity: substitute graded nodes around th
                for t, wt, x in zip(th, wth, T):
                    a, wa = nodes(np.concatenate([np.sort(t - t*2.0**-np.arange(0, 40)), t + (np.pi - t)*2.0**-np.arange(40, -1, -1.0)]))
                    c = np.cos(a - t); R += wi*2*wt*np.dot(wa, 1 + c*np.log(np.maximum(2*np.sin((a - t)/2)**2, 1e-300)))
            else:
                B = np.clip(T @ g.T, -1, 1 - 1e-16); R += wi*2*np.dot(wth, (wal*(1 + B*np.log(1 - B))).sum(1))
    print("weights of V", weights, ": left side %.6f   right side %.6f" % (L, R), flush=True)
test((1, 1, 1)); test((1, 0, 0)); test((1, 1, 0.2))
