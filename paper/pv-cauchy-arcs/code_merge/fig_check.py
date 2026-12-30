# Curated by Paata Ivanisvili
# Second check of the numbers in Figure 1 (first check: code_audit2/two_arcs_2.py, which follows the arcs).
# Here no arc is computed.  Let W(z) = int F dz with F = C(nu) = (z-z0)/rho.  For an end point c of an arc
#   W(z0) - W(c) = int_c^{z0} F dz   along the segment from c to z0, which does not cross the arcs.
# Its imaginary part is, up to the sign, pi*nu of the part of the arc between c and the end of the line of steepest
# descent from z0 (a horizontal edge), and its real part is U(z0) - U(arc) (the vertical edge).
import mpmath as mp
mp.mp.dps = 25
ends = [mp.mpc('-1.7', '-0.25'), mp.mpc('-0.35', '0.55'), mp.mpc('0.45', '-0.5'), mp.mpc('1.8', '0.3')]
z0 = mp.mpc('0.032099698987070796', '0.029548077087269545')        # from code_audit2/OUTPUT.txt
printed = [('1.2253', '0.1464'), ('0.3186', '0.1464'), ('0.3320', '0.1755'), ('1.2657', '0.1755')]

def W(c, n=4001):
    f = mp.sqrt(z0 - c); last = None; total = mp.mpc(0)
    others = [a for a in ends if a != c]
    for j in range(n):                                  # z = c + (z0-c) x^2 removes the inverse square root at c
        x = (j + mp.mpf(1) / 2) / n
        z = c + (z0 - c) * x**2
        q = mp.sqrt((z - others[0]) * (z - others[1]) * (z - others[2]))
        if last is not None and abs(q + last) < abs(q - last): q = -q      # one continuous branch
        last = q
        total += 2 * (z0 - c) * (z - z0) / (f * q) / n
    return total

s = mp.mpf(0); ok = True
for c, (h, v) in zip(ends, printed):
    w = W(c); a, b = abs(mp.im(w)), abs(mp.re(w)); s += a
    good = abs(a - mp.mpf(h)) < mp.mpf('6e-5') and abs(b - mp.mpf(v)) < mp.mpf('6e-5'); ok = ok and good
    print('end point', mp.nstr(c, 4), ' horizontal edge', mp.nstr(a, 7), '(printed', h + ')', ' vertical edge', mp.nstr(b, 7), '(printed', v + ')', good)
print('sum of the horizontal edges - pi =', mp.nstr(s - mp.pi, 3), '; all printed numbers confirmed:', ok)
