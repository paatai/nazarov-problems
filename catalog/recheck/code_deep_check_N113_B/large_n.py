# Curated by Paata Ivanisvili
"""Section 12 and the lower bound (3.9) for all real s = n/475 >= 1.
Every quantity is written as (constant at n=475) x (factor that decreases in n); the endpoint is an Arb comparison,
the monotonicity used is stated next to it (each one is a one-line calculus fact, re-derived by hand)."""
from base import *
N = 475; n = A(N); E = lambda x: A(x).exp()
def ok(c, msg):
    assert c, msg
    print("  ok:", msg)

print("Lower bound (3.9): g(q) <= 3.1 + .58 log s, q = .78/sqrt(pi n/2)")
q = A(Fr('.78'))/(PI*n/2).sqrt(); l, m = ell(q), emm(q)
ok(gt(E('-.18934'), '.78'), "y >= e^{-.18934}/M >= .78/sqrt(pi n/2)   (M <= sqrt(pi n/2))")
ok(lt((1+1/n)*l/m, '3.1') and lt((1+1/n)/(2*m), '.58'), "(1+1/n) l(q)/m(q) = %s <= 3.1, slope %s <= .58  [m(q) up in n, l(q) <= l(q_475)+.5 log s]" % (((1+1/n)*l/m).str(6, radius=False), ((1+1/n)/(2*m)).str(6, radius=False)))
ok(lt(A(Fr('.70'))*A(Fr('4.1')), 5) and Fr('.7')*Fr('.58') < 5, ".70(4.1+.58 log s) < 5 s for s >= 1 [value 2.87 < 5 at 1, slope .406/s < 5]")

print("Position")
sm, sp = A(Fr('.548')), A(Fr('1.40'))
d = -((1-sm)*sp.log()+(sp-1)*sm.log())/(2*(sp-sm)); ok(lt(d, '.060'), "Delta_+/n = %s < .060" % d.str(6, radius=False))
C = 8*(1+(1-sm)*(sp-1)); ok(lt(C-4, '5.46') and gt(C, 5), "n v <= C-4 = %s <= 5.46  [ (n+1) xi = 4+2/(n+2) > 4 ]" % (C-4).str(6, radius=False))
ok(lt(A(Fr('.18934'))+A(Fr('.060')), '.25'), "L >= e^{-.25}")
u = A(Fr('.70')); c1 = (u+2)/(2*u*(1+u)**2)*A(Fr('5.46')); x = u*E('.25')
err = n*x**N/((n-1)*u); ok(lt(x, 1) and lt(c1+err, '3.66'), "b_* <= 1 + 3.66/n: %s  [n/(n-1) x^n decreases]" % (c1+err).str(6, radius=False))
L = A(Fr('.821')); ok(gt(E(-(A(Fr('.18934'))+A(Fr('3.66'))/n)), L), "L = .821 admissible")
t = (5*A(Fr('5.46'))/n).sqrt(); al = (1+A(Fr('3.66'))/n)*(1+t)**A(Fr(3, 2)); ok(lt(al, '1.40'), "alpha = %s < 1.40 [decreases]" % al.str(6, radius=False))
ok(gt(L**A(Fr(3*N, N-1)), '.548'), "s_- = .548 < L^{3n/(n-1)} = %s [increases]" % (L**A(Fr(3*N, N-1))).str(6, radius=False))
zp = (PI*(1+2/n)).sqrt()*(A(Fr(3, 2))*A(Fr('.18934'))*n/(n-1)).exp(); ok(lt(zp, '2.37'), "z_+ = %s <= 2.37 [decreases]" % zp.str(6, radius=False))
al = A(Fr('1.40')); D = 2*al*A(Fr('3.66')).sqrt()

