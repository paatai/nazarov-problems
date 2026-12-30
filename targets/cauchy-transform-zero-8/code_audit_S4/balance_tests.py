# Curated by Paata Ivanisvili
# Audit of N054, constructor_2, part S4: balance points (Theorem 5 (c)), means against sharp radii, example 4.4.
import numpy as np
pi=np.pi; gx,gw=np.polynomial.legendre.leggauss(60)
def quad(f,a,b,n=1):
    t=np.linspace(a,b,n+1); return sum((f((t[i]+t[i+1])/2+(t[i+1]-t[i])/2*gx)*gw).sum()*(t[i+1]-t[i])/2 for i in range(n))
def moeb(A):  # L(z)=(az+b)/(cz+d)
    a,b,c,d=A
    L=lambda z:(a*z+b)/(c*z+d); return L
# ---------- (1) atoms only, three ends with a common balance point that is not an end
print('== (1) three ends 0, 1, oo with masses t, 1, t^2, t = exp(2 pi i/3)')
t=np.exp(2j*pi/3); x=[0,1]; m=[t,1.0]; M=sum(m)
bal=lambda j:x[j]+m[j]/sum(m[l]/(x[j]-x[l]) for l in range(2) if l!=j)
a=[bal(0),bal(1),sum(m[j]*x[j] for j in range(2))/M]     # for x_3 = oo: centre of mass
print('   a_1, a_2, a_3 =',np.round(a,12),'  expected -t =',np.round(-t,12))
L=lambda z:1/(z+t); p=[L(0),L(1),0.0]; mm=[t,1.0,-(1+t)]
print('   after a -> oo: equilibrium sums',['%.1e'%abs(sum(mm[l]/(p[j]-p[l]) for l in range(3) if l!=j)) for j in range(3)],' total mass %.1e'%abs(sum(mm)))
# ---------- (2) one end: atom x1 and the segment [-1,1], F = 1/((z-x1)(z^2-1)^{1/2}), nu(C)=0
print('== (2) one end: F = 1/((z-x1) sqrt(z^2-1)), x1 = .5+.3i')
x1=.5+.3j; s=lambda z:z*np.sqrt(1-1/z**2); m1=1/s(x1)
dens=lambda u:(1/((u-x1)*1j*np.sqrt(1-u**2)))*1j/pi     # (i/pi) F^+ dx on [-1,1], F^+ from above
I=lambda g:quad(lambda th:g(np.sin(th))*np.cos(th)*dens(np.sin(th)),-pi/2+1e-12,pi/2-1e-12,20)
print('   nu(C) = %.1e'%abs(I(lambda u:1+0*u)+m1))
c1=I(lambda u:1/(x1-u)); print('   a_1 = x1+m1/c1 =',np.round(x1+m1/c1,10),' expected 1/x1 =',np.round(1/x1,10))
Lm=lambda z:1/(z-1/x1); print('   L(a_1) = oo: L(x1) - midpoint of L(+-1): %.1e;  C(nu\')(L(x1)) = %.1e'%(abs(Lm(x1)-(Lm(1)+Lm(-1))/2),abs(I(lambda u:1/(Lm(x1)-Lm(u))))))
# ---------- (3) flips of the sign near an atom: means converge, sharp radii do not
print('== (3) F = t/(z-t^2)+1/(z+t)+t^2/z (solution with three atoms, all a_j = oo); sign changed in G_l = {rho_l<|z|<rho_l(1+al_l), |arg z|<al_l}, rho_l = 16^-l, al_l = 8^-l')
F=lambda z:t/(z-t**2)+1/(z+t)+t**2/z
def Cr_G(rho,al,r,F,rot=1.0):      # int_{|w|>r} dnu_l(w)/(0-w), nu_l = (1/pi i)F dw on the boundary of rot*G_l (counterclockwise)
    R=rho*(1+al); tot=0
    arc=lambda q,b0,b1:quad(lambda b:F(rot*q*np.exp(1j*b))*1j,b0,b1)            # F dw/w on |w|=q
    rad=lambda q0,q1,b:quad(lambda q:F(rot*q*np.exp(1j*b))/q,q0,q1)            # F dw/w on a radius
    if r<R: tot+=arc(R,-al,al)
    if r<rho: tot+=arc(rho,al,-al)
    lo=max(r,rho)
    if lo<R: tot+=rad(lo,R,-al)-rad(lo,R,al)
    return -tot/(1j*pi)
