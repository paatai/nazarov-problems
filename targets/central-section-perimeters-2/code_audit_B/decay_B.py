# Check of (9.3) / Lemma 6.3 for the long bodies of longbody_B.py: max over 0 <= v <= v_c of (1+v)^2 |a^0(v)| for the data (1,0) and (0,1).
# The bound must not depend on the length c.
import numpy as np
from longbody_B import body
from mode4_B import Solution

for w in (0.4, 1.1):
    for c in (6., 12., 24., 48., 96.):
        bd, vc, B = body(c, w)
        e = np.concatenate([np.arange(0, 6, .5), np.linspace(6, vc, max(1, int(np.ceil(vc - 6))) + 1)]) if vc > 6.2 else np.linspace(0, vc, 13)
        A = Solution(bd, e)
        v = np.linspace(0, vc, 6000)
        a = A(v)
        print('w = %.1f  c = %3.0f  v_c = %6.2f  max (1+v)^2 |a| = %.4f %.4f   at v_c: %.4f %.4f'
              % ((w, c, vc) + tuple(np.max((1 + v)[:, None] ** 2 * np.abs(a), 0)) + tuple((1 + vc) ** 2 * a[-1])), flush=True)
