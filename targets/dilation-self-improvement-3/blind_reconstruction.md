Curated by Paata Ivanisvili

# N104 (dilation-self-improvement-3): blind reconstruction

Skeleton saved: 2026-12-30 11:36 PST. Only source: blind_inputs/n104_D3_blind_statements.md (md5 dfad162a157b6d3f724854709194dfc0, checked). Nothing else on this subject was opened.

## Verdict table (final)

| item | verdict | level | where |
|---|---|---|---|
| Theorem 1 with (D) | PROVED (as stated) | 1 | sections 1-5 |
| Theorem 1 with (D*) | PROVED (as stated) | 1 | sections 1-5 |
| Theorem 2 | PROVED (as stated) | 1 | section 6 |
| Theorem 3: (S) false, (a), (e) | PROVED (as stated) | 1 | section 7 |
| Theorem 3 (d) | PROVED (as stated) | 1 | section 7 |
| Theorem 2' | PROVED (as stated) | 1 | section 8 |
| Theorem 4 | PROVED (as stated) | 1 | section 9 |
| Theorem 3 (c) | PROVED (as stated; the quadratic term 10t² can be 2.5δt² for t ≤ 0.32 on segments) | 1 | section 7 |
| Theorem 3 (b) | PROVED (as stated) | 1 | section 10 |
| Proposition 3 | PROVED (c_d = (250(1+d))^{−2}, C_d = 1+256/d) | 1 | section 11 |

Idea of Theorem 1: hypothesis for caps ⇒ (3.1), an inequality of Brunn-Minkowski type for CONVEX bodies and the measure μ (derived, not quoted) ⇒ needle decomposition by bisection (self-contained) ⇒ Lemma 3, a one-dimensional lemma for arbitrary Borel sets A.
Quoted results: in Theorem 1 only standard measure theory and compactness; (1.2) in 6.7, 7.2, 7.3, 9, 10; the localization theorem in 7.4. (1.2) is not used in the proof of (c).
Numerical tests (n104_D3_blind_code/, not part of the proofs): Lemma 3, Lemma 6 and the estimate in 7.6 on random and annealed sets A (no violation, equality for caps); bF(0) > 1 in Section 11.

---
## 1. Preliminaries

**1.1 Measurability.** (x,y) ↦ |[x,y]∖A| = |x−y|∫_0^1 1_{A^c}((1−t)x+ty)dt is Borel on K×K. So A∖A_δ is the projection of a Borel set, i.e. analytic, and A_δ is measurable for every μ = p dx. Monotonicity: A ⊂ A' ⊂ K implies A_δ ⊂ A'_δ. Restriction: if K' ⊂ K is convex, then A_δ∩K' ⊂ (A∩K')_δ, the latter taken relative to K'.

**1.2 Caps.** Let A = {x ∈ K : g(x) ≤ z}, H = max_K g, z < H. For x ∈ A and y ∈ K with g(y) > z, |[x,y]∖A|/|x−y| = (g(y)−z)/(g(y)−g(x)) is nondecreasing in g(y). So x ∈ A_δ iff (H−z)/(H−g(x)) ≤ δ. Hence
 A = {g ≤ δs+(1−δ)H} has A_δ = {g ≤ s}. (1.1)

## 2. From caps to convex bodies

In this section Ω ⊂ R^n is any open convex set and μ = p dx, p ∈ L¹_loc(Ω), p ≥ 0; "(D)", "(D*)" are meant with Ω in place of Γ. For convex bodies P,Q ⊂ Ω put V(h) = μ((1−h)P+hQ), 0 ≤ h ≤ 1. The bodies (1−h)P+hQ stay in a compact subset of Ω and depend continuously on h, so V is continuous. For 0 ≤ c < d ≤ 1, P' = (1−c)P+cQ, Q' = (1−d)P+dQ one has (1−t)P'+tQ' = (1−h)P+hQ, h = (1−t)c+td (convexity), so V may be restricted to [c,d] by changing P, Q.

**Lemma 1.** If (D) holds for one δ_0 and for caps, or if (D*) holds for caps, then log V is concave on [0,1] (values in [−∞,∞)) for all convex bodies P,Q ⊂ Ω.

If log V is not concave, there are 0 ≤ c < d ≤ 1 and an affine l with log V = l (finite) at c and d and log V < l on (c,d) (take a component of the open set where log V is below a violated chord). By the remark above we may take c = 0, d = 1:
 log V(0) = l(0), log V(1) = l(1), log V < l on (0,1), l(h) = l_0+l_1h. (2.1)
*Case (D).* For m ≥ 1, τ = m^{−3/4}, let K = {(x,h,y) ∈ Ω×R×R^m : 0 ≤ h ≤ 1, x ∈ (1−h)P+hQ, |y| ≤ 1+τh}, a convex body. With g = h,
 φ(z) := μ_{m+1}(K∩{h ≤ z}) = κ_m∫_0^zV(h)(1+τh)^mdh, m log(1+τh) = m^{1/4}h+O(m^{−1/2}) uniformly in h.
As V is continuous, φ(z) = κ_m m^{−1/4}exp(m^{1/4}z)(V(z)+o(1)) for every fixed z ∈ (0,1], m → ∞. By (1.1) and (D), φ(δ_0s+1−δ_0) ≥ φ(s)^{δ_0}φ(1)^{1−δ_0} for 0 < s < 1. The factors κ_m, m^{−1/4} and the exponentials cancel, and m → ∞ gives V(δ_0s+1−δ_0) ≥ V(s)^{δ_0}V(1)^{1−δ_0}. Let s → 0: V(1−δ_0) ≥ V(0)^{δ_0}V(1)^{1−δ_0}, i.e. log V(1−δ_0) ≥ l(1−δ_0). This contradicts (2.1).
*Case (D*).* Let τ ∈ (0,1], R ∈ N, R > |τ−l_1|, ℓ(h) = 1+(τ−l_1)h/R > 0 on [0,1]. For k ≥ 1 let
 K = {(x,h,y) ∈ Ω^k×R×R^{Rk} : 0 ≤ h ≤ 1, x ∈ ((1−h)P+hQ)^k, |y| ≤ ℓ(h)}.
It is a convex body, since ((1−h)P+hQ)^k = (1−h)P^k+hQ^k. The dimension is N = k(n+R)+1 and
 φ(z) := μ_{k,1+Rk}(K∩{h ≤ z}) = κ_{Rk}∫_0^ze^{kU(h)}dh, U = log V+R log ℓ.
By (1.1) and (D*), φ(δ_0s+1−δ_0) ≥ c_Nφ(s)^{δ'}φ(1)^{1−δ'}, 0 < s < 1. Take k-th roots and let k → ∞; N/k is bounded, so c_N^{1/k} → 1, and (∫_0^ze^{kU})^{1/k} → exp max_{[0,z]}U. Then let s → 0:
 max_{[0,1−δ_0]}U ≥ δ'U(0)+(1−δ')U(1).
