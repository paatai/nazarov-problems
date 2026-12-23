# Curated by Paata Ivanisvili
# Independent numerical check of (2.5), Lemma 2.1 and Lemma 3.1 of main.tex (evidence only).
import mpmath as mp, random, itertools
mp.mp.dps = 40
rt = mp.sqrt(mp.pi)
q = mp.exp(-mp.pi)                      # nome of the square lattice, tau = i
def theta1(v): return mp.jtheta(1, v, q)
th1p = mp.diff(theta1, 0)
def sigma(z):                            # Weierstrass sigma of sqrt(pi)(Z+iZ); periods w1 = sqrt(pi), eta(w1) = sqrt(pi)
    v = mp.pi*z/rt
    return rt/mp.pi*mp.exp(z*z/2)*theta1(v)/th1p
def eps(m, n): return 1 if (m % 2 == 0 and n % 2 == 0) else -1
random.seed(5)
err = 0
for _ in range(20):
    z = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
    m, n = random.randint(-3, 3), random.randint(-3, 3)
    w = rt*mp.mpc(m, n)
    rhs = eps(m, n)*sigma(z)*mp.exp(mp.conj(w)*z+abs(w)**2/2)
    err = max(err, abs(sigma(z+w)/rhs-1))
print('(2.5): max relative error', mp.nstr(err, 3))
s = lambda w: sigma(w)/abs(sigma(w))
K = lambda z, w: s(w)*mp.exp(z*mp.conj(w)-abs(w)**2/2)/rt
err = 0; err0 = 0
for _ in range(20):
    z = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2)); u = mp.mpc(random.uniform(-2, 2), random.uniform(-2, 2))
    m, n = random.randint(-2, 2), random.randint(-2, 2)
    w = rt*mp.mpc(m, n)
    a = K(z+w, u+w)/sigma(z+w); b = K(z, u)/sigma(z)
    err = max(err, abs(a/b-1))
    a0 = a/s(u+w); b0 = b/s(u); err0 = max(err0, abs(a0/b0-1))
print('Lemma 2.1 kernel identity: max relative error', mp.nstr(err, 3), '; without the phase s:', mp.nstr(err0, 3))
