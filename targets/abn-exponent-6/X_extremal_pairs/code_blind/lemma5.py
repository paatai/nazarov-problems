# Curated by Paata Ivanisvili
# Certificate for Lemma 5 (interval arithmetic, mpmath.iv, outward rounding).
# On [p0,p1]: rho and z=2P(rho) are decreasing in p, c+ is increasing in p.
from mpmath import iv, mp, mpf, sqrt, atan, pi, findroot
iv.prec = 80; mp.prec = 80
def at(x): # interval arctan, x>0: monotone, evaluated by mp with a safety margin
    lo, hi = mpf(x.a), mpf(x.b)
    return iv.mpf([atan(lo) - mpf(2)**-60, atan(hi) + mpf(2)**-60])
def I(c): return 2*c/iv.sqrt(c*c-1)*at(iv.sqrt((c+1)/(c-1))) - iv.pi/2
def P(s):
    if mpf(s.b) <= 0: return iv.mpf(0)
    lo = max(mpf(s.a), mpf(0)); s = iv.mpf([lo, mpf(s.b)])
    return 2/iv.pi*at(iv.sqrt(s/(1+s)))
def rho_up(p): # certified upper bound of rho(p): (4/pi) I(1+2r) <= p
    f = lambda r: 4/pi*(2*(1+2*r)/sqrt((1+2*r)**2-1)*atan(sqrt((2+2*r)/(2*r)))-pi/2)-p
    lo, hi = mpf('1e-6'), mpf(10)
    for _ in range(70):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    r = hi + mpf('1e-9')
    assert mpf((4/iv.pi*I(1+2*iv.mpf(r))).b) <= p
    return r
def scan(a, b, n, withz):
    best = (mpf(0), None)
    for i in range(n):
        p0 = mpf(a)+(mpf(b)-mpf(a))*i/n; p1 = mpf(a)+(mpf(b)-mpf(a))*(i+1)/n
        r = iv.mpf(rho_up(p0)); q = iv.mpf(p1)
        cp = P(q-iv.mpf('0.5'))+P(q-iv.mpf('1.5'))
        v = (1+2*r)*(cp+(2*P(r) if withz else 0))
        if mpf(v.b) > best[0]: best = (mpf(v.b), p0)
    return best
v1 = scan('0.5', '1.5', 1000, False); print('sup e c+ on [.5,1.5] <=', mp.nstr(v1[0], 8), 'near p =', mp.nstr(v1[1], 5))
v2 = scan('1.5', '4', 2500, True);   print('sup e(c+ + z) on [1.5,4] <=', mp.nstr(v2[0], 8), 'near p =', mp.nstr(v2[1], 5))
r = iv.mpf(rho_up(mpf(4))); t = (1+2*r)*(1+2*P(r)); print('tail p>=4: e(1+z) <=', mp.nstr(mpf(t.b), 8))
assert v1[0] < mpf('0.84') and v2[0] < mpf('1.985') and mpf(t.b) < mpf('1.985'); print('Lemma 5 certified')
# constants used in Section 2.5 (r = 1/1000, p >= .24, q <= .001, s(1+s) = .47^2)
rr = iv.mpf('0.001'); s2 = iv.mpf('0.25')+iv.mpf('0.47')**2
print('(1+2r) X_{J_r}(1/2+s) <=', mp.nstr(mpf(((1+2*rr)*iv.sqrt(s2/(s2-(iv.mpf('0.5')+rr)**2))).b), 8), '< 1.478')
