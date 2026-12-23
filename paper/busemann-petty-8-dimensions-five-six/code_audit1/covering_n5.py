# Curated by Paata Ivanisvili
# n = 5: exact comparison (rational arithmetic) of the end of the covering in N with the bound 1 + m_0 proved by the certificate for N, for the 31 intervals of lambda; and the margin of these certificates (mpmath, 40 digits, on a grid).
import json, os
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code', '') if os.path.basename(os.path.dirname(os.path.abspath(__file__))) == 'code_audit1' else '/tmp/pa_bp/code/'
C = json.load(open(D+'p8_n5_certificates.json')); n = 5
PC, PJ = (1, 3, 4, 6, 8, 12, 20, 40), (1, 3, 4, 6, 8, 12)
ee = lambda p: mp.gamma(mp.mpf(p+1)/2)*mp.gamma(mp.mpf(n)/2)/(mp.sqrt(mp.pi)*mp.gamma(mp.mpf(n+p)/2))
CP = {p: mp.mpf(n+p)/n/ee(p)*mp.factorial(p)*mp.factorial(n)/mp.factorial(n+p)*(mp.mpf(n+1)/2)**(mp.mpf(p)/2) for p in PC}
for c in C:
    if 'Ntop' not in c: continue
    la, lb, Na, Nb = c['cell']; m0, m1, eta = c['N1']; t = c['Ntop']; ends = [d['cell'][3] for d in C if d['cell'][:2] == [la, lb] and 'Ntop' not in d]; last = max(ends)
    r, R = mp.sqrt(3*mp.mpf(la)/7), mp.sqrt(3*mp.mpf(lb)); L, l = mp.mpf(lb), mp.mpf(la); Nb_ = mp.sqrt(L) if Nb is None else mp.mpf(Nb)
    def low(x):
        H = [(x**7-L*x**5)/R**2, (l*x**5-x**7)/R**2, x**5-Nb_, mp.mpf(Na)-x**5]+[(x**(5+p)-CP[p]*L**(mp.mpf(p)/2)*x**5)/R**p if p > 2 else (CP[p]*l**(mp.mpf(p)/2)*x**5-x**(5+p))/R**p for p in PC]
        if 'K' in c: H += [(x**(5+p)-mp.mpf(k)*L**(mp.mpf(p)/2)*x**5)/R**p if p > 2 else (mp.mpf(k)*l**(mp.mpf(p)/2)*x**5-x**(5+p))/R**p for p, k in zip(PJ, c['K'])]
        assert len(H) == len(eta), (len(H), len(eta)); return mp.mpf(m0)+mp.mpf(m1)*(x**4-1)+sum(mp.mpf(e)*h for e, h in zip(eta, H) if e)-(x**5-1)
    g = [r+(R-r)*k/3000 for k in range(3001)]; v = [low(x) for x in g]; k = min(range(3001), key=lambda i: v[i]); a, b = g[max(0, k-1)], g[min(3000, k+1)]
    for _ in range(80):
        x, y = a+(b-a)/3, b-(b-a)/3
        if low(x) < low(y): b = y
        else: a = x
    mg = min(v[k], low((a+b)/2)); d = F(last)-1-F(m0)
    print('lambda [%.6f, %.6f]: end of the covering - (1+m_0) = %.2e (Ntop - (1+m_0) = %.2e); margin of the certificate %s' % (la, lb, float(d), float(F(t)-1-F(m0)), mp.nstr(mg, 4)), '' if d >= 0 else '<-- negative; covering complete because margin > %.1e: %s' % (-float(d), bool(mg > -mp.mpf(d.numerator)/d.denominator)))
