# Paper audit 2 (version 2): `paper/sphere-skeletons/main.tex` (problem N069)

**Status: FINAL. Verdict: PASS WITH FIXES.** One required fix, which is mathematical and minor: the proof of Proposition 8.1 omits the case where the antipode of x is a point of A. The statement is true, and two sentences repair the proof. No scope, citation or presentation fix is required. Everything else in §8 is complete and checkable from the paper and the cited sources. The changes outside §8 are consistency updates. The scope and credits agree with the verified record, and the build and hygiene checks pass.

- Auditor: paper auditor 2, version 2. I worked independently and did not open `AUDIT_paper_1_v2.md`. I read §8 first, from the paper alone, and compared it with `targets/sphere-skeletons/` only afterwards.
- Audited files:
  - `main.tex`, md5 `b4731d9b65e4a6b82fa95e8f0de60fef`;
  - `main.pdf`, md5 `2e18083d472d602b970d77b0c07ca3f4`.
- Both md5 values match `STATUS.md`. The PDF has 33 pages. Version 1 (FINAL) is commit `ceb7129`.
- My scripts are in `code_audit2_v2/`: `check_sec8.py` and `check_sec8_extra.py`. They are single-threaded, under 1 MB in total, and evidence only.
- Third-party sources were downloaded to `/tmp/audit2v2_lit/` only.

## 1. Required fixes

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | Proof of Proposition 8.1 (line 735), first paragraph | The proof begins "So we may assume that $\infty\notin A$ and that $x=-e_3$". After a rotation taking x to −e₃, the point −x goes to ∞. So when −x ∈ A, both assumptions cannot hold at once. In §8.1 the formula h_A = z − Np/p′ was only established in charts with ∞ ∉ A; for ∞ ∈ A, h_A is defined through (8.1). The case is needed: Proposition 8.1 is stated for every x ∉ A, and §8 uses it at points whose antipode is in Z. For example, formula (8.6) and Lemmas 8.8 and 8.9 use it at ξ = −1 and ξ = e^{±iπ/3}. The rest of the computation is valid with p as in (eq:pR), and (eq:dU) holds in every chart. | Replace `So we may assume that $\infty\notin A$ and that $x=-e_3$, which is the point $z=0$ of the chart.` by `So we may assume that $x=-e_3$, which is the point $z=0$ of the chart; a point of $A$ may lie at $\infty$, and $p$ is as in~\eqref{eq:pR}.` |
| M1 (cont.) | §8.1, line 722, after `defined by~\eqref{eq:covariance} also when a point of $A$ is at $\infty$.` | The proof needs the formula for h_A in a chart with ∞ ∈ A. The paragraph after Proposition 8.1 also uses h_A = −1/R in an arbitrary chart. | Insert: `If $\infty\in A$ and $z\in\C\setminus A$, then, by~\eqref{eq:covariance} applied with a M\"obius map $T$ such that $\infty\notin T(A)$, the point $T_0(h_A(z))$ is again the centre of mass of $T_0(a_1),\dots,T_0(a_N)$ for $T_0(u)=1/(z-u)$; as $T_0(\infty)=0$, this gives $h_A(z)=z-Np(z)/p'(z)=-1/R(z)$ with $p$ and $R$ as in~\eqref{eq:pR}, now with $\deg p=N-1$. So this formula holds in every chart.` |

Why M1 is correct:
- For T₀(u) = 1/(z − u), the centroid of T₀(A) is (1/N)Σ_{a_i≠∞} 1/(z − a_i) = p′(z)/(Np(z)).
- Setting 1/(z − h_A(z)) equal to this centroid gives h_A(z) = z − Np/p′ = −1/R.
- This also agrees with Prasolov's definition of the centre of mass with respect to z₀ through w(z) = a/(z − z₀) + b [Pra04, §1.1.3], under which a point at ∞ contributes 0.
- Numerically (`check_sec8.py`), with a point of A at ∞, the maximal deviation from h_A computed through a rotated chart is 1.2·10⁻¹⁴. Formula (8.2) at x = −a₁ holds to 1.5·10⁻¹⁴.

### Scope

None. The scope agrees with the coordinator's verdict on the second pass (Section 8 below).

### Citation

None required. The three new references are correct in bibliographic data and in content (Section 9 below).

### Presentation

None required.

### Optional (not required)

