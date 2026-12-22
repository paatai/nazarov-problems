Curated by Paata Ivanisvili

# Hostile paper audit 3 (first auditor of version 3) — paper/dilation-transport, version 3 (N105)

22 December 2026, 02:14–03:13 PT. Audited: `main.tex` md5 edcae6a4830b5f27ff35aaf742467f41, `main.pdf` md5 dc6b203202b8147611c52cd13ed24d66 (31 pp.); unchanged during the audit.
Files of this audit: `code_audit3/` (`fixes.diff`, `optional_1.diff`, `optional_2.diff`, `check_section9.py/.log`, `whole_segments.py/.log`). The reports of the second auditor were not opened.

## 1. Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 6 MINOR

* The new part (Theorem 1.5, Corollary 1.6, Section 9) is **correct and completely proved in the paper**. I read it line by line and derived every step again by hand; no gap.
* **Problem 11.3 is not open.** It has a short answer, for every κ ≤ 1 and for every measure on the line with a continuous positive density: if μ(C) ≥ 1−δ, condition (H_T) gives nothing better
  than the trivial bound μ(A) ≥ μ(C). Statement and complete proof: `optional_1.diff` (new Proposition 7.3, two thirds of a page) and Section 5 below. **It needs a second check before it is used.** I recommend to use it:
  it is stronger than Theorem 1.4, and it strengthens the abstract and the introduction. If it is not used, Problem 11.3 has to be deleted, together with the last sentence of Section 7.4.

## 2. The new statements, one by one

| Statement | Statement correct | Proof in the paper |
|---|---|---|
| Section 9.1: (I_T) for A = K∖B ⟺ B is δ-sparse along T (K bounded) | yes | complete |
| Lemma 9.1 (density β), (9.2), facts on V, T₀, Ψ | yes | complete (constants: 8.25 τ instead of 9 τ; 1/192; 4c = 1/1728) |
| Lemma 9.2 (the set B₀, stability) | yes | complete |
| Lemma 9.3, (9.4), (9.5); Theorem 1.5 (i), n = 2 | yes | complete |
| Lemma 9.4 (potential in pieces ⟹ Brenier map) | yes | complete |
| Lemma 9.5, (9.6)–(9.10); Theorem 1.5 (ii), n = 2, disc | yes | complete |
| the same for the square, transfer to (0,1)² | yes | complete |
| Theorem 1.5 for n ≥ 3 (products), constant c/2 | yes | complete |
| Corollary 1.6 | yes | complete |
| Proposition 9.6 (hypothesis (b) of Proposition 8.10 cannot be dropped) | yes | complete; all hypotheses of Proposition 8.10 other than (b) hold |
| "(I_T) ⟹ (H_T), so whole segments do not suffice for these measures" (Sections 1.5, 7.4, 11.3) | yes | one line, correct |

So the two statements that had fewer than two complete checks (Brenier map on the cube; Proposition 9.6) now have one more, for the proof that is printed.

**The seven points of `STATUS.md` ("Where a referee should look first").**
1. *Lemma 9.1(a).* For x = (X,V(X)+σ): p_x(t′) ∈ C₀ for t′ ≤ σ/2, so τ(t) ≥ min{t,σ/2} ≥ σt/2 for σ ≤ 2. In H, g(p_x(t′)) ≤ a(X)(2t′−1)+4σ (Lipschitz constant 3/2 in λ, 8/3 for λ in z). The part of [0,t] in C₀ costs at most a(X)τ ≤ τ/4 when
   ∫₀ᵗ(2t′−1) = t²−t ≤ 0 is completed. Sum ≤ τ/4+4σt ≤ 8.25 τ, for every t. As ϑ ≤ δ, δ(t−τ)+ϑτ ≤ δt.
2. *Lemma 9.2, small t and Step 3.* The part λ < ω of the layer is empty, so nothing happens before t = ρ_ω/2; after that the error o(1) is absorbed by ωδt. In Step 3 a point q_k(t′) ∈ B₀ with t′ ≤ t_k exists because the measure is > δt_k ≥ 0; it is within
   2t_k+1/k of C₀, so t = lim t_k > 0; reversed Fatou with the closed set B₀. The factor 1−ω makes the inequality strict. Correct.
3. *Lemma 9.3.* The segment may leave the part where h is periodic, but B does not reach there (2 ≤ X ≤ N³−1), and only B ⊂ 𝒜⁻¹(B₀) matters. The point x itself has 0 ≤ X ≤ N³. For C^σ: h ≥ σ on [σ,1−σ] because η/b > 1; T^σ → T uniformly; 𝒜 is fixed.
4. *Lemma 9.4.* Φ₀ is convex on segments that avoid the finitely many crossing points and are not contained in a line; the others are limits. The tangential derivatives agree, so only the normal jump matters. The maximum point is unique, hence T = ∇ψ is continuous
   on ℝ², T∘S_i = id on the closed cells, S is injective, μ(C) = s, and the push-forward follows. Correct, also for points of ∂K.
