"""Numerical evidence only (50-digit floating point, not interval arithmetic): the chain of splittings
a_1 = 1, a_k = M[a_{k-1}, y_k] with y_k >= sqrt3, and the value 2^{-m} / D_m,
D_m = Phi(a_m) - sum_{k=2}^m 2^{k-m-1} Phi(y_k), which is a lower bound for c whenever D_m > 0.
The y_k below are rounded floating-point maximizers of the chain value.   usage: python3 chain_value.py"""
import mpmath as mp
mp.mp.dps = 50
Y = ['2.64385025', '1.99926818', '1.79695936', '1.74586858', '1.73472176',
     '1.73267513', '1.73220387', '1.73208450', '1.73205916']


def Phi(x):
    return mp.sqrt(mp.pi / 2) * mp.erfc(x / mp.sqrt(2))


def M(a, b):
    return (a + b) / mp.sqrt(4 + (a - b) ** 2)


a, acc = mp.mpf(1), mp.mpf(0)
for m, ys in enumerate(Y, start=2):
    y = mp.mpf(ys)
    assert y * y >= 3
    a = M(a, y)
    acc = acc / 2 + Phi(y) / 2
    D = Phi(a) - acc
    print('m=%d  y_m=%s  a_m=%s  2^-m/D_m=%s' % (m, ys, mp.nstr(a, 15), mp.nstr(2 ** (-m) / D, 16)))
