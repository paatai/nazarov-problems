Curated by Paata Ivanisvili

# N104, text S (dimension n ≥ 2): hostile audit, final version

30 December 2026, final report started 01:45 PT. Audited: `n104_S_audit_version_3.md` (md5 9b5556031afbf7728d8e6db292ab3e6d), the frozen final text. Versions 1 and 2 were derived line by line before (log: `n104_S_audit_code/log_versions_1_to_3.md`); Sections 0–6 of version 3 are the text of version 2 plus the differences listed in Section 3. No blind report was opened.

## 1. Verdict for version 3

| Claim | Verdict |
|---|---|
| Theorem 1(a) (segments suffice) | VALID |
| Theorem 1(b) (one set A₁ satisfies the conclusions of all instances that are not w-degenerate), with "full" instances and any δ′ | VALID |
| Proposition 7, Lemmas 1–6 | VALID; Lemma 6 and the second case do not use degeneracy anywhere |
| Theorem 2 (finite families, several copies, every δ′ ∈ (0,1)) | VALID as stated (M′ relatively closed) |
| Remark on n = 1 | VALID |
| 7.5 (list of what is not covered) and the sentences on the scope in 0.1, 7.2, 7.4, 7.6 | TO BE FIXED (texts in Section 2) |

**Whole text: VALID WITH FIXES.** No fatal issue. All fixes concern the description of the scope; no proof of a stated theorem changes.

## 2. Fixes with complete text

**Fix 1 (to be fixed): replacement for 7.5.** The entry (δ) of version 3 is unclear ("depend on A in a way that is not certified by (0.1)"), "fixed sets" in (γ) hides that nothing may be added over K∖C, and maps that are not affine are not named, although the derivation for n = 1 on the sheet uses one. Proposed text:

> **7.5. What is not covered.**
> (α) Infinite families with several copies of A. (Products are covered: let A′ = A′₁×…×A′_m, μ′ = μ′₁⊗…⊗μ′_m with instances (K′_i, μ′_i, P_i, D′_i, δ′) of 0.3. Let C′ ⊂ (A′)_{δ′} for all A ∈ 𝒜, C′ compact without loss of generality, and let C′_i be its projections. Then C′_i ⊂ (A′_i)_{δ′}, because one can move the i-th coordinate alone, and μ′(A′) = ∏μ′_i(A′_i) ≥ ∏μ′_i(C′_i)^{δ′} ≥ μ′(C′)^{δ′} follows from the m single conclusions. So Theorem 1(b) covers such products for all m together, if the factors are not w-degenerate on T, for example the powers A^m ⊂ K^m with the uniform measure.)
> (β) Infinite families with δ′ → 0 in which a part M′ of the outside of K is neither used nor added. (Finite families as in (α) and (β) are covered by Theorem 2.)
> (γ) Sets A′ that are built from A in another way. In particular:
> – *Fixed sets that are added over K∖C.* In 0.3 the added set D′ does not meet P^{−1}(K∖C). A set such as A′ = A∪D with a fixed D ⊂ K∖C is not covered by Theorem 1(b): the image of μ′ restricted to K′∖D need not be log-concave. The same holds for fixed sets that are removed over K. For finite families there is no such gap: Theorem 2 remains true for A′ = D∪(K′∖Q(K∖A)) with a relatively closed set D ⊂ K′ (Remark after 6.4).
> – Unions of several preimages of A.
> – Sets derived from A, for instance A_{δ₁} in the place of A (iteration of A ↦ A_δ).
> – Preimages under maps that are not affine: K is cut along a hyperplane and a cylinder is inserted (for n = 1 this is a derivation of (1.3)), or a cone over K with P(y,t) = y/t.
> (δ) *Cores that depend on A.* In 0.3 and 0.4 one set C′ has to lie in (A′)_{δ′} for every A ∈ 𝒜. A derivation that chooses for each A its own set C′(A) ⊂ (A′)_{δ′}, for instance the true core (A′)_{δ′}, is not covered. The proof does not extend to it, because Proposition 7 is false for such cores. *Example.* Let v be a unit vector with v₁ > cos θ₀, U a small ball around 0 in v^⊥, 0 < ℓ ≤ 1−u, κ > 0, G(h+tv) := (u²−|h|²)^{1/2}+ℓ−t, K′ := {h+tv: h ∈ U, G(h+tv) > 0}, μ′ with the density const·e^{κt}, P = id, D′ = K′∖K. This instance is full and, for small w, not w-degenerate on a ball T ⊂ K′∩Ω. G is concave and positive on K′, so K′∖A₀′ = {G ≤ ℓ}, (A₀′)_{δ′} = {G ≥ ℓ/δ′} and μ′(A₀′) = e^{−κℓ} = μ′((A₀′)_{δ′})^{δ′}. With the true core of A₀ in the place of C′ we get ν(B₀) = β: no term ην(T) is left. (The inequality (1.2) with the true core holds for every Borel set, also for A₁. A derivation of this kind has to use further information on the true cores; the theorems say nothing about it.)
> (ε) Proofs that use the definition of A_δ outside of (1.1), (1.2). Such proofs exist (localization).
> In the class 7.4 the inequalities (1.1), (1.2) contribute nothing to (1.3), unless some instances look on T like segments.

