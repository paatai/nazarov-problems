# Curated by Paata Ivanisvili
# Audit of constructor_C1 (N054), Sections 3-6 and 8.5 with TOY parameters: two roots z1, z2, one child c of root 1, finitely many rings around its hole.
# (1) F = Cc nu with (4.1)?  (2) size of |nu| and Re nu on the ring cuts, (4.2), (4.4).  (3) 8.5(2): the cancellation by symmetry.
# (4) Lemma 5(a) + Prop. 4(b): the balance at x_v = f(z1), summed directly over the image measure.
import numpy as np
pi=np.pi; z1,z2=-.1,9.9; e1=e2=.03; ang=2*pi*(np.arange(64)+.5)/64
def child(r_,rho_,K,ec_):
    global r,rho,h,zc,ec
    r,rho,ec=r_,rho_,ec_; h=z1+r; zc=h+K*rho
def sq(z,a,b): return (z-(a+b)/2)*np.sqrt(1-((b-a)/2)**2/(z-(a+b)/2)**2+0j)      # sqrt((z-a)(z-b)), cut [a,b]
Fb=lambda z:1/(sq(z,0,1)*sq(z,10,11))
def A(w,e):                                               # cut = left half circle |w|=e, A(oo)=1
    w=w/e
    with np.errstate(all='ignore'): return np.where(abs(w)<1,np.sqrt(1+w**2+0j)/w,np.sqrt(1+1/w**2+0j))
S1=lambda z:sq(z,h-rho,h+rho)
def ks(Kmax,E):                                           # radii s_k and even n(k) as in 3.2
    L=[]
    for k in range(1,Kmax+1):
        s=1+E*2.0**-k; sm=1+.75*E*2.0**-(k-1); sk=1+.75*E*2.0**-k; n=2
        while not (4**(1/n)*s<sm and (sm/s)**n>4 and 3/((sm/s)**n-4)<=E*4.0**-k and .75*(sk/s)**n/(4-(sk/s)**n)<=E*4.0**-k): n+=2
        L.append((k,s,n))
    return L
def P(zt,L):
    p=np.ones_like(zt)
    for k,s,n in L:
        with np.errstate(all='ignore'): X=(zt/s)**n; q=np.where(abs(X)<1e200,(X+1)/(X+4),1)
        p=p*np.sqrt(q+0j)
    return p
def F(z,L,zt=None):
    z=np.asarray(z,dtype=complex); zt=((z-h)+S1(z))/rho if zt is None else zt
    return Fb(z)*A(z-z1,e1)*A(z-z2,e2)*A(z-zc,ec)*P(zt,L)
def measure(L):                                           # nodes and weights (i/pi) F_+ dz (boundary values from the left), residues
    zs=[];ws=[]; th=(np.arange(200)+.5)*pi/200
    for a,b in ((0,1),(10,11)):
        x=(a+b)/2+(b-a)/2*np.cos(th); zs.append(x); ws.append(1j/pi*F(x+1e-13j,L)*(b-a)/2*np.sin(th)*pi/200)
    for z0,e in ((z1,e1),(z2,e2),(zc,ec)):
        w=e*np.exp(1j*(pi/2+pi*(1-np.cos(th))/2)); zs.append(z0+w); ws.append(1j/pi*F(z0+w*(1-1e-11),L)*1j*w*(pi/2)*np.sin(th)*pi/200)
    ring=[]
    for k,s,n in L:
        tt=(np.arange(60)+.5)*pi/60; X=2.5-1.5*np.cos(tt); sg=s*X**(1/n); dsg=sg/(n*X)*1.5*np.sin(tt)*pi/60
        S=sg[None,:]*np.exp(1j*((2*np.arange(n)+1)*pi/n)[:,None]); Zp=h+rho/2*(S+1/S)
        w=(1j/pi*F(Zp,L,S*np.exp(1e-11j))*rho/2*(1-1/S**2)*S/sg*dsg).ravel(); zs.append(Zp.ravel()); ws.append(w); ring.append(w)
    res=[(F(z0+q*np.exp(1j*ang),L)*q*np.exp(1j*ang)).mean() for z0,q in ((z1,r/50),(z2,1e-3),(zc,ec/50))]
    return np.concatenate(zs),np.concatenate(ws),ring,res
