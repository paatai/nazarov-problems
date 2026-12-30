# Curated by Paata Ivanisvili
# n=2, E=[0.709,1], b=0, gap 0.05..0.65: maximum over the zero w of D-log(4/|E|), with refined cells, and the exact value for real w.
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
src = open('thm12.py').read().split('import time;')[0]; sys.argv = ['x', '1']; exec(src)
iv = np.array([[.709, 1.]])
for K in (160, 640, 2560, 10240):
    xm, h, w, d = cells(iv, K); out = []
    for g in (.05, .3, .65):
        lam = np.array([0, g]); V, dV = basis(lam, xm); m = -9
        for z in np.r_[np.linspace(.9, 1.02, 241), np.linspace(.99, 1.0005, 211)]:
            for y in (0, 1e-4, 1e-3, 1e-2):
                zz = z+1j*y; c = np.array([-np.exp(1j*g*zz), 1]); m = max(m, np.log(abs(c.sum()))-(w*celllog(V @ c, dV @ c, h)).sum()-np.log(4/d))
        out.append(round(m, 6))
    print('K=%d: maximum for gaps .05, .3, .65:' % K, out)