- O1 (citation). The v1 bibliography has no DOIs, and v1 was passed without them, so adding DOIs is optional. If DOIs are added, those of the new entries are:
  - [Boc04] doi:10.2307/20021983;
  - [Mar66] doi:10.1090/surv/003;
  - [Pra04] doi:10.1007/978-3-642-03980-5.

  The arXiv identifiers already given (CGS18, HPZ21, NSV07, Sun15) are correct.
- O2 (mathematics). In Theorem 8.14(iii), the hostile audit's alternative for the saddle subcase, the index sum −3 ≠ −1, would remove the dependence on Remark 5.6(a) and hence on [LSL15]. The argument as written is valid.

## 2. Section 8 read first, as a referee (from the paper alone)

Every argument in §8 can be checked from the paper, its earlier sections and the cited sources. The only exception is the missing case M1. The order of presentation is sound: §8.1 covers every N, and §§8.2–8.6 treat N = 3 with one fixed chamber Ch. The orientation is consistent throughout: C₀ is crossed from outside to inside, and T₀ lies in the unit disc. Each result's dependencies are earlier in the paper.

I checked each item line by line:
- **Prop 8.1 (gradient formula).**
  - At x = −e₃, z = 0, the Euclidean gradient is conj(p′(0)/p(0)) = −N/conj(h₀). Then λ(0) = 2 and dW₀(v) = (2Re v, 2Im v, 0).
  - Hence X_A(x) = (N/2) h₀/|h₀|² as a horizontal vector.
  - For y = W(h₀): P_x(y) = 2h₀/(1 + |h₀|²) and 1 − x·y = 2|h₀|²/(1 + |h₀|²). Their ratio is h₀/|h₀|², as claimed.
  - The cot form follows from |P_x(y)| = sin d and 1 − x·y = 2 sin²(d/2).
  - Critical ⇔ P_x(y) = 0 ⇔ y = ±x, and y = x is excluded because h₀ ≠ 0.
  - Correct, apart from M1.
- **Remark after 8.1.** h_A^#(z₀) = |R′(z₀)| at a critical point, so ν < 1 means a maximum and ν > 1 a saddle, by Lemma 5.2. Correct. Fix M1 also covers the chart used here.
- **Lemma 8.2 (barrier).** n·P_x(y) = n·y − κ(x·y) ≥ κ(1 − x·y) > 0. Correct. It is not used later; the sentence before it says that for N = 3 the explicit Lemma 8.9 is used instead.
- **Lemma 8.3 (conjugacy).** By (8.1), h_A = μ_A ∘ h_Z ∘ μ_A⁻¹, and h_Z(w) = w − (w³ − 1)/w² = 1/w². Correct.
- **Prop 8.4.**
  - (a) Q(w) = X₀(1 + |w|²)(1 − c·w) follows from (8.3) by expansion, which I recomputed. This gives μ^# and the chordal identity.
  - (b) U_A ∘ μ_A − U_c is constant.
  - (c) The bijection Conf₃/SO(3) → B³ comes from the polar decomposition, and the submersion from the section c ↦ H_c^{1/2}(Z).
  - (8.5) ν_c = k(ξ)(1 − c·ξ)/(1 − c·h₀ξ).
  - All correct.
- **Remark 8.5, Lemma 8.6, Remark 8.7.** Lemma 8.6: the conjugate of a symmetry fixing c is an isometry. Remark 8.7: the walls are exactly the great-circle or isosceles configurations, and the vertical axis gives the equilateral ones. Both directions are correct by the written proofs. I checked the direction from walls to configurations numerically: 0 violations.
- **Lemma 8.8 (chords).**
  - Formula (8.6): X_c(ξ) = (3/2)(F_ξ(h₀ξ) − F_ξ(c)).
  - Critical ⇔ c lies on the open chord (ξ, h₀ξ); ν = kλ/(1 − λ) along it.
  - The fold point is c*(ξ) = (kξ + η)/(1 + k).
  - For w ∈ {0, ∞} the chord is the vertical axis, k = 0 and ν = 0, so there is a maximum along the whole axis and no fold.
  - Correct.
