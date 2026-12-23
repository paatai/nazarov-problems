# The counting step in the thesis (Theorems 2 and 2a): "arcs longer than pi/l on a circle, at most q through every point, so at most 2(l-1)q arcs".
# For q >= 2 this does not follow: N = 2lq-2 equally spaced arcs of length 2 pi q/N cover every point exactly q times.
from fractions import Fraction as F
for l in (5,6,7,8,9):
    for q in (1,2,3):
        N=2*l*q-2; L=F(2*q,N)                       # in units of pi
        assert L>F(1,l); pts=[F(2*i,N)+F(1,10**6) for i in range(N)]
        cov=max(sum(1 for i in range(N) if (p-F(2*i,N))%2<L) for p in pts)
        print(f'l={l} q={q}: N={N} arcs, length {float(L):.4f} pi > pi/{l}, covering number {cov}; claimed maximum 2(l-1)q = {2*(l-1)*q}',' <-- exceeded' if N>2*(l-1)*q else '')
