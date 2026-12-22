Curated by Paata Ivanisvili

# Riesz square-function identity for all pairs (s,d): constructor A (WORKING NOTES, started 21 December 2026, 21:04 PT)

STATUS: in progress.

## Working notes (to be replaced by the final report)

Notation: marked vertex x=0, y,z the two others, M_l^{(k)}(tau) = C_{s-k} G((l+s-i tau)/2) G((l-k+i tau)/2) / [G((l+d-s+i tau)/2) G((l+d+k-i tau)/2)], C_g = pi^{d/2} G((d-g)/2)/G(g/2).

1. New family of zero-sum kernels. For k<s and a signed measure (or distribution) eta on the line, odd under lambda -> 1-lambda, put
   F(x,y;z) = |x-y|^{-s-k} int |z-x-lambda(y-x)|^{-(s-k)} d eta(lambda).  It is antisymmetric in x,y.
   Multiplier about x: 2 Re[ Q(k-i tau) M_l^{(k)}(tau) ], Q(w) = int lambda^w d eta(lambda) (for eta on [0,1]).
   Growth conditions: int lambda^j d eta = 0 for integers 0<=j<k.
2. Fractional "planes": the functional T_s (density |triangle area|^{s-3} pqr dp dq dr) is S_3-symmetric and positive on all positive definite kernels for every real 1<s<d, and vanishes on p_s. So every admissible B has b_l(0)=0 for all even l. Hence Q_k(k)=0.
2b. PLAN (22 Dec, 22:55 PT): rigorous theorem for d=12 and d=13, all 1<s<d.  s<=3 or s>=d-3: B0 (phase argument of the sketch).
   3<=s<=d-3: B0 + eps*B^{(k)} with d=12: k=5/2, eps=1/80 (window [0.0024,0.0557] on a grid of s in [3,9]);
   d=13: k near 2.35, eps near 0.038 (window [0.027,0.054]).  Proof = analytic tail bounds (l large or tau large) + interval arithmetic on a compact region.
   [numerical] LP over polynomial families with cutting planes: validated positivity (fine grid, tau<=1e5, l<=1e5) for s=d/2, d=12,14,16,18; d=20..28 feasible within solver tolerance (margins shrinking).
3. For 2<k<3 the polynomial Q_k(w) = -(k(k-1)/(k-2))(1-w/2) - w(w-1)/2 is admissible and Re Q_k(k-i tau) = tau^2/2. 
   [numerical] B0 + eps*B^{(k)} has all multipliers positive for (s,d)=(6,12), (6.5,13), (6,13) (k=2.5, eps in [0.0024,0.063] for d=12, [0.042,0.058] for d=13). So the range d<=11 is not the natural limit.