- **Lemma 8.9 (crossing) and (8.7).** The normal component on a mirror circle is −(3/2)(c·n)/(1 − c·ξ), so the flow crosses each circle strictly, away from c's side. The crossing directions on Ch are as listed in (8.7). Correct.
- **Lemma 8.10 (fold).** c*(w) ∈ Ch ⇔ w ∈ S₀^in, and Σ₀ = c*(S₀^in). Correct.
- **Lemma 8.11 (exclusion).** The convexity argument with half-spaces is correct.
- **Lemma 8.12 (counts).**
  - Poincaré–Hopf for −Y_c on the enlarged down-sets D′. Points of Z in the interior count as sinks of index 1, which is hostile Fix 5.
  - I re-solved the eleven equations: n(S₀^out) = 1, n(S₂^in) = n(S₅^in) = −1, and 0 for the others.
  - Correct.
- **Lemma 8.13 (ridge).**
  - Take coordinates with ∂_u²U(0) = −κ. The zero set of ∂_uU is a C¹ graph u = g(v).
  - At a local maximum, φ(v) = ∂_vU(g(v), v) changes sign from + to −.
  - Two linear homotopies without zeros on ∂Q, and the shear (u, v) ↦ (u + g(v), v), reduce the local degree to that of (−u, −v), which is 1.
  - Correct.
- **Theorem 8.14.**
  - (i) The region counts are locally constant on the convex chamber.
  - (ii) The reference values come from the dipole on the axis.
  - (iii) The case c ∈ Σ₀: S₀^in contains exactly one, degenerate, point, by Remark 5.6(a) after moving c along the chord past the fold. Its index is 0 by 8.12, so it is not a maximum by 8.13, and M = 1. This is hostile Fix 2.
  - (iv) Ω is open; it is connected because it is the image of the open set D₂, whose fibres are intervals; Ω ∩ Σ₀ = ∅; nondegeneracy holds.
  - Correct.
- **Lemma 8.15 (forward invariance of down-sets).** At points of ∂D ∖ Z the field points strictly into D, which gives both statements. Correct.
- **Tube Lemma 8.16.**
  - The hypotheses are in B2's corrected form: R is forward-invariant and closed, its only critical point is a saddle in its interior, and S² ∖ R is connected.
  - By Lemma 2.4(b), each descending separatrix reaches a point of R ∩ A.
  - If both reached the same point a, the Jordan curve J = δ(s) ∪ {a} would lie in R, and the component of S² ∖ J not meeting S² ∖ R would lie in R ∖ J.
  - That component contains an ascending separatrix of s, by Lemma 2.4(c) and (P1). Its α-limit would be a second critical point in R.
  - Correct.
- **Cor 8.17.**
  - (a) The endpoints are δ(s₂) = {ω, ω²} and δ(s₅) = {1, ω²}, with the arcs in R₂ and R₅.
  - (b) M = 1 ⇒ Morse–Smale, path ω ω² 1, figure-eight.
  - (c) Every saddle connection is a descending separatrix of s′ that goes into s₂ or s₅.
  - Correct for every c ∈ Ch ∖ Σ₀, which is what Theorem 8.21 needs on Ω.
- **Lemma 8.18.**
  - (a) T₀ is forward-invariant and contains only m′ and s′.
  - (b) The type table comes from Theorem 1.4(d) and the proof of Theorem 1.8(c). Maps (5) and (6) are told apart through the basin of ω².
  - (c) The dumbbell is excluded via the Jordan curve J, which bounds a region free of Z.
  - Correct.
- **Theorem 8.19.** It follows from Cor 8.17(b) and Lemma 8.18(b),(c), after moving any Morse–Smale configuration into Ch. Configurations on the walls are handled by openness of the Morse–Smale property (Prop 1.6). Correct.
- **Lemma 8.20 (passage).** The [CFL03] analytic stable and unstable curves are used as in Corollary 3.2: time-one maps, with an analytic change of coordinates. In the linearising square, the exit estimate and the transversal arcs Σ_j(c) with points v_j(c) are correct.
- **Theorem 8.21.**
  - Step 1: arrival at a point of Z is an open condition.
  - Step 2: E is locally the union of at most two zero sets {Δ_k = 0}. Each Δ_k is real-analytic, and is tied to the labelled ascending separatrix σ_{j(k)}, which is hostile Fix 3.
  - Step 3: int E is open and closed in Ω, by the identity theorem.
  - Step 4: the anchor is the dipole, so int E = ∅. Hence E is null, and it is closed in Ω.
  - Lindelöf's theorem and the submersion c then show that the set of configurations that are not Morse–Smale is null.
  - Double connections a → x → b cannot occur, because Cor 8.17(a) holds at every c ∈ Ω. B2's gap at Σ₀ does not arise, because Ω ∩ Σ₀ = ∅.
  - Correct.
