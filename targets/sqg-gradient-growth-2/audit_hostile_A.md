Curated by Paata Ivanisvili

# Hostile audit A — sqg-gradient-growth-2/constructor_A.md (problem N165)

Audited file: `constructor_A.md`, md5 3e2bd5af003661a6db2807355549754a (checked). Audit started 21:59 PT, 21 December 2026.
No blind file was read. Third-party papers were read in /tmp. Code: `code_audit_A/`.

## 0. Verdicts

| claim | verdict |
|---|---|
| Lemma 2 (velocity near the corner) | VALID |
| Proposition 3′ (inviscid chain of bubbles, K ≥ N^a/12) | VALID (one sentence to add in Step 2, F3) |
| Lemma 4, Proposition 3 (first time of large gradient, Hessian ≤ e^{CN}) | VALID |
| Section 5.3 (transfer), **Theorem B**: G(M) ≥ c(log M)^a on 𝕋² and ℝ² | **VALID WITH FIXES** (the proof is complete; the fixes concern credit and two sentences about other papers) |
| **Theorem A**: G(M) ≤ Ce^{CM} | **VALID; known.** Both citations are correct; the included proof is correct |
| Section 6, "What is modified in Jeong–Kim" | radius: criticism CORRECT; Claim III: criticism WRONG (F2) |
| Section 6, novelty of Theorem B | the inequality with a rate is stated nowhere, as far as I can tell; but **unboundedness of G on both domains already follows from the estimates in the published proof of Guo–Luo (IMRN 2026), which the sheet quotes and dismisses (F1)**, and the rate is far from what this method gives: see Appendix A (G(M) ≥ c log M, one page, mine, unaudited) |

I tried to break every step of Sections 2–5 and found no gap that affects a claim.

## 1. Required fixes

**F1 (credit; essential).** D. Guo, X. Luo, *Norm inflation for the critical SQG equation*, IMRN 2026, no. 11, rnag108, arXiv:2512.08816v2. Take β = 1 in their Sections 3, 4. Their datum has ‖θ₀‖_∞ ≤ CM, ‖∇θ₀‖_∞ ≤ CMλ, M = ελ^{2/p−1} = εN^{100}. Their (3.28) with q = ∞ (allowed there: 1 < q ≤ ∞) gives ‖∇θ̄₂(T)‖_∞ ≈ ε^{−1}λ^{2/p} = ε^{−2}·Mλ for the approximate solution, and
their (4.12) gives ‖∇(θ−θ̄)(t)‖_∞ ≤ C_εN^{−1/2}λ^{2/p} for t ≤ T, C_ε independent of N. So for N ≥ N(ε) the exact solution satisfies ‖∇θ(T)‖_∞/‖∇θ₀‖_∞ ≥ cε^{−2}. Hence G_ℝ(M) → ∞, and by their Section 5 also G_𝕋(M) → ∞, unconditionally, from a refereed paper. The constant C_ε comes from Gronwall's lemma with ∫_0^T‖∇θ̄‖_∞dt ≈ ε^{−4}; if the other constants
are tracked and are polynomial in 1/ε, as they should be, the proof gives G(M) ≥ c(log M)^{1/2}. (They do not state any of this.) So these sentences must be changed: "Known before: … G_𝕋(M) → ∞ without rate, conditional on arXiv:2305.09582v3 …" (Section 6), and on the sheet "the H¹ norm-inflation results of Guo–Luo are not lower bounds for G(M)" and "*Lower bounds.* None beyond the trivial …".
Also mention Remark 5 of D. Córdoba, L. Martínez-Zoroa, Adv. Math. 407 (2022), 108570 (arXiv:2107.07463v3), which asserts ill-posedness of the inviscid equation in W^{1,∞}, as Remark 4.3 of Jeong–Kim does.

**F2 (wrong statement about a published proof).** Table in Section 6, row "Claim III": "the inclusion does not bound Φ_{t,2} from below, which is needed for I_n(t) ≥ cI_n(0)". The second half is false. Jeong–Kim's relation Φ(t,Ω_n) ⊂ B := B(4^{−n}(1/4,1/16), 4^{−n}/4) does imply I_n(t) ≥ a₀I_n(0), because Φ_t preserves area: let A_n be the disc of radius 4^{−n}/32 on which the bump equals 1; the part of B with 0 < y₂ < h4^{−n} or 0 < y₁ < h4^{−n} has area ≤ h16^{−n}, which is
≤ |A_n|/2 for h = π/2048; so on at least half of A_n one has Φ₁Φ₂ ≥ h²16^{−n}, |Φ| ≤ 4^{−n}, and I_n(t) ≥ cn^{−α}. The upper bound I_n(t) ≤ Cn^{−α} also follows (0 has distance 0.03·4^{−n−1} from B). Delete the criticism; say instead "we use the stronger relation Φ_{t,k}(x)/x_k ∈ [½,2], which is what the Gronwall argument gives". The same wrong remark is in `catalog/recheck/sweep2_F.md`, N165, "repair (b)".

