# Curated by Paata Ivanisvili
# Independent check of Section 12 (kernels, Table 2, constants) of the paper.
import mpmath as mp, random
mp.mp.dps = 30
phi = lambda t: t**4*(3-2*t)/(2*(1-t)**2)
k = lambda t: mp.diff(phi, t)/(2*t)
def S(a,b):
    t=a/b; t0=a/(1+a)
    if b>=1+a: return phi(t)/a**6
    return (phi(t0)+k(t0)*(t*t-t0*t0))/a**6
# (b) by random sampling
random.seed(1); worst=mp.mpf('-inf')
for _ in range(20000):
    a=mp.mpf(random.uniform(0.02,1)); b=mp.mpf(1+random.expovariate(1.5)); c=random.uniform(-1,1)
    if random.random()<0.3: c=random.choice([-1,1,1-1e-3])
    xz=a*b*c; q=a*a+b*b-2*xz
    if q<=0: continue
    lhs=(min(mp.mpf(1),1/q)/2-1/(2*b*b)-xz/b**4)/a**4
    worst=max(worst,(lhs-S(a,b))/S(a,b))
print("max relative (lhs-S)/S:", mp.nstr(worst,6))
# zeta: by direct integration and by the formula
def zeta_int(a):
    a=mp.mpf(a); return a*a*mp.quad(lambda b: S(a,b)*mp.mpf(9)/16*b**mp.mpf(1.25),[1,1+a,2*(1+a),10,100,mp.inf])
def zeta_f(a):
    a=mp.mpf(a); u=1+a
    s=mp.nsum(lambda l:(l+1)*a**(l-2)*u**(mp.mpf(1)/4-l)/(l-mp.mpf(1)/4),[2,mp.inf])
    return mp.mpf(9)/32*(s+4*(u+2+3/u)*(u**mp.mpf(.25)-1)-mp.mpf(4)/9*(1/u+1/u**2+1/u**3)*(u**mp.mpf(2.25)-1))
for i in range(1,11):
    a=mp.mpf(i)/10
    print(i/10, mp.nstr(zeta_int(a),8), mp.nstr(zeta_f(a),8), mp.nstr(mp.mpf('.6')+mp.mpf('.9')*(a-mp.mpf('.1'))**2,6))
m=mp.mpf(1)/4
c1=8*(1-m)**2-m*(m+2)+(4-m)*(2-m)-mp.mpf(37)/16*m*(m+2)*(2-m)-mp.mpf(11)/2*m*(m+2)
A=lambda n:1.2+1.5*n+37/16*(.25-n)*(2+n)+1.02*(.625-n)+53/32*(.25-n)**2
print("c1 (W=1):",mp.nstr(c1,6)," c2:",4-1-(5.5-111/16)," A:",[round(A(x),5) for x in (.25,.2,.15,.1,0)])
def E(n0):
    r0=mp.sqrt(3*n0/(2+n0)); return 4*(n0/r0**3-1)**2/mp.log(1/r0)
print([mp.nstr(E(mp.mpf(x)),7) for x in ('.2','.15','.1')])
