"""The two-sided singular density sigma(v) = (1-v^2)_+^{beta/2-1} (constructor_A section 6.2, "expected, not proved"):
(i) its Riesz potential U(x) = int |x-v|^{1-beta} sigma(v) dv is constant on (-1,1) (M. Riesz interval equilibrium,
order alpha = 2-beta); (ii) its field F(x) = int k(x-v) sigma(v) dv vanishes on (-1,1). Endpoint singularities are
removed by v = -1 + w^{2/beta} and v = 1 - w^{2/beta}; the kernel singularity by splitting at v = x."""
import mpmath as mp

mp.mp.dps = 25


def integral(x, beta, kern):
    q = 2 / beta
    s = lambda v: (1 + v) ** (beta / 2 - 1) * (1 - v) ** (beta / 2 - 1)
    # (1+v)^{beta/2-1} dv = q w^{q-1} w^{(beta/2-1) q} dw = q dw after v = -1 + w^q  (since (beta/2-1)q + q - 1 = 0)
    left = mp.quad(lambda w: kern(x - (-1 + w ** q)) * (2 - w ** q) ** (beta / 2 - 1) * q, [0, (1 + x) ** (beta / 2)])
    right = mp.quad(lambda w: kern(x - (1 - w ** q)) * (2 - w ** q) ** (beta / 2 - 1) * q, [0, (1 - x) ** (beta / 2)])
    return left + right


if __name__ == "__main__":
    for beta in [mp.mpf('0.3'), mp.mpf('0.6'), mp.mpf('0.9')]:
        U = lambda y: abs(y) ** (1 - beta)
        k = lambda y: mp.sign(y) * abs(y) ** (-beta) if y != 0 else mp.mpf(0)
        xs = [mp.mpf(t) for t in ['-0.8', '-0.25', '0', '0.4', '0.9']]
        Us = [integral(x, beta, U) for x in xs]
        Fs = [integral(x, beta, k) for x in xs]
        print(f"beta={float(beta)}: U(x) = {[float(u) for u in Us]}; spread = {float(max(Us) - min(Us)):.1e};"
              f"  max|F(x)| = {float(max(abs(f) for f in Fs)):.1e}")
