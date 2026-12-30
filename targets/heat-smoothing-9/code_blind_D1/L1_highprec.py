# Curated by Paata Ivanisvili
# N213, D1, blind reconstruction: Lemma 1 with 60 digits, also very close to a = b (|b|/|a| = 1 - 10^{-u}, u up to 12).
import mpmath as mp, random
mp.mp.dps = 60; random.seed(3)
for p in ('2', '2.01', '2.5', '3', '4', '7', '10', '25'):
    P = mp.mpf(p); q = P/2; k = 1 - 2/P; mn = None
    for i in range(6000):
        c = 1 - mp.mpf(10)**(-12*random.random()) if i % 2 else mp.mpf(random.random())
        th = mp.mpf(0) if i % 5 == 0 else (mp.pi if i % 5 == 1 else mp.pi*random.random()**random.choice((1, 8)))
        t = c*mp.cos(th)
        G = (1 + c**P)/2 - ((1 + c*c + 2*t)/4)**q
        R = (1 + c**P - 2*c**(q-1)*t)/4 + k/4*(1 - c**q)**2
        mn = G - R if mn is None else min(mn, G - R)
    print('p=%5s  smallest G - R with 60 digits: %s' % (p, mp.nstr(mn, 4)), flush=True)
