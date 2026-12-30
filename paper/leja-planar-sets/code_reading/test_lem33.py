# Curated by Paata Ivanisvili
# Explicit test of Lemmas 3.2 and 3.3 for Gamma=[-1,1] (scaled constants are irrelevant), y=1-rho, v=1, e_v=-1.
# w(z)=z+sqrt(z^2-1), g=log|w|, omega_q has density (P(w,th)+P(w,-th))/(2 pi) in th, x=cos th.
import numpy as np


def w(z):
    z = complex(z)
    s = np.sqrt(z-1+0j)*np.sqrt(z+1+0j)
    r = z+s
    return r if abs(r) >= 1 else z-s


def dens(q, th):
    a = w(q)
    return ((abs(a)**2-1)/np.abs(a-np.exp(1j*th))**2+(abs(a)**2-1)/np.abs(a-np.exp(-1j*th))**2)/(2*np.pi)


def g(q):
    return np.log(abs(w(q)))


# graded grid in theta near 0 (x near 1); midpoint rule on a log grid plus a uniform part
def grid(tmin=1e-9, n=400000):
    e = np.concatenate([[0.0], np.exp(np.linspace(np.log(tmin), np.log(np.pi), n))])
    return 0.5*(e[1:]+e[:-1]), np.diff(e)


th, dth = grid()
Y = np.cos(th)
one_minus_Y = 2*np.sin(th/2)**2
c0 = 1/16
worst = np.inf
for rho in [1e-1, 1e-2, 1e-3, 1e-4]:
    v = 1.0
    y = 1-rho
    z0 = 1+rho
    z1 = 1+rho/2
    dz0 = dens(z0, th)
    dz1 = dens(z1, th)
    for k in [0, 2, 5]:
        h = c0*rho*2.0**(-k)
        qp = complex(y, h)
        dq = dens(qp, th)            # omega_{q^-} = omega_{q^+} by symmetry
        # largest c2 allowed by (3.5)
        c2 = min((dq/dz0).min(), g(qp)/g(z0))*rho/h/4
        lam = dq - c2*h/rho*(dz0-dz1)
        assert lam.min() > 0
        mass = (lam*dth).sum()
        # test points x on Gamma: x=1-s
        s = np.concatenate([np.exp(np.linspace(np.log(rho*1e-3), np.log(1.99), 60)), rho*(1+np.array([-.5, -.1, -.01, .01, .1, .5]))])
        s = s[(s < 2) & (np.abs(s-rho) > 1e-6*rho)]
        ratio = []
        err = []
        for si in s:
            t = abs(si-rho)
            lhs_formula = 0.5*np.log(t*t+h*h)-g(qp)-c2*h/rho*(np.log((si+rho)/(si+rho/2))-g(z0)+g(z1))
            diff = np.abs(one_minus_Y-si)
            lhs_num = (np.log(np.maximum(diff, 1e-300))*lam*dth).sum()
            err.append(abs(lhs_num-lhs_formula))
            gain = 0.5*np.log(t*t+h*h)-lhs_formula
            ratio.append(gain/(h/(rho+t)))
        ratio = np.array(ratio)
        worst = min(worst, ratio.min())
        # gain without the change (only g(q+))
        r_old = np.array([g(qp)/(h/(rho+abs(si-rho))) for si in s]).min()
        print(f"rho={rho:7.0e} h/rho={h/rho:8.2e} c2={c2:6.3f} mass={mass:.6f} min lam/dq={(lam/dq).min():.3f} "
              f"max|num-formula|={max(err):.1e}  min gain/(h/(rho+t))={ratio.min():.3f}  (without z0,z1: {r_old:.4f})")
print("c_1 observed (smallest):", worst)
