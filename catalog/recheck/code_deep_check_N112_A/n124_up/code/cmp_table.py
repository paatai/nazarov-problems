# Curated by Paata Ivanisvili
"""RIGOROUS (arb, 300 bits): comparison laws of PROOFS.md (8.3).  For each N the table contains two decimals t, B such that for every real t' <= t+1e-13 the law on x>0
with density ~exp(-t'x-1.5x^2/N) has second moment >=1.0001 and int_0^oo exp(-t'x-1.5x^2/N)dx > B+1e-13.  (The tolerance covers the conversion of the decimals to doubles.)
Both quantities decrease in t' (a larger t' makes the law stochastically smaller), so they are checked at t'=t+1e-13.
usage: python3 cmp_table.py N0 N1 outfile"""
import sys, math
from flint import arb, fmpq, ctx
ctx.prec = 300
N0, N1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
E = 10**12; tol = fmpq(1, 10**13)
def moments(t, N):
    """I_0 and I_2, I_k=int_0^oo x^k exp(-t x-c x^2)dx, c=3/(2N): I_1=(1-t I_0)/(2c), I_2=(I_0-t I_1)/(2c)"""
    c = arb(fmpq(3, 2*N)); I0 = (arb.pi()/(4*c)).sqrt()*(t*t/(4*c)).exp()*(t/(2*c.sqrt())).erfc()
    return I0, (I0-t*(1-t*I0)/(2*c))/(2*c)
f = open(out, 'w'); f.write('Curated by Paata Ivanisvili\n')
for N in range(N0, N1+1):
    a, b = 1.0, 1.5
    for _ in range(45):
        m = (a+b)/2; I0, I2 = moments(arb(m), N)
        if float((I2/I0).mid()) > 1.0001: a = m
        else: b = m
    t = fmpq(int((a-1e-9)*E), E); I0, I2 = moments(arb(t+tol), N); assert I2/I0 >= arb(fmpq(10001, 10000)), N
    B = fmpq(int(float(I0.lower())*E)-2, E); assert arb(B+tol) < I0, N
    f.write('%d %d.%012d 0.%012d\n' % (N, int(t*E)//E, int(t*E) % E, int(B*E)))
f.close(); print('comparison laws N=%d..%d: proved' % (N0, N1))
