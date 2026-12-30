# Curated by Paata Ivanisvili
# Three equal intervals with gaps .08, S from check_three.py: slopes for larger t against the bound of Theorem 1 (b).
import check_exact as ce
from check_exact import *
C = [[(0., 1/3)], [(1/3+.08, 2/3+.08)], [(2/3+.16, 1.16)]]; S = [(0., .031), (.275, .301), (1.26, 2.042), (2.206, 2.368)]; m = sum(b-a for a, b in S); S = [(a/m, b/m) for a, b in S]; u = min(partA(C)[0], bestB(C)[0]); ts = [7., 13., 20., 28., 38.]; ce.ctx.prec = 260; v = [parts(S, C, t, 6) for t in ts]
for i in (0, 1): print(f'component {i+2}: bound {u:.4f}; slopes between t = {ts}: {[round((v[k+1][i]-v[k][i])/(math.pi*(ts[k+1]-ts[k])), 4) for k in range(4)]}; log|F_i|-pi t*bound: {[round(x[i]-math.pi*t*u, 2) for x, t in zip(v, ts)]}')
