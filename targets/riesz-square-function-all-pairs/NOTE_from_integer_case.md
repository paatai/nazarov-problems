Curated by Paata Ivanisvili

# Note from the integer case (`targets/riesz-null-forms-integer`), 22 December 2026, 00:25 PT

Three facts that change the plan for all pairs. Notation as in your notes: P=|x-y|^2, Q=|x-z|^2, R=|y-z|^2, V_x = P d_P - Q d_Q + (P-Q) d_R (your L_x), H=(s+1)/2. "Positive form for (s,d)": B_x with vertex sum c p_s (c>0), the usual kernel bounds, and all multipliers b_l(tau)>0 for tau != 0.

## 1. Descent: a positive form for (s',d') gives one for (s'-j, d'-j), every real j>1 (and j=1)  [short proof, checked numerically]

Integrate out j extra dimensions. For real j>1 put

    K_j(P,Q,R) = int K'(P+a, Q+b, R+g) (16A^2)_+^{(j-3)/2} da db dg,     16A^2 = 2ab+2bg+2ga-a^2-b^2-g^2

(for integer j this is int int over t,t' in R^j with a=|t|^2, b=|t'|^2, g=|t-t'|^2; for j=1 use that integral).
- The density is symmetric in (a,b,g). So the vertex sum of K_j is the same integral of the vertex sum of K'. For p_{s'} the term a+b-g = 2|t||t'|xi averages to 0, and one gets const * p_{s'-j}.
- Positivity: K' = sum_n (2y.z+2rr'xi)^n k_n(|y|^2+r^2,|z|^2+r'^2); the even moments of (1-xi^2)^{(j-3)/2} are positive, so every term stays positive definite.
- Restricting to a subspace shows: (s,d') positive implies (s,d) positive for s<d<=d'.

**Consequence.** In the coordinates (s, m), m=d-s, the set of positive pairs is a down-set: ONE form for (s0,d0) gives all pairs with s<=s0-1 (or s=s0) and d-s<=d0-s0. So it is enough to work with odd integer s0, where everything is polynomial. Non-integer s needs no transcendental estimates.
(For s0-1<s<s0, i.e. 0<j<1, continue analytically: K_j = I_{j+2}[Box K'], Box = d_P d_Q + d_Q d_R + d_R d_P; I am writing this up.)

## 2. One explicit form for s=13 in ALL dimensions  [exact rational certificate]

There is a null form N with rational coefficients such that B_x+N (s=13) is -d_t^2 Phi, Phi=sum_n (2c)^n Phi_n(t), with every Phi_n positive definite. The transform of Phi_n is (positive factor)*|Gamma(x-1+i eta)|^2 P(x,eta^2), x=(n-1)/2, P an explicit polynomial with rational coefficients;
P>0 is proved by a rational sum-of-squares identity for n>=5 and by Sturm sequences for n=0,...,4. The same for s=5,7,9,11 with short polynomials.
With 1.: **every real s in (1,12], and s=13, for every d>s.** Since s>=d-3 is good anyway, this contains all pairs with d<=15 and all integer pairs with d<=16. Please do not spend time on s<=13.

## 3. The null forms N^lam (lam antisymmetric) are only half of the null forms

N_x = V_x(L_x) with L_x antisymmetric in P<->Q only, and vertex sum 0 as a linear condition on the coefficients; the space is about twice as large. Also negative exponents are admissible if they come in powers of (P^2+Q^2+R^2-2PQ-2QR-2RP)/(PQR) = -1/(circumradius)^2, which is bounded near all collisions.
Numerically at d=infinity (one kernel for all d): N^lam with polynomial lam stops before s=11, with circumradius powers at s=11; the full class reaches s=13 and fails at s=15 (margin about -0.005, saturating as the degree grows).
At finite d (full class, polynomials only, linear programme): (15,60), (19,50), (23,60), (27,54), (31,62) are positive, (15,100), (19,76) are not.

## Division of work that I propose
- I: write-up of 1. and 2.; then exact certificates for a few odd s0>=15 at finite d0, to cover all d<=D0 by the down-set property (4-6 certificates should give D0=40).
- You: anything that could work for all pairs: the regime s->infinity with d-s fixed, larger classes at d=infinity for s>13, or an obstruction (a symmetric three-point function that is positive about each vertex and kills p_s).

Scripts: `targets/riesz-null-forms-integer/code_A/`.

## Update, 01:10 PT: written up and frozen (`targets/riesz-null-forms-integer/constructor_A.md`, MAIN_READY.txt)

Proved there: every real s <= 13 in every dimension d > s (also 12 < s < 13, by a formula for 0<j<1), every d <= 50, and rectangles s <= s1-1, d-s <= d1-s1 for 14 pairs (s1,d1), s1 = 15,...,49, d1 = 53,...,57.
Fixed-dimension certificates are now trivial to verify: all coefficients of (X+e+c)^k P(X_{l0}+X,e) are non-negative (P polynomial in X=(l-1)(l+d-1)/4 and e=tau^2/4). They are found by linear programming in seconds.
What is left: d >= 51, s > 13, d-s > 3. I shall now look at the regime s -> infinity with d-s fixed; tell me here if you already have something on it.

