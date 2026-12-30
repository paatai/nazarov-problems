# Curated by Paata Ivanisvili
"""Symbolic check (sympy) of the algebraic identities of the paper; every printed number must be 0.  mu=(a+b)/2, h=(b-a)/2, d=1+h^2."""
import sympy as sp
mu, h = sp.symbols('mu h', positive=True); r = sp.Rational
d = 1+h**2; U = d+mu*h; V = d-mu*h; m = mu/sp.sqrt(d); q = mu**2-d; a = mu-h; b = mu+h
P = sp.log(U)-r(3, 2)*sp.log(d)+(a**2-m**2)/2; R = sp.log(V)-r(3, 2)*sp.log(d)+(b**2-m**2)/2; g = R-P
Da = lambda f: (sp.diff(f, mu)-sp.diff(f, h))/2
Db = lambda f: (sp.diff(f, mu)+sp.diff(f, h))/2
S = lambda e: sp.simplify(sp.factor(sp.together(e)))
Pa, Pb, Ra, Rb = [S(x) for x in (Da(P), Db(P), Da(R), Db(R))]; n = mu*(3-mu**2+3*h**2)
N = lambda x, k: x*(3-x**2)-5*(x**2-1)*k-4*x*k**2-(2*x**2-4)*k**3-4*x*k**4
Ma = U/(2*d**r(3, 2)); Mb = V/(2*d**r(3, 2)); Mab = mu*(1-2*h**2)/(4*d**r(5, 2)); s = Pa+Rb
out = {
 'M_a, M_b, M_ab': [S(Da(m)-Ma), S(Db(m)-Mb), S(Db(Ma)-Mab)],
 'U=1+bh, V=1-ah': [S(U-1-b*h), S(V-1+a*h)],
 'R_a, P_b': [S(Ra+h**2*n/(2*d**2*V)), S(Pb+h**2*n/(2*d**2*U))],
 'R_b, P_a': [S(Rb-h**2*N(a, h)/(2*d**2*V)), S(Pa-h**2*N(b, -h)/(2*d**2*U))],
 'R_b, P_a, second form': [S(Rb-h**2/2*(mu*(3-mu**2+h**2)/(d*V)-h*q/d*(1/V+1/d))), S(Pa-h**2/2*(mu*(3-mu**2+h**2)/(d*U)+h*q/d*(1/U+1/d)))],
 'g_h, g_mu, g_b': [S(sp.diff(g, h)-2*mu*h**2*(3-mu**2+h**2)/(U*V)), S(sp.diff(g, mu)+2*h**3*q/(U*V)), S(Db(g)-h**2*(a*(3-a**2)-4*h*(a**2-1)-4*a*h**2)/(U*V))],
 'J = P_a R_b - P_b R_a': [S(Pa*Rb-Pb*Ra+h**6*(m**2-1)**2/(U*V))],
 'M_a g_b - M_b g_a = (P_a+R_b)/sqrt d, M_a P_b = M_b R_a': [S(Ma*(Rb-Pb)-Mb*(Ra-Pa)-s/sp.sqrt(d)), S(Ma*Pb-Mb*Ra)],
 'density: m M_a M_b - M_ab': [S(m*Ma*Mb-Mab-h**2*n/(4*d**r(7, 2)))]}
A, B, p1, r4, pb, x, y = sp.symbols('A B p1 r4 pb x y'); ra = A*pb/B; gA = ra-p1; gB = r4-pb; K = A*gB-B*gA; Jj = p1*r4-pb*ra
Del = 1-p1*x-r4*y+Jj*x*y; Rr = (A*x+B*y-K*x*y)/Del
out['slope of a composition, derivatives'] = [S(sp.diff(Rr, x)-A*(1-y*gB)**2/Del**2), S(sp.diff(Rr, y)-B*(1+x*gA)**2/Del**2)]
if __name__ == "__main__":
    for k, v in out.items(): print("%-60s %s" % (k, v))
    print("ALL ZERO" if all(e == 0 for v in out.values() for e in v) else "ERROR")