print("Moments")
H2 = 8*al**2+D**2; H3 = (33*al**A(Fr(3, 2))+3*D*al.sqrt())**2; v = A(Fr('5.46'))/n; b1 = A(Fr('1.000001'))
q8 = (A(Fr('.8'))/L)**N; Zp = 1+A(Fr('2.4'))*v+E(3)*q8; e0 = n*q8/((n-6)*A(Fr('.8'))**6)+v/10
ok(lt(2*n*(A(Fr('.61'))/L)**N/(A(Fr('.61'))*(n-1)), Fr(1, 10**6)), "omitted part below R = .61 < 1e-6 [decreases]")
d1 = e0*(8*Zp*b1**2+A(Fr('.002'))*H2)/(1-e0)
A2 = L**-5*(3*(L-1)).exp()*(b1*(8*b1**2+d1)+A(Fr('.002'))*H2)+10*E(-1+1/n)/((n-1)*L)
ok(lt(A2, 13), "A_2 = %s <= 13 [e_0, Z_+ decrease]" % A2.str(8, radius=False))
Ke = A(Fr('5.6')); ok(gt(3*Ke**3/n/(1+3*Ke/n)**2, b1**2), "K_e = 5.6 s^{1/3}: %s > b_1^2 [numerator constant, denominator decreases]" % (3*Ke**3/n/(1+3*Ke/n)**2).str(8, radius=False))
ok(lt(Ke+b1, '6.61'), "K_o <= K_e + b_1 <= 6.61 s^{1/3}")
Kp = A(Fr('6.61')); dp = 4*n/((n-1)*(n-3)*L); B3 = A(Fr(9, 5))*A(Fr(5, 28))**3
num = 9*Kp*(13+dp)/L**2+A(Fr(1, 10**6))+Kp/n*B3*H3; den = 1-A(Fr('2.75'))**2*Kp/n
ok(lt(num/den, 1500), "A_3 = %s <= 1500 s^{1/3} [numerator/s^{1/3} decreases, denominator increases]" % (num/den).str(8, radius=False))
ok(lt(20*n**5/(A(3)**(N-3)*L**N), Fr(1, 10**6)) and lt(5/n, (3*L).log()), "20 n^5/(3^{n-3}L^n) < 1e-6 and decreasing")

print("Energies")
C4 = 6*(1+2/n)**2*(1+2/n)*(1+4/n)*(1+6/n)/(1-1/n**2)**2; Cc = 1500+9*13+18+6
u4 = 2*C4*Cc/n**2*(4+8/n)/(4*(1+2/n)**2); ok(lt(u4, '.092'), "u_4 = %s <= .092 s^{-5/3}" % u4.str(6, radius=False))
d3 = 3*(1+2/n)*(1+4/n)/(2*(n-1)**2)*1500; ok(lt(d3, '.0103'), "d_3 = %s <= .0103 s^{-5/3}" % d3.str(6, radius=False))
xx = A(Fr('.765')); al7 = A(Fr('.7'))
ok(lt(al7*(1+2/n)*(n+1), n), "R^2 <= n from the support bound")
def Tj(j):
    f = 1
    for i in range(2, j+1): f *= i
    return f*(al7/n)**A(Fr(j, 2))/xx**(j+1), 3*n**2*(n-1)/((n-4)*xx**4)*(xx/L)**N
d5 = A(Fr('1.875'))*n*sum(Tj(5)); ok(lt(d5, '.0455'), "d_5 = %s <= .0455 s^{-3/2}" % d5.str(6, radius=False))
ok(lt(5+n*(xx/L).log(), 0), "cylinder errors times s^{3/2}, s decrease: 5 + 475 log(x/L) < 0")
T = E(14); lg = (1+T).log(); uu = ((1+T)*lg-T)/T**2; p = -(lg/T**2-2*((1+T)*lg-T)/T**3); rest = uu-(1+T)*p
R6 = (p*n*A(Fr('1.875'))*n*sum(Tj(6))+rest*225*n*(1+6*(n+4))/(n-1)**6)/uu**2
ok(gt(p, 0) and gt(rest, 0) and lt(R6, '.49'), "R_{>=6} = %s <= .49 s^{-1}" % R6.str(6, radius=False))

print("Completion")
ok(lt(A(Fr('2.37'))*((n+2)/3).sqrt(), 30), "s_1 <= 2.37 sqrt((n+2)/3) <= 30 sqrt s")
c3, c5 = A(Fr('.8'))/(3*A(Fr('.7'))-A(Fr('.48'))), A(Fr('.8'))/(5*A(Fr('.7'))-A(Fr('.48')))
ds = c3*A(Fr('.0103'))+c5*A(Fr('.0455')); ok(lt(ds, '.025'), "d_* <= %s s^{-3/2} <= .025 s^{-3/2}" % ds.str(6, radius=False))
ds = A(Fr('.025')); xr = 2/(1+(1-8*ds).sqrt()); f1 = xr**2-ell(xr)/ds; f2 = 900-ell(A(30))/ds
ok(lt(f1, '1.08') and lt(f2, '1.08'), "F_lambda(30) = max(%s, %s) <= 1.08" % (f1.str(6, radius=False), f2.str(6, radius=False)))
ok(gt(1-(1+A(30).log())/30, Fr(3, 4)), "for 30<=x<=30 sqrt s: l(x)/x >= .85 > .75 >= d_* x, so the function is negative")
P = (A(Fr('2.37'))**2+2*A(Fr('2.37'))+3)/(2*(1+4*A(477)))
r = ((P+A(Fr('1.08'))*c3)*A(Fr('.092'))+(P+A(Fr('1.08'))*c5)*A(Fr('.49')))/A(Fr('.30')); ok(lt(r, '.70'), "b/a <= %s/s < .70/s" % r.str(6, radius=False))
print("all comparisons certified")
