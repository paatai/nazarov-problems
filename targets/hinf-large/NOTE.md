STATUS (2026-12-08 01:40 UTC): locked note v1 (note-writer = constructor A). §1–§5 final (F7 annotated); §6 ledger updated at
the end of the constructor_A pass. Nothing in this target has been audited yet.

# NOTE — Is H^∞(𝔻) large in H²(𝔻)? (catalogue P014-Q2 / problem N140)

Local inputs: `catalog/papers/P014.md` (Q2 block, line 23 ff.), `catalog/openness/E1_uncertainty.md` (block P014-Q2, lines
355–363: STILL OPEN, checked 2026-12-06), `problems/N140-is-h-large-in-h/problem.tex`, and the related target
`targets/large-spaces/` (its audited Lemma 1.1 and Lemma 3.2 are reused here, not redone). The source was read from the archived
AMS-TeX draft `coe.tex` (989 lines), downloaded to `/tmp` only; "src Lxx" below means line xx of that file. The survey
W. Verreault, *Plank theorems and their applications: a survey*, Bull. Lond. Math. Soc. 58 (2026) e70230, arXiv:2203.05540, was
also read from `/tmp` ("survey Lxx" = line of its `main.tex`).

---------------------------------------------------------------------------------------------------------------------

## §1. Source (verbatim, exact locations)

F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287; English transl.
St. Petersburg Math. J. 9 (1998), no. 2, 407–419.

**The question** (Part 5, "Concluding remarks (written a year later)", src L888–897):
> "This paper was written about a year ago. I intentionally delayed with its publication hoping that someone would be able to
> combine Bang's approach with some other idea (say, with the classical Kahane--Katznelson--de-Leeuw technique) and to get the
> result that $U(\T)$ is large with respect to a system $\{\psi_j\}$ satisfying the same a priori assumption
> $\|\sum_ja_j\psi_j\|_2\le\bigl(\sum_ja_j^2\bigr)^{1/2}$ and the trivial necessary condition $\int_\T|\psi_j| d\mu\ge\b>0$.
> Despite the paper has got quite famous during that year and despite all my own efforts, this has not happened yet. Moreover,
> even a simpler question about ``largeness'' of $X=H^\infty(\Bbb D)$ in $H=H^2(\Bbb D)$ remains unanswered."

**Setting and definition** (Part 1, src L34–39 and L48–53):
> "Let $T$ be a measure space with probability measure $\mu$. Let $\psi_j:T\to\R$ be an orthonormal system [...] Suppose that $X$
> is some other space of functions on $T$ such that $||f||_2\le||f||_X$ for every $f\in X$"

> "We will call the space $X$ large (with respect to the system $\{\psi_j\}$) if for every sequence $\{a_j\}$ of positive
> numbers satisfying $\sum_ja_j^2=1$ there exists a function $F\in X$ such that $|(F,\psi_j)|\ge a_j$ for every $j$."

**Uniformity** (src L58–60): "if $X$ is large, we can find a solution $F$ of the coefficient problem $|(F,\psi_j)|\ge a_j$ with
uniformly bounded norm (i.e. such that $||F||_X\le C$ where $C>0$ does not depend on $a_j$)" (proof src L60–68).

**A priori assumption** (src L289–294): "from the very beginning we will assume that the inequality
$\Vert\sum_jc_j\psi_j\Vert_2 \le(\sum_jc_j^2)^{\frac12}$ is the only a priori information about the system $\psi_j$ we have."
(Real coefficients: src L304–306 "for every $c_j\in\R$".)

**Necessary condition** (src L313–314): "Trivial necessary condition. In general it is $||\psi_j||_{X^*}\ge\b>0$."

**The solved real case** (Part 2 Theorem, src L325–333): if $\|\psi_j\|_q\ge\beta$ then there is $F\in L^p(T)$ with
$\|F\|_p\le(3\pi/2)^{1-2/p}\beta^{-2}\le5\beta^{-2}$ and $|\int_TF\psi_j\,d\mu|\ge a_j$ for every $j$.

