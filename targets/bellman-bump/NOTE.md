# NOTE — target `bellman-bump` (problem N022, catalogue id P087-Q3)

Status line: Step 1 note written by the note-writer (constructor A). Claims below are tagged; nothing is audited yet.

## 1. Source (verbatim, exact location)

F. Nazarov, A. Reznikov, A. Volberg, *Bellman approach to the one-sided bumping for weighted estimates of
Calderón–Zygmund operators*, arXiv:1306.2653 (v4), §9 "Why function ε was so needed?", pp. 14–15 of the arXiv PDF
(TeX: `data/src/P087/main.tex`, lines 1049–1079; display `hypoB` = (27)).

> Integrability condition (9) on function ε was used in constructing B_2 in a very essential way. A natural question
> arises, why not to get rid of ε? Suppose we can build function B in the domain Ω̂ such that
> Ω̂ = {(u,v,L,A): 0 ⩽ A ⩽ 1; u,v,L ⩾ 0; uv ⩽ δ; L ⩽ P·√(uv)}.
> (27)  0 ⩽ B ⩽ u;  (B)'_A ⩾ 0;  (B)'_A ⩾ c·u·L, when P√(uv) ≥ L ⩾ uv;  uv(B)'_L ⩾ −δ_1 uL, for sufficiently small
> δ_1 in the whole of Ω̂;  −d²B ⩾ 0.
> Looking at the proof of Theorem 6.1 we immediately see that this B can replace our B_2 in this proof and, thus, give
> us (8) without any extra conditions on Φ or corresponding Ψ apart a necessary condition of integrability
> ∫^∞ dt/Φ(t) < ∞. Hence, the existence of such a function would prove (as we have explained before) the one-sided bump
> conjecture in full generality.
> **Remark 5.** However, we are inconclusive whether B as in (27) exists. We "almost" prove below that it does not exist.

Context used (same file): Theorem 6.1 (`mainineq`, lines 701–736) and its proof (lines 841–934); B_2 (§7, lines
936–1037); Lemma 6.4 (the bound L_I ⩽ P√(u_I v_I), lines 788–831, including the remark that dyadic segments leave the
domain {uv ⩽ 1} but stay in {uv ⩽ 2}); Theorem 9.1, Lemma 9.2, Remark 6, Lemma 9.3 (lines 1081–1280, PDF pp. 15–17).

## 2. Variables, dynamics, and the precise statement

Dyadic variables (paper §6): for a dyadic I, u_I = ⟨u⟩_I, v_I = ⟨v⟩_I, A_I = |I|^{-1} Σ_{J⊆I} a_J |J|,
L_I = |I|^{-1} Σ_{J⊆I} a_J u_J v_J |J|. Hence, with I_± the children and m = a_I,
x_I = ½(x_{I+} + x_{I−}) + m·e(x_I), where x = (u,v,L,A) and e(x) = (0,0,uv,1).
Constraints: A_J ⩽ 1 (Carleson), u_J v_J ⩽ δ (joint A_2 after rescaling), L_J ⩽ P√(u_J v_J) (Lemma 6.4).
How B is used (proof of Thm 6.1): B(x) − ½(B(x_+)+B(x_−)) ⩾ m·(B'_A + uv B'_L)(x) by concavity ("Taylor"); then
(c)+(d) give ⩾ (c−δ_1) m uL when L ⩾ uv, and (b)+(d) give ⩾ −δ_1 m uL when L < uv (paid by B_1 via the bump).
So the application needs **δ_1 < c** (and δ_1 below the B_1 constant); this is how "sufficiently small δ_1" is read.

Ambiguities and the interpretation fixed here.
* "−d²B ⩾ 0": Hessian negative semidefinite at every point of Ω̂. Ω̂ is **not convex** (the constraint uv ⩽ δ is not
  convex; the constraint L ⩽ P√(uv) IS convex since √(uv) is concave). So this means *local* concavity only.
* "smooth or at least locally concave": we use the weakest version (W) below; (smooth (27)) ⟹ (W), so nonexistence
  for (W) implies nonexistence for every reading.
* "(B)'_A ⩾ cuL when P√(uv) ⩾ L ⩾ uv": the region is closed (contains L = uv).
* (d) is required on the whole Ω̂ (including L < uv); B is defined on all of Ω̂ (unlike Theorem 9.1, see §3).