*Check of the example.* If G(x) ≥ ℓ/δ′ and y ∈ K′, then G((1−θ)x+θy) > (1−θ)ℓ/δ′ ≥ ℓ for 0 < θ ≤ 1−δ′. If ℓ < G(x) < ℓ/δ′, the segment from x to the boundary in the direction v has in {G ≤ ℓ} the share ℓ/G(x) > δ′. On each line h+ℝv the shares of {G > ℓ}, {G ≥ ℓ/δ′} are e^{−κℓ}, e^{−κℓ/δ′}. Brute force in the plane agrees (`core_depending_on_A.py`); there the core reaches the radius 0.50 > s = 0.30, so it is not certified for all A ∈ 𝒜.

**Fix 2 (to be fixed): remark after 6.4.** In 0.4 the set M′ is relatively closed, in 0.3 it is an arbitrary Borel set outside of P^{−1}(K). If nothing is added, M′ = K′∖P^{−1}(K) is open. So as written Theorem 2 does not contain all finite families of instances of 0.3 (version 3 says in 7.5 "if M′ is closed"). The condition is not needed there, and the proof also covers added sets D. Proposed text:

> **Remark (two extensions of Theorem 2).** (a) *M′ need not be closed.* This was used only to see that O_j is open and that y₁ ∉ U. If m = 1 and M′ ⊂ K′∖P₁^{−1}(K), as in 0.3, then O₁ = K′∩P₁^{−1}(Ω) is open for every Borel set M′, and an open set U that is disjoint from Q(B₀) contains no point of [y₁,i₊), because almost all points of (y₁,i₊) belong to Q(B₀). So Theorem 2 contains all finite families of instances of 0.3. In general it is enough that cl M′∖M′ (closure in K′) is a μ′-null set: replace O_j by O_j∖cl M′.
> (b) *Fixed sets that are added everywhere.* Let D ⊂ K′ be relatively closed, A′ := D∪(K′∖Q(K∖A)), Q_D(B) := Q(B)∖D, so K′∖A′ = Q_D(K∖A). Theorem 2 holds with Q_D in the place of Q. In the proof put O_j := (K′∩P_j^{−1}(Ω))∖(Q(B₀)∪D), an open set, and change three places. 6.1, b′ = 1: by (3.1) the sets P_j^{−1}(B(x,ε))∖D are null sets of μ′. 6.3, P_j = x on J: for A = K∖B(x,ε) the set Q_D(K∖A)∩I_J = I_J∖D contains Q_D(B₀)∩I_J and a neighbourhood of x′ in I_J, so its ν_J-measure is > β°. 6.4: U is disjoint from D; so for t ∈ 𝒞∩U and K∖A = B(P_j(t),ε) all points of I_J near t belong to Q_D(K∖A), which contradicts the core condition as before.

**Fix 3 (to be fixed): last sentence of 0.1.** "Nothing of this kind works here" is more than the theorems say (infinite families with several copies, cores that depend on A). Proposed text:

> We show that for n ≥ 2 this is impossible if (1.2) is applied finitely many times (Theorem 2), or infinitely many times to bodies and measures that do not look like segments (Theorem 1(b)). One may use all dimensions, all log-concave measures, enlargements, restrictions, liftings, other values of δ, in Theorem 2 also several copies of A, and the definition of A_δ on all segments in order to find points of the new cores; these points have to be found for all sets A with C ⊂ A_δ at the same time (0.3). What is not covered is listed in 7.5.