---------------------------------------------------------------------------------------------------------------------

## §2. Precise statement, notation, ambiguities fixed

**Notation.** 𝕋 = unit circle, m = normalized arc length. Functions in H^p(𝔻) are identified with their boundary values;
H² = {u ∈ L²(𝕋): û(n) = 0 for n < 0}; \overline{H²_0} := L² ⊖ H² = {u ∈ L²: û(n) = 0 for n ≥ 0}; P_+ = orthogonal (Riesz)
projection onto H². Inner product ⟨u,v⟩ = ∫_𝕋 u \bar v dm (for u, v ∈ H² this is (u,v)_{H²(𝔻)} = Σ û(n)\overline{v̂(n)}).
H^∞ = H² ∩ L^∞ with ‖F‖_∞ = sup_𝔻|F| = ess sup_𝕋|F|; A = disc algebra; H¹_0 = {h ∈ H¹ : h(0) = 0}.

**Dual norm.** For ψ ∈ L², ‖ψ‖_* := sup{|⟨f,ψ⟩| : f ∈ H^∞, ‖f‖_∞ ≤ 1}. Facts ([proved], constructor_A Lemma 1.1):
‖ψ‖_* = dist_{L¹}(\bar ψ, H¹_0) (the norm of \bar ψ in L¹/H¹_0, the predual of H^∞); the sup is attained; the sup over the ball
of A is the same; ‖ψ‖_* = ‖P_+ψ‖_*; ‖ψ‖_* ≤ ‖ψ‖_1 ≤ ‖ψ‖_2.

**Statement (Q), chosen form.** Let J be an index set, ψ_j ∈ H² (j ∈ J), β > 0, with
- (B_ℝ) ‖Σ_j c_jψ_j‖_2 ≤ (Σ_j c_j²)^{1/2} for all finitely supported **real** (c_j);
- (N_β) ‖ψ_j‖_* ≥ β for all j.

Is it true that for every (a_j) with a_j > 0 and Σ a_j² = 1 there is F ∈ H^∞ with |⟨F,ψ_j⟩| ≥ a_j for all j?
**Quantitative form (Q_C):** moreover ‖F‖_∞ ≤ C(β) with C depending only on β (not on the system, J, or a).

**Ambiguities fixed.**
- (A1) *Real vs complex Bessel coefficients.* The source uses real c_j (src L304–306); `problem.tex` writes |c_j|². Complex
  Bessel (constant 1) ⟹ (B_ℝ) ⟹ complex Bessel with constant √2. We take the weaker (B_ℝ); positive results below hold under it.
- (A2) *The pairing.* (F,ψ_j)_{H²} = ⟨F,ψ_j⟩ = ∫F\bar ψ_j dm (sesquilinear). The bilinear pairing ∫Fψ dm is degenerate on H²×H²
  (it equals F(0)ψ(0)), so it is not a possible reading.
- (A3) *Meaning of ‖·‖_{(H^∞)*}.* Norm of the (anti-linear in ψ) functional f ↦ ⟨f,ψ⟩ on H^∞ = the L¹/H¹_0 quotient norm of
  \bar ψ = the same functional's norm on A (Lemma 1.1). (N_β) is necessary: if F with ‖F‖_∞ ≤ C solves the problem for every a,
  then with a concentrated on one index, ‖ψ_j‖_* ≥ a_j/C → 1/C.
- (A4) *"Large".* ‖F‖_2 ≤ ‖F‖_∞, so the source's framework applies (X = H^∞, H = H²). For a fixed system, "large" ⟺ "C-large for
  some C" (src L58–68; audited as large-spaces Lemma 1.1, valid for any normed X). The uniform version C = C(β) is the natural
  quantitative question (it is what Nazarov proves for L^p).
- (A5) *Index set.* a_j > 0 with Σa_j² = 1 forces J countable. Finite systems suffice for H^∞, because C·B_{H^∞} is closed in L²
  (large-spaces Lemma 3.2; re-proved in constructor_A Cor. 3.8).
