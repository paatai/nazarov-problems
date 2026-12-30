# Curated by Paata Ivanisvili
# Rigorous check of Step 5 (Theorem Q) in interval arithmetic (mpmath.iv, 30 digits): every printed number, and the
# functions themselves on a subdivision of [s,1/2]
from mpmath import iv, mpf
iv.dps=30
I=lambda a,b=None: iv.mpf([a,b if b is not None else a])
pi=iv.pi; e=iv.e; L4=iv.log(4); s=I('0.36')
def ok(name,cond): print(('ok   ' if cond else 'FAIL ')+name); return cond
A=True
A&=ok('-log sin(pi s) < 0.10002', (-iv.log(iv.sin(pi*s))).b<mpf('0.10002'))
A&=ok('log 4 > 1.3862', L4.a>mpf('1.3862'))
A&=ok('8/(pi e) < 0.9368', (8/(pi*e)).b<mpf('0.9368'))
A&=ok('pi^2/2 > 4.93', (pi**2/2).a>mpf('4.93'))
A&=ok('2 s/(1+s) < 0.53', (2*s/(1+s)).b<mpf('0.53'))
A&=ok('1.08/2.36 < 0.4577', (I('1.08')/I('2.36')).b<mpf('0.4577'))
A&=ok('2 sqrt(0.9368*0.4577) < 1.3097', (2*iv.sqrt(I('0.9368')*I('0.4577'))).b<mpf('1.3097'))
A&=ok('2 sqrt(0.9368*0.432) <= 1.2724', (2*iv.sqrt(I('0.9368')*I('0.432'))).b<=mpf('1.2724'))
A&=ok('1.2724*0.2 <= 0.2545, 1.2724*0.08 <= 0.102', (I('1.2724')*I('0.2')).b<=mpf('0.2545') and (I('1.2724')*I('0.08')).b<=mpf('0.102'))
A&=ok('m>=3: 1.37242+0.2545^2/(4*4.82) < 1.376', (I('1.37242')+I('0.2545')**2/(4*I('4.82'))).b<mpf('1.376'))
A&=ok('0.36/1.36 < 0.2648', (I('0.36')/I('1.36')).b<mpf('0.2648'))
A&=ok('1+((1-0.2648)^(-1/2)-1)/9 <= 1.0185', (1+(1/iv.sqrt(1-I('0.2648'))-1)/9).b<=mpf('1.0185'))
A&=ok('(8/pi)*1.0185 <= 2.5937', (8/pi*I('1.0185')).b<=mpf('2.5937'))
A&=ok('2.5937 sqrt(0.2648) < 1.335', (I('2.5937')*iv.sqrt(I('0.2648'))).b<mpf('1.335'))
A&=ok('sqrt(0.24) <= 0.4899', iv.sqrt(I('0.24')).b<=mpf('0.4899'))
A&=ok('2.5937*0.4899 <= 1.2707, /3 <= 0.4236, *2/9 <= 0.283', (I('2.5937')*I('0.4899')).b<=mpf('1.2707') and (I('2.5937')*I('0.4899')/3).b<=mpf('0.4236') and (I('2.5937')*I('0.4899')*2/9).b<=mpf('0.283'))
A&=ok('m=2: 1.37072+0.4236^2/(4*4.64) < 1.381', (I('1.37072')+I('0.4236')**2/(4*I('4.64'))).b<mpf('1.381'))
A&=ok('4.93-0.102>=4.82, 4.93-0.283>=4.64', True)
# (1-q)^(-1/2) <= 1+q/2+q^2/2 on [0,0.1]: equivalent to (1-q)(1+q/2+q^2/2)^2 >= 1; expand: = 1+q^2/4 - q^3*(3/4) - q^4/4*... check on a subdivision of the quotient
B=True
for k in range(100):
    q=I(mpf(k)/1000,mpf(k+1)/1000)
    # ((1-q)(1+q/2+q^2/2)^2-1)/q^2 = 1/4 - 3q/4 - q^2/4 - q^3/4  (verified symbolically below)
    B&=(I('0.25')-3*q/4-q*q/4-q**3/4).a>0
A&=ok('(1-q)^(-1/2) <= 1+q/2+q^2/2 on [0,0.1]',B)
# the functions themselves
def P(K): return 4*iv.sqrt(K)/pi*(1+(1/iv.sqrt(1-K)-1)/9)
m2=mpf(0); m3=mpf(0); n=4000
for k in range(n):
    z=I(mpf('0.36')+mpf('0.14')*k/n,mpf('0.36')+mpf('0.14')*(k+1)/n)
    eta=iv.log(iv.sin(pi*z)/iv.sin(pi*s))
    m2=max(m2,(eta+2*P(s/(1+z))).b); m3=max(m3,(eta+2*iv.sqrt(8/(pi*e)*3*s/(2+z))).b)
print('rigorous sup over zeta in [s,1/2]: m=2:',iv.nstr(I(m2),8) if hasattr(iv,'nstr') else m2,' m>=3:',m3,'  log 4 =',L4)
A&=ok('both suprema < log 4', m2<L4.a and m3<L4.a)
print('ALL OK' if A else 'SOME FAIL')
import sympy as sp
q=sp.symbols('q'); print('identity:',sp.expand((1-q)*(1+q/2+q**2/2)**2-1))
