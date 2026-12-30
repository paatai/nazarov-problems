# Curated by Paata Ivanisvili
# N104 paper H, audit 2. Section 6: (1) expansion of h and the constant E_1; (2) a convex kink destroys the concavity of h (Lemma 6.3);
# (3) second case of Proposition 2.3 and the last remark of Section 10 for |x|^d: exact exponents of the caps.
from mpmath import mp, mpf, quad, log, exp, sqrt, diff
mp.dps = 40
def h(tau, a, F, al): return quad(F, [a*(tau/a)**(mpf(k)/40) for k in range(41)])**(1/al)
print("(1) al, p(x)=1+p1 x+p2 x^2/2 on the slice: tau^3 * h''(tau)/(2 sigma), tau=1e3, 1e5, 1e7  ->  E_1 (error of the order tau^(2-al) or 1/tau)")
for al, p1, p2 in ((mpf('4.5'), mpf('.3'), mpf('.2')), (mpf(3), mpf(1), mpf('.4')), (mpf(6), mpf(0), mpf(2)), (mpf('2.5'), mpf('-.5'), mpf('.1'))):
    E1 = p2/(2*(al-2))-p1**2/(2*(al-1)); F = lambda u: u**(al-1)*(1+p1/u+p2/(2*u*u)); s = (1/al)**(1/al)
    row = []
    for tau in (mpf(10)**3, mpf(10)**5, mpf(10)**7):
        H = h(tau, mpf(2), F, al); f, f1 = F(tau), diff(F, tau); H2 = (1/al)*(H**(1-al)*f1+(1-al)*f*H**(1-al)*f/(al*H**al))
        row.append(mp.nstr(tau**3*H2/(2*s), 8))
    print("   ", mp.nstr(al, 3), mp.nstr(p1, 3), mp.nstr(p2, 3), "computed", row, "E_1 =", mp.nstr(E1, 8), " E_1<=0 iff p2 <= p1^2 (al-2)/(al-1):", (E1 <= 0) == (p2 <= p1**2*(al-2)/(al-1)))
print("(2) Q(x)=1+k|x|, D=1.5, x_0=1/U, sign -: jump of (u Q/h)'/(uQ/h) at u=U before and after the kink (concavity needs both <= 0)")
D = mpf('1.5'); al = D+1; k = mpf('.3')
for U in (mpf(20), mpf(200)):
    F = lambda u: (u*(1+k*abs(1/U-1/u)))**D
    I = quad(F, [mpf(3), 10, U/2, U] if U > 20 else [mpf(3), 10, U]); r = F(U)/(al*I)
    print("    U =", int(U), " before:", mp.nstr((1-k/U)/U-r, 6), " after:", mp.nstr((1+k/U)/U-r, 6))
print("(3) |x|^d, small balls at e_1 -/+ u e_2, sigma=d u^2 delta_0/2: rate = max_{t<=1-delta_0}(sigma t-D(t)) must be >= (1-delta') sigma if (D*) held")
for d, u, d0, dp in ((1., .1, .5, .9), (2., .05, .2, .99), (5., .02, .8, .5)):
    N = 20000; g = lambda t: d/2*(log(1+mpf(u)**2)-log(1+(mpf(u)*(2*t-1))**2)); sg = d*u*u*d0/2
    m = max(sg*mpf(i)/N*(1-d0)-g(mpf(i)/N*(1-d0)) for i in range(N+1)); m2 = max(sg*t-g(t) for t in (mpf(1)/2+(1-mpf(d0)/2-mpf(1)/2)*mpf(i)/400 for i in range(401)))
    m1 = max(sg*mpf(i)/800-g(mpf(i)/800) for i in range(401))
    print(f"    d={d} u={u} delta0={d0} delta'={dp}: rate {float(m):.2e}, needed {(1-dp)*sg:.2e}, (D*) violated: {m < (1-dp)*sg};  Section 10: max on [1/2,1-delta0/2] = {float(m2):.2e} < max on [0,1/2] = {float(m1):.1e} < sigma = {sg:.2e}: {m2 < m1 < sg}")
