# Curated by Paata Ivanisvili
# All numerical estimates in constructor_A_part5.md (N121, Theorem 11), in ball arithmetic (python-flint, 100 bits). Written by the auditor.
from flint import arb, ctx
ctx.prec=100
A=lambda s: arb(s)
ok=True
def chk(name,cond,val=None):
    global ok; ok=ok and bool(cond); print(('ok   ' if cond else 'FAIL '),name,'' if val is None else val.str(12) if hasattr(val,'str') else val)
two19=arb(2)/19
# Lemma 8 (i): half of the perimeter of the inscribed 16-gon of the ellipse with squared semi-axes .88,.12
p=arb(0); a,b=A('.88').sqrt(),A('.12').sqrt(); P=[(a*(arb.pi()*k/8).cos(),b*(arb.pi()*k/8).sin()) for k in range(17)]
for k in range(16): p+=((P[k+1][0]-P[k][0])**2+(P[k+1][1]-P[k][1])**2).sqrt()
chk('16-gon, half perimeter > 2.112',p/2>A('2.112'),p/2); chk('2.112 > 2+2/19',A('2.112')>2+two19)
psi=lambda e: 2*e*(1-e)/(1+e)+e*e
phi=lambda e: psi(e).sqrt()-e/(1+e)-e
f1=lambda e: (1+(1-e)**2).sqrt()-1-e
dpsi=lambda e: -2+4/(1+e)**2+2*e; ddpsi=lambda e: 2-8/(1+e)**3
e12,e55=A('.12'),A('.055')
chk("psi' > 0 at .12 (psi' decreases)",dpsi(e12)>0,dpsi(e12)); chk("psi'' < -3.6 at .12 (largest value)",ddpsi(e12)<A('-3.6'),ddpsi(e12)); chk('sqrt psi(.12) < .451',psi(e12).sqrt()<A('.451'),psi(e12).sqrt()); chk('-3.6/.902 < -3.9',A('-3.6')/A('.902')<A('-3.9'))
chk('phi(.055) > .2115',phi(e55)>A('.2115'),phi(e55)); chk('phi(.055) < .212',phi(e55)<A('.212')); chk('phi(.12) > .223',phi(e12)>A('.223'),phi(e12)); chk('f(1) at .12 > .2120',f1(e12)>A('.2120'),f1(e12)); chk('.2115/2 > 2/19',A('.2115')/2>two19)
dphi=dpsi(e55)/(2*psi(e55).sqrt())-1/(1+e55)**2-1; chk("phi'(.055) > 0",dphi>0,dphi)
q=phi(e55)/e55.sqrt(); chk('phi/sqrt(eta) at .055 > .902',q>A('.902'),q); chk('.45*.234 > 2/19',A('.45')*A('.234')>two19,A('.45')*A('.234')-two19)
chk('1-.234^2 > .945',1-A('.234')**2>A('.945')); r=A('.945')/(1+arb(1)/19); chk('a/G >= .897',r>A('.897'),r); r=A('.897'); chk('aG/(a+G)^2 >= .249',r/(1+r)**2>A('.249'),r/(1+r)**2); chk('4*.766*.249 > .76',4*A('.766')*A('.249')>A('.76'),4*A('.766')*A('.249')); chk('sqrt 1.76 > 1.326',A('1.76').sqrt()>A('1.326'))
c1=A('.326')*A('.475')*A('1.945'); c2=A('1.525')*(arb(1)/19+A('.234')**2); chk('coefficients .30, .17 in (iv)',c1>A('.30') and c2<A('.17'),c1); chk('1/19+.234^2 <= .1075',arb(1)/19+A('.234')**2<A('.1075'))
# Section 5
d=5; chk('d=5: 1.2+sqrt 1.6 > 2 sqrt 1.5',A('1.2')+A('1.6').sqrt()>2*A('1.5').sqrt(),A('1.2')+A('1.6').sqrt()-2*A('1.5').sqrt()); chk('d>=6: 1+sqrt2 > 2.414 > 2.367 > 2 sqrt 1.4',1+arb(2).sqrt()>A('2.414') and A('2.367')>2*A('1.4').sqrt())
y=A('.1495'); L=4*(2+y)*(4-2*y*(2+y)); Rr=y*(arb(26)/3+y*arb(119)/9)**2; chk('d=4: (5.1) at y0=.1495',L>A('28.8') and Rr<17,Rr); chk('(5/3)*.68965-1 < .1495',arb(5)/3*A('.68965')-1<y)
for d in range(6,2001): 
    if not (1+arb(1)/d+(2-arb(2)/d).sqrt()>2*(arb(d+1)/(d-1)).sqrt()): chk('d=%d'%d,False)
chk('Section 5 inequality directly for 5<=d<=2000',all(1+arb(1)/d+(2-arb(2)/d).sqrt()>2*(arb(d+1)/(d-1)).sqrt() for d in range(5,2001)))
print('ALL OK' if ok else 'FAILED')
