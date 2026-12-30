# Curated by Paata Ivanisvili
# N121, audit of Theorem 2 (d=4): the constants and the table nu_table.h against closed forms, intervals with 120 bits (mpmath iv).
# With q=sqrt(2 pi): kappa=q/4, Delta=2/q-q/4, E|G|=3q/4, so kappa'=q-6/q, c_*=2-4/pi, C_*=5-4/pi-3pi/4, kappa' E|G|=(3pi-9)/2, kappa' sqrt(pi/2)=pi-3.
import re, sys
from mpmath import iv, mp, mpf
iv.prec = 120; mp.prec = 120; I = iv.mpf; pi = iv.pi; q = iv.sqrt(2*pi)
src = open(sys.argv[1]).read(); num = lambda s: mpf(float(s))          # the double that the compiler stores
val = {m.group(1): num(m.group(2)) for m in re.finditer(r"const double (\w+)=([-0-9.e]+);", src)}; arr = {m.group(1): [num(x) for x in m.group(2).split(",")] for m in re.finditer(r"const double (\w+)\[NC\]=\{(.*?)\};", src)}
cs, Cs, kp = 2-4/pi, 5-4/pi-3*pi/4, q-6/q; ka, De, EG = q/4, 2/q-q/4, 3*q/4
for a, b in ((ka-3*De, kp), (1-4*De/q, cs), (1-4*De/q+2*De*EG, Cs), (kp*EG, (3*pi-9)/2), (kp*iv.sqrt(pi/2), pi-3)): assert (a-b).a <= 0 <= (a-b).b and (a-b).delta < 1e-30
lo, hi = lambda x: mp.make_mpf(x._mpi_[0]), lambda x: mp.make_mpf(x._mpi_[1])
assert val["CSTAR_LO"] <= lo(cs) and val["CBIG_UP"] >= hi(Cs) and val["KP_LO"] <= lo(kp); print("CSTAR_LO, CBIG_UP, KP_LO: right side, distances", [mp.nstr(x, 3) for x in (lo(cs)-val["CSTAR_LO"], val["CBIG_UP"]-hi(Cs), lo(kp)-val["KP_LO"])])
k = (3*pi-9)/2; F = lambda f: 2/pi*(-iv.cos(f)**4+k*(iv.sin(f)-iv.sin(f)**3/3)); H = lambda f: 2/pi*(f/2-iv.sin(4*f)/8-k*iv.cos(f)**3/3); N = len(arr["NUM"]); dm, dc = [], []
for j in range(N):
    a, b = pi*j/(2*N), pi*(j+1)/(2*N); m, c = F(b)-F(a), H(b)-H(a); assert arr["NUM"][j] <= lo(m) and arr["NUC"][j] >= hi(c); dm.append(lo(m)-arr["NUM"][j]); dc.append(arr["NUC"][j]-hi(c))
print("table with %d cells: every m_j rounded down, every c_j rounded up; distances between %s and %s" % (N, mp.nstr(min(dm+dc), 3), mp.nstr(max(dm+dc), 3)))
# the density (2.2) from the definition: nu(theta<x) and first moment by quadrature in (t,r')
from mpmath import quad, exp, sqrt, tan, atan, inf
kpf = mpf(lo(kp)); dens = lambda t, r: exp(-(t*t+r*r)/2)/mp.pi*r*r*(t+kpf)*r
for x in (0.3, 1, 3): v = quad(lambda r: quad(lambda t: dens(t, r), [0, x*r]), [0, 2, 5, 12]); print("nu(theta<%s): from the definition %s, closed form %s" % (x, mp.nstr(v, 12), mp.nstr(lo(F(iv.atan2(I(x), I(1))))-lo(F(I(0))), 12)))
