# Curated by Paata Ivanisvili
# Numerical illustration for Lemma 1 and Lemma 2 (i) of constructor_A.md (not part of the proof).
import numpy as np
n = 384; h = 2*np.pi/n; x = np.arange(n)*h; X, Yy = np.meshgrid(x, x, indexing='ij')
k = np.fft.fftfreq(n, 1/n); KX, KY = np.meshgrid(k, k, indexing='ij'); K = np.sqrt(KX**2 + KY**2)
F = np.fft.fft2; iF = lambda a: np.fft.ifft2(a).real
Kinv = np.where(K > 0, 1/np.where(K > 0, K, 1), 0)
e = np.sin(X)*np.sin(Yy); I = lambda f: f.sum()*h*h
for s in (0.05, 0.02, 0.01):
    f = lambda r: np.maximum(np.abs(r) - s, 0)*np.sign(r); g = lambda r: r - f(r)
    phi = 0*e
    for it in range(200):
        psi = e + phi; mu = 1/(1 - I(g(psi)*e)/np.pi**2)
        gh = g(psi); gp = gh - I(gh*e)/np.pi**2*e
        den = K - np.sqrt(2)*mu; den[np.abs(den) < .3] = np.inf
        new = -np.sqrt(2)*mu*iF(F(gp)/den); err = np.abs(new - phi).max(); phi = new
        if err < 1e-13: break
    psi = e + phi; Fs = np.sqrt(2)*mu*f(psi)
    res = np.abs(iF(K*F(psi)) - Fs).max()
    pxy = iF(-KX*KY*F(psi))
    thb = -Fs; psib = -psi
    # identity A(theta)-A(theta_b) = G(theta)+Q(w) for a random w
    rng = np.random.default_rng(0); w = iF(F(rng.normal(size=e.shape))*np.exp(-K**2/200))
    A = lambda th: I(s*np.abs(th) + th**2/(2*np.sqrt(2)*mu)) - .5*I(th*iF(Kinv*F(th)))
    th = thb + w; lhs = A(th) - A(thb)
    rhs = I(s*np.abs(th) - g(psib)*th) + .5*(I(w*w)/(np.sqrt(2)*mu) - I(w*iF(Kinv*F(w))))
    print(f"s={s}: mu={mu:.5f}, residual={res:.1e}, |phi|_inf={np.abs(phi).max():.4f}, strain at O={pxy[0,0]:.4f}, at O'={-pxy[0,n//2]:.4f}, "
          f"min of -V0/sin on the axis={np.min(iF(1j*KX*F(psi))[0,1:n//2]/np.sin(x[1:n//2])):.4f}, identity error={abs(lhs-rhs):.1e}")
