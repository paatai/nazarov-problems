# Curated by Paata Ivanisvili
# The pairs of check_exact3.py (seed 5) with slope quotient > .9: value, bound, and slopes for growing t.  A power t^(1/2) in |F_i| adds log(t2/t1)/(2 pi (t2-t1)) to the slope.
import math, sys, time, numpy as np
import check_exact as ce
from check_exact import *
src = open('check_exact3.py').read(); body = src[src.index("while time.time()"):src.index("print(f'{cnt} pairs")]
sys.argv = ['x', '5', '0']; pre = src[:src.index("while time.time()")]; exec(pre)
body = body.replace("while time.time()-t0 < lim:", "found = []\nwhile cnt < 300:").replace("q['slope'] = max(q['slope'], sl/ub[i])", "q['slope'] = max(q['slope'], sl/ub[i]); (found.append((sl/ub[i], i+1, C, S, ub[i])) if sl/ub[i] > .9 else None)")
a = body.index("    u = np.concatenate("); b = body.index("    cnt += 1"); body = body[:a]+body[b:]
body = body.replace("r = values(S, Ks, xs, [({i}, range(len(xs))) for i in range(1, P)]+[(None, range(nS))]); v = [max(d.values()) for d in r[:-1]]", "v = parts(S, C, T, 5)")
exec(body)
print(len(found), 'cases with slope quotient > .9')
for sq, i, C, S, u in sorted(found, key=lambda z: -z[0])[:4]:
    h = [round(hul(K)[1]-hul(K)[0], 4) for K in C]; ts = [7., 12., 20., 32., 48.]; ce.ctx.prec = 130+int(6*max(0, 48-12)); v = [parts(S, C, t, 5)[i-1] for t in ts]
    print(f'cluster {i}, hull lengths {h}, |K_i| = {sum(b-a for a, b in C[i]):.4f}, S = {[(round(a, 3), round(b, 3)) for a, b in S]}, bound {u:.5f}: log|F_i|-pi t*bound at t = 7, 12, 20, 32, 48: {[round(x-math.pi*t*u, 3) for x, t in zip(v, ts)]}; slopes {[round((v[k+1]-v[k])/(math.pi*(ts[k+1]-ts[k])), 5) for k in range(4)]}, minus the part of t^(1/2): {[round((v[k+1]-v[k]-.5*math.log(ts[k+1]/ts[k]))/(math.pi*(ts[k+1]-ts[k])), 5) for k in range(4)]}', flush=True)
