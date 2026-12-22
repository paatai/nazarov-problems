# Curated by Paata Ivanisvili
# Independent check of the two identities of Lemma 3.2 with the actual vector fields on functions of (P,Q,R)
# (not with the abstract normal form): apply both sides to random polynomials, exact arithmetic.
import sympy as sp, random
P, Q, R = sp.symbols('P Q R')
ops = {
 'X': lambda g: P*sp.diff(g, P) - Q*sp.diff(g, Q) + (P - Q)*sp.diff(g, R),
 'Y': lambda g: R*sp.diff(g, R) - P*sp.diff(g, P) + (R - P)*sp.diff(g, Q),
 'Z': lambda g: Q*sp.diff(g, Q) - R*sp.diff(g, R) + (Q - R)*sp.diff(g, P),
 'E': lambda g: P*sp.diff(g, P) + Q*sp.diff(g, Q) + R*sp.diff(g, R)}
def apply(word, g):                 # word = product w1 w2 ... wk acts as w1(w2(...wk(g)))
    for ch in reversed(word): g = sp.expand(ops[ch](g))
    return g
def applyp(terms, g): return sp.expand(sum(sp.Rational(c) * apply(w, g) for c, w in terms))
uX1 = [('1/2','Z'),('1/2','Y'),('1/8','ZZ'),('-1/8','YY')]
uY1 = [('1',''),('-1/2','Z'),('1/2','X'),('-1/4','EE'),('1/8','ZZ'),('1/8','XX')]
uZ1 = [('-1',''),('-1/2','Y'),('1/2','X'),('1/4','EE'),('-1/8','YY'),('-1/8','XX')]
uX2 = [('1','Z'),('1/2','ZZ'),('-1/2','YZ'),('-1/4','ZEE'),('1/8','ZZZ'),('1/8','YYZ')]
uY2 = [('-1','Z'),('1/2','ZZ'),('-1/2','XZ'),('1/4','ZEE'),('-1/8','ZZZ'),('-1/8','XXZ')]
uZ2 = [('-1/4',''),('1','EE'),('1/2','YZ'),('1/2','XZ'),('1/8','YYZ'),('-1/8','XXZ')]
random.seed(1)
for trial in range(2):
    f = sum(sp.Rational(random.randint(-9, 9), random.randint(1, 9)) * P**a * Q**b * R**c
            for a in range(4) for b in range(4) for c in range(4) if a + b + c <= 6)
    for name, us, target in (('(E^2-1/4)X', (uX1, uY1, uZ1), [('1','EEX'),('-1/4','X')]),
                             ('(E^2-1/4)E^2', (uX2, uY2, uZ2), [('1','EEEE'),('-1/4','EE')])):
        lhs = applyp(target, f)
        rhs = 0
        for g, u in zip('XYZ', us):
            h = applyp(u, f)
            rhs += apply('EE', h) - apply(g + g, h)
        print(trial, name, "difference == 0:", sp.expand(lhs - rhs) == 0)
