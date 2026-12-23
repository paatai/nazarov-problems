# Curated by Paata Ivanisvili
# The remark at the end of Section 6.5: F < -0.01 for |q| >= 0.16.  The largest value is at q = 0.16; scan d.
import check_circumradius as C
from mpmath import mpf, nstr
v = [(C.F(mpf('0.16'), C.data(d)), d) for d in list(range(3, 41)) + [50, 70, 100, 200, 500, 1000]]
m = max(v); print('largest F(0.16): d=%d, %s' % (m[1], nstr(m[0], 7)))
print(' '.join('%d:%s' % (d, nstr(x, 5)) for x, d in v))
