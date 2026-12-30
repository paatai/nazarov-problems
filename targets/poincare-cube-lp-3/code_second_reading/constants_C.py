# Curated by Paata Ivanisvili
# constants of Fix 6 (Proposition C) in interval arithmetic where needed; sign chain b -> n -> m for the monotonicity of k
from mpmath import iv, mp, mpf
import mpmath as m
iv.dps=30; mp.dps=30
Ph=lambda x: m.ncdf(x); g=lambda x: m.npdf(x); c=2*m.sqrt(2/m.pi)
x1=m.findroot(lambda x: Ph(x)-mpf(3)/4,0.67); kap=c*mpf(3)/16/g(x1); print("x_1 =",m.nstr(x1,10)," kappa = k(x_1) =",m.nstr(kap,10))
I2=m.sqrt(2/m.pi)*2*(kap**2*(2-x1)+c**2/2); true=m.sqrt(2/m.pi)*2*m.quad(lambda x:(c*Ph(x)*(1-Ph(x))/g(x))**2,[x1,2,5,20])+m.sqrt(2/m.pi)*2*c**2/20
print("bound of (2/pi)^(1/2) int_{|x|>x_1} k^2 dx:",m.nstr(I2,8)," (numerical value about",m.nstr(true,6),")")
l=-m.log(kap); q0=1/l; print("max of q kappa^(q-3):",m.nstr(q0*kap**(q0-3),8),"at q =",m.nstr(q0,6),"; times bound:",m.nstr(I2*q0*kap**(q0-3),8))
print("max of 4q(3/4)^q:",m.nstr(4/m.log(mpf(4)/3)/m.e,6),"; log 53 + (1/2)log(pi/2) =",m.nstr(m.log(53)+m.log(m.pi/2)/2,8))
b=lambda x:1-2*Ph(x)+4*x*g(x); n=lambda x:Ph(x)*(1-Ph(x))-2*g(x)**2; mm=lambda x:x*Ph(x)*(1-Ph(x))+g(x)*(1-2*Ph(x))
xs=[mpf(j)/100 for j in range(1,801)]
sc=lambda f:[(m.nstr(xs[i],4),'+' if f(xs[i])>0 else '-') for i in range(len(xs)) if i==0 or (f(xs[i])>0)!=(f(xs[i-1])>0)]
print("signs: b",sc(b)," n",sc(n)," m",sc(mm)); x=mpf('0.83')
print("derivative identities:",m.nstr(m.diff(mm,x)-n(x),3),m.nstr(m.diff(n,x)-g(x)*b(x),3),m.nstr(m.diff(b,x)-(2-4*x*x)*g(x),3),m.nstr(m.diff(lambda t:m.log(Ph(t)*(1-Ph(t))/g(t)),x)-mm(x)/(Ph(x)*(1-Ph(x))),3))
# direct check of D = int phi' T psi dgamma for a random nondecreasing phi, p=1.2
p=mpf('1.2'); phi=lambda x: m.atan(3*(x-mpf('.4')))+x/5; dphi=lambda x:3/(1+9*(x-mpf('.4'))**2)+mpf(1)/5
mean=m.quad(lambda x:phi(x)*g(x),[-12,-1,0,1,12]); z=m.findroot(lambda x:phi(x)-mean,.3); psi=lambda x: m.sign(phi(x)-mean)*abs(phi(x)-mean)**(p-1); pb=m.quad(lambda x:psi(x)*g(x),[-12,-1,z,1,12])
D=m.quad(lambda x:abs(phi(x)-mean)**p*g(x),[-12,-1,z,1,12]); K=lambda x:m.quad(lambda t:(psi(t)-pb)*g(t),[x,z,2,12] if x<z else [x,max(x+1,mpf(2)),12]); mp.dps=15
print("D =",m.nstr(D,10),"; int phi' K dx =",m.nstr(m.quad(lambda x:dphi(x)*K(x),[-8,-1,z,1,8]),10))