**Fix 4 (to be fixed): 7.2, last sentence.** Proposed text: "*Dilation, n ≥ 2:* neither one instance, nor finitely many (Theorem 2), nor infinitely many with one copy of A that stay away from segments (Theorem 1(b); if M′ ≠ ∅, with δ′ bounded from below) even exclude the simple set A₀∖B(x,ε)."

**Fix 5 (useful addition): 7.4.** After "any way to combine their conclusions" insert: "An instance may be chosen after A, for example with parameters that depend on |A| as for Brunn–Minkowski, if its core is certified for all of 𝒜; conclusions of other instances may be used to certify it, because they hold for all A ∈ 𝒜. Any theorem that holds for all Borel sets may be used as well, because A₁ is a Borel set. Limits of instances (for example R → ∞) are covered by Theorem 1(b), because A₁ satisfies every inequality of the sequence; Theorem 2 is about finite families and does not cover limits."

**Fix 6 (to be fixed): 7.6.** (i) `paper/dilation-lifting` treats more than averages over liftings: for n = 1 and one gap it has guaranteed cores, own parameters δ′ and extensions of the measure (Theorem C there with the remarks on extensions). Proposed: "`paper/dilation-lifting`: averages of (1.2) over liftings, and for n = 1 and one gap also certified cores, other δ′ and extensions; here bodies in all dimensions, added sets and several copies." (ii) The first text of this target does not treat "a smaller class of operations" in the sense of 0.3. It proves (1.1) ⇒ (1.3), by localization, for a class of operations A ↦ A^♭ whose largest member is A ↦ A_δ. Proposed: "The first text of this target proves the implication from (1.1) to (1.3) for a class of operations A ↦ A^♭ by localization; it has no negative statement about derivations that use the definition of A_δ."

**Cosmetic.** Status line: "not audited" is out of date. Proposition 7, type (L): the good needle meets B(x_i,r)∩T in a set of positive λ_J-measure; "J_k^2∩K′_k" means the interval I_J of J = J_k^2. After (5.2) one can say that (5.2) holds for all instances and that "full" is used only in Lemma 6 (B = I∩[u_k,e_k]).

## 3. What was checked

### 3.1. The difference between versions 2 and 3

| Step | What I checked | Result |
|---|---|---|
| 0.4, "full", new definition of w-degenerate | M′ = ∅ for every K′ ⊂ K and for K′ ⊃ K with everything added; not full: δ′ ≥ w as before | consistent with Section 5 |
| Lemma 2(ii), g ≤ 4ε∫_Wk | e^{−t₀}(1−e^{−g}) = E ≤ eεe^{−t₀}min(1,∫_Wk), eε < 0.28, −log(1−x) ≤ 1.17x for x ≤ 0.28; gives 3.2ε∫_Wk | OK |
| Lemma 5(a), new order | tangent case: q_k−p_k → 0; h, u_k → uω, e_k → ω also in this case | OK |
| Lemma 6, lower bound ε₀ | for t ∈ 𝒞, x ∈ I∩T: min(ε₀,\|t−x\|) ≤ δ′\|t−x\|; the minimum is not \|t−x\|, because δ′ < 1 and t ∉ K∖C | OK |
| Lemma 6, B = I∩[u_k,e_k] | only here "full" is used | OK |
| Lemma 6, (L) | a ≤ z_k; W = (p_k,min(q_k,z₀)), λ(W) ≥ λ(T)/2, so Lemma 2 with 2ε_k; z₀ ≤ u_k: ε₀k(p_k) ≤ g ≤ 8ε_kk(p_k), impossible; z₀ > u_k: k ≤ k(p_k) on B | OK |
| Lemma 6, (R) | c > e_k, so [u_k,e_k] ⊂ (z₀,c); k^♯ nondecreasing; division by k^♯(e_k) > 0 | OK |
| (5.2) | core condition in K′ (not only on the needle) for points of C′, then t_i → t with Fatou for the open set int B₀; P affine keeps the shares | OK, true for all instances |
| Second case, (R) | needs one point y′_k ∈ K′_k with Py′_k ∈ T∖L_k^w; it exists because ν_k(T∖L_k^w) ≥ wν_k(T) > 0; limit of δ′_k\|Pt_k−v_k\| is ≤ 1−u; a chord of the shell of length ≤ 1−u in the direction ω is radial | OK |
| Second case, (L) | two good needles near x₁, x₂ ∈ supp ρ (this uses that ρ is not carried by a line); v = (u+ℓ₂)ω₂ is a limit of points of the second needle; the segment from v in the direction −ω₁ stays in the cone for small α₁ and meets \|x\| = u after r₂ > ℓ₂; (5.2) gives r₂ ≤ ℓ₁; symmetric | OK |
| 7.3–7.6 | see Section 2 | fixes |

