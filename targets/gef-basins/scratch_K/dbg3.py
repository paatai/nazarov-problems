import numpy as np
from exp3_pitchfork_double_edge import make
for delta in [0.05, 1e-3, 1e-5]:
    ls = make(delta)
    sp = ls.newton(np.sqrt(delta)+0j)
    c = ls.classify(sp)
    hd = c['h_desc'] if c['h_desc'].imag>0 else -c['h_desc']
    path, st, info = ls.trace(sp + 1e-9*hd, direction=-1, rmax=20, crit=[0j], zero_tol=1e-4, max_step=0.002, tmax=60)
    print('delta',delta,'status',st,info)
    for k in range(0, len(path), max(1,len(path)//25)):
        z = path[k]
        print(f"   {z.real:+.5f} {z.imag:+.5f}   U={ls.U(z):+.4f}")
