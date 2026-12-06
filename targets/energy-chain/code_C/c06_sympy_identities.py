"""c06: symbolic checks of the algebra behind C1 and C4 (finite chains, exact)."""
import sympy as sp

c, th, x, y, f = sp.symbols('c theta x y f', real=True)
# (1.4)
ck = sp.expand(2*(c+x)**2*(c+y) - c*(c+x)**2 - 2*c*(c+x)*(c+y) - (-c**3 + c*x**2 + 2*c*x*y + 2*x**2*y))
# (1.5)
s, a0 = sp.symbols('s a0', real=True)
u0 = c + a0
phi_m1 = 2*s**2*u0 - c*s**2 - 2*c*s*u0
ck15 = sp.expand(phi_m1 + c**3 - c*(s-u0)**2 - (2*a0*(s**2-c**2) - c*a0**2))
# q identity
lhs = (1-th)*(c*x**2 + 2*c*x*y + 2*x**2*y) + c*th*(x-y)**2
rhs = c*(2*th-1)*(x-y)**2 + c*(1-th)*y**2 + 2*(1-th)*(c+y)*x**2
ckq = sp.expand(lhs - rhs)
print("(1.4):", ck, " (1.5):", ck15, " q-identity:", ckq)

# C1 on a finite chain of length n with weights chi_k (chi_n = 0 beyond), checked exactly
n = 5
u = sp.symbols('u0:%d' % (n + 1), nonnegative=True)  # u_0..u_n ; u_n is the frozen right neighbour
chi = sp.symbols('chi0:%d' % n, positive=True)
sq = sp.sqrt(f)
up = [f - u[0]*u[1]] + [u[k-1]**2 - u[k]*u[k+1] for k in range(1, n)]
dW = sum(chi[k]*2*(u[k]-c)*up[k] for k in range(n))
a = [u[k]-c for k in range(n+1)]
chiext = list(chi) + [0]
rhs = chi[0]*(2*a[0]*(f-c**2) - c*a[0]**2)
for k in range(n):
    t = chiext[k+1]/chi[k]
    q = c*(2*t-1)*(u[k]-u[k+1])**2 + c*(1-t)*(u[k+1]-c)**2 + 2*(1-t)*u[k+1]*(u[k]-c)**2
    rhs -= chi[k]*q
# finite truncation leaves the right-end flux term: chi_{n-1} * (Phi_{n-1}+c^3) contribution is inside q with chi_n=0
print("C1 finite-chain residual:", sp.simplify(sp.expand(dW - rhs)))

# C4(a) on a finite chain: two solutions, forcings f,g
g = sp.symbols('g', nonnegative=True)
v = sp.symbols('v0:%d' % (n + 1), nonnegative=True)
vp = [g - v[0]*v[1]] + [v[k-1]**2 - v[k]*v[k+1] for k in range(1, n)]
e = [u[k]-v[k] for k in range(n+1)]
sig = [(u[k]+v[k])/2 for k in range(n+1)]
lhs4 = sum(chi[k]*e[k]*(up[k]-vp[k]) for k in range(n))
rhs4 = chi[0]*(f-g)*e[0]
for k in range(n):
    t = chiext[k+1]/chi[k]
    rhs4 += chi[k]*((2*t-1)*sig[k]*e[k]*e[k+1] - sig[k+1]*e[k]**2)
print("C4(a) finite-chain residual:", sp.simplify(sp.expand(lhs4 - rhs4)))
