"""Curated by Paata Ivanisvili
Test of Lemma 3 (second order effect, no dependence on the number of pieces) and of Lemma 1(a) in the form used in (2b)."""
from mpmath import mp, mpf
from constants_lemmaG import martin
mp.dps = 25
K = (mpf(-1)/2, mpf(1)/2)
def umaxK(S, i):
    u = martin(S, 80)
    return max(u(i, mpf(j)/30) for j in range(-10, 11))
print('Lemma 3: s = .05, pieces in (.05,.25] on the right (and left): (2 max_{|x|<=1/3} u - 1)/eta^2')
for eta in ['.12', '.06', '.03']:
    eta = mpf(eta); out = []
    for n in [1, 2, 4]:
        L = eta/n
        pts = [mpf('.5')+mpf('.06')+(mpf('.19')-L)*mpf(j)/max(n-1, 1) for j in range(n)]
        S = [K]+[(p, p+L) for p in pts]
        v = 2*umaxK(S, 0)-1
        h = eta/(2*n)
        ptsh = [mpf('.5')+mpf('.06')+(mpf('.19')-h)*mpf(j)/max(n-1, 1) for j in range(n)]
        S2 = [(-p-h, -p) for p in reversed(ptsh)]+[K]+[(p, p+h) for p in ptsh]
        v2 = 2*umaxK(S2, n)-1
        out.append('n=%d: %.4f / two sides %.4f' % (n, v/eta**2, v2/eta**2))
    print(' eta', mp.nstr(eta, 3), ' | '.join(out), flush=True)
