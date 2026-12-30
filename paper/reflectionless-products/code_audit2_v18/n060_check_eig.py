# Curated by Paata Ivanisvili
# (1) identity (CFeig) for the half-space solution V = (|(x_d,y)| - x_d)^{alpha/2}: ratio of the two integrals on S^d
#     against Lambda_a = a(a+d-alpha), a = alpha/2;
# (2) the field of (x_d)_+^{beta/2}: W(t) - W(0) = c' |t|^{alpha/2} for t<0 with c'>0, 0 for t>0;
# (3) field of the slab density (1-t^2)^{beta/2} is linear on the slab (external linear field would give more solutions).
from mpmath import mp, mpf, quad, sin, cos, pi, inf, sqrt
mp.dps = 20
for d in (2, 3):
    for al in (mpf('1.2'), mpf('1.5'), mpf('1.8')):
        a = al/2
        # V = (r - x_d)^a with r = |(x_d,y)|, independent of the other d-1 variables; V = r^a w(th), w = (1-cos th)^a.
        # S^d: r = sin(psi), measure cos(psi)^(d-2) sin(psi) dpsi dth, weight |y|^(1-al) = (r sin th)^(1-al),
        # |grad_S V|^2 = r^(2a-2)(a^2 w^2 + w'^2) - a^2 r^(2a) w^2.
        W0 = quad(lambda t: (2*sin(t/2)**2)**(2*a)*sin(t)**(1-al), [0, pi/4, pi/2, 3*pi/4, pi])
        W1 = quad(lambda t: (a*(2*sin(t/2)**2)**(a-1)*sin(t))**2*sin(t)**(1-al), [0, pi/4, pi/2, 3*pi/4, pi])
        R = lambda p: quad(lambda s: sin(s)**(p+1+1-al)*cos(s)**(d-2), [0, pi/4, pi/2])
        num = R(2*a-2)*(a*a*W0 + W1) - a*a*R(2*a)*W0
        den = R(2*a)*W0
        print('d=%d alpha=%s ratio=%s Lambda_a=%s gap=%s' % (d, al, mp.nstr(num/den, 12), mp.nstr(a*(a+d-al), 12), d+1-al))
for be in (mpf('0.3'), mpf('0.7')):
    k = lambda u: (1 if u > 0 else -1)*abs(u)**(-be)
    def dW(t):   # W(t)-W(0) for nu = tau_+^{be/2}
        f = lambda x: (k(t-x) + x**(-be))*x**(be/2)
        pts = [0, 1, 10, 1000, inf] if t < 0 else [0, t, 2*t, 10*t, 1000*t, inf]
        return quad(f, pts)
    v = [dW(mpf(x)) for x in (-1, -2, 1, 3)]
    print('beta=%s: W(-1)-W(0)=%s, ratio W(-2)/W(-1) / 2^(alpha/2) = %s, W(1)-W(0)=%s, W(3)-W(0)=%s' % (be, mp.nstr(v[0], 8), mp.nstr(v[1]/v[0]/2**(1-be/2), 8), mp.nstr(v[2], 4), mp.nstr(v[3], 4)))
    g = lambda t: quad(lambda x: k(t-x)*(1-x*x)**(be/2), [-1, t, 1])
    print('   slab: field(0.2)/0.2=%s field(0.7)/0.7=%s' % (mp.nstr(g(mpf('0.2'))/mpf('0.2'), 8), mp.nstr(g(mpf('0.7'))/mpf('0.7'), 8)))
