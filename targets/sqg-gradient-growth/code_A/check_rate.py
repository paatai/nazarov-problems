"""Check the t=0+ formula of Theorem 3: d/dt log||grad theta||_inf (0+) = M/8 - 4/3 for theta_0 = (M/2)(f(x1)-f(x2)), f = sin x + cos(2x)/4.
Grid N divisible by 12 so that the maximum point (11pi/6, 11pi/6) is a grid point."""
import numpy as np
from sqg_sim import run
N = 384
for M in [8.0, 10.0, 32.0 / 3, 11.0, 12.0, 16.0, 32.0]:
    out = []
    for tt in [2e-4, 4e-4]:
        _, _, hist = run("sep", M, N, M * tt, cfl=0.1, verbose=False)
    # rerun with history at final time only: use run's return of R at the end via a tiny wrapper
    import sqg_sim
    rates = []
    for tt in [2e-4, 4e-4]:
        KX, KY, K, Kinv, mask = sqg_sim.setup(N)
        th_hat = np.fft.rfft2(M * sqg_sim.datum("sep", N)) * mask
        def grad_max(h):
            g1 = np.fft.irfft2(1j * KX * h, s=(N, N)); g2 = np.fft.irfft2(1j * KY * h, s=(N, N))
            return np.sqrt(g1**2 + g2**2).max()
        G0 = grad_max(th_hat)
        # integrate with fixed small steps
        nsteps = 40
        h = tt / nsteps
        def nonlin(hh):
            psi = hh * Kinv
            u1 = np.fft.irfft2(-1j * KY * psi, s=(N, N)); u2 = np.fft.irfft2(1j * KX * psi, s=(N, N))
            g1 = np.fft.irfft2(1j * KX * hh, s=(N, N)); g2 = np.fft.irfft2(1j * KY * hh, s=(N, N))
            return -np.fft.rfft2(u1 * g1 + u2 * g2) * mask
        E, E2 = np.exp(-K * h), np.exp(-K * h / 2)
        for _ in range(nsteps):
            k1 = nonlin(th_hat); k2 = nonlin(E2 * (th_hat + 0.5 * h * k1)); k3 = nonlin(E2 * th_hat + 0.5 * h * k2); k4 = nonlin(E * th_hat + h * E2 * k3)
            th_hat = E * th_hat + (h / 6) * (E * k1 + 2 * E2 * (k2 + k3) + k4)
        rates.append(np.log(grad_max(th_hat) / G0) / tt)
    # Richardson-type: rate(t) ~ r0 + a t  -> r0 = 2 r(t1) - r(t2) with t2 = 2 t1
    r0 = 2 * rates[0] - rates[1]
    print("M=%7.4f  numerical d/dt log G (0+) = %+.5f   predicted M/8-4/3 = %+.5f" % (M, r0, M / 8 - 4 / 3), flush=True)
