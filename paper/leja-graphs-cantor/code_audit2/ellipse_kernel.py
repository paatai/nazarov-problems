# Curated by Paata Ivanisvili
# Lemma 5.5(f) on a curve with non-constant curvature: the ellipse z = a cos t + i b sin t. Exterior map: Joukowski (boundary function t).
# Interior Riemann map: phi = z exp(-f), Re f = log|z| on the curve, f = Cauchy integral of a real density (spectral accuracy).
# P(z,w) = [h'(t)h'(t')/(4 sin^2((h(t)-h(t'))/2)) + 1/(4 sin^2((t-t')/2))]/(pi |z'(t)||z'(t')|). Claim: P - 2/(pi|z-w|^2) = O(1); equal limits
# from both sides mean that there is no term c/(s-t) in arc length.
import numpy as np
a,b=1.0,0.45; N=2000; t=2*np.pi*np.arange(N)/N; z=a*np.cos(t)+1j*b*np.sin(t); dz=-a*np.sin(t)+1j*b*np.cos(t); sp=np.abs(dz); d2=-z
D=z[None,:]-z[:,None]+np.eye(N); C=dz[None,:]/D/(1j*N); np.fill_diagonal(C,d2/(2*dz)/(1j*N)); K=C.real
assert abs((K @ np.ones(N))-0.5).max()<1e-10
u=np.log(np.abs(z)); rho=np.linalg.solve(0.5*np.eye(N)+K,u); k=np.fft.fftfreq(N,1/N); der=lambda g: np.fft.ifft(1j*k*np.fft.fft(g))
C0=dz[None,:]/D/(1j*N); np.fill_diagonal(C0,0); f=rho+C0 @ rho-rho*C0.sum(1)+der(rho).real/(1j*N); f0=(rho*dz/z).sum()/(1j*N)
phi=z*np.exp(-(f-1j*f0.imag)); print('error of Re f: %.1e, | |phi|-1 |: %.1e'%(abs(f.real-u).max(),abs(np.abs(phi)-1).max()))
ph=np.unwrap(np.angle(phi)); hp=1+der(ph-t).real; assert hp.min()>0
ker=lambda i,j:(hp[i]*hp[j]/(4*np.sin((ph[i]-ph[j])/2)**2)+1/(4*np.sin((t[i]-t[j])/2)**2))/(np.pi*sp[i]*sp[j])
for i in (0,160,320,500):
    row=[]
    for m in (160,80,40,20,10,5): p,q=(i+m)%N,(i-m)%N; row.append((ker(i,p)-2/np.pi/abs(z[i]-z[p])**2,ker(i,q)-2/np.pi/abs(z[i]-z[q])**2))
    print('t=%.2f, curvature %.2f: P-2/(pi|z-w|^2) on the two sides, |z-w| halved each time:'%(t[i],abs((dz[i].conjugate()*d2[i]).imag)/sp[i]**3),' '.join('(%.3f,%.3f)'%x for x in row))
