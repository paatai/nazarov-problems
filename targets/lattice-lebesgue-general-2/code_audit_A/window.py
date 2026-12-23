# Report, Section 5: cusps phi(t)=t exp(-1/t) at all places of the circle, no condition (C2). Lattice points in cusps inside the shrinking window
# B(q_N, r_N), worst case for the position: every cusp is laid exactly along a lattice column or row. Curated by Paata Ivanisvili
import numpy as np, math
rng=np.random.default_rng(2)
for lN in (8,12,16,20,24,40,60):
    N=2.**lN; t=1/(2*math.log(N))            # cusps with h>=t are avoided; the others have width <= N^-2
    r=t**2/8                                  # about 2^(l+1) cusps of length 2^-l on the circle, l<=log2(1/t): total measure of their r-neighbourhoods << 1
    J=0.
    for l in range(math.floor(math.log2(1/t)),int(lN)+1): J+=(2*r*2**(l+1)+l+2)*(2*2.**-l*N+1)      # (C1) with K=1, each cusp contains at most one column
    J+=5*(2*r*N+1)                            # tiny cusps: points within distance 2 of the scaled circle
    print("N=2^%d: r_N=%.1e, junk in the window <= %.2e = N^%.2f (points of the window: N^%.2f); N^1.5=%.1e"%(lN,r,J,math.log(J)/math.log(N),math.log(math.pi*(r*N)**2)/math.log(N),N**1.5))
