# Paper audit 2: zygmund-union (N132), version 2

Paper auditor 2, independent of paper auditor 1. I did not read `AUDIT_paper_1_v2.md` or `code_audit1_v2/`.

- Object: `paper/zygmund-union/main.tex` md5 `fc11856b72f9a4a69df19e1f4bfd5206` (identical to the file in commit c0d0f834
  and at HEAD). `main.pdf` is the working-tree file, md5 `79f8f3a8f8037c743fdacc7d525100d9`; c0d0f834 holds the source
  and code, and its PDF is still that of version 1 ("PDF held until final"). Version 1: b97c4ecf.
- Text diff: `git diff b97c4ecf c0d0f834 -- paper/zygmund-union/main.tex` gives 164 insertions and 8 deletions. Every hunk
  was read: the macros `\diam` and `\cq`, the abstract, §1.3 (new paragraph), §1.4 (new paragraph), §1.5, §1.6, the
  Organization paragraph, the opening of §9, the paragraph after Question 9.1, the paragraph on A_p, the end of §9,
  §10 (new) and §11. No PDF was diffed or regex-processed; only `pdfinfo` was used on PDFs.
- Read: `targets/ROLES.md`, `STATUS.md`, `targets/zygmund-union/AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`,
  `blind_reconstruction_B.md`, `blind_statements_B.md`, and `NOTE.md` §1.
- Scratch code and outputs are in `paper/zygmund-union/code_audit2_v2/` (48 KB). Every run used `nice -n 10 timeout 600`
  with one thread.

## Verdict: **PASS WITH FIXES** (one required wording fix)

All new mathematics is correct and complete as written. That covers Lemma 10.1, Remark 10.2, Proposition 10.3 with its
certificate, Remark 10.4, Proposition 10.5, Remark 10.6, Lemma 10.7, Corollary 10.8, and Remarks 10.9 and 10.10. Every
number I checked is right. The code reruns are byte-identical, and the build is clean (22 pages). The one required fix is
a sentence in §11 that is literally false and inconsistent with §1.5, Remark 10.2(3) and §9.

## Required fix

**R1. §11, line 750.** As written, the test case "is not a special case". But Question 9.1 *is* a special case of (S) for
R = 2: Remark 10.2(3) calls it "the case (1,2) of (S)", and §9 says that "a negative answer would disprove (S) for R=2".
The intended meaning, that it is not a proper subcase of the (1,2) case, is what §1.5 says with "not a simplification".

- Old: `By Lemma~\ref{lem:padding} it is not a special case: it is equivalent to (S) for all pairs`
- New: `By Lemma~\ref{lem:padding} it is not a simplification: it is equivalent to (S) for all pairs`

The old string occurs exactly once in `main.tex`.

## 1. Mathematical checks of the new proofs

### Lemma 10.1 (padding)

**(a) The claim.** Let S ⊂ [−M, M] and Z = {M4^j : 1 ≤ j ≤ k}, and let r = x − y > 0 with x, y ∈ S ∪ Z.
- If x, y ∈ S, then r ≤ 2M.
- If x = M4^j and y ∈ S, then r ∈ [M4^j − M, M4^j + M].
- If x = M4^j and y = M4^l with l < j, then r = M(4^j − 4^l) ∈ [3M4^{j−1}, M4^j − 4M]. The value l = j − 1 gives the
  lower end and l = 1 the upper end.

Both of the last two ranges lie in I_j = [3M4^{j−1}, M4^j + M], because M4^j − M ≥ 3M4^{j−1}. The intervals [1, 2M],
I_1, I_2, … are pairwise disjoint, because 2M < 3M and M4^j + M < 3M4^j. So a value r ∈ I_j forces x = M4^j and
y = M4^j − r, and it has exactly one representation. A value r ≤ 2M has N_S(r) ≤ R(S) representations. Hence
R(S ∪ Z) ≤ max{R(S), 1}, and by symmetry R(S ∪ (−Z)) ≤ max{R(S), 1}. The statement holds for every finite S ⊂ [−M, M];
no bound on R(S) is needed.

**(a) The construction.**
- i(x_j) = b_j + M4^j ≥ 3M and i(a_j) = M4^j − a_j ≥ 3M.
- The map sends x_j to b_j and a_j to y_j. It is injective with image B, because b_j ∈ [−M, M] and y_j ≥ 4M.
- A ∩ B = ∅, because x_j ≤ −4M, y_j ≥ 4M and S_1 ∩ S_2 = ∅.
- R(A) ≤ 1 and R(B) ≤ ρ follow from the claim, since S_1 ∪ S_2 ⊂ [−M, M] and ρ ≥ 1.
- The degenerate cases (one S_i empty, M = 1, negative elements) are covered.

