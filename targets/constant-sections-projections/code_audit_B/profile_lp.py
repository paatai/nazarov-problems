"""Choice of a K_1 that is good for numerics: A(y) = sum alpha_j y^(2j), maximize -A'(y0) under
(A-Abar) = (A-Abar)' = 0 at y0,  Abar-A >= c0 (z-y0)^2 (z >= y0),  |A'| <= 1."""
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial import polynomial as P


def choose(d, y0, J, c0):
    c = [1.0]
    for i in range(J): c.append(c[-1]*(2*i+1)/(2*i+d-1))
    c = np.array(c); j = np.arange(1, J+1)
    A = lambda y: np.asarray(y)[:, None]**(2*j); dA = lambda y: 2*j*np.asarray(y)[:, None]**(2*j-1)
    y00 = np.array([y0]); f = lambda y: A(y)*(1-c[1:]); df = lambda y: dA(y)*(1-c[1:])
    Aeq = np.vstack([f(y00), df(y00)]); z = np.linspace(y0, 1, 60)[1:]; y = np.linspace(0, 1, 160)
    Aub = np.vstack([f(z), dA(y), -dA(y)]); bub = np.concatenate([-c0*(z-y0)**2, np.ones(320)])
    r = linprog(dA(y00)[0], A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=np.zeros(2), bounds=[(None, None)]*J, method='highs')
    return r.x, -r.fun, c


if __name__ == '__main__':
    for d in (3, 5, 6):
        for y0 in (.5, .6, .7):
            for J in (4, 6, 8):
                try:
                    al, g, c = choose(d, y0, J, .5); print(d, y0, J, 'g = %.4f' % g, np.round(al, 3))
                except Exception as e: print(d, y0, J, 'infeasible')
