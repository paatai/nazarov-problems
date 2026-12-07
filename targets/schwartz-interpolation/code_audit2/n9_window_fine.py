"""N9: N3(ii) on a fine tau-grid. The adversarial pair (gap product 0.2, but 0.49 on |x| in [3,5]); p=q=2, (k0,m)=(1/2,2).
Crossover <R>^6 = tau^{-2}, so R(tau) runs from about 7 to 1.5 on tau in [10^-2.6, 10^-0.8], crossing the bad window.
A dip localized at R(tau) in [3,5] that falls below both single-level constants would be the signature of a
tau-dependent K-closedness constant; N3 sampled only two radii inside the window.
"""
import numpy as np
from n3_profiles import profile, adversarial_seq
from common import gen_eig_extremes

taus = np.logspace(-2.6, -0.8, 19)
adv = adversarial_seq(20)
for N in [200, 260]:
    ct, cm = profile(N, 1.0, adv, adv, 2, 2, 0.5, 2.0, np.concatenate([taus, [10.0]]))
    Rs = np.sqrt(np.maximum(taus ** (-2.0 / 3.0) - 1, 0))
    print(f"N={N}: c_m(even,odd)=({cm[0]:.3f},{cm[1]:.3f}) c_k0(even,odd)~({ct[-1,0]:.3f},{ct[-1,1]:.3f})")
    print("   R    :", " ".join(f"{r:5.2f}" for r in Rs))
    print("   even :", " ".join(f"{v:5.3f}" for v in ct[:-1, 0]))
    print("   odd  :", " ".join(f"{v:5.3f}" for v in ct[:-1, 1]), flush=True)