**(b).** c_test(m) = 1/T(m), and T(m) ≤ Φ_{1,2}(m). The converse goes through Lemma 2.1: (a) to shrink E and for
monotonicity, (b) for finite subsets, and (d) for S_2 ⊂ Λ_2∖Λ_1. The Sidon variant is the same argument with ρ = 1. The
convention 1/∞ = 0 is stated. Correct.

**Script check** (`check_padding.py`; result: 0 failures):
- the claim, for 1500 random S with R(S) up to 50, both signs, with the interval bookkeeping;
- the construction exactly as written (x_j ↔ b_j, a_j ↔ y_j), for 2973 instances with ρ ∈ {1, 2}, including empty
  pieces and edge cases;
- Remark 10.2(3), for 1500 instances.

### Remark 10.2
- (1): Lemma 4.1 (`lem:glue`) keeps the two bounds separately. Correct.
- (2): Correct. Optional wording: see O1.
- (3): If R(Λ_1) = 0, then #Λ_1 ≤ 1. Adding one point λ_0 adds at most the two representations (λ_0, λ_0 − r) and
  (λ_0 + r, λ_0), so R ≤ R(Λ_2) + 2 and (1.3) applies. Every case (R_1, R_2) with R_i ≥ 1 contains the case (1, 1), so
  "smallest open case" is correct.

### Proposition 10.3(a)

**Reduction.** The map j ↦ a + dj multiplies differences by d. The restriction of a splitting is a splitting, and
Lemma 10.1(a) realizes a splitting inside a test-case union.

**[0,9).** The splitting {0,1,4,6} ∪ {2,3,5,7,8} is valid.

**Hand proof that [0,10) has no splitting.** Every step checks out:
- #S_1 ≤ 4, because a 5-element Sidon set has diameter at least 10.
- #S_2 ≤ 6, because C(#S_2, 2) ≤ 2·8 + 1 = 17 < 21.
- The sorted gaps are at least (1,1,2,2,3) and sum to at most 9, so they are exactly 1,1,2,2,3, with s_1 = 0 and s_6 = 9.
- The two 1s are not adjacent, and at most one adjacent pair is {1,2}. The words "as three consecutive gaps add up to
  at least 4" are not needed for this step (see O8).
- Three cases, by how many 1-gaps sit at an end:
  - none: the 1s are in positions 2 and 4, which gives four pairs, at most two of which contain the 3. Excluded.
  - one: three pairs, so the gaps are (1,3,1,2,2) or the reverse. Then S_2 = {0,1,4,5,7,9} with N(4) = 3.
  - two: the gaps are (1,3,2,2,1) or (1,2,2,3,1). In both, S_1 contains a 3-term progression.

**Automated confirmation** (`check_splittings.py`):
- Of the 30 orderings of (1,1,2,2,3), the ones with non-adjacent 1s and at most one {1,2} pair are exactly the four
  orderings of the proof.
- Only (1,2,2,3,1) and (1,3,2,2,1) give R(S_2) ≤ 2, and both complements have R = 2.
- The 6-element R ≤ 2 subsets of [0,10) are exactly {0,1,3,5,8,9} and {0,1,4,6,8,9}. There is no 5-element Sidon subset.

**Exhaustive count.** A depth-first search over Sidon sets S_1 (a different method from `splittings.py`) gives the counts
2,4,7,12,19,26,27,22,14,0,0,0, as stated.

### Proposition 10.3(b) and its certificate

**Logic.**
- The formulas for M_S and ĉ_J(r) = sin(πr/4)/(πr) are right, and ∫_J|f|² = vᵀM_S v holds for real v.
- A vector v with q(v) < 2.1212·10⁻¹⁵ gives c_test(1/4) < 2.1212·10⁻¹⁵, through a test-case pair containing S.
- C(J, A∪B) ≥ C(J, S) ≥ 1/q(v) = 4.7145·10¹⁴ > 4.714·10¹⁴.