- **Prop 8.22.**
  - (B) ⇒ E = ∅ ⇒ (B′).
  - (B′) ⇒ (B): the endpoint pair is locally constant on the connected set Ω, with the anchor at the dipole's saddle on the ray at 60°.
  - (B) ⇒ Conjecture 10.1, by Lemma 8.18(b).
  - Conjecture 10.1 ⇔ (B) on Ω ∖ E: every c ∈ Ω ∖ E has a Morse–Smale neighbourhood, and Morse–Smale points of the type have positive measure.
  - The paper says it does not know whether Conjecture 10.1 implies (B). Correct.
- **Prop 8.23.**
  - The preliminary paragraph: closure points of Ω with nondegenerate critical points, and endpoints transferred from nearby parameters.
  - (a) The three saddles lie on C₀. Strict concavity of U_A along the great circle gives the half-arcs, so the point is Morse–Smale of type theta.
  - (b) The alternation argument on R̂ ∖ {1}.
  - (c) The order m′, s′, m₀ on the ray at 60°, with s′ a local minimum of U_c|_L. So the type is theta or map (5).
  - The closing paragraph, on where a non-theta open set could approach ∂Ω, is a correct case list.
  - Correct.
- **Theorem 1.10(c).** It is (B′) ⇒ Conjecture 10.1, rephrased through Remark 8.7. Configurations with three distinct mutual distances that do not lie on a great circle correspond exactly to parameters in the open chamber, up to 𝒟. Correct.

Remarks that need no fix:
- Several lemmas stated for U_A are applied to U_c, some of them "as in": Lemmas 2.2–2.4, Lemma 4.2, Lemma 4.4(c), and the proof of Lemma 6.1(c) in Proposition 8.23.
- This is legitimate. U_c = U_A ∘ μ_A − const, and the conformal map μ_A carries gradient curves of the round metric to gradient curves, up to a positive time change. It preserves critical points, their types and the points of Z ↔ A.

## 3. Independent re-derivations requested

All were done before I read the verified-scope files:
- the gradient formula, with h(z) = z − Np/p′;
- the conjugacy h = φ ∘ h₀ ∘ φ⁻¹ with h₀ = 1/w²;
- critical points ⇔ geodesics (chords) in the Klein model of H³, including the fold point and its absence for w ∈ {0, ∞};
- the barrier lemma;
- Theorem 8.14 (Ω open and connected);
- the Tube Lemma;
- Theorem 8.19 (the dumbbell never occurs, and one maximum gives the figure-eight);
- Theorem 8.21 (Conjecture P for N = 3);
- Proposition 8.22 (B ⇔ B′ ⇒ C, and C ⇔ B on Ω ∖ E; never B ⇔ C);
- Proposition 8.23 (the walls).

The findings are those of Section 2. My own computation of the w-chart picture also agrees with the paper. The critical points of U_c are the fixed points of w ↦ conj(R_c(w)), with R_c(w) = (c̄_h − (1 + c₃)w²)/((1 − c₃) − c_h w²) and c_h = c₁ + ic₂. Since det Hess ∝ 1 − |R_c′|², a critical point is a maximum iff |R_c′| < 1, in agreement with (8.5).

## 4. Numerical spot checks (evidence only)

The scripts are `code_audit2_v2/check_sec8.py` and `check_sec8_extra.py`. They use NumPy in double precision, fixed seeds and one thread. Each passed on the first run.

