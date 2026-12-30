# Curated by Paata Ivanisvili
# N121 audit DO3: constants of Section 5, the simplification without the logarithm, and the sign needed in Lemma 16 (b) for other dimensions
import math
from mpmath import mp, mpf, quad, findroot, sqrt
mp.dps = 25; c4 = mpf('0.68964163521226')
# (1) window of the printed proof: smallest possible constants (C_1 = 1)
C1 = 1; K1 = 20*(1+C1)+100; C2 = 3*K1+C1*(3*K1+2)+1; C3 = 5*math.sqrt(C2)
print('C1=1: K1=%d C2=%d C3=%.1f; needs log(1/(8 C3 b)) > 2 C2 C3/8e-6 = %.2e' % (K1, C2, C3, 2*C2*C3/8e-6))
L = 6*C3; b0 = (51.2*L**5)**-.5; print('without the logarithm: L = 6 C3 = %.0f, b <= %.1e; check 4.667e-4 L^3/(C2 C3) = %.3f > 2; 2Lb0 = %.1e <= 1/4' % (L, b0, 4.6667e-4*L**3/(C2*C3), 2*L*b0))
# (2) small slices: f <= 1/50 => E <= -1/4  (|m|, |mu|, |v_e|, sigma <= 1/200, M >= c_4-1/200)
eta = (6*mpf(1)/50/(1-mpf(1)/200))**(mpf(1)/3); print('f<=1/50: eta <= %s, E <= 3/200+0.8 eta-(c_4-1/200) = %s' % (mp.nstr(eta, 6), mp.nstr(mpf(3)/200+mpf('.8')*eta-c4+mpf(1)/200, 6)))
# (3) Case 1: E <= -c |m|^2 with K_1 >= 140: coefficients
print('Case 1: psi<=1/20, mu<0: %.3f |m|^2; mu>=0: (-3/10+(1+C1)/(.9K1)+(1+C1)/(.9K1)^2) = %.4f sin^2 psi' % (1.21/1.2+2-.09*K1, -.3+(1+C1)/(.9*K1)+(1+C1)/(.9*K1)**2))
# (4) dimension d: slope of sup[S,(0,1)]_mu at mu=0-: >= (1-c_d) - K_d/2, K_d = 2 int_0^{c_d}(1-r)(c_d-r) r^(d-2) dr / m_d, m_d = int over the extremal figure of r^(d-2)
def cd(d):
    f = lambda g: quad(lambda t: (t-g)*t**(d-2)*sqrt(1-t*t), [(d+1)*g/d, 1])-((d+1)*g/d)**d/((d-1)*d*(d+1))
    lo, hi = mpf(d-1)/(d+1)*mpf('.9'), mpf(d)/(d+1)-mpf(10)**-12
    for _ in range(60):
        m = (lo+hi)/2
        if f(m) > 0: lo = m
        else: hi = m
    return lo
for d in (3, 4, 5, 6, 8, 10, 20, 50, 100):
    c = cd(d); h = (d+1)*c/d; q = 1-sqrt(1-h*h); m = 2*(h**(d-1)/(d-1)-q*h**(d-1)/d)+2*quad(lambda y: y**(d-2)*sqrt(1-y*y), [h, 1])
    K = 2*(c**(d+1)*(mpf(1)/(d-1)-mpf(1)/d)-c**(d+1)*(mpf(1)/d-mpf(1)/(d+1))*c if False else quad(lambda r: (1-r)*(c-r)*r**(d-2), [0, c]))/m
    print('d=%d c_d=%s (1-c_d)-K_d/2 = %s ; eps_d = %s' % (d, mp.nstr(c, 7), mp.nstr(1-c-K/2, 5), mp.nstr(d*(1-h), 5)), end=' | ')
print()
