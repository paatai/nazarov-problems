# AUDIT_paper_1 — paper/lattice-lebesgue (paper auditor 1 of 2)

**Status (2026-12-07 18:44 UTC): VERSION 2 RE-REVIEW: PASS (main.tex md5 a479075d…, main.pdf md5 1654a485…; section "Version 2 re-review" at the end). Version 2 audit: PASS WITH MINOR REVISIONS (R6, R7), both applied. Earlier: round 1 PASS WITH MINOR REVISIONS (R1–R4); re-review round 1: required R5, resolved in version 2.**

Paper audited: `paper/lattice-lebesgue/main.tex` / `main.pdf` (15 pp.), as committed at the start of this audit.

## Duty 1 — Blind checks of items 1–9 of "Statements beyond the verified list"

Protocol: for each item I read only the statement in `main.tex` (Section 1, and the statement environments of Lemma 2.4,
Remark 2.5, Corollary 2.6, Remark 3.1, Lemma 4.2, the sector definition and Lemma 5.2, Definition 5.3, Remark 5.4, Lemma 6.1),
derived it, and wrote the derivation below; only then did I read the paper's proof.

### Blind derivations (written before reading the proofs)

1. **Thm 1.2(i).** Ball B̄(λx₀+b, λr) ⊃ cube of half-side h = λr/√n ⊃ a + Q_N, a_j = ⌈c_j − h⌉, N = ⌊2h⌋ (Lemma 2.7(a)).
   For k ∈ Z^n ∩ (λW+b): |k_j − a_j| ≤ 2λD + 1 (uses |x₀,j| ≤ D − r, h ≤ λr). With C ≥ 3D√n/r and N ≥ 2h − 1:
   CN ≥ 6λD − 3D√n/r ≥ 2λD + 1 because max{1, n/r²} ≥ √n/r gives 4λD ≥ 4D√n/r ≥ 3D√n/r + 1 (D ≥ r). N ≥ 2N₀ − 1 ≥ N₀ from
   λ ≥ √n N₀/r; N ≥ 2√λ − 1 ≥ √λ from λ ≥ n/r² and λ ≥ 1, so ln N ≥ ½ ln λ ≥ 0. Conclusion with 2^{−n}: **derived**.
2. **Thm 1.2(ii).** Negation gives N_j → ∞, R_j with ‖R_j‖ < j⁻¹ lnⁿ N_j; Bertrand prime N_j/2 < p_j ≤ N_j (N_j chosen so that
   p_j increase) makes R_j admissible at scale p_j with constant 2C and ‖R_j‖ < 2ⁿ j⁻¹ lnⁿ p_j. Z = ⋃_j p_j⁻¹(R_j ∖ Q_{p_j}).
   At scale p_i the j ≠ i part contributes only points p_i m with m ∈ Z^n ∩ [−2C,2C]^n (coprimality), at most (4C+1)ⁿ points; the
   triangle inequality gives L_{p_i}(W) ≤ ‖R_i‖ + (4C+1)ⁿ = o(lnⁿ p_i). Borel, ball B̄((½,…,½),⅓) ⊂ [1/6,5/6]ⁿ, null difference:
   **derived**.
3. **Cor. 2.6.** U ∈ GL_n(Z) with first row (1, M, …, M^{n−1}) and the identity in the other rows is injective on first coordinates of
   A for M large; Lemma 2.1(c) and Hanson (fibres are single points) or MPS on each line give ‖A‖ ≥ C₀H_{|A|} ≥ C₀ ln(1+|A|).
   (Equivalently the limit ∫|F_A(t, Mt, …)|dt → ‖A‖.) Second part: |A| ≥ Nⁿ with N = ⌊2λr/√n⌋ ≥ 1. **Derived**, but the
   statement needs Z^n ∩ (λW+b) finite (W bounded), see below.
4. **Rem. 2.5.** Hardy's inequality Σ_{m≥0}|c_m|/(m+1) ≤ π‖f‖₁ for analytic f, applied for fixed y to e(−m₀t)F_A(t,y), gives
   Lemma 2.4 with C₀ replaced by 1/π. **Derived** ("such an inequality" — with constant 1/π, not C₀; DEKL to be checked).
5. **Rem. 3.1(a).** Λ_N(W_R) = Q_N ∪ R = R; W_R ∖ [0,1)ⁿ ⊂ N⁻¹R finite. An argument whose constants depend only on the null-set
   class of W, applied to the class of [0,1)ⁿ, gives ‖R‖ ≥ c lnⁿ N for N ≥ N₀ and all finite R ⊃ Q_N; this implies (Q*_n) for
   every C. **Derived** (commentary; "stronger" in the sense "implies").
6. **Lemma 4.2, Thm 1.7.** Lemma 2.4 with μ = u; for integer levels m ∈ [u, x₀,₁) the section K_m contains (n−1)-balls of every
   radius < ρ(m−u)/d, d = x₀,₁ − u ≥ ρ (cone from points of K near the infimum); induction hypothesis and Lemma 2.7(c) give
   ≳ (C₀a_{n−1}/(3n)) lnⁿ(ρ/(2b_{n−1})), with ample room for a_n = C₀a_{n−1}/(6n), b_n = 64b_{n−1}; fibres at levels ≥ x₀,₁
   are not used (general form fine). Thm 1.7: apply U; UB̄(x₁,r₁) ⊃ B̄(Ux₁, ρ₁); K = λUW₋ + Ub; centre level < u + λs₀ so the
   fibres below the centre are those of K; ρ = λρ₁ ≥ b_n. Second form: ln(λρ₁/b_n) ≥ 2^{−1/n} ln λ ⟺
   λ ≥ (b_n/ρ₁)^{1/(1−2^{−1/n})} when b_n ≥ ρ₁, and λ ≥ 1 otherwise. **Derived.**
7. **Lemma 5.2, Cor. 1.6 constants.** In coordinates (ξ̂, ξ̂^⊥) at x*, the half-plane condition forces (ψ₀−α, ψ₀+α) ⊂ (−π/2, π/2);
   the line X = h = s/|ξ| meets the sector in {(h, h tan ψ): cos ψ > h/ρ}; h < ρ sin(α/2) removes at most α/2 at each end of an
   angle interval of length 2α, leaving an open ψ-interval of length ≥ α; tan′ ≥ 1 gives an open segment of length ≥ αh.
   (a): conv({z} ∪ B̄(x₀,r)) ⊂ W, chord through the centre of (1−t)z + tB̄(x₀,r) has length 2tr; with ξ·z − u₋ ≤ s/2 one gets
   length ≥ rs/d for s ≤ d, so κ = min{1, r/d}, s₀ = min{1, d/2} work. (b): a minimiser x* ∈ ∂Ω of ξ·x on Ω̄ and the cone
   {y₂ − x*₂ > M|y₁ − x*₁|} ∩ B(x*,ρ) ⊂ Ω, half-angle arctan(1/M). (c): B(x*,ρ) ∖ ∂W is a finite union of open sectors, one of
   which lies in int W because W = cl int W. (d): trivial. **Derived.**
8. **Rem. 5.4(b), (c).** A Lipschitz graph with infinitely many corners accumulating at a point is Lipschitz, is not a polygon and
   has no boundary piece with nonzero curvature. In (c): sections x₁ = s (0 < s ≤ 1) are closed segments of length 2s²; in the
   direction (−1,0), u₋ = −2 and the sections x₁ = 2 − s, 0 < s < 1, are single points, so (H) fails for every κ, γ, s₀.
   **Derived.**
9. **Lemma 6.1, Thm 1.8, Cor. 1.9.** If H ∩ Z^n ≠ ∅ then H ∩ Z^n = k₀ + Λ with Λ = Z^n ∩ (H − k₀) a subgroup of rank ≤ n − 1;
   its image in (Z/qZ)ⁿ is generated by ≤ n − 1 elements of order dividing q, so H meets ≤ q^{n−1} residue classes — **for every
   integer q ≥ 1, prime or composite**; hyperplanes without lattice points meet none. p q^{n−1} < qⁿ. Thm 1.8: the free coset
   a + qZ^n meets Λ_N(W) only inside NW₀; Lemma 2.8 gives L_N(W) ≥ ‖Z^n ∩ ((N/q)W₀ − a/q)‖ ≥ Φ(N/q). Cor. 1.9 with
   q = p_N + 1 ≤ 2N^{1−ε} (uses ε ≤ 1): (i) and (ii) immediate; (iii) (ε ln N − ln(2b_n/r))ⁿ ≥ ½(ε ln N)ⁿ for large N, and
   (ε ln N − ln 2)² with N^ε/2 ≥ λ₀. **Derived.**

### Comparison with the written proofs, and verdicts

