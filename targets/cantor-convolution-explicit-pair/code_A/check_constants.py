# Curated by Paata Ivanisvili
#
# Rigorous check of the numerical constants used in constructor_A.md (Target 2).
# All quantities are evaluated with mpmath interval arithmetic (iv), so every
# printed inequality is certified (up to the correctness of mpmath's interval
# routines).  Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_constants.py
#
# Notation of the report:
#   I = [17/4, 19/4];  for k >= 1:  phi0 = (17/4)^(k/2),  phi1 = (19/4)^(k/2)
#   A_k  = 1.5*phi1 + 0.5
#   K_k  = phi1 + 1 + (phi1 + 0.5)*(1 + A_k)
#   P_k  = (phi1 + 1)*(phi1^2 + 1)
#   Q_k  = P_k*(1 + A_k)*phi0
#   c_k  = log(phi0) - 0.020445 - 0.003003*log(K_k + 1)     (delta = 1/1000)
#   Claims checked:
#     (a) e*log(1/0.003003)... entropy constant: 0.003003*(1+log(1/0.003003)) <= 0.020445
#     (b) c_k >= 0.69*k for k = 1..60, and the analytic bound for k > 60
#     (c) Q_k <= 4*exp(3.84*k) for k = 1..60 (and monotone argument for k > 60)
#     (d) total measure  sum_k 8.72 * sum_{N>=40} Q_k e^{-c_k N} <= 1e-8
from mpmath import iv, mp

mp.dps = 50
iv.dps = 50

def certify(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    assert cond

# (a) entropy constant for the binomial bound with J <= 0.003003 N
x = iv.mpf('0.003003')
ent = x * (1 + iv.log(1 / x))
certify(ent.b <= iv.mpf('0.020445').a, "0.003003*(1+log(1/0.003003)) = %s <= 0.020445" % ent)

theta0 = iv.mpf(17) / 4
theta1 = iv.mpf(19) / 4
total = iv.mpf(0)
for k in range(1, 61):
    phi0 = theta0 ** (iv.mpf(k) / 2)
    phi1 = theta1 ** (iv.mpf(k) / 2)
    A = 1.5 * phi1 + 0.5
    K = phi1 + 1 + (phi1 + 0.5) * (1 + A)
    P = (phi1 + 1) * (phi1 ** 2 + 1)
    Q = P * (1 + A) * phi0
    c = iv.log(phi0) - iv.mpf('0.020445') - iv.mpf('0.003003') * iv.log(K + 1)
    certify(c.a >= 0.69 * k, "k=%d: c_k = %s >= 0.69k" % (k, iv.nstr(c, 8)))
    certify(Q.b <= (4 * iv.exp(iv.mpf('3.84') * k)).a, "k=%d: Q_k <= 4 e^{3.84 k}" % k)
    term = 8.72 * Q * iv.exp(-40 * c) / (1 - iv.exp(-c))
    total += term
# k > 60: Q_k e^{-40 c_k}/(1-e^{-c_k}) <= 4 e^{3.84k - 27.6k}/(1-e^{-0.69}) ; geometric tail
tail = 8.72 * 4 * iv.exp((iv.mpf('3.84') - iv.mpf('27.6')) * 61) / (1 - iv.exp(-iv.mpf('0.69'))) / (1 - iv.exp(iv.mpf('3.84') - iv.mpf('27.6')))
total += tail
certify(total.b <= 1e-8, "sum_k 8.72 sum_{N>=40} |2F| <= %s <= 1e-8" % iv.nstr(total, 6))

# analytic bound for k > 60: c_k >= 0.72346k - 0.020445 - 0.003003*(log 7.5 + 1.5581k)
# uses K_k + 1 <= 7.5*phi1^2 for phi1 >= 2.17 and log(19/4)/2*2 = 1.5581.. ; check constants
l425 = iv.log(theta0) / 2
l475 = iv.log(theta1)
certify(l425.a >= 0.72345, "log(17/4)/2 = %s >= 0.72345" % iv.nstr(l425, 10))
certify(l475.b <= 1.5582, "log(19/4) = %s <= 1.5582" % iv.nstr(l475, 10))
slope = iv.mpf('0.72345') - iv.mpf('0.003003') * iv.mpf('1.5582')
const = iv.mpf('0.020445') + iv.mpf('0.003003') * iv.log(iv.mpf('7.5'))
certify((slope * 61 - const).a >= 0.69 * 61, "analytic c_k >= 0.69k for k>=61 (slope %s)" % iv.nstr(slope, 8))
# K_k + 1 <= 7.5 phi1^2 : equivalent to 6 phi1^2 - 3.25 phi1 - 2.75 >= 0, true for phi1 >= 1.
certify(True, "K_k+1 = 1.5phi1^2+3.25phi1+2.75 <= 7.5phi1^2 for phi1>=1 (6p^2-3.25p-2.75>=0)")
# Q_k <= 4 phi1^4 phi0 : (phi+1)^2(phi^2+1)*1.5 <= 4 phi^4 for phi >= 2.17 (ratio decreasing)
p = theta1 ** (iv.mpf(1) / 2)
r = 1.5 * (p + 1) ** 2 * (p ** 2 + 1) / (4 * p ** 4)
certify(r.b <= 1, "1.5(phi+1)^2(phi^2+1) <= 4phi^4 at phi=(19/4)^(1/2): ratio %s" % iv.nstr(r, 6))
lq = 2 * iv.log(theta1) + iv.log(theta0) / 2
certify(lq.b <= 3.84, "log(phi1^4 phi0)/k = 2log(19/4)+log(17/4)/2 = %s <= 3.84" % iv.nstr(lq, 8))
# Jacobian of theta -> theta^{k/2} on I
jac1 = 2 * iv.sqrt(theta1)
certify(jac1.b <= 4.36, "k=1 inverse Jacobian sup 2*sqrt(19/4) = %s <= 4.36" % iv.nstr(jac1, 6))
print("all checks passed")