| Item | Check | Result |
|---|---|---|
| 8.1 | (8.2) at random A, x (N = 3, 4, 5, 7; 300 each) / at x = −a₁ / h_A with a point at ∞ | max error 2.5·10⁻¹³ / 1.5·10⁻¹⁴ / 1.2·10⁻¹⁴ |
| 8.2 | barrier on random caps | 3880 qualifying boundary points, 0 violations |
| 8.3 | h_A = μ_A h₀ μ_A⁻¹ | 3.7·10⁻¹⁴ |
| 8.4 | chordal identity (a); spread of U_A∘μ_A − U_c (b) | 1.0·10⁻¹⁴; 4.7·10⁻¹⁴ |
| 8.7 | parameters on Π_C, Π₀, Π₆₀, Π₁₂₀ give great-circle, resp. isosceles configurations (with the predicted equal pair) | 0 violations |
| 8.8 | formula (8.6) for X_c | 2.1·10⁻¹⁴ |
| 8.9 | normal component and crossing side on the four mirror circles | 0 violations |
| 8.10 | fold point c*(w) critical with ν = 1; c* ∈ Ch ⇔ w ∈ S₀^in | 20000 samples, 0 violations; 200/200 fold points not local maxima |
| 8.14 | 3000 random c in Ch: regions and types of all critical points | 0 violations; 2886 with {m₀ ∈ S₀^out, s₂ ∈ S₂^in, s₅ ∈ S₅^in}, 114 with in addition {m′, s′} ⊂ S₀^in |
| 8.14(ii) | dipole on the axis | 2.3·10⁻¹⁶ |
| 8.17, 8.24 | separatrix endpoints at 25 parameters in Ω (RK4 with normalised field) | s₂ → {ω, ω²}, s₅ → {1, ω²}, s′ → {1, ω} (theta) in all 25 |
| 8.23(a) | Π_C, 450 parameters | the three saddles on C₀ |
| 8.23(c) | Π₆₀, 274 parameters with five critical points | order m′, s′, m₀ on the ray in all |

## 5. `STATUS.md` "beyond" items (v2, items 1–16)

Each item is fully proved in the paper or clearly labelled:
1. Ridge Lemma 8.13 is proved. It is used correctly in Theorem 8.14(iii).
2. The new proof of Proposition 8.1 is proved after fix M1.
3. Lemma 8.3 follows from (8.1) alone. Proved.
4. Proposition 8.4 (M*M and Q, chordal identity, U_c, polar decomposition, submersion, (8.5)) is proved.
5. Formula (8.6) and the proofs of Lemmas 8.8 and 8.9 derived from it are proved, including the absence of a fold for w ∈ {0, ∞}.
6. The proof of the barrier Lemma 8.2 is proved.
7. Lemma 8.6 and Remark 8.7, in both directions, are proved.
8. Lemma 8.11 is proved by convexity.
9. Lemma 8.12, as written with D′ and interior zeros, is proved.
10. Theorem 8.14(i)–(iv) is proved.
11. Lemma 8.18(b), including the distinction between maps (5) and (6), is proved.
12. Theorem 8.21 as restructured (Steps 1–4, Fix 3) is proved.
13. Proposition 8.22, including the remark that C ⇒ B is not known, is proved.
14. Proposition 8.23, in the orientation of Ch, and its closing paragraph are proved.
15. Theorem 1.10(c) is proved, via Remark 8.7.
16. Remark 8.24 is labelled evidence only. Its counts agree with the sources (Section 8).

## 6. Changes outside §8 (`git diff ceb7129 -- main.tex`)

The diff has 558 lines. Outside §8 it contains only the following:
- The abstract adds the N = 3 results. "Every realised skeleton is one of five explicit maps" is Theorem 1.10(a), and the last sentence now says "N ≥ 4".
- §1.1 adds one sentence on N = 3.
- Remark 1.3(b) now reads "we prove for N ≤ 3 … only conditionally for N ≥ 4". This is correct, by Theorems 1.8 and 1.10.
- The caption of Figure 1 now says that the dumbbell is excluded.
- Theorem 1.10 and its summary paragraph are new.
- §1.4 has a new paragraph for §8 (credits; Section 7).
- The open-problem sentences of §1.5, §3 and §10 now say "N ≥ 4" for the Morse–Smale question.
- §10 adds the reduction paragraph. It says "equivalent" only for C ⇔ B on Ω ∖ E, and B′ ⇒ C.
- The bibliography adds three entries (Section 9).

No v1 statement, proof or number is changed. The old Conjecture 9.1 is now Conjecture 10.1, and all cross-references resolve.

## 7. Scope and credits

