# Hostile audit (with literature duty) — large spaces (P014-Q3 / N141, P014-Q4 / N142)

Auditor role: hostile auditor + literature check. Audited version: `constructor_A.md` as of 2026-12-06 22:47 (22695 bytes,
§1–§7). Statements checked against `NOTE.md` v1 and against the source itself: the archived AMS-TeX draft `coe.tex`
(989 lines, fetched to /tmp from the web-archive URL given in `catalog/papers/P014.md`; not stored in the repository).
Line numbers "src L…" below refer to that file.

Status: IN PROGRESS (report written incrementally; sections are appended as they are finished).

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
