"""Rescaling lemma for general N and general target Theta (constructor_E.md, section 5):
with theta_lm = Theta_lm / (rho_l rho_m) and the substitution of Lemma 1.2, every residual equals a rho-monomial times
the residual of the Theta-system.  Theta symbolic (independent symbols), N = 4."""
import sympy as sp
import sysn

N = 4
rho = sp.symbols(f'rho1:{N+1}', positive=True)
Th = {}
for l in range(N):
    for m in range(l + 1, N):
        Th[(l, m)] = Th[(m, l)] = sp.Symbol(f'T{l+1}{m+1}', positive=True)
T = [[0 if l == m else Th[(l, m)] / (rho[l] * rho[m]) for m in range(N)] for l in range(N)]
T1 = [[0 if l == m else Th[(l, m)] for m in range(N)] for l in range(N)]
R, I = sysn.build(N, T)
R1, I1 = sysn.build(N, T1)
V = I['V']
sub = {}
for l in range(N):
    sub[V['s'][l]] = rho[l] * V['s'][l]
    sub[V['x'][l]] = V['x'][l] / rho[l]
    sub[V['y'][l]] = V['y'][l] / rho[l]
    sub[V['w'][l]] = rho[l] * V['w'][l]
    sub[V['a'][l]] = rho[l] * V['a'][l]
    sub[V['e'][l]] = V['e'][l] / rho[l]
    sub[V['k'][l]] = V['k'][l] / rho[l]
ok = True
for key in R:
    q = sp.factor(sp.together(R[key].subs(sub, simultaneous=True) / R1[key]))
    num, den = sp.fraction(q)
    good = (q.free_symbols <= set(rho)) and sp.Poly(num, *rho).is_monomial and sp.Poly(den, *rho).is_monomial
    ok &= good
    if not good:
        print('fail', key, q)
print(f'N={N}, symbolic Theta: every residual = rho-monomial * Theta-residual: {ok}')
