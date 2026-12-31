# Curated by Paata Ivanisvili
# Audit of constructor_C1 (N054): signs and errors in (7.2), (7.3) and Lemma 5(b) for f = G o f_y with a nonlinear G (toy sizes, contour integrals, 200 digits).
# Root o at z=0 (L_o = 1), children c1, c2, c3 of o; c1 has the child a.  All sizes obey rho << d << r, 1/(rL) << 1, but r_c is not a 10th power.
from mpmath import mp, mpf, mpc, sqrt, exp, pi, nstr
mp.dps=200
K=mpf(20); Lo=mpf(1); eo=mpf('1e-2')
class N: pass
def child(v,r,y,name):
    c=N(); c.v=v; c.r=mpf(r); c.y=mpf(y); c.name=name
    x=4*v.L*c.r
    for _ in range(400): x=4*v.L*c.r*sqrt(1-x)**3
    c.rho=c.r*sqrt(x); c.d=K*c.rho; c.h=v.z+c.r; c.z=c.h+c.d; c.L=c.rho**2/(4*sqrt(c.d**2-c.rho**2)**3); c.e=mpf('1e-3')*c.r**2*c.rho
    return c
o=N(); o.z=mpf(0); o.L=Lo; o.e=eo; o.name='o'
c1=child(o,'1e-14','0.8','c1'); a=child(c1,'1e-60','0.5','a'); c2=child(o,'1e-70','0.3','c2'); c3=child(o,'1e-90','1.2','c3')
nodes=[c1,c2,c3,a]
print('1/(r L) for the nodes:',[nstr(1/(c.r*c.L),2) for c in nodes])
def S(w,rho): return w*sqrt(1-(rho/w)**2)
def f_y(z): return z+sum(c.y*(S(z-c.h,c.rho)-(z-c.h))/2 for c in nodes)
G=lambda w: w/(1-(mpf('0.3')+mpf('0.2')*1j)*w)+mpf('0.1')*w**3    # nonlinear, injective near 0, G'(0)=1
f=lambda z:G(f_y(z))
def lau(f,ctr,R,n,m=64):                                  # coefficient of (z-ctr)^n on |z-ctr|=R
    s=mpc(0)
    for k in range(m):
        w=R*exp(2j*pi*(k+mpf('0.5'))/m); s+=f(ctr+w)*w**(-n)
    return s/m
Y=lambda f,c:-(4/c.rho**2)*lau(f,c.h,c.d/4,-1)
for nm,ff in (('f_y',f_y),('G o f_y',f)):
    print(nm,': y_c by the definition in 7.3:',[(c.name,nstr(Y(ff,c),8)) for c in nodes])
    ann=[sqrt(c1.r*mpf('0.1')),sqrt(c1.r*c2.r),sqrt(c2.r*c3.r),c3.r/100]
    b2=[lau(ff,mpf(0),R,2) for R in ann]; b1=[lau(ff,mpf(0),R,1) for R in ann]
    for i,c in enumerate((c1,c2,c3)):
        print("   (7.2) at o, %s: (beta'_i-beta'_{i-1})/L_o - y_c = %s"%(c.name,nstr((b2[i+1]-b2[i])/o.L-Y(ff,c),3)))
    b0=lau(ff,c1.z,sqrt(a.r*c1.d/4),2); print("   (7.3) at c1: beta'_{v,0}/L_v + y_v = %s;  (7.2) at c1, child a: %s"%(nstr(b0/c1.L+Y(ff,c1),3),nstr((lau(ff,c1.z,a.r/100,2)-b0)/c1.L-Y(ff,a),3)))
# Lemma 5(b): F = F_b * A_o * (factors of the children); hole factors P_c differ from 1 by less than 1e-100 on the circles used and are left out
def A(w,e): return sqrt(1+(e/w)**2) if abs(w)>e else sqrt(1+(w/e)**2)*e/w
Fb=lambda z:1/(sqrt(1-1/(z-mpf('0.1')))*(z-mpf('0.1'))*(z-10)*sqrt(1-1/(z-10)))                       # cuts [.1,1.1], [10,11]
F=lambda z:Fb(z)*A(z,o.e)*A(z-c1.z,c1.e)*A(z-c2.z,c2.e)*A(z-c3.z,c3.e)*A(z-a.z,a.e)
q=mpf(10)**-150; m=lau(F,mpf(0),q,-1); b=lau(F,mpf(0),q,0)/m; xo=lau(f,mpf(0),q,0)
print('Lemma 5(b): m = %s, b = %s'%(nstr(m,8),nstr(b,8)))
for (R,Rn) in ((c1.r,c2.r),(c2.r,c3.r)):
    t=sqrt(R*Rn); be=lau(f,mpf(0),t,1); bp=lau(f,mpf(0),t,2); I=mpc(0); M=64
    for k in range(M):
        w=t*exp(2j*pi*(k+mpf('0.5'))/M); I+=F(w)*w/(f(w)-xo)
    I/=M; eta=Rn/R
    print("   t = %s: C(x_o) = %s, (m/beta)(b-beta'/beta) = %s, difference %s, bound eta/t = %s"%(nstr(t,2),nstr(I,8),nstr(m/be*(b-bp/be),8),nstr(abs(I-m/be*(b-bp/be)),2),nstr(eta/t,2)))
