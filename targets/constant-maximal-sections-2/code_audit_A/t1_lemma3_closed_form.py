# Curated by Paata Ivanisvili
# Test of Lemma 3 (size N^{3-d/2} M^2, negligible square of the mean) on phi(z)=sinh(mu z_1), all d.
# By hand: (a_t w)_1 = cosh t w_1 + i sinh t w_d, so F_{phi,a_t}(x) = i mu sinh t cosh(mu cosh t x_1).
# Prediction of Step 5 with G(sigma)=exp(-coth t |sigma|^2/2): V/(N^{3-d/2}M^2) -> -2 (pi tanh t)^{(d-2)/2}.
import mpmath as mp
mp.mp.dps = 30
def sphere(k):                       # area of the unit sphere S^k in R^{k+1}
    return 2*mp.pi**(mp.mpf(k+1)/2)/mp.gamma(mp.mpf(k+1)/2)
def integ(fun, d, width):            # int over S^{d-2} of fun(x_1), fun even in x_1
    # x_1=cos(th), measure |S^{d-3}| sin^{d-3}(th) dth, th in (0,pi/2), doubled
    pts=[0]+[mp.mpf(j)*width for j in (1,2,4,8,16)]
    pts=[p for p in pts if p<mp.pi/2]+[mp.pi/2]
    return 2*sphere(d-3)*mp.quad(lambda th: fun(mp.cos(th))*mp.sin(th)**(d-3), pts)
print(" d    t      mu         N      V/(N^(3-d/2)M^2)   predicted   |mean part|/|V|")
for d in (3,4,5,6,7,8,10):
    for t,mu in ((0.3,3000),(1.0,3000),(3.0,1000)):
        t=mp.mpf(t); mu=mp.mpf(mu)
        A=mu*mp.cosh(t); N=mu*mp.sinh(t)/mp.tanh(A)     # N = d/dt log sinh(mu cosh t)
        # divide F by M=sinh(A)
        F=lambda y: mu*mp.sinh(t)*(mp.e**(A*(y-1))+mp.e**(-A*(y+1)))/(1-mp.e**(-2*A))
        w=1/mp.sqrt(A)
        I2=integ(lambda y:F(y)**2,d,w); I1=integ(F,d,w)
        S=sphere(d-2)
        V=-(I2-I1**2/S)
        print("%2d  %.1f  %6d  %10.1f   %12.6f     %10.6f     %.2e"%(d,t,mu,N,V/N**(3-mp.mpf(d)/2),-2*(mp.pi*mp.tanh(t))**(mp.mpf(d-2)/2),(I1**2/S)/I2))
