# Curated by Paata Ivanisvili
# Illustration, NOT used in the proof.  Section 0.4: the order of choices is not circular.  All generic constants are set to the same C
# (also C_0, B_0, Lambda_w); s = 1/4, s' = 2/5.  Computed in logarithms; the two inequalities for the stops in Section 8 are tested.
import numpy as np
s, sp = 0.25, 0.4
for C in (1.0, 2.0, 5.0, 20.0):
    r0 = 8*C
    r1 = max(C*r0, r0*(8*C)**(1/(sp-s)), (8*C)**(2/(1-s/sp)), 2**(1/(1-s)))
    n0 = 1
    while True:
        C9 = 8*C*((n0+1)**3+r1); r2 = (8*C9)**(1/s)
        top = (4*(1-s)*C9)**(1/s)                                # 1+rho where the supremum v is attained
        v = C9*top**(1-s)-(top-1)/4
        lK = np.log(8*C*v*C*r1); lA = np.log(8*C*r1)+2*(lK+np.log(C))
        if 3*np.log(C)+lA+2*np.log(n0+1)-n0*np.log(2) <= np.log(0.25): break
        n0 += 1
    rho = np.exp(np.linspace(0, np.log(r2)+20, 200001))-1
    ok1 = np.all(2*C9*rho[rho >= r2]**(-s) <= 0.25*(1+1e-12))    # exit
    ok2 = np.all(C9*(1+rho)**(1-s) <= (v+rho/4)*(1+1e-12))       # window
    print('C = %4.0f: log r_0 %.1f  log r_1 %.1f  n_0 %d  log C_9 %.1f  log r_2 %.1f  log v %.1f  log K %.1f  log A %.1f   exits %s  windows %s'
          % (C, np.log(r0), np.log(r1), n0, np.log(C9), np.log(r2), np.log(v), lK, lA, ok1, ok2))