### 3.2. The common parts (versions 2 and 3)

| Step | Result of the new derivation |
|---|---|
| 0.2, 0.3, (0.3), (0.4) | OK. K′∖A′ is the disjoint union of M′ and K′∩P^{−1}(K∖A), because D′ does not meet P^{−1}(K∖C) |
| n = 1 (one exponential instance) | OK, M′ = ∅, β = ν(B₀) |
| Lemma 1, (1.4), (1.6), Lemma 2(i), (iii), (1.7) | OK; τ_q ≤ 1−t₀ because (1−e^{−1/2})² = 0.154 > 1/10 |
| Lemma 3 (dim E = 0, 1) | OK: pencil of hyperplanes, martingales for 1_{C′} and countably many continuous functions, dim Z_∞ ≤ 1, densities on the fibres |
| Section 2, (2.1) | OK; the null set of needles does not depend on A; no Dirac needles over T, because β° < 1 |
| Lemma 4 | OK: \|Θ\| ≥ δ and Θ ⊂ [1−δ,1], the chord is reached at 1−δ, equality in the triangle inequality |
| Lemma 5(b)–(d) | OK; δ′ ≥ w is used in (c), in C = 4/(wh) and for b → 1 in Case 3 |
| Proposition 7, first case, (5.1) | OK: Markov, Σ closed, ρ(∂T) = 0, 0 ∈ H, log-convex = strictly log-concave |
| Proof of (b), (a) | OK: atoms are excluded by Borell's theorem; (a): superposition by polar coordinates, t^{n−1} nondecreasing. (Lyapunov's theorem was used only in version 1; the single set A₁ replaces it) |
| 6.1–6.4 | OK: superadditivity is strict, R = E = 0, r = 0; at most 2m points on the sphere \|x\| = u; the plane P_j(G) contains 0; ye^{−V} against a mixture of exponentials |

## 4. Decisive points

**4.1. Lemma 6 and the second case, own derivation.** Let δ′_k → 0 and all instances full. (i) *No core point is near T.* The ball test gives δ′|t−x| ≥ ε₀ for t ∈ 𝒞, x ∈ T on the same needle. (ii) *On a good needle the core point next to T is as near as the shell allows.* If it lies on the left (t = a), then g = δ′∫_a^{z₀}k−∫_{B∩(a,z₀)}k is at most 8ε_kk(p_k) and at least (δ′(p_k−a)−|B∩(a,z₀)|)k(p_k). So δ′(p_k−a) is at most the length of B₀ on this needle, up to 8ε_k. In the same way on the right, with e_k−u_k → 1−u. (iii) *But the core condition is a condition in all of K′.* From t, at a distance of order 1/δ′_k, all points of K′ over bounded sets are seen in the same direction ∓ω. A line parallel to ω crosses the shell u ≤ |x| ≤ 1 in a length > 1−u, if it does not pass through 0. So a second point of K′ over T, away from the needle, contradicts a core on the right. For a core on the left the second good needle, with another limit direction ω₂, contains points over the shell up to |x| = u+ℓ₂. Seen from the core of the first needle this part of the shell has a length r₂ > ℓ₂, and r₂ ≤ ℓ₁; so ℓ₂ < ℓ₁, and by symmetry ℓ₁ < ℓ₂. ∎
Degeneracy is not used. What is used of "not w-degenerate" is only ν_k(T∖L^w) > 0 on the right and "supp ρ is not contained in a line" on the left. My example F1 (N = 1) has no second point, so there is no contradiction with it.
*Numerics* (`small_delta.py`, n = 2, δ = 0.4, s = 0.3; full strips |h| < h₀ parallel to e₁, density of rate δ′; only the condition for A₀ is used, so the quotient is a lower bound):