**F3 (one sentence, Step 2 of Proposition 3′).** "On [0,t*] all points X satisfy |X| ≤ 1.12/8 < 1/2, so Step 1, (5.3) and (5.4) apply" is circular as written, since 1.12 comes from (5.4). Write: "Let t′ ≤ t* be maximal such that |X| ≤ 1/2 for all points of all bubbles on [0,t′]. On [0,t′] Step 1 applies and |X| ≤ 1.12X₁ ≤ 1.12S₃ < 1/2, so t′ = t* by continuity."

**F4 (sheet text).** Say that a is not optimized. With the constants of the written proof a < 10^{−5} (c₃ ≤ 0.0015, c₄ ≤ c₁ ≤ 1/48, a ≤ c₃c₄/4). Do not present the bound as the limit of known methods (Appendices A, B).

**F5 (trivial).** In arXiv v1 of Kiselev–Nazarov–Volberg the estimate is numbered (1), not (1.2).

## 2. Line-by-line check

**(2.1), (2.2).** K = −∇^⊥(1/(2π|z|)), symbol ik^⊥/|k|: correct. The periodic case is handled correctly: both sides are continuous C³ → C⁰ and translation invariant, m₁, m₂ are continuous in k, and the identity of distributions on ℝ²∖{0} passes to every k ≠ 0; k = 0 is treated separately. Constant 1/(2π) in Λ: correct.

**Lemma 2.** I recomputed everything: sign v = −u, the discs in (4.1), the four-fold folding, parity of G₁, G₂, the value −12y₁y₂|y|^{−5} of ∂_{x₁}G₁(0,y) and ∂_{x₂}G₂(0,y), the remainder (4.2) (first derivatives are even in both variables, third derivatives of kernels of degree −2 are O(|y|^{−5})), the constant 6/π, the part |y| ≥ 1, the near part of v₁. Near part of v₂: with d ≤ d̄, d̄²−d² = 4x₂y₂, the folded kernel is ≤ 12x₂y₂/(d²d̄²); |θ| ≤ Ly₂,
y₂ ≤ d̄ gives 12x₂L/d² on x₂/2 ≤ d ≤ 3|x|, so a single logarithm. The disc d < x₂/2 lies in {y₂ > 0, |y| < 2|x|}. Correct. Numerics (`lemma2_test.py`, 360 points, |x| ≥ 10^{−4}, x₂/x₁ ≥ 10^{−5}): |v₁/x₁−J| ≤ 0.49(L+m), |v₂/x₂+J| ≤ 0.23(L+m)(1+log(x₁/x₂)).

**Proposition 3′.** *Data:* (5.1), disjointness, ‖θ₀‖_∞ = 3^{−α}/64, area ≤ 1, H⁴ norm ≤ C16^N: correct. *Symmetry, sign:* θ ≥ 0 on Q near 0, J ≥ 0, so v₁ > 0 stretches and v₂ < 0 compresses; correct. *Step 1:* ℓ′ ≥ 2J−E−E(1+ℓ) ≥ −2E(1+ℓ), 2.23e^{−1/8} = 1.968. *Step 2:* one annulus with ratio 2.24 costs 1.5·log 2.24·K = 1.21K; the numbers 33/31, 4·31/33, (33/32)/64 < 1/60, 1.07e^{1/8} = 1.21, 3.75e^{−1/8} = 3.31,
e^{1/8}/60 < 1/50 are right. *Which bubbles meet 2|X| ≤ |y| < 2|Y|* (X in n+1, Y in n): k ≤ n−2 has |y| ≥ 4S_n > 2|Y|; k ≥ n+2 has |y| ≤ 0.56s_{n+1} < 2|X|; so three bubbles, each with weight ≤ I_k ≤ 2K. Correct, also for n = 3 and n = N−1. *Step 3:* the difference is (b−I_{n−1})+b′ with b ∈ [0,I_{n−1}], b′ ∈ [0,2K]. Correct. *Step 4:* the induction uses the statement for *all* x ∈ Ω_j, j < n, at times t ≤ T_n ≤ T_j, and (5.8) needs
exactly this; log(X₁/X₂) < 3 gives J+4E; C₄c₂ = ½ < log 2. Correct. *Step 5:* (e^{Et}ℓ)′ ≥ e^{Et}(2J−2E), 2e^{−1/16} > 3/2, e^{3/16} < 2. Correct. *Step 6:* for ℓ* ≤ j < N: K ≤ j^{1−α}, Σ_{i<j}i^{−α} ≤ (4/3)j^{1−α}, T_j ≥ c₄j^{α−1}; Σ_{j=ℓ*}^{N−1}1/j ≥ log(N/ℓ*); 2KT = 2c₁ ≤ 1/24. C_*, c₁, C₃, c₃ (the factor j^{−α} is taken out), C₄, c₂, c₄ do not contain α, so α := c₀/2 is not circular. ½e^{−1/2}3^{−c₀} ≥ 1/12. The case N ≤ ℓ* is right. Hence a > 0.

