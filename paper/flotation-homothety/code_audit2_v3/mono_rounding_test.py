"""Audit 2 (v3): does chain_interval._mono really return an outward enclosure?
It evaluates acos/asin at 60 digits inside mp.workdps(60) but subtracts/adds 1e-35 after the
with-block, i.e. at the global mp precision (53 bits, round to nearest)."""
import sys
sys.path.insert(0, '/tmp/audit2v3_rerun/code')
from mpmath import mp, mpf, iv
import importlib.util
spec = importlib.util.spec_from_file_location('ci_mod', '/workspace/paper/flotation-homothety/code/chain_interval.py')
src = open('/workspace/paper/flotation-homothety/code/chain_interval.py').read()
# only the helper definitions (stop before the first computation)
head = src.split('TABLE = {}')[0]
ns = {}
exec(compile(head, 'chain_head', 'exec'), ns)
iv.dps = 40
print('global mp.prec =', mp.prec)
bad = 0
for (name, f, xval) in [('acos', mp.acos, None), ('asin', mp.asin, None)]:
    pass
eta = iv.mpf('0.01'); hm = 1 - eta; hp = 1 + eta
Rx = iv.sqrt(hp ** 2 + eta ** 2)
x = hm / Rx
g0 = ns['iacos'](x)
with mp.workdps(80):
    true_lo = mp.acos(mpf(x.b))   # acos decreasing: lower end of the true range
    true_hi = mp.acos(mpf(x.a))
    print('g0 enclosure  [%s, %s]' % (mp.nstr(mpf(g0.a), 30), mp.nstr(mpf(g0.b), 30)))
    print('true range    [%s, %s]' % (mp.nstr(true_lo, 30), mp.nstr(true_hi, 30)))
    print('lower end ok:', mpf(g0.a) <= true_lo, ' upper end ok:', mpf(g0.b) >= true_hi)
    print('width of returned interval:', mp.nstr(mpf(g0.b) - mpf(g0.a), 5), '(an outward 1e-35 widening would give >= 2e-35)')
for lam0 in (0.4, 0.5):
    lam = iv.mpf(lam0)
    br = ns['iasin'](lam)
    with mp.workdps(80):
        t = mp.asin(mpf(lam.a))
        print('asin(%s): enclosure [%s, %s], true %s, lower ok %s, upper ok %s' % (lam0, mp.nstr(mpf(br.a), 25), mp.nstr(mpf(br.b), 25), mp.nstr(t, 25), mpf(br.a) <= t, mpf(br.b) >= t))
# systematic test on many arguments
import random
random.seed(1)
fails = 0
N = 2000
for i in range(N):
    xx = iv.mpf(mpf(random.random()) * mpf('0.99'))
    for fn, mpf_fn in ((ns['iacos'], mp.acos), (ns['iasin'], mp.asin)):
        y = fn(xx)
        with mp.workdps(80):
            t = mpf_fn(mpf(xx.a))
            if not (mpf(y.a) <= t <= mpf(y.b)):
                fails += 1
print('random point arguments: %d of %d enclosures miss the true value' % (fails, 2 * N))