5. *Section 9.4.* Jump of ∂₁Φ at y₁ = e: Γℓ² − ½[L′/L²]ϱ ≥ Γℓ²−½·2Γ·ℓ² = 0. Disc near the highest point: |S_i(y)|² ≤ |y|²−½wy₁+w²/16+3ℓ with y₁ ≥ b ≥ w; for |y₁| ≤ b the map is (sy₁,y₂). Order of the choices N, P, ς: consistent. Lemma 9.5: all of [x,y] lies within 5ℓ/4 of one line
   p₂ = 2kℓ and the other lines are 2ℓ apart, so B is met only near this line; |𝒜_k(x)−x⁰| ≤ 2η+4η+η.
6. *Proposition 9.6(1).* 𝓗′ < 0: the numerator is at least (1−2η)·⅞η−½η(1+η) > 0 where h′ < 0. So Φ is a bijection onto U and λ decreases in x₂. Correct.
7. *Section 1.5.* It claims no more than is proved: (I_T) for the two classical maps, κ ≤ 1/n, C ⊄ A_δ; other information and other maps are excluded explicitly. In agreement with sheet N105.

**Numerical evidence** (`check_section9.py`, written independently of `code/h7_plane_check.py`): exact rational arithmetic for the Knothe map (N = 8, 25, 400) and for the gradient of Φ (N = 8, P = 10⁶; N = 40, P = 10¹¹), with the disc near its highest point, all kinds of
lines, and monotonicity of the gradient for close pairs of points; all inequalities of Section 9 that were tested hold (distance to the model ≤ 2.44η and ≤ 2.61η, allowed 5η and 7η). A set B₀ whose area really exceeds δ+3cϑ was tested along perturbed segments for δ = 0.2, 0.5, 0.8: no violation.

## 3. The rest of the paper

* A program compared version 2 (md5 001e140d…) with version 3 section by section. Sections 2–6 and 10 are identical (one theorem number in a heading), Sections 7, 8 and 11 differ exactly where `REVISIONS.md` says so. The new sentences there are correct.
* Three runs of pdflatex: no warning; the theorem numbers that are written by hand in headings are right; no undefined reference; author line, pdfauthor and the Acknowledgments sentence as prescribed; no internal jargon.
* `code/p7_check.py`: only the theorem number in two strings has changed.

## 4. Credits

* Quotations: compared with the texts of Bobkov–Nazarov (p. 56), Bobkov 2003 (Remarks 2.2, 2.3, p. 156) and Bobkov 2007 (Theorem 4.1, p. 1080, and the proof): verbatim and in the right context. The description of Bobkov's argument (only the density on [x,T(x)] is used) is right.
* [CGS]: SIAM J. Math. Anal. 41 (2010), no. 6, 2554–2576, and the description of its result: right.
* Missing: S. G. Bobkov and J. Melbourne, *Hyperbolic measures on infinite dimensional spaces*, Probab. Surv. 13 (2016), 57–88. It extends (1.4) to infinite dimension, and after Theorem 1.3 it says that all proofs are based on localization. Added in `fixes.diff`.
* Novelty: three web searches and five arXiv searches (transport or transference plans and sharp dilation inequalities, Knothe map and localization, Brenier maps in thin domains) found no earlier work on the question which maps carry enough information. "As far as we know" is adequate.

## 5. Problem 11.3 has an answer

**(a) Two gaps, by hand.** K = (0,1), Lebesgue measure, δ = ½, C = (0,2/5] ∪ [1/2,3/5], so μ(C) = ½, T(x) = 2x on (0,2/5], T(x) = 2x−1/5 on [1/2,3/5]. Let K∖A = B = (2/5,1/2) ∪ (3/5,33/50) ∪ (43/50,1). Then |B∩[x,T(x)]| ≤ ½|T(x)−x| for every x ∈ C, and
μ(A) = 7/10, while φ_{1,δ}(½) = 3/4 and φ_{0,δ}(½) = 0.7071… The first gap lies on the way of points that move by more than its length; so it may be contained in B.

