# Curated by Paata Ivanisvili
# Section 8, own check of every number (mpmath, 40 digits); and tests of the inequalities on random data
from mpmath import mp, mpf, log, exp, sqrt, pi, gamma, e
mp.dps=40
ok=lambda c,t: print(('ok   ' if c else 'FAIL ')+t)
Th=exp(mpf(1)/7); ok(Th<mpf('1.154'),'Theta %s'%mp.nstr(Th,8)); ok(Th-1<mpf('.154'),'theta'); ok((Th-1)*7<mpf('1.0755'),'1.0755: %s'%mp.nstr((Th-1)*7,8))
T=mpf('1.154')
ok((T/14)**2<mpf('.0068'),'.0068'); ok(mpf('.154')*T/2<mpf('.0889'),'.0889'); ok(mpf('.0068')+mpf('.0889')<=mpf('.096'),'.096'); ok(mpf('1.0755')*22/21/7<mpf('.162'),'.162'); ok(9*T**2*mpf('.052')<mpf('.63'),'.63: %s'%mp.nstr(9*T**2*mpf('.052'),6))
ok(mpf('11.2')*log(41)>41 and mpf('11.2')*log(42)<42,'eta split'); f=lambda z:(exp(z)-1-z)/z**3
ok(f(mpf('.15365')*3)<mpf('1.28') and f(mpf('.15365')*41)<mpf('2.15'),'ends %s %s'%(mp.nstr(f(mpf('.46095')),6),mp.nstr(f(mpf('6.29965')),6))); ok(mpf('.15365')/7*mpf('2.15')<mpf('.048'),'.048'); ok(mpf('1.0755')/7<=mpf('.15365'),'.15365')
ok(abs(mpf('1.0755')*mpf('1.6')-mpf('1.7208'))<1e-12,'1.7208'); ok(mpf('1.6')/mpf('1.7208')**2<mpf('.5404'),'.5404'); ok(mpf('.5404')*mpf(42)**(-mpf('.2792'))/log(42)<mpf('.051'),'.051: %s'%mp.nstr(mpf('.5404')*mpf(42)**(-mpf('.2792'))/log(42),6))
eta=lambda n: min(mpf(1)/(7*n),8*log(n)/(5*mpf(n)**2)); eps=lambda n: min(mpf(1)/(4*n*(n+6)),53*log(n)/(20*mpf(n)**3))
mx=0
for n in list(range(3,3000))+[10**4,10**5,10**6]:
    h=eta(n); th=(1+h)**(n-1)-1; ts=(n+1)*th; C=(exp(ts)-1-ts)/ts**2; mx=max(mx,h*C)
    assert (n-1)*h<=mpf(1)/7 and h*C<=mpf('.052')
    z=eps(n)*(mpf('.556')*n+mpf('1.556')); assert exp(z)-1<h, n
    assert eps(n)<=mpf(1)/(27*(n+1)), n
ok(True,'eta*C_* max over n: %s; (b) follows from (a) for all tested n'%mp.nstr(mx,6))
# final contradiction with exact constants per range
for rng,c in ((range(3,10),'n<=9'),(range(10,400),'n>=10')):
    for n in rng:
        a=mpf('.162')/n; A=1-mpf('.096')-a*mpf('.63'); Bq=a*(3*T+2*mpf('.63')); Cq=mpf('.096')+a*(15*T/(n+3)+mpf('.63')); v=(Bq+sqrt(Bq*Bq+4*A*Cq))/(2*A); r=3*T*v+mpf('.63')*(1+v)**2; assert r<3*mpf(n+3)/(n-1),(n,r)
    ok(True,'contradiction '+c)
ok(mpf('.8699')*mpf('.74')**2>mpf('.255')*mpf('.74')+mpf('.2859'),'v<.74'); ok(mpf('3.462')*mpf('.74')+mpf('.63')*mpf('1.74')**2<mpf('4.47'),'4.47'); ok(mpf('.8937')*mpf('.43')**2>mpf('.0766')*mpf('.43')+mpf('.1278'),'v<.43'); ok(mpf('3.462')*mpf('.43')+mpf('.63')*mpf('1.43')**2<mpf('2.78'),'2.78')
ok(1-mpf('.096')-mpf('.054')*mpf('.63')>=mpf('.8699') and mpf('.054')*(3*T+mpf('1.26'))<=mpf('.2550') and mpf('.096')+mpf('.054')*(15*T/6+mpf('.63'))<=mpf('.2859'),'coefficients n<=9'); ok(1-mpf('.096')-mpf('.0162')*mpf('.63')>=mpf('.8937') and mpf('.0162')*(3*T+mpf('1.26'))<=mpf('.0766') and mpf('.096')+mpf('.0162')*(15*T/13+mpf('.63'))<=mpf('.1278'),'coefficients n>=10')
c=lambda z:(1+z*z)*exp(7*z+exp(2*z)*z*z/4)
ok(c(mpf('.1'))<mpf('2.05'),'c(.1) %s'%mp.nstr(c(mpf('.1')),6)); ok(1/(27*sqrt(2))<mpf('.0262') and mpf('.0262')*mpf('2.05')<mpf('.054'),'.054'); ok(1/(54*sqrt(2))<=mpf('.0131'),'.0131'); ok(mpf('.0131')*c(mpf('.054'))<mpf('.0193') and mpf('.0131')*c(mpf('.0193'))<mpf('.0151') and c(mpf('.0151'))<mpf('1.112'),'iteration %s %s %s'%(mp.nstr(mpf('.0131')*c(mpf('.054')),6),mp.nstr(mpf('.0131')*c(mpf('.0193')),6),mp.nstr(c(mpf('.0151')),6)))
ok(mpf('3.224')/108<mpf('.02986') and exp(mpf('.02986'))-1<mpf('.031'),'n=3'); ok(mpf('24.908')/8064<mpf('.00309') and exp(mpf('.00309'))-1<mpf('.0031') and mpf('.00339')<eta(42),'n=42: eta=%s'%mp.nstr(eta(42),7)); ok(mpf('2.65')*(mpf('.556')+mpf('1.556')/43)<=mpf('1.57') and mpf('1.57')*log(43)/43**2<mpf('.0033') and (exp(mpf('.0033'))-1)/mpf('.0033')<mpf('1.002') and mpf('1.57')*mpf('1.002')<mpf('1.6'),'n>=43'); ok((exp(mpf('.035'))-1)/mpf('.035')<=mpf('1.018') and mpf('.139')*mpf('1.018')<=mpf('.1416') and mpf('.1416')<mpf(1)/7,'4..41')
