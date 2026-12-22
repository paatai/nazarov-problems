# Curated by Paata Ivanisvili
# Constants of Sections 3 and 4 of main_v2.tex (evidence only; 30 digits).
from mpmath import mp, mpf, pi, coth, log, sqrt
mp.dps = 30
LM = 3000
w = [mpf(1)]
for a in range(LM): w.append(w[-1]*(2*a+1)/(2*a+2))
print('Wallis bounds (2.4) hold for a <=', LM, ':',
      all(1/(pi*(a+mpf(1)/2)) <= w[a]**2 <= 1/(pi*(a+mpf(1)/4)) for a in range(LM+1)))
def T(l): return sqrt(1+mpf(l)*(l+1))*sum(w[a]*w[l-a]/(1+(2*a-l)**2) for a in range(l+1))
def B(l): return coth(pi/2)+(2+log(mpf(2*l+1)))/(pi*(l+mpf(1)/2))
Ts = [T(l) for l in range(0, 401)]
m = max(range(401), key=lambda l: Ts[l])
print('T_0, T_1, T_2 =', mp.nstr(Ts[0], 12), mp.nstr(Ts[1], 12), mp.nstr(Ts[2], 12))
print('largest T_l for l <= 400: l =', m, ' T_l =', mp.nstr(Ts[m], 12), ';  T_l <= B(l) for 0<=l<=400:', all(Ts[l] <= B(l) for l in range(401)))
print('T_1000, T_2000, T_3000 =', *[mp.nstr(T(l), 12) for l in (1000, 2000, 3000)], '; coth(pi/2) =', mp.nstr(coth(pi/2), 12))
print('B(2) =', mp.nstr(B(2), 12), '<= 1.55:', B(2) <= mpf('1.55'))
s = [sqrt(4*mpf(a)**2+2*a+1)*w[a]**2 for a in range(LM+1)]
print('min s_a, a <=', LM, ':', mp.nstr(min(s), 12), ' sqrt(3)/pi =', mp.nstr(sqrt(3)/pi, 12), ' max s_a:', mp.nstr(max(s), 12))
d = mpf('0.2083')
print('Lemma 4.1: value at 0.01 =', mp.nstr(mpf('1.02')*mpf('1.01')**(-mpf(3)/2)-1, 8), ' 0.2+|(0.0049,0.0065)| =', mp.nstr(mpf('0.2')+sqrt(mpf('0.0049')**2+mpf('0.0065')**2), 8), '<= 0.2083')
x, y = 2*pi*sqrt(mpf('1.55'))*d, sqrt(4*sqrt(mpf(3))*pi)
print('Theorem A: 2 pi sqrt(1.55) delta =', mp.nstr(x, 8), ' (4 sqrt3 pi)^(1/2) =', mp.nstr(y, 8), ' 1/difference =', mp.nstr(1/(y-x), 8), '<= 1/3')
# weight bound of Lemma 4.1, directly on a grid of (p,p',q,r) with |(p,p')|<=0.1, |(q,r)|<=0.1
import numpy as np
P, A = np.meshgrid(np.linspace(0, .1, 41), np.linspace(0, 2*np.pi, 181)); p, pp = (P*np.cos(A)).ravel(), (P*np.sin(A)).ravel()
best = 0
for c in np.linspace(0, 2*np.pi, 721):
    q, r = .1*np.cos(c), .1*np.sin(c)
    k = (1+2*p*p-q)/(1+p*p)**1.5-1; dk = (p*pp*(1-2*p*p+3*q)-2*r*(1+p*p))/(1+p*p)**2.5
    best = max(best, np.sqrt(k*k+dk*dk).max())
print('Lemma 4.1: largest value of ((k-1)^2+(d_psi k)^2)^(1/2) on a grid =', best)
