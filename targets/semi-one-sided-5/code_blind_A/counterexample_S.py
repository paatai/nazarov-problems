# Curated by Paata Ivanisvili
# Exact (rational) verification: the inequality int|v|^2 dmubar <= Psi_{|K|}(||v||^2) in the hypothesis of Proposition 4 FAILS for
#   K = {3}, mubar = (81/140) delta_1 + (59/140) delta_{-1}, M = 35.      Psi_1(1+u^2) = (1+u)^2.
from fractions import Fraction as Q
def series(M, a, m):                      # exp(-2 M sum_{q>=1} a_q z^q), a_q = a (q odd), 1 (q even): coefficients 0..m
    c = [Q(1)]
    for j in range(1, m+1): c.append(sum(Q(-2)*M*q*(a if q % 2 else 1)*c[j-q] for q in range(1, j+1))/j)
    return c
p = Q(81, 140); a = 2*p-1; M = Q(35); d = series(M, a, 3); print('delta^(0..3) =', *d)
# constraints for v = 1+v1 z+v2 z^2+v3 z^3:  d3+d2 v1+d1 v2+v3 = 0;  least norm: v_i = -d3*d_{3-i}/S, S = 1+d1^2+d2^2
S = 1+d[1]**2+d[2]**2; v = [Q(1)]+[-d[3]*d[3-i]/S for i in (1, 2, 3)]
assert d[3]+d[2]*v[1]+d[1]*v[2]+d[0]*v[3] == 0
c = sum(x*x for x in v); u2 = c-1; assert u2 == d[3]**2/S
val = lambda s: v[0]+s*v[1]+v[2]+s*v[3]
I = p*val(1)**2+(1-p)*val(-1)**2
g = I-1-u2                                 # claim I > (1+u)^2  <=>  g > 2u  <=>  g > 0 and g^2 > 4 u^2
print('||v||^2 =', c, '~', float(c), '  int|v|^2 dmubar =', I, '~', float(I)); print('Psi_1(||v||^2) ~', (1+float(u2)**.5)**2)
assert g > 0 and g*g > 4*u2; print('exact: int|v|^2 dmubar > Psi_1(||v||^2). Quotient ~', float(I)/(1+float(u2)**.5)**2)
print('Conjecture X for this measure: cost^2 = %.1f, D(M,1)^2 = 1+4M^2 = %s' % (float(c), 1+4*M*M))
