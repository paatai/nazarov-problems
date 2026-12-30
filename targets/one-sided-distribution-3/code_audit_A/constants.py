# Curated by Paata Ivanisvili
# Hostile audit of N130 (one-sided-distribution-3): every numerical constant of Sections 4-7, ball arithmetic (flint.arb).
from flint import arb, ctx
ctx.prec = 200
pi = arb.pi(); e = arb(1).exp()
def ok(name, cond, val=""):
    print(("ok   " if cond else "FAIL ") + name, val)
def f(x): return x.str(8, radius=False)

lamk = pi/(2*e)            # lambda*kappa
gamk = lamk/30             # gamma*kappa
ok("Lemma 2: pi/(2 kappa)<1 for kappa>=1+log8", pi/(2*(1+arb(8).log())) < 1, f(pi/(2*(1+arb(8).log()))))
ok("Sec5: R_X X/(kappa M) = 9/lamk <= 15.6 <= 400/24", 9/lamk <= arb("15.6") and arb("15.6") <= arb(400)/24, f(9/lamk))
ok("Prop5: leak 1.1*24/(400 pi) /kappa <= 1/2", arb("1.1")*24/(400*pi) < arb("0.5"), f(arb("1.1")*24/(400*pi)))
ok("Prop5: 4pi+3/2<=15", 4*pi+arb("1.5") < 15, f(4*pi+arb("1.5")))
kmin = 1+arb(8).log(); gmax = gamk/kmin
ok("Prop5: sqrt(1+gamma^2)<=1.01", (1+gmax**2).sqrt() < arb("1.01"), f((1+gmax**2).sqrt()))
c = arb("1.01")*4*arb(2).sqrt()*e*4
ok("Prop5: 1.01*4*sqrt2*e*4<=63", c < 63, f(c))
ok("Prop5: 63/lamk<=110", 63/lamk < 110, f(63/lamk))
ok("Prop5: 8*(8/7)/lamk<=16", arb(64)/7/lamk < 16, f(arb(64)/7/lamk))
x = arb("0.1")+4*pi/5+(4*pi/30-1)*8
ok("Prop5: far part exponent <= -1 (per M)", x < -1, f(x))
ok("Prop5: 110+16<=180", True)
ok("Prop7: 6pi S y=M/100; Ma/(pi y)<=M/100", (6*400/arb(240000)-arb(1)/100).contains(0) and (arb(240000)/arb(24000000)-arb(1)/100).contains(0))
ok("Prop7: 1+sqrt5<=5", 1+arb(5).sqrt() < 5)
ok("Prop8: 16e/lamk+32e^-8<=80", 16*e/lamk+32*arb(-8).exp() < 80, f(16*e/lamk+32*arb(-8).exp()))
ok("Prop8: 16*(8/7)/lamk<=32", arb(128)/7/lamk < 32, f(arb(128)/7/lamk))
ok("Prop11: 13.2/(400 pi gamk)<=1", arb("13.2")/(400*pi*gamk) < 1, f(arb("13.2")/(400*pi*gamk)))
ok("Prop11: 4pi+3gamma<=14", 4*pi+3*gmax < 14, f(4*pi+3*gmax))
ok("Lemma10: 2pi<=7", 2*pi < 7)
sig = (arb(1)/6).atan()/(2*pi); eta = 1/(pi*sig); eps = arb(1)/250
ok("Sec7: 12<eta/b<12.2", eta > 12 and eta < arb("12.2"), f(eta))
ok("Sec7: 5e-5<X'b/M<6e-5", eps*sig/2 > arb("5e-5") and eps*sig/2 < arb("6e-5"), f(eps*sig/2))
ok("Sec7: 0.94 sigma>=0.0246", arb("0.94")*sig > arb("0.0246"), f(arb("0.94")*sig))
ok("Sec7: 3eps-0.94 sigma<-1/100", 3*eps-arb("0.94")*sig < -arb("0.01"), f(3*eps-arb("0.94")*sig))
ok("Sec7: S_X/eta >= 100*2pi/eps*kappa>=1e4", 200*pi/eps*kmin > 10000, f(200*pi/eps*kmin))
ok("Sec7: pi l^2 t0^2 = 2.5e7*eps*M=1e5 M", (arb(25000000)*eps-100000).contains(0))
ok("Sec7: w bounds: X'/2>=1e-5 M/b, 2X'<=M/b, eps/16>=1e-5", eps*sig/4 > arb("1e-5") and eps*sig < 1 and eps/16 > arb("1e-5"))
# C_0 in Lemma 9: 3 N R = 3N*N_0/(lambda Y), Y>=2T, T=C_0 N M log(2+M)/b  => 27 kappa/(2 lamk C_0 log(2+M)) <= 1
import math
sup = max((1+math.log(math.ceil(8*M)))/math.log(2+M)*math.ceil(8*M)/(9*M) for M in [1+0.001*k for k in range(20000)]+[10**(k/50) for k in range(65,3000)])
print("Lemma 9: C_0 =", 27/(2*float(lamk))*sup, "is enough (sup of kappa/log(2+M)*N0/9M =", sup, ")")
