"""Neumann reformulation of the loop-saddle problem (evidence / exploration only).

D = Phi(unit disc), Phi(zeta) = lam*(zeta + sum_k c_k zeta^k) univalent, a0 = Phi(1) a smooth boundary point, |D| = pi/2.
U = log|z-a0| - |z|^2/2 + h,  h harmonic in D,  d_n U = 0 on dD \ {a0}.  (Solvable since |D| = theta/2 with theta = pi.)
In zeta: H = h o Phi harmonic in the disc, d_r H = |Phi'| * beta(Phi) on the circle, beta = Re(conj(z) n) - Re(n/(z-a0)).
Boundary values b(t) = U(Phi(e^{it})).  Let t_s = argmax b.  s = Phi(e^{it_s}) is a SADDLE of U iff
U_tt(s) := b''(t_s)/|Phi'(e^{it_s})|^2 < -2  (then dD = two descending separatrices of s, both ending at a0 = loop saddle,
provided b has no other critical point).  For the disc U_tt = -1/2."""
import numpy as np

M = 4096
T = 2 * np.pi * (np.arange(M) + 0.5) / M
ZETA = np.exp(1j * T)


def phi_and_der(c, zeta):
    """c = [c2, c3, ...] complex; Phi0(zeta) = zeta + sum c_k zeta^k (unnormalised)."""
    p = zeta.copy(); dp = np.ones_like(zeta); d2p = np.zeros_like(zeta)
    for k, ck in enumerate(c, start=2):
        p = p + ck * zeta ** k; dp = dp + k * ck * zeta ** (k - 1); d2p = d2p + k * (k - 1) * ck * zeta ** (k - 2)
    return p, dp, d2p


def area0(c):
    return np.pi * (1 + sum(k * abs(ck) ** 2 for k, ck in enumerate(c, start=2)))


def univalent(c, nr=60, nt=720):
    # Phi' != 0 on closed disc (sampled) and boundary curve simple (winding 1 and no self-intersection, sampled)
    r = np.linspace(0, 1, nr)[:, None]; t = np.linspace(0, 2 * np.pi, nt, endpoint=False)[None, :]
    _, dp, _ = phi_and_der(c, r * np.exp(1j * t))
    if np.min(np.abs(dp)) < 1e-3:
        return False
    zb, dpb, _ = phi_and_der(c, ZETA)
    # tangent direction must turn monotonically (curve locally simple) -- check total turning = 2 pi
    tang = 1j * ZETA * dpb
    ang = np.unwrap(np.angle(tang))
    if abs((ang[-1] - ang[0]) - 2 * np.pi) > 0.2:
        return False
    # crude self-intersection test on a subsample
    zs = zb[::8]
    n = zs.size
    A = zs; B = np.roll(zs, -1)
    for i in range(n):
        p1, p2 = A[i], B[i]
        q1, q2 = A, B
        d = (p2 - p1)
        cr1 = np.imag(np.conj(d) * (q1 - p1)); cr2 = np.imag(np.conj(d) * (q2 - p1))
        e = (q2 - q1)
        cr3 = np.imag(np.conj(e) * (p1 - q1)); cr4 = np.imag(np.conj(e) * (p2 - q1))
        hit = (cr1 * cr2 < 0) & (cr3 * cr4 < 0)
        hit[[i, (i - 1) % n, (i + 1) % n]] = False
        if np.any(hit):
            return False
    return True


def solve(c):
    """Return dict with boundary function and saddle test."""
    lam = np.sqrt((np.pi / 2) / area0(c))
    p, dp, d2p = phi_and_der(c, ZETA)
    z = lam * p; dz = lam * dp
    a0 = lam * phi_and_der(c, np.array([1.0 + 0j]))[0][0]
    n = ZETA * dz / np.abs(dz)
    beta = np.real(np.conj(z) * n) - np.real(n / (z - a0))
    data = np.abs(dz) * beta
    dh = np.fft.fft(data) / M
    k = np.fft.fftfreq(M, 1.0 / M)
    # H(e^{it}) = sum_{k != 0} dh_k/|k| e^{ik t}  (with the half-sample shift of T accounted for)
    shift = np.exp(-1j * k * np.pi / M)        # data sampled at T_j = 2pi(j+1/2)/M
    coef = np.zeros(M, complex); nz = k != 0
    coef[nz] = dh[nz] * shift[nz] / np.abs(k[nz])
    Hb = np.real(np.fft.ifft(coef * M * np.conj(shift)))
    # derivatives of H along t via spectral differentiation
    Hb_t2 = np.real(np.fft.ifft(coef * M * np.conj(shift) * (-(k ** 2))))
    b = np.log(np.abs(z - a0)) - np.abs(z) ** 2 / 2 + Hb
    return dict(lam=lam, z=z, dz=dz, a0=a0, b=b, compat=dh[0].real, coef=coef, k=k, Hb_t2=Hb_t2)


def saddle_test(c, verbose=False):
    S = solve(c)
    b = S['b']
    j = int(np.argmax(b))
    # b'' by finite differences on the fine grid (b smooth away from t=0)
    h = 2 * np.pi / M
    b2 = (b[(j + 1) % M] - 2 * b[j] + b[(j - 1) % M]) / h ** 2
    Utt = b2 / np.abs(S['dz'][j]) ** 2
    # count critical points of b on (0, 2pi): sign changes of b'
    db = np.diff(b)
    ncrit = int(np.sum(np.sign(db[1:]) != np.sign(db[:-1])))
    if verbose:
        print("lam=%.4f compat=%.2e  t_s=%.4f s=%.4f%+.4fi  U_tt(s)=%.4f  crit pts of b: %d" % (
            S['lam'], S['compat'], T[j], S['z'][j].real, S['z'][j].imag, Utt, ncrit))
    return Utt, ncrit, S, j


if __name__ == "__main__":
    print("disc:"); saddle_test([], verbose=True)
    for c in ([0.2], [-0.2], [0.0, 0.2], [0.0, -0.2], [0.0, 0.0, 0.15], [0.3j], [0.0, 0.0, 0.0, -0.12]):
        print(c, "univalent", univalent(c)); saddle_test(c, verbose=True)
