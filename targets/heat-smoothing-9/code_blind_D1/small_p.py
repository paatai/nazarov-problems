# Curated by Paata Ivanisvili
# Is a lower bound on p needed? n=2, f = x1+x2+x1x2 (values 3,-1,-1,-1): S4 would need 2 <= (3^p+3)/4.
import math
for p in (1.2, 1.4, math.log(5)/math.log(3), 1.6, 2.0, 3.0):
    lhs = 2.0; rhs = (3**p + 3)/4
    print("p=%.4f  sum_j ||E_j f||^p = %.4f   (n-1)||f||^p = %.4f   holds: %s" % (p, lhs, rhs, lhs <= rhs + 1e-12))