Now let R → ∞: R log ℓ(h) → (τ−l_1)h uniformly. With D := l−log V (≥ 0, continuous with values in [0,∞], D(0) = D(1) = 0, D > 0 on (0,1)) we get max_{0≤h≤1−δ_0}(τh−D(h)) ≥ (1−δ')τ. So for every τ ∈ (0,1] there is h_τ ∈ [1−δ',1−δ_0] with D(h_τ) ≤ τ. But D has a positive minimum on the compact set [1−δ',1−δ_0] ⊂ (0,1) (or this set is empty): contradiction for small τ. ∎

## 3. The homogeneous case: an inequality for convex bodies

Let Γ, μ, α be as in the setting and assume (D) for caps with one δ_0, or (D*) for caps.

**Lemma 2.** For convex bodies P,Q ⊂ Γ with μ(P), μ(Q) > 0 and 0 ≤ λ ≤ 1,
 μ((1−λ)P+λQ)^{1/α} ≥ (1−λ)μ(P)^{1/α}+λμ(Q)^{1/α}. (3.1)
Moreover α ≥ n.
Proof. Let a = μ(P)^{1/α}, b = μ(Q)^{1/α}, P' = P/a, Q' = Q/b; then P', Q' ⊂ Γ and μ(P') = μ(Q') = 1. By Lemma 1, μ((1−t)P'+tQ') ≥ 1 for 0 ≤ t ≤ 1. With t = λb/((1−λ)a+λb), (1−λ)P+λQ = ((1−λ)a+λb)((1−t)P'+tQ'), and homogeneity gives (3.1).
Let x be a Lebesgue point of p with p(x) > 0 and C a cube. Apply (3.1) to P = x+rC, Q = x+2rC, divide by (p(x)r^n|C|)^{1/α} and let r → 0: (1+λ)^{n/α} ≥ (1−λ)+λ2^{n/α}. So t ↦ t^{n/α} is not strictly convex, n/α ≤ 1. ∎
(No form of the Brunn-Minkowski inequality was quoted; (3.1) was derived from the hypothesis.)

## 4. A one-dimensional lemma for arbitrary Borel sets

For α ≥ 1 put M(X,c) = (δX^{1/α}+(1−δ)c^{1/α})^α, 0 ≤ X ≤ c. Then M is homogeneous of degree 1, nondecreasing in both variables, X ≤ M(X,c) ≤ c, and
 ∂_XM = δ(M/X)^{1−1/α} ≥ δ (X > 0), ∂_cM = (1−δ)(M/c)^{1−1/α} ≤ 1−δ. (4.1)

**Lemma 3.** Let α ≥ 1, I = [0,1], ν = w dt a finite measure on I, and assume: (a) w is nondecreasing on [0,e] and nonincreasing on [e,1] for some e ∈ I; (b) t ↦ ν([0,t])^{1/α} and t ↦ ν([t,1])^{1/α} are concave on I. Let A ⊂ I be a Borel set and B ⊂ A compact, ν(B) > 0, with
 |[x,y]∖A| ≤ δ|x−y| for all x ∈ B, y ∈ I. (4.2)
Then ν(A) ≥ M(ν(B),ν(I)).

Proof. Let C = I∖A; so |C∩[x,y]| ≤ δ|x−y| for x ∈ B, y ∈ I. Let J run through the connected components of I∖B and let J_e be the one containing e (J_e = ∅ if e ∈ B). Put B* = I∖J_e ⊃ B.
*Claim 1: ν(C∩J) ≤ δν(J) for J ≠ J_e.* Say J lies to the left of e. Its right endpoint d belongs to B and w is nondecreasing on J. So for every t > 0 the set {x ∈ J : w(x) > t} is, up to one point, (d−r(t),d), and |C∩(d−r(t),d)| ≤ δr(t). Integration over t gives the claim. The other side is symmetric.
*Claim 2: ν(B*)+ν(A∩J_e) ≥ M(ν(B*),ν(I)).* The proof follows below.
*End of the proof.* Since C∩B = ∅, Claim 1 gives ν(C∩B*) ≤ δ(ν(B*)−ν(B)). With Claim 2 and (4.1),
 ν(A) = ν(B*)−ν(C∩B*)+ν(A∩J_e) ≥ M(ν(B*),ν(I))−δ(ν(B*)−ν(B)) ≥ M(ν(B),ν(I)).

*Proof of Claim 2.* If J_e = ∅ it is trivial. J_e ≠ I because B ≠ ∅.
(i) J_e = (c,1], c ∈ B. Then B* = [0,c] and |C∩[c,y]| ≤ δ(y−c) for y > c. For t > 0 the set {x ∈ J_e : w > t} is an interval with endpoints y_1(t) ≤ y_2(t); y_1 is nondecreasing, y_2 nonincreasing in t. So
 ν(C∩J_e) = ∫_0^{w_max}|C∩(y_1(t),y_2(t))|dt ≤ ∫_0^{w_max}min{y_2(t)−y_1(t), δ(y_2(t)−c)}dt. (4.3)
The inequality y_2−y_1 ≥ δ(y_2−c) is the same as y_1 ≤ δc+(1−δ)y_2, and y_1−(1−δ)y_2 is nondecreasing in t. Let t_* be the supremum of the t ∈ (0,w_max) where it holds (t_* = 0 if there is none). Let y_j^− = y_j(t_*−), y_j^+ = y_j(t_*+), with the conventions y_1^− = c, y_2^− = 1 if t_* = 0, and y_1^+ = y_2^+ = any point of [y_1^−,y_2^−] if t_* = w_max. Then c ≤ y_1^− ≤ y_1^+ ≤ y_2^+ ≤ y_2^− ≤ 1, y_1^− ≤ δc+(1−δ)y_2^−, y_1^+ ≥ δc+(1−δ)y_2^+. Hence there is y ∈ [y_2^+,y_2^−] such that z := δc+(1−δ)y ∈ [y_1^−,y_1^+]. Consequently
 w ≥ t_* on (z,y); {x ∈ J_e : w > t} ⊂ [z,y] for t > t_*, so w ≤ t_* a.e. on J_e∖[z,y].
Since y−z = δ(y−c), the two parts of the integral in (4.3) are
 ∫_{t_*}^{w_max}(y_2−y_1)dt = ∫_z^y(w−t_*) = ν([z,y])−δt_*(y−c),
 δ∫_0^{t_*}(y_2(t)−c)dt = δt_*(y−c)+δ∫_0^{t_*}|{x ∈ (y,1] : w > t}|dt = δt_*(y−c)+δν([y,1]).
So ν(C∩J_e) ≤ ν([z,y])+δν([y,1]), i.e. ν(I)−ν(C∩J_e) ≥ ν([0,z])+(1−δ)ν([y,1]). By (b) and z = δc+(1−δ)y, ν([0,z]) ≥ M(ν([0,c]),ν([0,y])). By ∂_cM ≤ 1−δ, M(X,c_1)+(1−δ)(c_2−c_1) ≥ M(X,c_2) for X ≤ c_1 ≤ c_2. Hence ν(I)−ν(C∩J_e) ≥ M(ν([0,c]),ν(I)), which is Claim 2.
(ii) J_e = [0,c), c ∈ B: symmetric, with the second function in (b).
(iii) J_e = (c,d), c,d ∈ B. Let X_1 = ν([0,c]), X_2 = ν([d,1]); X_1+X_2 = ν(B*) ≥ ν(B) > 0. Choose y_0 ∈ [c,d] with ν([c,y_0]) = ν(J_e)X_1/(X_1+X_2) and put I_1 = [0,y_0], I_2 = [y_0,1]; then ν(I_j) = X_jν(I)/(X_1+X_2). The proof of (i) works for the interval I_1 with (c,y_0] in place of J_e (it used only that the sets {w > t} are intervals, (4.2) for x = c, and (b)), and (ii) works for I_2 with [y_0,d). Adding the two inequalities and using homogeneity,
 ν(I)−ν(C∩J_e) ≥ M(X_1,ν(I_1))+M(X_2,ν(I_2)) = M(X_1+X_2,ν(I)). ∎

## 5. Needle decomposition; end of the proof of Theorem 1

Assume (3.1) and suppose that (S) fails: K ⊂ Γ convex body, A ⊂ K Borel, μ(A_δ) > 0, μ(A) < M(μ(A_δ),μ(K)). (n ≥ 1; α ≥ n ≥ 1 by Lemma 2.)

**5.1 Reductions.** Let Γ_+ = {x ∈ Γ : μ(B(x,r)) > 0 for all r > 0}. It is relatively closed in Γ, μ(Γ∖Γ_+) = 0, and it is convex by (3.1) applied to balls B(x,r), B(y,r). Replace K by K∩Γ_+ and A by A∩Γ_+; by 1.1 the measures of A, K do not change and that of A_δ does not decrease; K∩Γ_+ is compact, convex, of positive measure, hence a convex body. So let K ⊂ Γ_+. Then μ(K') > 0 for EVERY convex body K' ⊂ K.
By regularity there are a compact B ⊂ A_δ with μ(B) > 0 and a relatively open A' ⊂ K, A ⊂ A', with μ(A') < M(μ(B),μ(K)); B ⊂ A_δ ⊂ A'_δ. Rename A' as A. Let b = μ(B)/μ(K), a = μ(A)/μ(K); so a < M(b,1) ≤ 1, b > 0.

**5.2 Bisection (n ≥ 2).** Let Λ_1,Λ_2,… be a countable dense family of (n−2)-dimensional affine subspaces. We construct convex bodies K = K_0 ⊃ K_1 ⊃ … with
 μ(B∩K_i) = bμ(K_i), μ(A∩K_i) ≤ aμ(K_i). (5.1)
Given K_{i−1}, turn a hyperplane around Λ_i and let H_θ^+ be the corresponding half-space. f(θ) = μ(B∩K_{i−1}∩H_θ^+)−bμ(K_{i−1}∩H_θ^+) is continuous and f(θ+π) = −f(θ). So f(θ_i) = 0 for some θ_i, and both halves of K_{i−1} satisfy the equality in (5.1). If one half has measure 0, take the other one. If both have positive measure, one of them satisfies the inequality in (5.1), by addition. This is K_i; μ(K_i) > 0, so K_i is a convex body.
K_∞ = ∩K_i has dimension ≤ 1. Otherwise K_∞ contains a two-dimensional disc D with affine hull E. Some Λ_i meets E in exactly one point, which lies in the relative interior of D, and Λ_i∪E spans R^n. The hyperplane H through Λ_i which bounds K_i does not contain E, so H∩E is a line through an interior point of D, and D has points strictly on both sides of H: contradiction to D ⊂ K_i.
**5.3 Limit measure.** Let ν_i = μ|_{K_i}/μ(K_i). A subsequence converges weakly to a probability measure ν on K_∞. As B is compact and A is relatively open in K, ν(B) ≥ b and ν(A) ≤ a. If K_∞ = {x}, then x ∈ B ⊂ A and 1 = ν(A) ≤ a < 1, a contradiction. So K_∞ = [P,Q], P ≠ Q. Let g be affine on R^n, g(P) = 0, g(Q) = 1, and identify [P,Q] with I = [0,1] by g. For an interval J with non-empty interior which meets (0,1), K_i(J) = K_i∩{g ∈ J} is a convex body (K_i has interior points and contains [P,Q]) and μ(K_i(J)) > 0. By convexity (1−λ)K_i(J_0)+λK_i(J_1) ⊂ K_i((1−λ)J_0+λJ_1). So (3.1) gives for ν_i(J) := ν_i({g ∈ J})
 ν_i((1−λ)J_0+λJ_1)^{1/α} ≥ (1−λ)ν_i(J_0)^{1/α}+λν_i(J_1)^{1/α}. (5.2)
*ν has no atoms.* Let ν({t_0}) = c_0 > 0, η > 0 small, t_1 ∈ {0,1} with |t_1−t_0| ≥ 1/2, J_j = [t_j−η,t_j+η]. For large i, ν_i(J_0) ≥ c_0/2, so by (5.2) ν_i([t−η,t+η]) ≥ 2^{−α−1}c_0 for all t between t_0 and (t_0+t_1)/2. There are at least 1/(8η)−1 disjoint intervals of this kind, so 1 ≥ (1/(8η)−1)2^{−α−1}c_0, which is false for small η.
Hence ν_i(J) → ν(J) for all intervals, and (5.2) holds for ν and all closed intervals J_0, J_1 ⊂ [0,1] (degenerate ones included, by continuity).
*Consequences.* J_0 = [0,s], J_1 = [0,t] (or [s,1], [t,1]) in (5.2): condition (b) of Lemma 3 holds. The function ν([0,t])^{1/α} is concave and continuous, hence absolutely continuous; so ν = w dt. For Lebesgue points s < t of w and λ such that u = (1−λ)s+λt is a Lebesgue point, J_0 = [s−η,s+η], J_1 = [t−η,t+η], η → 0 give w(u) ≥ min(w(s),w(t)). So w has a version satisfying (a) of Lemma 3.
For x ∈ B∩I and y ∈ I, |[x,y]∖A| ≤ δ|x−y|. Lemma 3 yields a ≥ ν(A) ≥ M(ν(B∩I),1) ≥ M(b,1) > a, a contradiction.
For n = 1 no bisection is needed: K is an interval, ν = μ|_K/μ(K) satisfies (5.2) by (3.1), it has no atoms, and the last two paragraphs apply. ∎ **Theorem 1 is proved, for (D) and for (D*).** (For p = 1, α = n this is the sharp inequality for volume.)

---
## 6. Theorem 2 (PROVED, level 1)

Let β = α−n. Homogeneity of μ means p(rx) = r^βp(x) for a.e. x; here p is continuous, so this holds for all x ∈ Γ, r > 0.

**6.1 Caps give concavity.** Let (S) hold for one δ and for caps. For a convex body K ⊂ Γ and a non-constant affine g put F(s) = μ(K∩{g ≤ s}). Then F^{1/α} is concave on [min_K g, max_K g].
Proof. For min g < s < H' ≤ max g apply (S) to the body K∩{g ≤ H'} and the cap {g ≤ δs+(1−δ)H'}; by (1.1) its A_δ is {g ≤ s}, of positive measure. So F^{1/α}(δs+(1−δ)H') ≥ δF^{1/α}(s)+(1−δ)F^{1/α}(H'). F is continuous. If F^{1/α} were below a chord somewhere, a component (s,H') of the set where it is below would have equality at its endpoints, contradiction at δs+(1−δ)H'. ∎

**6.2 α ≥ n.** Take K = {x_0+r(e+v) : 0 ≤ r ≤ r_1, v ⊥ e, |v| ≤ η} ⊂ Γ, |e| = 1, g(x) = (x−x_0)·e. Then F(r) = c r^n(1+o(1)), c > 0, r → 0, and concavity gives F(r)^{1/α} ≥ (r/r_1)F(r_1)^{1/α}. So n/α ≤ 1.

**6.3 Simple cases.** If 0 ∈ Γ (Γ = R^n), then p(0) = r^βp(0) > 0, so β = 0 and p(x) = p(rx) → p(0): p is constant. If n = 1 and 0 ∉ Γ, p = c|x|^{α−1} with α ≥ 1, which is log-concave. Let now n ≥ 2.

**6.4 Tubes.** Let x,y ∈ Γ, r_0 > 0, T > 0, K_ε = {y+tx+v : 0 ≤ t ≤ T, v ⊥ x, |v| ≤ ε(t+r_0)}; for small ε this is a convex body in Γ. With the affine function g(y+tx+v) = t, ε^{1−n}μ(K_ε∩{g ≤ s}) → const·F(s) uniformly on [0,T], F(s) = ∫_0^sw(t)dt, w(t) = p(y+tx)(t+r_0)^{n−1}. By 6.1, F^{1/α} is concave on [0,T], and T is arbitrary: F^{1/α} is concave on [0,∞).
Put L = log p, a = ∇L(x)·y. From p(y+tx) = t^βp(x+y/t) and the second order Taylor formula of p at x,
 w(t) = p(x)t^{α−1}(1+b_1/t+c_2/t²+o(t^{−2})), t → ∞, b_1 = a+(n−1)r_0, 2c_2 = D²L(x)[y,y]+b_1²−(n−1)r_0². (6.1)
(Indeed p(x+y/t)/p(x) = 1+a/t+(D²L(x)[y,y]+a²)/(2t²)+o(t^{−2}), and (1+r_0/t)^{n−1} = 1+(n−1)r_0/t+(n−1)(n−2)r_0²/(2t²)+….)
*Remark (R).* If a concave function on a half-line has the form s+B+ψ(s) with ψ(s) → 0, then ψ ≤ 0, because ψ is concave with limit 0 at ∞, hence nondecreasing.

**6.5 The case α > 2.** Integration of (6.1) gives (αF(s)/p(x))^{1/α} = s+b_1/(α−1)+K_2/s+o(1/s), K_2 = c_2/(α−2)−b_1²/(2(α−1)). By (R), K_2 ≤ 0, that is
 D²L(x)[y,y] ≤ (n−1)r_0²−(a+(n−1)r_0)²/(α−1) for all x,y ∈ Γ, r_0 ≥ 0. (6.2)
Let β > 0 and a ≥ 0. The choice r_0 = a/β gives D²L(x)[y,y] ≤ −(∇L(x)·y)²/β. Euler's relations are ∇L(x)·x = β, D²L(x)x = −∇L(x). Let z ∈ R^n be arbitrary and y = z+κx, κ so large that y ∈ Γ and ∇L(x)·y = ∇L(x)·z+κβ ≥ 0. Then D²L(x)[y,y]+(∇L(x)·y)²/β = D²L(x)[z,z]+(∇L(x)·z)²/β (the terms with κ, κ² cancel). So
 D²L(x)[z,z] ≤ −(∇L(x)·z)²/β ≤ 0 for all x ∈ Γ, z ∈ R^n: (6.3)
p is log-concave (and p^{1/β} is even concave).
Let β = 0, so α = n ≥ 3. The right side of (6.2) is −a²/(n−1)−2ar_0, and r_0 → ∞ gives a ≤ 0: ∇L(x)·y ≤ 0 for all y ∈ Γ. With y = z+κx and ∇L(x)·x = 0 we get ∇L(x)·z ≤ 0 for all z, so ∇L = 0 and p is constant.
**6.6 The case α = 2.** By 6.2, n = 2 and β = 0. Now 2F(s)/p(x) = s²+2b_1s+2c_2log s+o(log s), (2F(s)/p(x))^{1/2} = s+b_1+c_2(log s)/s+o((log s)/s). By (R), c_2 ≤ 0 for every r_0 > 0. For n = 2, 2c_2 = D²L(x)[y,y]+a²+2ar_0, so a ≤ 0 for all y ∈ Γ, and p is constant as before.
(α < 2 is impossible for n ≥ 2 by 6.2.) So p is log-concave.

**6.7 The second assertion.** If p is log-concave, so is the density p(x_1)…p(x_k) of μ_{k,m} on Γ^k×R^m, and (1.2) gives μ_{k,m}(A) ≥ μ_{k,m}(A_δ)^δμ_{k,m}(K)^{1−δ} for all δ, K, A. This is (D) for all δ_0 and (D*) with δ_0 = δ' arbitrary and c_N = 1. ∎

---
## 7. Theorem 3: "(S) is false", (a), (e), (c), (d) (PROVED, level 1)

Write q(x) = |x|^d, N = n+m ≥ 2. Since ε < π/2, 0 ∉ Γ_ε, so q is positive and smooth on Γ_ε.

**7.1 (S) is false, already for caps.** For x ∈ Γ_ε and z ⊥ x, z ≠ 0 (n ≥ 2), D²log q(x)[z,z] = d|z|²/|x|² > 0. So q is not log-concave. By Theorem 2, (S) cannot hold for caps for any δ.
**7.2 (a).** On Γ_ε, x_1 ≤ |x| ≤ x_1/cos ε. Let λ = x_1^ddx on Γ_ε; x_1^d is log-concave, so λ_{k,m} = λ^{⊗k}⊗Leb_m is log-concave and λ_{k,m} ≤ μ^ε_{k,m} ≤ (cos ε)^{−dk}λ_{k,m}. By (1.2) for λ_{k,m},
 μ^ε_{k,m}(A) ≥ λ_{k,m}(A) ≥ λ_{k,m}(A_δ)^δλ_{k,m}(K)^{1−δ} ≥ (cos ε)^{dk}μ^ε_{k,m}(A_δ)^δμ^ε_{k,m}(K)^{1−δ}. ∎
**7.3 (e).** e^{−x} is log-concave, so (D) holds for all δ_0 by (1.2). Let K = [η,T], g(x) = −x, 0 < η < s < T, A = K∩[δs+(1−δ)η,T]; by (1.1) A_δ = [s,T]. If (S) were true for some α, δ, then T → ∞ and η → 0 would give e^{−δs/α} ≥ δe^{−s/α}+(1−δ)e^0. This is false for s > 0, since x ↦ e^{−x/α} is strictly convex. ∎

**7.4 Reduction to segments.** *Quoted (M. Fradelizi, O. Guédon, The extreme points of subsets of s-concave probabilities and a geometric localization theorem, Discrete Comput. Geom. 31 (2004), 327-335, Theorem 2; statement checked at the source, valid for s ≤ 1/2; here s = 1/N):* let K ⊂ R^N be compact and convex, N ≥ 2, f upper semicontinuous on K, and P_f the set of 1/N-concave probability measures on K with ∫f ≥ 0. The supremum over P_f of a linear upper semicontinuous functional is attained at a Dirac measure δ_x with f(x) ≥ 0 or at a probability measure on a segment I ⊂ K with density ρ^{N−1}, ρ ≥ 0 affine, and ∫f = 0.
**Lemma 4.** Let Ψ : (0,1] → (−∞,1] be continuous and nondecreasing and δ ∈ (0,1). Suppose that for all segments I ⊂ Γ_ε×R^m and affine ρ ≥ 0 on I, ρ ≢ 0, the measure ν = qρ^{N−1}dt on I satisfies
 ν(A') ≥ Ψ(ν(B')/ν(I))ν(I) for all Borel A' ⊂ I and compact B' ⊂ A' with (4.2) and ν(B') > 0. (7.1)