child(.004,3e-4,5.,2e-4)
print('(1), (2)')
for E,Kmax in ((.2,2),(.2,4),(.2,6),(.1,4),(.05,4)):
    L=ks(Kmax,E); zs,ws,ring,res=measure(L)
    Cnu=lambda z:(ws/(z-zs)).sum()+sum(m/(z-x) for m,x in zip(res,(z1,z2,zc)))
    T=[.5+.7j,z1+.01+.02j,z1-.01j,h+3.3*rho*np.exp(.7j),h+1.9*rho*np.exp(2.1j),zc+3e-4j]; FT=F(np.array(T),L); W=np.concatenate(ring)
    print('  e_c=%.2f, n(k)=%s: max|Cc nu-F|/|F| = %.0e; |nu|(ring k) = %s; |Re nu|/|nu| on ring cuts %.1e'%(E,[n for _,_,n in L],max(abs(Cnu(t)/f-1) for t,f in zip(T,FT)),' '.join('%.2e'%abs(w).sum() for w in ring),abs(W.real).sum()/abs(W).sum()))
print('(3) D(r) = int_{z in N_c, |f(z)-x_v| <= r} dnu/(f-x_v): sup_r|D|; without cancellation |nu|(N_c)/r_c; bound of the text (C=1) w_v(rho^2/r^3)(2e_c+y)')
for E in (.1,.05):
    L=ks(5,E); zs,ws,ring,res=measure(L); n0=len(zs)-sum(len(w) for w in ring); z=zs[n0:]; w=ws[n0:]
    for y in (1.,.1,0.):
        fy=lambda z:z+y*(S1(z)-(z-h))/2
        g=1/(fy(z)-fy(np.array([z1+0j]))[0]); o=np.argsort(1/abs(g)); key=np.round(1/abs(g[o]),13); cs=np.cumsum((g*w)[o]); last=np.append(np.diff(key)>0,True)
        print('  e_c=%.2f, y=%.1f: %.2e; %.2e; %.2e'%(E,y,abs(cs[last]).max(),abs(w).sum()/r,abs(res[0])*rho**2/r**3*(2*E+y)))
print('(4) s = sum over nu_f of m/(x_v-x); formula (m_v/f\')(b_v-f\'\'/(2f\')); f = G o f_y, G(w)=w/(1-pw)')
child(1e-4,4.84e-6,5.,3e-6)
for Kmax in (2,4,6):
    L=ks(Kmax,.1); zs,ws,ring,res=measure(L); b1=(F(z1+r/50*np.exp(1j*ang),L)).mean()/res[0]
    Sv=S1(np.array([z1+0j]))[0]; gp=((z1-h)/Sv-1)/2; g2=-rho**2/(4*Sv**3); y0=(b1/(g2-b1*gp)).real
    def bal(y,p):
        fy=lambda z:(lambda q:q/(1-p*q))(z+y*(S1(np.asarray(z,dtype=complex))-(z-h))/2)
        x=fy(np.array([z1+0j]))[0]; tot=(ws/(x-fy(zs))).sum()+res[1]/(x-fy(np.array([z2+0j]))[0])+res[2]/(x-fy(np.array([zc+0j]))[0])
        q=z1+y*(Sv-(z1-h))/2; G1=1/(1-p*q)**2; G2=p/(1-p*q)**3; d1=G1*(1+y*gp); d2=G1*y*g2+G2*(1+y*gp)**2
        return tot,res[0]/d1*(b1-d2/d1)
    out=[]
    for y,p in ((0.,0.),(.5,0.),(.5,.4+.3j),(y0,0.)):
        s,t=bal(y,p); out.append('y=%.3f,p=%s: s=%s, formula %s'%(y,p,np.round(s,6),np.round(t,6)))
    print('  %d rings: '%Kmax+' | '.join(out))
