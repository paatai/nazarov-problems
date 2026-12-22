"""Curated by Paata Ivanisvili
Paper audit 2, independent checks of Sections 5-9 (evidence only; no proof depends on it).
H_A(x) is computed from its definition: matrix powers of a large finite section of J_x (exact for finitely supported x), Phi and c_A from the asymptotic expansion of A sqrt(z^2-4) by series,
not from the formulas of the paper.
(1) Lemma 5.3: H_A(Gamma(alpha)) = (1/2) H_{W_A}(alpha).   (2) the quadratic part of H_A is (1/2) <A(J_0) x, x>.
(3) Theorem 2: exact periodic waves, amplitude eps at zeros of multiplicity 4 and eps^(3/2) at zeros of multiplicity 2. For x = sum xi + B(xi) the mean of the local terms must be O(eps^6);
without the products of waves of different types in B it is of order eps^5, without B of order eps^4.
(4) Lemma 8.1, Proposition 8.4 and formula (9.2) for random blocks.
"""
import numpy as np
from numpy.polynomial import polynomial as Po
from check_circle import h_terms
rng = np.random.default_rng(5)
def Phi_c(A):                                                # A: ascending coefficients.  Phi' = polynomial part of A sqrt(z^2-4), c_A = - coefficient of 1/z
    n = 2*len(A)+4; s = np.zeros(n); s[0] = 1; b = 1.
    for k in range(1, n//2): b *= (.5-k+1)/k*(-4); s[2*k] = b                                               # sqrt(1-4/z^2) = sum s_j z^{-j}
    deg = len(A)-1; co = {}
    for i, a in enumerate(A):
        for j in range(n): co[i+1-j] = co.get(i+1-j, 0)+a*s[j]
    dP = np.array([co.get(k, 0) for k in range(deg+2)]); return Po.polyint(dP), -co[-1]
def H_A(x, A, pad=30):
    """x: real sequence x_0..x_{2n-1}, x_{2k} = 2(p_k-1), x_{2k+1} = q_k"""
    P, cA = Phi_c(A); n = len(x)//2; N = n+2*pad; p, q = np.ones(N+1), np.zeros(N); p[pad:pad+n] = 1+x[0::2]/2; q[pad:pad+n] = x[1::2]
    J = np.diag(q)+np.diag(p[1:N], 1)+np.diag(p[1:N], -1); J0 = np.diag(np.ones(N-1), 1)+np.diag(np.ones(N-1), -1); S = 0*J; X, X0 = np.eye(N), np.eye(N)
    for c in P: S = S+c*(X-X0); X, X0 = X@J, X0@J0
    d = np.diag(S); return d[pad//2:N-pad//2].sum()-cA*np.log(p[pad:pad+n]).sum()                         # matrix entries far from the ends are those of the two-sided matrix
def geronimus(al, pad=6):                                    # alpha supported in [0, len) -> x_j, j = 0..
    a = np.concatenate([np.zeros(pad), al, np.zeros(pad)]); n = len(a)//2; x = np.zeros(2*n)
    for m in range(2, n): i = 2*m; x[2*m] = 2*(np.sqrt((1-a[i-3])*(1-a[i-2]**2)*(1+a[i-1]))-1); x[2*m+1] = (1-a[i-1])*a[i]-(1+a[i-1])*a[i-2]
    return x
def W_A(A):                                                  # coefficients of 4 sin^2 t A(2 cos t)
    y = np.array([1., 0, 1.]); s = np.zeros(1); pw = np.array([1.])
    for c in A: L = max(len(s), len(pw)); s = np.pad(s, (L-len(s))//2)+c*np.pad(pw, (L-len(pw))//2); pw = np.convolve(pw, y)
    return np.convolve(s, [-1., 0, 2., 0, -1.])
def B(xi, om):
    c = sum(z/np.tan(w/2) for z, w in zip(xi, om)); t = sum(z*np.tan(w/2) for z, w in zip(xi, om)); j = np.arange(len(xi[0])); return np.real(c**2/8+(-1.)**j*t**2/8)
if __name__ == "__main__":
    A = Po.polymul(Po.polypow([-.7, 1], 4), Po.polypow([.4, 1], 2)); al = .5*(2*rng.random(24)-1); x = geronimus(al); c = W_A(A).astype(complex); M = len(c)//2; a = np.concatenate([np.zeros(M+2), al, np.zeros(M+2)])
    print("(1) H_A(Gamma(alpha)) = %.12f, H_W(alpha)/2 = %.12f" % (H_A(x, A), h_terms(a, c)[:len(a)-M-1].sum()/2))
    x = rng.normal(size=40); e = 1e-3; q = (H_A(e*x, A)+H_A(-e*x, A))/e**2/2; xx = np.concatenate([np.zeros(40), x, np.zeros(40)]); f = np.fft.fft(xx, 4096); w = 2*np.cos(2*np.pi*np.arange(4096)/4096); print("(2) quadratic part %.8f, (1/2)<A(J0)x,x> %.8f" % (q, .5*np.mean(Po.polyval(w, A)*abs(f)**2)))
    # (3) periodic waves with frequencies 2 pi k/N, N even
    def mean_H(x, A):                                       # x periodic with even period; mean of t_k over a period (local quantities)
        P, cA = Phi_c(A); L = len(P)+2; N = len(x)//2; R = int(np.ceil(L/N))+1; y = np.tile(x, 2*R+1); n = len(y)//2; p, q = 1+y[0::2]/2, y[1::2]; J = np.diag(q)+np.diag(p[1:], 1)+np.diag(p[1:], -1); J0 = np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1); S = 0*J; X, X0 = np.eye(n), np.eye(n)
        for c in P: S = S+c*(X-X0); X, X0 = X@J, X0@J0
        return np.diag(S)[R*N:(R+1)*N].sum()-cA*np.log(p[:N]).sum()
    N = 48
    for name, ks, mult in (("one zero, multiplicity 4", [7], [2]), ("multiplicities 4, 4", [7, 16], [2, 2]), ("4, 4 with om1+2 om2 = pi", [4, 10], [2, 2]), ("4, 4 with om1 = 3 om2", [15, 5], [2, 2]), ("multiplicities 4, 2", [7, 16], [2, 1]), ("4, 2 with om1+om2 = pi", [9, 15], [2, 1]), ("4, 4, 2", [5, 9, 20], [2, 2, 1])):
        ang = [2*np.pi*k/N for k in ks]; A = np.array([1.]); j = np.arange(N); ph = np.exp(2j*np.pi*rng.random(len(ks)))
        for t, m in zip(ang, mult): A = Po.polymul(A, Po.polypow([-2*np.cos(t), 1], 2*m))
        om = [u*t for t in ang for u in (1, -1)]; r = []
        for eps in (.08, .04, .02, .01):
            xi = []
            for k, (t, m) in enumerate(zip(ang, mult)): z = eps**(1 if m == 2 else 1.5)*ph[k]*np.exp(1j*t*j)/2; xi += [z, np.conj(z)]
            s0 = np.real(sum(xi)); b = B(xi, om); sep = sum(B([z if mult[i//2] == m else 0*z for i, z in enumerate(xi)], om) for m in (1, 2)); r.append([mean_H(s0+d, A)/eps**6 for d in (b, sep, 0*b)])
        print("(3) %-26s sum over a period / eps^6, eps = .08, .04, .02, .01: with B %s | B without mixed products %s | without B %s" % (name, *(" ".join("%8.3g" % q[i] for q in r) for i in range(3))))
    # (4) blocks
    Ph4 = np.array([0, 0, -1., 0, -.5, 0, 1/6])
    def block(Ab, Bb):                                      # lists of m x m matrices; returns F(G) and the quantities of Section 8 from their definitions
        m = Ab[0].shape[0]; n = len(Ab); pad = 5; I = np.eye(m); O = np.zeros((m, m)); AA = [I]*pad+Ab+[I]*pad; BB = [O]*pad+Bb+[O]*pad; Nn = len(AA); G = np.zeros((m*Nn, m*Nn)); G0 = G.copy()
        for i in range(Nn):
            G[m*i:m*i+m, m*i:m*i+m] = BB[i]
            if i+1 < Nn: G[m*i:m*i+m, m*i+m:m*i+2*m] = AA[i]; G[m*i+m:m*i+2*m, m*i:m*i+m] = AA[i].T; G0[m*i:m*i+m, m*i+m:m*i+2*m] = I; G0[m*i+m:m*i+2*m, m*i:m*i+m] = I
        S = 0*G; X, X0 = np.eye(m*Nn), np.eye(m*Nn)
        for c in Ph4: S = S+c*(X-X0); X, X0 = X@G, X0@G0
        F = np.diag(S)[m*3:-m*3].sum()-4*sum(np.log(np.linalg.det(a)) for a in AA); sgn = lambda i: (-1.)**(i+1); h = {}; k = {}; mu = {}; g = {}
        for i in range(1, Nn-1): h[i] = (AA[i]@AA[i+1]+AA[i+1]@AA[i])/2-I; g[i] = AA[i]@AA[i+1]-I; k[i] = 2*I-AA[i-1]@AA[i-1]-AA[i]@AA[i]-BB[i]@BB[i]; mu[i] = sgn(i)*(BB[i]@AA[i]+AA[i]@BB[i+1])
        tr = np.trace; M2 = C3 = Q = NQ = S3 = 0
        for i in range(3, Nn-2):
            Xi, Yi, Zi = k[i]-h[i]-h[i-2], h[i]-h[i-2], mu[i+1].T-mu[i]; Si = (AA[i-1]-AA[i])@(AA[i-1]-AA[i])+BB[i]@BB[i]; M2 += (Xi**2).sum()+(Yi**2).sum()+(Zi**2).sum(); S3 += tr(Si@Si@Si)
            C3 += -tr(k[i]@k[i]@k[i])/6-.5*tr(k[i]@(mu[i]@mu[i].T+mu[i-1].T@mu[i-1]+g[i]@g[i].T+g[i-2].T@g[i-2]))-tr(mu[i]@mu[i+1]@g[i].T)-2/3*tr(g[i]@g[i]@g[i])
            qi = BB[i]+2j*sgn(i)*(AA[i]-I); Ni = h[i]-h[i-1]+.5j*(mu[i]+mu[i].T); w = qi@qi.conj().T; Q += np.real(tr(w@w@w)); NQ += (abs(Ni@qi)**2).sum()
        return F, M2, C3, Q, NQ, S3
    sym = lambda m: (lambda R: (R+R.T)/2)(rng.normal(size=(m, m)))
    for m in (1, 2, 3):
        base = [(sym(m), sym(m)) for _ in range(9)]; out = []
        for e in (.02, .01, .005): F, M2, C3, Q, NQ, S3 = block([np.eye(m)+e*a for a, b in base], [e*b for a, b in base]); out.append((F-M2/2-C3)/e**4)
        print("(4) m=%d random blocks of size e: (F - M_2/2 - sum c_i)/e^4 for e = .02, .01, .005: %s (bounded: Lemma 8.1)" % (m, " ".join("%.4f" % q for q in out)))
        # slowly varying oscillation at the zero of x^4 (A_i - I ~ (-1)^i, B_i ~ (-1)^i): the regime of Proposition 8.4
        R0, R1 = sym(m), sym(m); out = []
        for e in (.08, .04, .02):
            n = int(7/e); a = e*np.exp(-((np.arange(n)-n/2)/(n/5))**2); Ab, Bb = [], []
            for i in range(n):                              # E_i = (-1)^i a R0 - (quadratic correction so that 4E^+ + Q is small), B_i = (-1)^i a R1
                E, Bb_ = (-1)**i*a[i]*R0, (-1)**i*a[i]*R1; Ab.append(np.eye(m)+E-(E@E*0+Bb_@Bb_/8)); Bb.append(Bb_)
            F, M2, C3, Q, NQ, S3 = block(Ab, Bb); out.append(((F-M2/2-Q/16-3/4*NQ)/(M2+S3), F/(M2+S3)))
        print("(4) m=%d slowly varying (-1)^i waves, e = .08, .04, .02: (F - M_2/2 - Q/16 - 3|Nq|^2/4)/M = %s ; F/M = %s" % (m, " ".join("%.4f" % q[0] for q in out), " ".join("%.4f" % q[1] for q in out)))
    # formula (9.2) and the gauge (1.15)
    for m in (2, 3):
        U = [np.array([1.]), np.array([0, 1.])]; T = [np.array([2.]), np.array([0, 1.])]
        for _ in range(4): U.append(Po.polysub(Po.polymul([0, 1], U[-1]), U[-2])); T.append(Po.polysub(Po.polymul([0, 1], T[-1]), T[-2]))
        A0 = m*Po.polymul(Po.polypow(T[m], 4), Po.polypow(U[m-1], 2)); P, cA = Phi_c(A0); Q_ = Po.polyint(Po.polymul(Po.polyder(Ph4)[1:] if False else np.zeros(1), [1.])) if False else None
        comp = np.zeros(1); pw = np.array([1.])
        for c in Ph4: comp = Po.polyadd(comp, c*pw); pw = Po.polymul(pw, T[m])
        d = Po.polysub(Po.polyder(P), Po.polyder(comp)); n = 6*m; x = .2*rng.normal(size=2*n); pad = 12*m; N = n+2*pad; p, q = np.ones(N+1), np.zeros(N); p[pad:pad+n] = 1+x[0::2]/2; q[pad:pad+n] = x[1::2]; J = np.diag(q)+np.diag(p[1:N], 1)+np.diag(p[1:N], -1); X = np.zeros((N, N)); Y = np.eye(N)
        for c in T[m]: X = X+c*Y; Y = Y@J
        nb = N//m; At = [X[m*i:m*i+m, m*i+m:m*i+2*m] for i in range(nb-1)]; Bt = [X[m*i:m*i+m, m*i:m*i+m] for i in range(nb-1)]; O = np.eye(m); Ag, Bg = [], []
        for i in range(4, nb-5):
            w, V = np.linalg.eigh(At[i]@At[i].T); V_ = V@np.diag(w**-.5)@V.T@At[i]; O1 = V_.T@O; Ag.append(O.T@At[i]@O1); Bg.append(O.T@Bt[i]@O); O = O1
        F = block(Ag, Bg)[0]; print("(9.2) m=%d: |Phi' - (Phi_4 o T_m)'| %.1e, c_A = %.6f (4m = %d), H_A(x) = %.8f, F(G) = %.8f, asymmetry of A_i %.1e" % (m, np.abs(d).max(), cA, 4*m, H_A(x, A0), F, max(np.abs(a-a.T).max() for a in Ag)))