**(W) weak form of (27)** for constants δ>0, P>0, c>0, δ_1 ⩾ 0: B: Ω̂ → ℝ with
 (a) 0 ⩽ B ⩽ u;
 (b) A ↦ B(u,v,L,A) nondecreasing;
 (c) for uv ⩽ L ⩽ P√(uv): A ↦ B(u,v,L,A) − cuLA nondecreasing on [0,1];
 (d) for u,v > 0: L ↦ B(u,v,L,A) + δ_1 L²/(2v) nondecreasing on [0, P√(uv)]  (⟺ uvB'_L ⩾ −δ_1uL for smooth B);
 (e) B is concave on every line segment contained in Ω̂.

**Question Q (literal, P087-Q3).** For which (δ, P, c, δ_1) does a function with (W) exist? In particular, for small
δ_1 (δ_1 < c), does one exist for some δ, P, c?

Related stronger nonexistence questions (all imply nonexistence for Q):
* Q-nod: (W) without (d) (and with or without (b)).
* Q-9.1: the authors' Theorem 9.1 without their extra hypothesis (31): B on Ω = {0⩽A⩽1; uv ⩽ 1; uv ⩽ L ⩽ P√(uv)}
  with 0 ⩽ B ⩽ u, B'_A ⩾ cuL, −d²B ⩾ 0 (no (b), no (d), B NOT defined for L < uv).
* Q-φ (the ε-version, §7 / §9 title): replace the threshold L ⩾ uv by L ⩾ φ(uv), φ(x) = x/ε(1/x). B_2 exists when
  ∫^∞ ε(t)dt/t < ∞ (paper §7). Is this integrability necessary for such a B?

## 3. Known results (verified in the source)
* Conditional nonexistence (Thm 9.1): no smooth B on Ω with (28) 0⩽B⩽u, (29) B'_A ⩾ cuL, (30) −d²B ⩾ 0 **and**
  (31) B_0 = sup_{uv⩽L⩽P√(uv)} B concave on Ω_0 = {0⩽A⩽1; uv⩽1}. Proof: Lemma 9.2 (B_0 has (B_0)'_A ⩾ cu²v) +
  Lemma 9.3 (no concave B_0 on Ω_0 with 0⩽B_0⩽u, (B_0)'_A ⩾ cu²v; dyadic stopping-time example with ∫M^d u = ∞).
  Remark 6: non-convexity of Ω is "the only obstacle". Note: Thm 9.1 never uses (b) or (d).
* Existence with ε (§7): B_2 = Cu − (L²/v)∫_{(A+1)/L}^∞ φ^{-1}(1/x)dx, φ(x) = x/ε(1/x), works for threshold
  L ⩾ φ(uv) if ∫^∞ ε(t)dt/t < ∞. For ε ≡ 1 (threshold L ⩾ uv, i.e. (27)) the integral diverges logarithmically.
* Lemma 6.4: A_J ⩽ 1 and u_Jv_J ⩽ 1 ∀J ⟹ L_J ⩽ P√(u_Jv_J) (with u_Jv_J ⩽ δ: L_J ⩽ P√δ·√(u_Jv_J)).
* Status of the conjecture itself: P087-Q1 is claimed by an unrefereed 2026 preprint (arXiv:2610.35949) by a
  non-Bellman method; this does not decide Q (openness file A1_bellman.md, block P087-Q3). No later work treats (27).

## 4. Case split
1. Q with δ_1 < c (the regime the application needs). Planned: nonexistence by running the Bellman induction on B
   directly along an explicit dyadic configuration whose charged points sit on L = uv. Looks tractable.
2. Q with large δ_1 (δ_1 ⩾ c or ⩾ 2c): (d) then no longer forces B'_A + uvB'_L > 0; separate argument needed.
3. Q-nod and Q-9.1: the authors' real "almost" statement; needs either control of B'_L from concavity alone or a
   way around the missing region L < uv.
4. Q-φ: necessity of ∫^∞ ε(t)dt/t < ∞ for B_2-type functions.

## 5. Forbidden / false routes
* Lemma 9.2's last step: sup_L of a locally concave function on the non-convex Ω need not be concave; (31) is a real
  extra hypothesis. Do not claim B_0 concave without proof.
* The "Taylor formula" steps in Lemmas 6.4, 9.3 and in Thm 6.1 need the dyadic segments [x_−, x_+] inside the domain;
  they can leave {uv ⩽ δ} (example: (1,1) → (2,½) passes through uv = 9/8). They do stay in {uv ⩽ 2δ}
  (product along [x_−,x_+] ⩽ 2u_Iv_I). Any induction must keep u_Jv_J ⩽ δ/2.
* Averaging B over the non-compact scaling group (u,v) ↦ (u/λ, λv) is not available; use the infimum (inf of
  locally concave functions is locally concave and preserves (a)–(d) in integrated form).
* Lemma 9.3's construction is sloppy (u_Iv_I ∈ [1,2] at the bottom, the claim c ∈ (1,9), the limit n → ∞); it is
  fixable but should not be quoted verbatim.

## 6. Claims ledger
| id | claim | tag |
|---|---|---|
| C1 | For all δ>0, P>0, c>0 and 0 ⩽ δ_1 < 2c there is no B with (W) (so none with (27)) | [to prove] (constructor_A.md) |
| C2 | Scaling reduction: WLOG B = u·F(uv, L, A) | [to prove] |
| C3 | Within the ansatz B = Cu − h(L,A)/v no B exists, for any δ_1 | [to prove] |
| C4 | Q with δ_1 ⩾ 2c | [open] |
| C5 | Q-nod / Q-9.1 (authors' version without (31)) | [open] |
| C6 | Q-φ: necessity of ∫^∞ ε(t)dt/t < ∞ | [open] |
