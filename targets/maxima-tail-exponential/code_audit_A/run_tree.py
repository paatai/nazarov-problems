"""Tests of (5.4), (5.5) and of Propositions 6.1-6.3 on the exact function F (J = 2, K = 1 or 2, X = 30).

For every crest c: natural coordinate zeta (|G_c| = A_c |G_i(zeta)|); for a down child the coordinate of the
paper is the mirror image (y -> -y).  Reported (all values multiplied by X):
 local : max | |F|_flat / (A_c e^{-y^2} |C + P|) - 1 | on the neck, P = -i e^{delta - zeta^2} (Psi R_{i+1})(x_l +- i zeta)
 neckU, neckL : smallest inward component on the upper / lower side of the neck (after division by the length of (1,slope))
 strip : smallest inward component on the two sides of the strip (start, junctions, end), right side
 ridge : largest U_x on the axis y = 0 of the strip (must be negative)
"""
import sys, itertools, math
from tree import *
import numpy as np

def test(X2=900, K=1, J=2, bits=420, W=16, npt=40, spacing=20):
    T = Tree(X2, K, J, bits=bits, W=W, spacing=spacing); X = T.Xf; t1, t2, dl = f(T.t1), f(T.t2), f(T.delta)
    print(f"X={X:.3f} K={K} J={J}: N={T.N} (lengths L_i/X), junctions/X={T.x}, delta/X^2={dl/X2:.3f}")
    yp = lambda x: .1/X*(2 - x/X); ym = lambda x: -1.1/X*(1 + (X + t2 - x)/(10*X))
    crests = [[]]
    for m in range(1, J + 1):
        crests += [list(zip(ls, ss)) for ls in itertools.product(range(K), repeat=m) for ss in itertools.product((1, -1), repeat=m)]
    for c in crests:
        gen = J - len(c); L = T.N[gen]*X; mir = -1 if (c and c[-1][1] < 0) else 1
        def g(x, y):                                      # gradient in the coordinate of the paper
            z = T.place(c, acb(x, mir*y)); v = T.pull(c, z, T.grad(z)); return f(v.real), mir*f(v.imag)
        out = []
        if c:
            l = c[-1][0]; loc = 0; U_, L_ = 1e9, 1e9
            for x in np.concatenate([np.linspace(X/2, X - 1, 8), np.linspace(X - 1, X + t1 - .5, 8), np.linspace(X + t1 - .5, X + t2, npt)]):
                gx, gy = g(x, yp(x)); U_ = min(U_, -(gy + .1/X2*gx)); gx, gy = g(x, ym(x)); L_ = min(L_, gy - .11/X2*gx)
            for x in np.linspace(X/2, X + t2, 7):
                for s in (0., .35, .7, 1.):
                    y = ym(x)*(1 - s) + yp(x)*s; ze = acb(x, y); z = T.place(c, acb(x, mir*y))
                    A = T.U(z) - T.delta*gen + arb(y)**2
                    P1, _ = T.Psi(ze); R1, _ = T.R(gen, ze); best = 9
                    for sg in (1, -1):
                        w = T.x[gen + 1][l]*T.X + sg*acb(0, 1)*ze; P2, _ = T.Psi(w); R2, _ = T.R(gen + 1, w)
                        M = P1*R1 - acb(0, 1)*(T.delta - ze*ze).exp()*P2*R2; best = min(best, abs(f((A - abs(M).log()).exp()) - 1))
                    loc = max(loc, best)
            out.append(f"local {loc:.1e} neckU {U_*X:.4f} neckL {L_*X:.4f}")
        # strip
        x0 = X + t2 if c else X + 1.5
        hp = (lambda x: min(X/2, yp(X + t2) + (x - X - t2)/25)) if c else (lambda x: .1/X if x <= X + t2 else min(X/2, .1/X + (x - X - t2)/25))
        hm = (lambda x: min(X/2, -ym(X + t2) + (x - X - t2)/25)) if c else hp
        xs = list(np.linspace(x0, X + t2 + 1, 8)) + list(np.linspace(X + t2 + 1, 16*X, 14))
        for xl in T.x[gen]: xs += list(xl*X + np.array([-3, -2, -1.2, -.6, -.3, -.1, 0, .05, .1, .3, .6, 1.2, 2, 3])*X)
        xs += [L - 3*X, L - 1.5*X, L - X]; st = 1e9; rid = -1e9
        for x in xs:
            for h, sg in ((hp, 1), (hm, -1)):
                sl = (h(x + 1e-6) - h(x - 1e-6))/2e-6; gx, gy = g(x, sg*h(x)); st = min(st, -(sg*gy - sl*gx))
            if c or x > X + t2: rid = max(rid, g(x, 0.)[0])
        right = max(g(L - X, y)[0] for y in np.linspace(-X/2, X/2, 9))
        out.append(f"strip {st*X:.4f} ridge max U_x {rid*X:.2e} right side max U_x {right*X:.4f}")
        if not c:
            out.append(f"left side min U_x {min(g(X + 1.5, y)[0] for y in (-.1/X, 0, .1/X)):.4f}")
        print(f"gen {gen} crest {c}: " + ' | '.join(out), flush=True)

if __name__ == '__main__':
    test(int(sys.argv[1]) if len(sys.argv) > 1 else 900, int(sys.argv[2]) if len(sys.argv) > 2 else 1, spacing=float(sys.argv[3]) if len(sys.argv) > 3 else 20)
