# Curated by Paata Ivanisvili
# Hostile test of the one-shot step (Proposition 5) with true functions on R: the span V_n of the Hermite functions
# h_0..h_{n-1} (h_k^ = (-i)^k h_k).  For exceptional sets E', S' in R_- and a level m let
#   Q(g) = |g|^2/4 + e^{2m} ( |g 1_{R_- \ E'}|^2 + |g^ 1_{R_- \ S'}|^2 ).
# hid(p) = sup{ |<g,psi_p>| : g in V_n, Q(g) <= 1 } = ( psi_p^* Q^{-1} psi_p )^{1/2}, psi_p = Gaussian packet at p=(x,xi), x,xi<0.
# If Proposition 5 holds, hid(p) <= C e^{-0.6 m} + (Gaussian tails of psi_p outside of the quadrant).
import flint, math, sys
from flint import arb, acb, arb_mat, acb_mat
flint.ctx.prec = 320
PI = arb.pi(); SP = PI.sqrt()

def herm(t, n):
    """h_0..h_n and derivatives h_0'..h_{n-1}' at t"""
    h = [arb(2).root(4)*(-PI*t*t).exp()]
    h.append(2*SP*t*h[0])
    for k in range(1, n+2):
        h.append((2*SP*t*h[k]-arb(k).sqrt()*h[k-1])/arb(k+1).sqrt())
    d = [-SP*h[1]]+[SP*(arb(k).sqrt()*h[k-1]-arb(k+1).sqrt()*h[k+1]) for k in range(1, n+1)]
    return h, d

def cum(t, n):
    """matrix I_jk(t) = int_{-inf}^t h_j h_k dx, 0<=j,k<n, as list of lists of arb"""
    h, d = herm(t, n+2)
    m = n+2
    I = [[None]*m for _ in range(n+1)]
    f = 1/(4*PI)
    off = lambda j, k: (d[j]*h[k]-h[j]*d[k])*f/(k-j)
    diag = [((arb(2)*PI).sqrt()*t).erf()/2+arb(1)/2]
    for k in range(0, n):
        s = -h[k]*h[k+1]/SP - arb(k+2).sqrt()*off(k, k+2)
        if k >= 1: s += arb(k).sqrt()*off(k-1, k+1)
        diag.append(diag[k]+s/arb(k+1).sqrt())
    M = [[None]*n for _ in range(n)]
    for j in range(n):
        M[j][j] = diag[j]
        for k in range(j+1, n):
            M[j][k] = M[k][j] = off(j, k)
    return M

def setmat(E, n):
    r"""matrix of 1_{R_- \ E}, E = list of (l,r) in R_-"""
    M = arb_mat(cum(arb(0), n))
    for l, r in E:
        M = M - (arb_mat(cum(arb(r), n))-arb_mat(cum(arb(l), n)))
    return M

def packet(x, xi, n):
    w = acb(x, xi)*SP
    c = [acb((-PI*(arb(x)**2+arb(xi)**2)/2).exp())]
    for k in range(1, n):
        c.append(c[-1]*w/arb(k).sqrt())
    return c

def rotated(V, n):
    """i^{j-k} V_jk"""
    p = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
    return acb_mat([[p[(j-k) % 4]*V[j, k] for k in range(n)] for j in range(n)])

class Test:
    def __init__(s, E, S, n):
        s.n = n; s.E = E; s.S = S
        s.W = acb_mat(setmat(E, n))+rotated(setmat(S, n), n)
        s.kappa = sum(r-l for l, r in E)*sum(r-l for l, r in S)
    def hid(s, m, pts):
        n = s.n
        Q = s.W*acb((arb(2)*m).exp())
        for j in range(n): Q[j, j] += arb(1)/4
        cols = [packet(x, xi, n) for x, xi in pts]
        P = acb_mat([[cols[c][j] for c in range(len(pts))] for j in range(n)])
        X = Q.solve(P, algorithm="approx")
        out = []
        for c in range(len(pts)):
            v = sum((P[j, c].conjugate()*X[j, c] for j in range(n)), acb(0))
            out.append(math.sqrt(max(float(v.real.mid()), 0)))
        return out

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    # self test: orthonormality through quadrature-free identity I(+inf)=Id, and trace/convergence
    M = cum(arb(12), n)
    e = max(abs(float((M[j][k]-(1 if j == k else 0)).mid())) for j in range(n) for k in range(n))
    print("I(12)-Id max", e, " radius", float(M[n-1][n-1].rad()))
    import mpmath as mp
    hk = lambda k, x: 2**.25/mp.sqrt(2**k*mp.factorial(k))*mp.hermite(k, mp.sqrt(2*mp.pi)*x)*mp.exp(-mp.pi*x*x)
    M = cum(arb(-0.7), 9)
    print("quadrature check", max(abs(float(M[j][k].mid())-float(mp.quad(lambda x: hk(j, x)*hk(k, x), [-6, -3, -0.7]))) for j in range(0, 9, 2) for k in range(1, 9, 3)))
