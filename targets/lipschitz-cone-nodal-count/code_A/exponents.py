# Curated by Paata Ivanisvili
# Sanity check (numerical evidence only; the proof does not use it): homogeneity exponents nu_{m,j}(gamma) of harmonic
# functions in the circular cone {theta<gamma} of R^3 with zero boundary values, i.e. zeros in nu of the regular
# solution of (sin p')' + (nu(nu+1) sin - m^2/sin) p = 0 at theta=gamma.  We check
#  (1) nu_{m,j}(pi/2)=m+2j+1;
#  (2) the order of A_j=(0,j) and B=(2j+1,0) is reversed at gamma=pi/2-delta,
#      the order of B=(2j+1,0) and A_{j+1}=(0,j+1) is reversed at gamma=pi/2+delta.
import mpmath as mp
mp.mp.dps = 25
def p(m, nu, th):
    # sin^m(th) * 2F1(m-nu, m+nu+1; m+1; sin^2(th/2)) : regular solution, normalized like th^m
    return mp.sin(th)**m*mp.hyp2f1(m-nu, m+nu+1, m+1, mp.sin(th/2)**2)
def nu(m, j, ga):
    # follow the branch from gamma=pi/2, where nu=m+2j+1
    x = mp.mpf(m+2*j+1); steps = 12
    for i in range(1, steps+1):
        g = mp.pi/2+(ga-mp.pi/2)*i/steps
        x = mp.findroot(lambda t: p(m, t, g), x)
    return x
if __name__ == "__main__":
    for (m, j) in [(0, 0), (0, 3), (5, 0), (4, 2)]:
        print("nu(%d,%d) at pi/2:" % (m, j), mp.nstr(nu(m, j, mp.pi/2), 12))
    for j in [3, 6, 12, 25]:
        for de in [mp.mpf('0.05'), mp.mpf('0.1'), mp.mpf('0.2')]:
            a = nu(0, j, mp.pi/2-de); b = nu(2*j+1, 0, mp.pi/2-de)
            b2 = nu(2*j+1, 0, mp.pi/2+de); a2 = nu(0, j+1, mp.pi/2+de)
            print("j=%2d delta=%s | pi/2-delta: A_j=%s B=%s swapped=%s | pi/2+delta: B=%s A_{j+1}=%s swapped=%s" % (
                j, de, mp.nstr(a, 8), mp.nstr(b, 8), a > b, mp.nstr(b2, 8), mp.nstr(a2, 8), b2 > a2))
