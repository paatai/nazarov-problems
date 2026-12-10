"""Weighted rescaling of the (P_n) system (my derivation).

Weights: Lam = dilation of E_3, Tt = dilation of the e_3-axis (together the linear map diag(Lam, Lam, Tt), under which
c -> Lam^2 Tt c), and formal factors rho_l (one per line, not geometric), with theta_lm -> rho_l rho_m theta_lm.
Weights (exponents of Lam, Tt, rho_l):
  sq: (0,1,0)        s_l: (1,0,-1)         k0: (0,1,0)       k_l: (1,0,+1)
  a0, d0: (2,0,0)    x_l, y_l: (1,0,+1)    z3: (0,1,0)       a_l: (1,1,-1)      e_l: (1,1,+1)
  w_l: (1,0,-1)      v_l: (0,1,0)
Check: after the substitution every P_r (kappa form, general theta, general masses) equals a monomial in (Lam, Tt, rho) times P_r.
"""
import sympy as sp
from system_E import make_vars, kappa_system


def run(N):
    names, V = make_vars(N, with_masses=True)
    L = range(1, N + 1)
    t = {(l, m): sp.Symbol(f't{l}{m}', positive=True) for l in L for m in L if l < m}
    Lam, Tt = sp.symbols('Lam Tt', positive=True)
    rho = {l: sp.Symbol(f'rho{l}', positive=True) for l in L}
    masses = {'sq': V['sq'], **{l: V[f's{l}'] for l in L}}
    P = kappa_system(N, V, t, masses)
    sub = {V['sq']: Tt * V['sq'], V['k0']: Tt * V['k0'], V['a0']: Lam**2 * V['a0'], V['d0']: Lam**2 * V['d0'],
           V['z3']: Tt * V['z3']}
    for l in L:
        sub[V[f's{l}']] = Lam / rho[l] * V[f's{l}']
        sub[V[f'k{l}']] = Lam * rho[l] * V[f'k{l}']
        sub[V[f'x{l}']] = Lam * rho[l] * V[f'x{l}']
        sub[V[f'y{l}']] = Lam * rho[l] * V[f'y{l}']
        sub[V[f'a{l}']] = Lam * Tt / rho[l] * V[f'a{l}']
        sub[V[f'e{l}']] = Lam * Tt * rho[l] * V[f'e{l}']
        sub[V[f'w{l}']] = Lam / rho[l] * V[f'w{l}']
        sub[V[f'v{l}']] = Tt * V[f'v{l}']
    tsub = {t[(l, m)]: rho[l] * rho[m] * t[(l, m)] for (l, m) in t}
    allok = True
    for r, p in P.items():
        q = sp.expand(p.xreplace({**sub, **tsub}))
        ratio = sp.factor(sp.cancel(q / sp.expand(p)))
        allowed = {Lam, Tt} | set(rho.values())
        pw = sp.powsimp(ratio).as_powers_dict()
        ok = ratio.free_symbols <= allowed and all(b in allowed and e.is_Integer for b, e in pw.items())
        allok &= ok
        print(f'N={N} {r:6s} factor = {ratio}   {"OK" if ok else "FAIL"}')
    print(f'N={N}: all equations weighted-homogeneous:', allok)
    return allok


if __name__ == '__main__':
    a = run(3)
    b = run(4)
    print('RESCALING CHECK', 'PASSED' if a and b else 'FAILED')
