# Curated by Paata Ivanisvili
"""Ball arithmetic (python-flint), independent of certificate.py:
(1) Im N(z;a) > 0 certified on a grid of the closed upper half plane; N from U(z;t)=conj(Gamma(1-conj z) U_Tr(1-conj z,1,-t+i0)), Lambda=1F1(1-z;1;-t)
    and Lemma 4.1 (tU'(z)=zU(z+1)-(z+t)U(z)).
(2) V(x;t)=sqrt(t)e^t|U(x;t)|^2 increasing in t (certified at consecutive grid points).
(3) Theorem 1 for large random index sets (k up to 240, arb matrices, 3000 bits): 1 - r(a)^2/|r|^2 > 0 certified."""
import random, time
from flint import arb, acb, arb_mat, ctx, fmpq
random.seed(5); t0 = time.time(); ctx.prec = 260
pi = arb.pi()


def LU(z, t):                                          # Lambda(z;t), U(z;t) for t>0
    one = acb(1); L = acb(-t).hypgeom_1f1(one-z, one); w = one-z.conjugate(); return L, (w.gamma()*acb(-t).hypgeom_u(w, one)).conjugate()


def N(z, a):
    a = arb(a); L, A = LU(z, a); L1, B = LU(z+1, a); return (z*B/A-z-a+L/A)-(z-z*A/B+L1/B)


# agreement of U with the characterization (4.3)
z = acb(arb('0.3'), arb('0.7')); s = arb('1e-40'); L, U = LU(z, s); print("(4.3) at t=1e-40:", (U+arb(s).log()-(acb(0, pi)-2*arb.const_euler()-(1-z).digamma())).abs_upper().str(5))
ok = un = 0; lo = None
for a in ('0.05', '0.5', '2', '6', '25', '60'):
    for y in ('0', '0.01', '0.2', '1', '4', '15'):
        for k in range(-80, 141, 4):
            x = arb(k)/10+arb('0.037'); v = N(acb(x, arb(y)), arb(a)).imag
            if v > 0: ok += 1; lo = v if lo is None or v < lo else lo
            else: un += 1
print("(1) Im N>0 certified at %d grid points (a=.05,.5,2,6,25,60; -8<=x<=14; y=0,.01,.2,1,4,15), not certified: %d; smallest value %s;  %.0f s" % (ok, un, lo.str(5), time.time()-t0), flush=True)
ctx.prec = 900; c = f = 0
for _ in range(60):
    x = arb(random.uniform(-15, 15)); 
    if abs(float(x)-round(float(x))) < .02: continue
    prev = None
    for i in range(24):
        t = (arb(-6)+arb(i)*arb(11)/23).exp(); V = t.sqrt()*t.exp()*abs(LU(acb(x), t)[1])**2
        if prev is not None: c += V > prev; f += not V > prev
        prev = V
print("(2) V(x;t) strictly increasing at consecutive points: certified %d, not certified %d;  %.0f s" % (c, f, time.time()-t0), flush=True)
ctx.prec = 3000


def ratio(k, J, a):                                    # 1-r(a)^2/|r|^2 for J subset {0..k-1}
    d = [arb(1)]; aa = arb(a)
    for j in range(1, k+1):                            # L_j^{(-1)}(a): three-term recurrence j d_j = (2j-2-a) d_{j-1} - (j-2) d_{j-2}
        d.append(((2*j-2-aa)*d[j-1]-(j-2)*(d[j-2] if j > 1 else 0))/j if j > 1 else -aa)
    v = [sum(d[:m+1], arb(0)) for m in range(k+1)]; g = lambda m, n: sum((d[m-q]*d[n-q] for q in range(min(m, n)+1)), arb(0)); n = len(J)
    if not n: return 1-v[k]**2/g(k, k)
    A = arb_mat([[g(i, j) for j in J] for i in J]); b = arb_mat([[g(i, k)] for i in J]); c = A.solve(b); nr = g(k, k)-sum((c[i, 0]*b[i, 0] for i in range(n)), arb(0)); ra = v[k]-sum((c[i, 0]*v[J[i]] for i in range(n)), arb(0)); return 1-ra**2/nr
good = bad = 0; worst = None
for _ in range(120):
    k = random.randint(60, 240); n = random.randint(0, min(60, k-1)); J = sorted(random.sample(range(k), n)); a = fmpq(random.randint(1, 3000), random.choice([10, 100, 1000])); v = ratio(k, J, a)
    if v > 0: good += 1; worst = (v, k, n, a) if worst is None or v < worst[0] else worst
    else: bad += 1
print("(3) Theorem 1, k<=240, |J|<=60, a<=300: 1-r(a)^2/|r|^2>0 certified in %d cases, not certified %d; smallest %s at k=%d, |J|=%d, a=%s;  %.0f s" % (good, bad, worst[0].str(4), worst[1], worst[2], worst[3], time.time()-t0))
