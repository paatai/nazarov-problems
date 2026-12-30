# Curated by Paata Ivanisvili
# Hostile audit of N130, point 4: explicit functions with mass near the corner x=0, xi=0.  For each M: smallest a = |E|, b = |Sigma| with (1.1)
# (best sets), number J of the dyadic scales of E, and the two quantities of (1.2): r = ab/M and Q = J ab log^2(2+M)/M.
# Theorem 1 would be contradicted by a family with mass in the box {|x|<=c1 M/b, |xi|<=b} and Q -> 0.
import mpmath as mp, numpy as np
mp.mp.dps = 40
def tail_inv(F, target, hi):                 # smallest a>=0 with F(a)<=target, F decreasing
    if F(mp.mpf(0)) <= target: return mp.mpf(0)
    lo, hi = mp.mpf(0), mp.mpf(hi)
    while F(hi) > target: hi *= 2
    for _ in range(80):
        m = (lo+hi)/2
        if F(m) <= target: hi = m
        else: lo = m
    return hi
gaussT = lambda a: mp.erfc(mp.sqrt(2*mp.pi)*a)/2
def J_E(intervals, a):                       # intervals (l,r), 0<=l<r : E = union of (-r,-l)
    if a == 0: return 1
    R = max(r for l, r in intervals); J = 1; i = 0
    while 2**i*a < R:
        lo, up = 2**i*a, 2**(i+1)*a
        if any(min(r, up) > max(l, lo) for l, r in intervals): J += 1
        i += 1
    return J
def show(name, M, a, b, J):
    r = a*b/M; Q = J*a*b*mp.log(2+M)**2/M
    print(f"{name:38s} M={M:4d} a={mp.nstr(a,5):>9s} b={mp.nstr(b,5):>9s} J={J:3d}  ab/M={mp.nstr(r,4):>8s}  Q={mp.nstr(Q,4)}")
def hermite_tail(n):
    x = np.linspace(0, 14, 140001); y = np.sqrt(2*np.pi)*x; lg = np.zeros_like(x)
    h0 = np.ones_like(x); h1 = np.sqrt(2)*y; base = -y**2/2+0.25*np.log(2.0)
    a, b = (h0, h1) if n >= 1 else (h0, h0)
    sc = np.zeros_like(x)
    for k in range(1, n):
        a, b = b, np.sqrt(2/(k+1))*y*b-np.sqrt(k/(k+1))*a
        s = np.maximum(np.abs(a), np.abs(b))+1e-300; a, b, sc = a/s, b/s, sc+np.log(s)
    ll = 2*(np.log(np.abs(b)+1e-300)+sc+base); dx = x[1]-x[0]
    rev = np.logaddexp.accumulate(ll[::-1])[::-1]+np.log(dx)
    return x, rev
for M in (5, 20, 80):
    t = mp.exp(-2*M); aG = tail_inv(gaussT, t, 1)
    show("Gaussian", M, aG, aG, J_E([(0, aG)], aG))
    show("chirp e^{-pi x^2(1+5i)}", M, aG, aG*mp.sqrt(26), 1)
    for n in (10, 60):
        x, lt = hermite_tail(n); k = int(np.argmax(lt <= -2*M)); a = mp.mpf(float(x[k]))
        show(f"Hermite function n={n}", M, a, a, 1)
    # Gaussians at -10*4^j with weights 2^{-j}, j=0 at the corner; gaps; Sigma from the common factor g(xi)
    a = aG; iv = [(0, aG)]; j = 1
    while j*mp.log(2) < M:
        h = tail_inv(lambda s: 4**(-j)*2*gaussT(s), t/(2*M), 1); X = 10*4**j
        if h > 0: iv.append((X-h, X+h)); a += 2*h
        j += 1
    show("shifted Gaussians, gaps, 2^-j", M, a, aG, J_E(iv, a))
    # one-sided exponential e^{-x} on x>0: E empty; b from (1/pi) arctan(1/(2 pi b)) = e^{-2M}
    b = 1/(2*mp.pi*mp.tan(mp.pi*t)); print(f"{'exp(-x) on x>0':38s} M={M:4d} a=0, b={mp.nstr(b,5)}; mass of f on |x|<=c1 M/b, c1=1e-5: {mp.nstr(2*mp.mpf('1e-5')*M/b,3)}  <= e^(-2 c1 M) = {mp.nstr(mp.exp(-2e-5*M),6)}")
print("Extremal functions of item (i) of the sheet (Mellin cut-off): J <= 2, ab/M -> 1/(2 pi^2) =", mp.nstr(1/(2*mp.pi**2), 5))
