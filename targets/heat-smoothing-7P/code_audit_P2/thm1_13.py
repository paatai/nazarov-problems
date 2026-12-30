# Curated by Paata Ivanisvili
# identity (1.3) with finer grids, analytic derivative, several Phi
import numpy as np, sys
sys.argv=['x']; src=open('/tmp/work3/num/thm1.py').read().split('def run(')[0]; exec(src)
def dRz(P,z,w):
    a,m,v,p=P; s=0
    for ak,mk_,vk,pk in zip(a,m,v,p):
        A=1/(4*vk); B=mk_/(2*vk)+1j*pk; C=-mk_**2/(4*vk); D=1+4*A*z; s=s+ak*np.exp((-A*w**2+B*w+B**2*z)/D+C)/np.sqrt(D)*(-2*A*w+B)/D
    return s
def grid(s,N,Ly,Le): y=np.linspace(-Ly,Ly,N); e=np.linspace(-Le,Le,N); return np.meshgrid(y,e,indexing="ij"),(y[1]-y[0])*(e[1]-e[0])
rng=np.random.default_rng(12)
for trial in range(3):
    P=mk(3); a,m,v,p=P; v=np.clip(v,.5,2.); P=(a/3,m,v,p); z=.7+.3j
    for name,Phi,g in (("Phi_eps",lambda U,ep=.3:(U+ep)*np.log(U+ep)-ep*np.log(ep),lambda U,ep=.3:2*ep**2/(U+ep)**3),("U^2",lambda U:U**2,lambda U:4+0*U),("U^3",lambda U:U**3,lambda U:36*U)):
        for N,Ly,Le in ((1201,30,18),(2401,40,24)):
            (Y,H),da=grid(z.real,N,Ly,Le)
            F=lambda z:(Phi(abs(Rz(P,z,Y+1j*H))**2)*np.exp(-H**2/(2*z.real))/np.sqrt(2*np.pi*z.real)).sum()*da
            h=1e-2; lap=(sum(-F(z+2*h*d)+16*F(z+h*d) for d in (1,-1,1j,-1j))-60*F(z))/(12*h*h)/4
            W=Y+1j*H; rhs=(abs(dRz(P,z,W))**4*g(abs(Rz(P,z,W))**2)*np.exp(-H**2/(2*z.real))/np.sqrt(2*np.pi*z.real)).sum()*da
            print(trial,name,N,"left",lap,"right",rhs)
