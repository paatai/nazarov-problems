"""Paper audit 2 (version 2): origin of the 2.1e-9 deviation in check_powerfield_beta_form.py.

At beta = 0.3, gamma = 0.2925 one has p = 1 + gamma - beta = 0.9925, and the far integrand of the script,
u^{b-g-2} [1 - (1-u)^{-b}] ~ -b u^{-p}, is barely integrable at u = 0. We (a) rerun the script's quadrature
with mpmath's error estimate, and (b) subtract the singular term -b u^{-p} analytically
(int_0^{1/2} -b u^{-p} du = -b 2^{p-1}/(1-p)) and integrate the regular remainder with the same rule.
"""
import mpmath as mp

mp.mp.dps = 30
M = 40
b = mp.mpf('0.3')
g = mp.mpf('0.2925')
p = 1 + g - b
half = mp.mpf(1) / 2


def far(u, omu):
    log_omu = mp.log1p(-u) if u < half else mp.log(omu)
    return u ** (b - g - 2) * (-mp.expm1(-b * log_omu))


def q_left(f, **kw):
    jac = lambda w: half * M * w ** (M - 1)
    return mp.quad(lambda w: f(half * w ** M, 1 - half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1], **kw)


def q_right(f, **kw):
    jac = lambda w: half * M * w ** (M - 1)
    return mp.quad(lambda w: f(1 - half * w ** M, half * w ** M) * jac(w) if w > 0 else mp.mpf(0), [0, 1], **kw)


def A_beta():
    return mp.beta(g + 1, 1 - b) - (g / p) * mp.beta(b - g, 1 - b)


near = q_left(lambda u, omu: omu ** (-b) * u ** g) + q_right(lambda u, omu: omu ** (-b) * u ** g)

val_l, err_l = q_left(far, error=True)
val_r = q_right(far)
script_value = near + val_l + val_r + 1 / p
print("(a) script quadrature: |A_Beta - (W(1)+1/p)| =", mp.nstr(abs(A_beta() - script_value), 3),
      "  mpmath error estimate of the left far piece:", mp.nstr(err_l, 3))

reg = lambda u, omu: far(u, omu) + b * u ** (-p)
sing = -b * mp.power(2, p - 1) / (1 - p)
fixed_value = near + (q_left(reg) + sing) + val_r + 1 / p
print("(b) singular term subtracted: |A_Beta - (W(1)+1/p)| =", mp.nstr(abs(A_beta() - fixed_value), 3))
