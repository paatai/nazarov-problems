# Curated by Paata Ivanisvili
# Symbolic check of the divergence computation in Lemma 5.3 (a), of (5.2) and of the change of variables (5.5).
import sympy as sp
lam, t, g, s = sp.symbols('lam t g s', real=True)
k = sp.Function('k')(g); ch = sp.Function('chi')(t); et = sp.Function('eta')(lam)
Hx = lambda F: sp.diff(F, t)
Hy = lambda F: (1 - sp.exp(t)*g)*sp.diff(F, t) + sp.exp(t)*g/2*sp.diff(F, lam) + sp.exp(t)*(1 - g**2)*sp.diff(F, g)
Hz = lambda F: -(1 - sp.exp(-t)*g)*sp.diff(F, t) + sp.exp(-t)*g/2*sp.diff(F, lam) + sp.exp(-t)*(1 - g**2)*sp.diff(F, g)
w = sp.exp(-2*s*lam)
Ny = w*et*ch*k*sp.exp(-t); Nx = w*et*ch*k*(g - sp.exp(-t))
Mbar = sp.diff((1 - g**2)**((s - 1)/2)*k, g)*(1 - g**2)**(-(s - 3)/2)
res = Hx(Nx) + Hy(Ny) - w*et*ch*Mbar - w*g/2*ch*k*sp.diff(et, lam)
print('Lemma 5.3 (a), residual:', sp.simplify(sp.expand(res)))
# brackets in these coordinates
F = sp.Function('F')(lam, t, g)
print('[Hx,Hy]-(Hy-Hx):', sp.simplify(sp.expand(Hx(Hy(F)) - Hy(Hx(F)) - Hy(F) + Hx(F))))
print('[Hx,Hz]+Hx+Hz:', sp.simplify(sp.expand(Hx(Hz(F)) - Hz(Hx(F)) + Hx(F) + Hz(F))))
print('[Hy,Hz]-(Hy-Hz):', sp.simplify(sp.expand(Hy(Hz(F)) - Hz(Hy(F)) - Hy(F) + Hz(F))))
# (5.2) at y: Es^2 - Hy^2 = (p r)^{-s} d_{log p} d_{log r} (p r)^s at fixed angle at y, tested on a function of (p,q,gamma)
a, b, c = sp.symbols('a b c', real=True)      # log p, log r, cos(theta_y)
p, r = sp.exp(a), sp.exp(b); q2 = p**2 + r**2 - 2*p*r*c; q = sp.sqrt(q2)
test = lambda L, T, G: sp.exp(sp.Rational(1, 3)*L)*(1 + T)*(2 + G)**2
F0 = test(lam, t, g)
Es = lambda F: sp.diff(F, lam)/2 + s*F
lhs = Es(Es(F0)) - Hy(Hy(F0))
sub = {lam: (a + sp.log(q))/2, t: a - sp.log(q), g: (p - r*c)/q}
Fy = F0.subs(sub, simultaneous=True)
rhs = sp.exp(-s*(a + b))*sp.diff(sp.exp(s*(a + b))*Fy, a, b)
vals = {a: 0.3, b: -0.4, c: 0.35, s: 1.7}
print('(5.2) at y, numerical difference:', sp.N(lhs.subs(sub, simultaneous=True).subs(vals) - rhs.subs(vals)))