for l in range(1,6):
    rho,al=16.0**-l,8.0**-l; mid=rho*(1+al/2)
    mean=quad(np.vectorize(lambda r:Cr_G(rho,al,r,F)),rho*(1+1e-13),rho*(1+al)*(1-1e-13))/(.9*rho)
    print('   l=%d: C_r(nu_l)(0) for r<rho_l: %.1e, inside the shell: %.3e (2|m|al/(pi rho) = %.3e), r>R: %.1e;  mean over (.9 rho,1.8 rho): %.1e;  mass of nu_l about %.1e'%(l,abs(Cr_G(rho,al,rho/2,F)),abs(Cr_G(rho,al,mid,F)),2*al/pi/rho,abs(Cr_G(rho,al,3*rho,F)),abs(mean),6*al/pi))
# ---------- (4) symmetric flips G_l and -G_l for an odd F: sharp limit 0 for Z, no sharp limit for L o Z
print('== (4) odd F = 1/(z+1)+1/(z-1)-1/(2z), flips in G_l and -G_l; L(w) = w/(1-w/2), kap = L\'\'(0)/2L\'(0) = 1/2')
Fo=lambda z:1/(z+1)+1/(z-1)-.5/z
def P_disc(rho,al,sig,F,rot,tt=.5):   # int over |L(w)|>sig: boundary of G_l outside of the disc |w|<=sig|1-tt w|
    ins=lambda w:abs(w)>sig*abs(1-tt*w); R=rho*(1+al); tot=0
    for (f,a,b) in ((lambda b_:rot*R*np.exp(1j*b_),-al,al),(lambda b_:rot*rho*np.exp(1j*b_),al,-al)):
        tot+=quad(lambda b_:np.where(ins(f(b_)),F(f(b_))*1j,0),a,b,400)
    for (b_,sg) in ((-al,1),(al,-1)):
        tot+=sg*quad(lambda q:np.where(ins(rot*q*np.exp(1j*b_)),F(rot*q*np.exp(1j*b_))/q,0),rho,R,400)
    return -tot/(1j*pi)
for l in range(2,6):
    rho,al=16.0**-l,8.0**-l; R=rho*(1+al)
    sh=abs(Cr_G(rho,al,rho*(1+al/2),Fo,1.0)+Cr_G(rho,al,rho*(1+al/2),Fo,-1.0))
    v=P_disc(rho,al,R,Fo,1.0)+P_disc(rho,al,R,Fo,-1.0)     # radius sigma = R for L o Z: cuts G_l, not -G_l
    print('   l=%d: centred disc, both flips: %.1e;   disc |L(w)|<=R_l: %.3e'%(l,sh,abs(v)))
# ---------- (5) Example 4.4: formulas for a_1(h o Z), a_2(h o Z), h = z+eta/(z-p), on F = (1/z)((z^2-A^2)/(z^2-B^2))^{1/2}
print('== (5) formulas of 4.4 (local at 0 and oo), F = (1/z) sqrt((z^2-1)/(z^2-4)) with cuts [-2,-1], [1,2]; eta, p as in the text')
Fz=lambda z:np.sqrt((z-1)/(z-2)+0j)*np.sqrt((z+1)/(z+2)+0j)/z
for p,eta in ((1.1+1.3j,.3-.2j),(-.7+2j,.15j)):
    h=lambda z:z+eta/(z-p); dh=lambda z:1-eta/(z-p)**2
    n=4096; th=2*pi*np.arange(n)/n
    z=.3*np.exp(1j*th); dz=1j*z*2*pi/n                      # loop around 0
    m0=(Fz(z)*dz).sum()/(2j*pi); c0=(Fz(z)*dz/(h(z)-h(0))).sum()/(2j*pi)     # F1(zeta) = m/(zeta-h(0))+c+..: c = (1/2 pi i) oint F1 dzeta/(zeta-h(0))
    a1=h(0)+m0/c0; a1t=-eta/p+(p**3/eta)*(1-eta/p**2)**2
    z=60*np.exp(1j*th); dz=1j*z*2*pi/n; MM=(Fz(z)*dz).sum()/(2j*pi); a2=(h(z)*Fz(z)*dz).sum()/(2j*pi)/MM
    print('   a_1(Z_1) = %s, formula %s, error %.1e;  a_2(Z_1) = %.1e (text: 0);  h(0) = %s'%(np.round(a1,8),np.round(a1t,8),abs(a1-a1t),abs(a2),np.round(h(0),6)))
# ---------- (6) 4.2: delta-loops of Definition 5 are not circles
print('== (6) loops of Definition 5 near an isolated end with mass m = |m|e^{i b} at oo: |z| on the psi-piece changes by the factor exp(pi sin 2b)')
for b in (1,10,45): print('   b = %2d degrees: factor %.3f'%(b,np.exp(pi*np.sin(2*b*pi/180))))
