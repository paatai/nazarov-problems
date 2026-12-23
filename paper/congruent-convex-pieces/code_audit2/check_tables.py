# Curated by Paata Ivanisvili
"""Paper audit 2: the two tables of Section 10, checked without computer algebra.  K (x) Q(zeta_8) is evaluated in all its embeddings
(50 digits); the components G1, G2, G3, G6 are recovered from the four embeddings of K = Q(sqrt2, sqrt3)."""
from mpmath import mp, mpf, mpc, cos, sin, pi, sqrt, matrix, det
import itertools
mp.dps = 50
def dirs(al):                                   # directions of the sides, counterclockwise, side 1 = 0 (degrees)
    th = [0]
    for j in range(1, 4): th.append(th[-1]+180-al[j])
    assert (th[-1]+180-al[0]) % 360 == 0
    return th
print("Table 1 (three real embeddings of Q(cos 20))")
c0 = lambda k: 2*cos(20*k*pi/180)
for al, eta, vec in [((20, 80, 120, 140), (1, -1, 1, 1), lambda c: (1-c, 2-c*c, c, 1-c*c)),
                     ((20, 80, 140, 120), (1, -1, -1, 1), lambda c: (c-1, c*c-c-3, c, c*c-c-2))]:
    th = dirs(al); e = [1]
    for j in range(1, 4): e.append(-(-1)**(al[j]//20)*e[-1])          # eta_{j+1} = -c_{j+1}^{-1} eta_j, c = (-1)^m
    assert tuple(e) == eta
    for k in (1, 7, 13):                                              # e^{i20} -> e^{i20k}; k = 1 mod 6 keeps sin 60
        c = c0(k); v = vec(c); C = [cos(k*t*pi/180) for t in th]; S = [sin(k*t*pi/180)/sin(k*60*pi/180) for t in th]
        r = [sum(x*y for x, y in zip(R, v)) for R in (C, S, eta)]
        A = sum(v[i]*v[j]*sin(k*(th[j]-th[i])*pi/180)/sin(k*60*pi/180) for i in range(4) for j in range(i+1, 4))
        M = matrix([C, S, list(eta)]); mi = []
        for j in range(4):
            cols = [i for i in range(4) if i != j]; mi.append((-1)**j*det(matrix([[M[a, b] for b in cols] for a in range(3)])))
        assert max(abs(x) for x in r) < 1e-40 and abs(A+2) < 1e-40 and max(abs(x-y) for x, y in zip(mi, v)) < 1e-40
    print("  ", al, "eta", eta, "closing equations, l(v) = 0, A(v) = -2, minors = v: ok")
c = [c0(k) for k in (1, 7, 13)]
print("   norm of c =", mp.nstr(c[0]*c[1]*c[2], 8), "  norm of 4cos^2(20)-1 =", mp.nstr((c[0]**2-1)*(c[1]**2-1)*(c[2]**2-1), 8))
print("Table 2 (16 embeddings of Q(sqrt2,sqrt3) (x) Q(zeta_8))")
def trig(m, s2, s3):                                                  # cos, sin of 15m degrees after sqrt2 -> s2, sqrt3 -> s3
    a, b = mpf(1), mpf(0); C, S = (s2*s3+s2)/4, (s2*s3-s2)/4
    for _ in range(m % 24): a, b = a*C-b*S, a*S+b*C
    return a, b
exp = {(15, 90, 120, 135): (1, lambda P, R, i: -(mpf(3)/2+i)*P*P+P*R-(mpf(3)/2-i)*R*R),
       (15, 90, 135, 120): (3, lambda P, R, i: -(P+R)**2/2),
       (30, 45, 120, 165): (3, lambda P, R, i: -(1-i)*P*P/2-(1+i)*R*R/2),
       (30, 45, 165, 120): (3, lambda P, R, i: i*(P*P-R*R))}
for al, (which, form) in exp.items():
    th = [t//15 for t in dirs(al)]; worst = mpf(0); D = set()
    for tau in (1, 3, 5, 7):                                          # embeddings of Q(zeta_8)
        z = mp.expjpi(mpf(tau)/4); i8 = z**2; r2 = z-z**3; eta = [z**(t % 8) for t in th]; etb = [z**((-t) % 8) for t in th]
        for P, R in ((mpf(1), mpf(0)), (mpf(0), mpf(1)), (mpf(2), mpf(-3)), (mpf(5), mpf(7))):   # three values determine a form
            val = {}
            for e2, e3 in itertools.product((1, -1), repeat=2):
                s2, s3 = e2*sqrt(mpf(2)), e3*sqrt(mpf(3)); cs = [trig(t, s2, s3) for t in th]; q = []
                for f in (2, 3):
                    v = [mpf(0)]*4; v[f] = mpf(1); v[1] = -cs[f][1]/cs[1][1]; v[0] = -v[1]*cs[1][0]-cs[f][0]; q.append(v)
                M = [sum(w[j]*(P*eta[j]+R*etb[j]) for j in range(4)) for w in q]
                u = [M[1]*q[0][j]-M[0]*q[1][j] for j in range(4)]
                val[e2, e3] = sum(u[a]*u[b]*trig(th[b]-th[a], s2, s3)[1]*2/s3 for a in range(4) for b in range(a+1, 4))
            comp = {k: sum(val[a, b]*f(a, b) for a in (1, -1) for b in (1, -1))/4/n for k, f, n in
                    ((1, lambda a, b: 1, 1), (2, lambda a, b: a, sqrt(mpf(2))), (3, lambda a, b: b, sqrt(mpf(3))), (6, lambda a, b: a*b, sqrt(mpf(6))))}
            worst = max(worst, abs(comp[2]-comp[6]-r2*(P*P+R*R)), abs(comp[which]-form(P, R, i8)))
    assert worst < 1e-40
    print("  ", al, "G2 - G6 = sqrt2 (P^2+R^2) and the form G%d: ok (error < 1e-40)" % which)
