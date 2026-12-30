# Curated by Paata Ivanisvili
import sympy as sp
# (A) Lemma 12.1: Hessian sum on the round sphere, f=F(sin s), g=ds^2+sin^2 dtheta^2+cos^2 g_S
r,t,gam=sp.symbols('r t gamma',positive=True)
F=sp.log(t)-1+(r/t)**sp.Rational(1,2)
F1=sp.diff(F,r);F2=sp.diff(F,r,2)
nu=F2*(1-r**2)-F1*r
v=F1*(1-r**2)/r
print('A sum*r/F1:',sp.simplify((nu+v)*r/F1))
G=(r/t)**gam;G1=sp.diff(G,r);G2=sp.diff(G,r,2)
print('A gamma:',sp.simplify((G2*(1-r**2)-G1*r+G1*(1-r**2)/r)*r/G1))
# (B) Lemma 7.1: k', k''
T,e=sp.symbols('T epsilon',positive=True)
k=2*((T**2+e**2)**sp.Rational(1,4)-1)
mu=(T**2+e**2)**sp.Rational(-3,4)
print('B k1:',sp.simplify(sp.diff(k,T)-T*mu),' k2:',sp.simplify(sp.diff(k,T,2)-mu*(e**2-T**2/2)/(T**2+e**2)))
print('B max const:',sp.N(4*sp.sqrt(2)*3**sp.Rational(-3,4)))
# (C) exponents of Lemma 6.1 with sigma=s^{1/16}, w=s^{3/4}, amplitude s^{7/4}
R=sp.Rational
sig=R(1,16);w=R(3,4);amp=R(7,4);z=1
print('C second-derivative amplitude',amp-2*w,' gamma term',amp-2*w-sig+2*z,' cross',amp-w-sig+z,' chi term',amp-2*sig,' 4zs',2)
print('C sigma*w',sig+w,'>=7/8?', sig+w<=R(7,8),' D^k p const exponent',amp-(sig+w))
print('C R4: qr*Hess',R(23,8)+R(1,4)-sig,'>=3; lower',R(23,8)+R(3,2),'<=9/2')
print('C R3: s1',R(1,4)+R(7,8),' type G(7/8): need 9/8<=21/16',R(9,8)<=R(21,16))
# (D) potential exponents
print('D cells:',R(1,8)-R(7,8)/14,' ridge:',2+R(23,8)/14,'<5/2')