**Lemma 4, Proposition 3.** Bernstein and commutator estimate for s = 4: correct on both domains. KT₁ ≤ 1 makes the logarithm of the H⁴ norm grow by a constant factor only. The first-time argument covers the case of blow-up before c₁/K. Correct.

**Section 5.3.** w_t+v^ε·∇w+(v^ε−v)·∇Θ+εΛw = −εΛΘ; ‖∇Θ‖₂ ≤ K because |supp Θ(t)| is conserved and ≤ 1; ‖w(T₁)‖₂ ≤ 3ε. ‖∇η_r‖₂ = r^{−2}‖∇η‖₂; r ≥ e^{−C₆N}/4; ε = e^{−C₈N} with C₈ > 2C₆. Scaling: every term is multiplied by ε^{−2}; ‖θ(0)‖_∞ ≤ e^{C₈N}. Only the upper bound ‖∇Θ₀‖_∞ ≤ Λ_φ is needed. G is non-decreasing, so all large M are covered. The datum is C_c^∞ on the plane. Correct.

**Theorem A (Section 3).** Checked completely. Step 0 (first contact) is right on both domains. Step 1 is the KNV computation; the bracket ξ^{1/2}(3+log(δ/ξ)) is increasing on (0,δ]. Step 2: the equation for W(z,h′,t) is right; at the contact point ∇_zW² = 0, Λ_z(W²) ≥ 0 and ∇_{h′}W² = 2ωω′h/ξ (ω is differentiable for ξ > δ). D ≥ c₁w²/ξ and |δ_hu| ≤ C₂(ξD)^{1/2}+C₂w with constants independent of δ, γ (only γ ≤ ω(δ) ≤ w is used). The choice of B in 3.2 is right for all M > 0. Data with non-zero mean are covered.

## 3. Citations

