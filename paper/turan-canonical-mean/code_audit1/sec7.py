# Curated by Paata Ivanisvili
# Independent recomputation of all numbers in Lemma 7.2 of turan-canonical-mean (Y=5), by quadrature.
import mpmath as mp
mp.mp.dps = 20; Y = mp.mpf(5); pi = mp.pi
K1 = lambda t: (t*t - Y*Y) / (pi * (t*t + Y*Y)**2); K2 = lambda t: 2*Y*t / (pi * (t*t + Y*Y)**2); l = lambda t: mp.log(max(1, abs(t) + mp.mpf(1)/2))
print('K1 above', Y*2*mp.quad(lambda t: l(t)*K1(t), [Y, 20, 100, 1000, mp.inf]), '< 1.0222')
dK1 = lambda t: mp.diff(K1, t); print('rho, |K1| inside', Y*mp.quad(lambda b: 2*b*mp.log((b+.5)/(2*b))*abs(dK1(b)), [0, .25, .5]), '< 0.0004')
print('K1 below', Y*2*mp.quad(lambda t: l(t)*abs(K1(t)), [0, .5, Y]), '<', mp.log(Y+.5)/pi)
print('rho, K1 outside', 2/mp.e*(3*mp.sqrt(3)/(8*pi) + 1/(16*pi*Y)), '< 0.156')
print('K2 above', Y*mp.quad(lambda t: l(t)*K2(t), [0, .5, Y, 50, 1000, mp.inf]), '< 0.674', (mp.log(Y)+.5)/pi + mp.log(1+1/(4*Y*Y))/(2*pi))
print('rho, K2', 1/mp.e*(9/(8*pi) + 3*mp.sqrt(3)/(16*pi*Y)), '< 0.140')
print('norm', mp.sqrt(mp.mpf('1.023')**2 + mp.mpf('.814')**2), '< 1.308;  sqrt2/pi', mp.sqrt(2)/pi)
