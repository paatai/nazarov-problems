# Curated by Paata Ivanisvili
# Audit of Section 4 of constructor_A.md: every numerical inequality of 4.0-4.7 for the parameter chain of the text.
# Exact arithmetic is not needed: all margins are large; high precision floats are used because sigma ~ 1e-8.
from mpmath import mp, mpf, sqrt, log, ceil
import random
mp.dps = 40; random.seed(1)
bad = 0
def ok(cond, name, info=''):
    global bad
    if not cond: bad += 1; print('FAIL', name, info)
for d in (2, 3, 4, 7, 12):
    for c in (mpf(1), mpf(1)/2, mpf(1)/8, mpf(1)/50):
        kap = c**2/576; kp = kap/8
        for mult in (1, 10):                      # rho larger than the two explicit bounds (rho_1(c,d) is treated below)
            rho = mult*max(500/c, sqrt(2000/kp), 10, 60/c**2)
            sig = 1/((3*d+8)*rho**2); t = sig/5
            R = mpf(2)**int(ceil(log(max(8*rho, 160/sig), 2)))
            a = min(sig/5, sig/(10*2*20*log(R))); eta = a; eps1 = 2*eta+10*a; tau = a/(16*R)
            ok(2*eps1*log(R) <= sig/10*(1+mpf(10)**-20), 'choice eta,a'); ok(16/R <= sig/10, 'R'); ok(a <= mpf(1)/8 and tau <= mpf(1)/64, 'Lemma 1.4 hyp')
            # 4.1
            ok(2*(1+eps1)*log(R/(R-2)) <= 16/R, '16n/R'); ok(2*eps1*log(R)+16/R <= sig/5*(1+mpf(10)**-20), '(4.3)')
            # 4.2 (per n, the additive constant goes to N_0)
            ok((a+t)/4+sig/10 < sig, '(4.4)')
            # 4.3
            ok(log(mpf(10)/6) > 2*sig, '|x*|>=4'); ok(4+4*sig*rho**2+2*a*rho+a**2+4*tau*(rho+a) <= 5, '<=5'); ok(mpf(5)/(2*c) <= 3/c, '(4.6)')
            ok(3/c <= rho/100, '3/c'); ok(sqrt((rho*mp.exp(-2*sig))**2-(3/c)**2) >= 0.9*rho and rho+a <= 1.1*rho, 'X')
            # 4.4 : extreme values of |x|, x_d in the 1-neighbourhood of R
            xh = 24/c+1; lo = 0.9*rho-rho/10-1; hi = 1.1*rho+rho/10+1
            ok(lo >= 0.7*rho and sqrt(hi**2+xh**2) <= 1.25*rho, '|x| range'); ok(xh <= 25/c and 25/(c*rho) <= mpf(1)/20, 'eps'); ok(1.25*rho+2 <= R/2 and 0.7*rho-2 >= 4, '4<=|x-w|<=R/2')
            ok(4*tau*1.25*rho+4 <= 5, '(4.7)')
            # 4.6
            ok(2*c*12/c-5 >= 19, '19'); ok(mpf(19)/2/(1.6) >= 5, '5/rho^2'); ok((hi**2+xh**2) <= 1.6*rho**2, '1.6 rho^2'); ok(kap*(24/c)**2 <= 1+mpf(10)**-20, 'kappa'); ok(kp/400 >= 5/rho**2*(1-mpf(10)**-20), 'kappa/400')
            ok(4*t/rho <= sig and (a+2*t)/rho <= sig, 'shift in Psi')
            ok((3*d+8)*sig-8/rho**2 <= -7/rho**2*(1-mpf(10)**-20), 'final exponent')
            # sampling of (4.8), (4.9), |grad Psi| <= 4/rho, in the plane spanned by x' and e_d (rotation symmetry)
            for _ in range(400):
                X = rho*mpf(random.uniform(.9, 1.1)); xp = random.uniform(0, 1)*24/c; xd = X+rho/10*mpf(random.uniform(-1, 1))
                r2 = xp**2+xd**2; phi = log(r2)/2-kap*xp**2/rho**2+kp*(xd-X)**2/rho**2
                Psi = log(r2-max(2*c*xp-5, 0))/2
                if xp > 12/c or abs(xd-X) > rho/20: ok(Psi-phi <= -4/rho**2*(1-mpf(10)**-15), '(4.9)', (d, c, xp*c, (xd-X)/rho))
                Q = r2-max(2*c*xp-5, 0); gx = (xp-(c if 2*c*xp > 5 else 0))/Q; gd = xd/Q; ok(sqrt(gx**2+gd**2) <= 4/rho, 'grad Psi')
                # Hessian of phi*rho^2 in scaled variables; radial-horizontal direction h, vertical v, other horizontal directions
                y, z = xp/rho, xd/rho; s2 = y*y+z*z
                hh = 1/s2-2*y*y/s2**2-2*kap; vv = 1/s2-2*z*z/s2**2+2*kp; hv = -2*y*z/s2**2; oo = 1/s2-2*kap
                gh = y/s2-2*kap*y; gv = z/s2+2*kp*(xd-X)/rho; m = sqrt(gh**2+gv**2); nh, nv = gh/m, gv/m
                nn = hh*nh**2+2*hv*nh*nv+vv*nv**2; tt = hh*nv**2-2*hv*nh*nv+vv*nh**2
                ok(m >= .5, 'gradient'); ok(nn+tt <= -kap, '(3.1) in plane', (float(c), float(rho), float((nn+tt)/kap))); 
                if d > 2: ok(nn+oo <= -kap, '(3.1) other', (float(c), float(rho), float((nn+oo)/kap)))
print('number of violated inequalities:', bad)