Then μ^ε_m(A) ≥ Ψ(μ^ε_m(A_δ)/μ^ε_m(K))μ^ε_m(K) for all K and A ⊂ K with μ^ε_m(A_δ) > 0.
Proof. If not, then as in 5.1 there are a relatively open A (enlarged) and a compact B ⊂ A_δ with b = μ(B)/μ(K) > 0 and μ(A) < Ψ(b)μ(K). Let f = q(1_B−b) and Φ(λ) = ∫q(Ψ(b)−1_A)dλ; both integrands are upper semicontinuous. The normalized Lebesgue measure on K is 1/N-concave (the classical Brunn-Minkowski inequality, used only here in Theorem 3, not in Theorem 1), so it belongs to P_f, and it has Φ > 0. So there is a Dirac measure or a segment measure with ∫f ≥ 0, Φ > 0. For δ_x, f(x) ≥ 0 means x ∈ B ⊂ A, and Φ(δ_x) = q(x)(Ψ(b)−1) ≤ 0. For a segment, ν = qρ^{N−1}dt has ν(B∩I) ≥ bν(I) and ν(A∩I) < Ψ(b)ν(I), which contradicts (7.1), as B∩I and A∩I satisfy (4.2) and Ψ is nondecreasing. ∎
(If μ^ε_m(A_δ) = 0, the inequalities in (b) and (c) are trivial: the right sides are 0 and 1−δ−10 < 0.)