The paper says the following:
- Conjecture 10.1 is open, and is reduced to (B). The paper never writes B ⇔ C.
- Whether almost every configuration is Morse–Smale is open for N ≥ 4, and so is 𝒯_N for N ≥ 4.
- "New as far as we can tell": Theorems 8.14, 8.19, 8.21 and Proposition 8.23.
- Known in substance or classical:
  - Prop 8.1, through Laguerre's centre of mass [Mar66 §13, Pra04 Thm 1.1.6] and Bôcher [Boc04, Thms I, II]; the paper says the formula itself was not found stated;
  - Lemma 8.3, by Möbius covariance;
  - the count of three or five critical points [Kid99, Prop 4.3];
  - [KiN00] classifies streamline topologies, not skeletons.

These agree with `audit_hostile_B.md` §4 and its Fix 6. The paper does not claim novelty for the barrier, exclusion or count lemmas, which hostile B calls elementary.

## 8. Comparison with the verified scope (done after Sections 2–7)

I compared the paper with the coordinator's verdict on the second pass at the end of `targets/sphere-skeletons/AUDIT.md`, and with `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` and `blind_reconstruction_B2.md`.
- **Verified results match the paper:**
  - Proposition 1 and the conjugacy are Prop 8.1 and Lemma 8.3.
  - Lemma 4.1 is Lemma 8.8, with no fold for w ∈ {0, ∞}.
  - Theorem A is Theorem 8.14, with Fix 2.
  - Theorem 8.3 is Theorem 8.19.
  - Theorem P3 is Theorem 8.21.
  - Proposition 10.1 is Proposition 8.23.
  - The open items (Conjecture C, reduced to B with B ⇔ B′ ⇒ C and C ⇔ B on Ω ∖ E; and N ≥ 4) are stated identically.
- **Fixes:**
  - Hostile B's Fixes 1, 2, 3, 5 and 6 are applied.
  - The optional Fix 4, about chart independence in Prop 1, is superseded by the new proof of Prop 8.1, which has its own missing case (M1).
  - B2's fixes are respected: the Tube Lemma's hypotheses; the orientation of Ch, so T₀ lies in the disc; Ω instead of Ω_K; the anchor via Prop 1.6; and L2 at every point of Ω.
- **Numerics in Remark 8.24.** Every figure matches its source:
  - 137 of 3000 (constructor B), 179 of 4000 and 89 of 2000 configurations with two maxima;
  - clustered samples (hostile B);
  - samples through the parametrisation (iv): 300 in constructor B and 2000 in hostile B;
  - uniform-in-chamber samples (blind B and B2);
  - 800 samples next to Σ₀ (B2);
  - the one inconclusive sample at relative distance about 10⁻⁵ from Σ₀ (constructor B);
  - the Π₆₀ grid of 150 × 150 with 17 678 parameters (hostile B);
  - 300 of 300 critical-value comparisons (B2);
  - four programs.
  
  The total over the four sources is about 8400 parameters in Ω (437 + 2194 + 2589 + 3185), so "more than 8000" is correct.

## 9. Citations

Sources were read in `/tmp/audit2v2_lit/`.
- **[Boc04]** M. Bôcher, *A problem in statics and its relation to certain algebraic invariants*, Proc. Amer. Acad. Arts Sci. 40 (1904), no. 11, 469–484, doi:10.2307/20021983.
  - I read a scan of the issue. The title, volume, number (December 1904) and pages 469–484 are correct.
  - Theorems I and II (p. 471) concern particles on a sphere with total mass zero. The direction of the force is the stereographic projection of the direction in the plane field, and the intensity is the plane intensity times ½(1 + r²).
  - The paper's statement ("Bôcher described the force fields of particles on the sphere through their stereographic images") is accurate. Marden §11, "Covariant force fields", presents the same theorem.
- **[Mar66]** M. Marden, *Geometry of polynomials*, 2nd ed., Math. Surveys 3, AMS, 1966, doi:10.1090/surv/003. The data are correct.
  - I read a scan of the second edition. §13, "Zeros of the polar derivative" (pp. 49–55, Chapter III), states Laguerre's theorem for the polar derivative f₁(z) = nf(z) + (ζ − z)f′(z), Th. (13,1).
  - In (13,3)–(13,5), a zero Z gives w = (Z − ζ)⁻¹ as the centroid of the points w_j = (Z − z_j)⁻¹.
  - So "z is a zero of the polar derivative Np + (y − z)p′ of p with respect to y [Mar66, Section 13]" and the centre-of-mass reading are accurate.
