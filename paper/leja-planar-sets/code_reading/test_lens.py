# Curated by Paata Ivanisvili
# Explicit test of Lemmas 3.2, 3.3 for Gamma = boundary of a lens with corners at +-1 and interior angle om (curved sides).
# Z=(z-1)/(z+1); exterior {|arg Z|<pi-om/2}, interior {|arg(-Z)|<om/2}; power maps onto the right half plane.
import numpy as np


def zeta_ext(z, om):
    return ((z-1)/(z+1))**(np.pi/(2*np.pi-om))


def zeta_int(z, om):
    return (-(z-1)/(z+1))**(np.pi/om)


def green(zz, zq):
    return np.log(np.abs((zz+np.conj(zq))/(zz-zq)))


def run(om, rhos, ks=(0, 3)):
    R = 1/np.sin(om/2)                      # radius of the two arcs
    pe = np.pi/(2*np.pi-om)
    pi_ = np.pi/om
    # boundary points: |Z| = e^tau, arg Z = +-(pi-om/2)
    tau_e = np.linspace(np.log(1e-14), np.log(1e14), 1600001)
    tau = 0.5*(tau_e[1:]+tau_e[:-1])
    dtau = np.diff(tau_e)
    out = []
    for sgn in (1, -1):
        Zb = np.exp(tau+1j*sgn*(np.pi-om/2))
        out.append((1+Zb)/(1-Zb))
    Yb = out                                # Y on the upper/lower arc
    # 1-Y without cancellation: 1-(1+Z)/(1-Z) = -2Z/(1-Z)
    OneMinusY = [-2*np.exp(tau+1j*s*(np.pi-om/2))/(1-np.exp(tau+1j*s*(np.pi-om/2))) for s in (1, -1)]

    def dens(q, ext):
        zq = zeta_ext(q, om) if ext else zeta_int(q, om)
        p = pe if ext else pi_
        res = []
        for s in (1, -1):
            # ext: arg zeta = s*pi/2;   int: -Z has arg -s*om/2, so zeta has arg -s*pi/2
            sg = s if ext else -s
            eta = sg*np.exp(p*tau)
            res.append(zq.real/np.pi/(zq.real**2+(eta-zq.imag)**2)*np.exp(p*tau)*p)
        return res

    def g(q):
        zq = zeta_ext(q, om)
        return np.log(abs((zq+1)/(zq-1)))
    print(f"om={om:.4f} (exterior angle {2*np.pi-om:.4f}), radius {R:.3f}")
    worst = np.inf
    for rho in rhos:
        # upper arc through 1: centre c=-i*cos(om/2)/sin(om/2)=-i cot(om/2); point at arc length rho from 1
        cen = -1j/np.tan(om/2)
        a0 = np.angle(1-cen)
        y = cen+R*np.exp(1j*(a0+rho/R))
        nu = (y-cen)/abs(y-cen)            # exterior normal
        z0, z1 = 1+rho, 1+rho/2
        d0 = dens(z0+0j, True)
        d1 = dens(z1+0j, True)
        for k in ks:
            h = rho/40*2.0**(-k)
            qp, qm = y+h*nu, y-h*nu
            dp = dens(qp, True)
            dm = dens(qm, False)
            c2 = min(min((dp[i]/d0[i]).min() for i in (0, 1)), g(qp)/g(z0+0j))*rho/h/4
            lam = [0.5*dp[i]+0.5*dm[i]-c2*h/rho*(d0[i]-d1[i]) for i in (0, 1)]
            mn = min(l.min() for l in lam)
            mass = sum((l*dtau).sum() for l in lam)
            # test points on both arcs, distances from v between 1e-3 rho and 2
            ratio, err = [], []
            for arc in (1, -1):
                ss = np.exp(np.linspace(np.log(rho*1e-3), np.log(0.999*np.pi*R if om > np.pi*0.9 else om*R*0.999), 50))
                if arc == 1:
                    ss = np.concatenate([ss, rho*(1+np.array([-.3, -.03, .03, .3]))])
                cc = cen if arc == 1 else np.conj(cen)
                aa = np.angle(1-cc)
                for s in ss:
                    # x - 1 without cancellation
                    d = (1-cc)*(np.exp(1j*arc*s/R)-1)
                    x = 1+d
                    t = abs(x-y)
                    if t < 1e-6*rho:
                        continue
                    form = 0.5*np.log(abs(x-qp)*abs(x-qm))-0.5*g(qp)-c2*h/rho*(np.log(abs(x-z0)/abs(x-z1))-g(z0+0j)+g(z1+0j))
                    num = sum((np.log(np.maximum(np.abs(OneMinusY[i]+d), 1e-300))*lam[i]*dtau).sum() for i in (0, 1))
                    err.append(abs(num-form))
                    ratio.append((np.log(t)+0.5*np.log1p(h*h/t/t)-form)/(h/(rho+t)))
            worst = min(worst, min(ratio))
            print(f"  rho={rho:7.0e} h/rho={h/rho:8.2e} c2={c2:6.3f} mass={mass:.6f} min density>0: {mn > 0} "
                  f"max|num-formula|={max(err):.1e} min gain/(h/(rho+t))={min(ratio):.4f}")
    print("  smallest observed c_1:", worst)


run(np.pi/2, [1e-1, 1e-2, 1e-3, 1e-4, 1e-5])
run(2.6, [1e-1, 1e-2, 1e-3, 1e-4, 1e-5])
run(0.5, [1e-1, 1e-2, 1e-3, 1e-4, 1e-5])
