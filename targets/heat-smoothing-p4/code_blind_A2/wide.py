# Curated by Paata Ivanisvili
"""Floating point tables (evidence only) for windows (d,D) with D large compared to d.
python3 wide.py       smallest quotient of f = Y_l(x) g(|x|^2/2) on R^m (all l <= d, m <= 60) against the line
python3 wide.py sdp   optimum of the semidefinite program against the line"""
import sys, time, warnings
warnings.filterwarnings('ignore')
import trend
if len(sys.argv) == 1:
    print('  d   D    up (m,l)          line      up/line   line/d')
    for d in (3, 4, 5, 6, 7, 8):
        for D in range(d + 2, min(d + 20, 25), 2):
            u = trend.up(d, D); li = min(trend.line(d, D), trend.line(d, D)); print('%3d %3d  %.5f %-8s  %.5f   %.5f   %.4f' % (d, D, u[0], u[1], li, u[0] / li, li / d), flush=True)
            if u[1][0] == 1 and D > d + 6: break
else:
    for d, D in ((3, 11), (5, 11), (4, 12), (5, 13)):
        t0 = time.time(); st, s, _, _ = trend.solve_sdp(d, D); li = trend.line(d, D)
        print('%3d %3d  sdp %.5f  line %.5f  sdp/line %.4f  sdp/d %.4f  %s %.0fs' % (d, D, s, li, s / li, s / d, st, time.time() - t0), flush=True)
