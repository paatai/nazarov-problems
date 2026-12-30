# Curated by Paata Ivanisvili
# N121 audit of Part 4: all constants of Lemmas 22, 23, 25 and of the conclusion of Section 5 in ball arithmetic; (5.6) with an own formula
from flint import arb, fmpq, ctx
ctx.prec = 100
def R(s):
    s = str(s); n = s.startswith('-'); s = s.lstrip('-'); a = arb(fmpq(int(s.replace('.', '')), 10**len(s.split('.')[1]))) if '.' in s else arb(int(s)); return -a if n else a
c4 = R('0.689641635212260253981151654729'); pi = arb.pi(); deg = lambda x: R(x)*pi/180; res = []
def chk(name, v, op, b):
    b = R(b) if isinstance(b, str) else b; ok = bool(v >= b) if op == '>=' else bool(v <= b) if op == '<=' else bool(v < b); res.append(ok); print('%-66s %-13s %s %-10s %s' % (name, v.str(7, radius=False), op, b.str(6, radius=False), ok))
def iv(a, b): return (a+b)/2+(b-a)/2*arb(0, 1)
J = lambda z: z**4/12-z**5/20; zt = lambda t: c4*(1+t*t).sqrt()+t; ht = lambda t: R('1.25')*(c4*(1+t*t).sqrt()-R('0.61')*t)
C = lambda t: 6*J(zt(t))/(R('0.9895')*ht(t)**3); Cp = lambda t: 12*J(zt(t))/(R('1.999')*ht(t)**3); G = lambda t: R('0.3073')-C(t)-R('0.305')*t
print('--- Lemma 22'); chk('C(0)', C(arb(0)), '<', '0.105'); chk('C(.1021)', C(R('.1021'.replace('.', '0.', 1))), '<', '0.2155'); chk('C(.1133)', C(R('0.1133')), '<', '0.2323'); chk('C(.2)', C(R('0.2')), '<', '0.402'); chk("C'(.075)", Cp(R('0.075')), '<', '0.178'); chk("C'(.15)", Cp(R('0.15')), '<', '0.293'); chk('r_0', R('0.68965')+2*R('0.0105')*R('0.105'), '<', '0.6927'); chk('z_t at t=.2', zt(R('0.2')), '<', '1')
chk('monotone: 0.61 - c4 t/sqrt(1+t^2) at t=.2 (h_t decreasing)', R('0.61')-c4*R('0.2'), '>=', '0')
ok = all(bool(Cp(iv(R('0.075')+R('0.075')*i/400, R('0.075')+R('0.075')*(i+1)/400)) <= R('0.178')+2*R('0.075')*i/400) for i in range(400)); res.append(ok); print("C'(s) <= .178+2(s-.075) on [.075,.15]:", ok)
print('--- Lemma 23'); chk('sigma/|m|^2 = 1/(1+cos .02)', 1/(1+R('0.02').cos()), '<=', '0.51'); chk('c4*.51', c4*R('0.51'), '<=', '0.3518'); chk('c4/(2*1.01)', c4/R('2.02'), '>=', '0.3413'); chk("sigma'", R('0.51')*R('0.0004')+R('0.01'), '<=', '0.0105')
chk('.1/cos(.2)', R('0.1')/R('0.2').cos(), '<=', '0.1021'); chk('G(.1021)', G(R('0.1021')), '>=', '0.0606'); chk('cos 62', deg(62).cos(), '>=', '0.4694'); chk('1/sqrt(1.01)', 1/R('1.01').sqrt(), '>=', '0.995'); g = R('0.995')*R('0.0606'); chk('.995*.0606*.4694', g*R('0.4694'), '>=', '0.0283'); chk('.995*.0606', g, '<=', '0.0606')
chk('.4310*.51+.3518+(1.0606)^2/(4*.3407)', R('0.431')*R('0.51')+R('0.3518')+R('1.0606')**2/(4*R('0.3407')), '<=', '1.3974'); chk('1.3974*.02', R('1.3974')*R('0.02'), '<', '0.0283'); chk('.3413-.0283*.02', R('0.3413')-R('0.0283')*R('0.02'), '>=', '0.3407')
chk('62+.2 rad in degrees', 62+R('0.2')*180/pi, '<', '90'); chk('.1/cos 28', R('0.1')/deg(28).cos(), '<=', '0.1133'); chk('G(.1133)', G(R('0.1133')), '>=', '0'); chk('2C(.1133)*.51+.3518', 2*R('0.2323')*R('0.51')+R('0.3518'), '<=', '0.6'); s = R('0.2').sin(); chk('range 2 at sin(.2)', -R('0.3413')*s*s+R('0.02')*s+R('0.6')*R('0.0004'), '<', '0')
chk('-G(.2)', -G(R('0.2')), '<=', '1'); chk('sin^2 28', deg(28).sin()**2, '>=', '0.22'); s = deg(28).sin(); chk('range 3 at 28', -R('0.3413')*s*s+R('0.02')*s+R('0.02')+R('0.8')*R('0.0004'), '<', '0'); chk('804*.51+.3518', R('0.804')*R('0.51')+R('0.3518'), '<=', '0.8'); chk('range 4', R('0.02')+R('0.6')-(c4-R('0.3518')*R('0.0004')), '<', '0'); chk('range 5', R('0.02')+R('0.12')-(c4-R('0.3518')*R('0.0004')), '<', '0')
print('--- Section 5'); chk('2/cos(.02)', 2/R('0.02').cos(), '<=', '2.001'); chk('c4/2 (M in L25)', c4/2, '<=', '0.345'); chk('c4/(2*1.005625)', c4/(2*R('1.005625')), '>=', '0.3428'); chk('.075/cos 60', R('0.075')*2, '<=', '0.15'); chk('(1/cos-1)/sin^2 at 60', arb(1)/(R('0.5')*R('1.5')), '<=', '1.34'); chk('.178*2.001', R('0.178')*R('2.001'), '<=', '0.357'); chk('.15*1.34*2.001e-4', R('0.15')*R('1.34')*R('0.0002001'), '<=', '0.0001'); chk('psi in (60,90]', R('0.61')*R('0.075')+R('0.6927')/2-(c4-R('0.0000345')), '<=', '-0.29')
x = R('0.02'); chk('((1+t)/12)^(1/3) sin(2 xi)/xi at xi=.02', ((2-R('0.0002001'))/12).root(3)*(2*x).sin()/x, '>=', '1.1'); chk('(pi/8)^(1/3)', (pi/8).root(3), '<=', '0.7324'); chk('.7324/1.1', R('0.7324')/R('1.1'), '<=', arb(2)/3); chk('E_0 max', (R('0.357')+R('0.345'))*R('0.0001'), '<=', '0.0000702'); q = (R('0.0000702')/R('0.34')).sqrt(); chk('w', q.asin(), '<', '0.0144'); chk('w/sqrt', q.asin()/q, '<=', '1.0001')
chk('(sin .48/.48)^2', (R('0.48').sin()/R('0.48'))**2, '>=', '0.923'); chk('.34*.923', R('0.34')*R('0.923'), '>=', '0.3138'); a = deg('60.8')-R('0.0144'); chk('sin(60.8-w)', a.sin(), '>=', '0.8658'); chk('sin(60.8-w-1/2)', (a-R('0.5')).sin(), '>=', '0.5199'); chk('.8658^3*.5199', R('0.8658')**3*R('0.5199'), '>=', '0.3374'); chk('.8658^4', R('0.8658')**4, '>=', '0.5619'); chk('.48+w <= 1/2', R('0.48')+R('0.0144'), '<=', '0.5'); chk('sqrt(.34/.3138)>1.0001', (R('0.34')/R('0.3138')).sqrt(), '>=', '1.0001')
chk('conclusion: |v_e| bound /length', R('0.095')/(1-R('0.095')**2).sqrt(), '<=', '0.1'); chk('cos angle to n', R('0.01').cos()*deg('60.8').cos()/R('1.005625').sqrt()-R('0.02')*R('0.075'), '>=', '0.4849'); chk('.4849 vs cos 62', R('0.4849'), '>=', deg(62).cos()); chk('same for xi_2=.02', R('0.02').cos()*deg('60.8').cos()/R('1.005625').sqrt()-R('0.02')*R('0.075'), '>=', deg(62).cos())
print('--- second chord cone (ii): rotation by .008'); r = R('0.008'); xp = r.cos()-R('0.09')*r.sin(); chk('|y|/x', (R('0.09')+r.sin())/xp, '<=', '0.1'); chk('nu_3/x', R('1.7')/xp, '<', deg(62).tan()); chk('250/4*pi/24576', arb(250)/4*pi/24576, '<=', '0.008')
print('--- (5.6), own formula: I(a,d) with u = x+A, A = a+d'); al = R('0.3138')
def I(a, d, eps, X):
    A = a+d; l = (eps/al).sqrt()+A; u = X+A; H = lambda y: al*(y.log()+2*A/y-A*A/(2*y*y))+eps/(2*y*y); return a**3*(H(u)-H(l))
b1, b2 = R('0.3374'), R('0.5619'); worst = 99; n = 0; ok = True; e = lambda r: R('0.357')*r+R('0.345')*r*r; w0 = lambda r: R('1.0001')*(e(r)/R('0.34')).sqrt(); N, K = 160, 40
for i in range(N):
    r0, r1 = arb(i)/N, arb(i+1)/N; ep, w = e(r1), w0(r1); rhs = R('1.001')*4/3*ep*w; X = 24*(1+r0)
    for j in range(-K, K):
        d0, d1 = w*j/K, w*(j+1)/K; P = I(R('1.5'), d1, ep, X); S = arb(0)
        if i >= N//2: S = I(R('1.5')*r0, -d0, ep, X)
        for x, y in ((b1, b2), (b2, b1)):
            v = x*P+y*S; n += 1; ok = ok and bool(v > rhs); worst = min(worst, float((v/rhs).lower()))
res.append(ok); print('(5.6) on %d boxes: %s, smallest quotient %.4f' % (n, ok, worst)); print('ALL TRUE' if all(res) else 'SOMETHING FALSE', len(res))
