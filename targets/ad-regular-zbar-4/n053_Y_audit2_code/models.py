# Curated by Paata Ivanisvili
# Small exact models for the consistency tests (Section 3 of the report).
import mpmath as mp
mp.mp.dps = 30
def loop(F, c, r, K=400):
    return mp.fsum(F(c + r * mp.expjpi(mp.mpf(2 * q) / K)) * r * mp.expjpi(mp.mpf(2 * q) / K) for q in range(K)) * 2j * mp.pi / K
# M4: one atom in an external field, C=1/z, g' = -sum gamma_k (k+1)! z^k : N = -gamma D
gam = {1: mp.mpc(.7, -.2), 2: mp.mpc(-.3, .5), 3: mp.mpc(.11, .2)}
gp = lambda z: -sum(c * mp.factorial(k + 1) * z**k for k, c in gam.items())
for t in (mp.mpc(1.3, .4), mp.mpc(-2, 3)):
    D = loop(lambda z: mp.exp(t / z), 0, 1); N = loop(lambda z: mp.exp(t / z) * gp(z), 0, 1)
    print('M4 one atom: |N+gamma D|/|N| =', mp.nstr(abs(N + sum(c * t**k for k, c in gam.items()) * D) / abs(N), 3))
# M7: signed pair, C = 1/(z-1)-1/(z+1), g=(lam-C)z, gamma = Psi'/Psi-lam, Psi = e^{-t}(I0+I1)
lam = mp.mpc(.3, .1); C = lambda z: 1 / (z - 1) - 1 / (z + 1); C1 = lambda z: -1 / (z - 1)**2 + 1 / (z + 1)**2
g1 = lambda z: lam - C(z) - z * C1(z)
def gamma7(t):
    P = lambda s: mp.exp(-s) * (mp.besseli(0, s) + mp.besseli(1, s)); return mp.diff(P, t) / P(t) - lam
for t in (mp.mpc(1.3, .4), mp.mpc(-1, 2)):
    v = [-loop(lambda z: mp.exp(t * C(z)) * g1(z), c, .7) / loop(lambda z: mp.exp(t * C(z)), c, .7) for c in (1, -1)]
    print('M7 signed pair: gamma from the loop at 1, at -1, formula:', [mp.nstr(x, 10) for x in v + [gamma7(t)]])
z0 = [mp.findroot(lambda s: mp.besseli(0, s) + mp.besseli(1, s), s0) for s0 in (mp.mpc(-1, 2.5), mp.mpc(-1, 5.8))]
print('M7 poles of gamma at', [mp.nstr(z, 8) for z in z0])
# M8: row Z in a linear field, C = pi cot(pi z)+eta z, g' = -zC' - pi cot(pi z): gamma has poles
eta = mp.mpc(.8, .5); C = lambda z: mp.pi * mp.cot(mp.pi * z) + eta * z; C1 = lambda z: -mp.pi**2 / mp.sin(mp.pi * z)**2 + eta
g1 = lambda z: -z * C1(z) - mp.pi * mp.cot(mp.pi * z)
D = lambda t, c=0: loop(lambda z: mp.exp(t * C(z)), c, mp.mpf('.45')); N = lambda t, c=0: loop(lambda z: mp.exp(t * C(z)) * g1(z), c, mp.mpf('.45'))
t = mp.mpc(.6, .7); print('M8 row: gamma from the loops at 0, 1, -2:', [mp.nstr(-N(t, c) / D(t, c), 10) for c in (0, 1, -2)])
for s0 in (1, 2, mp.mpc(-1, .3)):
    T = mp.findroot(lambda t: D(t) / t, s0); print('M8 zero T of D: %s, N(T) = %s' % (mp.nstr(T, 8), mp.nstr(N(T), 6)))
