# Curated by Paata Ivanisvili
# Hostile audit of N130: is it true that the far pieces of a hidden function have practically no negative frequencies (Prop. 6, 7, 12)?
# Discrete model Z_n, x and xi in [-R,R), dx = dxi = 1/(2R).  For given E, Sigma: minimize leak(f) = int_{R_-\E}|f|^2 + int_{R_-\Sigma}|f^|^2 + eps||f||^2
# subject to <f,g0> = 1 (g0 = Gaussian at the corner).  M = -1/2 log(leak/||f||^2).  Then P = far piece of f (smooth cut-off around the far part of E).
import numpy as np
R = 16; n = 4*R*R; d = 1/(2*R); x = (np.arange(n)-n//2)*d; h = n//2
F = np.exp(-2j*np.pi*np.outer(x, x))*d          # unitary (up to d-weights): f^ = F f, F F* = I
g0 = 2**.25*np.exp(-np.pi*x**2)*np.sqrt(d)
def S(u): u = np.clip(u, 0, 1); return u**4*(35-84*u+70*u**2-20*u**3)
def solve(E, Sg, eps):
    neg = x < 0
    A = np.diag((neg & ~E).astype(float)).astype(complex)+(F.conj().T*((neg & ~Sg).astype(float))) @ F+eps*np.eye(n)
    f = np.linalg.solve(A, g0.astype(complex)); f = f/np.vdot(g0, f); leak = np.vdot(f, A @ f).real; nf = np.linalg.norm(f)
    return f/nf, -0.5*np.log(leak/nf**2), nf
iv = lambda c, w: np.abs(x-c) <= w/2
neg = x < 0
print("hidden regime: near sets [-a1,0], [-b1,0] too small for the level; far pieces of E (centre, width) and of Sigma may help.  X = 8 is the far column.")
print("a1=b1 | far E | far Sigma | eps=e^-2M | overlap | overlap without far pieces | ||P||, ||P^|| on xi<0 | e^-M")
rows = [(.6, [(-8, .3)], [(-4, .3)]), (.6, [(-8, .3)], [(-1.5, .2), (-3, .2), (-6, .2)]), (.8, [(-8, .3)], [(-4, .3)]), (.8, [(-8, .6)], [(-1.6, .2), (-3, .3), (-6, .3)]),
        (.6, [(-1.5, .2), (-3, .2), (-8, .3)], [(-1.5, .2), (-3, .2), (-6, .3)]), (1.0, [(-2, .2), (-4, .2), (-8, .3)], [(-2, .2), (-4, .2), (-8, .3)])]
for (a1, Efar, Sfar) in rows:
    X = 8; E0 = neg & iv(-a1/2, a1); E = E0 | (neg & np.any([iv(c, w) for c, w in Efar], axis=0)); Sg = E0 | (neg & np.any([iv(c, w) for c, w in Sfar], axis=0))
    chi = S((x+1.6*X)/(0.4*X))*S((-0.5*X-x)/(0.3*X))
    for eps in (1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
        f, M, nf = solve(E, Sg, eps); _, M0, nf0 = solve(E0, E0, eps); P = chi*f; Ph = F @ P
        print(f"{a1} | {Efar} | {Sfar} | {eps:.0e} | {1/nf:.3f} | {1/nf0:.3f} | {np.linalg.norm(P):.1e}, {np.linalg.norm(Ph[neg]):.1e} | {np.exp(-M):.1e}")
