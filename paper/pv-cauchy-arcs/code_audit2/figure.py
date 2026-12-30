# Curated by Paata Ivanisvili
# Figure (optional item): the arcs E, the descents D and the marked plane tree of the example in two_arcs.py.
import numpy as np, pickle
from scipy.integrate import quad
c, z0, E, D = pickle.load(open('arcs.pkl', 'rb')); c = np.array(c)
absF = lambda z: abs(z-z0)/np.sqrt(abs(np.prod(z-c)))
def thin(L, n):
    s = np.concatenate([[0], np.cumsum(abs(np.diff(L)))]); t = np.linspace(0, s[-1], n)
    return np.interp(t, s, L.real)+1j*np.interp(t, s, L.imag)
def vof(L):    # int |F| ds along the curve (midpoint rule, sqrt singularities at the ends are weak)
    m = (L[1:]+L[:-1])/2; return np.concatenate([[0], np.cumsum([absF(z)*abs(dz) for z, dz in zip(m, np.diff(L))])])
des = [P for br, sg, P, h in D if min(h) < 1e-2]
S = 2.4; out = []
def draw(L, st): return '\\draw['+st+'] plot[smooth] coordinates {'+' '.join('(%.2f,%.2f)' % (S*z.real, S*z.imag) for z in L)+'};'
for L in E: out.append(draw(thin(L, 18), 'very thick'))
for P in des: out.append(draw(thin(np.concatenate([[z0], P]), 6), 'dashed'))
lens = {}
for P in des:
    j = int(np.argmin([np.min(abs(L-P[-1])) for L in E])); i = int(np.argmin(abs(E[j]-P[-1]))); v = vof(E[j])
    lens[j] = (v[i], v[-1]-v[i], vof(np.concatenate([[z0], P]))[-1]); out.append('\\fill (%.2f,%.2f) circle(1.6pt);' % (S*E[j][i].real, S*E[j][i].imag))
for z in list(c)+[z0]: out.append('\\fill (%.2f,%.2f) circle(1.6pt);' % (S*z.real, S*z.imag))
print('\n'.join(out)); print('lengths: arc 1 parts %.3f %.3f, vertical edge %.3f; arc 2 parts %.3f %.3f, vertical edge %.3f' % (lens[0]+lens[1]), ' sum of the horizontal ones', lens[0][0]+lens[0][1]+lens[1][0]+lens[1][1])
open('fig_left.tex', 'w').write('\n'.join(out))
