# Curated by Paata Ivanisvili
# Numerical check of the explicit constants and identities used in main.tex (evidence, not part of a proof).
import mpmath as mp, random, math
mp.mp.dps = 40
ok = []
def chk(name, cond):
    ok.append(bool(cond)); print(("ok   " if cond else "FAIL ")+name)
pi=mp.pi; s2=mp.sqrt(pi/2)
chk("|u|<=sqrt(pi/2)<1.26 on Q", s2<mp.mpf('1.26'))
chk("(4.1) Jensen: 0.2+(4e)^2/2<=60", mp.mpf('0.2')+(4*mp.e)**2/2<=60)
chk("(4.1) 4e+1/10<=12", 4*mp.e+mp.mpf('0.1')<=12)
chk("(5) 487^2/4>59000", mp.mpf(487)**2/4>59000)
chk("(6.2) 64 sqrt(pi)<=114, 114*8=912", 64*mp.sqrt(pi)<=114 and 114*8==912)
chk("(6.5) 2/0.98<=2.1", 2/mp.mpf('0.98')<=2.1)
R=mp.mpf(32); Rp=(mp.mpf('1.02')*R+mp.mpf('0.02'))/mp.mpf('0.98')
chk("(6.6) R'<=2R at R=32", Rp<=2*R)
chk("(6.6) 2R+2R'+2+R/8<=7R at R=32", 2*R+2*Rp+2+R/8<=7*R)
chk("(6.7) rho-sqrt(pi/2)>=rho/2 at rho=4", 4-s2>=2)
chk("(7.2) 4R+4*2R+4<=13R at 32; 13/0.98<=14", 12*R+4<=13*R and 13/mp.mpf('0.98')<=14)
chk("(7.2) sqrt(pi)+sqrt(pi/2)<=4", mp.sqrt(pi)+s2<=4)
chk("(8) 200+1000+1000+2=2202, 0.09r", 200+2000+2==2202)
chk("(8.2) r/5+r/1000<=r/4; 33rho<=r/10; 0.04-1.5*32<0", 0.2+0.001<=0.25 and 33/1000<=0.1 and 0.04-1.5*32<0)
chk("(9) 1/8-1/10=1/40>0; (10) 1/90-1/100=1/900", mp.almosteq(mp.mpf(1)/90-mp.mpf(1)/100, mp.mpf(1)/900))
chk("(10B) 1/5-1/90>1/6", mp.mpf(1)/5-mp.mpf(1)/90>mp.mpf(1)/6)
chk("(11) 2 sqrt(e/(16e))=1/2; sum e^{-4^n}<1/2", 2*mp.sqrt(mp.mpf(1)/16)==mp.mpf(1)/2 and sum(mp.e**(-4**n) for n in range(1,6))<0.5)

# Weierstrass sigma of sqrt(pi)(Z+iZ) by its product; check (2.5) and Lemma 2.1
def sig(z,N=60):
    w=mp.sqrt(pi); t=mp.e**(-pi)              # q = exp(i pi tau) with tau=i
    v=pi*z/w
    th=mp.jtheta(1,v,t); th1=mp.jtheta(1,0,t,1)
    return w/pi*mp.exp(z*z/2)*th/th1          # eta_1/(2 omega_1) = 1/2 since eta(sqrt pi)=sqrt pi
def K(z,w):
    s=sig(w); s/=abs(s); return s*mp.exp(z*mp.conj(w)-abs(w)**2/2)/mp.sqrt(pi)
random.seed(1); m5=mL=0
for _ in range(20):
    a,b=random.randint(-3,3),random.randint(-3,3); om=mp.sqrt(pi)*mp.mpc(a,b)
    eps=1 if (a%2==0 and b%2==0) else -1
    z=mp.mpc(random.uniform(-1,1),random.uniform(-1,1)); w=mp.mpc(random.uniform(-2,2),random.uniform(-2,2))
    l=sig(z+om); r=eps*sig(z)*mp.exp(mp.conj(om)*z+abs(om)**2/2); m5=max(m5,abs(l/r-1))
    l=K(z+om,w+om)/sig(z+om); r=K(z,w)/sig(z); mL=max(mL,abs(l/r-1))
print("max relative error in (2.5): ",mp.nstr(m5,3)); print("max relative error in Lemma 2.1: ",mp.nstr(mL,3))
chk("(2.5) and Lemma 2.1 to 1e-30", m5<mp.mpf(10)**-30 and mL<mp.mpf(10)**-30)
# T_w T_w' identity and (T_w H)'(0) = (H'(w)-conj(w)H(w))exp(-|w|^2/2)
H=lambda z: mp.exp(z/3)*(z-mp.mpc(1,2))*(z+1); w=mp.mpc('0.3','-0.7')
T=lambda P,w: (lambda z: P(z+w)*mp.exp(-z*mp.conj(w)-abs(w)**2/2))
d=mp.diff(T(H,w),0); e=(mp.diff(H,w)-mp.conj(w)*H(w))*mp.exp(-abs(w)**2/2)
chk("(G3) derivative formula", abs(d-e)<mp.mpf(10)**-15)
print("ALL OK" if all(ok) else "SOME CHECK FAILED", len(ok),"checks")
