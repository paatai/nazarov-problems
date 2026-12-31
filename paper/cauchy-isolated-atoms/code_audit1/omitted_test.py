# Curated by Paata Ivanisvili
# Own test of (4.3) and of Prop. 4.6 for the disc with ends 0 and r: on the boundary curve P = x(a) is real, Q = a0 + i y(a);
# omitted area of S+lambda K = (pi/2) R (1-|lambda|^2) means |oint x dy| = pi R, R = half the length of the interval (10.4).
import mpmath as mp
mp.mp.dps=25
for r in [mp.mpf('0.2'),mp.mpf('0.5'),mp.mpf('0.8')]:
    K=mp.ellipk(r*r);E=mp.ellipe(r*r); lo=-1/(r*(1-r*r)); hi=(3-4*E/K)/(r*(1-r*r)); R=(hi-lo)/2
    eta=-2/r*(E/((1-r*r)*K)-1); C=mp.sqrt((1-r*r)/r)
    x=lambda a: C/abs(1-r*mp.expj(a))
    # dQ = -1/2 sqrt(r(1-r^2)) (2 Re(z/(1-rz)) + eta) i da/|1-rz|
    dy=lambda a: -mp.sqrt(r*(1-r*r))/2*(2*mp.re(mp.expj(a)/(1-r*mp.expj(a)))+eta)/abs(1-r*mp.expj(a))
    I=mp.quad(lambda a:x(a)*dy(a),mp.linspace(0,2*mp.pi,9)); per=mp.quad(dy,mp.linspace(0,2*mp.pi,9))
    y=[mp.quad(dy,[0,mp.pi*k/12]) for k in range(1,12)]
    print('r=',r,' |oint x dy|=',mp.nstr(abs(I),15),' pi R=',mp.nstr(mp.pi*R,15),' period of Q',mp.nstr(per,3),' sign of y on (0,pi):',set(int(mp.sign(v)) for v in y))