**7.5 The weights on segments are almost log-concave.** Let I ⊂ Γ_ε×R^m be a segment, x(t) ∈ Γ_ε the R^n-component of its point with parameter t (affine in t), w = q(x(t))ρ(t)^{N−1} = e^φ. log ρ is concave. Claim: if ε ≤ 0.16, then for all y, y_1 in the interior of I
 φ(y) ≤ φ(y_1)+φ'(y_1)(y−y_1)+θ_*, θ_* = 12.7dε². (7.2)
Proof. The difference of the two sides without θ_* is ∫_{y_1}^y(y−v)φ''(v)dv ≤ ∫_I|y−v|(φ_q'')_+(v)dv, φ_q = log q(x(·)). This is 0 if x(t) is constant or runs on a line through 0. Otherwise let D > 0 be the distance of that line from 0 and u the signed length on it, measured from the foot point; the last integral does not change under affine changes of the parameter. Let ϑ ∈ (0,π) be the angle between x and the direction of the line, u = D cot ϑ. Then |x|² = D²+u²,
 φ_q' = du/(D²+u²) = (d/2D) sin 2ϑ, φ_q'' = d(D²−u²)/(D²+u²)².
So (φ_q'')_+ ≠ 0 only for |u| < D, i.e. π/4 < ϑ < 3π/4. Assume that such a point lies on I. The angle between two points of Γ_ε is < 2ε, so ϑ runs over an interval [ϑ_1,ϑ_2] of length < 2ε ≤ 0.32. Hence ∫_I(φ_q'')_+du ≤ (d/2D)·2·2ε = 2dε/D. One of sin ϑ_1, sin ϑ_2 is ≥ sin(π/4), the other is ≥ sin(π/4−0.32) > 0.448, so the u-length of I is D sin(ϑ_2−ϑ_1)/(sin ϑ_1 sin ϑ_2) ≤ 2εD/0.3167 < 6.32εD. The product is < 12.7dε². ∎