- (A6) Σa_j² = 1 and Σa_j² ≤ 1 give equivalent questions. ψ_j ∈ L² instead of H² changes nothing (replace ψ_j by P_+ψ_j).
- (A7) β ≤ 1 automatically (‖ψ_j‖_* ≤ ‖ψ_j‖_2 ≤ 1 by (B_ℝ)).

---------------------------------------------------------------------------------------------------------------------

## §3. Known results (literature and source)

1. **L^p, 2 ≤ p ≤ ∞, is large in L²** for real Bessel systems with ‖ψ_j‖_q ≥ β: ‖F‖_p ≤ (3π/2)^{1−2/p}β^{−2} ≤ 5β^{−2}
   (src L325–333; proof with the smooth functional Φ'' = (1+x²)^{2/p−1}, src L375–442; reproduced in survey L1800–1880).
   Sharpness in the real setting: ‖F‖_p ≥ π^{−1}β^{−2} for T = {1,2} (src L336–370). Part 3 redoes L^∞ with Bang's functional
   and the explicit projection onto sB_{L^∞} (truncation), ‖F‖_∞ ≤ 16β^{−3} (src L575–620); C(T) is large (src L621–709).
2. **What fails for H^∞** (catalogue assessment, E1 block): there is no explicit metric projection of H² onto sB_{H^∞}
   (for L^∞ it is truncation); P_+ of a bounded solution is only in BMOA; the de Leeuw–Kahane–Katznelson "minor corrections" need
   orthogonality and that the ψ_j almost belong to X (src L205–248). The source records no partial result for H^∞.
3. **Complex L^∞ is large** under ‖ψ_j‖_1 ≥ β (realification T×{1,2} of item 1; constructor_A Prop. 1.3 [proved]), with
   ‖G‖_∞ ≤ 3πβ^{−2}. Consequently F = P_+G solves the H^∞ coefficient problem with F ∈ BMOA, ‖F‖_p ≤ (p/2)·3πβ^{−2}
   (Riesz projection, Hollenbeck–Verbitsky constant) — this is the "weak conclusion" level known in substance.
4. **Plank-type theorems.** K. Ball's plank theorem for Banach spaces (ℓ¹-sequences, any X; src L902–913, Ball 1991); Ball's
   complex plank theorem in complex Hilbert space (Bull. LMS 33 (2001) 433–442; survey L1030–1033). Corollary of Nazarov via
   Grothendieck (Ball, Handbook of the Geometry of Banach Spaces vol. 1, 2001; survey L1883–1895): if ‖Σc_iψ_i‖_1 ≤ M‖c‖_2 and
   ‖ψ_i‖_1 = 1, every ℓ² sequence is dominated by coefficients of a bounded function (real L^∞ statement, not H^∞).
5. **Analytic coefficient problem for the standard system** z^n: every ℓ² sequence is dominated by |f̂(n)| for some f in the
   disc algebra (S. V. Kislyakov, early 1980s; cited from memory, exact reference not re-checked — not used in any proof here).
6. **Background (not used in proofs):** L¹/H¹_0 has cotype 2 (J. Bourgain, Acta Math. 152 (1984); cited from memory).
7. **Literature status:** STILL OPEN as of the openness check 2026-12-06 (E1 block; the survey's §5.3 discusses Nazarov without
   progress on H^∞).

---------------------------------------------------------------------------------------------------------------------

## §4. Case split

- **(C1) Special Bessel systems.** (a) normalized reproducing kernels k_λ/‖k_λ‖ (Carleson-type systems); (b) bounded systems,
  ‖ψ_j‖_∞ ≤ M (e.g. bounded orthonormal systems in H²), where (N_β) holds with β ≥ ‖ψ_j‖²_2/M; (c) the standard system z^j;
  (d) ψ_j uniformly in a smaller space (H¹ ∩ L^q, q > 1), where ‖ψ‖_* is comparable to ‖ψ‖_1.