| (β−ν(B₀))/ν(T) | δ′ = 0.1 | 0.01 | 0.001 | 0.0003 | limit formula |
|---|---|---|---|---|---|
| far core on the right, h₀ = 0.01 | 0.2664 | 0.0265 | 0.0027 | 0.0008 | 0.00004 |
| far core on the right, h₀ = 0.10 | 0.2965 | 0.0338 | 0.0077 | 0.0056 | 0.0048 |
| far core on the right, h₀ = 0.15 | 0.3580 | 0.0472 | 0.0162 | 0.0138 | 0.0128 |
| far core on the left, h₀ = 0.10 | 0.0036 | 0.0046 | 0.0048 | 0.0048 | 0.0048 |
| far core on the left, h₀ = 0.15 | 0.0096 | 0.0124 | 0.0127 | 0.0127 | 0.0128 |

In these examples the quotient stays positive for fat strips and tends to 0 only if the strip shrinks to a segment. If the right end of K′ is made parallel to the sphere |x| = u, the quotient is 0 for every h₀ when only the condition for A₀ is used. This is F2 again: it shows that C′ must be certified for all A ∈ 𝒜 (Lemma 4), not only for A₀.

**4.2. Which operations are covered.**

| Operation | Theorem 1(b), any number of instances | Theorem 2, finitely many |
|---|---|---|
| bodies K′ ⊂ K, bodies K′ ⊃ K with K′∖K added, every δ′ | yes | yes |
| part M′ of the outside neither used nor added | yes, if δ′ ≥ w | yes (Fix 2(a)) |
| all log-concave densities, liftings by affine maps | yes | yes |
| conclusions of one application used to certify the core of the next one; instance chosen after A | yes, if the core is certified for all A ∈ 𝒜 | yes, same condition |
| limits, R → ∞ | yes | no |
| several copies of A | products with product measures: yes; otherwise no | yes |
| fixed sets added over K∖C, or removed over K | no | yes (Fix 2(b); M′) |
| maps that are not affine (cut and insert, cones) | no | not as written; see Section 7 |
| A_{δ₁} in the place of A, unions of preimages | no | no |
| cores that depend on A | no, Proposition 7 is false | no |

**4.3. Compactness in Proposition 7.** N is unbounded, but only the measures ν_k on ℝⁿ and the needles enter; ρ_k and Θ_k live on compact spaces. Log-concavity of ρ needs that P is affine and that nothing is removed or added over T. This is the exact reason for the third and fourth line from below in the table.

**4.4. Order of the constants.** n, δ, s, θ₀ → T → h₀, h, ε₀ → w → η (Proposition 7) → ε (Theorem 1(b)) → A₁. In Lemma 5(a): α → ρ = h₀sin α → ε(α) → k. In the second case: α₁ (from T, u, ε₀) → x₁, x₂ → r → k. In Theorem 2: family → x (almost every) → ε. η comes from a compactness argument and is not effective. No circle.

## 5. What of the question of the source is answered, if the theorems are right (facts, no vote)

Read: sheet N104 on the branch nazarov-48h-hunt-3ca5 (commit 4a882a8ac) and p. 55 of the article (PDF on the page of the first author; the spelling "opposit" is original). The source has half a sentence: "Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn–Minkowski inequality and its log-concave variant." It does not say what "go" may use. The words "by homogeneity" are ours. Both inequalities are theorems, so only a statement about derivations can be true or false in a non-trivial way.

**n = 1.**
- Answered before this text: one can go. The sheet has a derivation for all A with A_δ ≠ ∅ (cut K at a point of A_δ, insert an interval of length R, R → ∞); (1.3) is elementary there.
- New in the text: for the pair (K,C) one single application (density κe^{κ(t−1)} on (−∞,1)) is already sharp. So Theorem 2 is false for n = 1 and Theorem 1(b) is empty: the negative statements are statements about n ≥ 2 only. Nothing else about n = 1 changes.

