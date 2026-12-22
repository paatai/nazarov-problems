# Curated by Paata Ivanisvili
# Audit B: the recursion of Lemma 8, all j, in logarithms, with my own explicit powers (audit_hostile_B.md, Section 2):
#   e' <= C (zeta Delta^-4 + Delta^-6 (kappa zeta)^-4 e) e,  allowed if zeta <= c Delta and e <= c (kappa zeta)^3 Delta^3.
# Large constants C=1/c are inserted on purpose.  The table shows the worst value over all j of the three quantities that must be <= 1
#   A_j = zeta_j/(c Delta_j),  B_j = e_j/(c (kappa zeta_j)^3 Delta_j^3),  D_j = C(zeta_j Delta_j^-4 + Delta_j^-6 (kappa zeta_j)^-4 e_j)/(delta e^{-2 kappa j}),
# and the same for the coarser form of the audited text with Lambda_j^p, p=7, N0=8p+10=66.  Also: e_j Lambda_j^q -> 0 for q=100.
import numpy as np
for C in (1e3, 1e6):
    for d in (1e-11, 1e-13, 1e-16, 1e-20):
        k = 2*np.arcsinh(d); lC = np.log(C); ld = np.log(d); rho = 0.1; lk = np.log(k)
        # j up to 60/kappa on a mixed grid (all small j, then logarithmically spaced)
        j = np.unique(np.concatenate([np.arange(0, 2001), np.round(np.logspace(3, np.log10(60/k), 4000))]))
        t = k*j
        lz_hi = 6*ld - 10*t; lz_lo = -k + 6*ld - 10*t              # zeta_j in (lambda delta^6 e^{-10 k j}, delta^6 e^{-10 k j}]
        lD = np.log(rho/8) + lk - 2*np.log1p(t)
        for name, N0 in (('N0=66', 66),):
            le = N0*ld + j*ld - k*j*(j - 1)
            A = lC + lz_hi - lD
            B = lC + le - 3*(lk + lz_lo) - 3*lD
            D = lC + np.logaddexp(lz_hi - 4*lD, -6*lD - 4*(lk + lz_lo) + le) - (ld - 2*t)
            lL = -(lk + lz_lo + lD)
            Bp = lC + le + 7*lL; Dp = lC + np.logaddexp(lz_hi - 4*lD, 7*lL + le) - (ld - 2*t)
            Q = le + 100*lL
            print('C=%.0e delta=%.0e %s: max_j log10: A %.1f  B %.1f  D %.1f | text: e Lambda^p/c %.1f  D %.1f | radius lost %.3f of rho_* | log10(e_j Lambda_j^100): j=0 %.0f, max over j %.0f, at the last j %.3g'
                  % (C, d, name, A.max()/np.log(10), B.max()/np.log(10), D.max()/np.log(10), Bp.max()/np.log(10), Dp.max()/np.log(10), (1/8)*(k + 1), Q[0]/np.log(10), Q.max()/np.log(10), Q[-1]/np.log(10)))