- **[Pra04]** V. V. Prasolov, *Polynomials*, Algorithms Comput. Math. 11, Springer, 2004, doi:10.1007/978-3-642-03980-5. The data are correct.
  - Theorem 1.1.6 (p. 6, §1.1.3 "Laguerre's theorem") states that the centre of mass of the roots of f with respect to z is ζ_z = z − n f(z)/f′(z). The centre of mass with respect to z₀ is defined through a map a/(z − z₀) + b, and the result does not depend on a and b.
  - §1.1.4 defines the derivative with respect to ζ, (ζ − z)f′ + nf. The citation is accurate.
- **[CFL03]**, Remark 1 after Theorem 1.1, is used in Lemma 8.20 and Theorem 8.21. It was checked in v1 (an analytic family gives invariant manifolds analytic in both variables). It is applied "as in Corollary 3.2", whose proof prepares the coordinates and uses time-one maps. For a planar saddle, the non-resonance conditions hold automatically. Correct.
- **[Kid99, Prop 4.3]**: three or five critical points for N = 3.
  - This is the same citation as in v1, which the v1 audit 1 checked against the thesis: the counts for three vortices (1, 3 or 5 nondegenerate stagnation points) are in Prop 4.3.
  - For equal strengths, 1 is impossible because M ≥ 1, so "three or five" is a correct reading.
  - I could not re-open the thesis: doi:10.25549/usctheses-c17-434444 resolves to a library page that returns HTTP 403.
- **[KiN00]**, Phys. D 140 (2000), 95–125, doi:10.1016/S0167-2789(99)00233-X. The zbMATH review (Zbl 0971.76017) confirms a classification of 12 primitive streamline patterns for three vortices, so the paper's description is accurate.
- **Other references.** The bibliography is otherwise identical to v1, whose data were checked against Crossref in the v1 audits: KhN06, LSL15 (Theorems 1.1, 3.1), HPZ21, Sun15, CGS18, NSV07, Pei62, PdM82, Mil06, Die17, Hat02, MT01, Iva1, Iva3.
  - The arXiv identifiers are correct: CGS18 arXiv:1710.11326, HPZ21 arXiv:1704.08238, NSV07 arXiv:math/0510654, Sun15 arXiv:1303.5349.
  - No v1 citation changed.

## 10. Hygiene

- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor={Curated by Paata Ivanisvili}`. `pdfinfo` reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty. There is no affiliation or e-mail.
- Acknowledgment (line 1180): exactly the required sentence, unchanged from v1.
- Names: a case-insensitive scan of `main.tex` and of the PDF text found no company names, AI-lab names, product names or e-mail domains, apart from the required acknowledgment. The matches for `@` are a tabular column specification. Iva1 and Iva3 carry the required author line.
- Build: a copy was built in `/tmp/audit2v2_build` with three pdflatex passes. The exit code is 0. There are no warnings, no undefined references and no over- or underfull boxes; the only match for "warn" is the package name `infwarerr`. The rebuilt PDF has the same text as the committed `main.pdf`, and no auxiliary files were left in the paper folder.
- `STATUS.md` v2 md5 values match the files. The page count (33) and the numbering map from `constructor_B.md` to the paper are correct.

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

### Audited files

- Revised files: `main.tex`, md5 `60028d5b8ed80f9eea9f6fd60255381f`, and `main.pdf`, md5 `5022f8623b7a56da73436d5b706e79dc`, 34 pp., at HEAD.
- The source changes came in with commits `0ed77ee` and `55bfce5`. I compared them with the v2 text audited above (commit `0240282`, md5 `b4731d9b…`).
- I read `REVISIONS.md`, section "Version 2, revision 1", and the revised paper. I did not open `AUDIT_paper_1_v2.md`.

### My required fix M1

It is applied verbatim, in both places.

- **Proof of Proposition 8.1.** It now reads: "So we may assume that $x=-e_3$, which is the point $z=0$ of the chart; a point of $A$ may lie at $\infty$, and $p$ is as in (eq:pR)." The rest of the proof is valid with deg p = N − 1. Since p(0) ≠ 0, h₀ ≠ 0, and (eq:dU) holds in every chart.
- **§8.1.** After "defined by (8.1) also when a point of $A$ is at $\infty$" comes the inserted text. For ∞ ∈ A, it gives h_A(z) = z − Np(z)/p′(z) = −1/R(z) with deg p = N − 1, and ends "So this formula holds in every chart." This also covers the paragraph after Proposition 8.1, which uses h_A = −1/R in an arbitrary chart.
- **Effect.** Proposition 8.1 is now proved for every x ∉ A, including the case −x ∈ A. The proof of Lemma 8.8 uses it for the configuration Z to obtain formula (8.6), and Lemma 8.9 uses it through (8.6). Both are now covered at ξ = −1 and ξ = e^{±iπ/3}.

### The other changes

None of them introduces an error.

- **New proof of Theorem 1.10** (unnumbered, after Proposition 8.22).
  - (a) is Theorem 8.19 and (b) is Theorem 8.21.
  - (c): c ∈ Ω ⊂ Ch lies on none of the four planes. On Ch, c₃ > 0, c₂ > 0 and √3c₁ − c₂ > 0, and hence also √3c₁ + c₂ > 0.
  - So by the last sentence of Remark 8.7, A has three distinct mutual distances and does not lie on a great circle.
  - U_A ∘ μ_A = U_c + C(A) gives U_A two local maxima.
  - By the hypothesis, U_A has no saddle connection. Hence U_c has none either, since the conformal map μ_A carries gradient curves onto gradient curves, up to a time change.
  - So E = ∅, which is (B′), and Proposition 8.22 gives Conjecture 10.1.
  - The proof is complete, and every result it cites comes earlier in the paper.
- **§10.** The new wording is "the computations in Remark 8.24 indicate that a comparison of critical values would not suffice". It is correct, and it is no stronger than the evidence. Remark 8.24 reports that in 300 of 300 samples U_c(s′) exceeds both U_c(s₂) and U_c(s₅).
- **§1.4, Kidambi.** The new wording is "follows from Kidambi's count of the stagnation points of three vortices [Kid99, Prop 4.3], since U_A has a local maximum". It is correct. Of the possible counts 1, 3 and 5, the count 1 is excluded: by Poincaré–Hopf S = M + 1 for N = 3, so a local maximum forces at least three critical points.
- **Proof of Theorem 8.21, Conclusion.** The new wording is "By Steps 3 and 4, V = ∅, so no Δ_k of Step 2 vanishes identically on the ball 𝒩 (otherwise 𝒩 ⊂ E)". It is correct. If some Δ_k vanished identically, the formula of Step 2 would give 𝒩 ⊂ E, so 𝒩 ⊂ int E = V = ∅. The step numbers now match the proof: Step 3 shows that V is open and closed, and Step 4 that V ≠ Ω.
- **After Proposition 8.23.**
  - "∂Ω ∩ Ch ⊂ Σ₀" is correct. For c ∈ Ch ∖ Σ₀ with M(c) = 1, Theorem 8.14(a),(b) give exactly three critical points, all nondegenerate. As in the paragraph before Proposition 8.23, they persist and no other critical points appear nearby, so c is not in the closure of Ω. Parameters of Ch with M = 2 lie in the open set Ω.
  - "Π₁₂₀ meets the closure of Ch only on the vertical axis" is also correct. On the closure, c₂ ≥ 0 and √3c₁ ≥ c₂, so √3c₁ + c₂ = 0 forces c₁ = c₂ = 0.
  - This justifies the list of places where a non-theta open set could approach ∂Ω.

### Nothing else changed

- `git diff 0240282 HEAD -- main.tex` has 7 hunks, with 10 insertions and 6 deletions. These are exactly the six required fixes listed in `REVISIONS.md`, with my M1 in two places.
- The author line, the acknowledgment and the bibliography are unchanged, and the added text contains no company or product names.
- All 93 label numbers in `main.aux` are identical to those of the v2 build; only page numbers moved.

### Build

- I built a copy in `/tmp/audit2v2r1_build` with three pdflatex passes; each exited with code 0.
- There are no warnings, no undefined references and no over- or underfull boxes. The only matches are the package names `infwarerr` and `rerunfilecheck`.
- The PDF has 34 pages. `pdfinfo` reports Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- The rebuilt text is identical to the committed `main.pdf`, and no auxiliary files are in the paper folder.

### `STATUS.md`

The version-2 md5 values match:
- revision 1: `60028d5b…` and `5022f862…`, 34 pp.;
- before revision 1: `b4731d9b…` and `2e18083d…`, 33 pp.