**n ≥ 2: what is answered.**
1. For every n ≥ 2 and δ ∈ (0,1) there is an explicit pair C ⊂ K (sector and smaller sector) for which (1.3), in the form |A| ≥ uⁿ|K| for all A with C ⊂ A_δ, does not follow from finitely many applications of (1.2) in the sense of 0.3, 0.4 (Theorem 2). This contains the pattern of the Brunn–Minkowski argument: one application to one other body, in any dimension, with another δ′, also chosen after A, if the points of the new core are known for all A with C ⊂ A_δ. For this pattern the answer is no.
2. The same is true for infinitely many applications with one copy of A, as long as none of them looks like a segment on a fixed ball T (Theorem 1(b)).
3. With infinitely many applications to segments (1.3) does follow for this pair (Theorem 1(a)). There (1.1) gives back the definition of A_δ, and the exponent 1/n comes from the integration over the segments. This is the known proof by localization; the sheet says the same about Step 1 of its Theorem on the implication.
4. The sheet lists as open for n ≥ 2 "a derivation of (1.3) from (1.1) or (LC) that applies these inequalities to other bodies and sets and uses the definition of the core, without repeating the known proof by localization". Derivations as in 1 and 2 are excluded.
5. The three readers of 29 December named as missing either such a derivation or a negative theorem for a precise class of arguments that may use the definition of A_δ. The text is a theorem of the second kind. The definition of A_δ may be used on all segments, but only to find core points for all A with C ⊂ A_δ at the same time.

**n ≥ 2: what is not answered.**
6. Derivations outside of the class: the entries (α)–(δ) of 7.5 in Fix 1. The most natural ones are cores that depend on A (there the method fails, F2), iteration with derived sets such as A_{δ₁}, infinite families with several copies that are not products, and infinite families with maps that are not affine.
7. Derivations that use, besides other instances, thin bodies around segments. Theorem 1(b) says that such instances must occur for every ball T and every w. It does not say that a derivation with them is the proof by localization; this is an interpretation (7.1).
8. The theorems concern (1.3), i.e. volume. For the inequality (1.5) with other κ, in particular for the open item κ < 0 on the sheet, they say nothing.
9. Compared with the theorem on the sheet about the operation A ↦ A^♯: that theorem allows every way to combine the inequalities, also infinite families of all kinds, but no use of the definition of A_δ. Neither result contains the other.

A sentence that the theorems justify: "For n ≥ 2 the sharp inequality cannot be obtained from the dimension-free one by finitely many applications to other bodies, measures and values of δ, if the cores of the new sets are determined only from the information C ⊂ A_δ; if one uses infinitely many applications to bodies and log-concave measures over K (one copy of A, the outside of K added), some of them must look like segments."

## 6. Closing paragraphs

**(1) Does the theorem answer the question of the sheet?** For n = 1 the answer (yes) was known. For n ≥ 2 the text gives a negative answer for a precise and natural class of derivations, which contains the analogue of the Brunn–Minkowski argument. It does not exclude every conceivable derivation (points 6 and 7). Whether this is enough for a change of the label is not discussed here.

**(2) Novelty and credit.** Two searches on 30 December (dilation inequalities, passage from log-concave to dimensional form, necessity of localization) and the lists on the sheet show no paper that discusses a derivation of (1.3) from (1.1) or its impossibility. Known tools, to be credited: localization and needles (Lovász–Simonovits, Kannan–Lovász–Simonovits, Klartag), Borell and Prékopa, the one-dimensional inequality (Nazarov–Sodin–Volberg), exponential extremal measures (Fradelizi 2009 for s-affine ones). Close results of this project: `paper/dilation-lifting`, Theorem C (one gap, n = 1: the density of the volume is not a mixture of the tight pieces) and `paper/dilation-transport`, Section 12 (forced needles). New as far as I can tell: the class of instances with certified cores, Lemma 2, Lemmas 5 and 6, Proposition 7, Theorems 1(b) and 2.

## 7. Optional: Theorem 2 for maps that are not affine (my proofs, no second reader yet)

They would remove the last bullet of (γ) for finite families. "Cut and insert" is the derivation for n = 1 on the sheet, cones are the usual meaning of "homogeneity". Not needed for the verdict.

