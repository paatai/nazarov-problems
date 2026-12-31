# Curated by Paata Ivanisvili
"""The local problem of Theorem 7: values of g(b,b) and of its zero C_loc(Q), and for Q near 1 comparison of the first-order term
(g/Q-uv)/kappa, u=1-a/(2Q), v=1-b/(2Q), with E_loc(u,v) = uv[(1-u)log(1/v)+(1+u)log(1/u)-2(1-u)], v<=u (Section 10 of constructor_A.md).
usage: ./grid_general Q N B K iterations out.bin local ; python3 compare_local.py out.bin"""
import sys
import numpy as np
f = open(sys.argv[1], 'rb'); N, K = np.fromfile(f, dtype=np.int32, count=2); Q, B, st = np.fromfile(f, dtype=np.float64, count=3)
h = np.fromfile(f, dtype=np.float64, count=(N+1)**2).reshape(N+1, N+1); x = np.arange(N+1)*st; d = Q-x+np.diag(h); kap = 1-1/Q
i = np.max(np.where(d > 1e-6)[0]); z = x[i]+st*d[i]/max(d[i-1]-d[i], 1e-12)
print("Q=%g, mesh %.4f, %d levels: g(b,b) = %s" % (Q, st, K, "  ".join("%.2f:%.4f" % (x[j], max(d[j], 0)) for j in range(0, min(i+3, N+1), max(1, i//10)))))
print("  zero of g(b,b): about %.3f (2Q = %g); the iteration is from below" % (min(z, x[i]+st), 2*Q))
if Q < 1.1:
    E = lambda u, v: u*v*((1-u)*np.log(1/v)+(1+u)*np.log(1/u)-2*(1-u))
    for p, q in ((20, 20), (20, 40), (40, 40), (40, 60), (60, 60), (30, 80), (60, 80), (20, 90), (50, 90)):
        i, j = p*N//102, q*N//102; u, v = 1-i*st/(2*Q), 1-j*st/(2*Q); print("  u=%.3f v=%.3f  (g/Q-uv)/kappa = %.5f   E_loc = %.5f" % (u, v, ((Q-(i+j)*st/2+h[i, j])/Q-u*v)/kap, E(u, v)))