- **(C2) Weaker conclusions.** (a) F ∈ BMOA; (b) F ∈ H^p for all p < ∞ (with ‖F‖_p ≤ C p β^{−2}); (c) |⟨F,ψ_j⟩| ≥ c·a_j for j
  in a set carrying most of Σa_j²; (d) F ∈ H^∞ with constants depending on an extra parameter (number n of functions,
  min a_j, an L²-bound on auxiliary objects).
- **(C3) General case, uniform constant** C(β) = c·β^{−κ}: the target.
- **(C4) Sharp exponent.** Real case: κ = 2 sharp. Complex/analytic case: the real lower-bound example does not transfer
  (constructor_A §4); the trivial lower bound is C(β) ≥ 1/β.
- **(C5) Continuity.** Is the disc algebra A large? Finite systems follow from H^∞ by dilation. Infinite systems are the
  Q4-type issue of `targets/large-spaces/`, since B_A is not closed in L². A direct argument is in constructor_A Theorem 4.4
  (unaudited).

---------------------------------------------------------------------------------------------------------------------

## §5. Forbidden / false routes

- **(F1)** Projecting an L^∞ solution: P_+G ∈ BMOA only (P_+ is unbounded on L^∞); this cannot give H^∞ without new input.
- **(F2)** Localizing to a large set E ⊂ 𝕋 (L²-"support" tricks): for m(𝕋∖E) > 0, \overline{H²_0}|_E is dense in L²(E), so any
  statement about L²(E)-norms of g + (anti-analytic) is void. Lower bounds must be tested against **bounded analytic** functions.
- **(F3)** de Leeuw–Kahane–Katznelson minor corrections: fail for non-orthogonal Bessel systems (src L240–248).
- **(F4)** Hard truncation, i.e. Bang's functional for the ball sB_{H^∞} (Part 3 scheme): the metric projection has only a KKT
  description (f − P_Bf = P_+(rG/s), r ≥ 0 a multiplier on {|G| = s}); the natural separation estimate loses a factor √log
  (constructor_A §5, heuristic). Not a route to a uniform C(β).
- **(F5)** "Analytic truncation" f ↦ f·O_f (O_f outer, |O_f| = min(1, s/|f|)) used as a substitute projection inside Bang's
  functional (the catalogue's suggested angle): it is neither the metric projection nor a gradient map (its derivative is not
  self-adjoint), so the Bang Property (src L524–528) is lost. The outer function is useful only inside a **test function**
  (constructor_A Lemma 3.5).
- **(F6)** Small-dimensional numerics: evidence only.
- **(F7)** Passing from finite to infinite systems is free for H^∞ (L²-closed ball) but **not** for A: a weak limit of
  disc-algebra solutions need not be continuous. A needs a direct argument (constructor_A Theorem 4.4).

---------------------------------------------------------------------------------------------------------------------

## §6. Claim ledger (updated 2026-12-08 01:40 UTC, end of the constructor_A pass; nothing here is audited yet)

Constants: c₁ = π/4 − ½log 2, c₂ = 1/(2c₁), K₀ = 4(1 + 32√2c₂²/e) ≈ 90.46, (π/2)K₀ ≈ 142.1.

