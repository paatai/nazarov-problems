"""Section 7: B = (P+Q)S/(4P^2Q^2R^2) - 1/(PQR), S = 2PQ+2PR+2QR-P^2-Q^2-R^2, kappa = 3 (exact computation)."""
import sympy as sp
P, Q, R = sp.symbols('P Q R', positive=True)
S = 2*P*Q+2*P*R+2*Q*R-P**2-Q**2-R**2
B = (P+Q)*S/(4*P**2*Q**2*R**2)-1/(P*Q*R)
f = lambda A, Bb, C: (A+Bb-C)/2/(A*Bb)**2
p3 = f(P, Q, R)+f(P, R, Q)+f(Q, R, P)
cyc = B+B.subs({Q: R, R: Q}, simultaneous=True)+B.subs({P: Q, Q: R, R: P}, simultaneous=True)
print('(A1): cyclic sum of B minus p_3 =', sp.simplify(cyc-p3))
mon = ((1/P+1/Q-P/Q**2-Q/P**2)/R**2+2*(1/P**2+1/Q**2)/R-(1/(P*Q**2)+1/(P**2*Q)))/4
print('(7.1): B minus the sum of monomials =', sp.simplify(B-mon))
# E of Section 7: A=(l+i tau)/2; the three terms come from P^-1 R^-2, P Q^-2 R^-2, P^-2 R^-1
l, t, s = sp.symbols('l tau s', real=True); h = sp.Rational(1, 2); sg = s/2
A = (l+sp.I*t)/2; Ab = (l-sp.I*t)/2
E = (A-h)*(Ab-h)*(Ab+h)*(Ab+sg+1)*(A+sg)*(A+sg+1)-(A+3*h)*(A+h)*(A-h)*(Ab+sg-1)*(Ab+sg)*(Ab+sg+1)+(s-1)*(Ab+h)*(Ab-h)*(A+sg)*(A+sg+1)
E = sp.expand(E)
print('Re E =', sp.factor(sp.expand((E+E.subs(sp.I, -sp.I))/2)))