**7.6 Proof of (c).** Let ε ≤ min(0.16,(1000d)^{−1/2}). Ψ(r) = 1−δ(1−r)−10(1−r)² is continuous and increasing on (0,1], and Ψ(1−t) < 0 for t > 0.32. By Lemma 4 it suffices to prove (7.1) for this Ψ, and only for t ≤ 0.32. So consider ν = w dt on a segment I = [0,ℓ], w as in 7.5, ν(I) = 1, B ⊂ A ⊂ I compact with (4.2), C = I∖A, t = 1−ν(B) ≤ 0.32. By (7.2), θ_* ≤ 0.0127.
Let J be a component of I∖B with endpoints c < d and E(J) = ν(C∩J)−δν(J).
*(1)* If c ∈ B, then E(J) ≤ δ∫_J(y−c)(w')_+dy; if d ∈ B, then E(J) ≤ δ∫_J(d−y)(w')_−dy. Indeed, for c ∈ B let G(y) = |C∩[c,y]|−δ(y−c); then −δ(y−c) ≤ G ≤ 0 and E(J) = ∫_Jw dG = w(d)G(d)−∫_JGw'dy ≤ ∫_J|G|(w')_+dy (w is a C¹ function on [0,ℓ] because N ≥ 2).
*(2)* ν(B) ≥ 1−t is divided between the two sides of J; so, by symmetry, we may assume c ∈ B and ν([0,c]) ≥ β_0 := (1−t)/2. (If J is an end component, all of B lies on one side and the endpoint of J on this side is in B.) If r ∈ J and φ'(r) = k > 0, then (7.2) gives β_0 ≤ ν([0,r]) ≤ w(r)e^{θ_*}∫_0^∞e^{−kv}dv = e^{θ_*}w(r)/k. So with λ := e^{θ_*}/β_0,
 w'(r) ≤ λw(r)² for all r ∈ J (trivially where w' ≤ 0). (7.3)
*(3)* By (7.3), (1/w)' ≥ −λ on J, so 1/w(r) ≤ 1/w(y)+λ(y−r) for c < r < y, and ν((c,y)) ≥ λ^{−1}log(1+λ(y−c)w(y)). Hence (y−c)w(y) ≤ ν((c,y))·(e^{x_J}−1)/x_J, x_J = λν(J). With (1) and (7.3)
 E(J) ≤ δλ∫_J(y−c)w(y)²dy ≤ δλ((e^{x_J}−1)/x_J)∫_Jν((c,y))w(y)dy = δλ((e^{x_J}−1)/x_J)ν(J)²/2.
