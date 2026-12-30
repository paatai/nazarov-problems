# Curated by Paata Ivanisvili
# Section 5.5 on a real solution with four levels: F^2 = (z-z1)(z-z2)/prod_6(z-p_k), cuts on four intervals of R, F ~ 1/z^2, so nu is real, nu(C) = 0.
import numpy as np
from scipy.integrate import quad, solve_ivp
I=[(-5.,-4.),(-2.5,-1.5),(1.,2.),(4.,5.)]            # ends: p1,p2 | z1,p3 | p4,z2 | p5,p6
zer=[-2.5,2.0]; pol=[-5.,-4.,-1.5,1.,4.,5.]
def F(z):
    z=complex(z); r=1
    # product of sqrt((z-a)/(z-b)) type factors with cuts on the intervals, each ~ 1 at oo, times 1/z^2-type factors
    def s(a,b): return (z-(a+b)/2)*np.sqrt(1-((b-a)/2)**2/(z-(a+b)/2)**2)      # sqrt((z-a)(z-b)), cut [a,b]
    return ((z-zer[0])/s(-2.5,-1.5))*((z-zer[1])/s(1.,2.))/(s(-5.,-4.)*s(4.,5.))
def g(x): return (1j/np.pi*F(x+1e-12j)).real           # dnu = (i/pi)F^+ dz
print('nu real: max |Im((i/pi)F^+)| on the cuts:',max(abs((1j/np.pi*F(x+1e-12j)).imag)/abs(F(x+1e-12j)) for a,b in I for x in np.linspace(a,b,9)[1:-1]))
def integ(h,a,b): # x = mid + half*sin
    m,l=(a+b)/2,(b-a)/2; return quad(lambda t:h(m+l*np.sin(t))*l*np.cos(t),-np.pi/2,np.pi/2,limit=400)[0]
mass=[integ(g,a,b) for a,b in I]; print('masses:',np.round(mass,6),' sum %.1e'%sum(mass))
def U(z): return sum(integ(lambda x:g(x)*np.log(abs(z-x)),a,b) for a,b in I)
lev=[]
for a,b in I:
    u=[U(complex(a+t*(b-a),1e-9)) for t in (.23,.5,.81)]; lev.append(np.mean(u)); print('  U on [%g,%g]: %.6f, variation %.1e'%(a,b,np.mean(u),np.ptp(u)))
print('lines of phi from the positive charges (upper side; the lower side is the mirror image): start -> end, length L, H_+ - H_-')
for k,(a,b) in enumerate(I):
    if mass[k]<=0: continue
    for t in (.05,.3,.6,.95):
        z0=complex(a+t*(b-a),1e-6)
        ev=lambda s,y:y[1]-5e-7; ev.terminal=True; ev.direction=-1
        sol=solve_ivp(lambda s,y:[(1/F(complex(*y))).real,(1/F(complex(*y))).imag],(0,50),[z0.real,z0.imag],events=ev,rtol=1e-10,atol=1e-12)
        x=sol.y[0,-1]; j=[i for i,(c,d) in enumerate(I) if c-1e-3<=x<=d+1e-3]; j=j[0] if j else None
        print('   x=%.3f -> %.3f (interval %s, sign %s)  L=%.5f  level difference %.5f'%(z0.real,x,j,'-' if j is not None and mass[j]<0 else '+',sol.t[-1],(lev[j]-lev[k]) if j is not None else np.nan))