**Witnesses and paddings.**
- R(J_A) = 1, R(J_B) = 2, J_A ∩ J_B = ∅, #S = 20, R(S) = 13 and S ⊂ [1, 61].
- Both paddings were rebuilt and checked in exact integers: Lemma 10.1(a) (M = 61, min i = 243) and the second script's
  (L = 1211, min i = 9747). Both satisfy every test-case condition.
- The same holds for the 26-element witness (min i = 486 and 18287) and the 20-element witness.

**Script logic.** In `certificate_exact.py` the table SIN = sin(πr/4) on residues mod 8 is right (including negative r,
since Python's % is nonnegative). Also q = 1/4 + (α + β√2)/(π vᵀv) with β = Σ v_i v_j b/(2r).

**Independent rigorous check** (`check_inertia.py`). This uses Sylvester's law of inertia: an LDLᵀ factorization of
M_S − tI in Arb ball arithmetic at 640 bits, accepted only if no pivot ball contains 0. It needs no eigenvector, no
Rayleigh quotient and no Rump enclosure. Rigorous brackets:

| quantity | bracket |
|---|---|
| λ_min(M_{J_A∪J_B}) | (2.12110835654325221·10⁻¹⁵ ∓ 10⁻³³) |
| λ_min(M_{J_A∪J_B}) | < 2.1212·10⁻¹⁵ |
| λ₂(M_{J_A∪J_B}) | (3.065, 3.075)·10⁻¹² |
| 26-element witness | (1.3888146263431505520·10⁻¹⁶ ∓ 10⁻³⁴), and < 1.3889·10⁻¹⁶ |
| 20-element witness | (1.69385, 1.69395)·10⁻¹⁵ |
| λ_min(M_{[0,9)}) | (1.1765, 1.1775)·10⁻¹¹ |
| λ_min(M_{[0,12)}) | (8.585, 8.595)·10⁻¹⁶ |
| 40-element padded union of `certificate_exact.py` | (2.12110775, 2.12110785)·10⁻¹⁵ |
| 40-element union of the Lemma 10.1(a) padding | ≤ the value for S |

Two negative controls are correctly rejected.

**Stated numbers.** All match the outputs.
- "q(v) = 2.12110835654325221·10⁻¹⁵ up to an error less than 10⁻³³" holds for both scripts: the deviations are
  8.0·10⁻³⁴ (Arb) and 7.9·10⁻³⁴ (exact). The margin is small but the claim holds.
- 5549 ≈ "about 5500".
- The Arb ball has radius 1.27·10⁻³⁵ < 10⁻³⁴.
- 1/upper = 4.7145163·10¹⁴.

**The arc (Remark 10.4(1)).** J ∈ 𝒜_1, so Theorem 1.5 bounds C(J, ·) on 𝒰_2. The certificate therefore bounds the
constant c_test(1/4) from above and says nothing about whether it is positive. The remark, §1.3, §9 and §11 all say so.

### Proposition 10.5 (two-scale sets)

**Facts (i)–(iv).** All correct. For (iv), Cauchy–Schwarz gives
Σ_{t≠0} |ĉ_H(t)|/|t| ≤ (μ(H) − μ(H)²)^{1/2} (π²/3)^{1/2} ≤ π/(2√3).

**Step 1 (Fourier expansion and scale separation).**
- ĉ_E(r) = μ(H)ĉ_{E_1}(r) + Σ_{t≠0} ĉ_{F_1}(r/D_1 − qt) ĉ_H(t). It vanishes for D_1 ∤ r, because D_1 | D_2.
- |s_t| ≥ q|t| − q/2 ≥ q|t|/2, because |r| ≤ d ≤ D_2/2. So s_t ≠ 0 and (ii) applies, giving the bound
  (2k_1/(πq))·π/(2√3) = k_1/(√3 q).
- For r = 0, |s_t| = q|t|, which gives k_1/(2√3 q).

**Step 2 (L⁴ bound).**
- The number of r with |r| ≤ d and D_1 | r is 2⌊d/D_1⌋ + 1 ≤ q + 1 ≤ 2q.
- (Σ|ŵ|²)^{1/2} ≤ k_1 (2/(3q))^{1/2}.
- Lemma 2.2(b) with J = 2 gives ‖u‖ ≤ 2(1+R)^{1/2}‖f‖², so ε_q is as stated.

**Steps 3–4.**
- ε_q ≤ m/(4K_1) ⟺ q ≥ (128/3) k_1²(1+R)K_1²/m².
- μ(H) ≥ m − k_1/(2√3 q) ≥ m/2.
- So ∫_E|f|² ≥ (m/(2K_1) − m/(4K_1))‖f‖².
- Theorem 1.5 is applied to F_1′ ⊂ F_1 with μ(F_1′) = m > 0.

**Step 5 (small q, and the case D_1 > 1).**
- χ_{E_1} and ψ are 1/D_1-periodic, so the residue classes mod D_1 are T_E-orthogonal.
- #Λ_ρ ≤ ⌊d/D_1⌋ + 1 ≤ ⌊q/2⌋ + 1 ≤ ⌊(q_0−1)/2⌋ + 1 = ⌈q_0/2⌉ = J_0.
- c_J is nonincreasing in J (Lemma 2.4), so sets with fewer than J_0 elements are covered.
- The case D_1 > 1 enters only through Step 1 (D_1 ∤ r), Theorem 1.5 for preimages, and this decomposition. All three are
  correct.

**Numerical check** (`check_twoscale.py`). This covers 190 instances: D_1 ∈ {1,2,3,5}, q up to 40, k_1 ≤ 3, F_1 = 𝕋,
and H with up to 7 arcs. It is run in the extreme case D_2 = 2d, with exact Fourier coefficients computed from the
interval structure.
- |ĉ_E(r)| ≤ 4.3·10⁻¹⁵ off D_1ℤ (rounding level).
- The largest ratio of the observed quantity to its bound is 0.34 in Step 1, 0.58 for the mass inequality, and 0.082 for
  ‖T_E − μ(H)T_{E_1}‖/ε_q on L²_Λ.

### Remark 10.6
- The fat-Cantor argument is correct: E is closed with empty interior, and a preimage of an arc set contains an open U,
  so U∖E is a nonempty open set.
- E_D = ⋃_{0≤j≤(D−1)/2} [j/D, (j+½)/D], plus the point ½ when D is even. That is ⌈D/2⌉ arcs of length 1/(2D) with gaps
  of 1/(2D) between them. Checked for D = 2..80.
- Rotation argument: D′ points spaced 1/D′ apart cannot all lie in [0, ½] unless D′ = 2 and x ∈ {0, ½}. So a subset of
  [0, ½] invariant under x ↦ x + 1/D′ with D′ ≥ 2 is null.
- k ≥ ⌈D/2⌉: each arc of F of positive length lies in one component of E_D, since the gaps have positive length.
- Correct.

### Lemma 10.7, Corollary 10.8, Remark 10.9
- Lemma 10.7: P∖{0} ⊂ Δ, the matching argument, the bathtub bound for 0 ≤ Φ ≤ 1, β nondecreasing, L¹ ≤ L², and
  Lemma 2.2(b) with J = 2. #Δ = 4L recovers Lemma 6.1(a).
- Corollary 10.8:
  - The product inequality gives ε ≤ 2ρk/(π√L) ≤ η/(2 + 2(1+R)^{1/2}).
  - β′ ≤ 2 gives c ≥ β(m) − η.
  - #Δ ≤ (4L+1)^ρ.
  - Correct, and the bound does not depend on the D_j.
- Remark 10.9: with η = β/2 one gets K = 2/β. Remark 6.2 shows the level β cannot be raised. The stated obstruction is
  described accurately.

### Remark 10.10
- The ranges P_{B_d} are orthogonal, so X_E*X_E = Σ_d X^{(d)*}X^{(d)}.
- A ∪ B_d ⊂ A ∪ (A + d), so Theorem 1.2 gives K = F_{1,2}(m) ≥ 1/m.
- The (a)⇒(c) proof uses only the given pair and E. It gives n_1 + n_2 ≤ (R(A) + R(B_d)) m(1−m)/δ² with δ = 1/(4K),
  which is ≤ 48m(1−m)K². This is correct; 32 also works, because R(B_d) = R(A_d) ≤ 1 (see O4).
- Both directions of the equivalence go pair by pair. (c)⇒(a) needs (N2) for all E′ with the pair fixed, and the
  hypothesis supplies exactly that, with (N1) from Lemma 2.2 on 𝒰_2.
- The rank-one example has orthogonal ranges and a common domain, with joint count #I. Correct.

## 2. Flagged items (`STATUS.md`, "Flagged items")

| item | result |
|---|---|
| Remark 10.4(3), the blind's bound | 26-element witness: R = 1 and R = 2 confirmed; q(v) and c_test(1/4) < 1.3889·10⁻¹⁶ confirmed independently. Labelled correctly as "not among the statements verified" in Remark 10.4(3) and §1.6; the abstract and introduction use only 2.1212·10⁻¹⁵. |
| Remark 10.4(2), [0,12) | λ_min ∈ (8.585, 8.595)·10⁻¹⁶ rigorously; R([0,12)) = 11, so (1.3) applies. Correct. |
| Remark 10.6, ⌈D/2⌉ and the rotation | correct (above) |
| Remark 10.10, the count and the example | correct (above) |
| Remark 10.2(3), R(Λ_1) = 0 | correct (above) |
| Remark 10.9, wording | accurate |
| §1.6 as a whole | matches the who-checked table in `STATUS.md` and `AUDIT.md`. It is not exhaustive: the hostile-only Remarks 10.2(2),(3), 10.4(1) and 10.9 are not listed (see O9). |

## 3. Consistency
- **Abstract.** The new sentences (two-scale bound; test case equivalent to the whole (R ≤ 1, R ≤ 2) case; progressions
  of at most 9 terms; C > 4.7·10¹⁴ for an arc of length 1/4) match Lemma 10.1(b), Proposition 10.3 and Proposition 10.5.
- **§1.3–§1.5.** The descriptions match §10, including the fact that the arc certificate does not bear on the answer.
  The Fejér credit (§1.4) is consistent with Remark 10.6.
- **§9.** The opening no longer says "the simplest". Remark 10.2(1),(2) is used correctly. The A_p restriction remark,
  the Proposition 10.5 exclusion and the "dense cluster" sentence are all correct.
- **"Simplest".** The word now occurs only in the title of Nazarov's preprint. The test case is "not a simplification"
  (§1.5), "the whole case" (abstract, §1.5) and "the case (1,2) of (S)" (Remark 10.2(3)). The exception is §11's "not a
  special case", which is R1.
- **Numbering** (from the fresh `.aux`):
  - Question 9.1 and §1.6;
  - Lemma 10.1, Remark 10.2, Proposition 10.3, Remark 10.4;
  - Proposition 10.5, Remark 10.6, Lemma 10.7, Corollary 10.8, Remark 10.9, Remark 10.10;
  - §11.

  This matches `STATUS.md`. All new cross-references use `\ref`. The only hard-coded numbers point into [Na1], [Ko] and
  [Sa] and are unchanged from version 1.
- **Credit (§1.4).** It rates §10 as "of a simpler kind", calls Proposition 10.5 elementary (Fejér's lemma), and
  calls Lemma 10.7 and Corollary 10.8 routine. This is appropriate.
- **Bibliography.** Unchanged from version 1.

## 4. Code reruns
All six scripts in `code/` were rerun from a copy in `/tmp`. Every output is **byte-identical** to the stored `.txt`:
`splittings` 8345749b, `splittings_hand` 3d5dad35, `certificate_arb` ca9de454, `certificate_exact` f84849ed, `checks`
06ba677c, `smallest_case` d9a31e68. The four new scripts take 0.02–0.7 s each, consistent with "each runs in a few
seconds". The script md5 values match `STATUS.md`.

## 5. Author line, acknowledgment, names
- Author: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. `pdfauthor={Curated by Paata Ivanisvili}`, and
  pdfcreator and pdfproducer are empty. `pdfinfo` on both the fresh and the working-tree PDF shows Author "Curated by
  Paata Ivanisvili" with Creator and Producer empty.
- Acknowledgment (l. 753): exactly the required sentence, compared character by character with the task statement.
- A case-insensitive search for company, lab and product names in `main.tex` and `code/` finds only that line.
- There is no "@" in `main.tex` or in `code/`.
- There are no affiliations. The only institutions are in the bibliography entries [Ko] and [Na2], unchanged from
  version 1.

## 6. Build
- `main.tex` was copied to `/tmp/zu_a2v2/build` and built with `pdflatex` three times. Every pass exits with 0.
- `main.log` has no warnings, no undefined references or citations, and no overfull or underfull boxes. The output
  contains no "??".
- **22 pages**, the same as the working-tree `main.pdf`.

## 7. Optional suggestions (not required)
- **O1. Remark 10.2(2), l. 635.** "which may be chosen arbitrarily;" → "which may be any bijection of $A$ onto $B$ that
  increases every element;". The current wording ignores the constraint i(a) ≥ 1.
- **O2. Remark 10.2(3), l. 637.** "This is the smallest case that remains open:" → "The case $(1,1)$ is the smallest
  case that remains open:". In the current text, "This" could be read as Question 9.1.
- **O3. §1.5, l. 158.** "(Remark~\ref{rem:padding})" → "(Remark~\ref{rem:padding}(3))".
- **O4. Remark 10.10, l. 745.** "and $R(A)\le1$, $R(B_d)\le2$; so it shows that $|X^{(d)}|$ has at most
  $48m(1-m)K^2$" → "and $R(A)\le1$, $R(B_d)=R(A_d)\le1$; so it shows that $|X^{(d)}|$ has at most $32m(1-m)K^2$". The
  current text is correct; this only sharpens it.
- **O5. Proof of Proposition 10.3(b), l. 654.** "Let $S=J_A\cup J_B$ and $\mu(J)=1/4$." → "Let $S=J_A\cup J_B$, and note
  that $\mu(J)=1/4$."
- **O6. Same place.** "We take for $v$ a rounded bottom eigenvector of $M_S$ and evaluate" → "We take for $v$ a bottom
  eigenvector of $M_S$, rounded in two different ways, and evaluate". The two scripts round differently (200-bit dyadic
  versus 30 decimal digits), so there are two vectors. Both satisfy the stated bound.
- **O7. Remark 10.6, l. 702.** After "that is uniform in $D$", one could add "(nor through Lemma~\ref{lem:elem}(a): a subset of
  $E_D$ of positive measure of the form $\{x:D'x\in F\}$ with $F\in\cA_k$ has $D'=1$ and measure at most $k/(2D)$)".
- **O8. Proof of Proposition 10.3(a), l. 652.** The clause "as three consecutive gaps add up to at least $4$," can be dropped.
  "At most one pair {1,2}" already follows from N_{S_2}(3) ≤ 2.
- **O9. §1.6.** The list "checked by the audit only" could also name Remarks 10.2(2),(3), 10.4(1) and 10.9, matching
  `STATUS.md`.

## 8. Scratch files (`code_audit2_v2/`)
| script | output |
|---|---|
| `check_padding.py` | `check_padding.txt`: Lemma 10.1(a) claim and construction, Remark 10.2(3); 0 failures |
| `check_splittings.py` | `check_splittings.txt`: splitting counts (DFS over Sidon sets), every step of the hand proof |
| `check_inertia.py` | `check_inertia.txt`: witness properties, both paddings for three witnesses, rigorous inertia brackets, negative controls |
| `check_twoscale.py` | `check_twoscale.txt`: Proposition 10.5 Steps 1–2, counts of Steps 2 and 5, the E_D arc count |

## Confirmation round (version 2, revision 1)

**Verdict: PASS.**

- Object: source commit 3d86b0c2. `main.tex` md5 `0b970c85efea48986cb32ca8106703ac`, the same in the working tree and
  in the commit. `main.pdf` md5 `c4e430969a983b4ad85a528102bd7c74` (working tree, not committed).
- **R1 is resolved verbatim.** `git diff c0d0f834 3d86b0c2 -- paper/zygmund-union/main.tex` (text only) changes a
  single line, line 750. A word-level diff shows exactly one change on it: "special case:" → "simplification:". The
  new sentence reads "By Lemma~\ref{lem:padding} it is not a simplification: it is equivalent to (S) for all pairs …".
  The old string no longer occurs. The file still has 786 lines.
- **Nothing else changed in `main.tex`.** The commit also adds the two audit reports, the scratch directories and
  entries in `REVISIONS.md` and `STATUS.md`. `REVISIONS.md`, "Version 2, revision 1", describes the change accurately.
  My `AUDIT_paper_2_v2.md` and `code_audit2_v2/` in the commit are identical to what I wrote.
- **Rebuild.** `main.tex` was extracted from 3d86b0c2 into `/tmp/zu_a2v2/build_r1` and built with `pdflatex` three
  times. Every pass exits with 0. The log has no warnings, no undefined references or citations, and no overfull or
  underfull boxes; the only text match is the `infwarerr` package banner. The output contains no "??".
- **Result.** 22 pages. Author "Curated by Paata Ivanisvili", with Creator and Producer empty, on both the fresh PDF
  and the working-tree `main.pdf`. The numbering is unchanged (Lemma 10.1, Proposition 10.3, Proposition 10.5,
  Remark 10.10, §11).
- The optional suggestions O1–O9 were not applied. That is fine, since none was required.
