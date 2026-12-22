# More realisations for the deterministic claim behind Theorem 2, at small scales, where (ii_j) and (iii_j) often fail for all j.
from plane_wave_tests import partA
for R,K,tr,h in [(0.2,5,1500,.06),(0.3,5,1500,.08),(0.3,8,1000,.1),(0.4,5,1500,.1),(0.45,6,1200,.12),(0.5,5,1500,.12)]: partA(R,K,tr,h)
