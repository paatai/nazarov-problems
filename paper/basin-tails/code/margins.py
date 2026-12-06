"""Numerical sanity check (evidence only) of the model inequalities used in Lemma 3.3 of the paper (h = 0).

Model g(z) = z (z^N - r^N), r = 1/2, coordinate z = r exp(v/N), v = x + i y.
W_g(v) = x + N log|1 - e^v| - (N r^2 / 2) exp(2x/N)  (= N U_g(z) + const).
grad W_g = 1 - conj(P) - r^2 exp(2x/N),  P = N e^v / (1 - e^v);  W_xx = -Re P2 - (2r^2/N) e^{2x/N},  W_yy = Re P2,
P2 = N e^v / (1 - e^v)^2.  The perturbation bounds |E| <= 0.053/N (box), 0.022 (channel), 0.071 (arc), 0.048/N (annulus),
|E'| <= 0.212/N (box) are proved analytically (Lemma 3.2); here we only print the model margins on fine grids
(check_constants.py subtracts the pointwise perturbation bounds).
Notation as in the paper: c = 1 - r^2 = 3/4, ell = log(c/N), Q = [ell-1, ell+1] x [-1/2, 1/2], Delta = {|v| <= 1}.
"""
import warnings
import numpy as np

warnings.filterwarnings('ignore', category=RuntimeWarning)   # |g'|/(|z||g|) is infinite at the ring zero v = 0

r = 0.5
c = 1 - r * r


def fields(v, N):
    ev = np.exp(v)
    P = N * ev / (1 - ev)
    P2 = N * ev / (1 - ev) ** 2
    x = v.real
    gx = 1 - P.real - r * r * np.exp(2 * x / N)
    gy = P.imag
    wxx = -P2.real - 2 * r * r / N * np.exp(2 * x / N)
    wyy = P2.real
    return gx, gy, wxx, wyy, P


def run(N, n=801):
    ell = np.log(c / N)
    out = {}
    # box Q = [ell-1, ell+1] x [-1/2, 1/2]
    X, Y = np.meshgrid(np.linspace(ell - 1, ell + 1, n), np.linspace(-0.5, 0.5, n))
    gx, gy, wxx, wyy, _ = fields(X + 1j * Y, N)
    out['box: max W_xx (<0)'] = wxx.max()
    out['box: min W_yy (>0)'] = wyy.min()
    yy = np.linspace(-0.5, 0.5, n)
    out['box left: min W_x (>0)'] = fields(ell - 1 + 1j * yy, N)[0].min()
    out['box right: max W_x (<0)'] = fields(ell + 1 + 1j * yy, N)[0].max()
    xx = np.linspace(ell - 1, ell + 1, n)
    out['box top: min W_y (>0)'] = fields(xx + 0.5j, N)[1].min()
    # channel T = [ell+1, -0.7] x [-1/2, 1/2]
    X, Y = np.meshgrid(np.linspace(ell + 1, -0.7, 4 * n), np.linspace(-0.5, 0.5, n))
    gx, gy, _, _, _ = fields(X + 1j * Y, N)
    out['T: max W_x (<0)'] = gx.max()
    xx = np.linspace(ell + 1, -0.7, 4 * n)
    out['T top: min W_y (>0)'] = fields(xx + 0.5j, N)[1].min()
    # zero region |v| = 1: <grad W_g, v> > 0 ; |g'| > |z||g| on |v|<=1 (ratio)
    th = np.linspace(-np.pi, np.pi, 4 * n)
    v = np.exp(1j * th)
    gx, gy, _, _, _ = fields(v, N)
    out['arc: min <gradW,v>/N'] = (gx * v.real + gy * v.imag).min() / N
    R, TH = np.meshgrid(np.linspace(0, 1, n), th)
    v = R * np.exp(1j * TH)
    ev = np.exp(v)
    z = r * np.exp(v / N)
    gp = np.abs((N + 1) * ev - 1)                    # |g'| / r^N
    zg = np.abs(z) * np.abs(z) * np.abs(ev - 1)      # |z||g| / r^N
    out['Delta: min |g\'|/(|z||g|)'] = (gp / zg).min()
    out['|v|=1: min |e^v-1|'] = np.abs(np.exp(np.exp(1j * th)) - 1).min()
    # annulus x in [-N log 2, ell-1], all y: Re B - r^2 e^{2x/N} > 0
    X, Y = np.meshgrid(np.linspace(-N * np.log(2), ell - 1, 4 * n), np.linspace(-np.pi, np.pi, n))
    gx = fields(X + 1j * Y, N)[0]
    out['annulus: min W_x (= Re B - |z|^2) (>0)'] = gx.min()
    # exact model saddle on the real axis: N e^x/(1-e^x) = 1 - r^2 e^{2x/N}
    from scipy.optimize import brentq
    f = lambda x: N * np.exp(x) / (1 - np.exp(x)) - 1 + r * r * np.exp(2 * x / N)
    xs = brentq(f, ell - 1, ell + 1)
    out['model saddle x_* - ell'] = xs - ell
    return out


if __name__ == '__main__':
    for N in [100, 150, 300, 1000, 10000]:
        print('N =', N)
        for k, val in run(N).items():
            print('   %-42s % .6f' % (k, val))
