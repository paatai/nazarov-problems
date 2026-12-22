# Curated by Paata Ivanisvili
# Exact (symbolic) check of the identity in Section 9 of blind_reconstruction_A3.md:
#   F - 10 N1' - 2 N2' + 7 N3' = |q3-5 rho q1-q0^2 conj(q1)|^2 + 24 rho^2|q1|^2+10 rho Re(conj(q0)^2 q1^2)+2 rho|q2|^2+2|q1|^4+3 Re(conj(q0 q2) q1^2)+5 rho^4,
# N1 = rho Re(conj(q1) q2), N2 = Re(conj(q0)^2 q1 q2), N3 = |q1|^2 Re(conj(q0) q1).  Then a numerical test of the Lemma.
import sympy as sp, numpy as np
a=sp.symbols('a0:4',real=True); b=sp.symbols('b0:4',real=True)
q=[a[i]+sp.I*b[i] for i in range(4)]; c=[a[i]-sp.I*b[i] for i in range(4)]
Re=lambda z: sp.expand(sp.re(sp.expand(z))); ab=lambda z,zb: sp.expand(z*zb)
rho=ab(q[0],c[0]); D=lambda f: sp.expand(sum(sp.diff(f,a[i])*a[i+1]+sp.diff(f,b[i])*b[i+1] for i in range(3)))
Rq=Re(c[0]*q[1]); Iq=sp.expand(sp.im(sp.expand(c[0]*q[1])))
F=ab(q[3],c[3])+12*rho*ab(q[2],c[2])-5*ab(q[1],c[1])**2+6*Re(c[0]*c[2]*q[1]**2)+2*Re(c[0]**2*q[2]**2)+70*rho*Rq**2+30*rho*Iq**2+5*rho**4
N1=rho*Re(c[1]*q[2]); N2=Re(c[0]**2*q[1]*q[2]); N3=ab(q[1],c[1])*Re(c[0]*q[1])
Z=q[3]-5*rho*q[1]-q[0]**2*c[1]; Zb=c[3]-5*rho*c[1]-c[0]**2*q[1]
RHS=sp.expand(Z*Zb)+24*rho**2*ab(q[1],c[1])+10*rho*Re(c[0]**2*q[1]**2)+2*rho*ab(q[2],c[2])+2*ab(q[1],c[1])**2+3*Re(c[0]*c[2]*q[1]**2)+5*rho**4
print('identity exact:',sp.expand(F-10*D(N1)-2*D(N2)+7*D(N3)-RHS)==0)
# numerical test: random band-limited functions on a long period
rng=np.random.default_rng(1); n=4096; L=40.; t=np.arange(n)*L/n; k=2*np.pi*np.fft.fftfreq(n,L/n); worst=9
for trial in range(400):
    m=rng.integers(1,12); f=np.zeros(n,complex); idx=rng.integers(-25,26,m); f[idx]+=(rng.normal(size=m)+1j*rng.normal(size=m)); amp=np.exp(rng.uniform(-2,2.5))
    d=[np.fft.ifft((1j*k)**j*f)*n*amp for j in range(4)]; r=abs(d[0])**2; z=np.conj(d[0])
    E=(abs(d[3])**2+12*r*abs(d[2])**2-5*abs(d[1])**4+6*(z*np.conj(d[2])*d[1]**2).real+2*(z**2*d[2]**2).real+70*r*((z*d[1]).real)**2+30*r*((z*d[1]).imag)**2+5*r**4).sum()
    worst=min(worst,E/(abs(d[3])**2+r**4).sum())
print('smallest quotient (energy)/(int |q3|^2+|q|^8) in 400 random periodic examples: %.4f (claimed >= 0.16, proved >= 0.28)'%worst)
