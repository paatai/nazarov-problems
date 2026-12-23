# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 3, d = 4: independent evaluation of M by the closed formula of Nazarov-Ryabogin-Zvavitch (2013, Theorem 3):
#   M = pi sqrt(1+s^2) ( int_{f>t} f^2 dX - t^2 mu(t)/3 ),  mu(t) = |{f>t}|,  s = 2t/mu(t),  <u,e>^2 = s^2/(1+s^2),
# f = meridian (radius as a function of the axial coordinate).  Compared with Mmax of equator_exact.py (slices in the direction u, maximum over t),
# and with the leading coefficient (3.3).  Pairs with exactly equal projections as in equator_exact.py.
from equator_exact import *
def closed(H, r):
    H1 = [n*c for n, c in enumerate(H)][1:]+[mpf(0)]; H2 = [n*c for n, c in enumerate(H1)][1:]+[mpf(0)]
    p = lambda y: horner(H, y)-y*horner(H1, y); q = lambda y: p(y)+(1-y*y)*horner(H2, y); X = lambda y: y*horner(H, y)+(1-y*y)*horner(H1, y)
    f = lambda y: sqrt(1-y*y)*p(y); s = sqrt(1/r**2-1)
    def ends(yp):                              # yp > 0: right end; the left end has the same radius
        t = f(yp); return t, findroot(lambda z: f(-z)-t, (yp, yp*mpf('1.0001')), solver='secant', tol=mpf(10)**-90, verify=False)
    def g(yp): t, ym = ends(yp); return 2*t-s*(X(yp)-X(-ym))
    y0 = r*H[0]/(H[0]+2*H[2]); yp = findroot(g, (y0, y0*mpf('1.001')), solver='secant', tol=mpf(10)**-70, verify=False); t, ym = ends(yp)
    c, h = (yp-ym)/2, (yp+ym)/2; I = sum(w*h*f(c+h*x)**2*q(c+h*x) for x, w in G)
    return pi*sqrt(1+s*s)*(I-t*t*(X(yp)-X(-ym))/3)
print('Curated by Paata Ivanisvili\n'); al, be, d = mpf('0.11'), mpf('0.17'), 4
for i, j in ((1, 1), (2, 1)):
    a = pad([mpf(0)]*(2*i+1)+[al, 0, mpf('0.07'), 0, mpf('-0.05')]); b = pad([mpf(0)]*(2*j+1)+[be, 0, mpf('-0.06'), 0, mpf('0.04')]); e = pad(['1.3', 0, '0.12', 0, '-0.08', 0, '0.03'])
    o1 = [x/2 for x in add(a, b)]; o2 = [x/2 for x in add(b, a, -1)]; H1_, H2_ = add(even_part_from_projection(e, o2, o1, d), o1), add(e, o2)
    for r in (mpf('0.08'), mpf('0.02')):
        A, B = closed(H1_, r), closed(H2_, r); A2, B2 = Mmax(H1_, r, d), Mmax(H2_, r, d)
        print('d=4 i=%d j=%d r=%.2f  closed-slices: %s, %s   quotient (closed) %s' % (i, j, float(r), mp.nstr(A-A2, 2), mp.nstr(B-B2, 2), mp.nstr((A-B)/r**(2*i+2*j), 12)), flush=True)
