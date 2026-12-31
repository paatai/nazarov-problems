# Curated by Paata Ivanisvili
# N053, hostile audit 1: check of the two permutation formulas used for Theorem F, of k(w)=1/(w-j conj w) divided differences, and of the law (0.1) for a line (jump form).
import numpy as np
rng=np.random.default_rng(1); K=lambda z:np.conj(z)/z**2; e1=e2=e3=0; mn=9
for _ in range(20000):
    x=rng.normal(size=3)+1j*rng.normal(size=3); s=lambda k:sum(2*(k(x[i]-x[(i+1)%3])*np.conj(k(x[i]-x[(i+2)%3]))).real for i in range(3))
    a=[abs(x[1]-x[2]),abs(x[2]-x[0]),abs(x[0]-x[1])]; ar=abs(((x[1]-x[0])*np.conj(x[2]-x[0])).imag)/2; c2=(4*ar/np.prod(a))**2; co=[(a[(i+1)%3]**2+a[(i+2)%3]**2-a[i]**2)/(2*a[(i+1)%3]*a[(i+2)%3]) for i in range(3)]
    p=s(K); e1=max(e1,abs(s(lambda z:1/z)-c2)/(1e-300+sum(1/v**2 for v in a))); e2=max(e2,abs(p+c2*(1+8*np.prod(co)))/sum(1/v**2 for v in a))
    if min(co)<=np.cos(3*np.pi/4): mn=min(mn,p/c2)
print("Melnikov formula, error %.1e;  p=-c^2(1+8cos cos cos), error %.1e;  min p/c^2 over triples with an angle >=3pi/4: %.3f (claim >=3)"%(e1,e2,mn))
for al,D,t in [(0.3,0.7,0.4+0.2j),(2.0,1.3,-0.3+0.5j)]:      # line of direction e^{i al}: C=-+i pi D e^{-i al}, u=-+i pi D e^{-3i al} on the left/right side; closedness of t(u-g)e^{tC}dz-e^{tC}d conj z across the line
    s=np.pi*D*np.exp(-1j*al)*t; tg=np.exp(-2j*al)*(s*np.cos(s)/np.sin(s)-1); C=[-1j*np.pi*D*np.exp(-1j*al),1j*np.pi*D*np.exp(-1j*al)]; u=[-1j*np.pi*D*np.exp(-3j*al),1j*np.pi*D*np.exp(-3j*al)]
    J=[(t*u[i]-tg)*np.exp(t*C[i])*np.exp(1j*al)-np.exp(t*C[i])*np.exp(-1j*al) for i in range(2)]; print("line: jump of the closed form along the line %.1e"%abs(J[0]-J[1]))
