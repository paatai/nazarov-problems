# Curated by Paata Ivanisvili
# N121, audit 1: rigorous (ball arithmetic) check of all decimal numbers used in Parts I and II, and enclosures of k4, k3, C3, phi6, C6.
from flint import arb, ctx
ctx.prec = 200
A = lambda s: arb(s)
pi = arb.pi(); bad = []
def ck(name, cond):
    print(('ok   ' if cond else 'FAIL ')+name)
    if not cond: bad.append(name)
sq = lambda x: x.sqrt()
Ak = lambda k: 2*sq(1-k*k)-2*k*k.acos()
print('--- Part I, Prop. I.4 and Lemmas')
ck('Lemma I.2(ii): 1-.09-.78^2/4-.3*1.08 > 0', 1-A('0.09')-A('0.78')**2/4-A('0.3')*A('1.08') > 0)
ck("phi' <= 3/(2 sqrt2) sqrt(1.78)-2 < -0.584", 3/(2*sq(A(2)))*sq(A('1.78'))-2 < A('-0.584'))
ck('2-sqrt2 < 0.586', 2-sq(A(2)) < A('0.586'))
ck('phi(.78)-.002 > .11', A('1.78')*sq(A('1.78'))/sq(A(2))-A('1.56')-A('0.002') > A('0.11'))
ck('3k^2 <= 8(1-k^2) at .78', 3*A('0.78')**2 < 8*(1-A('0.78')**2))
ck('Lemma I.5: sqrt(1-.39^2) > .92', sq(1-A('0.39')**2) > A('0.92'))
ck('Lemma I.5: bound 1.6', 2*A('0.92')*(1-2*A('0.1521'))+2*A('0.33')*(A('0.92')-A('0.39')) > A('1.6'))
k = A('0.78'); ck('cos kappa(.78) > .625', sq(1-k*k) > A('0.625')); ck('sin 2kappa > .97', 2*k*sq(1-k*k) > A('0.97'))
ck('1-2k^2+k sqrt(1-k^2) > .27', 1-2*k*k+k*sq(1-k*k) > A('0.27')); ck('2k(k-sqrt(1-k^2)) < .25', 2*k*(k-sq(1-k*k)) < A('0.25'))
ck('2*.97*.27-.25 > .27', 2*A('0.97')*A('0.27')-A('0.25') > A('0.27')); ck('.3*1.625-.78*.375 > 0', A('0.3')*A('1.625')-A('0.78')*A('0.375') > 0)
ck('2-.78 pi+.78^2 > .15', 2-A('0.78')*pi+A('0.78')**2 > A('0.15'))
print('--- Theorem I (b), (c)')
ck('2/(pi+2) > .3889', 2/(pi+2) > A('0.3889')); ck('A(.39) < .9290 < .9321', Ak(A('0.39')) < A('0.9290'))
ck('.3889 sqrt3/2 > .3368', A('0.3889')*sq(A(3))/2 > A('0.3368')); ck('(2+pi)*.39/2 < 1.003', (2+pi)*A('0.39')/2 < A('1.003')); ck('1.003*pi/2 < 1.6', A('1.003')*pi/2 < A('1.6'))
ck('arccos(.3368) < 1.2273', A('0.3368').acos() < A('1.2273')); ck('A(.3889) < .9315', Ak(A('0.3889')) < A('0.9315')); ck('A(.3368) < 1.0565', Ak(A('0.3368')) < A('1.0565'))
ck('2.4546*.39 < .9573', A('2.4546')*A('0.39') < A('0.9573')); ck('2*.3889^2 > .3024', 2*A('0.3889')**2 > A('0.3024'))
ck('(i) at .94', A('0.3024')*A('0.94')**2+A('1.7351')*A('0.94')-A('1.8888') > 0)
ck('arccos(.94) > .348', A('0.94').acos() > A('0.348')); ck('sin > .341', sq(1-A('0.94')**2) > A('0.341')); ck('arcsin(.3368) > .343', A('0.3368').asin() > A('0.343'))
ck('sin 1.039 > .861', A('1.039').sin() > A('0.861')); ck('(ii) > 1.39', 2*A('0.3368')+A('1.1978')**2/2 > A('1.39'))
ck('arcsin .39 < .4007', A('0.39').asin() < A('0.4007')); ck('cos 1.0007 > .539', A('1.0007').cos() > A('0.539')); ck('v > .520', A('0.3368')+A('0.341')*A('0.539') > A('0.520'))
ck('cos .6 > .825', A('0.6').cos() > A('0.825')); ck('(iii) first > 1.12', 2*A('0.520')*A('0.825')+A('0.520')**2 > A('1.12'))
v = A('0.3368')+A('0.318'); ck('sin^2 .6 > .318', A('0.6').sin()**2 > A('0.318')); ck('(iii) second > 1.14', 2*v*sq(A('0.3'))+v*v > A('1.14')); ck('(iii) third', A('1.036')**2 > A('1.07'))
print('--- Part II')
c = A('1.6'); s, co = c.sin(), c.cos(); t = (c-s)/(1-co)
ck('t(1.6) < .584', t < A('0.584')); ck('Y(1.6) > 1.31', t*(2*c-s)-co > A('1.31')); ck('sqrt(1+t^2) < 1.16', sq(1+t*t) < A('1.16'))
A1 = 2*(1-co)-c*s-t*(c-s); A2 = c*(2+co)-3*s
ck('A1(1.6) < .109', A1 < A('0.109')); ck('A2(1.6) < .155', A2 < A('0.155')); ck('.109+.155*.584 < .2', A('0.109')+A('0.155')*A('0.584') < A('0.2'))
ck('sin(1.6)/9 >= 1.6^3/60', s/9 > c**3/60); ck('pi^2/2-4 < .9349', pi*pi/2-4 < A('0.9349'))
def bis(f, a, b, n=170):
    a, b = arb(a), arb(b); sa = f(a) > 0
    for _ in range(n):
        m = ((a+b)/2).mid(); fm = f(m)
        if fm.contains(0): break
        if (fm > 0) == sa: a = m
        else: b = m
    return a.union(b)