For t ≤ 0.32: λ ≤ 2e^{0.0127}/0.68 < 2.98, x_J ≤ 0.954, (e^{x_J}−1)/x_J < 1.674, so E(J) ≤ 2.5δν(J)².
*(4)* Summation over J gives ν(C) ≤ δt+2.5δΣν(J)² ≤ δt+2.5δt² ≤ δt+10t², which is (7.1). ∎ (c) is proved.

**7.7 Proof of (d).** Let δ and G be as in (d). Choose τ ∈ (0,1) with G(1−t) ≤ 1−δt−10t² for 0 < t < τ, and let g_τ = sup{G(r)r^{−δ} : 0 < r ≤ 1−τ} < 1. Let ε be so small that ε ≤ min(0.16,(1000d)^{−1/2}) and (cos ε)^d ≥ g_τ. Put r = μ^ε_m(A_δ)/μ^ε_m(K) ∈ (0,1]. If r ≤ 1−τ, (a) with k = 1 gives μ^ε_m(A)/μ^ε_m(K) ≥ (cos ε)^dr^δ ≥ g_τr^δ ≥ G(r). If r = 1−t, 0 < t < τ, (c) gives ≥ 1−δt−10t² ≥ G(r). If r = 1, the quotient is 1 ≥ G(1). The choice of ε does not depend on m, K, A.
Example G(r) = r^{δ'}, δ' > δ: sup_{r ≤ 1−τ}r^{δ'−δ} = (1−τ)^{δ'−δ} < 1, and (1−t)^{δ'} ≤ 1−δ't ≤ 1−δt−10t² for t ≤ (δ'−δ)/10. ∎

---
## 8. Theorem 2' (PROVED, level 1)

Let p ∈ L¹_loc(Γ) and let (S) hold for one δ and for caps.
**8.1** As in 6.1 (now p may vanish): for a convex body K ⊂ Γ and affine g, F(s) = μ(K∩{g ≤ s}), the function F^{1/α} is concave on [s_0,max_K g], s_0 = inf{s : F(s) > 0}. The proof of 6.2 at a Lebesgue point x_0 with p(x_0) > 0 gives α ≥ n.
**8.2 n = 1.** On each half-line contained in Γ, p = c|x|^{α−1} a.e. (homogeneity), α ≥ 1. This is log-concave if Γ is a half-line, or if Γ = R and p = 0 a.e. on one side. Let Γ = R and p = c_±|x|^{α−1} for ±x > 0, c_± > 0. For K = [−1,1] and g = x, (F^{1/α})' = α^{−1}F^{1/α−1}p must be nonincreasing on (−1,1). If α > 1 it tends to 0 at 0 and is positive afterwards: impossible. If α = 1, (F)' = p gives c_+ ≤ c_−, and g = −x gives c_− ≤ c_+. So p is constant.
**8.3 Cross-section.** Let n ≥ 2 (so α ≥ 2) and first Γ ≠ R^n. By separation Γ ⊂ {ξ·e > 0} for some unit vector e. Let Π = Γ∩{ξ·e = 1}, an open convex set of dimension n−1. Write ξ = rη, r = ξ·e, η ∈ Π. For E_0 ⊂ Π relatively compact, the measure (a,b] ↦ μ({rη : a < r ≤ b, η ∈ E_0}) on (0,∞) is homogeneous of degree α and locally finite, so it is m(E_0)r^{α−1}dr. Hence μ = r^{α−1}dr⊗m, and m = p_Πdη with p_Π ∈ L¹_loc(Π), since μ is absolutely continuous. As dξ = r^{n−1}dr dη, p(rη) = r^{α−n}p_Π(η) a.e.
Let P_0, P_1 ⊂ Π be convex bodies (of dimension n−1), V(τ) = m((1−τ)P_0+τP_1), 0 ≤ τ ≤ 1; V is continuous. For T > 1 the set K_T = {ξ : 1 ≤ ξ·e ≤ T, ξ ∈ (ξ·e−1)P_0+P_1} is a convex body in Γ, and its section at height r is r((1−1/r)P_0+(1/r)P_1). So μ(K_T∩{ξ·e ≤ s}) = F(s) := ∫_1^sr^{α−1}V(1/r)dr.
Let V(0) > 0. By 8.1 (T → ∞), G = (αF/V(0))^{1/α} is concave on [s_0,∞), and G(s)/s → 1, since V is continuous at 0. So G' ≥ 1 on (s_0,∞), i.e. s^{α−1}V(1/s) ≥ α^{1−1/α}V(0)^{1/α}F(s)^{1−1/α}; for s ≤ s_0 this is trivial. With τ = 1/s:
 V(τ) ≥ V(0)^{1/α}[ατ^α∫_τ^1V(τ')τ'^{−α−1}dτ']^{1−1/α}, 0 < τ ≤ 1. (8.1)
(8.1) is trivial if V(0) = 0. Replacing P_0,P_1 by intermediate bodies we get for all τ_0,τ_1 ∈ [0,1] (in any order) and 0 < u ≤ 1
 V(τ_0+u(τ_1−τ_0)) ≥ V(τ_0)^{1/α}[αu^α∫_u^1V(τ_0+u'(τ_1−τ_0))u'^{−α−1}du']^{1−1/α}. (8.2)

**Lemma 5.** If V : [0,1] → [0,∞) is continuous, V(0), V(1) > 0, α ≥ 2 and (8.2) holds, then V^{1/(α−1)} is concave.
Proof. V > 0 on [0,1] by (8.1), as V > 0 near 1. Let f = V^{1/(α−1)} and suppose that f is not concave. Then there are c < d and an affine l with f = l at c, d and f < l in (c,d). For small C > 0 the function f−l−(C/2)(τ−c)(τ−d) is 0 at c, d and still has a negative minimum, at some τ_* ∈ (c,d). So with a parabola Q, Q'' = C > 0:
 f ≥ Q on [c,d], f(τ_*) = Q(τ_*) > 0. (8.3)
Fix h > 0 with [τ_*−h,τ_*+h] ⊂ [c,d] and Q > 0 there, and put Λ(v) = Q(τ_*+vh)^{α−1}, |v| ≤ 1, a smooth positive function. Use (8.2) with τ_0 = τ_*−uh, τ_1 = τ_0+h. On the left side V(τ_*) = Λ(0); on the right side V ≥ Λ by (8.3). So for 0 < u < 1
 Λ(0) ≥ Λ(−u)^{1/α}[αu^α∫_u^1Λ(u'−u)u'^{−α−1}du']^{1−1/α}. (8.4)
Let Λ(v)/Λ(0) = 1+c_1v+½c_2v²+O(v³). The moments of v = u'−u with respect to αu^αu'^{−α−1}du' on (u,1) are, as u → 0,
 order 0: 1−u^α; order 1: u/(α−1)+O(u^α+u²·1_{α=2}); order 2: 2u²/((α−1)(α−2))+o(u²) if α > 2, and 2u²log(1/u)+O(u²) if α = 2; order 3: o(u²) if α > 2, O(u²) if α = 2.
For α > 2 the logarithm of the right side of (8.4) minus log Λ(0) is
 (1/α)(−c_1u+½c_2u²−½c_1²u²)+(1−1/α)(c_1u/(α−1)+c_2u²/((α−1)(α−2))−c_1²u²/(2(α−1)²))+o(u²) = ½(c_2/(α−2)−c_1²/(α−1))u²+o(u²).
So (8.4) gives c_2 ≤ ((α−2)/(α−1))c_1², which means (Λ^{1/(α−1)})''(0) ≤ 0. But Λ^{1/(α−1)}(v) = Q(τ_*+vh) has second derivative Ch² > 0: contradiction. For α = 2 the same logarithm is ½c_2u²log(1/u)+O(u²), so c_2 ≤ 0, while Λ = Q(τ_*+vh) has c_2 > 0: contradiction. ∎

**8.4 The density on Π.** By Lemma 5 and induction, for convex bodies P_0,…,P_k ⊂ Π with m(P_i) > 0 and weights λ_i > 0, Σλ_i = 1,
 m(Σλ_iP_i)^{1/(α−1)} ≥ Σλ_im(P_i)^{1/(α−1)}. (8.5)
Let E be the set of Lebesgue points of p_Π with p_Π > 0. Let η_i ∈ E and let η = Σλ_iη_i be a Lebesgue point. Take balls P_i = B(η_i,εσ_i) in the hyperplane, divide by a power of ε and let ε → 0: with σ = Σλ_iσ_i,
 (p_Π(η)σ^{n−1})^{1/(α−1)} ≥ Σλ_i(p_Π(η_i)σ_i^{n−1})^{1/(α−1)} for all σ_i > 0. (8.6)
Let β = α−n, Π_0 = interior of conv E. (E has positive measure, so Π_0 ≠ ∅.) Almost every point of Π∖Π_0 is not in E, so p_Π = 0 a.e. there.
*β > 0.* σ_i = p_Π(η_i)^{1/β} gives p_Π(η)^{1/β} ≥ Σλ_ip_Π(η_i)^{1/β}. Let q̂ be the supremum of Σλ_ip_Π(η_i)^{1/β} over all representations η = Σλ_iη_i with η_i ∈ E; q̂ is concave on conv E. For a.e. η ∈ Π_0 (every Lebesgue point) p_Π(η)^{1/β} ≥ q̂(η) > 0, so η ∈ E and p_Π(η)^{1/β} = q̂(η). In particular q̂ is finite a.e., hence finite on Π_0. So p_Π^{1/β} = q̂·1_{Π_0} a.e.
Then a version of p on Γ is ((ξ·e)q̂(ξ/(ξ·e)))^β on the convex cone over Π_0 and 0 elsewhere. The function (ξ·e)q̂(ξ/(ξ·e)) is concave (perspective of a concave function), so this version is log-concave.
*β = 0.* In (8.6), α−1 = n−1; σ_1 → ∞ with the other σ_i fixed gives p_Π(η) ≥ p_Π(η_1) whenever η = Σλ_iη_i, λ_1 > 0. For a Lebesgue point η ∈ Π_0 and any η_1 ∈ E, the point (η−λ_1η_1)/(1−λ_1) lies in Π_0 ⊂ conv E for small λ_1 > 0, so p_Π(η) ≥ p_Π(η_1) > 0. Hence p_Π is a.e. equal to a constant c on Π_0, and p = c on the convex cone over Π_0, p = 0 elsewhere (a.e.): log-concave.

**8.5 Γ = R^n, n ≥ 2.** For every e ≠ 0, 8.3 and 8.4 apply to the restriction of μ to the cone {ξ·e > 0} (if this restriction is 0, put W_e = ∞). So −log p is a.e. equal to a lower semicontinuous convex function W_e : {ξ·e > 0} → (−∞,∞]. On overlaps they coincide (lower semicontinuous convex functions which agree a.e. on an open convex set are equal), so they define W on R^n∖{0}; put W(0) = liminf_{ξ→0}W(ξ). A segment that does not contain 0 lies in some {ξ·e > 0}, so W is convex on it. If 0 ∈ [ξ_0,ξ_1], approximate ξ_0, ξ_1 (where W < ∞) by ξ_0^j, ξ_1^j with W(ξ_i^j) → W(ξ_i) and 0 ∉ [ξ_0^j,ξ_1^j], and use lower semicontinuity. So W is convex (W(0) = −∞ is impossible, since then W = −∞ on a set of positive measure), and e^{−W} is a log-concave version of p. ∎

---
## 9. Theorem 4 (PROVED, level 1)

**(i) ⇒ (ii), (iv).** If p has a log-concave version, the measures μ_{k,m} on Ω^k×R^m have log-concave densities, and (1.2) gives (D) for all δ_0, all A, and (D*) with c_N = 1, δ' = δ_0. **(ii) ⇒ (iii)** is trivial.

**(iii) ⇒ (i) and (iv) ⇒ (i).** By Lemma 1 (stated and proved for general Ω), log μ((1−t)P+tQ) is concave in t ∈ [0,1] for all convex bodies P,Q ⊂ Ω. For r > 0 let Ω_r = {x ∈ Ω : dist(x,∂Ω) > r} (convex, open) and W_r(x) = −log(μ(B(x,r))/|B(x,r)|) ∈ (−∞,∞], x ∈ Ω_r. With P = B(x,r), Q = B(y,r), (1−t)P+tQ = B((1−t)x+ty,r), so W_r is convex. By Lebesgue's theorem W_r → −log p a.e. as r → 0. Let r_k ↓ 0 and W = limsup_k W_{r_k} on Ω. A limes superior of convex functions is convex, and W = −log p a.e. If W(x_0) = −∞ for some x_0, then W((x_0+y)/2) = −∞ for all y with W(y) < ∞; the set of these y has positive measure because μ ≠ 0, so p = ∞ on a set of positive measure, which is false. So W : Ω → (−∞,∞] is convex and e^{−W} is a log-concave version of p.

**(v).** Let Ω = Γ be a cone and μ homogeneous of degree α.
(i) ⇒ (v): μ_m is homogeneous of degree α+m on the cone Γ×R^m, and (μ_m)_{m'} = μ_{m+m'}. By (i) ⇒ (ii), (D) holds for μ_m in the role of μ. Theorem 1 gives (S) for μ_m with the exponent 1/(α+m).
(v) ⇒ (ii): Let K ⊂ Γ×R^m be a convex body, A ⊂ K, μ_m(A_δ) > 0. For M ≥ 1 let K' = K×[0,1]^M, A' = A×[0,1]^M. A segment in K' projects to a segment in K (or to a point) with the same proportion outside A' and A; so A'_δ = A_δ×[0,1]^M. (S) for μ_{m+M} gives with ϵ = 1/(α+m+M)
 μ_m(A) ≥ (δμ_m(A_δ)^ϵ+(1−δ)μ_m(K)^ϵ)^{1/ϵ} → μ_m(A_δ)^δμ_m(K)^{1−δ} as M → ∞.
This is (D) for all δ and all A. ∎

---
## 10. Theorem 3 (b) (PROVED, level 1)

**Lemma 6.** Let ν = e^φdt on a segment I of length ℓ, φ ∈ C¹(I), |φ'|ℓ ≤ 1/4 on I. Then ν(A) ≥ ν(B)^δν(I)^{1−δ} for all Borel A ⊂ I and compact B ⊂ A with (4.2), 0 < δ < 1.
Proof. Let ℓ = 1, ν(I) = 1, κ = 1/4, w = e^φ; so e^{−κ} ≤ w ≤ e^κ, |w'| ≤ κw. Let C = I∖A, t = 1−ν(B). Let J be a component of I∖B, L = |J|, and let one endpoint, say the left one c, belong to B (otherwise reflect); d is the other endpoint. As in 7.6 (1), G(y) = |C∩[c,y]|−δ(y−c) ≤ 0, G ≥ −δ(y−c), and ν(C∩J)−δν(J) = w(d)G(d)−∫_JGw'dy. Let g_0 = |G(d)|. G has slope ≤ 1−δ, so |G(y)| ≤ min{δ(y−c), g_0+(1−δ)(d−y)}, and
 ∫_J|G|dy ≤ g_0L+∫_0^Lmin{δv,(1−δ)(L−v)}dv = g_0L+½δ(1−δ)L².
Hence ν(C∩J)−δν(J) ≤ −w(d)g_0+κe^κ(g_0L+½δ(1−δ)L²) ≤ ½δ(1−δ)κe^κL², because κe^κL ≤ κe^κ < e^{−κ} ≤ w(d). As ν(J) ≥ e^{−κ}L and κe^{3κ} < 0.53,
 ν(C∩J) ≤ δν(J)+½δ(1−δ)ν(J)².
Summation gives ν(A) ≥ 1−δt−½δ(1−δ)t². On the other hand (1−t)^δ = 1−δt−½δ(1−δ)t²−Σ_{k≥3}c_kt^k with c_k > 0. So ν(A) ≥ (1−t)^δ. ∎

**Proof of (b).** Let n+m = N ≤ M and ε ≤ (250(1+d))^{−1}M^{−1/2}; so ε < 0.003. By Lemma 4 with Ψ(r) = r^δ it suffices to prove (7.1) for ν = e^φdt, e^φ = qρ^{N−1}, on a segment I. If φ is concave, (1.2) in dimension one does it, since B' ⊂ A'_δ relative to I. Otherwise φ'' > 0 at some interior point. Use the parameter u of 7.5 (the case of constant x(t) or of a line through 0 gives concave φ). At this point u_0
 (N−1)(ρ'/ρ)²(u_0) < φ_q''(u_0) ≤ d/D², |u_0| < D.
As in 7.5, ϑ runs over an interval of length < 2ε < 0.006 which contains a point of (π/4,3π/4), so sin ϑ_1 sin ϑ_2 > 0.497 and the u-length of I is Δ ≤ 2εD/0.497 < 4.03εD. Write ρ(u) = ρ(u_0)(1+μ_1(u−u_0)), |μ_1| < (d/(N−1))^{1/2}/D. Then |μ_1|Δ ≤ 4.03εd^{1/2} < 0.006 (as ε ≤ (250·2^{1/2}(1+d))^{−1} and d^{1/2} ≤ (1+d)/2), so |ρ'/ρ| ≤ 1.01|μ_1| on I. Also |φ_q'| ≤ d/(2D). Hence on I
 |φ'|Δ ≤ 4.03ε(1.01(d(N−1))^{1/2}+d/2) ≤ 4.1εM^{1/2}(d^{1/2}+d/2) ≤ 4.1εM^{1/2}(1+d) ≤ 4.1/250 < 1/4
(d^{1/2}+d/2 ≤ (1+d)/2+d/2 ≤ 1+d). Lemma 6 (invariant under affine changes of the parameter) gives (7.1) with Ψ(r) = r^δ. ∎ (The same computation works with 25 in place of 250.)

---
## 11. Proposition 3 (PROVED, level 1), with c_d = (250(1+d))^{−2}, C_d = 1+256/d

**True for N ≤ c_dε^{−2}.** Then ε ≤ (250(1+d))^{−1}N^{−1/2}, and (b) with M = N applies.

**False for N ≥ C_dε^{−2}log²(1/ε).** Let L = log(1/ε) ≥ 1, b = 8L/ε, a = ε/2; the assumption gives N−1 ≥ 256L²/(dε²) = 4b²/d. Put ρ(u) = 1+bu/(N−1), |u| ≤ a; |bu/(N−1)| ≤ da/(4b) = dε²/(64L). Let
 f(u) = (d/2)log(1+u²)+(N−1)log ρ(u), F(s) = ∫_{−a}^se^{f(u)}du, −a ≤ s ≤ a.
Then f(0) = 0, f'(0) = b and f''(u) = d(1−u²)/(1+u²)²−(b²/(N−1))ρ(u)^{−2} ≥ d(1−u²)/(1+u²)²−(d/4)ρ(u)^{−2} ≥ d/2 for |u| ≤ a, if ε ≤ ε_2(d). So f(−r) ≥ −br+(d/4)r² for 0 ≤ r ≤ a. With X = ba = 4L, e^{−X} = ε⁴ and ∫_0^Xv²e^{−v}dv ≥ 1,
 bF(0) ≥ b∫_0^ae^{−br}(1+(d/4)r²)dr ≥ 1−ε⁴+d/(4b²) = 1−ε⁴+dε²/(256L²) > 1 if ε ≤ ε_2(d).
Since F'(0) = 1, F''(0) = b, F(0)²(log F)''(0) = bF(0)−1 > 0: log F is not concave on (−a,a).
Fix δ ∈ (0,1). If F(δs+(1−δ)H) ≥ F(s)^δF(H)^{1−δ} held for all −a < s < H < a, log F would be concave (component argument of 6.1). So there are s < H with
 F(δs+(1−δ)H) < F(s)^δF(H)^{1−δ}. (11.1)
Let K_η = {(x,y) ∈ R^n×R^m : x = (1+v_1,u,v_2,…,v_{n−1}), −a ≤ u ≤ H, |(v,y)| ≤ ηρ(u)}, a convex body in R^N, since ρ is affine and positive. For small η it lies in Γ_ε×R^m, because the points (1,u,0,…,0), |u| ≤ ε/2, make an angle < ε with e_1. As η → 0,
 η^{1−N}μ^ε_m(K_η∩{u ≤ s'}) → κ_{N−1}∫_{−a}^{s'}(1+u²)^{d/2}ρ(u)^{N−1}du = κ_{N−1}F(s') uniformly in s'.
So for small η, (11.1) and (1.1) show that the cap A = K_η∩{u ≤ δs+(1−δ)H}, with A_δ = K_η∩{u ≤ s}, violates μ^ε_m(A) ≥ μ^ε_m(A_δ)^δμ^ε_m(K_η)^{1−δ}. ∎

Finished: 2026-12-30 11:55 PST. Level 1 throughout: no hints were requested or received.