- **Miao–Xue**, J. Differential Equations 252 (2012), 792–818; read in arXiv:0901.1368v6. Theorem 1.1: ν > 0, α ∈ ]0,2[, θ₀ ∈ H^m(ℝ²), m > 2: unique global solution and sup_t‖∇θ(t)‖_∞ ≤ C‖∇θ₀‖_∞exp{C‖θ₀‖_∞}, C = C(α,ν). For α = 1 the velocity is R^⊥θ, i.e. critical SQG; Remark 1.1 says this explicitly. Correct. (Their sign of u is opposite; irrelevant.)
- **Dabkowski–Kiselev–Silvestre–Vicol**, Anal. PDE 7 (2014), 43–72; read in arXiv:1203.6302v1. m(r) = c/r satisfies (1.2), (1.3) (any exponent ≤ 1) and (1.10); L = Λ for c = 1/(2π). (3.2)–(3.4): δ(B) = cκ/B, ω_B′ = γc/(2ξ) for ξ > δ(B), ω_B′(0) = B. ω_B(a) ≥ 2M with a = 2M/‖∇θ₀‖_∞ holds for B = (cκ/a)e^{4M/(γc)}, so ‖∇θ(t)‖_∞ ≤ C‖∇θ₀‖_∞e^{CM} for M ≥ 1. The restriction B ≥ 1 in that paper comes only from r₀ in (1.2); for m = c/r on (0,∞) every B > 0 is allowed. The bound is not stated there. Correct.
- **Jeong–Kim** (journal version read): Lemma 3.4, (4-4), Lemma 4.2, Claims I–III, Remark 4.3 are quoted correctly. *Is the criticism of the radius correct?* Yes: supp φ ⊂ B(0,1/8), centres 4^{−n}(1/4,1/16) are printed (p. 152, and again Ω_n = B(·, 2^{−1}4^{−n−1}) on p. 156); the bubble crosses x₂ = 0, max(2x₂−x₁) = +0.155·4^{−n} instead of ≤ 0, sup x₁/inf x₁ = 3 instead of < 3/2, neighbour ratio 4/3 instead of > 2. Every radius ≤ 1/20 repairs this, so it is a misprint-level slip which does not affect their theorem.
  *Is it needed on the sheet?* No. In a paper one neutral sentence is enough ("we take a smaller support so that the bubbles stay away from the axes").
- KNV, Choi (Main Theorem 2, Proposition 4; Choi mentions Miao–Xue only "for modified SQG equations"), Kato–Ponce, Constantin–Majda–Tabak, Córdoba–Córdoba, Constantin–Vicol, Constantin–Tarfulea–Vicol, Kiselev, Choi–Jung–Kim: bibliographic data agree with Crossref.

## 4. Novelty and match with the question

*Match.* The question ("how sharp is (1.2)?", "what lower bounds hold?") is answered as claimed: not sharp (known), a lower bound with a rate, true growth open. The definition of G is that of the sheet.

*Searches (21 December, 22:15–22:50 PT).* arXiv API: abs:"quasi-geostrophic" with growth/inflation/ill-posedness/lower bound (39 entries), all SQG postings since 1 October 2026 (17); four web searches; Zenodo (three queries); full texts of Guo–Luo, Jeong–Kim, Córdoba–Martínez-Zoroa, Miao–Xue, DKSV, Choi, arXiv:2610.12011, 2611.34893, 2305.09582v3 (its SQG statement, Theorem 3.10, has no rate). No text states a lower bound for the ratio of Lipschitz norms in the critical case. The perturbation in arXiv:2610.12011 keeps a small gradient relative to the background, so that paper gives nothing for G.

*Verdict.* Theorem B as an inequality with a rate: new as far as I can tell. Its qualitative content (G unbounded on 𝕋² and ℝ², unconditionally) is not new, by F1. The exponent a is an artefact of the method.

## 5. Wording accepted for the sheet

If Theorem B is used as it stands:

> **Upper bound (known).** G(M) ≤ C exp(CM) on ℝ² (Miao–Xue 2012, Theorem 1.1 with α = 1) and on 𝕋² (from Section 3 of Dabkowski–Kiselev–Silvestre–Vicol 2014 with m(r) = c/r). So the double exponential in (1.2) is not sharp.
> **Lower bound.** There are absolute constants c, a, M₀ > 0 with G(M) ≥ c(log M)^a for M ≥ M₀, on 𝕋² and on ℝ²; the exponent a is very small and was not optimized. The proof is a quantitative version of the bubble construction of Jeong–Kim, combined with an L² comparison between the inviscid equation and the equation with viscosity e^{−CN}. That G is unbounded on both domains, without a rate, also follows from the estimates in the proof of Guo–Luo (2026) (their parameter β = 1), although it is not stated there.
> *Still open:* the true growth of G(M).

Do not write "a polynomial bound from either side" as the next goal without Appendix B. **Recommendation:** do not finalize the sheet with (log M)^a; have Appendix A (and, if possible, Appendix B) written out and audited first. If Appendix A survives, the lower bound on the sheet should read G(M) ≥ c log M, and Sections 4–5 of the target become unnecessary.

---

## Appendix A (the auditor's; not part of the audited claim; needs its own audit). G(M) ≥ c log M on 𝕋² and ℝ²

**Proposition H.** There are absolute constants c, M₀ > 0 with G_𝕋(M) ≥ c log M and G_ℝ(M) ≥ c log M for M ≥ M₀.

The method is that of Córdoba–Martínez-Zoroa and Guo–Luo (background plus an oscillating perturbation with an explicit phase); new is only the use of a hyperbolic background, for which ∫‖∇Θ‖_∞ds is of the order of the final gradient A (with a shear or a vortex it is of order A², which gives (log M)^{1/2}).

*Notation.* v[θ] = −∇^⊥Λ^{−1}θ (equivalent to u by θ ↦ −θ). ϑ(x) = sin x₁ sin x₂, so Λϑ = √2ϑ and V := v[ϑ] = −∇^⊥ϑ/√2 = 2^{−1/2}(sin x₁cos x₂, −cos x₁sin x₂), V·∇ϑ = 0. Φ_s is the flow of V; ‖∇V‖_∞ = 2^{−1/2}, V(0) = 0, ∇V(0) = 2^{−1/2}diag(1,−1). Let φ(·,s) := x₂∘Φ_s^{−1} (mod 2π), so (∂_s+V·∇)φ = 0, m := |∇φ| ∈ [e^{−s/√2}, e^{s/√2}], ∇φ(0,s) = (0,e^{s/√2}).
Let σ solve (∂_s+V·∇)σ = μ := (∇^⊥φ·∇ϑ)/m, σ(·,0) = 0. Fix S ≥ 1 and A := e^{S/√2}. P denotes quantities ≤ CA^C, C absolute, for all s ≤ S; all derivatives of φ, σ, m, 1/m of a fixed order are P. For N ∈ ℕ put
 Θ₂ := N^{−1}sin(Nφ+σ), Θ̄ := ϑ+Θ₂.

*Step 1.* Let ψ := Θ₂/(Nm). Then v[Θ₂] = −∇^⊥ψ−∇^⊥ϱ with ‖∇ϱ(s)‖_4 ≤ N^{−2}P. Proof: let h := N²ψ = m^{−1}sin(Nφ+σ), g := (Λ−Nm)h. Then (Λ+Nm)g = (−Δ−N²m²)h−N[Λ,m]h. As |∇φ| = m, the terms with N² cancel in the first part, which is ≤ NP; [Λ,m] has the kernel (m(x)−m(y))/(2π|x−y|³) and is bounded on L⁴ with norm ≤ C‖m‖_{C²} ≤ P (Taylor expansion for |x−y| ≤ 1: truncated Riesz transforms plus an L¹ kernel). So ‖(Λ+Nm)g‖_4 ≤ NP. Since ∫g³Λg ≥ 0,
N(min m)‖g‖_4⁴ ≤ ∫g³(Λ+Nm)g, hence ‖g‖_4 ≤ P. Finally Λψ−Θ₂ = N^{−2}(Λh−Nmh) = N^{−2}g, so ϱ = −N^{−2}Λ^{−1}g up to a constant (means removed on 𝕋²), and Riesz transforms are bounded on L⁴.

*Step 2.* 𝓔 := ∂_sΘ̄+v[Θ̄]·∇Θ̄ satisfies ‖𝓔(s)‖_4 ≤ N^{−2}P. Indeed 𝓔 = (∂_s+V·∇)Θ₂+v[Θ₂]·∇ϑ+v[Θ₂]·∇Θ₂. The first term is N^{−1}μcos(Nφ+σ), and −∇^⊥ψ·∇ϑ = −N^{−1}μcos(Nφ+σ)+O(N^{−2}P): they cancel. −∇^⊥ψ·∇Θ₂ = −N^{−1}∇^⊥(m^{−1}Θ₂)·∇Θ₂ = −N^{−1}Θ₂∇^⊥(m^{−1})·∇Θ₂ = O(N^{−2}P). The terms with ϱ are ≤ N^{−2}P by Step 1.

*Step 3.* Let ε := N^{−2} and let Θ^ε solve Θ_s+v·∇Θ+εΛΘ = 0 with the datum Θ̄(0) (global, smooth). w := Θ^ε−Θ̄ satisfies w_s+v[Θ^ε]·∇w+v[w]·∇Θ̄+εΛw = −𝓔−εΛΘ̄. Multiply by w³ and use ∫w³Λw ≥ 0, ‖v[w]‖_4 ≤ C‖w‖_4, ‖ΛΘ̄‖_4 ≤ P: (‖w‖_4)′ ≤ C‖∇Θ̄‖_∞‖w‖_4+N^{−2}P. For N ≥ P we have ‖∇Θ̄(s)‖_∞ ≤ 1+m+N^{−1}P ≤ 3e^{s/√2}, and ∫_0^Se^{s/√2}ds ≤ √2A. So ‖w(S)‖_4 ≤ N^{−2}e^{C₁A}.

*Step 4.* At x = 0: φ = 0, σ = 0 (0 is fixed and ∇ϑ(0) = 0), so ∂₂Θ̄(0,S) = A+O(N^{−1}P). ‖∇²Θ̄(S)‖_∞ ≤ NP. With a mollifier η_r, r := 1/(NP), as in Section 5.3(b) of the target, ‖∇Θ^ε(S)‖_∞ ≥ (3/4)A−‖w(S)‖_4‖∇η_r‖_{4/3} ≥ (3/4)A−CN^{−2}e^{C₁A}(NP)^{3/2} ≥ (3/4)A−N^{−1/2}e^{C₂A} (‖∇η_r‖_{4/3} = Cr^{−3/2}). Let N := ⌈e^{(2C₂+1)A}⌉: ‖∇Θ^ε(S)‖_∞ ≥ A/2 for A ≥ A₀.

*Step 5.* ‖∇Θ̄(0)‖_∞ ≤ 2, ‖Θ̄(0)‖_∞ ≤ 2. By the scaling θ(x,t) = ε^{−1}Θ^ε(x,t/ε), G_𝕋(2N²) ≥ A/4 and log(2N²) ≤ C₃A. As G is non-decreasing, G_𝕋(M) ≥ c log M. ∎ (torus)

*Plane.* Let χ ∈ C_c^∞(B(0,2)), χ = 1 on B(0,1), χ_R := χ(·/R), ϑ_R := χ_Rϑ, ζ_R := ϑ_R/√2, and Θ₂ := N^{−1}(g₀∘Φ_s^{−1})sin(Nφ+σ), g₀ ∈ C_c^∞(B(0,1)), g₀ = 1 near 0, 0 ≤ g₀ ≤ 1; supp Θ₂(s) ⊂ [−π,π]² because V preserves the cells. Λζ_R−ϑ_R = 2^{−1/2}[Λ,χ_R]ϑ is O(R^{−1}log R) for |x| ≤ 4R and O(R²|x|^{−3}) for |x| ≥ 4R, so its L⁴ norm is ≤ CR^{−1/2}log R; hence ‖v[ϑ_R]+∇^⊥ζ_R‖_4 ≤ CR^{−1/2}log R. As
∇^⊥ζ_R·∇ϑ_R = 0 and −∇^⊥ζ_R = V on [−π,π]², replacing ϑ by ϑ_R adds to 𝓔 only terms of L⁴ norm ≤ CR^{−1/2}(log R)A. Step 1 is unchanged (m is defined and bounded below on ℝ²). ‖Λϑ_R‖_4 ≤ CR^{1/2}. With R := N⁵, ε := N^{−5} all errors are ≤ N^{−2}P, and Steps 3–5 give G_ℝ(2N⁵) ≥ cA. ∎

*Numerics* (`wkb_hyperbolic.py`, 512² modes): N²‖w‖_4 = 0.180, 0.194, 0.202 (N = 8, 16, 32) at s = 1 and 0.435, 0.467, 0.481 at s = 1.5, i.e. the error is O(N^{−2}) uniformly in N, as Step 2 predicts; the gradient at 0 is e^{s/√2}(1+O(1/N)).

## Appendix B (lead, not proved). A power of M

The factor e^{CA} in Step 3 is a worst case. In the numerics N²‖w‖_4 grows only like a small power of A = e^{s/√2}, and for the critical equation with the datum M(ϑ+N^{−1}sin Nx₂) the ratio of Lipschitz norms is 1.4, 2.5, ≥ 3.8 for M = 25, 50, 100 (N = 3; `critical_growth.py`): roughly linear in M (evidence only). A route to G(M) ≥ cM^{c₀}: on 𝕋² take Θ₀ = sin x₂+N^{−1}cos(Nx₁), which is analytic and 2π/N-periodic in x₁ (preserved). Write Θ = F(x₂,s)+N^{−1}G(Z,x₂,s) with Z = N(x₁−b(x₂,s)), b_s = v₁[F],
and L² := −∂_Z²−(N^{−1}∂_z−b_z∂_Z)², z = x₂. Then exactly
 G_s = F_z∂_ZL^{−1}G−N^{−1}(∂_zL^{−1}G·∂_ZG−∂_ZL^{−1}G·∂_zG)_{≠}−εNLG, F_s = −ε|∂_z|F−N^{−2}⟨∂_zL^{−1}G·∂_ZG−∂_ZL^{−1}G·∂_zG⟩.
The nonlinearity has the factor N^{−1} and loses one derivative; on the mode j, L^{−1} = 1/(|j|(1+b_z²)^{1/2})+O(N^{−1}∂_z), so the first term is a real phase and the last a damping, up to errors of the same kind. In a strip |Im z| ≤ A^{−2} all operators are bounded by powers of A for s ≤ A, and a Cauchy–Kovalevskaya argument should give control up to s = A if N ≥ A^C. With ε = 1/(NA²) the damping is harmless, |∂₂Θ| ≥ cA at s = A, and M ≈ NA² is a power of A. I see no obstruction, but I have not written the proof.