**Addition A (cut and insert).** *Let K′ be the union of finitely many relatively closed convex sets K_i with interior points, P_1,…,P_m: K′ → ℝⁿ continuous and affine on each K_i (P_j = P_{j,i} there), D and Q_D as in Fix 2(b). Then Theorem 2 holds.* Example: K is cut along a hyperplane, a cylinder is inserted and added (D).
*Proof.* After the reductions of 6.1 pieces K_i without interior points are dropped. (P_j)_*μ′ has at most countably many atoms, and P_j^{−1}(Ω) is open. Instead of (6.2) we show: if P_{j,i} is onto, then O_{j,i} := O_j∩int K_i is empty. This suffices, because ∂K_i is a null set and P_j(K_i) lies in a hyperplane if P_{j,i} is not onto. Let P_{j,i} be onto and O_{j,i} ≠ ∅. For given (j′,i′) the set Z of all x′ ∈ O_{j,i} with P_{j′,i′}(x′) = uP_j(x′)/|P_j(x′)| is closed in O_{j,i} and has no interior points: on a ball in Z the affine map P_{j′,i′} would have its values on a sphere, so it would be constant, and so would be P_j/|P_j|; but P_{j,i} is open and n ≥ 2. So the ball U of 6.4 can be chosen in O_{j,i} outside of all sets Z.
*6.3, x′ ∈ I_J∩U.* If P_{j,i} = x on J, take for ρ > 0 the set A of Lemma 4 with T₁ = {x}. Q_D(K∖A) contains I_J∩U and all points of Q_D(B₀)∩I_J, except those with P_{j′} ∈ B(x̂,ρ) for some j′. For ρ → 0 their ν_J-measure tends to that of the set {P_{j′} = x̂ for some j′}, which is finite, because U does not meet the sets Z (no P_{j′,i′} is constant = x̂ on J). So ν_J(Q_D(K∖A)) > β° for small ρ, a contradiction. If P_{j,i} is not constant on J, the old proof works, because the sets P_{j′}(I_J) lie on finitely many lines or points. *6.4.* As before with P_{j,i}: G is a plane, P_{j,i} is injective on G and has a zero z₀ ∈ G, z₀ ∉ U, and the tight needles that meet U_G lie on lines through z₀. Use polar coordinates of G around z₀. ∎

**Addition B (cones, one copy).** *Let m = 1 and P = a/ℓ with affine maps a: ℝ^N → ℝⁿ, ℓ: ℝ^N → ℝ, ℓ > 0 on K′; M′ relatively closed. Then Theorem 2 holds.* Example: K′ = {(tx,t): x ∈ K, t > 0} or a larger cone, P(y,t) = y/t.
*Proof.* P maps segments onto segments and is constant or injective on each line. If (a,ℓ), as a linear map in homogeneous coordinates, has rank < n+1, then P(K′) lies in a hyperplane. Otherwise DP(x′) is onto for x′ ∈ K′, and 6.1–6.3 and the first half of 6.4 are unchanged, with DP(x′)e in the place of P⁰e: G is a plane, P is on G a projective map onto a part of a plane through 0, and the lines of the tight needles that meet U_G pass through the point z₀ of the projective closure of G that corresponds to 0. If z₀ ∈ G, then z₀ ∉ U_G, and polar coordinates around z₀ give the contradiction as before. Let z₀ be at infinity. Then on such a needle J we have P(t) = r(t)ω with r(t) = α/(t₀−t), α > 0, t < t₀, in a suitable affine coordinate, so dt = αr^{−2}dr. Let x′ ∈ I_J∩U_G, r₂ := r(x′) ∈ (s,u). By (3.1) 𝒞 contains no point with s < r ≤ 1. In 6.2 the gap is not of the form (i₋,c), c ∈ 𝒞: otherwise r(c) > 1, and the points with u ≤ r ≤ 1 lie in the gap and in Q(B₀), but to the right of x′, while Q(B₀) fills the part (i₋,y₂) with y₂ < x′. So the gap is (a,i₊), r(a) ≤ s, Q(B₀)∩(a,i₊) = (y₁,i₊) up to a null set, y₁ > x′, i₊−y₁ = δ′(i₊−a), and the core condition at a gives |Q(K∖A)∩(a,i₊)| ≤ i₊−y₁ for all A ∈ 𝒜. Let E := [r₂,r₂+τ]∪[u+τ,1] with small τ > 0 and A := {x ∈ K: |x| ∉ E}. *A ∈ 𝒜:* |E∩[s,r]| ≤ δ(r−s) for s ≤ r ≤ 1 (for r ≥ u+τ the left side is r−u, for smaller r it is at most τ, and 0 for r ≤ r₂). For x ∈ C, y ∈ K the function g(θ) = |(1−θ)x+θy| is convex; where g > s it increases and dθ/dg is nonincreasing, so {g ∈ E} has at most the share δ (write dθ/dg as a mixture of indicator functions of intervals (s,r)). *Contradiction:* from A₀ to A the set Q(K∖·)∩J loses at most the length ∫_u^{u+τ}αr^{−2}dr and wins ∫_{r₂}^{r₂+τ}αr^{−2}dr, which is larger, because r₂+τ < u. ∎
