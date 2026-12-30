Curated by Paata Ivanisvili

# n=3: own certificates that exclude nonballs outside a thin sheet (partial result)

**Statement.** Let K=-K in R^3 be a convex body, not an ellipsoid, with h_K(u) area(K cap u^perp)=const. After a linear map <rho^2>=1 and 5 Cov(Unif K)=s^2 Id.
Put c=h_K(u) times the mean of rho^2 on u^perp, define k in [0,1] by c=C(k)<rho^3>, C(k)=2/(3(1-k+k^2/3)), and let V=<(rho^2-1)^2>, e=(1-1/c)/V.
Then (k,s,e) lies in the set printed under REMAINING SET in `out_cover.txt`. In particular 1<=s<=81/80 and 379/1000<=k<=11/25. Everything else is excluded for all c and all r_*=min rho.
The theorem for n=3 is NOT proved here: the remaining set is a thin sheet that starts at the ball (area at most 3.4e-4 in the (k,s)-plane).

**Initial domain.** [0,1]x[1,13/10] in (k,s), e>=0, r_* in (0,1) contains all nonballs. Proof in `derivation_n3.md`, Section 1 (sqrt of the marginals is concave, s l(k)<=rho,h<=s H_0(k), l(0)=sqrt(3/5), Santalo).

**Certificates.** `certificates.txt`: 35 records. 21 `joint` (box in (k,s), all e), 8 `sect` (box and sector e_0<=e<=e_1), 6 `empty` (no nonball by the a priori bounds). Box ends are exact rational numbers.
A record contains the multipliers of one test function Phi (derivation, Section 4): two matrices T0,T1, linear terms, convexity tests for 1/rho and h with nonnegative Bernstein coefficients, two area identities, curvature identities.

**Programs.**
* `v4.cpp`: first verifier. Doubles, all operations rounded upward, intervals stored as (-lo,hi).
* `w4.cpp`: second verifier, no common code. Rounding to nearest with widening, other coordinates, other Cauchy ratios, other formulas for the logarithm and the spectral matrices.
* `verall.py`: runs one verifier on every record, keeps the results in `cache_*.txt`, writes `out_v4.txt`, `out_w4.txt`. `costs.txt` only fixes the order.
* `cover3.py`: excluded and remaining region with exact fractions. It stops if the verifier output does not belong to the list or is not complete.
* `controls.py`: ten changed versions of one record; two are still valid and must be accepted, the others must be rejected. Output in `out_controls.txt`.
* `byhand.py`: enters the runs of v4 on S7 and S8, made with the same binary before verall.py existed.
* `bash run.sh`: everything from scratch, without the caches.

**Record S6** (s in [1.002,1.0035], sector e<=2.5). v4 accepts it. The run of w4 on this record was stopped before it had finished, because the machine was overloaded; so `out_w4.txt` ends with `verified 34 of 35`.
`out_cover.txt` therefore uses only the 34 records that both programs accept: `python3 cover3.py certificates34.txt out_w4_34.txt` (area 3.4e-4). The region with S6, confirmed by v4 only, is `out_cover_first_verifier.txt` (area 3.3e-4).
An earlier version of S6 with an axial part was accepted by v4 and rejected by w4, whose radial grid is too coarse for it. It is not in the list any more.

The search programs (floating point) are not part of the proof and are not included.
