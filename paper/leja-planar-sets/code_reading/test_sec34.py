# Curated by Paata Ivanisvili
# Random tests of the elementary inequalities (3.7), Lemma 4.1, (4.6)-(4.7) for segments, (7.5).
import numpy as np
rng = np.random.default_rng(1)
N = 2_000_000


def Phi(a, b, x):
    return b/(a+b)*np.log(np.abs(x+a)) + a/(a+b)*np.log(np.abs(x-b)) - np.log(np.abs(x))


def P(a, b):
    return -np.log(a) - np.log(b) - np.log(np.minimum(a, b))


# (3.7): t * sum_k (1/(2h_k)) log(1+h_k^2/t^2) <= 4 for all dyadic sequences
u = np.linspace(1, 2, 20001)
s = np.zeros_like(u)
for j in range(-60, 61):
    h = u*2.0**j
    s += np.log1p(h**2)/(2*h)
print("(3.7) sup over full dyadic sum:", s.max(), "(claimed <= 4)")

# Lemma 4.1 (a)
a = 10**rng.uniform(-6, 6, N)
b = np.ones(N)
xi = 0.8*b*(1+10**rng.uniform(-9, 7, N))
xi[: N//4] = rng.uniform(0.8, 2.5, N//4)
eta = xi*rng.uniform(0, 1/200, N)
eta[N//2:] = xi[N//2:]/200*0.99998
x = xi+1j*eta
t = np.abs(x)
with np.errstate(divide='ignore'):
    ph = Phi(a, b, x)
bound = -a*b/(t*(t+a))/20
d = ph-bound
i = np.argmax(d/np.abs(bound))
print("Lemma 4.1(a): max of (Phi-bound)/|bound| =", (d/np.abs(bound)).max(), "at a,b,x=", a[i], b[i], x[i])
print("  worst ratio Phi/(-ab/(t(t+a))) =", (ph/(-a*b/(t*(t+a)))).min(), "(claimed >= 0.05)")

# Lemma 4.1 (b), (c)
z = 10**rng.uniform(-6, 6, N)*np.exp(1j*rng.uniform(0, 2*np.pi, N))
t = np.abs(z)
ph = Phi(a, b, z)
m = t <= b
print("Lemma 4.1(b) max Phi-(log4+P(a,t)-P(a,b)):", (ph-(np.log(4)+P(a, t)-P(a, b)))[m].max())
m = t <= a
print("Lemma 4.1(b') max Phi-(log4+P(t,b)-P(a,b)):", (ph-(np.log(4)+P(t, b)-P(a, b)))[m].max())
print("Lemma 4.1(c) max Phi/(ab/2t^2):", (ph/(a*b/(2*t*t))).max())

# corner with segments: Psi(s e2) <= Phi_ab(s) - chi eps s/(s+a)^2 and Step 2 (with C=0: <= -c5 eps/s), and (7.5)
om = rng.uniform(1e-3, np.pi-1e-3, N)
e2 = 1.0
e1 = np.exp(1j*om)
a = 10**rng.uniform(-4, 4, N)
b = np.ones(N)
eps = a*b/(a+b)
s = 0.8*(1+10**rng.uniform(-9, 5, N))
al = b/(a+b)
be = a/(a+b)
Psi = al*np.log(np.abs(s*e2-a*e1))+be*np.log(np.abs(s-b))-np.log(s)
chi = 1+np.cos(om)
print("(4.6) with C=0, max violation:", (Psi-(Phi(a, b, s)-chi*eps*s/(s+a)**2)).max())
c5 = np.minimum(chi/4, 1/40)
print("Step 2 of Lemma 4.3 (segments) max Psi*s/(c5*eps):", (Psi*s/(c5*eps)).max(), "(claimed <= -1)")
theta = np.sqrt(c5/4/8)
theta = np.minimum(theta, 1/400)
theta = np.minimum(theta, om/4)
phi = 2*theta*rng.uniform(0, 1, N)
x = s*np.exp(1j*phi)
Psi = al*np.log(np.abs(x-a*e1))+be*np.log(np.abs(x-b))-np.log(s)
print("(7.5) max Psi*t/(c5*eps/4):", (Psi*s/(c5*eps/4)).max(), "(claimed <= -1)")
# constants in Lemma 4.2(c)
q = np.linspace(0.98, 1.0202, 1001)
print("0.95 factor:", (0.81*(1+q)/(0.81+q)/0.99).max())
