"""Global test of Theorem 3(iv): ascending curves of U_f, f = F + (random perturbation), started in all parts of S.

J = 2, K = 1 (root, 2 children, 4 grandchildren), X = sqrt(X2); 'spacing' replaces the number 20 in D_j (shorter lengths).
f = F + eps * sum c_k exp(z conj(w_k) - |w_k|^2/2), centres w_k near the crests, |c_k| <= 1, relative to the height of the crest.
Every step checks that the curve is still in S (Section 6.1).  Integrator: linearly implicit Euler step, step length <= smax.
"""
import sys, math, cmath, random, time
from tree import *

class Pert(Tree):
    pert = []
    def F(self, i, z):
        v, d = super().F(i, z)
        if i == self.J:
            for c, w in self.pert:
                e = c*(z*w.conjugate() - abs(w)**2/2).exp(); v += e; d += e*w.conjugate()
        return v, d

def member(T, z):
    """smallest generation such that z is in S_c (coordinates of the paper), or None"""
    X, t2 = T.Xf, f(T.t2); yp = lambda x: .1/X*(2 - x/X); ym = lambda x: -1.1/X*(1 + (X + t2 - x)/(10*X))
    def rec(zz, gen, root, mir):
        x, y = zz.real, mir*zz.imag; L = T.N[gen]*X; tol = 1e-9
        if root:
            h = .1/X if x <= X + t2 else min(X/2, .1/X + (x - X - t2)/25)
            if X + 1.5 - tol <= x <= L - X + tol and abs(y) <= h + tol: return gen
        else:
            if X/2 - tol <= x <= X + t2 and ym(x) - tol <= y <= yp(x) + tol: return gen
            hp, hm = min(X/2, yp(X + t2) + (x - X - t2)/25), min(X/2, -ym(X + t2) + (x - X - t2)/25)
            if X + t2 <= x <= L - X + tol and -hm - tol <= y <= hp + tol: return gen
        if gen == 0: return None
        for xl in T.x[gen]:
            for s in (1, -1):
                w = zz if s > 0 else zz.conjugate(); r = rec(-1j*(w - xl*X), gen - 1, False, s)
                if r is not None: return r
        return None
    return rec(z, T.J, True, 1)

def ascend(T, z, smax=None, maxit=40000):
    smax = smax or .3*T.Xf
    n = 0; path = [z]; U_ = None; left = False; h = 1.0; e0 = arb(2)**(-T.bits//3)
    while n < maxit:
        Z = acb(z.real, z.imag); F0, F1 = T.F(T.J, Z); Fp, Fp1 = T.F(T.J, Z + e0)
        q = ((Fp1/Fp) - (F1/F0))/e0; m = F1/F0; V = complex(f(m.real), -f(m.imag)) - z; B = complex(f(q.real), -f(q.imag))
        u = f(abs(F0).log() - abs(Z)**2/2 + T.delta*T.J)
        if U_ is not None and u < U_ - 1e-9: h /= 4; z = path[-2]; path.pop(); U_ = None; n += 1; continue
        U_ = u; h = min(h*4, 1e7)
        near = abs(V) > .05 or abs(z) < 3*T.Xf          # small steps off the crests, in the necks and near the start of the root
        while True:
            A = 1/h + 1; D = A*A - abs(B)**2; d = (A*V + B*V.conjugate())/D if D > 0 else None
            if d is not None and abs(d) <= (.1 if near else smax) and (d*V.conjugate()).real > 0: break
            h /= 2
            if h < 1e-12: break
        if abs(V) < 1e-11 or abs(d) < 1e-11: break
        z += d; path.append(z); n += 1
        if not left and member(T, z) is None: left = True; print('      left S at', z)
    return z, u, n, left, path

if __name__ == '__main__':
    X2 = int(sys.argv[1]) if len(sys.argv) > 1 else 200; leps = float(sys.argv[2]) if len(sys.argv) > 2 else -.3
    random.seed(5); T = Pert(X2, 1, 2, bits=200, W=9, spacing=4); eps = 1.0; X = T.Xf; t2 = f(T.t2); ed = f(T.delta)
    # the factor exp(leps X^2) of the perturbation is applied in ball arithmetic
    print(f"X={X:.3f} N={T.N} junctions {T.x} delta={ed:.1f} log(eps)={leps} X^2 (|F| = height of the crest times exp(-X^2/4) at the edge of S)")
    # perturbation: centres along all crests; the coefficient is eps * height of the crest nearest to the centre
    crests = [[]] + [[(0, s)] for s in (1, -1)] + [[(0, s), (0, r)] for s in (1, -1) for r in (1, -1)]
    for c in crests:
        gen = T.J - len(c); L = T.N[gen]*X
        for _ in range(12):
            x = random.uniform(X/2, L); y = random.uniform(-X/2, X/2); a = random.random()*cmath.exp(2j*math.pi*random.random())*eps
            T.pert.append((acb(a.real, a.imag)*(T.delta*(gen - T.J) + arb(leps)*X2).exp(), T.place(c, acb(x, y))))
    ends = []
    for c in crests:
        gen = T.J - len(c); L = T.N[gen]*X; mir = -1 if (c and c[-1][1] < 0) else 1
        for (x, y) in ((L - X, X/2 - .01),):
            x = max(x, 14*X); p = T.place(c, acb(x, mir*y)); z = complex(f(p.real), f(p.imag)); m0 = member(T, z)
            t = time.time(); e, u, n, left, path = ascend(T, z)
            print(f"crest {c} start (x,y)=({x:.1f},{y:.1f}) in S: {m0 is not None}; end ({e.real:.6f},{e.imag:.6f}) U={u:.6f} steps {n} left S: {left} [{time.time()-t:.0f}s]", flush=True); ends.append(e)
    print('largest distance between end points:', max(abs(a - b) for a in ends for b in ends), ' end point - X =', ends[0].real - X, ' predicted about sqrt(2 log X/3) =', math.sqrt(2*math.log(X)/3))
