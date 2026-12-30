# Curated by Paata Ivanisvili
# own check of Lemma 6.4 (J), Lemma 6.5 (J >= 1+0.17 sin^2) and of the table I_+, I_-
from mpmath import mp, mpf, quad, sin, cos, pi, log, sqrt, atanh, nstr
mp.dps=20
def f(b,a):
    r=max(abs(b),abs(a))+abs(a)
    if a!=0 and b!=0 and abs(b)>abs(a): r+=(1 if b>0 else -1)*a*log(abs(b)/abs(a))
    return r
def J(c): s,k=sin(c/2),cos(c/2); return (1+s+k+k*k*atanh(s)-s*s*atanh(k))/2
for c in (mpf('0.3'),mpf(1),mpf('1.57'),mpf(2),mpf('2.6'),mpf('3.0')):
    br=sorted({x%(2*pi) for x in (c/2,c/2+pi/2,c/2+pi,c/2+3*pi/2,pi/2,3*pi/2,c+pi/2,c+3*pi/2)}|{mpf(0),2*pi})
    I=quad(lambda t:f(cos(t-c),cos(t)),br)/8
    print(nstr(c,4),nstr(I,12),nstr(J(c),12),nstr((J(c)-1)/sin(c)**2,6))
m=min((J(pi*i/4000)-1)/sin(pi*i/4000)**2 for i in range(1,4000)); print('min (J-1)/sin^2 =',nstr(m,8))
Ip=lambda k:mpf(2)/3*k+mpf(2)/15*k**3-mpf('1.36')*(1-k*k); Im=lambda k:log((1+sqrt(1-k*k))/k)-1/(1+sqrt(1-k*k))
e=[0,.29,.38,.44,.48,.52,.55,.58,.61,.64,.67,.7072]
for l,r in zip(e,e[1:]): print(l,r,nstr(Ip(mpf(str(l))),5),nstr(Im(mpf(str(r))),5),nstr(Ip(mpf(str(l)))+Im(mpf(str(r))),4))