G = lambda p: ((1+p.sin())/p.cos()).log()
p6 = bis(lambda p: p+2*p.sin()+p.cos()*G(p)-pi, '0.5', '1.2'); J6 = (2-p6.cos())*(pi-p6)-3*p6.sin()
print(' phi6 =', p6.str(20), ' J6 =', J6.str(20), ' C6 =', (J6/(4*pi)).str(20)); ck('J6 > .7276', J6 > A('0.7276'))
print('--- constants of Theorem I')
def body(k):
    k = arb(k)
    def F(e):
        c = e*(k-e); return c*((k/c).acosh()-(1/e).acosh())-1+sq(1-e*e)
    e = bis(F, k/2+A('1e-9'), k-A('1e-9')); c = e*(k-e)
    prim = lambda s: (s*sq(s*s-c*c)+c*c*(s/c).acosh())/2
    C0 = prim(k)-prim(k-e)+k*(k.asin()-e.asin())-(sq(1-e*e)-sq(1-k*k))
    L = 2+2*(sq(k*k-c*c)-sq((k-e)**2-c*c))+2*e.acos()
    return Ak(k)-2*k-2*C0, L, e
k4 = bis(lambda k: body(k)[0], '0.388', '0.39', 100); print(' k4 =', k4.str(20), ' k4/2 =', (k4/2).str(20))
def g3(k):
    m, L, e = body(k); return m+k*L/2
k3 = bis(g3, '0.5', '0.78', 100); m, L, e = body(k3.mid()); print(' k3 =', k3.str(20), ' L =', L.str(15), ' eta =', e.str(12), ' C3 =', (pi*k3/(2*L)).str(18), ' pi k^2/(4|m|) =', (pi*k3*k3/(-4*m)).str(18))
ck('k3 < .78', k3 < A('0.78'))
half = 2/(pi+2); print(' half-disc: b_y =', half.str(12), '; chord-arc value of the text 0.388996..')
print('\nfailures:', bad)
