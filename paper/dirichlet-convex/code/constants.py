"""Recompute the numerical constants used in the paper.

Single-threaded; runs in a few seconds.  Usage:  python3 constants.py > constants.txt
"""
import mpmath as mp

mp.mp.dps = 30

pi = mp.pi
B0 = mp.beta(mp.mpf(1) / 2, mp.mpf(1) / 4)  # = int_R (1+s^2)^(-3/4) ds


def show(name, value):
    print(f"{name:58s} {mp.nstr(value, 12)}")


print("Section 5 (axis-parallel ellipses)")
show("B0 = B(1/2,1/4)", B0)
show("check int_R (1+s^2)^(-3/4) ds", mp.quad(lambda s: (1 + s * s) ** (-0.75), [-mp.inf, 0, mp.inf]))
up = 4 * mp.sqrt(2) / pi**2 * B0
low = 4 * mp.sqrt(2) / pi
show("upper bound for tLambda/sqrt(b): 4 sqrt2 B0/pi^2", up)
show("lower bound for tLambda/sqrt(b): 4 sqrt2/pi", low)
slope_low = pi / (4 * mp.sqrt(3) * B0)
show("lower slope pi/(4 sqrt3 B0)", slope_low)
c16 = 16 * mp.zeta(3) / pi**2
show("16 zeta(3)/pi^2", c16)
show("sqrt(16/3)", mp.sqrt(mp.mpf(16) / 3))
show("2 sqrt(1.9488)", 2 * mp.sqrt(mp.mpf("1.9488")))
show("2 sqrt3/pi", 2 * mp.sqrt(3) / pi)
show("pi/(2 sqrt2)", pi / (2 * mp.sqrt(2)))
show("5.1014/(sqrt2*1.8006)", mp.mpf("5.1014") / (mp.sqrt(2) * mp.mpf("1.8006")))
show("1.1027/(sqrt2*1.8006)", mp.mpf("1.1027") / (mp.sqrt(2) * mp.mpf("1.8006")))
total = mp.mpf("1.1108") + mp.mpf("2.0034")
show("constant term 1.1108+2.0034 (claimed <= 3.12)", total)

print()
print("Section 6 (orientation)")
up_rot = 8 / (mp.mpf(2) ** (mp.mpf(1) / 4) * pi**2) * B0
show("upper bound for tLambda/sqrt(b): 8 B0/(2^(1/4) pi^2)", up_rot)
for t in (1, 4, 64, 1024):
    t = mp.mpf(t)
    I3 = mp.quad(lambda s: (t**2 * mp.cos(s) ** 2 + mp.sin(s) ** 2) ** (-1.5), mp.linspace(0, 2 * pi, 33))
    show(f"a b^2 int_S1 h^(-3), a/b={int(t)} (claimed <= 2pi)", t * I3)
c_tail = 2 / mp.sqrt(pi)
show("2/sqrt(pi) = (4/pi)^(1/2)", c_tail)
show("1.1284/(sqrt2*1.8006)", mp.mpf("1.1284") / (mp.sqrt(2) * mp.mpf("1.8006")))
show("3.5745*sqrt6*pi (claimed < 27.51)", mp.mpf("3.5745") * mp.sqrt(6) * pi)
gam = 1 / (2 * mp.sqrt(2) + mp.mpf(1) / 2)
show("gamma for beta=sqrt2: 1/(2sqrt2+1/2)", gam)
qmin = min(mp.mpf(q) * abs(q * mp.sqrt(2) - mp.nint(q * mp.sqrt(2))) for q in range(1, 20001))
show("min_{q<=20000} q*||q sqrt2|| (should be >= gamma)", qmin)

print()
print("Corollary 1.5 and Table 1: tLambda(E_{t,1}) = (16/pi^2) int_0^{pi/2} r(psi)^{1/2} dpsi")


def tlam(t):
    t = mp.mpf(t)
    pc = mp.atan(1 / t)  # corner direction of [-t/2,t/2]x[-1/2,1/2]
    f1 = lambda p: (t / (2 * mp.cos(p))) ** 0.5
    f2 = lambda p: (1 / (2 * mp.sin(p))) ** 0.5
    return 16 / pi**2 * (mp.quad(f1, [0, pc]) + mp.quad(f2, [pc, pi / 2]))


for t in (1, 4, 16, 64, 256, 1024):
    show(f"tLambda(E_{{{t},1}})", tlam(t))
show("disc: (2/pi^2) int_Q |xi|^(-3/2) (polar, independent)", 2 / pi**2 * 8 * mp.quad(lambda p: 2 * (1 / (2 * mp.cos(p))) ** 0.5, [0, pi / 4]))

print()
print("Section 9 (heuristic slope)")
show("2 sqrt2/pi^(3/2)", 2 * mp.sqrt(2) / pi**1.5)
show("sqrt(pi)/(2 B0)", mp.sqrt(pi) / (2 * B0))
show("Gamma(3/4)/(2 Gamma(1/4))", mp.gamma(0.75) / (2 * mp.gamma(0.25)))
