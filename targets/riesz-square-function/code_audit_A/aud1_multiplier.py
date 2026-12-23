# Curated by Paata Ivanisvili
"""Hostile audit A, script 1: independent recomputation of the Mellin multiplier b_l(tau).

Route (different from the report, which uses Hecke's identity and analytic continuation):
expand |y-z|^{1-s} in powers of |y|/|z| (Funk-Hecke coefficients = 2F1 series)

   int_S |rho w - w'|^{1-s} Y_l(w') dsigma(w') = Y_l(w) sum_j a_j rho^{l+2j},   0<=rho<1,
   a_j = |S| (h)_l/(d/2)_l * (l+h)_j (h-d/2+1)_j / ( (l+d/2)_j j! ),   h=(s-1)/2,

apply (1 - rho d/drho), subtract the value at 0, use the homogeneity for rho>1, and integrate
term by term against e^{-zeta t}.  This gives, for |Re zeta|<1,

   Lambda_l(zeta) = -zeta sum_{j>=0} a_j [ 1/(l+2j-1-zeta) + 1/(l+2j+s+zeta) ],

and b_l(tau) = Re Lambda_l(i tau)/pi, that is

   b_l(tau) = (tau^2/pi) sum_j a_j [ 1/((l+2j-1)^2+tau^2) - 1/((l+2j+s)^2+tau^2) ].      (S)

(S) is compared, with 40 digits, with the claimed closed form
   b_l(tau) = c(s,d) tau Im k_l(tau),  c(s,d)=pi^{d/2-1} Gamma((d+1-s)/2)/Gamma((s-1)/2).
The terms of (S) decay like j^{-(d+4-s)}(1 + c_1/j + ...); the partial sums at N, 2N, 4N, ... are
extrapolated by Richardson's method.
"""
import mpmath as mp
import random, time
mp.mp.dps = 40

def k(l, s, d, tau):
    i = mp.mpc(0, 1)
    return (mp.gamma((l+s+i*tau)/2)*mp.gamma((l-1-i*tau)/2)
            / (mp.gamma((l+d-s-i*tau)/2)*mp.gamma((l+d+1+i*tau)/2)))

def c(s, d):
    return mp.pi**(mp.mpf(d)/2-1)*mp.gamma((d+1-s)/2)/mp.gamma((s-1)/2)

def b_closed(l, s, d, tau):
    return c(s, d)*tau*mp.im(k(l, s, d, tau))

def b_series(l, s, d, taus, N0=64, K=7):
    h = (s-1)/2
    S = 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
    a = S*mp.rf(h, l)/mp.rf(mp.mpf(d)/2, l)
    A, B, C = l+h, h-mp.mpf(d)/2+1, l+mp.mpf(d)/2
    t2 = [t*t for t in taus]
    tot = [mp.mpf(0)]*len(taus); marks = {N0*2**i for i in range(K+1)}; saved = []
    for j in range(N0*2**K+1):
        if j in marks:
            saved.append(list(tot))
        n = l+2*j; x = (n-1)**2; y = (n+s)**2
        for i, q in enumerate(t2):
            tot[i] += a*(y-x)/((x+q)*(y+q))
        a = a*(A+j)*(B+j)/((C+j)*(j+1))
    out = []
    al = d+3-s
    for i, t in enumerate(taus):
        T = [row[i] for row in saved]
        for m in range(len(T)-1):
            f = mp.mpf(2)**(al+m)
            T = [(f*T[r+1]-T[r])/(f-1) for r in range(len(T)-1)]
        out.append(t*t/mp.pi*T[0])
    return out

if __name__ == "__main__":
    random.seed(12); t0 = time.time()
    worst = mp.mpf(0); n = 0; neg = 0
    special = [(2, '1.01'), (2, '1.5'), (2, '1.99'), (3, '1.0001'), (3, '1.5'), (3, 2), (3, '2.999'), (4, 2), (4, '2.5'), (4, 3),
               (5, 2), (5, 3), (6, 3), (7, 3), (8, 4), (9, 4), (10, 5), (11, '5.5'), (11, 5), (12, 5), (12, 6), (12, '5.35'), (15, 4), (16, 4), (30, 3), (30, 15)]
    cases = [(d, mp.mpf(s)) for d, s in special]
    for _ in range(14):
        d = random.randint(2, 14); s = mp.mpf(random.uniform(1.001, d-0.001)); cases.append((d, s))
    taus = [mp.mpf(t) for t in ('1e-6', '1e-3', '0.1', '0.7', '1', '3', '10', '30')]
    for d, s in cases:
        w = mp.mpf(0)
        for l in (0, 1, 2, 3, 7, 20):
            bs = b_series(l, s, d, taus)
            for t, b in zip(taus, bs):
                a = b_closed(l, s, d, t)
                rel = abs(a-b)/(abs(a)+abs(b))
                w = max(w, rel); n += 1
                if a <= 0:
                    neg += 1
                    print("   non-positive value: d=%d s=%s l=%d tau=%s b=%s" % (d, mp.nstr(s, 6), l, mp.nstr(t, 4), mp.nstr(a, 8)))
        worst = max(worst, w)
        print("d=%2d s=%-9s worst relative difference %s   (%.0f s)" % (d, mp.nstr(s, 7), mp.nstr(w, 3), time.time()-t0), flush=True)
    print("closed form against the series (S): %d values, worst relative difference %s, non-positive values %d" % (n, mp.nstr(worst, 3), neg))
    # l=1, tau->0 and the constant b_1(0)
    for d, s in [(3, mp.mpf('1.5')), (4, mp.mpf(2)), (11, mp.mpf('5.5'))]:
        lim = 2*c(s, d)*mp.gamma((1+s)/2)/(mp.gamma((1+d-s)/2)*mp.gamma(mp.mpf(d+2)/2))
        print("b_1(0):", d, s, mp.nstr(lim, 15), mp.nstr(b_series(1, s, d, [mp.mpf('1e-12')])[0], 15))
    # large tau: b_l(tau) tau^{d+1-s} -> 2 c M N 2^{d+1-s}, M=(s+1)/2, N=(d-s+1)/2
    for d, s in [(3, mp.mpf('1.5')), (4, mp.mpf(2)), (11, mp.mpf('5.5'))]:
        for l in (0, 1, 5):
            t = mp.mpf(10)**5
            pred = 2*c(s, d)*(s+1)/2*(d-s+1)/2*mp.mpf(2)**(d+1-s)
            print("large tau:", d, s, l, mp.nstr(b_closed(l, s, d, t)*t**(d+1-s), 12), mp.nstr(pred, 12))