| item | paper's proof vs. mine | verdict |
|---|---|---|
| 1. Thm 1.2(i) | Same route (cube in the ball, integer corner b, Λ − b ⊂ [−2λD−1, 2λD+1]ⁿ). The paper's chain is tighter than mine: λ ≥ √n/r from max{1, n/r²} ≥ √n/r; M ≥ ℓ − 1 ≥ λr/√n ≥ 1; CM ≥ 3λD ≥ 2λD + 1 since λD ≥ λr ≥ √n ≥ 1; M ≥ λr/√n ≥ N₀(C); λr/√n ≥ λ^{1/2} ≥ 1. Every step checked. | **VALID** |
| 2. Thm 1.2(ii) | Same idea; the paper removes R_i ∩ p_iZⁿ instead of Q_{p_i} from the scale-p_i layer, so the other layers contribute nothing (coprimality) and the exceptional set is E_i = (R_i ∩ p_iZⁿ) ∖ Q_{p_i}, \|E_i\| ≤ (4C+1)ⁿ. Bertrand applied to ⌊N/2⌋ ≥ 2 gives N/2 < p_i ≤ N; N ≥ 2p_{i−1}+1 gives p_i > p_{i−1}; η = 2^{−n}/i and ln N ≤ 2 ln p_i give ‖R_i‖ < i⁻¹ lnⁿ p_i. Borel, ball, null set, W ⊂ [−2C,2C]ⁿ: correct. (iii) correct (contains a ball of radius 2r ⇒ closed ball of radius r). | **VALID** |
| 3. Cor. 2.6 | The paper uses the limit form (Kronecker map φ(k) = Σ k_jM^{j−1}, injective for M > 2 max\|k_j\|; Fejér approximation of \|F_A\| by a real trigonometric polynomial P; ∫₀¹P(γ_M) = ∫P for M large). Correct (P real since Fejér means of a real function are real). Second claim correct. **But** the statement does not say that W is bounded, and ‖Zⁿ ∩ (λW+b)‖ is defined only for finite sets (§1.1). See R1. | **VALID WITH FIXES** (R1, one word) |
| 4. Rem. 2.5 | Hardy's inequality for fixed y gives Lemma 2.4 with constant 1/π; "such an inequality" is accurate. DEKL (2.62)–(2.67) checked in the source (Duty 4): (2.62) is the Hardy–Littlewood inequality, and (2.63)–(2.67) run the fibre decomposition with weights 1/(γ+1). The last sentence (MPS needed for arbitrary finite fibres) is correct. | **VALID** |
| 5. Rem. 3.1(a) | Λ_N(W_R) = Q_N ∪ R = R and W_R ∖ [0,1)ⁿ ⊂ N⁻¹R finite: correct. The "Hence" sentence is a correct conditional (constants depending only on the null-set class of W, applied to the class of [0,1)ⁿ); "stronger than (Q*_n) for every C" is correct in the sense "implies". | **VALID** (commentary) |
| 6. Lemma 4.2, Thm 1.7 | Same as my derivation, with the infimum handled by w ∈ K, w₁ < u + ½, D′ = x₀,₁ − w₁ > ρ/2 ≥ 32. Checked: s ∈ (i − ½, i + 1); for 1 ≤ i ≤ D′ − 1, m < x₀,₁ and the section contains a ball of radius ≥ ρi/(2D′); i₀ + 1 ≤ D′/32 + 2 ≤ D′ − 2 ≤ I; ρi₀/(2D′b_{n−1}) ∈ [1, 2); ρI/(2D′b_{n−1}) ≥ 16ρ/b_n ≥ 16; lnⁿ 2 ≤ ½ lnⁿ x for x ≥ 16; C₀a_{n−1}/(6n) = a_n. Fibres at levels ≥ x₀,₁ are only used through Lemma 2.4 (nonnegative terms), so the general form is right. Thm 1.7: U B̄(x₁,r₁) ⊃ B̄(Ux₁, ρ₁); inf_K x₁ = λu₋ + ξ·b; for integer m < x₀,₁ the preimage x has ξ·x < ξ·x₁ < u₋ + s₀, so A_m = Z^{n−1} ∩ K_m. Second form: both cases b_n/ρ₁ ≥ 1 and < 1 handled. | **VALID** |
| 7. Lemma 5.2, Cor. 1.6 constants | Sector lemma: the paper shows \|ψ₀\| ≤ π/2 − α by contradiction (a point with cos ψ < 0 at radius ρ/2), then uses only the middle half \|ψ − ψ₀\| < α/2, where cos ψ > sin(α/2), so t/cos ψ < ρ; tan′ ≥ 1 gives length ≥ αt. Checked, including the symmetric case. (a): θ ∈ [s/(2d), 2/3], length 2rθ ≥ rs/d; κ = min{1, r/d}, s₀ = min{1, d/2} correct. (b): the cone {v₂ > M\|v₁\|} ∩ B(p,ρ) ⊂ Ω from the chart (p is on the graph: standard, not stated), α = arctan(1/M), minimiser x* ∈ ∂Ω, u₋ = ξ·x* by density; constants correct (s₀ has the factor ½ because Lemma 5.2 needs s < \|ξ\|ρ sin(α/2)). (c): ρ below the distance to segments not containing x*; B(x*,ρ) ∖ Y is a finite union of open sectors; one lies in int W since W = cl int W; correct. (d): correct. | **VALID** |
| 8. Rem. 5.4(b), (c) | (b), second part: an existence/coverage statement; e.g. a domain locally above a zigzag graph with slopes ±1 and corners accumulating at a point is Lipschitz, is not a polygon (boundary not a finite union of segments), and has no boundary piece with nonzero curvature, so [Li06, Thm 1.3] (needs such a piece) does not apply. Correct. (c): checked as in my derivation. | **VALID** |
| 9. Lemma 6.1, Thm 1.8, Cor. 1.9 | Lemma 6.1: the paper's proof is exactly the group-theoretic count (L free of rank r ≤ n − 1, π_q(H ∩ Zⁿ) = π_q(k₀) + span_{Z/q}{π_q(v_i)}, at most q^{n−1} classes) and is **valid for composite q**: no field structure is used. (The verified version used F_q and a prime q; the new count avoids it.) Hyperplanes without lattice points are discarded (F6). Thm 1.8: correct for every integer q > p with N/q ≥ t₀ (Lemma 2.8 with Γ = qZⁿ, then the identity with q′ = q). Cor. 1.9: (i), (ii) with q = p_N + 1; (iii) q ≤ N^{1−ε} + 1 ≤ 2N^{1−ε} uses ε ≤ 1; ln(rN/(qb_n)) ≥ ε ln N − ln(2b_n/r) ≥ 2^{−1/n}ε ln N for large N; (ε ln N − ln 2)² with N/q ≥ N^ε/2 ≥ λ₀. All correct. Note: in Lemma 2.8 the letter q denotes the index of Γ, while in the proof of Thm 1.8 Γ = qZⁿ has index qⁿ; harmless, see O3. | **VALID** |

Also checked in passing (not in my list, no issues found): Remark 6.2(a) (2√N ≤ N^{2/3} ⟺ N ≥ 64), Remark 7.3 (the C ↔ 2C translation), Lemma 7.1 (all bounds; C₁ = √2/(1 − 2/e)), the non-convexity argument after Lemma 7.1 (exp(−1/s) is strictly convex on (0, ½), so the slope of g jumps at 1/j for j ≥ 3), and the cusp constants κ = 2e⁻², s₀ = ½, λ₀ = 4e⁴ in §7.2.

## Duty 2 — The verified core as written

**Proofs read line by line:** Lemma 2.1, Theorems 2.2/2.3 as stated, Lemma 2.4, Lemma 2.7, Lemma 2.8, Theorem 1.2, Corollary 1.3,
Proposition 4.1, Lemma 4.2, Corollary 4.3, Theorem 1.7, Theorem 1.5, Lemma 5.2, Corollary 1.6, Lemma 6.1, Theorem 1.8,
Corollary 1.9. No mathematical error found.

**Theorem 1.5 (the main new planar result), as written.** Step 1: U with first row ξ; fibres of UΛ are injective images of
Λ^{(m)}; (2.1) and Lemma 2.4 with m₀ = ⌈μ⌉ give (5.1). Step 2: s = (m − μ)/λ ∈ [i/λ, (i+1)/λ); for i ≥ 1 and i + 1 ≤ s₀λ,
0 < s < s₀, and Lemma 2.7(b) gives 1 + \|Λ^{(m)}\| ≥ (i/i_*)^γ, i_* ≥ 1. Step 3: Lemma 2.7(c) with g = γ ln(t/i_*), i₁ = ⌈i_*⌉ ≤ 2i_*.
Step 4: X ≥ (2/s₀)^γ ≥ 2/s₀ ⇒ s₀λ ≥ 4 ⇒ I ≥ s₀λ/2; I/i_* = (λ/X)^{1/γ} ≥ λ^{1/(2γ)} ≥ 3 ⇒ I ≥ i₁ + 1; ln²2 ≤ ln²λ/(8γ²) from
λ ≥ 9^γ and ln²3 ≥ 2 ln²2; the constant γ/6 · (1/(4γ²) − 1/(8γ²)) = 1/(48γ). All correct.

**Match with `constructor_A.md` and the fixes of `AUDIT.md` / `audit_hostile.md`.**

