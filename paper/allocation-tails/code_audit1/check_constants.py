# Curated by Paata Ivanisvili
# Paper audit 1. Small numerical facts used in the text.
import numpy as np
from scipy.stats import norm
p5 = lambda x: np.exp(-x*x/10)/np.sqrt(10*np.pi)
x = np.linspace(-2, 2, 4001)
print("Sec. 4.7 Step 2: min over [-2,2] of phi5'(x-2)-phi5'(x+2) = %.5f (>= 0.028)" % ((2-x)/5*p5(x-2)+(2+x)/5*p5(x+2)).min())
print("(4.5): 1-e^{-4/5} = %.4f (>= .55), m_0(1) = %.4f (>= .68)" % (1-np.exp(-.8), 2*norm.cdf(1)-1))
mu = 1.; H = {-1: 0., -2: 0.}; L = {}; lo = 9; hi = 0
for j in range(400): L[j] = H[j-2]+mu*2**(.3*j); H[j] = H[j-2]+L[j]; lo = min(lo, L[j]/2**(j/2)); hi = max(hi, H[j]/2**(j/2))
print("(5.5): inf L_j/(mu 2^{j/2}) = %.3f (>= .4), sup H_j/(mu 2^{j/2}) = %.3f (<= 5)" % (lo, hi))
for G in (10., 100.):
    m = 1e8*G**2; g = lambda j: G*2**(j/10); H = {-1: 0., -2: 0.}; D = 0; w1 = w2 = np.inf
    for j in range(300):
        L = H[j-2]+m*2**(.3*j); H[j] = H[j-2]+L; l = L-g(j); D += g(j)*l+3*g(j)**2; w1 = min(w1, 1e-4*(m*2**(.3*j))**2/(D+100*g(j+1)**2+j+1)); w2 = min(w2, l/g(j)/(100*g(j+1)**2+j))
    print("(5.6) for G = %g, mu = 1e8 G^2: min ratios right/left side %.3g, %.3g (>= 1), j < 300" % (G, w1, w2))
r = np.linspace(1e-6, np.sqrt(2), 200001); print("Lemma 2.3: sup r^2/(1-(1-r^2)^2 e^{-r^2}) on (0,sqrt 2] = %.3f (finite)" % (r*r/(1-(1-r*r)**2*np.exp(-r*r))).max())
b = np.linspace(1e-6, np.pi/2, 10001); print("Lemma 5.10: max b cot b on (0,pi/2) = %.6f (< 1)" % (b/np.tan(b)).max())
print("Lemma 6.2: log(3/2)/log 24 = %.5f (> 1/8);  Step 2: 1/200+9/400 = %.5f <= 1/36 = %.5f;  1/36-.99/8 = %.5f <= -1/12" % (np.log(1.5)/np.log(24), 1/200+9/400, 1/36, 1/36-.99/8))
