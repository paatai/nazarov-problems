# Curated by Paata Ivanisvili
# Paper audit 1 of N121 (centres-circumcentre-high-dimensions): all numbers of Section 2 (except the two box computations), ball arithmetic.
from flint import arb, ctx
ctx.prec=120
pi=arb.pi()
def g(d): return (arb(d)/2).gamma()/(pi.sqrt()*((arb(d)+1)/2).gamma())
def k(n): return pi.sqrt()/2*((arb(n)+1)/2).gamma()/(arb(n)/2).gamma()
def chk(name,cond,val=None): print(("OK   " if cond else "FAIL ")+name+("" if val is None else "   [%s]"%val.str(8)))
A=lambda s: arb(s)
g8=g(8); vt=g8/6
chk("gamma_8 = 32/(35 pi)", (g8-arb(32)/(35*pi)).contains(0), g8)
chk("mu <= gamma_d zeta/(1-vt) <= 0.4 (zeta <= 7/6)", g8*A(7)/6/(1-vt) < A("0.4"), g8*A(7)/6/(1-vt))
chk("t>=0.9: mu <= 0.32", g8*(1+A("0.1")/6)/(1-vt) < A("0.32"), g8*(1+A("0.1")/6)/(1-vt))
c0=lambda t: 1-(1+g8-A(t))/7
chk("c_0(0.9) > 0.9", c0("0.9")>A("0.9"), c0("0.9"))
chk("bracket 1/2+3/(2*81) < 0.5186", A(1)/2+A(3)/162 < A("0.5186"), A(1)/2+A(3)/162)
chk("1-mu^2 > .5186(1.9-mu) at mu=0, 0.4", A(1)>A("0.5186")*A("1.9") and 1-A("0.16")>A("0.5186")*A("1.5"))
chk("7 c_0(0.9875) >= 6.69", 7*c0("0.9875")>A("6.69"), 7*c0("0.9875"))
chk("1-1/6.69 >= 0.85", 1-1/A("6.69")>A("0.85"), 1-1/A("6.69"))
ph=A("0.9875").acos()+A("0.025").sqrt()/A("6.69"); chk("phi < 0.2", ph<A("0.2"), ph)
x=A("0.425")*A(2).sqrt(); chk("s >= 0.6 sqrt(eps)", x*(1-A("0.01")/6)>A("0.6"), x*(1-A("0.01")/6))
chk("0.207 <= 1/(2(1+sqrt2))", 1/(2*(1+A(2).sqrt()))>A("0.207"), 1/(2*(1+A(2).sqrt())))
chk("S_j >= 1: 0.34/0.207 cos^2(0.2)", A("0.34")/A("0.207")*A("0.2").cos()**2>1, A("0.34")/A("0.207")*A("0.2").cos()**2)
v=A("0.1035")*A("0.6")/(1+A("0.6")*A("0.0125").sqrt()); chk("0.058", v>A("0.058"), v)
chk("0.058 sqrt(eps) >= eps/2 for eps<=0.0125", A("0.058")>A("0.0125").sqrt()/2, A("0.0125").sqrt()/2)
worst=None
for d in range(8,200):
    n=d-1; kn=k(n); kk=k(n+1)/kn
    r1=(1+(A("0.1")+A("0.32"))/(d-2))/kn
    xi=(A(3*d)/(2*n*(d-2))+A("0.65"))/kn
    H=((d-2-g(d))*A("0.9")+2*A("0.81")-1)/n
    loss=A("1.745")*2*kn/A("1.82")*xi**n
    D=(A("1.3")*A("0.951")*n-2*A("0.072"))/d
    ok=[r1<A("0.67"), xi<A("0.585"), H>A("0.82"), loss<A("0.072"), D>A("1.06"), A(d+4)/(2*n)<A("0.858"), kk<A("1.1"), kn>A("1.5999999")]
    if d==8: print("d=8: k=%s (exact 8/5: %s), rho_m<=%s, xi(1.3)=%s, H>=%s, loss=%s, D/rho_m>=%s, (d+4)/2n=%s"%(kn.str(10),(kn-A(8)/5).contains(0),r1.str(6),xi.str(6),H.str(6),loss.str(6),D.str(6),(A(d+4)/(2*n)).str(6)))
    if not all(ok): print("FAIL d=",d,ok)
print("d = 8..199: all inequalities of Steps 1-4 hold" )
chk("2*0.67*0.585/(2-0.871) <= 0.695", 2*A("0.67")*A("0.585")/(2-A("0.871"))<A("0.695"), 2*A("0.67")*A("0.585")/(2-A("0.871")))
chk("2/(1+0.82) <= 1.05^2", 2/A("1.82")<A("1.05")**2, 2/A("1.82"))
chk("0.072*0.67 <= 0.049", A("0.072")*A("0.67")<A("0.049"))