| fix / caveat | where in the paper | applied? |
|---|---|---|
| F1 explicit λ₀ | Thm 1.5 statement; Step 4 of its proof | yes |
| F2 open segments | Def. 1.4 ("may be open, closed or half-open"); Lemma 2.7(b) | yes |
| F3 sector at the boundary point from the chart, constants | proof of Cor. 1.6(b) with Def. 5.3; κ, s₀ recorded (via Lemma 5.2, different from F3's constants — checked under item 7) | yes |
| F4 class of polygons; NP's larger class | Cor. 1.6(c); sentence after Cor. 1.6 | yes ("larger" is not literally right, see O6) |
| F5 + blind B (C4.1): (H) in every direction only for (a)–(c), for (d) only in ξ | Cor. 1.6 header; sentence after Cor. 1.6; Rem. 5.4(c) | yes (wording of the sentence after Cor. 1.6, see R2) |
| F6 hyperplanes without lattice points | proof of Lemma 6.1 | yes |
| F7(i) closure of W_O meets ∂D only at the tips, not in W_O | Lemma 7.1(b) | yes |
| F7(ii) "at least of order ln²N" for each cusp | §7.2 ("at least of the same order, and we have no upper bound") | yes |
| F7(iii) "equivalent to (Q*_2)" | Remark 7.3 | yes |
| L1 finite index only | Lemma 2.8 | yes |
| L2 uniformity credited to DEKL (1.10) | §1.2, Prop. 4.1 header, §1.5 | yes |
| L3 exponent-one bound standard | §1.2 "Exponent one"; Cor. 2.6 ("This is standard") | yes |
| L4 piecewise-C² Lipschitz domains | Rem. 5.4(b) | yes |
| blind A: ε ≤ 1 | Cor. 1.9(iii) | yes |
| blind A: bounded subsets of lines | text after Cor. 1.9; Rem. 6.2(a) | yes |
| Thm 1.7 constant a_n/2 (hostile) | Thm 1.7 | yes |

The written proofs follow the verified arguments: Thm 1.2 = Theorem 1 (same construction and constants, (2C′+1)ⁿ = (4C+1)ⁿ);
Cor. 1.3 = Cor. 1.1; Lemma 2.8 = Lemma 2; Prop. 4.1 + Lemma 4.2 = Prop. 3 (the step is split off as a lemma); Thm 1.5 = Thm 4;
Cor. 1.6(a), (d) = Cor. 4.1(a), (d); Thm 1.7 = Thm 4′. They depart from the verified text exactly in the places listed as BEYOND
(Cor. 1.6(b), (c) via Lemma 5.2; Lemma 6.1 for all integers q; Cor. 1.9 with q = p_N + 1), all checked under Duty 1.

**Numerics (`code/example_o.py`).** Rerun single-threaded (OMP/OpenBLAS threads = 1, numpy 2.5.5) in a copy in /tmp:
8.5 s wall, 7.5 s user; the output is **byte-identical** to `code/example_o.txt`. All numbers quoted in §8 agree with it
(0.04 % and 0.02 % grid differences; 3.3576 vs 3.3550; ratios in [0.953, 1.113]; H(W_O)/ln N in [2.155, 2.267]; increments
2.49 → 3.75, 1.72 → 2.31 and 1.30–1.49; 0.248 and 0.251). Checking every entry of Table 1 against the unrounded values
(`code_audit1/table_check.py`, output `code_audit1/table_check.txt`) finds **two entries not correctly rounded** (double
rounding from three decimals): N = 16, H(W_O) = 6.28469 is printed as 6.29; N = 384, H(linear) = 16.00457 is printed as 16.01.
See R3. The text of §8 uses the unrounded values and is right; only the two printed digits are wrong (with 6.29 a reader
computes an increment of 1.29 for H(W_O) from N = 16 to 32, against the text's "between 1.30 and 1.49").

## Duty 3 — Wording versus status

Read against STATUS.md ("VERIFIED partial; the conjecture remains open in every dimension n ≥ 2") and the literature tags of
`AUDIT.md`.

- **The conjecture is open everywhere it is mentioned.** §1.1: "For n ≥ 2 it is open." Cor. 1.3: "the planar case is the first open
  case". §1.4: "Conjecture 1.1 for this set is open … this is evidence only". §1.5: "none of them settles Conjecture 1.1 in any
  dimension n ≥ 2". Abstract: "The conjecture remains open for this set; numerically, its L_N is close to ln²N". §8: "consistent
  with", "evidence only; nothing in the proofs depends on them", "far too small to distinguish ln N from ln N ln ln N". §9: Problems
  9.1–9.3 pose the open questions; 9.4 says "We have not checked whether it holds". Heuristic 7.2 is labelled "not a proof".
- **Novelty.** The only novelty claim is §1.5: "As far as we can tell, Theorem 1.2, Corollary 1.3, Theorem 1.5, Corollary 1.6(a),
  (b), (d), Theorem 1.8 and Corollary 1.9 are new", followed by "All of them are elementary consequences of the tools above". The
  list is exactly the "new as far as we can tell" list of STATUS.md. Known or partly known items are tagged as such: Prop. 4.1 and
  Cor. 4.3 (Yudin, uniform form DEKL (1.10)), Cor. 1.6(c) ("is known [Be, NP, Tr]"), Thm 1.7 ("close to known arguments … we did
  not find the statement for general W"; the vertex localisation in Travaglini's proof is real, p. 107), Lemma 2.8 ("standard"),
  Cor. 2.6 ("This is standard"), Rem. 7.4 ("standard in substance").
- **Credits.** Yudin 1979 (§1.2, §1.5, Prop. 4.1), Belinsky (§1.2, §1.5), Nazarov–Podkorytov 1995 (§1.2, after Cor. 1.6, §1.5),
  Travaglini 1993 (§1.2, after Cor. 1.6, §1.5), DEKL 2017 ((1.10), Prop. 2.16, (2.62)–(2.67)), McGehee–Pigno–Smith 1981 and Konyagin
  (§1.2, Thm 2.2), Hanson 2021 (§1.2, §1.5, Thm 2.3, Lemma 3.4): all present. The Travaglini credit needs a correction (R4, from
  Duty 4).
- **Overstatements found.** One: after Cor. 1.6, "In case (d), (H) holds only in the direction ξ" says that (H) fails in every other
  direction, which is false for many sets of class (d) (a closed disc is in class (d) for every ξ). What the paper proves, and what
  Rem. 5.4(c) shows, is that (H) is asserted only in the direction ξ and may fail in others. See R2. The abstract lists polygons
  among the applications without saying that this case is known; §1.5 does say it (O7).

## Duty 4 — Citations and quotations

Sources were downloaded to `/tmp/llp_audit1/src/` only: Liflyand 2006 from the journal site, DEKL, Hanson and Jaming–Saba
from arXiv, Travaglini 1993 from the Polish digital mathematics library. Nazarov–Podkorytov was read from the git-ignored
`data/pdf/arch_kkr.tex`. Nothing was added to the repository.

| cited item (where in the paper) | what the source says | result |
|---|---|---|
| Liflyand quote, §1.1, "[Li, §4, item 4.2, p. 38]" | §4 of Li06 is "Generalizations of the Bochner–Riesz means"; item 4.2 is on printed p. 38 (the footer "37" precedes it, "38" follows it). The quoted paragraph, from "4.2. Special examination" to "This problem is still open.", is word for word identical. [Y2] in Li06 is V. Yudin, Mat. Zametki 25 (1979) 119–122 = [Yu79]. | correct; the ledger's p. 38 is right |
| [Li, (1.1)], normalisation, §1.1 | ‖S_N‖ = (2π)^{−n}∫_{Tⁿ}\|Σ_{\|k\|≤N}e^{ikx}\|dx, the norm on C(Tⁿ) | correct |
| [Li, §6.1, (6.1)], §1.2 and after Cor. 1.6 | Rendered PDF page 57: "there exist two positive constants C₁ and C₂, C₁ < C₂, such that for each polyhedron E we have C₁ lnⁿN ≤ ∫_{Tⁿ}\|Σ_{k∈NE}e^{ikx}\|dx ≤ C₂ lnⁿN. (6.1) Actually this was proved by Belinsky [Be2]; nothing new was added in later publications [P3, Bb1]." The bound is two-sided with exponent n on both sides; plain-text extraction misplaces the left exponent, the rendered page is unambiguous. | correct; the ledger correction is confirmed |
| [Be77] | identical to Li06's [Be2] (title, collection, Naukova Dumka, Kiev 1977, 19–39); marked "Cited after [Li, §6.1]" | correct |
| [Li, Theorem 1.1] | ball: C₁N^{(n−1)/2} ≤ ‖S_N‖ ≤ C₂N^{(n−1)/2} | correct |
| [Li, Theorem 1.3] | boundary contains "a simple (non-intersecting) piece of a surface of smoothness [(n+2)/2] in which there is at least one point with non-vanishing principal curvatures"; ≥ CN^{(n−1)/2} for large N | correct ("simple" dropped, immaterial) |
| [Li, Theorem 6.1] | Podkorytov: for every p > 2 a compact convex planar set with C₁ln^pN ≤ … ≤ C₂ln^pN | correct |
| [Li, §6], Skopina | §6.4: (2/π)^{2n}lnⁿN for parallelepipeds, 2(n+1)π^{−n−1}lnⁿN for simplices | correct |
| [Li, §4, item 4.2], Yudin's hypotheses, §1.2 | "convex, closed, bounded, and containing a certain ball" | correct |
| [DEKL, (1.10)], Prop. 2.16, (2.62)–(2.67) | (1.10): ‖E ∩ Z^d‖ ≳ (ln(r+1))^d for convex E containing a ball of radius r ≥ 1, constant depending on d, with reference to Yudin; Prop. 2.16's proof adapts "the decomposition approach from [31]" (Yudin); (2.62): ½∫_{[−π,π)}\|Σ_{γ=0}^N c_γe^{iγt}\|dt ≥ Σ\|c_γ\|/(γ+1), i.e. Σ\|c_j\|/(j+1) ≤ π‖·‖₁ for the probability measure, as stated in Rem. 2.5 and §8 | correct |
| [Ha, Thm 1.1, Thm 1.2, Lemma 3.4] | Thm 1.1: MPS in the form of Thm 2.2; Thm 1.2: the fibre inequality with coefficients that are trigonometric polynomials in the other variables (Thm 2.3); Lemma 3.4: one-dimensional restriction to residue classes | correct |
| [JS, Theorem B] | MPS, with the remark that C_MPS = 1/30 would do | correct |
| [MPS], [Ko] | Littlewood's conjecture, proved independently (1981) | correct |
| [NP, §0, item 1)] | "Let's recall what has been already known about them: 1) for every polygon W c(W) log²λ ≤ L_λ ≤ C(W) log²λ for large λ"; polygons "neither convex, nor connected; just bounded", in a set-up where W is a closed bounded domain "containing the origin inside it" | correct ("recall" is accurate); "a larger class than ours" after Cor. 1.6 is not literally right, see O6 |
| [Tr, Theorem 1] | "For any polyhedral set P there are two positive constants c₁ and c₂ (depending only on P) such that c₁logⁿ(N) ≤ ‖D_N‖_{L¹(Tⁿ)} ≤ c₂logⁿ(N)"; a polyhedral set is a finite union of non-overlapping convex hulls of integer points "containing the origin strictly in its interior" (p. 104); p. 105: "The following theorem has been proved in [14]. Here we propose a different (perhaps more elementary) proof", with [14] = A. N. Podkorytov, Summation of multiple Fourier series over polyhedra, Vestnik Leningrad. Univ. Math. 13 (1981), 69–77 | the hypothesis on the origin is omitted (twice), and "Travaglini obtained" credits him with a theorem he attributes to Podkorytov; see R4 |
| [Gr, Definition 1.2.1.1] | book not obtained; the definition in §5 agrees with the standard one (Ω ∩ V = {y_n < φ(y′)} in a cube V) | not re-read |
| [Pe] | general mention only | — |
| DOIs | all eight resolve (Crossref) to the cited works, with matching authors, journal, volume, issue and pages | correct |
| [NP95] bibliographic data (no DOI) | the bibliography of Kolomoitsev–Liflyand, arXiv:2004.12236, ref. [14], gives Algebra i Analiz 7 (1995), 214–238, and St. Petersburg Math. J. 7, 663–680, with year 1995 for the translation; the paper has 1996 | volume and pages agree; the translation year is not resolved (immaterial) |

## Duty 5 — Build and writing rules

- **Build.** `main.tex` copied alone to `/tmp/llp_audit1/build/` (no other input files are needed); three `pdflatex` passes
  (pdfTeX 1.40.25, TeX Live 2023), all with exit code 0. The final log has no warnings (the only match for "warning" is the
  package name `infwarerr`), no undefined references or citations, no overfull or underfull boxes; the "Label(s) may have changed"
  warning of pass 2 is gone in pass 3.
- **Committed PDF matches the source.** Both are 15 pages and 475 801 bytes; `pdftotext -layout` outputs are identical; the two
  files differ in 72 bytes, all inside the CreationDate/ModDate strings and the document /ID derived from them.
- **Metadata and author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; `pdfinfo`: Author "Curated by Paata
  Ivanisvili", Creator and Producer empty, no pdfTeX banner in the file (`\pdfsuppressptexinfo=-1`). No affiliation or e-mail.
- **Last line before the bibliography** (source and PDF): the required acknowledgment sentence, character for character as
  prescribed in the audit task (unnumbered Acknowledgments; not repeated here because of the naming rule of `ROLES.md`).
- **Names.** Searched `main.tex` and the PDF text for company, lab, product, model and agent names (and for software names such as
  Python or NumPy): the only occurrence is the required acknowledgment line.
- **Hygiene.** The paper directory has no auxiliary files. My own files: `AUDIT_paper_1.md`, `code_audit1/` (two files, 12 KB,
  single-threaded). The `__pycache__` that my first import of `code/example_o.py` created in `code/` was removed at once, and the
  check script now disables bytecode writing; `code/` is as committed. Sources are in `/tmp/llp_audit1/src/` only.

## Verdict

**PASS WITH MINOR REVISIONS.** No mathematical error. Items 1–9: eight VALID, item 3 VALID WITH FIXES (R1); item 9 holds for
composite q. The verified core is written as verified, with all fixes applied. The numerics reproduce byte for byte. Both ledger
corrections are right (item 4.2 is on p. 38; (6.1) is two-sided lnⁿN). The build is clean and the PDF matches the source. The four
required changes are local: one missing hypothesis, one wrong sentence, two table digits, and one citation.

### Required changes

- **R1 (Corollary 2.6, statement; `main.tex` line 252).** Replace
  "Consequently, if $\bar B(x_0,r)\subset W$ and $2\lambda r\ge\sqrt n$, then"
  with
  "Consequently, if $W$ is bounded, $\bar B(x_0,r)\subset W$ and $2\lambda r\ge\sqrt n$, then".
  Reason: ‖·‖ is defined only for finite sets (§1.1).
- **R2 (paragraph after Corollary 1.6; line 142).** Replace
  "In case (d), (H) holds only in the direction $\xi$; Remark~\ref{rem:classes}(c) shows that this cannot be improved in general."
  with
  "In case (d), (H) is asserted only in the direction $\xi$; Remark~\ref{rem:classes}(c) shows that it may fail in other directions."
  Reason: as written it says (H) fails in every other direction, which is false, e.g., for a closed disc, which lies in class (d).
- **R3 (Table 1; lines 600 and 605).** In the row $N=16$, column $H(W_O)$, replace "6.29" with "6.28". In the row $N=384$, column
  $H$(linear), replace "16.01" with "16.00". Reason: the unrounded values are 6.28469 and 16.00457. The printed digits come from
  rounding the three-decimal output (6.285, 16.005) a second time (`code_audit1/table_check.txt`). With 6.29, the table gives an
  increment of 1.29 for $H(W_O)$ from $N=16$ to $32$, against "stay between 1.30 and 1.49" in the Reading paragraph.
- **R4 (Travaglini's theorem: hypothesis and attribution).** Travaglini's polyhedral sets contain the origin in their interior
  (p. 104), and he writes before Theorem 1 that it "has been proved in [14]" (Podkorytov, 1981) and that he gives "a different
  (perhaps more elementary) proof" (p. 105).
  (a) §1.2, line 85: replace
  "For finite unions of non-overlapping convex polyhedra with integer vertices, Travaglini \cite[Theorem~1]{Tr} obtained the lower bound of order $\ln^nN$, in every dimension."
  with
  "For finite unions of non-overlapping convex polyhedra with integer vertices that contain the origin in their interior, Travaglini \cite[Theorem~1]{Tr} proves the two-sided bound of order $\ln^nN$ in every dimension; he attributes the theorem to an earlier paper of Podkorytov and gives a different proof."
  (b) line 142: replace
  "and \cite[Theorem~1]{Tr} covers finite unions of non-overlapping convex polygons with integer vertices."
  with
  "and \cite[Theorem~1]{Tr} covers finite unions of non-overlapping convex polygons with integer vertices that contain the origin in their interior."
  Ledger: STATUS.md lists the content of [Tr93] as "not re-read"; it has now been read (Duty 4 table), so the writer should
  update that line.

### Optional changes

- **O1 (§1.4 line 175, §8 line 612).** The range "between 0.95 and 1.12" is correct (exact 0.9528–1.1127), but the table prints
  1.11 as its maximum. Consider printing the ratio column with three decimals (1.113, 1.012, 0.953, 0.953, 1.004, 1.043).
- **O2 (proof of Thm 1.2(i), line 307).** The real translate is called $b'$ and the integer corner $b$, while the statement uses
  $b$ for the real translate; consider calling the integer vector $a$.
- **O3 (Lemma 2.8).** The letter $q$ denotes the index of $\Gamma$, but in the proof of Thm 1.8 $\Gamma=q\Z^n$ has index $q^n$;
  consider another letter for the index.
- **O4 (proof of Cor. 1.6(b), line 476).** "in these coordinates $p=(p_1,\varphi(p_1))$" deserves its half-line reason:
  $p\notin\Omega$, and the open set $\{y\in V:y_2<\varphi(y_1)\}$ does not meet $\bar\Omega$.
- **O5 (§8 line 612).** "about $2.16\ln N$ for all $N$ in the table" is loose at $N=16$ (2.27); "about $2.2\ln N$" or
  "between $2.15\ln N$ and $2.27\ln N$" matches the parenthesis that follows.
- **O6 (line 142).** "(a larger class than ours)": Nazarov–Podkorytov's set-up also assumes that $W$ contains the origin, so the
  classes are not nested. Consider "(closed bounded polygons, neither convex nor connected)".
- **O7 (abstract).** After "to polygons" consider adding "(for polygons the bound is known)".
- **O8 (bibliography, with R4).** Optionally add
  "\bibitem[Po81]{Po} A.~N. Podkorytov, \emph{Summation of multiple Fourier series over polyhedra}, Vestnik Leningrad. Univ. Math.
  \textbf{13} (1981), 69--77. Cited after \cite{Tr}." and cite it in R4(a) as "an earlier paper of Podkorytov \cite{Po}"; also
  add \cite{Po} to "Corollary~\ref{cor:classes}(c) is known \cite{Be,NP,Tr}".

## Re-review (round 1)

Inputs: `REVISIONS.md` (round 1); revised `main.tex` (md5 38293c88…) and `main.pdf` (afced374…, 16 pp.); `code/example_o.py`
(810721ea…) and `code/example_o.txt` (44d5f81f…), all as listed there. The pre-revision copy `/tmp/llp_main_before_rev.tex` is
byte-identical to the audited commit 31f532a. The word diff contains exactly the changes listed in `REVISIONS.md`, and no others.

**Verdict: NOT FINAL. One required change remains (R5 below).** All requested revisions are applied correctly, and the build and
the numerics are in order. But the paper's claim that the conjecture is open for Example O is false: W_O coincides with the unit
square near each corner of the square, and localisation at a corner, which is Travaglini's (1993) argument, gives
L_N(W_O) ≳ ln²N. I missed this in round 1: I checked Travaglini's vertex localisation only as the credit for Theorem 1.7. The
coordinator's ledger (`targets/lattice-lebesgue/AUDIT.md`, commit e7addc5) records the same claim from constructor B as
unaudited and defers finalisation. The argument below confirms the claim independently.

### (1) My requests

| request | where (revised `main.tex`) | result |
|---|---|---|
| R1 | Cor. 2.6, l. 252: "if $W$ is bounded, …" | applied as requested |
| R2 | after Cor. 1.6, l. 142: "(H) is asserted only in the direction $\xi$; … it may fail in other directions." | applied as requested |
| R3 | Table 1: 6.28 (N = 16, H(W_O)), 16.00 (N = 384, H(linear)) | applied; the whole table was recomputed (below) |
| R4 | l. 85, l. 142, l. 178, new [Po81] | applied. l. 85: "… with integer vertices that contain the origin in their interior, the two-sided bound of order lnⁿN holds in every dimension; Travaglini [Tr, Theorem 1] attributes it to Podkorytov [Po] and gives another proof, in which the lower bound comes from Yudin's argument localised at a vertex", which is accurate ([Tr] p. 105 for the attribution, p. 107 for the localisation). [Po81] agrees with Li06's [P2] ("Vestnik Leningrad. Univ. Matem. 1 (1980), 51–59; English translation in Vestnik Leningrad Univ. Math. 13 (1981), 69–77") and with Travaglini's [14]. |
| O1 | last column of Table 1 with three decimals; l. 592 | applied; values correct (below) |
| O4 | proof of Cor. 1.6(b), l. 476 | applied as suggested |
| O5 | §8 Reading: "about 2.16 ln N for N ≥ 64" | correct: H(W_O)/ln N = 2.166, 2.155, 2.155, 2.156 for N = 64, …, 384, and lies in [2.155, 2.267] for all N in the table |
| O6 | l. 142: "(neither convex nor connected)" | applied, but the phrase can be read as saying that the polygons are non-convex and disconnected; see O9 |
| O7 | abstract: "(for polygons the bound is known)" | applied |
| O8 | [Po81]; \cite{Po} in §1.5 | applied |

### (2) Audit 2's changes

- **Table 1 (grid factor 8 for all N, single rounding).** Every entry equals the single rounding of the 4-decimal values in
  `code/example_o.txt`. For the two-decimal columns this is the code's own "Table 1 rows" block. For the last column, 1.1127,
  1.0123, 0.9532, 0.9528, 1.0038 and 1.0430 give 1.113, 1.012, 0.953, 0.953, 1.004 and 1.043. No 4-decimal value ends in 5, so
  there is no double rounding. New rows N = 256 and 384: 10.49, 30.87, 26.22 and 11.57, 36.93, 29.58, as stated in `REVISIONS.md`.
- **Method paragraph.** (i) "For the square the grid values differ from the exact values ‖{0,…,N}‖² by less than 0.004": checked
  independently (`code_audit1/rereview1_checks.py`, one-dimensional products, exact norms by Gauss–Legendre). The grid values
  reproduce the table's square column, and the errors are −0.00156, +0.00061, +0.00086, −0.00015, −0.00206, −0.00352. (ii)
  "0.04 % at N = 64 and 0.02 % at N = 128" (f = 4 against f = 8, W_O): still printed by the code (3.67e−4, 1.70e−4). (iii) ‖Q₈‖ =
  3.3576 exact, 3.3550 at M = 256, 3.3575 at M = 1024: checked independently (3.35763, 3.35500, 3.35747). Two of these numbers,
  the square errors and the M = 256 value, are not printed by the current `code/example_o.py` (see O10).
- **Single-point paragraph.** The code gives minima 0.24524 (M = 1024) and 0.24512 (M = 2048) for N = 8, and 0.24818 and 0.24802
  for N = 12. So "doubling M changes the smallest increase by less than 0.0002", "0.245" and "0.248" are correct, and the
  conclusion (a strict local minimum under single-point additions in this box, for N = 8, 12 only) is stated with the right scope.
- **Reading paragraph against the new table.** The ratios 0.953–1.113 lie in "between 0.95 and 1.12". L_N(W_O) > L_N(square) for
  every N. With the corrected digits the table's own increments are 2.49 → 3.75 (square) and 1.72 → 2.31 (linear), both
  increasing, and 1.30, 1.43, 1.45, 1.49 for H(W_O), in "between 1.30 and 1.49". All consistent.
- **Text changes.** Abstract, "For n ≥ 2 the conjecture is open.": correct. Rem. 6.2(a), "indeed with any ε < 1, since
  d(N) = N^{o(1)}": correct, because Cor. 1.9(iii) needs p_N ≤ N^{1−ε} only for large N. Rem. 7.3, "So a proof of (Q*_2) along
  these lines would have to show …": correctly hedged. §7.1, "… when such tips are the extreme points of W in every direction,
  as for the set W_O below": correct by the proof of Lemma 7.1(c), u₋ = min_ν ξ·P_ν. [JS23]: Crossref confirms Adv. Pure Appl.
  Math. 15 (2024), no. 3, 12–76, doi:10.21494/ISTE.OP.2024.1173. Its DOI is plain text, while the other entries are links (O11).
  None of these changes introduces an error.

### (3) Rerun of `code/example_o.py`

The committed script, copied to `/tmp`, was run with OMP/OpenBLAS threads = 1 and bytecode writing disabled (numpy 2.5.5). It took
2 min 59 s wall time and 2 min 32 s user time. The output is **byte-identical** to `code/example_o.txt` (md5 44d5f81f…).

### (4) Build, PDF, metadata

- Three `pdflatex` passes in `/tmp/llp_audit1/build_r1/`, all with exit code 0. The final log has no warnings, no undefined
  references and no over- or underfull boxes.
- The committed PDF has 16 pages, and the rebuild has the same size (478 063 bytes). They differ in 64 bytes, all inside the
  CreationDate/ModDate strings and the /ID; the `pdftotext` outputs are identical.
- Title, Author "Curated by Paata Ivanisvili", empty Creator and Producer, and no pdfTeX banner: all unchanged. The `\author`
  line is unchanged. The required acknowledgment sentence is unchanged and is still the last line before the bibliography. It is
  the only occurrence of such names in the source and the PDF text.
- Hygiene: the working tree has `code/__pycache__/example_o.cpython-312.pyc`, created at 16:32 during the revision, not by this
  audit. It is ignored by `.gitignore`, so it is not committed, but it can be deleted. STATUS.md still says 15 pp.

### New finding: Example O satisfies the conjecture

Since g is increasing with g(1) = 1/e, T₁ ⊂ [1, 2) × [½ − 1/e, ½ + 1/e]. By the rotation the same holds for T₂, T₃ and T₄, so
with η = ½ − 1/e ≈ 0.132

  W_O ∩ (1 − η, 1 + η)² = [0,1]² ∩ (1 − η, 1 + η)²,

and likewise at the other three corners of the square.

Take Φ = Φ₁ ⊗ Φ₁ with Φ₁ ∈ C_c^∞((1 − η, 1 + η)), Φ₁ = 1 near 1, and let φ₁ be the inverse Fourier transform of Φ₁. For λ ≥ 1
and b ∈ R², the function ψ(x) = Σ_{m∈Z²} λ²φ(λ(x + m)) e(b·(x + m)), with φ = φ₁ ⊗ φ₁, has Fourier coefficients Φ((k − b)/λ)
and ‖ψ‖_{L¹(T²)} ≤ ‖φ₁‖₁². Young's inequality and the coincidence above give

  ‖Z² ∩ (λW_O + b)‖ ≥ ‖K₁‖₁‖K₂‖₁ / ‖φ₁‖₁²,  where K_j(t) = Σ_{k ≤ λ+b_j} Φ₁((k − b_j)/λ) e(kt).

Summation by parts from the sharp end gives |K_j(t)| ≥ c/|t| for C/λ ≤ |t| ≤ ½. Hence ‖K_j‖₁ ≥ c′ ln λ − C′, and
‖Z² ∩ (λW_O + b)‖ ≳ ln²λ, uniformly in b. This is Travaglini's localisation at a vertex ([Tr, p. 107], proof of Theorem 1).

Travaglini also states the consequence himself ([Tr, p. 110], "More general Dirichlet kernels"). He calls a set "partially
polygonal" if it coincides with an angle W̃ on a disc B(a, ε), and writes: "The Lebesgue constants of D_N range from log²(N) to
N^{1/2} (see the proof of Theorem 1 and [18])". W_O is such a set, except for his normalisations (a closed set with the origin
in the interior), which the argument does not use.

Numerically, for a concrete Φ₁ (smooth, support (0.87, 1.13), equal to 1 on [0.95, 1.05]), ‖φ₁‖₁ = 1.495, and the explicit bound
(‖K_N‖₁/‖φ₁‖₁)² is 0.72, 1.13, 2.04 and 3.72 at N = 16, 64, 384 and 4096. It grows like ln²N/(π‖φ₁‖₁)², since ‖K_N‖₁ increases by
about 0.22 per doubling of N (`code_audit1/rereview1_checks.txt`). Theorem 1.2 and (Q*_2) are not affected. By the same
argument, the set W = [0,1)ⁿ ∪ Z of Theorem 1.2(ii) cannot coincide with the cube near any of its corners, so the sets R
violating (Q*_n) must have points near N times every corner of Q_N.

### Remaining required change

- **R5 (Example O is not an open case).** Minimal edits to the revised `main.tex`:
  (a) Abstract: replace "The conjecture remains open for this set; numerically, its $L_N$ is close to $\ln^2N$ when
  $16\le N\le384$." with "The conjecture nevertheless holds for this set, by localisation at a corner of the square, as in
  Travaglini's work on partially polygonal sets."
  (b) §1.4 (l. 174–175): retitle "The open case", e.g. as "Limits of the methods". Replace "Conjecture~\ref{conj:C} for this set
  is open." with "The conjecture nevertheless holds for this set: near each corner of the square $W_O$ coincides with the
  square, and localisation at a corner \cite[pp.~107, 110]{Tr} gives $L_N(W_O)\ge c\ln^2N$ (Section~\ref{sec:open})."
  (c) §7: retitle in the same way. After Lemma 7.1, replace "Neither do Yudin's theorem, the polygon bounds or
  \cite[Theorem~1.3]{Li} apply." with a statement and proof of the corner bound for W_O, as above.
  (d) §9: delete Problem 9.1, whose answer is yes, or replace it by a set without a clean corner.
  (e) §1.2: record Travaglini's remark on partially polygonal planar sets [Tr, p. 110] among the known results. In Rem. 5.4(b),
  add to the second sentence that such domains and their closures have isolated corners, so they are partially polygonal in
  Travaglini's sense and their bound is known in substance. What remains new there is the case Ω ⊂ W ⊂ Ω̄ with an arbitrary part
  of the boundary, where lattice points on the edges can spoil the localisation.
  (f) §1.6: replace "Section~\ref{sec:open} discusses the open case" with "Section~\ref{sec:open} discusses the limits of the
  methods".
  If constructor B's results are incorporated after their audits, as planned in `targets/lattice-lebesgue/AUDIT.md`, that
  rewrite supersedes these texts. The "smallest open case" line of STATUS.md must change in either case.

### Optional

- **O9 (l. 142).** Replace "(neither convex nor connected)" with "(not necessarily convex or connected)".
- **O10 (§8 Method; `code/`).** Have `example_o.py` print the square's exact values ‖{0,…,N}‖² and the M = 256 value of ‖Q₈‖,
  or drop the M = 256 value. Both are now printed only by `code_audit1/rereview1_checks.py`.
- **O11 ([JS23]).** Give the DOI as a link, like the other entries.

## Version 2 audit

Audited files: `main.tex` md5 3b58a010742559d56d0dedf921ae073e, `main.pdf` md5 b560789ec3dea1aceb927255ee82b9ac (29 pp.),
`code/example_o.py` (dfa318c9…), `code/example_o.txt` (8ae7a9da…), `code/lemma_q.py` (a93ad4a8…), `code/lemma_q.txt` (eb9faaf8…),
`STATUS.md` and `REVISIONS.md` as committed in f88bcab / 0c14d3b.

Method as before: for each version-2 item of `STATUS.md` ("Statements beyond the verified list (version 2)") I read the statement, derived
it myself (outline and constants; numeric constants in `code_audit1/v2_constants.py`, output `v2_constants.txt`), and only then read the
paper's proof line by line. The verified record is `targets/lattice-lebesgue/AUDIT.md` (conclusions of 06:51 PT and 09:17 PT),
`constructor_B.md` (v3) with the fixes of `audit_hostile_B.md` and blind reconstructions C, D.

### V2 duty 5 — numerics (reruns in /tmp/llp_audit1/v2run, single-threaded copies)

| Script | Rerun time | Output vs committed | Paper |
|---|---|---|---|
| `code/lemma_q.py` | 1 min 29 s | byte-identical (md5 eb9faaf8…) | §11 "about ninety seconds" ✓; I(L) from 0.2250 (L = 8: 0.224957) to 0.2219 (L ≥ 512: 0.221900, 0.221899) ✓; min Im g_L/L from 0.151 (0.15131) to 0.160 (0.15957) ✓; T_{a,b} ∈ [0.0492, 0.0506] ✓ "between 0.049 and 0.051", ≈ 2.8–2.9 τ₀ ("about three times") ✓; series check for L = 8, 16 agrees to six digits ✓ |
| `code/example_o.py` | 3 min 5 s | byte-identical (md5 8ae7a9da…) | Table 1, the "Reading" numbers (0.95–1.12; H(W_O)/ln N ∈ [2.15, 2.27]; increments 2.49→3.75, 1.72→2.31, 1.30–1.49), the grid checks and single-point minima 0.245/0.248 all match the output ✓ |

`example_o.py` differs from the round-2 version (ba7ea88) only in two section numbers in its docstring (git diff). `lemma_q.py` computes what
§11 says: Im g_L by 64-point Gauss–Legendre on each half of supp ρ_L (ρ_L(u) = 8L(1 − 8L|u|)₊ ✓), I(L) = 2∫_{1/(2L)}^{1/L}(¼ + Im²)^{1/2}
by composite Gauss–Legendre (64 × 64 nodes), the partial-sum check with 400 000 terms and the tail bound 6.4846L²/(J − 1) ✓. None of
constructor B's §8 numerics (halos, sampled T_{a,b}, "≤ 1.5 for a, b ≤ 4") appears in the paper (searched: "halo", "1.5", "1.845",
"0.6N", "2.5 to 6": no occurrence in this sense).

### V2 duty 2 — blind checks of the version-2 items (part 1: §§7–11)

| Item | Own derivation (before reading the proof) | Paper's proof | Verdict |
|---|---|---|---|
| v2-1 Fejér windows, Lemma 7.2 | Σ_j Φ_M(j)e(js) = M⁻¹(sin πMs/sin πs)² ≥ 0 with integral Φ_M(0) = 1, so w = μ̂(· − v) for μ = product of Fejér densities (even, so the sign convention is harmless); ‖w‖ = ∫\|K(x₁)K(x₂)\| = 1; Φ_M ≥ ½ for \|j\| ≤ M/2 gives w ≥ ¼. Lemma 7.2: for fixed y apply MPS (Theorem 2.2 is stated for complex u_j ✓) to t ↦ Σ_m e(mt)F_{f_m}(y) over the m with f_m ≠ 0; the j-th such m is ≥ m₀ + j − 1, so 1/j ≥ 1/(i + 1); integrate in y. Second claim: MPS on the fibre, H_N ≥ ln(1 + N). | identical | **VALID** |
| v2-2 Def. 7.3, Theorem 7.4 | "⇐": the directions of C form a compact set D with min_D u·x = δ > 0; a primitive ξ with \|ξ/\|ξ\| − u\| < δ/2 gives ω = δ/2. "⇒" trivial. ln₊: with r ≥ 17κ/ω′ the argument ℓ_Cω′r/(12κ) is only ≥ 17ℓ_C/12, < 1 if ℓ_C < 12/17, where ln² would give a false bound. Constants: B(p′, r/κ) ⊂ UB(p, r); M = ⌊r′/√2⌋ ≥ ⌊17/√2⌋ = 12; supp w ⊂ B(p′, √2(M − ½)); columns 1 ≤ i ≤ I = ⌊ω′(M − 1)/2⌋ − 1 lie in the inner box; ≥ ℓ_C i − q lattice points per column (≤ q open segments; Lemma 2.7(a)); 1/(i + 1) ≥ 1/(2i) gives C₀²/16; I ≥ ω′r′/(2√2) − ω′ − 2 ≥ ω′r′/6 since 17·0.18689 = 3.18 > 3. | identical, including the case I < i₁ (then ln₊²(ℓ_CI/2) ≤ ln²(q + e + ℓ_C)); the complementary type via w1_{R′} = w − w1_Λ (ι = 1) ✓ | **VALID** |
| v2-3 Cor. 7.5, all r > 0 | U = (1 1; 0 1): ‖U‖ = ‖U⁻¹‖ = φ, ω′ = 1/φ, ℓ_C = q = 1; 1/(12φ²) = 0.031831 > 0.0318; ln²(2 + e) = 2.4070 < 2.41; 17φ² = 44.507 < 44.51; for r < 44.51, ln₊²(0.0318·44.51) = 0.121 < 2.41, so the right side is negative. | identical | **VALID** |
| v2-4 Theorem 7.6 | M = ⌈2ρ⌉ + 2 ≤ 2ρ + 3: supp w ⊂ B(p, √2(2ρ + 5/2)) ⊂ B(p, 3ρ + 4) (2√2 < 3, 4.5√2 = 6.36 < 7 at ρ = 1); ℤ² ∩ B(p, ρ) in the inner box; σ(H) > 0 forces int K ≠ ∅ and depth ≥ H, so the line at depth h ∈ (0, H) meets int K in an open segment of length σ(h); σ = (concave upper) − (convex lower) is concave with σ(0) ≥ 0, so σ(h) ≥ λh; ≥ λi − 1 points; i₁ = ⌈e/λ⌉, e ≤ λi₁ ≤ e + λ. | identical | **VALID** (minor: for σ(H) = 0 the expression ln₊(0) is undefined; "we may assume σ(H) > 0" covers it only implicitly — no change needed) |
| v2-5 Cor. 7.7 | (i) dilation and translation map the hypothesis to a clean corner of radius Nε, of convex type when ι = 0, so −1 is not needed there. (ii) H = Ns₀ ≥ 3; the cap of K′ = NUK + Ub of depth H is the image of the cap of depth s₀, inside B(p, N‖U‖ε/(4κ‖U‖)) = B(p, ρ); ρ ≥ 4 by N ≥ 16κ/ε, so 3ρ + 4 ≤ 4ρ = Nε/κ; \|U⁻¹(y − p)\| ≤ κ\|y − p\| gives B(p, Nε/κ) ⊂ U(B(Nx₁ + b, Nε)); σ = Nσ₀, λ = λ₀. | identical | **VALID** |
| v2-6 Cor. 7.8 | (a) int K = ∅ or K ⊃ line ⇒ Γ in a line; J connected; J ≠ point; faces in distinct primitive directions meet in ≤ 1 point, total length finite near Γ′, and #{primitive ξ: T < \|ξ\| ≤ 2T, direction in J₀} ≍ T², so Σ\|ξ\|⁻² = ∞ forces a face shorter than ε/(8\|ξ\|²); second row \|τ\| ≤ \|ξ\| (\|τ\|² ≤ \|ξ\|²/4 + \|ξ\|⁻² ≤ \|ξ\|² for \|ξ\|² ≥ 2) gives κ‖U‖ ≤ 2\|ξ\|² (‖U⁻¹‖ = ‖U‖ for \|det\| = 1); compact truncation K′ = K ∩ B̄(x₁, ε); s₀ ≤ ½(ξ·y − ξ·x₁) with y ∈ int K′ so that the section has positive length (hostile B's fix). (b) 0 ∈ conv G contradicts extremality (Carathéodory), then separate and approximate. (c) nonzero curvature at an interior point of an arc ⇒ local convex K, (a); otherwise all arcs are segments, a hull vertex is an endpoint of ≥ 2 radii, (b). | identical; the closedness argument for J, the perimeter bound πd for convex sets, the connectedness of U^± (points between two continuous graphs; the sublevel set of the convex φ − √(δ₁² − t²) is an interval) and s ≥ 2 in Case 2 all check | **VALID** |
| v2-7 Theorem 1.10 | (a) is Cor. 7.7(i) once "C ∖ {0} in an open half-plane" ⇔ admissible (v2-2); (b) is literally Cor. 7.8(a); (C₀²/16)ln²λ − O(ln λ), O uniform in b, exceeds (C₀²/17)ln²λ for λ ≥ λ₀(W). The examples after it: Cor. 7.8(b) (a vertex is an extreme point), 7.8(c), and W_O (a corner of the square). | identical | **VALID** |
| v2-8 Cor. 8.2, Rem. 8.3 | g ≤ 1/e: every point of T₁ is at distance ≥ ½ − 1/e = 0.13212 from (1, 0), (1, 1) and ≥ 1 from (0, 0), (0, 1); 𝓡 permutes corners; Cor. 7.5 with r = 0.13N: 0.0318·0.13 = 0.004134 > 0.0041; 0.0041·343 = 1.41 > 1 (and 0.13·343 = 44.6 ≥ 44.51, the origin of 343); positivity iff N > e^{√2.41}/0.0041 = 1151.9, so "positive only for N > 1151" is correct. Rem. 8.3 against [Tr, p. 110] (my /tmp copy): "compact set, the closure of an open set in ℝ², containing the origin strictly in its interior and such that ∂Ṽ has finite upper Minkowski measure", angle W̃ with vertex a, W̃ ∩ B(a, ε) = Ṽ ∩ B(a, ε). For cl(W_O) − (½, ½): g > 0 on (0, 1] so the cusps are closures of their interiors; the boundary is one closed rectifiable curve (each cusp side has length ≤ 1 + 1/e), hence of finite Minkowski content; near a corner it is a quadrant. | identical | **VALID** |
| v2-9 Thm 9.2, frequency centres | Theorem 9.1 with D = θ + D_{a,b}: ‖s − x‖ ∈ [⅜2^{−a}, ⁹⁄₈2^{−a}) for s ∈ S_a, ‖x‖ ≤ 2^{−a}/8, so E = θ + S′_a × S′_b; overlap ≤ 4 is then exactly the hypothesis; for θ = 0, log₂3 < 2 gives ≤ 2 values of a and of b. β̂ ≤ 64/(π²ξ²) = 6.4846ξ⁻² ✓. | identical | **VALID** |
| v2-10 Thm 9.4, complements | The windowed plane e(v·t)P_{L₁}(t₁)P_{L₂}(t₂) vanishes on D_{a,b} (P_{L₁} = ρ_{L₁} = 0 for ‖t₁‖ ≥ 1/(2L₁) > 1/(8L₁)), so the transform of the windowed complement is minus that of the quadrant there; w ∈ ℓ¹ (β̂(j/L) ≤ 6.485L²/j²), so 1_S w ∈ ℓ¹ also for the complement; Cauchy–Schwarz and Parseval as for quadrants; ¼(0.0174 − √(7.5·10⁻⁵)) = 0.002185 > 0.00217. | identical | **VALID** |
| v2-11 Cor. 9.7, ε-form | n ≥ log₂(3.4·10⁻³r/(1.5·10⁵m)) − 1 ≥ ε log₂ r − 26.4 (log₂(1.5·10⁵/3.4·10⁻³) = 25.395; the lower end log₂(1.5·10⁵m) > 3); ε log₂ r ≥ 460/ln 2 = 663.6 ≥ 660 gives n ≥ 0.96ε log₂ r; 0.00217·0.9216/ln²2 = 0.00416 > 0.004. | identical | **VALID** |
| v2-12 Cor. 9.8, remark after it | Column count ≤ 2ψ(\|j\|) + 1 and β̂ ≤ 1 give the first two terms; Lemma 9.5(d), (e) give 28ϑL₁/L₂ and 94L₁²/(NL₂); the four bounds 2.424, 2.333, 2.306, 2.444 (·10⁻⁵) are < 2.5·10⁻⁵; the pair counts are ½ log₂² r (resp. ½ log₂² N) up to o(·). Two wedges: both conditions need L₂/L₁ ∈ [1.2·10⁶ϑ, (1.2·10⁶ϑ)⁻¹], so O(log r) pairs (none if 1.2·10⁶ϑ > 1). Exactly two thin sectors around the edges: near v, R is a union of at most three sectors of total angular span π/2 + 2ϑ < π, an admissible cone (convex type), so Theorem 7.4 applies. | identical | **VALID** |
| v2-13 Prop. 10.1 | (1) Theorem 7.4 with r = N^ε: (C₀²/16)ε²ln²N − O(ln N); Theorem 7.6 is monotone in λ ∈ [λ₀⁻¹, λ₀] and H ≥ N^ε; Cor. 7.9(i) with r = min{N^ε, N}. (2) R_N △ S ⊂ (R_N ∖ Q_N) ∪ (S ∖ Q_N), S ∖ Q_N outside B(v, N), whose density is ≤ 302(3√2·10⁻³)³ = 2.306·10⁻⁵ < 2.31·10⁻⁵; 3.6 + 2.31 = 5.91 < 7.5. (3) Theorem 9.4: #pairs ≤ ‖R_N‖/0.00217. (4) Theorem 1.8 and Cor. 1.9(i) are statements for each N separately and Φ comes from W₀ only, so the single-scale use is legitimate; r = ⅓, b₂ = 64: a₂ln²(N/(192(p + 1))) ≥ a₂ln²(N^ε/384) since p + 1 ≤ 2N^{1−ε}. | identical | **VALID** |
| v2-14 Prop. 10.2, consequences | Poisson summation; (i) the fractional f_N ≈ 1 near each corner of Q_N at scales ≪ N, i.e. positive-density "protrusions", with bounded norm, so an argument that controls the perturbation only in L² cannot reach positive density; (ii) R ⊃ ℤ² ∩ B(v, r): windowed plane vanishes on D_{a,b}, tails small; (iii) pointer. | identical; the wording of (i)–(iii) is commentary and accurate | **VALID** |
| v2-15 Prop. 10.3, threshold, example | Successive minima of B_T (vol 8): λ₁ ≥ min{1, (c_α/2)^{1/3}} = Λ^{−1/2}, λ₃ ≤ λ₁⁻² ≤ Λ; determinant expansion gives \|det(u₁, u₂)\| ≥ T²/(3Λ); Cramer: \|y·ε\| ≤ 12√2Λ³NT⁻³ = ⅛ for T = Λ(96√2N)^{1/3}; on the coset, {k·α} = c + m·ε ∈ [⅛, ⅞], so the condition is "concave > linear", a convex K ⊃ P; radius (N − 1)/(4ΛT) ≥ N^{2/3}/(21Λ²) iff N ≥ 21/(21 − 4·5.14) = 47.7, so N ≥ 48 ((96√2)^{1/3} = 5.1396); Step 4: x ↦ Uᵀx preserves Haar measure (Fourier coefficients); φ₂ is defined with bounded convex sets containing a closed disc ✓; 21·64 = 1344. Example: φ = 1 − 2 dist(x, [0, N − 1]²)/N is concave (−dist to a convex set), ϑ ≈ 1 − o(1) at distance o(N), so by equidistribution most such points are in R_N. | identical; Lemma 10.4 (norm of the algebraic integer a₃²ξ₁, a₃θ a root of X³ + a₂X² + a₁a₃X + a₀a₃²) ✓ | **VALID** |
| v2-16 Rem. 10.5 | Under (S): λ^{3+δ} ≳ T^{−δ}, so λ₃ ≤ λ₁⁻² ≲ T^{2δ/(3+δ)} ≤ C′_δT^δ; T^{3−3δ} = 96√2C′³N; radius ≍ N/T^{1+δ} = N^{1−(1+δ)/(3−3δ)}; (C₀²/12)(⅔ − O(δ))² = C₀²/27 − O(δ). Schmidt's linear-form theorem (Acta Math. 125 (1970)) gives ‖q·α‖ ≥ \|q₁q₂\|^{−1−δ} ≥ \|q\|^{−2−2δ} when q₁q₂ ≠ 0, and Roth's theorem the case q₁q₂ = 0, as the remark says. | identical; the remark is explicitly conditional ("Conditionally on (S)", "this extension is conditional") | **VALID** (conditional, correctly marked) |
| v2-17 §10.4, after Problem 10.6 | Theorem 9.1 with overlap K gives ‖1_R‖ ≥ (c ln²N)·c/K; with θ = 0, K = 4 the condition of ML-B holds for R whenever Theorem 9.4 applies at c′ln²N pairs (each term ≥ 0.0087); the "random protrusions" sentence is labelled heuristic (a random set of density p in a region of area ≍ N² has \|F\| ≍ N typically). | identical | **VALID** |
| v2-22 §8.4 intro, §8.1 last sentence | The corners of the square lie in the interior of D = conv{P₁, …, P₄} (ℓ¹ distance 1 < 3/2 from (½, ½)), so they are not extreme points of W_O in any direction; the heuristic is about the methods of §§4–6 only. | identical | **VALID** |
| v2-23 §11 quadrant model | see duty 5 | — | **VALID** (reproduced) |

**Finding (v2 duty 1/2, Lemma 9.3).** The proof of Lemma 9.3 (l. 850) writes "cot(9π/(8L)) ≥ x₀ cot x₀ · 8L/(9π) ≥ 0.93408·0.28294 L". In
fact x₀ cot x₀ = 0.9340790… < 0.93408 at x₀ = 9π/64 (30-digit check), so the middle inequality is false in the sixth digit; constructor B
wrote "=" (an approximation), and the paper turned it into "≥". The conclusion is unaffected (0.9340790·0.2829421 = 0.26429 ≥ 0.2642).
Required change R6 below.

### V2 duty 2 — blind checks of the version-2 items (part 2: Remark 5.4, §§1.4–1.5, Remarks 7.10 and 10.8, §12)

| Item | Own check (before reading the paper's justification) | Paper | Verdict |
|---|---|---|---|
| v2-18 Rem. 5.4(b), new sentence | In a Jordan curve made of segments every corner is the common endpoint of two segments of positive length, and the rest of the curve has positive distance from it (compactness, injectivity), so the corners are isolated and near each of them Ω and Ω̄ agree with an angle on a disc; a Lipschitz boundary is rectifiable, hence of finite upper Minkowski measure. Travaglini's definition (p. 110) also asks for a compact set, the closure of an open set, with the origin in its interior: true for Ω̄ after a translation, not for Ω itself. Second half: a clean corner (Definition 7.3) leaves the two boundary rays arbitrary, so Corollary 7.7(i) applies to every W with Ω ⊂ W ⊂ Ω̄. | the sentence is my R5(e) text; "in substance" covers the normalisations | **VALID** (optional O12) |
| v2-19 §1.4, §1.5 wording | §1.4: "within distance N^{o(1)}" is Prop. 10.1(1) for every ε > 0; "positive weighted density … at almost all dyadic scales" is Prop. 10.1(2) (all but ε ln²N of the ≍ ln²N pairs); the quasi-periodic sentence matches Prop. 10.3, Lemma 10.4 and Remark 10.5 (proved for (θ, θ²), θ cubic; conditional otherwise); then Prop. 10.2, Problem 10.6 (marked open), and 0.95–1.12 from §11. §1.5: the caveat "for integer N and without translations" is right, since [Tr] and [LRZ] treat integer dilates about the origin; the known/new tags agree with `audit_hostile_B.md` and with the sources (duty 4). | — | **VALID** (the abstract's version of the open case is not: R7; optional O13) |
| v2-20 Rem. 10.8, Kolomoitsev–Lomako | [KL18] (arXiv:1801.00608 source, /tmp), §4, Theorem 4.2: P a bounded convex polyhedron with [0,n₁]×⋯×[0,n_d] ⊂ P ⊂ ℝ^d₊, n_j ≥ 1 ⇒ Π_j log(n_j + 1) ≲ L(P). The whole proof: the polydisc Hardy inequality (Rudin, p. 69, cited there) gives L(P) ≳ Σ_{k∈P∩ℤ^d₊} Π_j (k_j + 1)⁻¹, and the sum is restricted to the box. Convexity is not used, only that P ∩ ℤ^d is a finite subset of ℤ^d₊; for d = 2 this is Corollary 7.9(ii). | identical | **VALID** |
| v2-21 Rem. 7.10 | (a) [Li06, Lemma 4.2], labelled "([L2, LRZ])", is the localization lemma ‖L^ψ_K‖ ≥ C‖L^{ψφ}_{K∩B_δ(x₀)}‖ (φ supported in B_δ(x₀), with integrable Fourier transform); [Tr, p. 107]: a C^∞ cut-off Φ equal to 1 near a vertex, ‖D_N‖₁ ≥ c‖ψ_N ∗ D_N‖₁, "Now Yudin's proof works for the polynomial ψ_N ∗ D_N with minor changes"; the p. 110 quotation is verbatim. (b) Theorem 7.6 gives (C₀²/16)[ln₊²(λ(H − 2)) − ln²(e + λ)] − ι ≈ (C₀²/16)(2 ln λ ln H + ln²H) for λ ≫ 1, of order ln λ ln H when λ ≥ H. That is the true order: a triangular cap of this shape lies in an H × λH box, where [KL18, Theorem 4.1] gives L ≲ ln(H + 1) ln(λH + 1). So "only of the order of the trivial bound" (from constructor B's "reduces to the trivial") is misleading: no trivial argument gives ln λ ln H, and the bound is sharp in order (optional O14). (c) [Li06, Theorem 4.2] (LRZ): an open U with ∂S ∩ U = V, V of smoothness r > max(1, (n − 1)/2 + α) with non-vanishing principal curvatures ⇒ ‖L‖ ≥ C N^{(n−1)/2−α}; for partial sums (α = 0) in the plane, "smoothness greater than 1, non-vanishing curvature, N^{1/2}" ✓. Case 1 of Corollary 7.8(c) satisfies it near the chosen point (C² arc, curvature ≠ 0 nearby, regular embedded arcs) ✓; a cusp needs a curved arc, since two segments meeting at angle 0 or 2π overlap ✓. The list of uncovered cases is right: a union of several sectors is not an angle, and the graph of a primitive of the Cantor function is a convex C^{1, log 2/log 3} arc with curvature 0 a.e. that is not straight, outside LRZ and the polygon results. "Travaglini's remark covers sets that agree with one angle near some point" omits his normalisations (optional O15). (d) If (i) allowed r > N, R = Q_N (R ∖ Q_N = ∅) would give ‖Q_N‖ ≥ c ln²r for every r ✓. | identical | **VALID** (optional O14, O15) |
| v2-24 Problem 12.1 | The first sentence restricts to protrusions that "are not quasi-periodic"; the second offers "Test cases that are still quasi-periodic", which the first sentence excludes. The settled class is narrower than "quasi-periodic": Prop. 10.3 needs a concave profile and a frequency with (BA), and (BA) is proved only for (θ, θ²), θ cubic. §10.4 (l. 1054) states the open class correctly ("not of the quasi-periodic form of Proposition 10.3 with a frequency satisfying (BA)"); the abstract (l. 51) and `STATUS.md` (l. 25–26) use the imprecise "not quasi-periodic". The third sentence (Problem 10.6 would settle all these cases) is right. | — | **VALID WITH FIXES** (R7) |

All 24 version-2 items: 23 VALID, 1 VALID WITH FIXES (v2-24); none INVALID. Proposition 10.3 is stated under (BA) and proved
unconditionally only for cubic (θ, θ²) (Lemma 10.4); general α is conditional on (S) in Remark 10.5 ("Conditionally on (S)", "this
extension is conditional"; Schmidt not re-checked, said so). Constructor B's "≤ 1.5" and its §8 numerics are not used.

### V2 duty 1 — statements against the verified record

| Paper (v2) | Verified result (`constructor_B.md` v3, `AUDIT.md` 09:17 PT) | Differences, all checked above |
|---|---|---|
| Lemma 7.1, Lemma 7.2 | Lemma 1; weighted fibre step of Theorem C | written out (v2-1) |
| Def. 7.3, Theorem 7.4, Cor. 7.5 | Theorem C; its right-angle case | ln₊, explicit steps, ι = 0/1; Cor. 7.5 for all r > 0 instead of r ≥ 45 (v2-2, v2-3) |
| Theorem 7.6, Cor. 7.7 | C′, C1 | ln₊; ι = 0 for the convex type (v2-4, v2-5) |
| Cor. 7.8, Cor. 7.9 | C3, C4 | hostile B's s₀ fix and regular embedded C² arcs; blind C's r ≤ N (v2-6) |
| Theorem 1.10 | qualitative form of C1(i), C3(a) | v2-7 |
| Cor. 8.2, Rem. 8.3 | C2 | via Cor. 7.5; positivity remark (v2-8) |
| Theorems 9.1, 9.2, Lemma 9.3, Theorem 9.4, Lemma 9.5 | A₀, A, Q, B, W | frequency centres; complements of quadrants (v2-9, v2-10); one wrong digit (R6) |
| Cor. 9.6–9.9 | B1–B4 | ε-form of B2; explicit ranges; hostile B's rewording of the cusp remark (v2-11, v2-12) |
| Prop. 10.1, 10.2, 10.3, Lemma 10.4, Rem. 10.5, Problem 10.6 | D (item 2 weakened as required), Fact F, E (under (BA)), ML-B | v2-13 to v2-17 |

No statement exceeds the verified record. The rewritten abstract, line by line: the lattice reformulation, descent, (H) bound and
its classes, slab theorem and protrusions on few hyperplanes are v1 (verified); "lower bounds of order ln²λ from a single clean corner
of a cone or a single convex cap …, uniformly over real dilations and translations" is Theorems 7.4 and 7.6; the W_O sentence is §8.2,
Heuristic 8.4 (labelled heuristic) and Corollary 8.2; "clean right angles survive protrusions that are sparse, lie on few lines, or form
thin wedges or cusps, at many dyadic scales" is Corollaries 9.6–9.9; the cubic sentence is Prop. 10.3 with Lemma 10.4. Only the
open-case sentence is imprecise (R7). §1.3's multiscale paragraph: 0.00217 is Theorem 9.4, and "(0.0045 − o(1)) ln²r" for a clean
right angle is Cor. 9.6 (lattice vertex) or Cor. 9.7 with the two boundary lines as protrusions (0.00217/ln²2 = 0.004517). §1.4 is
correct (v2-19). §12: Problem 12.1 needs R7; Problems 12.2 (a disproof in dimension 2 disproves every n ≥ 2, by descent) and 12.3
(the candidates [0,1)ⁿ ∪ Z are not closed) are correct, and 12.4, 12.5 are unchanged (v1-16).

### V2 duty 3 — earlier required changes

| Change | v2 location | Status |
|---|---|---|
| Audit 1 R1 (Cor. 2.6 "if W is bounded") | l. 274 | resolved |
| Audit 1 R2 ((H) only in the direction ξ in case (d)) | l. 143 | resolved |
| Audit 1 R3 (Table 1: 6.28, 16.00) | Table 1 | resolved (equal to the rerun output) |
| Audit 1 R4 = audit 2 R3 (Travaglini: origin in the interior; attributed to Podkorytov) | §1.2, l. 143 | resolved |
| Audit 1 R5(a)–(f) (Example O satisfies the conjecture) | abstract; §1.4; §8 (retitled, Cor. 8.2, Rem. 8.3, §8.4); old Problem 9.1 replaced by Problem 12.1; §1.2 and Rem. 5.4(b); §1.6 | resolved; the new Problem 12.1 needs R7 |
| Audit 1 O9, O11 | l. 143; [JS23] | applied |
| Audit 2 R1 (grid factor 8 in all rows of Table 1) | §11, Table 1 | resolved (rerun identical) |
| Audit 2 R2 (single-point minima 0.245, 0.248; M = 64·2N) | l. 1110 | resolved |
| Audit 2 RR1 (run time; printed checks) | l. 1078 | resolved: "about three minutes" (my rerun 3 min 5 s), and the output prints ‖{0,…,N}‖² beside the grid values and ‖Q₈‖ for M = 256, 1024 |

### V2 duty 4 — citations

- [Tr93] (/tmp copy): p. 107 (cut-off at a vertex, Yudin's proof "with minor changes"), p. 110 (definition of partially polygonal
  sets and the quotation "range from log²(N) to N^{1/2}") match §1.2, Remark 7.10(a), Remark 8.3 and Remark 5.4(b) (up to O12).
- [LRZ95]: through [Li06, Theorem 4.2] as above. Crossref (doi:10.1007/s00041-001-4033-4): J. Fourier Anal. Appl. 2 (1995), no. 3,
  287–301, published June 1995; [Li06] itself writes 1996, so the paper's 1995 is right.
- [Li06]: Lemma 4.2 ([L2, LRZ]), Theorem 1.3 ([L2,3]: smoothness [(n+2)/2] with a point of non-vanishing principal curvatures ⇒
  ≥ C N^{(n−1)/2}) and Theorem 4.2 as cited in §1.2 and Remark 7.10(c).
- [KL18]: Theorem 4.2 and its proof as above; Crossref (doi:10.1090/tran/7225): Trans. Amer. Math. Soc. 370 (2018), no. 10, 6909–6932.
- [Sch70]: Crossref (doi:10.1007/BF02392334): Acta Math. 125 (1970), 189–201. Its content is used only in the conditional Remark 10.5,
  which says that it was not checked.
- [JS23]: Crossref (doi:10.21494/ISTE.OP.2024.1173): Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76, now with a DOI link.
- The other ten items are unchanged from version 1 (diff of the bibliography against ba7ea88), where I checked them in round 1. All 16
  items are cited.

### V2 duty 6 — build and metadata

Three pdflatex passes of the committed `main.tex` in /tmp/llp_audit1/build_v2: exit status 0; the log has no warnings, no undefined
references and no over- or underfull boxes; 29 pages. Normalising /CreationDate, /ModDate and /ID, the committed `main.pdf` is
byte-identical to my build (607 195 bytes each), and the two pdftotext outputs are identical. pdfinfo (both PDFs): Author "Curated by
Paata Ivanisvili", Creator and Producer empty, Title as in `\title`. The author line is exactly "Curated by Paata Ivanisvili" (l. 45
and the running heads). Name check: a case-insensitive search of `main.tex` and of the PDF text for company, lab, product and agent
names matches only the required acknowledgment sentence (l. 1141), which stands directly before the bibliography under the unnumbered
heading "Acknowledgments".

### V2 duty 7 — writing

The new sections are precise and in plain mathematical English. Constants are explicit and checkable, conditional statements are
marked as such ((BA), (S), "heuristic", "evidence only"), and the credits are careful and match the sources. Version 2 has two
precision problems: a false digit (R6), and the description of the open case in the abstract and Problem 12.1 (R7). The remaining
points are optional (O12–O15).

### Required changes (version 2)

- **R6 (proof of Lemma 9.3, l. 850).** Replace
  `x_0\cot x_0\cdot\frac{8L}{9\pi}\ge0.93408\cdot0.28294\,L\ge0.2642L`
  with
  `x_0\cot x_0\cdot\frac{8L}{9\pi}\ge0.93407\cdot0.28294\,L\ge0.2642L`.
  (x₀ cot x₀ = 0.9340790… at x₀ = 9π/64; 0.93407·0.28294 = 0.264286 ≥ 0.2642.)
- **R7 (description of the open case).**
  (a) Abstract (l. 51): replace "The planar case that remains open is that of protrusions of positive density near every corner at
  almost all scales that are not quasi-periodic. We isolate a missing lemma on dyadic frequency boxes that would settle it." with "The
  planar case remains open, for example for protrusions of positive density near every corner at almost all scales that are not
  quasi-periodic. We isolate a missing lemma on dyadic frequency boxes that would settle the planar case."
  (b) Problem 12.1 (l. 1117): replace "and are not quasi-periodic. Test cases that are still quasi-periodic are the sets" with "and are
  not of the quasi-periodic form of Proposition~\ref{prop:E} with a frequency satisfying (BA). Test cases are the sets".
  (c) The "Open:" line of `STATUS.md` (l. 25–26) should then be worded as in §10.4 (writer's file; I do not edit it).

### Optional (version 2)

- **O12 (Remark 5.4(b)).** "Such domains and their closures have isolated corners, so they are partially polygonal in Travaglini's
  sense" → "Such domains have isolated corners, so their closures, translated so that the origin is an interior point, are partially
  polygonal in Travaglini's sense". This is my own R5(e) wording, which left out his normalisations; Remark 8.3 states them.
- **O13 (§1.5, l. 200).** "The curved case of Corollary~\ref{cor:tame}" → "The case of Corollary~\ref{cor:tame}(c) with a curved arc".
  Remark 7.10(c) shows that the convex arcs of (a) are not covered by [LRZ] in general.
- **O14 (Remark 7.10(b)).** "while for a long thin cap ($\lambda\gg1$) it is only of the order of the trivial bound $\ln\lambda\ln H$"
  → "while for a long thin cap ($\lambda\ge H$) it is of order $\ln\lambda\ln H$". The bound is sharp in order there, and no trivial
  argument gives it.
- **O15 (Remark 7.10(c)).** "Travaglini's remark covers sets that agree with one angle near some point" → "Travaglini's remark covers,
  up to his normalisations, sets that agree with one angle near some point".
- From part 1: in Theorem 7.6, ln₊(0) for σ(H) = 0 is covered by "we may assume σ(H) > 0"; no change needed.

### Verdict (version 2)

**PASS WITH MINOR REVISIONS (required changes R6 and R7, with the exact replacement texts above).** All theorems, propositions and
corollaries agree with the verified record. The 24 version-2 items are valid (v2-24 with the fixes of R7). The earlier required changes
of both audits are resolved, the citations match the sources, the numerics reproduce byte for byte, and the build is clean with the
required metadata. Once R6 and R7 are applied, I have no further objections to marking version 2 final.

## Version 2 re-review

Files: pre-round source /tmp/ll_v2_before_rev.tex (md5 3b58a010742559d56d0dedf921ae073e, the version audited above); new `main.tex`
md5 a479075d0649d2d1f0b6be8298df9da3 and `main.pdf` md5 1654a485d485c0b7067ddc0744d18597 (29 pp.), commit 1cbe2de. The diff changes
eight places (abstract; a new line after `\maketitle`; §1.4; §1.5; Remark 5.4(b); Remark 7.10(b)–(d); proof of Lemma 9.3; Problem
12.1), exactly those listed in `REVISIONS.md` ("Version 2, revision round"). Nothing else changed.

| Change | Inserted text checked | Verdict |
|---|---|---|
| R6 (Lemma 9.3, l. 851) | "≥ 0.93407·0.28294 L ≥ 0.2642L" (x₀ cot x₀ = 0.9340790…; 0.93407·0.28294 = 0.264286) | correct |
| (1) abstract, merged R7(a) | "… is essentially that of protrusions … that are not of the quasi-periodic kind just described. We isolate a missing lemma … that would settle the planar case." The "kind just described" includes the concave profile, so quasi-periodic protrusions with other profiles are no longer presented as settled; "essentially" covers the (BA) frequencies that are not cubic (settled by Prop. 10.3) and the further properties of Prop. 10.1. | correct |
| (2) Problem 12.1, merged R7(b) | "not of the quasi-periodic form treated in Proposition 10.3 (a concave profile and a frequency satisfying (BA)). Quasi-periodic test cases are …": consistent with §10.4, and the test cases are now outside the excluded class | correct |
| (3) §1.4 (audit 2 R1(b)) | "open for protrusions … not of the form treated in Proposition 10.3; these include quasi-periodic protrusions with a non-concave density profile (Problem 12.1)" | correct |
| (3) Remark 7.10(b) (audit 2 R3; supersedes my O14) | With B(λ) = (C₀²/16)[ln₊²(λ(H − 2)) − ln²(e + λ)] − ι: for fixed λ, (C₀²/16) ln²H − O(ln H) ✓. Where B > 0, λ(H − 2) > e + λ > 1, and then d/dλ of the bracket is 2[ln(λ(H − 2))/λ − ln(e + λ)/(e + λ)] > 0, so B increases with λ ✓. If σ(H) = λH ≤ A, then B ≤ (C₀²/16) ln₊²A = O(1), which is trivial ✓. λ = σ(H)/H as in Theorem 7.6. | correct |
| (4) O12, O13, O15 | Remark 5.4(b) "their closures, translated so that the origin is an interior point, are partially polygonal"; §1.5 "The case of Corollary 7.8(c) with a curved arc"; Remark 7.10(c) "covers, up to his normalisations," — my texts verbatim | correct |
| (4) audit 2 O2, O3 (Remark 7.10(d)) | "C₀²H_N², better than (ii)": (ii) gives (C₀²/16)[ln₊²(0.0318N) − 2.41] < C₀² ln²(N + 1) ≤ C₀²H_N² ✓; "for R = Q_N the set R ∖ Q_N is empty, while the right side tends to infinity with r" ✓ | correct |
| (5) `\enlargethispage{\baselineskip}` after `\maketitle` | layout only; page 1 (rendered at 60 dpi) ends above the footnote with the subject classification, with no collision | fine |

Build: three pdflatex passes in /tmp/llp_audit1/build_v2r, exit status 0; the log has no warnings, no undefined references and no over-
or underfull boxes; 29 pages. Normalising /CreationDate, /ModDate and /ID, the committed `main.pdf` is byte-identical to my build
(607 659 bytes each), and the pdftotext outputs are identical. pdfinfo: Author "Curated by Paata Ivanisvili", Creator and Producer
empty, Title unchanged. The `\hypersetup` line, the author line and the required acknowledgment sentence are unchanged (identical line
hashes before and after; the acknowledgment now at l. 1142, directly before the bibliography). The name search matches only that
sentence, in the source and in the PDF text.

`STATUS.md` l. 25–27 (R7(c)): "not of the quasi-periodic form of Proposition 10.3 (concave profile, frequency satisfying (BA)); these
include quasi-periodic protrusions with a non-concave profile". This agrees with §10.4, §1.4 and Problem 12.1, and so does the
Problems row (l. 140). R7(c) is done.

**Verdict (version 2 re-review): PASS.**
