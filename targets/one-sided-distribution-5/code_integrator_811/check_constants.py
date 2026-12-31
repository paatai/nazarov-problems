# Curated by Paata Ivanisvili
# The numerical inequalities of constructor_8_v2.md to constructor_11_v2.md and of Theorem T1 (audit_hostile_811.md, 3.3), computed again (50 digits).
# Exponents are divided by M; powers of M and constants are not included (harmless for M >= M_0).  "slack" must be >= 0.
from mpmath import mp,mpf,log,exp,pi,e
mp.dps=50; f=mpf
def show(n,s): print('%-70s slack %s'%(n,mp.nstr(s,5))); assert s>=0,n
# ninth text (Theorem Z)
e1=f(10)**-4; T0=4+1/e1
show('[C9] Lagrange sums: log 8.2-log(3e)',log(f('8.2'))-log(3*e)); show('[C9] (a): 5-2 log 8.2',5-2*log(f('8.2')))
show('[C9] Taylor error: (T_0-1) eps_1-1-3 eps_1',(T0-1)*e1-1-3*e1+f(10)**-45); show('[C9] error against 8.2^p: 6-2 log 8.2',6-2*log(f('8.2')))
show('[C9] Prop. 1(b): 0.9*1.5-0.1-5.1 eps_1-1.2',f('1.35')-f('0.1')-f('5.1')*e1-f('1.2'))
show('[C9] Step 1: 1/8-5/100',f(1)/8-f(5)/100); show('[C9] Step 2: 1/8-5/58',f(1)/8-f(5)/58)
show('[C9] G: 0.59*0.58-3 eps_1-0.34',f('0.59')*f('0.58')-3*e1-f('0.34')); show('[C9] (4.2): 1/15-6 eps_1-1/16',f(1)/15-6*e1-f(1)/16); show('[C9] level: 1/16-1/17',f(1)/16-f(1)/17)
# eighth text (Theorem X)
for sigma in (f(1),f(5)):
    A2=exp(120); C9=f(2)
    while C9<10**4*sigma*A2: C9*=2
    et=1/(10**6*sigma*C9); C10=4*e*(C9+2); c2=min(f(10)**-3,f('0.01')/log(C10)); Ap=C9*exp(f('1.2')/c2); dp=f(10)**-3/(2*pi*Ap)
    show('[C8] sigma=%s, Lemma 1: 10^5-64*1350'%mp.nstr(sigma,2),f(10)**5-64*1350); show('[C8] Prop. 4: 1/30-40/1200',f(1)/30-f(40)/1200+f(10)**-45)
    show('[C8] (3.1): 1.2-0.001-1.1',f('1.2')-2*pi*dp*Ap-f('1.1')); show('[C8] Prop. 5: 0.3-2 c_2 log 22-0.24',f('0.3')-2*c2*log(22)-f('0.24'))
    show('[C8] Prop. 6: 0.2-c_2 log C_10-0.18',f('0.2')-c2*log(C10)-f('0.18')); show('[C8] Prop. 7, growth: 0.01-6.6 sigma A" 2/C_9',f('0.01')-f('6.6')*sigma*A2*2/C9)
    show('[C8] Prop. 8, disc: 0.001-6.6 sigma 25 eta_1 C_9',f('0.001')-f('6.6')*sigma*25*et*C9); show('[C8] Prop. 9: 0.001-168 sigma/C_9',f('0.001')-168*sigma/C9)
show('[C8] Prop. 7, Taylor: 0.002(120-log 2)-0.01-0.22',f('0.002')*(120-log(2))-f('0.23')); show('[C8] Prop. 7: 0.008-0.002 log(16e)',f('0.008')-f('0.002')*log(16*e)); show('[C8] Prop. 7: 0.16-0.008-0.14',f('0.012'))
show('[C8] Lemma 3: 0.461-log(4e)/log(200)',f('0.461')-log(4*e)/log(200)); show('[C8] Prop. 8(i): 0.14-1/390-0.13',f('0.01')-f(1)/390); show('[C8] Prop. 8(iii): 0.53*0.16-0.47*0.001-0.08',f('0.53')*f('0.16')-f('0.00047')-f('0.08'))
show('[C8] Prop. 9: 0.07*0.45-0.001-0.029',f('0.0315')-f('0.03')); show('[C8] Prop. 10: 0.0135-1/390-0.01',f('0.0035')-f(1)/390); show('[C8] level: 0.01-1/120',f('0.01')-f(1)/120)
# tenth and eleventh text
show('[C10] Lemma 2: 97-log(8 pi e)-92',5-log(8*pi*e)); show('[C10] 92/30-3',f(92)/30-3); show('[C10] Q10, second step: 1-0.5/0.58',1-f('0.5')/f('0.58'))
show('[C11] phases: 1-2 pi 2600/10^5',1-2*pi*2600/10**5); show('[C11] number of full cells: 1-5/58',1-f(5)/58); show('[C11] Prop. 3(b): 0.9*1.5-0.1-3.1*10^-4-1.2',f('0.05')-f('0.00031'))
# Theorem T1: eps_1 = 10^-3/A
show('[T1] Step 2: 2-0.002-1.9',f('0.098')); show('[T1] Step 3: 0.9*1.8-0.1-1.5',f('0.02')); show('[T1] level: 0.6-1/2',f('0.1'))
# exponents of M in the last steps: J about M^t, product <= M^th, masses M^a/i, lambda and 1/n >= M^-a
for n,t,th,a in (('Y, r_0 = exp(M^1/2)',f(1)/2,f(1)/4,f(1)/20),('Y, r_0 = exp(M^1/4)',f(1)/4,f(1)/4,f(1)/20)): print(n,'light blocks:',mp.nstr(t-a-2*a,3),' Theorem 1 as stated:',mp.nstr(1-t-th,3),' its blind range:',mp.nstr(1-2*t-th,3))
print('all inequalities hold')
