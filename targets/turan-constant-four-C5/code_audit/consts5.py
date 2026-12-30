# Curated by Paata Ivanisvili
# Hostile audit of n129_C5: all constants of Theorem 1.4, Lemma 5.2, Lemma 5.3, Theorem 5.1.
import sys
sys.path.insert(0, '/tmp/pylib')
import mpmath as mp
import numpy as np
B = lambda R: 2*mp.log((1+R*R)/(1-R*R))
print('Theorem 1.4: B(.82)/.82^3 = %s, times .642^3 = %s, pi/2 = %s' % tuple(mp.nstr(v, 8) for v in (B(mp.mpf('.82'))/mp.mpf('.82')**3, B(mp.mpf('.82'))/mp.mpf('.82')**3*mp.mpf('.642')**3, mp.pi/2)))
Rs = np.linspace(.3, .97, 6701)
v = [float(B(mp.mpf(R))/mp.mpf(R)**3) for R in Rs]
j = int(np.argmin(v)); print('   best R = %.4f, min B/R^3 = %.5f, largest possible r = %.5f' % (Rs[j], v[j], (float(mp.pi)/2/v[j])**(1/3)))
r = mp.mpf('.44'); K = mp.mpf('.27'); b = B(r)
print('B(.44) =', mp.nstr(b, 8), '  1.36 r^2 =', mp.nstr(1.36*r*r, 6), '  (5.3): 2 r sqrt(B)/(1-r^2) =', mp.nstr(2*r*mp.sqrt(b)/(1-r*r), 8))
# range of r for which (5.3) <= 1
f = lambda r: 2*r*mp.sqrt(B(r))/(1-r*r)-1
print('   (5.3) <= 1 up to r =', mp.nstr(mp.findroot(f, .45), 8))
print('.6/1.36 =', .6/1.36, '  .28/(1.36*2.44) =', .28/(1.36*2.44), '  (1-.36)/1.36^2 =', .64/1.36**2)
# Lemma 5.3 on a fine grid: min(aB+K xi,(1-a)B+K(1-xi)) <= a log 1/xi + (1-a) log 1/(1-xi)
A = np.linspace(0, 1, 2001)[:, None]; X = np.linspace(1e-6, 1-1e-6, 4001)[None, :]
def gap(BB, KK):
    L = np.minimum(A*BB+KK*X, (1-A)*BB+KK*(1-X)); R = A*np.log(1/X)+(1-A)*np.log(1/(1-X))
    D = R-L; k = np.unravel_index(np.argmin(D), D.shape); return D[k], A[k[0], 0], X[0, k[1]]
print('Lemma 5.3, r = .44, K = .27: min(right-left) = %.3e at a = %.3f, xi = %.6f' % gap(float(b), .27))
D = A*np.log(1/X)+(1-A)*np.log(1/(1-X))
for q in (.44, .46, .48, .5, .52):
    KK = 1.36*q*q; g = gap(float(B(mp.mpf(q))), KK)
    print('   r = %.2f: K = 1.36 r^2 = %.4f, B = %.4f, min(right-left) = %.3e, (5.3) constant %.4f' % (q, KK, float(B(mp.mpf(q))), g[0], float(f(mp.mpf(q))+1)))
print('f1(1) at .4: %.5f; f1(1/2): %.5f; f2(1/2): %.5f; f2(1): %.5f' % (np.log(2.5)-float(b)-.108, np.log(2)-float(b)/2-.135, np.log(2)-float(b)/2-.162, np.log(2)-.162))
