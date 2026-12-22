Curated by Paata Ivanisvili

# Hostile audit of `constructor_A2.md` (N053): the generating function of a non-flat measure is not constant

Target `ad-regular-zbar-kernel-3`, supplement A2. Tuesday 22 December 2026, 11:36–12:03 PT.
Audited file: `constructor_A2.md`, **md5 80b12307061ac5bb59e4bb3801a6d4e0** (frozen 11:48 PT). [A] = `constructor_A.md`, md5 891148217080ec4af2d64287bbd6bf64.

*Read:* the audited file, [A], `targets/ad-regular-zbar-kernel-2/constructor_A.md`, `SKETCH_A2.md`, `code_A/checks2.py`, the verdict table of `audit_hostile_A.md`, and the statement file `blind_statements_A2.md` (named in the task). No blind reconstruction was read.
*Independence:* earlier today I worked on the open statement (Q') as a second constructor (`targets/ad-regular-zbar-kernel-4`, no solution). No part of the audited proof comes from that work.

## 1. Verdicts

| Claim | Verdict | Required fixes |
|---|---|---|
| **Theorem 6** (gamma is not the zero series; without a pole it is a non-constant entire function of exponential type) | **VALID** | none |
| **Corollary 7** (a uniformly non-flat blow-up limit with such a gamma) | **VALID** | none; it rests on [A, Theorem 3] |
| Section 5 (routes) | no claims are made; the formulas I tested are right | none |
| Proposed sheet text (Theorem H) | accepted with one added sentence, see Section 7 | - |

I tried to break Lemma 4.1, Lemma 4.2, Section 4.3 and the growth estimate; all four hold.

## 2. The new version against the old one
I had read version 1279cd65a3b47b59c917a89c8589f78c in full. Putting its item 5.4(c) back into the new file reproduces that md5 exactly. So the only changes are in Section 5.4: item (c) is longer and item (d) is new. Sections 1–4, 5.1–5.3, 6–8 are identical byte for byte. The new items make no claims. The step "k >= 4" in (c) is right (Vandermonde determinant). The count in (d) is right for rational functions with n simple poles: 2n-2 saddles, n-1 of them join components and n-1 create cycles.

## 3. The proof, step by step

**Formal series against convergent objects.** (1.1) is an identity of formal series. By [A, Lemma 3.1] e^{tC} is in L^4_loc and analytic in t for |t| < tau_0/4, independently of the test function, and one fixed test function gives the convergence of t gamma(t). So (1.1) holds for small t as an identity of distributions, and lambda_t is exact. (3.1) is then an identity between entire functions of t, because gamma is entire. "gamma = 0 as a series" and "gamma = 0 as a function" are the same. No gap.

**3.1 (compactness).** The constant C_0 passes to weak limits (upper and lower bound), so W is compact; rescaled limits stay in W by a diagonal argument.
- (3.a): correct. The two facts from topology are the boundary bumping theorem (a non-degenerate component through infinity contains a non-degenerate compact continuum in E') and "a totally disconnected compact set does not separate the sphere".
- (3.b): correct; a polygon for the limit serves for the sequence with half of the distance.
- (3.c): each item is an argument by contradiction with a normalized sequence, d(z) = 1. It needs that C_{nu_k}-C_{nu_k}(z_k) converges locally uniformly on Omega', which is true since Omega' is connected. Critical values may be dense in the plane. This does no harm: "branch over a disc" is defined for one branch, and paths only have to avoid a countable set. The bullet with rho_1 gives a radius for lifting that does not depend on the point, so C has no asymptotic values. This is what makes the continuation of *all* branches in 4.2 and 4.3 legitimate.
- (3.d): correct. A is AD-regular and purely unrectifiable, so already the theorem of Mattila, Melnikov and Verdera applies.

**3.3 (exponential type).** P and G are integrals of e^{tC} against bounded densities over a fixed compact curve, hence of exponential type. T(r,1/P) = T(r,P)+O(1) (Jensen; P'(0) = 2 pi i nu(inside b) is not 0). For an entire function log M(r) <= ((2r+r)/(2r-r)) T(2r) = 3T(2r). Correct. The type depends on b, but one b is enough.

**Lemma 4.1.** (a) The formula dI_j/dzeta = j dI_{j-1}/dt-(j/t)I_{j-1} is right (integration by parts; second numerical test with random data, error 2e-9), and it uses the induction hypothesis for the *same* curve and all zeta, t. So zeta may be chosen on each b_i separately. (b) On b_i: G_i' = -u-(conj z-conj x_i)C', |z-x_i| <= C sigma, d >= c sigma, so |G_i'| <= C. The large number G_i(z_i) disappears because the integrals with lower powers of delta vanish. (c) The cells: dist(p,A) >= sigma on the boundary of F, the diameter bound by (3.b), the number C_b/sigma by the lower density bound, winding numbers 1 on A and 0 on E \ A. All correct. (d) The sum is sigma^{j-C_b|t|} with j >= 1, so it tends to 0 for small |t|; the integral is entire in t.

**Lemma 4.2 (first point of attack).** Suppose that two different branches have the same g. Then S = -g'/C' = conj z+u/C' agrees on them, also after continuation.
- *Step 1.* At eps-regular points |S-conj z| <= C_eps d. (Test on a finite generation of the four-corner set: the quotient |S-conj z|/d stays near 6 on four scales at regular points and is unbounded near zeros of C'.) If the ratio of the distances were unbounded, one branch would shrink to a point x of E' in the blow-up, while the other one converges to a true branch. Both inverse branches exist on a disc of radius rho independent of k, because |C'| >= c/d and |C''| <= C/d^2 there. The equality S = S holds on the whole disc by continuity. So S_* = conj x on an open set, hence on Omega', and then E' would be one point. Correct. The symmetric case is covered by exchanging the branches.
- *Step 2.* The path to w_1 stays in the disc of radius rho_1, so the two lifts stay in O and O', where d changes at most by the factor 5/4. The choice of w_1 avoids at most 2M discs of radius C_6 eps. Correct.
- *Step 3.* H(p) is defined by continuation along all paths; continuation along a path from p_1 to p_2 is a bijection H(p_1) -> H(p_2). So the symmetric functions of H(p) are single valued although the elements are not. They are bounded near the discrete set T and tend to those of (x,...,x) at E. Sets of sigma-finite length are removable for continuous functions. Correct. The contradiction p' = p uses that different branches never meet, which is proved in the definition.
- *Attempts at a counterexample.* Translations: if C(z+1) = C(z), then S(z+1) = S(z)+1, so the translated branch is separated by g. A rotation multiplies C by a number different from 1, so it gives no second branch. For the disc C is injective outside, and the lemma is empty. The abstract pair in the test of Section 4.3 below (g = C^2) shows that the lemma does not follow from the vanishing moments alone; it needs S = conj z+O(d).

**Section 4.3 (second point of attack: signs and branches).**
- For |w| > m, G_l = 0 by (4.2). At a crossing the jump is g(Z_k)^l with a sign that depends only on the direction of the crossing, not on l. The germ that is continued is the zero germ at w(0), so near w(1) G_l is the sum of the continued jumps. Test with random cubic C, transcendental g and l = 0,...,3: 48 values, error 1e-14.
- Every passage of p(tau) through b is one of the crossings with zeta_k = p(tau_k), because zeta_k is the only point of b over C(zeta_k). C preserves orientation, so the signs of these crossings add up to -1 for a path that leads out of b. If zeta_k is not p(tau_k), the two branches differ at tau_k and therefore for ever.
- *A test in which the conclusion must fail:* C = 1/z+1/(z-3), g = C^2, b = {|z| = 1.2}. All moments vanish, and |C| exceeds max_b|C| at both ends of the path. The branch P gets the net sign -1 and the second branch gets +1, so (4.3) is satisfied without a contradiction. Here g does not separate the branches. So the signs are right, and Lemma 4.2 is really needed.
- With finitely many branches, each different from P, the exceptional set of w is discrete, and the interpolation polynomial finishes the proof. Correct.

## 4. Optional improvements (not required; the frozen file can stay)
1. 4.3, "by a small perturbation": say the order. First b (no zeros of C' on b; C(b) with finitely many double points, all transversal), then p_0, p_1, then the path (transversal to C(b), off the double points, and off the countable set of critical values).
2. (3.a): name the boundary bumping theorem.
3. Lemma 4.2, Step 1: pass to a further subsequence for p_k -> x.

## 5. Literature and novelty
Crossref confirms the data of the articles of David (1998), Wermer (1958) and Mattila–Melnikov–Verdera (1996). Searches on 22 December 2026 (web; arXiv for "Huovinen transform", "reflectionless measures" with rectifiability, "purely unrectifiable" with "singular integral"): the source and its two sequels; the paper on the Huovinen transform (arXiv:2103.01155), which assumes principal values; recent work on Riesz transforms (arXiv:2512.14534, 2609.32179). Nothing on this kernel for general AD-regular sets, and nothing like (1.1) or Theorem 6. The citation index I tried first gave no usable answer, so the list of works citing the source was not screened again.
**Novelty verdict:** Theorem 6 and Corollary 7 are NEW AS FAR AS I CAN TELL. The step from vanishing moments to branches is in the spirit of Wermer, and the file says so.

## 6. Does this bring N053 closer to a decision?
**Yes, but by a limited step; the question is not decided.** Theorem 6 excludes the case gamma = 0. This is the case of the disc, the only explicit non-flat example with linear growth that I know, so here the lower density bound is indispensable. What remains is one statement: no AD-regular nu has a non-constant entire gamma. I know no measure at all, AD-regular or not, with such a gamma. This supports the answer "no", but it proves nothing.

*Where the method stops.* The proof uses gamma only through kappa(s,t) = (s-t)gamma(s+t)+t gamma(t)-s gamma(s). For gamma = t^k one finds kappa = 0 for k <= 1 and kappa = st(s-t) for k = 2. So kappa = 0 exactly when gamma(t) = ct.
*Remark of the auditor [sketch, not a claim, not checked in all details]:* for gamma(t) = ct the argument seems to go through. Let X_s be the primitive of s e^{sC}(g'+cs+zeta C')dz. Then e^{aC}dX_b-e^{bC}dX_a = ((b-a)/(a+b))dX_{a+b} (checked symbolically), so all integrals of products X_{s_1}...X_{s_k}dX_{s_0} are independent of zeta and vanish as in Lemma 4.1. One can then use F = g+zeta C in the place of C and the primitive of C dF+c dz in the place of g. This would show that gamma_k is not 0 for some k >= 2. The first true obstruction is the coefficient gamma_2.

*Which route of Section 5 is best.* **5.3 (Jacobian identity and positivity).** I checked its formula and the sign of the weight: a zero of C' of multiplicity m contributes a positive constant times |t|^{-2/(m+1)}, for every m. It is the only route that contains a sign. The relations in 5.1 and 5.4(c) have none, and finitely many moment relations are compatible with translation-invariant patterns (solutions of the Prouhet–Tarry–Escott problem exist for every degree; for j = 0,1,2 the smallest one has 3+3 points).
Suggested order: first the boundary term in (i), which is needed in any case; then a conditional theorem "if all zeros of C' are simple for all blow-up limits, then nu does not exist"; then multiplicities. In my opinion the boundary term is the larger risk: it has to be controlled on level lines through infinitely many scales, and at present there is only a sketch (`SKETCH_A2.md`, item 7), which I did not audit.
Route 5.1 needs a new idea as soon as gamma_2 is not 0. Route 5.4(c) would need all moments; three of them give no contradiction.

## 7. Accepted wording for the sheet
The proposed text of Section 8 is correct. Add at its end: "*Open:* whether a measure as in Theorem F with a non-constant entire $\gamma$ exists; if not, the answer to the question is no." The status word of N053 stays *partial*.

## 8. Code
`code_audit_A2/check_algebra_and_signs.py`, `.out`: T1 law on closed curves for a row of point masses (1e-14); T2 zeta-derivative; T3 signs in 4.3; T4 the example C = 1/z+1/(z-3).
`code_audit_A2/check_lemma42_and_linear_gamma.py`, `.out`: T5 the bound for S on the four-corner set; T6 kappa for powers of t; T7 the bracket for gamma = ct.
`code_audit_A2/check_section5_formulas.py`, `.out`: T8 the Jacobian formula of 5.3; T9 the positive weights for multiplicities 1 to 8; T10 the smallest patterns for j = 0,1,2. Evidence only; no verdict depends on it.
