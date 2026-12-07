# Hostile audit (with literature duty) — large spaces (P014-Q3 / N141, P014-Q4 / N142)

Auditor role: hostile auditor + literature check (`targets/ROLES.md`). Date: 2026-12-06/07. Only this file was written;
scratch code and fetched sources are in /tmp (not persisted). Audited version: `constructor_A.md` as of 2026-12-06 22:47
(22695 bytes, 266 lines, sha256 prefix `e1b1c5f9acbef56d`, §1–§7), unchanged during the audit. Statements were checked
against `NOTE.md` v1 (sha256 prefix `be369f51604cac72`) and against the source itself: the archived AMS-TeX draft `coe.tex`
(989 lines, fetched to /tmp from the web-archive URL given in `catalog/papers/P014.md`; not stored in the repository).
Line numbers "src L…" below refer to that file.

Status: COMPLETE (detailed checks in §1–§8 below; literature addendum at the end).

## 0. Summary of verdicts

**Overall: no claim is INVALID and there is no GAP. Every [proved] claim of constructor_A is VALID or VALID WITH
FIXES, and all fixes are minor (constants, sup vs attained, monotonicity of φ).** Neither Q3 nor Q4 is settled, and
none of the claims settles them: they are reductions and special cases. One non-claim statement is wrong: the
assessment in §6.4 of Nazarov's Remark-1 example.