**(b) Proposition** (`optional_1.diff`, Proposition 7.3). *Let μ be concentrated on an open interval K with a continuous positive density there (for instance κ-concave, not a point mass), δ, s ∈ (0,1), ε > 0. There are a relatively closed C ⊂ K with μ(C) = s and a Borel set A ⊃ C such that the
increasing map T from μ_C to μ satisfies |A∩[x,T(x)]| ≥ (1−δ)|x−T(x)| for every x ∈ C, and μ(A) < max{s,1−δ}+ε.* For s ≥ 1−δ this is below φ_{κ,δ}(s) = M_κ(s,1;δ) > s, for every κ ≤ 1.
*Proof in short.* Cut (0,1) ∋ F(x) into N cells; each has a gap of relative mass 1−s at its right end, changed by ∓τ in two short groups of ε′N cells near the two ends. Then F(T(x))−F(x) is the constant d = τε′/s, up to O(1/N), except near the ends, and T(x) ≥ x. So [x,T(x)] runs over about Nd cells, on which
p is nearly constant. Let B consist of the part (1−ε′)min{1−s,δ}/N of every gap in the middle. Then B has at most the proportion δ of every long segment. The complete proof is in the diff; I have checked it twice, and `whole_segments.py` confirms the construction in exact arithmetic for the
uniform measure and in floating point for seven other laws. Bobkov's bound (1.5) fits: its right side is at most 1−δ, so it is weaker than μ(F) ≥ μ(F_δ) if μ(F_δ) ≥ 1−δ.

**(c) One gap, in the sense of Theorem 1.4** (not in the diff). For κ = 1 one gap is never enough: (H_T) at its endpoints gives |J∖A| ≤ δ|J| (two lines, in the diff). For every κ < 1 one gap is enough: let μ be the reflection of ν_κ, K = (−c_κ,0), F(x) = (1+κx)^{1/κ} (eˣ for κ = 0), C = [x₀,0), F(x₀) = m.
If F(T(x)) = mt, then F(x) = m(1+(1−m)t), so y = x₀−T(x) = m^κ(1−t^κ)/κ and h(y)−y = m^κ((1+(1−m)t)^κ−1)/κ with h(y) = x−T(x). For κ < 1, y and h decrease in t and h−y increases, so h(0) > 0 and 0 < h′ < 1; Steps 2, 4 and 5 of Section 7.2 use nothing else (for 0 < κ < 1 the gap is bounded, and δh(y)−y is negative at its far end, so the zero y₀ exists). As τ → 0 the masses of the combs tend to
∫M′(z)F′(x₀−z)dz with M(z) = min{z,δh(z)}, and since F′ = F^{1−κ} decreases to 0 away from x₀, integration by parts gives
μ(B)/m → δ+∫₀¹ min{(1−δ)(1−t^κ)/κ, δ((1+(1−m)t)^κ−1)/κ}(1−κ)t^{−κ}dt. The integral is positive and increases as m ↓ 0, while 1−φ_{κ,δ}(1−m) = δm+O(m²). So the sharp bound fails for small m. (Tested for κ = −3, …, 0.9.)

**(d) Remark for the writer.** With (b), the old Theorem 1.4 with its proof (Section 7.2), Remark 7.1, Section 7.3(b), (c) and `p7_check.py` could be dropped; this would save about two pages. Corollary 7.2, Proposition 8.7(b) and Remark 8.11(a) would then have to be adapted. The diff keeps the old theorem, because this is the smaller change.

## 6. Issues (all MINOR), corrected in `fixes.diff` except no. 6

1. **Abstract.** "one increasing map for each side of each gap": *gap* is not defined there. With 1940 characters the abstract is also above the limit of arXiv (1920). New: "by increasing maps from an extremal measure"; two other phrases shortened (1908 characters).
2. **Section 1.1.** Reference to Bobkov–Melbourne added (Section 4 above).
3. **(9.5).** "if N is large enough" → "if N is large enough, depending on δ" (needed for δ → 1).
4. **Section 9.4.** The word *cell* is used without a definition; defined after "The dividing lines are …".
5. **Section 1.5.** "one wave length" → "one wavelength".
6. **Problem 11.3** (and the last sentence of Section 7.4) presents as open what has a short answer: `optional_1.diff` after a second check, or delete the problem.

## 7. Optional

* `optional_1.diff` (apply after `fixes.diff`): Proposition 7.3 with proof (new Section 7.5); abstract, Sections 1.4, 1.8, 7.1, 7.4, 8.4 adapted; Problem 11.3 deleted. 32 pp.
* `optional_2.diff` (after `fixes.diff`, with or without `optional_1.diff`; low priority): in Proposition 8.10 hypothesis (a) can be reduced to "Φ is injective on I×(0,1)". The other parts of (a) follow (proof in the diff, eight lines): on the vertical line over ξ the image of Φ is the set of the values of a continuous function 𝓗 of λ with
  𝓗(0) = h(ξ) > b(ξ) = 𝓗(1), and injectivity makes it strictly monotone. This is a stronger statement of a checked proposition; it needs a second check, too.
* All diffs were applied with `patch -p1` to a copy, in all three combinations, and compile without warnings.

## 8. md5

`fixes.diff` 88a1270a89cea8b4fb8266898396e84d, `optional_1.diff` c4e1286f029af3b972af7732b9ffe2a0, `optional_2.diff` 81bfd308d830c614d878dbc28fac8699.