| # | Claim | Tag | Pointer |
|---|---|---|---|
| L1 | Dual-norm facts (A3): ‖ψ‖_* = dist_{L¹}(\barψ,H¹_0), attained norming function, same sup over A, ‖ψ‖_* ≤ ‖ψ‖_1 | [proved] (standard) | constructor_A Lemma 1.1 |
| L2 | Reductions: ψ_j ∈ L² → P_+ψ_j; finite systems suffice for H^∞ (L²-closed ball) | [proved] | constructor_A Lemma 1.2, Cor. 3.8 |
| L3 | Complex L^∞ large with ‖G‖_∞ ≤ 3πβ^{−2} under ‖ψ_j‖_1 ≥ β; weak conclusions F = P_+G ∈ BMOA, ‖F‖_p ≤ (3π/2)pβ^{−2} | [proved] (from Nazarov's theorem + Riesz projection; known in substance) | constructor_A Prop. 1.3 |
| L4 | Properties of φ(z) = Φ₀(\|z\|), Φ₀' = arctan; Bregman bound D_φ ≥ \|z'−z\|²/(2(1+\|z\|²+\|z'\|²)) | [proved] | constructor_A Lemmas 2.1–2.2 |
| L5 | Regularized inf-projection Φ_λ(f) = min_{k∈K}[I(f+k)+(λ/2)‖k‖²]: gradient F_λ = P_+∇φ(g) ∈ H², exact splitting identity | [proved] — UNAUDITED; [numerical] identity error ≤ 1e−11 | constructor_A Lemmas 3.2–3.3, §6.1 |
| L6 | **MAIN (finite systems):** under (B_ℝ)+(N_β) there is F ∈ H^∞, ‖F‖_∞ ≤ (π/2)K₀β^{−4} < 143β^{−4}, \|⟨F,ψ_j⟩\| ≥ a_j | [proved] — UNAUDITED (needs hostile audit + blind reconstruction) | constructor_A Thm. 3.1 |
| L7 | **MAIN (countable systems):** H^∞(𝔻) is large in H²(𝔻) w.r.t. every such system, uniform C(β) < 143β^{−4}; this would answer N140 affirmatively | [proved] — UNAUDITED | constructor_A Cor. 3.8 |
| L8 | Special classes: normalized kernels (C = 1/β, trivial); bounded systems (C ≤ 143M⁴b^{−8}); z^j (C ≤ 143) | [proved] | constructor_A §4.1 |
| L9 | Lower bound C(β) ≥ 1/β; the real extremal example (src L336–370) does not transfer (F = 1+iz works) | [proved] | constructor_A §4.2 |
| L10 | Exponent 2: C(β) ≤ (π/2)(1+S)β^{−2} if the optimizers satisfy ‖g‖²+‖g'_j‖² ≤ S (Hyp. 4.3) | [conditional on Hyp. 4.3]; [numerical] weak evidence for Hyp. 4.3 | constructor_A §4.3, §6.3 |
| L11 | **Disc algebra A is large in H²** (countable systems) with any uniform C > (π/2)K₀β^{−4}: Nazarov's multi-scale trick (src L638–709) with dilations D_r | [proved] — UNAUDITED | constructor_A Thm. 4.4 |
| L11b | Non-uniform version: ‖F‖_∞ ≤ π/2, \|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*⁴/K₀ for any (B_ℝ) system | [proved] — UNAUDITED | constructor_A Cor. 3.10 |
| L12 | Hard truncation (Bang functional of sB_{H^∞}) | [failed] as a route to uniform C(β) (only √log-type bounds, not written rigorously) | constructor_A §5; F4 |
| L13 | Catalogue angle "analytic truncation inside Bang's functional" | [failed] as stated (not a gradient / projection); the outer function works only inside test functions | constructor_A §5; F5 |
| L14 | Numerics: analyticity of F, \|F\| < π/2, observed constants ≥ 190× the proved ones; weighted lemma stress test | [numerical] | constructor_A §6 |

Main remaining gaps:
- (i) audit of L5–L7, L11 and L11b;
- (ii) the sharp exponent: 1 ≤ κ ≤ 4 is known, and κ = 2 would follow from Hyp. 4.3;
- (iii) U(𝕋) (N139), which this mechanism does not reach.

If L7 survives the audit, the "Our progress" line of `problems/N140-*/problem.tex` would change; that is the coordinator's
decision (not edited here).

### §6 addendum — constructor_B pass (2026-12-08 10:30 UTC; nothing here is audited yet)

Paper numbering as in `paper/hinf-large/main.tex`. Here σ_α, m_α are explicit integrals (constructor_B §1, §4); for α = ¾,
m = 2.622058 and σ = 13.337543 (two independent computations, `code_B/constants_B.py` and `code_B/constants_check_B.py`).

| # | Claim | Tag | Pointer |
|---|---|---|---|
| B1 | A priori estimate for partial minimizers (Euler–Lagrange equation tested against F_λ(O−1)): weak-L² tails X_R(\|g\|) ≤ 2M_φ²‖f‖²/(φ'(R)²R) + 8√λ‖f‖²/φ'(R) | [proved] — UNAUDITED | constructor_B §3, Lemma B.1 |
| B2 | Moment bound for Φ_{α,s} (φ'' = (1+r²/s²)^{−α}, ½<α<1): ∫Ψ_α(min(\|g\|/s,Y')) ≤ s^{−2}(σ_α + o_λ(1)) | [proved] — UNAUDITED | constructor_B §4, Cor. B.2 |
| B3 | **C_*(β) ≤ 27.09β^{−2}** (α = ¾, s = √(2σ)); ≤ 24.19β^{−2} (α = 0.8407); real-part form; answers Problem 9.1 ("is C_*(β) ≤ Cβ^{−2}?") affirmatively if it survives audit; supersedes L10 (no Hyp. 4.3 needed) | [proved] — UNAUDITED; constants [numerical, two independent quadratures] | constructor_B §5, Thm. B.3, Lemma B.4 |
| B4 | Non-uniform version: ‖F‖ ≤ 13.55, \|Re⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖_*²/2 for every (B_ℝ) system | [proved] — UNAUDITED | constructor_B §6, Cor. B.4 |
| B5 | Disc algebra: any C > 27.09β^{−2} (paper Thm. 5.1 proof with Lemma B.4 per scale) | [proved] — UNAUDITED | constructor_B §6, Cor. B.5 |
| B6 | Paper's functional + Lemma B.1: C_*(β) ≤ (222 + 202 log(16/β))β^{−2} | [proved] — UNAUDITED; superseded by B3 | constructor_B Remark B.6 |
| B7 | Rescaling alone gives order β^{−5/2} | [sketch]; superseded | constructor_B Remark B.7 |
| B8 | The extremal weight of the paper's Remark 9.2 violates Lemma B.1 for ℓ ≤ 0.0105, so it cannot come from minimizers | [proved] | constructor_B Remark B.8 |
| B9 | Hyp. 4.3 / Remark 9.3 (uniform L² bound on minimizers) | [open]; no longer needed | constructor_B Remark B.9 |
| B10 | **Real-part form is exactly of order β^{−2}:** C_*^{Re}(β) ≥ 1/(√2 sin(π/(2n))) ≥ 0.675β^{−2} − 0.451, n = ⌊3/(2β²)⌋, for every F ∈ H^∞ (Nazarov's 2-dim system; the paper's Prop. 1.7(b) computation without its restriction on F). Hence no real-sign argument can beat β^{−2}; B3 is optimal for what it proves | [proved] (elementary) | constructor_B §7, Prop. B.10 |
| B11 | Modulus form: still 1.144β^{−1} ≤ C_*(β) ≤ 27.09β^{−2}. Local certificates (one-coordinate sign or phase comparisons + test-function bounds) give at most \|⟨F,ψ_j⟩\| ≥ a_j‖ψ_j‖₂², which is ≍ a_jβ² on Nazarov's system [proved]. Improving κ < 2 needs a non-local estimate, e.g. (ME_γ): \|⟨F,ψ_j⟩\| ≥ c a_j‖ψ_j‖_*^γ‖F‖_∞ for complex-phase maximizers | [open] | constructor_B §7 |
| B12 | Numerics: Lemma B.1 (11 inputs × 3 functionals, ratio ≤ 0.163); full pipeline (5 families, all sign patterns; every inequality of the chain holds, final ratio ≥ 1.97 against a prediction ≥ 1); B.10 check | [numerical] | constructor_B §8 |

Main remaining gaps after constructor_B:
- (i) audit of B1–B5, ranked in constructor_B §9.6;
- (ii) the exponent for the modulus form, 1 ≤ κ ≤ 2 (κ_Re = 2 by B3 + B10). It needs either a non-local coefficient estimate
  for complex-phase solutions (κ < 2), or a lower-bound system outside fixed polynomial spaces that defeats phase
  rotation (κ > 1).
