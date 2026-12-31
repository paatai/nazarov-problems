# Curated by Paata Ivanisvili
# Test (not a proof) of Lemma G for two intervals S = (-l1,0) u (g,g+l):
# u' = +-(x^2+bx+c)/sqrt|prod(x-e_i)| on S, b = -sum(e)/2, c such that the integral over (-l1,0) vanishes.
import numpy as np
from math import log
T, W = np.polynomial.legendre.leggauss(4000); T = T*np.pi/2; W = W*np.pi/2
def integ(f, a, b, others):  # int_a^b f/sqrt|(x-a)(x-b) prod(x-o)|
    m, h = (a+b)/2, (b-a)/2; x = m+h*np.sin(T)
    return np.sum(W*f(x)/np.sqrt(np.abs(np.prod([x-o for o in others], axis=0))))
def umax(l1, g, l):
    e = [-l1, 0.0, g, g+l]; b = -sum(e)/2
    c = -integ(lambda x: x*x+b*x, e[0], e[1], e[2:])/integ(lambda x: 1+0*x, e[0], e[1], e[2:])
    best = 0
    for (a, bb, oth) in ((e[0], e[1], e[2:]), (e[2], e[3], e[:2])):
        for q in np.roots([1, b, c]).real:
            if a < q < bb:
                m, h = (a+bb)/2, (bb-a)/2; th = np.arcsin((q-m)/h)  # integrate theta from -pi/2 to th
                t = (th+np.pi/2)/2*(T/(np.pi/2))+(th-np.pi/2)/2; x = m+h*np.sin(t)
                v = abs(np.sum(W/np.pi*(th+np.pi/2)*(x*x+b*x+c)/np.sqrt(np.abs(np.prod([x-o for o in oth], axis=0)))))
                best = max(best, v)
    return best
for l1, l in ((1, 1), (1, .3), (1, .05)):
    for g in (1., 1e-1, 1e-2, 1e-4):
        d = l1+l-2*umax(l1, g, l)
        print(l1, l, g, 'd = %.5f' % d, ' bound of Lemma G %.5f' % (l/40/log(2+l/g)), ' d log(2+l/g)/l = %.3f' % (d*log(2+l/g)/l))
