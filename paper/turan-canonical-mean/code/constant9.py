# Curated by Paata Ivanisvili
# Section 7 of the paper: numerical constants and the elementary inequality of Lemma 7.4.
# (1) numbers of Lemma 7.2 for Y = 5 and v = log 9;  (2) numbers before (7.8) for R = 3/4;
# (3) Lemma 7.4: Theta(s,d) - (1/2)log(1+s^2/4) <= log 9 - 0.009 for s >= 0, 0 <= d <= 1+3s/(4 pi),
#     Theta = int_0^1 log((4 mu^2/t^2+s^2)^(1/2)+B) dt, mu = 1+3s/(4 pi)-d, B = (2.3+mu)/5+3.98 d+1.15 s.
#     Upper bounds on cells of side h: Theta <= min(T_A,T_L), both increase with mu, B and s.
import numpy as np
from scipy.integrate import quad
Y = 5.0; v = np.log(9); pi = np.pi
l = lambda t: np.log(max(1, t+.5)); K1 = lambda t: (t*t-Y*Y)/(t*t+Y*Y)**2/pi; K2 = lambda t: 2*Y*t/(t*t+Y*Y)**2/pi
q = lambda f, a, b: quad(f, a, b, limit=400)[0]
def level(K, a, b, x0):          # int over lambda of |set| log(beta/|set|) for the level sets {K > lambda} = (t1,t2) in (a,b), maximum at x0; points 1/2 + t
    lam = np.linspace(0, K(x0), 4001)[1:-1]; out = []
    for L in lam:
        lo, hi = a, x0
        if K(a) >= L: t1 = a
        else:
            for _ in range(60):
                m = (lo+hi)/2
                if K(m) > L: hi = m
                else: lo = m
            t1 = hi
        lo, hi = x0, b
        for _ in range(80):
            m = (lo+hi)/2
            if K(m) > L: lo = m
            else: hi = m
        t2 = lo; out.append((t2-t1)*np.log((t2+.5)/(t2-t1)))
    return np.mean(out)*K(x0)
a1 = Y*2*q(lambda t: l(t)*K1(t), Y, np.inf); a2 = Y*quad(lambda r: abs((K1(r+1e-6)-K1(r-1e-6))/2e-6)*2*r*np.log((.5+r)/(2*r)), 1e-9, .5)[0]
b1 = Y*2*q(lambda t: l(t)*abs(K1(t)), .5, Y); b2 = Y*2*level(K1, Y, 1e4, 3**.5*Y)
c1 = Y*q(lambda t: l(t)*K2(t), .5, np.inf); c2 = Y*level(K2, 0, 1e4, Y/3**.5)
up, lo, dx = a1+a2+v/pi, b1+b2+v/pi, c1+c2+v/pi
print('Y d/dY U <= %.4f m (printed 1.023+v/pi = %.4f);  -Y d/dY U <= %.4f m (printed 0.70+v/pi = %.4f);  Y|d/dx U| <= %.4f m (printed 0.814+v/pi = %.4f)' % (up, 1.023+v/pi, lo, .70+v/pi, dx, .814+v/pi))
print('norm: %.4f with printed numbers (allowed 2.3)' % np.hypot(1.023+v/pi, .814+v/pi))
R = .75; g = lambda r: 1/((r-.5)*np.sqrt(r*r+Y*Y)); A = np.sqrt(.25+Y*Y)
print('A g(3/4) = %.4f <= 3.98;  (A/pi) int_{3/4}^oo g = %.4f <= 1.15' % (A*g(R), A/pi*q(g, R, np.inf)))
def bound(s1, s2, d1, d2):
    mu = np.maximum(1+3*s2/(4*pi)-d1, 0); B = (2.3+mu)/5+3.98*d2+1.15*s2
    TA = 1+.5*np.log((np.sqrt(4*mu**2+s2**2/12)+B/4)*(np.sqrt(4*mu**2+7*s2**2/12)+3*B/4))
    al = 2*mu+1e-12; ga = s2+B; TL = ((al+ga)*np.log(al+ga)-al*np.log(al))/ga
    return np.minimum(TA, TL)-.5*np.log(1+s1**2/4)
h = .01; best = (-9,)
for s1 in np.arange(0, 8, h):
    d = np.arange(0, 1+3*(s1+h)/(4*pi)+h, h); b = bound(s1, s1+h, d, d+h); i = b.argmax()
    if b[i] > best[0]: best = (b[i], s1, d[i])
print('largest upper bound on the cells, 0 <= s <= 8: %.5f at s = %.2f, d = %.2f;  log 9 - 0.009 = %.5f' % (*best, np.log(9)-.009))
# s >= 8: write d = s*x, 0 <= x <= 1/s+3/(4 pi). mu/s, B/s and the range of x decrease in s, so Theta - log(s/2) is largest at s = 8
s = 8.; d = np.linspace(0, 1+3*s/(4*pi), 4001); mu = 1+3*s/(4*pi)-d; B = (2.3+mu)/5+3.98*d+1.15*s; al = 2*mu+1e-12; ga = s+B
TA = 1+.5*np.log((np.sqrt(4*mu**2+s**2/12)+B/4)*(np.sqrt(4*mu**2+7*s**2/12)+3*B/4)); TL = ((al+ga)*np.log(al+ga)-al*np.log(al))/ga
print('s >= 8: Theta - log(s/2) <= %.5f' % (np.minimum(TA, TL)-np.log(4)).max())
