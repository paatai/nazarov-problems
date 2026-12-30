# Curated by Paata Ivanisvili
# Lemma 4.1 (a),(c) with cancellation-free evaluation: Phi = al*f(-a/x)+be*f(b/x), f(u)=log|1-u|+Re u.
import numpy as np
rng = np.random.default_rng(2)
N = 2_000_000


def f(u):
    small = np.abs(u) < 1e-2
    out = np.empty(u.shape)
    v = u[small]
    p = v.copy()
    acc = np.zeros(v.shape)
    for k in range(2, 12):
        p = p*v
        acc -= (p/k).real
    out[small] = acc
    w = u[~small]
    with np.errstate(divide='ignore'):
        out[~small] = np.log(np.abs(1-w))+w.real
    return out


a = 10**rng.uniform(-6, 6, N)
b = np.ones(N)
al = b/(a+b)
be = a/(a+b)
xi = 0.8*b*(1+10**rng.uniform(-9, 7, N))
xi[: N//4] = rng.uniform(0.8, 2.5, N//4)
eta = xi*rng.uniform(0, 1/200, N)
eta[N//2:] = xi[N//2:]/200*0.99998
x = xi+1j*eta
t = np.abs(x)
ph = al*f(-a/x)+be*f(b/x)
r = ph/(-a*b/(t*(t+a)))
i = np.argmin(r)
print("(a): min Phi/(-ab/(t(t+a))) =", r[i], "(claimed >= 0.05) at a,b,x =", a[i], b[i], x[i])
z = 10**rng.uniform(-6, 6, N)*np.exp(1j*rng.uniform(0, 2*np.pi, N))
t = np.abs(z)
ph = al*f(-a/z)+be*f(b/z)
print("(c): max Phi/(ab/(2t^2)) =", (ph/(a*b/(2*t*t))).max(), "(claimed <= 1)")
# the statement in the introduction: cost <= -c ab/|x-y|^2 outside the gap, same side, real x
for a0, b0, x0 in [(1, 1e-2, .1), (1, 1e-3, 2e-3), (1, 1e-3, .1), (1, 1e-4, 1e-3), (1, 1e-6, 1e-5)]:
    A = np.array([a0/x0+0j])
    B = np.array([b0/x0+0j])
    val = (b0/(a0+b0)*f(-A)+a0/(a0+b0)*f(B))[0]
    print("intro: a,b,x=", a0, b0, x0, " cost=", val, " cost/(ab/x^2)=", val/(a0*b0/x0**2), " cost/(ab/(x(x+a)))=", val/(a0*b0/(x0*(x0+a0))))
