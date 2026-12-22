Curated by Paata Ivanisvili

# SKETCH — target `centroid-circumcentre-2` (N121), constructor A

**Taken by bc-ccfb61b0 on 22 December 2026, 02:59 PT.** Main problem: is |g − o| ≤ c_d R for all convex bodies in R^d, d ≥ 3 (item 1). Then items 2–4 (diameter and mean width for centroid and circumcentre; boundary centroid with incentre and circumcentre; Steiner point and boundary centroid).

## Idea 1 (certificate linear in N), 04:19 PT
N = sum lambda_j p_j(x)p_j (contact points) maps B into conv{p_j}; fields Y = psi x - N Psi, |Psi| <= psi, have flux >= 0. One pair (psi, Psi) for all N: numerically NOT sharp (limit excess about 0.0098 for d=2, 0.007 for d=3). [The first runs with multipliers had a coding error (matrix product in place of an elementwise product) and are void; rerun below.]
## Idea 2 (equal tilt)
Rank-one decomposition of N with <e_a,v>^2 = tau^2 for all a (tr N(vv^T - tau^2 I) = 0). So a certificate is needed for each tilt tau separately. Being tested.

## Item (4) SOLVED (idea found 04:47 PT): B_d = (2d-3)/(2d-2) for every d >= 3
Missing lemma of paper centers-mean-width (Problem 6.4): <K,e1>=[0,1], some width w_om(t)=w_{K_t}(om) nondecreasing on [0,1] ==> <c(dK),e1> >= 1/(2(d-1)).
Proof. Cauchy: gamma_d int_{dK} f = int dsigma(theta) int_{P_theta K} [f(x+)+f(x-)] dy. Shear S_theta (keeps x1 and all section widths) makes theta vertical. So enough: n=d-1, P shadow of K, h1<=h2 lowest/highest height: int_P (h1+h2) >= |P|/n.
rho(t)=h_{K_t}(om), lam(t)=-h_{K_t}(-om); WLOG rho nondecreasing. m=min lam, W=w(1), kap=lam(1)-m. rho(t)<=m+W+kap t. Chord [a',a] in K_1 with om-extent W, Z = projection of P along a-a'.
int_P h2 >= int |(1-t)P+t[a',a]| dt = |P|/(n+1)+W|Z|/(n(n+1)).  P1={om<=m+W}: |P1|<=W|Z|.  P2={om>=m+W}: h1>=(om-m-W)/kap, mean >= 1/(n+1). Sum >= |P|/n.  QED
With s_1 <= (1+T)/2 (known) and cutting at T: s_1-b_1 <= (2d-3)/(2d-2).
