# Curated by Paata Ivanisvili
# (1) Bounds in the proof of Lemma 2.1 (d <= 15), recomputed. (2) Extension to d <= 19: S_l <= arctan(eta/x) + Psi(x,eta), x = l/2 >= 0,
# Psi = sum_{k=1}^4 arctan(eta/(x+k)) - sum_{k=0}^4 arctan(eta/(x+19/4+k)); needed: Psi < pi/2.
import numpy as np
at = np.arctan; pi = np.pi
print('J = 3, m_2 = 5.5: terms n = 1, 2:', [round(at(5.5/(2*(n*(n+5.5))**.5)), 4) for n in (1, 2)], 'sum', round(sum(at(5.5/(2*(n*(n+5.5))**.5)) for n in (1, 2)), 4), '< pi/2 =', round(pi/2, 4))
a = [at(4.5)]+[at(4.5/(2*(n*(n+4.5))**.5)) for n in (1, 2, 3)]; b = [at(4.5/(1+n*(n+4.5))) for n in (1, 2, 3)]
print('J = 4, m_2 = 4.5, eta >= 1:', np.round(a, 4), 'sum', round(sum(a), 4), '< pi;  eta < 1:', np.round(b, 4), 'sum', round(sum(b), 4), '< pi/2')
E = np.concatenate([np.linspace(0, 50, 20001), np.logspace(np.log10(50), 6, 4000)])
best = -9; low = 9
for x in np.concatenate([np.linspace(0, 20, 401), np.logspace(np.log10(20), 5, 200)]):
    P = sum(at(E/(x+k)) for k in range(1, 5)) - sum(at(E/(x+4.75+k)) for k in range(5)); i = P.argmax()
    if P[i] > best: best, arg = P[i], (x, E[i])
    low = min(low, P.min())
print('max Psi = %.4f at x = %.2f, eta = %.2f;  min Psi = %.4f;  pi/2 = %.4f' % (best, arg[0], arg[1], low, pi/2))