| Claim (constructor_A) | Verdict | Novelty |
|---|---|---|
| Lemma 1.1 (large ⟹ C-large) | VALID | KNOWN (source Part 1, src L58–68) |
| Cor 1.2 (large ⟹ (D_{1/C})) | VALID | KNOWN (trivial; implicit in source) |
| Lemma 1.3 (depends only on K) | VALID WITH FIXES (F1) | reformulation |
| Lemma 1.4 (realization) + Bessel→ON remark | VALID WITH FIXES (F2) | standard |
| Prop 2.1(a) (FD-Q3 false ⟹ Banach Q3 counterexample) | VALID | NEW AS FAR AS WE CAN TELL (elementary) |
| Prop 2.1(b) (FD-Q3 true ⟹ (D) gives finite largeness) | VALID WITH FIXES (F3) | NEW AS FAR AS WE CAN TELL (elementary) |
| Prop 2.2 (unconditional L = 1/d; ellipsoids L ≤ d^{-2}; L^p-images L ≤ 5d^{-2}) | VALID | (a) folklore; (b),(c) KNOWN in substance (Nazarov) |
| Remark after 2.2 (L·d can be ≍ 1/d) | VALID (verified analytically + numerically) | KNOWN (Nazarov's Remark 1) |
| Lemma 3.1 (lattices) | VALID | folklore |
| Lemma 3.2 (L²-closed balls) | VALID | KNOWN as a remark (openness check; weak compactness) |
| Lemma 3.3 (ℓ²-sums of finite blocks) | VALID (state ‖·‖_{V_n} ≥ ‖·‖_2) | folklore |
| Prop 4.1 (normed reading of Q3 trivially false) | VALID; the source intends complete X | NEW AS FAR AS WE CAN TELL, trivial |
| Lemma 4.2 (mixed-strategy form of (D)) | VALID (finite-dim; no minimax theorem needed) | KNOWN in substance (source L79–82) |
| Prop 4.3 (Q3 ⟺ FD-Q3 ∧ Q4) | VALID WITH FIXES (F4, F5) | NEW AS FAR AS WE CAN TELL (elementary) |
| Thm 5.1 (sections principle, 8M) | VALID (cosmetic F6) | NEW AS FAR AS WE CAN TELL (technique standard) |
| Cor 5.2 (bounded projections, 16M_1C) | VALID | NEW AS FAR AS WE CAN TELL |
| §6.4 (assessment of Nazarov's example) | WRONG (not a claim; F7) | — |

**Required fixes (all minor, fully specified).**
- F1 (Lemma 1.3): replace "(D_c) ⟺ sup_{v∈K}Σb_j|v_j| ≥ c" by "(D_c) ⟹ sup ≥ c ⟹ (D_{c'}) for all c' < c"
  (exact when the sup is attained, e.g. K compact).
- F2 (remark after Lemma 1.4): for a Bessel system realize V = Φ(X) with the quotient norm
  ‖v‖_V = inf{‖f‖_X : Φf = v}. It is a norm (≥ ‖·‖_2); V ≅ X/ker Φ is complete if X is; and K ⊂ B_V ⊂ (1+ε)K for
  all ε > 0, so every property in question is preserved, with C replaced by any C' > C.
- F3 (Prop 2.1(b), used in 4.3(b)): insert "WLOG φ is nonincreasing". If d(K) = d ≥ c, then K' = (c/d)K ⊂ B_2^m has
  d(K') = c, so L(K) = (c/d)L(K') ≤ φ(c). The proof needs L(K_J) ≤ φ(c), but FD-Q3 only gives L(K_J) ≤ φ(d(K_J)).
- F4 (Prop 4.3(a); NOTE ledger C7): the conclusion is (D_{c'}) for every c' < 1/C in the source's attained form, or
  "sup ≥ 1/C"; it is not (D_{1/C}).
- F5 (Prop 4.3, "second formulation"): the chain is "finitely C-large ⟹ cl K C-large ⟹ finitely C'-large for all
  C' > C". Define "cl K large" as largeness of the Banach space span(cl K) with the gauge norm (cl K is a Banach disk).
- F6 (Thm 5.1, cosmetic): rename the cut points M_n (they clash with the constant M). Reword Remark (1): Step 2(i) also
  uses the ℓ²-smallness of F_{n−1}'s spill-over onto *later* coordinates.
- F7 (§6.4): replace with the facts. In Nazarov's example, rigorously (2/π)n^{-1/2} ≤ d ≤ n^{-1/2} and
  L ≥ 1/sin(π/2n) ≥ 2n/π. So L·d ≥ (4/π²)√n → ∞ and 8/π³ ≤ L·d² ≤ 1 (numerically d = n^{-1/2} and L·d² → 2/π).
  The ellipsoid bound L ≤ d^{-2} of 2.2(b) is sharp up to the constant.
- F8 (NOTE, not constructor): (a) §4(c) — "(D_c) ⟺ domination of c·a by a convex combination of |v|'s" is exact
  only in finite dimensions (Lemma 4.2); for infinite I it holds up to ℓ²-closure. (b) Ledger C3(b) — "finitely
  φ(c)-large" should read "finitely C-large for every C > φ(c)" (φ nonincreasing). (c) The N141 problem sheet still
  says "normed space"; it must say "Banach space". (d) Add the literature link of §8 item 2: a positive FD-Q3 would
  answer Ball's 2001 cotype-2 question, which is the weak*-closed special case of Q3. Add the reformulation
  (D_c) ⟺ sup_ε‖Σ_jε_jb_jψ_j‖_{X*} ≥ c for all b ∈ S_+ (sup form). (e) Cite Kislyakov's Theorem on Massiveness
  (§8 item 7) as the known primal sufficient condition for largeness; its single-scale form implies (D).

---------------------------------------------------------------------------------------------------------------------

## 1. Definitions: constructor vs source

* Setting (src L34–39): (T, μ) probability space; ψ_j real, *orthonormal* in Part 1; from src L290–295 on, the only a
  priori assumption is the Bessel bound ‖Σc_jψ_j‖_2 ≤ (Σc_j²)^{1/2}. X is "some other space of functions on T such that
  ‖f‖_2 ≤ ‖f‖_X" — **the source never says "Banach"** (or even "complete") in Part 1.
* "Large" (src L48–53): ∀ positive (a_j), Σa_j² = 1, ∃ F ∈ X with |(F,ψ_j)| ≥ a_j ∀ j. Matches NOTE §2 / constructor
  exactly.
* Dual condition (src L71–77): ∃ c > 0 ∀ positive (b_j), Σb_j² = 1, ∃ f ∈ X with ‖f‖_X = 1 and Σ b_j|(f,ψ_j)| ≥ c.
  The constructor's (D_c) uses ‖f‖_X ≤ 1 (equivalent: f ≠ 0 is forced and f/‖f‖_X only increases the sum) and, in
  Lemma 1.3, the *supremum* form "sup_{v∈K} Σb_j|v_j| ≥ c". The sup form is weaker than the attained form: it gives
  (D_{c'}) for every c' < c, not (D_c). Harmless for "∃ c > 0", but see the fixes to Lemma 1.3 and Prop. 4.3(a).
* Finite subsystems (src L627–637): "large with respect to all finite subsystems … with uniform estimate for the norm".
  The constructor's "finitely C-large" (F unconstrained off J, ‖F‖_X ≤ C) is the faithful reading. The parenthesis
  "(which you may assume even exactly orthogonal)" means the question is open even for orthonormal systems; the
  sentence "the space C(T) is complete and therefore … nothing follows!" shows the author has complete X in mind. So
  N142's "X Banach, {ψ_j} orthonormal" is faithful.
* Uniform bound (src L58–68): the source proves "large ⟹ solutions with ‖F‖_X ≤ C, C independent of (a_j)" by the
  same 4^k / 2^{-k} gluing as constructor Lemma 1.1. (The source sums from k = 0, so its claim "Σa_j² ≤ 1" is really
  "≤ 4"; harmless after normalization. The constructor's version, summing from k = 1, is correct as written.)

Conclusion on definitions: all of the constructor's definitions match the source, up to the "sup vs attained" and
"= 1 vs ≤ 1" conventions, which change nothing for "∃ c > 0".

---------------------------------------------------------------------------------------------------------------------

## 2. §1 of constructor_A (basic lemmas)

### Lemma 1.1 (large ⟹ C-large). VALID. Novelty: KNOWN (it is the source's own remark, src L58–68).
Checked: N(ta) = tN(a) and monotonicity (with inf ∅ = ∞); ã = Σ_{k≥1}2^{-k}a^{(k)} has positive entries and
1/2 ≤ ‖ã‖_2 ≤ 1 (ã ≥ a^{(1)}/2 coordinatewise); a = ã/‖ã‖_2 ≥ ã ≥ 2^{-k}a^{(k)}, so N(a) ≥ 2^{-k}·4^k = 2^k for all k.
Completeness is not used (correct: the statement holds for normed X). If I is uncountable, S_+ = ∅ and everything is
vacuous; the constructor implicitly assumes I countable (fine).

### Corollary 1.2 (large ⟹ (D_{1/C})). VALID. Novelty: KNOWN (implicit in the source's "iff"; stated in N141).
With F from C-largeness for a = b and f = F/‖F‖_X (F ≠ 0 since all a_j > 0) the attained form holds with c = 1/C,
for every C > C_0.

### Lemma 1.3 (everything depends on K = Φ(B_X)). VALID WITH FIXES. Novelty: trivial reformulation.
Fix (minor): replace "(D_c) ⟺ ∀b: sup_{v∈K}Σb_j|v_j| ≥ c" by "(D_c) ⟹ sup ≥ c ⟹ (D_{c'}) for every c' < c"
(equivalence holds when the sup is attained, e.g. K compact). The C-large and finitely C-large reformulations are exact.

### Lemma 1.4 (realization) and the Bessel → orthonormal transfer. VALID WITH FIXES. Novelty: standard (transport
of structure).
The lemma as stated (V given, orthonormal ψ_j) is correct: c ↦ Σc_jψ_j is an isometry ℓ²(I) → L²[0,1], so
Φ(B_X) = B_V and X ≅ V isometrically.
The *remark* after it ("every K produced by a Bessel system is produced by an orthonormal one") is not literally true
and needs one line: for a Bessel system put V = Φ(X) with the quotient norm ‖v‖_V = inf{‖f‖_X : Φf = v}. Then
‖v‖_V ≥ ‖v‖_2 (so it is a norm), V ≅ X/ker Φ is complete when X is (ker Φ is closed because Φ: X → ℓ² is bounded),
and the realization reproduces B_V, which satisfies K ⊂ B_V ⊂ (1+ε)K for every ε > 0 (B_V can be strictly larger
than K when the infimum is not attained). All properties under study ("large", "C-large for some C", "(D_c) for some
c", "finitely C-large for some C") are invariant under this change, with C replaced by any C' > C. So the conclusion
"Bessel vs orthonormal makes no difference" stands.

---------------------------------------------------------------------------------------------------------------------

## 3. §2 of constructor_A (reduction of Q3 to finite dimensions)

Preliminary fact used implicitly (needs to be stated): **FD-Q3 may be assumed with φ nonincreasing.** If L(K) ≤ φ(d(K))
for all K, then for d(K) = d ≥ c put K' = (c/d)K ⊂ B_2^m; d(K') = c, L(K') ≤ φ(c), and L(K) = (c/d)L(K') ≤ φ(c). So
φ̃(c) := sup{L(K) : d(K) ≥ c} ≤ φ(c) is a nonincreasing admissible function; conversely FD-Q3 fails iff there is
c > 0 with φ̃(c) = ∞, which is exactly the negation used in Prop. 2.1(a). (Also d(K) ≤ min_j max_K|v_j| ≤ 1, so
d(K) lies in the domain (0,1] of φ.)

### Proposition 2.1(a) (FD-Q3 false ⟹ Banach counterexample to Q3). VALID.
Checked line by line: the ℓ²-sum V of the finite-dimensional spaces (span K_n, ‖·‖_{K_n}) is complete and sits in
ℓ²(I) with ‖·‖_2 ≤ ‖·‖_V (K_n ⊂ B_2). (D_c) holds in the *attained* form (w_n exists by compactness of K_n;
‖y‖_V ≤ 1 and Σb_j|y_j| ≥ cΣ‖b_n‖² = c). Non-largeness: a C-large V would give, for the test vector
α = ((1−δ²)^{1/2}a^{(n)}, δe), a block y_n ∈ CK_n (K_n closed) with |y_n|/(1−δ²)^{1/2} ≥ a^{(n)}, i.e.
n − 1 ≤ C(1−δ²)^{-1/2} for every n — contradiction. Degenerate K_n cannot occur anyway (d(K_n) > 0 forces span K_n to
contain a vector with no zero coordinate). Realization by Lemma 1.4 gives X Banach, ψ_j orthonormal (Rademacher). Note
that B_V is ℓ²-closed (Fatou + lower semicontinuity of the gauges), which is used in my check of Prop. 4.3 below.

### Proposition 2.1(b) (FD-Q3 true ⟹ (D_c) gives finite largeness). VALID WITH FIXES.
d(K_J) ≥ c is correct (the δ-padding costs ≤ δ‖v‖_2 ≤ δ on I∖J, and (1−δ²)^{1/2} ≤ 1). The approximation step is
correct (K_J compact, so the infimum defining L(K_J) is attained; all a_j > 0 and J finite give the slack).
Fix (minor): "there is w ∈ φ(c)K_J" needs L(K_J) ≤ φ(c), but FD-Q3 only gives L(K_J) ≤ φ(d(K_J)) with
d(K_J) ≥ c; insert the monotonicity remark above (or replace φ by φ̃).

### Proposition 2.2 (FD-Q3 for unconditional bodies, ellipsoids, L^p-images). VALID.
(a) Checked: solidity of K_+ (u = E[(ε_jw_j)] with P(ε_j = 1) = (1+t_j)/2, convexity + unconditionality); the
separation step (max_{K_+}⟨θ,·⟩ = max_{K_+}⟨θ^+,·⟩ by solidity; ⟨θ,ca⟩ ≤ c‖θ^+‖_2; θ^+ = 0 is impossible); the
passage from nonnegative unit b to b ∈ S_+ (b ↦ max_K⟨b,|v|⟩ is 1-Lipschitz in ℓ² because K ⊂ B_2). Conclusion
a ∈ (1/d)K, L = 1/d. Novelty: folklore (solid/lattice duality: a solid convex body contains cB_2^+ iff its support
function on the positive cone is ≥ c|·|).
(b) Checked: K = {(⟨x,φ_j⟩)_j : |x| ≤ 1}, φ_j = A^Te_j; the transplant to T = {1..N} with uniform μ is an isometry
(‖√N x‖_{L²(μ)} = |x|, (√N x, √N φ_j)_{L²(μ)} = ⟨x,φ_j⟩), Bessel ⟺ ‖A‖ ≤ 1, ‖ψ_j‖_2 = |φ_j| ≥ d(K). Nazarov's p = 2
case (src L405–409: F = β^{-2}f_ε̄, ε̄ maximizing ‖f_ε‖_2) gives L ≤ d^{-2}.
(c) Checked: K = Φ(B_{L^p}) is compact (weak / weak* compactness of B_{L^p}, Φ weak(*)-continuous since ψ_j ∈ L² ⊂ L¹),
K ⊂ B_2 (μ probability, p ≥ 2), max_K|v_j| = ‖ψ_j‖_q ≥ d(K); Nazarov's theorem (src L326–334; I re-checked the
Hölder exponent bookkeeping in src L428–442 — note the source's typo "≥ 3^{1−2/q}β^{-2}" should read β², the final
constant (3π/2)^{1−2/p}β^{-2} ≤ 5β^{-2} is right) gives L ≤ 5d^{-2}.
Novelty: (b), (c) are immediate corollaries of Nazarov's theorems (KNOWN in substance; only d ≤ min_j‖ψ_j‖_q is added).

**Remark after Prop. 2.2 ("L·d can be ≍ 1/d", Nazarov's Remark 1). VALID — and §6.4 contradicts it (fix §6.4).**
In src L335–370 the body is K = {(⟨x,u_j⟩/√n)_j : |x| ≤ 1}, u_j = (cos πj/n, sin πj/n), a rank-2 ellipsoid.
Rigorously: (2/π)n^{-1/2} ≤ d(K) ≤ n^{-1/2}. The upper bound comes from b = e_1. For the lower bound, averaging x over
the unit circle gives (2/π)Σ_jb_j/√n, and Σb_j ≥ Σb_j² = 1. Also L(K) ≥ 1/sin(π/2n) ≥ 2n/π: for the uniform a, some
u_j lies within angle π/2n of x^⊥. Hence L·d ≥ (4/π²)√n → ∞, and 8/π³ ≤ L·d² ≤ 1, the last by 2.2(b).
Numerics (/tmp, n = 4…64): d = n^{-1/2} to 4 digits, L(a_unif) = 2.61, 5.13, 10.20, 20.41, 40.81 (≈ 2n/π),
L·d ≈ 0.64√n, L·d² → 2/π. So L·d is unbounded already for ellipsoids, and L ≍ d^{-2} is sharp there.
Constructor §6.4 says "L·d unbounded only if d ≍ β in that example — not checked (the two-function examples on
T = {1,2} that I tried give L·d = O(1))": this is wrong/stale and must be replaced by the computation above
(d ≍ β ≍ n^{-1/2}, L ≍ n). It does not affect any [proved] claim.

---------------------------------------------------------------------------------------------------------------------

## 4. §3 of constructor_A (easy positive cases of Q4)

### Lemma 3.1 (lattice norms). VALID. Novelty: folklore.
Checked: e_j-type vectors lie in V (ideal property + finite largeness); ‖z‖_V ≤ (1+ε)C‖z‖_2 for finitely supported
z ≥ 0 via the perturbed a ≥ z/(1+ε); ‖z‖_V = ‖|z|‖_V for signed z (lattice property both ways); truncations of
a ∈ S_+ are V-Cauchy, V complete and ‖·‖_V ≥ ‖·‖_2 identify the V-limit with a; ‖a‖_V ≤ C, and y = a itself
dominates a. Completeness is genuinely used (Prop. 4.1's span example is a non-complete lattice-normed counterexample).

### Lemma 3.2 (L²-closed balls). VALID. Novelty: KNOWN as a remark (catalogue openness check; standard weak compactness).
Checked: F_N bounded in L², weak subsequential limit F; C·B_X convex and L²-closed ⟹ weakly closed (Mazur);
(F_N,ψ_j) → (F,ψ_j). Side remark (worth recording): an L²-closed B_X automatically makes X complete
(a ‖·‖_X-Cauchy sequence converges in L², and f_n − f ∈ εB_X by closedness), so Lemma 3.2 is a statement about
Banach spaces.

### Lemma 3.3 (ℓ²-sums of finite-dimensional blocks). VALID. Novelty: folklore/trivial.
Checked: P_{I_n}(B_V) = B_{V_n}; finite largeness with J = I_n makes each B_{V_n} C-large; blockwise solutions
y_n ∈ C‖a_n‖_2 B_{V_n} give ‖y‖_V ≤ C. (Implicit hypothesis to state: ‖·‖_{V_n} ≥ ‖·‖_2 on each block.)
Consistency check with Prop. 2.1(a): the glued V there is an ℓ²-sum of blocks that satisfies (D_c) but is not large,
hence (by 3.3) not finitely C-large for any C — consistent with Prop. 4.3(a).

---------------------------------------------------------------------------------------------------------------------

## 5. §4 of constructor_A (structure)

### Proposition 4.1 (normed reading of Q3 is trivially false). VALID. Novelty: NEW AS FAR AS WE CAN TELL, but trivial
(an observation about the formulation, not a result).
Checked: f = Σ_{j≤N}b_jψ_j/‖b_{≤N}‖ has ‖f‖_X = 1 and Σb_j|(f,ψ_j)| = ‖b_{≤N}‖_2 → 1, so (D_c) holds (attained form)
for every c < 1; every F ∈ X has finitely many nonzero coefficients, so X is not large; X is finitely 1-large
(F = Σ_{j∈J}a_jψ_j), so Q4 also fails for normed X. Needs I infinite (for finite I, span{ψ_j} is complete).
Does the source intend Banach spaces? It never says so (src L37–39: "some other space of functions on T"), but:
(i) every example in the paper (L^p, C(T), U(𝕋), H^∞) is Banach; (ii) the KKdL scheme the author describes uses
completeness explicitly (src L147–150: Σ‖F_k − F_{k+1}‖_X < ∞ "is more than enough for the existence of the limit");
(iii) in Q4 he singles out completeness ("the space C(T) is complete and therefore … nothing follows!",
src L630–631); (iv) an "old" conjecture "believed false" with no counterexample known cannot be the literal normed
statement, which fails for the span of the system. So the NOTE's Banach reading is the right one, and the N141 sheet's
"X ⊂ L²(T) a normed space" must be corrected to "Banach space" (the NOTE already says so; the problem sheet still
says "normed").

### Lemma 4.2 (mixed-strategy form of (D)). VALID. Novelty: KNOWN in substance (it is the author's own gloss, src
L79–82: "can be treated up to a certain extent as a convex set and one may switch from the problem to its dual and
back"; formally a separation/minimax argument).
Checked all four implications. Points the proof glosses over, all fine: conv(Sol|K|) is solid (if 0 ≤ x ≤ Σν_iu_i then
x = Σν_i(t∘u_i) with t = x/Σν_iu_i ∈ [0,1]); Sol|K| is compact (K compact), so W is compact and the separation in
(i)⟹(iii) is legitimate; (ii)⟹(iii) for a ∈ ∂B_2^+ with zero entries or ‖a‖ < 1 follows by solidity and closedness of W.
**Minimax hypotheses:** no minimax theorem is invoked — only finite-dimensional separation of a point from a compact
convex set — and compactness of K is exactly what is needed. In infinite dimensions the statement holds only up to
closure: (D_c) [sup form] ⟺ c·B^+_{ℓ²} ⊂ ℓ²-closure of conv(Sol|K|) (same separation argument in ℓ², with
θ ∈ ℓ²). Hence NOTE §4(c) ("(D_c) ⟺ every a ∈ S_+ is dominated (times c) by a convex combination Σλ_i|v^{(i)}|") is
exact only for finite I or after projecting to finite J; for infinite I it must read "up to ℓ²-closure". (Fix to NOTE.)

### Proposition 4.3 (Q3 ⟺ FD-Q3 ∧ Q4). VALID WITH FIXES. Novelty: NEW AS FAR AS WE CAN TELL (elementary).
(a) Checked: |(F,ψ_j)| ≥ b_j/‖b_J‖ on J gives Σb_j|(f,ψ_j)| ≥ ‖b_J‖_2/C for f = F/‖F‖_X. Fix (minor): since
‖b_J‖_2 < 1 whenever J ≠ I, this yields (D_{c'}) for every c' < 1/C (attained form) or "sup ≥ 1/C" — not (D_{1/C}) in
the attained form. Irrelevant for "∃ c > 0".
(b) The logic is right: Q3 ⟹ Q4 by (a); Q3 ⟹ FD-Q3 by 2.1(a) (contrapositive); FD-Q3 ∧ Q4 ⟹ Q3 by 2.1(b) then Q4.
"Second formulation": correct with two minor fixes. (1) "X finitely C-large ⟺ cl K C-large" holds as
"finitely C-large ⟹ cl K C-large ⟹ finitely C'-large for every C' > C" (approximation in ℓ² costs a factor). (2) "cl K
large" must be defined as largeness of the Banach space Y = span(cl K) with gauge norm (cl K is a closed bounded
absolutely convex set, i.e. a Banach disk, so Y is complete; Lemma 1.1 then applies). With these, FD-Q3 ⟺
"(D) ⟹ cl K large" (the ⟸ direction uses that the glued ball of 2.1(a) is ℓ²-closed, so cl K = K there) and
Q4 ⟺ "cl K large ⟹ K large" (⟸ via the quotient-norm realization of §2 above, cl B_Y = cl K).

---------------------------------------------------------------------------------------------------------------------

## 6. §5 of constructor_A (sections principle)

### Theorem 5.1 (uniformly M-large interval sections of cl K ⟹ X is 8M-large). VALID. Novelty: NEW AS FAR AS WE
CAN TELL (the technique — iterated "minor corrections" with a convergent series in X — is the standard one, cf. the
de Leeuw–Kahane–Katznelson scheme described in src L110–150 and Kislyakov's "theorem on massiveness"; the hypothesis
"sections are uniformly large" is the analogue of Kislyakov's notion of a *massive* set E for X (Ann. Inst. Fourier 38
(1988) 147–183, Introduction: |f̂| ≥ |a| on E, f̂ = 0 off E, ‖f‖_X ≤ K‖a‖_2). I found no statement of this
finite-sections ⟹ largeness principle in the literature checked, §8).
Line-by-line check:
* Step 0: w = 2w', w' ∈ M(cl K ∩ ℝ^B), |w'| ≥ α̂ on B; the approximation G_0 ∈ B_X with
  ‖ΦG_0 − w/(2M)‖_2 ≤ min(η/‖α‖, min_B α̂)/(2M) exists because w/(2M) ∈ cl K. (L1) ‖F‖_X ≤ 2M‖α‖. (L2) on B:
  ‖α‖(|w_j| − min_Bα̂) ≥ ‖α‖α̂_j = α_j. (L3) off B: w = 0 there, so ‖P_{ℕ∖B}ΦF‖_2 ≤ ‖α‖·η/‖α‖ = η. All correct.
* Step 1: the order of choices is consistent (M_n depends on r^{(n−1)}; α^{(n)} on r^{(n−1)}|_{B_n}; η_n on
  a|_{[1,M_{n−1}]}); α^{(n)}_j ≥ 2a_j > 0, so Step 0 applies; M_n exists because a, r^{(n−1)} ∈ ℓ².
* Step 2(i): r^{(n−1)}|_{B_n} = r^{(n−2)}|_{B_n} + ΦF_{n−1}|_{B_n}, the first term ≤ 4^{-(n−1)} by the choice of
  M_{n−1}, the second ≤ η_{n−1} ≤ 2^{-(n−1)} by (L3) (B_n ∩ B_{n−1} = ∅); so ‖α^{(n)}‖ ≤ 3·4^{1−n} + 2^{1−n} (n ≥ 2),
  ‖α^{(1)}‖ ≤ 2; Σ_{n≥2}3·4^{1−n} = 1, Σ_{n≥2}2^{1−n} = 1; Σ‖F_n‖_X ≤ 2M·4 = 8M. Completeness of X gives y ∈ X,
  ‖y‖_X ≤ 8M, and Φy = ΣΦF_n coordinatewise (Φ: X → ℓ² has norm ≤ 1).
* Step 2(ii): |r^{(n)}_j| ≥ α_j − |r^{(n−1)}_j| = 2a_j on B_n. Step 2(iii): for k > n, j ∈ B_n ⟹ j ≤ M_{k−1}, j ∉ B_k,
  |(F_k,ψ_j)| ≤ η_k ≤ 2^{-k}a_j; Σ_{k>n} ≤ 2^{-n}a_j ≤ a_j. Hence |(y,ψ_j)| ≥ a_j on every B_n, and ∪B_n = ℕ.
* Sanity checks: (1) completeness is essential and used exactly once — the span example of Prop. 4.1 has
  cl K = B_{ℓ²}, whose interval sections are 1-large, yet X is not large; (2) the theorem only needs ‖Φf‖_2 ≤ ‖f‖_X
  (Bessel), not orthonormality; (3) with B_X L²-closed it reduces to (a weaker form of) Lemma 3.2.
Minor inaccuracies (no effect on the proof): the constant M of the hypothesis and the cut points M_n share a letter
(rename the cut points, e.g. N_n); Remark (1) ("only the spill-over onto earlier blocks has to be small") is not what
the proof does — Step 2(i) also uses (L3) on the *later* coordinates of F_{n−1} (the η_{n−1} term) to make the norms
summable; the remark should say "spill-over onto earlier blocks must be small relative to a, spill-over onto later
blocks only small in ℓ²".

### Corollary 5.2 (uniformly bounded initial-segment projections on cl K). VALID. Novelty: NEW AS FAR AS WE CAN TELL
(immediate from 5.1).
Checked: P_{(p,q]} = P_{[1,q]} − P_{[1,p]} maps cl K into M_1cl K + M_1cl K = 2M_1cl K (convex, symmetric);
P_Bv for the finite-largeness witness v ∈ C·K lies in 2M_1C·(cl K ∩ ℝ^B) and dominates a on B; Thm 5.1 with
M = 2M_1C gives 16M_1C. (P_{[1,0]} = 0 is allowed.)

### "Consequence for counterexamples" (end of §5). VALID (contrapositive of 5.1/5.2). The parenthetical identifications
are right for the complete trigonometric system: cl Φ(B_{C(𝕋)}) = Φ(B_{L^∞}) (Fejér means are L²-dense in B_{L^∞} and
Φ(B_{L^∞}) is weakly compact), and a function in B_{L^∞} with coefficients vanishing off a finite B is a trigonometric
polynomial with spectrum in B. (For the real system {1, √2cos kt, √2sin kt} "interval" depends on the enumeration.)

---------------------------------------------------------------------------------------------------------------------

## 7. §6 of constructor_A (routes; not in the audit list, spot-checked)

* 6.1: Rademacher/Szarek zonoids inside unconditional bodies and ellipsoids — checked (Z ⊂ K, Bessel, widths
  c resp. ≥ |φ_j|/√2). Consistent with 2.2 (gives worse constants 5c^{-2}, 10d^{-2}). (ZS) correctly labelled as a
  missing lemma, not a claim.
* 6.2: the L^∞ example (ψ_0 = 1, ψ_j = (c/√(2n))r_j) is correct: Bessel since c ≤ 1, ‖ψ_j‖_1 = ca_j, and any g with
  |∫gψ_j| ≥ a_j has ‖g‖_∞ ≥ ‖g‖_2 ≥ √n/c.
* 6.3: the disjoint-support bound L ≤ T and the √(log m) dyadic estimate are correct (a' = max(a, 1/m) has
  ‖a'‖_2² ≤ 1 + 1/m; ~log₂m levels; Cauchy–Schwarz over levels).
* 6.4: WRONG/STALE as noted in §3 above (Nazarov's example has d ≍ β and L·d ≍ 1/d); replace.

---------------------------------------------------------------------------------------------------------------------

## 8. Literature (novelty check)

Searches (2026-12-06/07): zbMATH Open API `ci:0908.42002` (works citing the source: 1 hit, Bochkarev 2021) and the
source's zbMATH record (review by S. V. Kislyakov); arXiv API (abs:"coefficient problem" AND abs:Bessel;
abs:Kahane AND abs:Katznelson AND abs:"de Leeuw"; abs:plank AND abs:"Fourier coefficients"; all:"Bang solution of the
coefficient problem"); Crossref; web searches (duality conjecture; finite subsystems; Kislyakov massive sets; Olevskii /
Kashin coefficient results; cotype-2 plank question). OpenAlex and a second citation index were rate-limited at
search time (see the addendum at the end of §8 for the later OpenAlex pass). Full texts read: the source; Kislyakov,
Ann. Inst. Fourier 38 (1988) 147–183; K. Ball, "Convex geometry and functional analysis", Handbook of the Geometry of
Banach Spaces I (2001) 161–194 (archived preprint `handall.pdf`); W. Verreault's plank survey (arXiv:2203.05540);
M. Saucedo–S. Tikhonov (arXiv:2503.14133; J. Anal. Math. 158 (2026) 779–800); A. Kulikov–M. Saucedo–S. Tikhonov, "Fourier
coefficients of continuous functions with sparse spectrum" (arXiv:2605.06025, an unrefereed 2026 preprint).
Not inspected (paywalled / blocked): F. Lust-Piquard, J. Funct. Anal. 149 (1997) 352–376 (its zbMATH review says it
"also provides a very general version of the coefficient problem" — flagged for the literature role); S. V. Bochkarev,
Proc. Steklov Inst. 2021 (abstract: Carleman–Olevskii-type divergence for complete ONS; not about Q3/Q4).

Findings.
1. **Neither Q3 nor Q4 is resolved** in anything found. No work found discusses the duality conjecture or the
   finite-subsystem question explicitly (consistent with the catalogue's openness check).
2. **A closely related open question the NOTE does not mention — K. Ball (Handbook 2001, §3.4 "Related results and
   open problems"):** "Nazarov's Theorem and Bang's Lemma show, respectively, that if X is either L¹ or L², and (x_i)
   is a sequence of unit vectors in X, satisfying an upper-2-estimate, then for any square-summable sequence (w_i),
   there is a functional φ in X* for which |φ(x_i)| > w_i for every i. The obvious question is 'For which X is this
   true?' A natural guess would be 'Spaces of cotype 2.' The adventurous might like to conjecture that a still more
   general statement is true …". Relation to our targets (my derivation, elementary): put Y = the space of the x_i,
   K = {(φ(x_i))_i : φ ∈ B_{Y*}}. The upper-2-estimate gives K ⊂ M·B_{ℓ²}; K is weak*-compact image, hence ℓ²-closed,
   so the Q4 issue disappears; and sup_{φ∈B_{Y*}}Σb_i|φ(x_i)| = max_ε‖Σε_ib_ix_i‖_Y ≥ C_2(Y)^{-1}‖b‖_2 when Y has
   cotype 2 and ‖x_i‖ = 1, i.e. (D) holds. Hence **a positive answer to FD-Q3 would answer Ball's cotype-2 question
   affirmatively**. Ball's question is the special case of the positive direction of Q3 in which X = Y* is a dual
   space and the ψ_j are weak*-continuous (x_i ↔ ψ_j, φ ↔ f), so that the ball is weak*-closed.
   Back in our notation, (D_c) for (X, {ψ_j}) has the following equivalent sup form: for all b ∈ S_+,
   sup_{ε∈{±1}^I} ‖Σ_j ε_j b_j ψ_j‖_{X*} ≥ c, where ψ_j acts on X by f ↦ (f, ψ_j). In words, the functionals
   ψ_j|_X satisfy a lower 2-estimate in X* in max-over-signs form (the "M-cotype" form; e.g. V. Kadets,
   arXiv:math/0312131, uses the same identity sup_{x*∈S}Σp_m|x*(x_m)| = sup_γ‖Σγ_mp_mx_m‖ in a plank-type
   context). The constructor does not state this reformulation, and it is useful. A counterexample to FD-Q3 would
   have to avoid cotype-2 behaviour of the dual span. Ball's guess does not exclude one, since (D) is weaker than
   cotype 2 of the whole space. Ball also records, for his plank theorem in Banach spaces (Theorem 11 there:
   Σw_i < 1, functionals of norm 1, a point of B_X is wanted), that "the infinite-dimensional version does not
   follow formally from the finite-dimensional, except in reflexive spaces where there is weak-compactness". He
   gets around this with a "quadratic control" (Theorem 14 there) that makes the finite solutions uniformly
   summable. This is the exact analogue of the Q4 difficulty and a candidate tool for Q4.
3. **Kislyakov's "massive sets"** (Ann. Inst. Fourier 1988, Introduction; notion attributed to a question of
   J.-P. Kahane): E is X-massive if every (a_γ) ∈ ℓ²(E) is majorized by |f̂| on E with f̂ = 0 off E and
   ‖f‖_X ≤ K‖a‖_2 — the uniform constant is built into the definition, and the spectral restriction f̂ = 0 off E is
   the "section" condition of constructor Thm 5.1. Sections are therefore a known device; Theorem 5.1 itself (uniform
   largeness of the interval sections of the *closure* ⟹ largeness of X) was not found.
4. **Block gluing for exact interpolation** (Kulikov–Saucedo–Tikhonov 2026 preprint, §3, reduction to finitely
   supported sequences): with f̂_m(2^k) = a_{m,k} exactly and spectral constraints, uniform finite solvability glues
   by Σf_m. This is the linear (exact) analogue of Thm 5.1 and shows why the inequality version (Q4) is the hard one;
   it does not contain Thm 5.1.
5. Kislyakov's 1988 duality argument (Part II, Lemma 3 / Theorem 4) is a separation argument for the KKdL
   decomposition F = G + H, not a duality characterization of largeness. Olevskii (1963/1975), Bochkarev (2021) and
   Kashin-type results concern complete orthonormal systems and divergence / Carleman-type phenomena; nothing there
   bears on Q3/Q4. Saucedo–Tikhonov (arXiv 2025, journal 2026) extend KKdL to smoothness spaces (another "large"
   space), citing the source and Kislyakov 2024; no discussion of Q3/Q4.
6. zbMATH full-text search ("coefficient problem" Nazarov; "Kahane-Katznelson-de Leeuw") returns only the source,
   Ball 2001, Lust-Piquard 1997 and Saucedo–Tikhonov 2026. Lust-Piquard's paper is a noncommutative (matrix-space)
   KKdL theorem by Nazarov's method. Its "very general version of the coefficient problem" could not be read: the
   publisher returns 403, there is no archived or repository copy, and neither Crossref nor zbMATH has an abstract.
   It is the one item a literature pass with library access should check against Q3/FD-Q3.
7. **A known general sufficient condition for largeness, not cited in NOTE: Kislyakov's "Theorem on Massiveness"**
   (S. V. Kislyakov, Trudy MIAN 155 (1981) 77–94, §2; restated in Ann. Inst. Fourier 1988, Part II §1.3). Setting:
   X a Banach space continuously embedded in L^∞(𝕋) and Φ = {φ_n} orthonormal. Condition 𝒲_ω: for every t ≥ 0 and
   every c with Σ|c_n|² = 1 there are signs such that F = Σε_nc_nφ_n = G + H with ‖G‖_X ≤ t and ‖H‖_2 ≤ ω(t). If
   ω(t) = O(t^{-β}), then X is large for Φ with a uniform bound. Elementary remark (mine): 𝒲 at a *single* scale t
   with ω(t) < 1 already gives (D_c) with c = (1 − ω(t))/t. Indeed, for c ∈ S_+,
   Σc_n|(G,φ_n)| ≥ (G, F) = ‖F‖² − (H, F) ≥ 1 − ω(t). So Q3 asks whether this single-scale correlation can replace
   approximation at all scales with a polynomial rate. That is a useful way to place the conjecture. Not relevant to
   the novelty of any audited claim.

Novelty verdicts (summary).
| Claim | Novelty |
|---|---|
| Lemma 1.1 | KNOWN (source, Part 1, src L58–68) |
| Cor 1.2 | KNOWN (trivial; implicit in source, stated in N141) |
| Lemma 1.3, Lemma 1.4 | standard reformulation / transport of structure (not claimable) |
| Prop 2.1 | NEW AS FAR AS WE CAN TELL (elementary ℓ²-sum gluing) |
| Prop 2.2 | (a) folklore lattice duality; (b),(c) immediate from Nazarov's theorems (KNOWN in substance) |
| Lemma 3.1, 3.3 | folklore / trivial |
| Lemma 3.2 | KNOWN as a remark (catalogue openness check; weak-compactness principle also stated by Ball 2001 §3.2 for planks) |
| Prop 4.1 | NEW AS FAR AS WE CAN TELL, trivial (observation on the formulation) |
| Lemma 4.2 | KNOWN in substance (the source's own gloss, src L79–82; finite-dimensional separation) |
| Prop 4.3 (Q3 ⟺ FD-Q3 ∧ Q4) | NEW AS FAR AS WE CAN TELL (elementary but useful) |
| Thm 5.1, Cor 5.2 | NEW AS FAR AS WE CAN TELL (standard correction technique; section idea ≈ Kislyakov's massiveness) |

Addendum to §8 (OpenAlex pass, 2026-12-07 00:01 UTC). The source is not indexed in OpenAlex. Its English title
(search and title filter, 1996–1999), its Russian title, and the 1996–1999 works of the author's OpenAlex profile all
return no match, so no citing-works list can be obtained there. zbMATH's citation data has one citing work, and its
full-text search adds only Ball 2001, Lust-Piquard 1997 and Saucedo–Tikhonov 2026. As a proxy, I scanned by title the
13 works OpenAlex lists as citing Lust-Piquard 1997, which builds directly on the source:
- Ball's Handbook chapter (2001) and his complex plank paper (2001);
- Verreault's plank survey (2025);
- Schur multipliers and operator spaces: Davidson–Donsig 2007; Lust-Piquard–Xu 2006; Pełczyński–Sukochev 2006;
  Christensen 2023; Marcoci–Marcoci–Persson–Popa 2015; Mukherjee 2019;
- Müller–Tomilov 2021 (operators, bases and matrices);
- Lee–Youn 2017 and Youn 2020 (random Fourier series and KKdL-type results on compact quantum groups), plus a
  related thesis (2018).
None of these titles suggests the duality conjecture or the finite-subsystem question. OpenAlex gives no abstract for
Lust-Piquard 1997. The literature verdicts above are unchanged: Q3 and Q4 are open, and the novelty table stands.
The search could not be exhaustive, because the source has essentially no machine-readable citation record.
