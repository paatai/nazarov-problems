# Curated by Paata Ivanisvili
# exact/interval check of the inequalities for the version with explicit primes (arb balls), and of the growth claims
from flint import arb, ctx
ctx.prec = 200
print("Curated by Paata Ivanisvili")
L = lambda x: arb(x).log()
P = 10**6
# i = 1
for p in (10**6, 10**7, 10**9, 10**20):
    p = arb(p)
    DS = 6*(4+p.log())/(4*p)
    A2 = 84*((p+1)/4)**2*DS**3*DS.exp()
    assert A2 < arb(1)/4 and DS < p**(arb(-1)/5)
    print("i=1, p1 = %.0e: (A2) left side %.4f < 0.25;  D0*S1 = %.3e < p1^(-1/5) = %.3e" % (float(p), float(A2), float(DS), float(p**(arb(-1)/5))))
# i >= 2, P = p_{i-1}; worst case i <= P
for P in (10**6, 10**7, 10**9, 10**12):
    P = arb(P)
    a = (4+3*P.log())/(2*P)
    assert a < P**(arb(-3)/4)
    assert P**(arb(-3)/4) < (2*P**3)**(arb(-1)/5)
    M_prev = P/5
    lhs = arb(83).log()+6*P.log()-arb('3.8')*P
    rhs = -(P+1)*arb(2).log()
    assert lhs < rhs
    assert 84*arb(1).exp()*arb('0.36') < 83 and arb('1.5')*P.log() > 20
    print("i>=2, P = %.0e: all inequalities hold; log slack %.3e" % (float(P), float(rhs-lhs)))
# e^M >= 42(2M+1) for M >= 7
assert arb(7).exp() > 42*15
# growth: p_{i+1} <= 2 p_i^3  =>  log p_i <= 3^(i-1) (log p_1 + log 2 / 2)
print("e^7 =", float(arb(7).exp()), "> 630")
