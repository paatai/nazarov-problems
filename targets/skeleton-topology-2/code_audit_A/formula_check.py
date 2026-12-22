"""Hostile audit A, check 1: the gradient formula (Lemma 1) and the inequality (Lemma 2).

Independent solution of the Neumann problem on the unit disc:
   Delta v = -2|Phi'|^2 in D,  d_r v = 0 on |z|=1 except a point sink of strength 2|D| at s0.
We expand rho = 2|Phi'|^2 in Fourier modes of theta with polynomial radial parts and solve each
radial ODE exactly (no Neumann function, no formula of the note).  Then grad v is evaluated at
arbitrary points zeta0 of the disc and compared with the formula applied to Phi o A, A Moebius,
A(0) = zeta0.
"""
import numpy as np
rng = np.random.default_rng(20261222)

def solve_modes(phi):
    """phi[n], n=0..d: coefficients of Phi.  Returns dict m -> polynomial (dict power->coef) for the
    m-th Fourier mode of the regular part of v, and the area S = |D|/pi."""
    d = len(phi)-1
    c = np.array([n*phi[n] for n in range(1, d+1)], dtype=complex)   # Phi' = sum c[k] z^k
    S = sum(n*abs(phi[n])**2 for n in range(1, d+1))
    modes = {}
    for a in range(d):
        for b in range(d):
            m = a-b
            coef = -2*c[a]*np.conj(c[b])          # Delta v = coef * r^(a+b) e^{i m theta}
            p = a+b+2                              # particular solution coef r^p/(p^2-m^2)
            modes.setdefault(m, {})
            modes[m][p] = modes[m].get(p, 0)+coef/(p*p-m*m)
    return modes, S

def grad_v(phi, s0, z):
    """2 d_z v at z.  The boundary flux: d_r v = -2*S*pi*delta_{s0} (outward flux negative = sink):
    the m-th Fourier coefficient of d_r v on r=1 must be  -2 S pi/(2 pi) conj(s0)^m = -S conj(s0)^m."""
    modes, S = solve_modes(phi)
    # total flux check: int Delta v = -2 pi S  must equal boundary flux int d_r v = -2 pi S
    r = abs(z); th = np.angle(z)
    M = 4000 if r < 0.97 else 40000
    G = 0j   # 2 d_z v = e^{-i th}(d_r - (i/r) d_th) v
    e = np.exp(-1j*th)
    for m, pol in modes.items():
        dv = sum(p*cc*r**(p-1) for p, cc in pol.items())
        vv = sum(cc*r**p for p, cc in pol.items())
        G += e*np.exp(1j*m*th)*(dv+(m/r)*vv)
    # homogeneous part: h_m r^|m| e^{i m th} with |m| h_m + (particular)'(1) = -S conj(s0)^m, m != 0
    part1 = {m: sum(p*cc for p, cc in pol.items()) for m, pol in modes.items()}
    chk = abs(part1[0]+S)     # m = 0 compatibility
    ms = np.arange(1, M)
    P = np.array([part1.get(m, 0) for m in range(1, M)], dtype=complex)
    hm = (-S*np.conj(s0)**ms-P)/ms
    # only m>0 contributes to 2 d_z (r^m e^{i m th} = z^m, 2 d_z z^m = 2 m z^{m-1}); m<0 is antiholomorphic
    G += np.sum(2*ms*hm*z**(ms-1.0))
    return G, chk

def moebius_coeffs(phi, z0, N=4096, R=1.0):
    """Taylor coefficients of Phi((zeta+z0)/(1+conj(z0) zeta)) by FFT."""
    zeta = np.exp(2j*np.pi*np.arange(N)/N)
    w = (zeta+z0)/(1+np.conj(z0)*zeta)
    val = np.polyval(phi[::-1], w)
    return np.fft.fft(val)/N

worst = 0; worst2 = 0; dmax = -9
for trial in range(200):
    d = rng.integers(1, 9)
    phi = np.concatenate([[0], (rng.normal(size=d)+1j*rng.normal(size=d))/np.arange(1, d+1)**rng.uniform(0, 1.5)])
    s0 = np.exp(2j*np.pi*rng.uniform())
    z0 = 0.8*np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
    G, chk = grad_v(phi, s0, z0)                       # 2 d_zeta v at z0
    c = moebius_coeffs(phi, z0)
    n = np.arange(len(c)//2)
    c = c[:len(c)//2]
    S = np.sum(n[1:]*abs(c[1:])**2)
    T = np.sum((2*n[1:-1]+1)*c[2:]*np.conj(c[1:-1]))
    s1 = (s0-z0)/(1-np.conj(z0)*s0)                    # A^{-1}(s0)
    rhs = T-2*np.conj(s1)*S                             # = 2 d_zeta (v o A)(0) = 2 d v(z0) * A'(0)
    lhs = G*(1-abs(z0)**2)
    err = abs(lhs-rhs)/(2*S)
    worst = max(worst, err, chk/S)
    assert abs(T) < 2*S
    # auditor's sum-of-squares identity: 2S - Re(s T) = sum n|a_n-(a_{n-1}+a_{n+1})/2|^2 + (1/4) sum n|a_{n-1}-a_{n+1}|^2, a_n = s^n c_n
    a = c*s1**n; a[0] = 0; nn = n[1:-1]
    sos = np.sum(nn*abs(a[1:-1]-(a[:-2]+a[2:])/2)**2)+0.25*np.sum(nn*abs(a[:-2]-a[2:])**2)
    worst2 = max(worst2, abs((2*S-(s1*T).real)-sos)/(2*S))
    # derivative of v along the hyperbolic geodesic from z0 towards the sink
    assert (s1*lhs).real < 0; dmax = max(dmax, (s1*lhs).real/(2*S))
print("200 random polynomials Phi (degree 1..8, not nec. univalent), random sink and point:")
print("sum-of-squares identity: max relative error %.1e; largest value of (derivative of v towards the sink along the geodesic)/(2S): %.3e (negative)" % (worst2, dmax))
print("max relative difference  |2 d v(zeta0) A'(0) - (T - 2 conj(s) S)|/(2S) = %.2e" % worst)

# Lemma 2: numerical supremum of |T|/(2S) for sequences of length d (top eigenvalue of the Jacobi matrix)
print("sup of |T|/(2S) over sequences phi_1..phi_d (largest eigenvalue of a Jacobi matrix):")
for d in (2, 3, 5, 10, 20, 100, 1000, 5000):
    m = np.arange(1, d)
    off = (2*m+1)/(2*2*np.sqrt(m*(m+1.0)))             # x_n = sqrt(n) phi_n: T = sum (2m+1)/sqrt(m(m+1)) x_m x_{m+1}
    from scipy.linalg import eigh_tridiagonal
    lam = eigh_tridiagonal(np.zeros(d), off, select='i', select_range=(d-1, d-1), eigvals_only=True)[0]
    print("  d = %5d   %.9f   (1-value)*d^2 = %.4f" % (d, lam, (1-lam)*d*d))
