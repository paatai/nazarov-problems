# Curated by Paata Ivanisvili
"""Certificate (C6f), Case IV of Lemma 7.3, all zones at once: for t = sqrt3-a in [0,0.327] and b = sqrt3-t*y put gh = g(a,b)/t^4.
(i) gh < 0.48 for y in [-1.45,1], and g_b < 0 at y = -1.45;  (ii) gh < 0.3 for y in [0,1].
Formula without cancellation: g = (2 mu h^3/d^3)((3-mu^2)/3+2h^2+h^4) - 2 z^5 s(z^2), z = mu h/d, s(x) = sum_k x^k/(2k+5) >= 1/5+x/7+x^2/9;
the sign of g_b is that of a(3-a^2)-4h(a^2-1)-4ah^2 = t(a(sqrt3+a)-4H(a^2-1)-4atH^2), h = tH."""
from scaled import *
def gh(t, y):
    H = (1-y)/2; C = (1+y)/2; mu = S3-t*C; h = t*H; d = 1+h*h; q = mu*H/d; x = sq(t*q); q2 = q*q
    return 2*mu*H*H*H/(d*d*d)*(C*(2*S3-t*C)/3+2*t*H*H+t*t*t*H*H*H*H)-2*t*q2*q2*q*(ONE/5+x/7+x*x/9)
def below(bound, y0):
    """number of boxes of a bisection which proves gh < bound on [0,0.327] x [y0,1]"""
    st = [(t, y) for t in cells(0, "0.327", 20) for y in cells(y0, 1, 40)]; n = 0
    while st:
        t, y = st.pop(); n += 1; assert n < 10**6
        if gh(t, y) < bound: continue
        if 3*t.rad() > y.rad(): c = arb(t.mid()); st += [(hull(lo(t), c), y), (hull(c, up(t)), y)]
        else: c = arb(y.mid()); st += [(t, hull(lo(y), c)), (t, hull(c, up(y)))]
    return n
def main():
    n1 = below(arb("0.48"), "-1.45"); n2 = below(arb("0.3"), 0); H = arb("1.225"); ok = True
    for t in cells(0, "0.327", 100): a = S3-t; ok = ok and a*(S3+a)-4*H*(a*a-1)-4*a*t*H*H < 0
    print("g(a,b) < 0.48 (sqrt3-a)^4 for all b: %d boxes;  g(a,b) < 0.3 (sqrt3-a)^4 for b<=sqrt3: %d boxes;  g_b<0 at y=-1.45: %s" % (n1, n2, ok))
    print("(C6f) CERTIFIED" if ok else "(C6f) FAILED")
if __name__ == "__main__": main()
