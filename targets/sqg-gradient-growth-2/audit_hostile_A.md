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
| Section 5.3 (transfer), **Theorem B**: G(M) ≥ c(log M)^a on 𝕋² and ℝ² | **VALID WITH FIXES** (the proof is complete; the fixes concern credit and two sentences) |
| **Theorem A**: G(M) ≤ Ce^{CM} | **VALID; known.** Both citations are correct; the included proof is correct |
| Section 6, "What is modified in Jeong–Kim" | radius: criticism CORRECT; Claim III: criticism WRONG (F2) |
| Section 6, novelty of Theorem B | the inequality with a rate is stated nowhere, as far as I can tell; but **unboundedness of G on both domains already follows from the estimates in the published proof of Guo–Luo (IMRN 2026), which the sheet quotes and dismisses (F1)** |

I tried to break every step of Sections 2–5 and found no gap that affects a claim.

**More important than the verdict: Theorem B is far from what can be proved.** Appendix A (one page) gives G(M) ≥ c log M, Appendix B (two pages) gives **G(M) ≥ cM^{c₀} with an absolute c₀ > 0, on 𝕋² and on ℝ²**. Both proofs are mine and unaudited. I recommend to have Appendix B audited and blindly reconstructed before anything on lower bounds is written on the sheet or in a paper.

## 1. Required fixes

**F1 (credit; essential).** D. Guo, X. Luo, *Norm inflation for the critical SQG equation*, IMRN 2026, no. 11, rnag108, arXiv:2512.08816v2. Take β = 1 in their Sections 3, 4. Their datum has ‖θ₀‖_∞ ≤ CM, ‖∇θ₀‖_∞ ≤ CMλ, M = ελ^{2/p−1} = εN^{100}. Their (3.28) with q = ∞ (allowed there: 1 < q ≤ ∞) gives ‖∇θ̄₂(T)‖_∞ ≈ ε^{−1}λ^{2/p} = ε^{−2}·Mλ for the approximate solution, and
their (4.12) gives ‖∇(θ−θ̄)(t)‖_∞ ≤ C_εN^{−1/2}λ^{2/p} for t ≤ T, C_ε independent of N. So for N ≥ N(ε) the exact solution satisfies ‖∇θ(T)‖_∞/‖∇θ₀‖_∞ ≥ cε^{−2}. Hence G_ℝ(M) → ∞, and by their Section 5 also G_𝕋(M) → ∞, unconditionally, from a refereed paper. The constant C_ε comes from Gronwall's lemma with ∫_0^T‖∇θ̄‖_∞dt ≈ ε^{−4}; if the other constants
are polynomial in 1/ε, as they should be, the proof even gives G(M) ≥ c(log M)^{1/2}. (They state none of this.) So these sentences must be changed: "Known before: … G_𝕋(M) → ∞ without rate, conditional on arXiv:2305.09582v3 …" (Section 6), and on the sheet "the H¹ norm-inflation results of Guo–Luo are not lower bounds for G(M)" and "*Lower bounds.* None beyond the trivial …".
Also mention Remark 5 of D. Córdoba, L. Martínez-Zoroa, Adv. Math. 407 (2022), 108570 (arXiv:2107.07463v3), which asserts ill-posedness of the inviscid equation in W^{1,∞}, as Remark 4.3 of Jeong–Kim does.

**F2 (wrong statement about a published proof).** Table in Section 6, row "Claim III": "the inclusion does not bound Φ_{t,2} from below, which is needed for I_n(t) ≥ cI_n(0)". The second half is false. Jeong–Kim's relation Φ(t,Ω_n) ⊂ B := B(4^{−n}(1/4,1/16), 4^{−n}/4) does imply I_n(t) ≥ a₀I_n(0), because Φ_t preserves area: let A_n be the disc of radius 4^{−n}/32 on which the bump equals 1; the part of B with 0 < y₂ < h4^{−n} or 0 < y₁ < h4^{−n} has area ≤ h16^{−n}, which is
≤ |A_n|/2 for h = π/2048; so on at least half of A_n one has Φ₁Φ₂ ≥ h²16^{−n}, |Φ| ≤ 4^{−n}, and I_n(t) ≥ cn^{−α}. The upper bound I_n(t) ≤ Cn^{−α} also follows (0 has distance 0.03·4^{−n−1} from B). Delete the criticism; say instead "we use the stronger relation Φ_{t,k}(x)/x_k ∈ [½,2], which is what the Gronwall argument gives". The same wrong remark is in `catalog/recheck/sweep2_F.md`, N165, "repair (b)".
*Also in this table,* row "contradiction, qualitative": Jeong–Kim do have a quantitative version, Proposition 5.1 (the same truncated datum with N bubbles; sup‖θ^{(N)}‖_{H²} > M_N = (c₀/2)log N within the time T_N = 1/(M_N log M_N); hypothesis used only on [0,T_N], T_k ≳ k^{α−1} for k ≥ ℓ_N = M_N³). Proposition 3′ is its Lipschitz analogue, with a power of N. Cite Proposition 5.1 and say so.

**F3 (one sentence, Step 2 of Proposition 3′).** "On [0,t*] all points X satisfy |X| ≤ 1.12/8 < 1/2, so Step 1, (5.3) and (5.4) apply" is circular as written, since 1.12 comes from (5.4). Write: "Let t′ ≤ t* be maximal such that |X| ≤ 1/2 for all points of all bubbles on [0,t′]. On [0,t′] Step 1 applies and |X| ≤ 1.12X₁ ≤ 1.12S₃ < 1/2, so t′ = t* by continuity."

**F4 (sheet text).** Say that a is tiny and not optimized. With the constants of the written proof a < 10^{−5} (c₃ ≤ 0.0015, c₄ ≤ c₁ ≤ 1/48, a ≤ c₃c₄/4). Do not present the bound as the limit of known methods.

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

*Searches (21 December, 22:20–22:37 PT).* arXiv API: abs:"quasi-geostrophic" with growth/inflation/ill-posedness/lower bound (39 entries), all SQG postings since 1 October 2026 (17); four web searches; Zenodo (three queries); full texts of Guo–Luo, Jeong–Kim, Córdoba–Martínez-Zoroa, Miao–Xue, DKSV, Choi, parts of arXiv:2610.12011, 2611.34893, 2305.09582v3 (its SQG statement, Theorem 3.10, has no rate). No text states a lower bound for the ratio of Lipschitz norms in the critical case. The perturbation in arXiv:2610.12011 keeps a gradient that is small relative to the background, so that paper says nothing about G.

*Verdict.* Theorem B as an inequality with a rate: new as far as I can tell. (Proposition 5.1 of Jeong–Kim is quantitative, but for the H² norm.) Its qualitative content (G unbounded on 𝕋² and ℝ², unconditionally) is not new, by F1.

## 5. Wording accepted for the sheet

*If Theorem B is used as it stands:*

> **Upper bound (known).** G(M) ≤ C exp(CM) on ℝ² (Miao–Xue 2012, Theorem 1.1 with α = 1) and on 𝕋² (from Section 3 of Dabkowski–Kiselev–Silvestre–Vicol 2014 with m(r) = c/r). So the double exponential in (1.2) is not sharp.
> **Lower bound.** There are absolute constants c, a, M₀ > 0 with G(M) ≥ c(log M)^a for M ≥ M₀, on 𝕋² and on ℝ²; the exponent a is very small and was not optimized. The proof is a quantitative version of the bubble construction of Jeong–Kim, combined with an L² comparison between the inviscid equation and the equation with viscosity e^{−CN}. That G is unbounded on both domains, without a rate, also follows from the estimates in the proof of Guo–Luo (2026) (their parameter β = 1), although it is not stated there.
> *Still open:* the true growth of G(M).

*If Appendix B survives its own audit and blind reconstruction (recommended route):*

> **Lower bound.** There are absolute constants c, c₀, M₀ > 0 with G(M) ≥ cM^{c₀} for M ≥ M₀, on 𝕋² and on ℝ². So cM^{c₀} ≤ G(M) ≤ Ce^{CM}. *Still open:* the true growth, in particular whether G(M) is bounded by a power of M.

Then Sections 4, 5 of the target are not needed on the sheet.

---

## Appendix A (the auditor's; not part of the audited claim; needs its own audit). G(M) ≥ c log M, short proof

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

*Step 5.* ‖∇Θ̄(0)‖_∞ ≤ 2, ‖Θ̄(0)‖_∞ ≤ 2. By the scaling θ(x,t) = ε^{−1}Θ^ε(x,t/ε), G_𝕋(2N²) ≥ A/4 and log(2N²) ≤ C₃A. As G is non-decreasing, G_𝕋(M) ≥ c log M. The datum sin x₁sin x₂+N^{−1}sin(Nx₂) has mean 0, so Lemma T in B.7 gives the plane. ∎

*Numerics* (`wkb_hyperbolic.py`, 512² modes): N²‖w‖_4 = 0.180, 0.194, 0.202 (N = 8, 16, 32) at s = 1 and 0.435, 0.467, 0.481 at s = 1.5, i.e. the error is O(N^{−2}) uniformly in N, as Step 2 predicts; the gradient at 0 is e^{s/√2}(1+O(1/N)).

---

## Appendix B (the auditor's; not part of the audited claim; needs its own audit and blind reconstruction). A power of M

**Theorem P.** There are absolute constants c, c₀, M₀ > 0 with G_𝕋(M) ≥ cM^{c₀} and G_ℝ(M) ≥ cM^{c₀} for all M ≥ M₀.

*Idea.* Datum sin x₂+N^{−1}cos(Nx₁). The shear makes the gradient grow linearly up to a size A. In coordinates moving with the shear the nonlinearity carries a factor N^{−1} and loses one derivative; the data are analytic, so finitely many iterations give an approximate solution, dissipation included, with a residual e^{−A³/2}. This beats the factor e^{CA²} of the L⁴ stability estimate although N is only a power of A.
C is an absolute constant, K, K₁, K₂, … absolute exponents, A ≥ A₀ (absolute, large). v[θ] := (∂₂Λ^{−1}θ, −∂₁Λ^{−1}θ) (the equation with u follows by θ ↦ −θ).

**B.1 Exact equations.** Let F(z,s), b(z,s), G(Z,z,s) be real and smooth, 2π-periodic in z and Z, F with zero mean, G with zero mean in Z, and Θ(x,s) := F(x₂,s)+N^{−1}G(N(x₁−b(x₂,s)),x₂,s). Let 𝓗 := ∂_z|∂_z|^{−1} (symbol i sgn k), 𝒟 := N^{−1}∂_z−b_z∂_Z, L := (−∂_Z²−𝒟²)^{1/2} on functions with zero Z-mean, B(G) := ∂_zL^{−1}G·∂_ZG−∂_ZL^{−1}G·∂_zG, ⟨·⟩ := mean over Z. *If b_s = 𝓗F, then*
 Θ_s+v[Θ]·∇Θ+εΛΘ = 𝖥+N^{−1}𝖦, 𝖥 := F_s+ε|∂_z|F+N^{−2}⟨B(G)⟩, 𝖦 := G_s−F_z∂_ZL^{−1}G+N^{−1}(B(G)−⟨B(G)⟩)+εNLG. (B1)
*Proof.* In the variables Z = N(x₁−b), z = x₂ we have ∂₁ = N∂_Z, ∂₂ = N𝒟, so −Δ = N²L² and Λ = NL; and ∂_s|_xΘ = F_s+N^{−1}G_s−b_sG_Z. v[F] = (𝓗F,0). With a := Λ^{−1}(N^{−1}G) = N^{−2}L^{−1}G: v[N^{−1}G] = (∂₂a,−∂₁a) = N^{−1}(𝒟L^{−1}G,−∂_ZL^{−1}G). As ∂₁Θ = G_Z, ∂₂Θ = F_z+𝒟G,
v·∇Θ = (𝓗F)G_Z−N^{−1}F_z∂_ZL^{−1}G+N^{−1}(𝒟L^{−1}G·G_Z−∂_ZL^{−1}G·𝒟G), and the last bracket equals N^{−1}B(G), because the terms with b_z cancel. (𝓗F)G_Z cancels −b_sG_Z. Take the Z-mean and the rest. (B(G) is a divergence, so ⟨B(G)⟩ has zero mean in z and F keeps zero mean.) ∎

**B.2 Norms.** For ρ ∈ (0,1] let |g|_ρ := sup{|g(z)|: |Im z| ≤ ρ} for 2π-periodic holomorphic g, and ‖G‖_ρ := Σ_je^{ρ|j|}|G_j|_ρ for G = ΣG_j(z)e^{ijZ}. Then ‖GH‖_ρ ≤ ‖G‖_ρ‖H‖_ρ, and for 0 < ϖ < ρ: |∂_z^lg|_{ρ−ϖ} ≤ l!ϖ^{−l}|g|_ρ; ‖∂_ZG‖_{ρ−ϖ} ≤ ϖ^{−1}‖G‖_ρ; |∂_z^l𝓗f|_{ρ−ϖ} ≤ C_lϖ^{−l−1}|f|_ρ (since |f̂_k| ≤ e^{−ρ|k|}|f|_ρ); |e^{−t|∂_z|}f|_ρ ≤ |f|_ρ (Poisson kernel on every horizontal line).

**B.3 Lemma B1.** Let b be real on ℝ, |Im b_z|_ρ ≤ 1/4, |b_z|_ρ+|b_zz|_ρ ≤ β, β ≥ 2, and m := (1+b_z²)^{1/2} (principal branch: Re(1+b_z²) ≥ 15/16, so Re m > 0, |1/m|_ρ ≤ 2, |m|_ρ ≤ 1+β, |b_z/m|_ρ ≤ 2). For j ≠ 0 the operator L^{−1} acts on the mode j by
 (L_j^{−1}g)(z) = ∫_ℝk_j(x)e^{iNj(b(z)−b(z+x))}g(z+x)dx, k_j(x) := (N/π)K₀(N|jx|), and with L_j := L_j²L_j^{−1}:
 (i) |L_j^{−1}g|_ρ ≤ C|j|^{−1}|g|_ρ; (ii) |L_j^{−1}g−g/(|j|m)|_ρ ≤ CN^{−1}j^{−2}(|g_z|_ρ+β|g|_ρ);
 (iii) |L_jg−|j|mg|_{ρ−ϖ} ≤ CN^{−1}β²ϖ^{−1}|g|_ρ if N^{−1} ≤ ϖ ≤ β^{−1};
 (iv) if b̃ satisfies the same bounds and δ := |b_z−b̃_z|_ρ+|b_zz−b̃_zz|_ρ, then |L_j^{−1}g−L̃_j^{−1}g|_ρ ≤ C|j|^{−1}δ|g|_ρ, |g/m−g/m̃|_ρ ≤ Cβδ|g|_ρ and |(L_j−|j|m)g−(L̃_j−|j|m̃)g|_{ρ−ϖ} ≤ C|j|β²ϖ^{−2}δ|g|_ρ (N^{−1} ≤ ϖ ≤ 1).
*Proof.* On the mode j, 𝒟 = N^{−1}∂_z−ijb_z = e^{iNjb}N^{−1}∂_ze^{−iNjb}, so L_j^{−1} = e^{iNjb}(j²−N^{−2}∂_z²)^{−1/2}e^{−iNjb} on ℝ, and (j²+k²/N²)^{−1/2} is the transform of k_j; both sides are holomorphic in the strip. |Im(b(z+x)−b(z))| ≤ |x|/4, so the exponential is ≤ e^{N|jx|/4}, and ∫k_j(x)|Njx|^le^{N|jx|/4}dx ≤ C_l/|j|. This gives (i). (ii): replace g(z+x) by g(z) (error |x||g_z|_ρ) and b(z)−b(z+x) by −b_z(z)x (error of the exponential ≤ ½N|j|x²β e^{N|jx|/4}); what remains is
(π|j|)^{−1}∫K₀(|t|)e^{−i sgn(j)b_z(z)t}dt = |j|^{−1}(1+b_z²)^{−1/2}, by analytic continuation from real b_z. (iii): with h := L_j^{−1}g, L_j²h = j²m²h+2ijN^{−1}b_zh_z+ijN^{−1}b_zzh−N^{−2}h_zz; use (ii) for j²m²h−|j|mg, (i) and B.2 for the others. (iv): the two exponentials differ by ≤ N|jx|δe^{N|jx|/4}; |m−m̃| = |b_z²−b̃_z²|/|m+m̃| ≤ Cβδ; then take differences in the formula for L_j²h. ∎

**B.4 Iteration.** Let n₀ := ⌈A³⌉, ρ₀ := A^{−4}, ϖ := ρ₀/(8n₀) (so ϖ^{−1} ≤ 16A⁷), N := ⌈A^K⌉, ε := N^{−1}A^{−2}, 0 ≤ s ≤ A, τ(s) := ∫_0^se^{−εs′}ds′. The unknown is 𝒳 = (G,f), with
 F := e^{−εs}sin z+N^{−2}f, b := ∫_0^s𝓗F ds′ = τcos z+N^{−2}∫_0^s𝓗f ds′ (𝓗 sin z = cos z). (B2)
Put λ_j := i sgn(j)F_z/m−εN|j|m, E_j(s,s′) := exp∫_{s′}^sλ_j, and define q_j = q_j(𝒳) by
 q_j := ijF_z(L_j^{−1}G_j−G_j/(|j|m))−N^{−1}(B(G))_j−εN(L_jG_j−|j|mG_j), j ≠ 0;
so 𝖦_j = ∂_sG_j−λ_jG_j−q_j. Let 𝒯𝒳 := (G⁺,f⁺), G⁺_j(s) := E_j(s,0)G_{0,j}+∫_0^sE_j(s,s′)q_j(s′)ds′, f⁺(s) := −∫_0^se^{−ε(s−s′)|∂_z|}⟨B(G)⟩ds′, G₀ := cos Z. (B3)
Let 𝔹_ρ be the set of 𝒳 (real for real arguments, continuous in s) with ‖G(s)‖_ρ ≤ 5, |f(s)|_ρ ≤ A^{20} on [0,A], and d_ρ(𝒳,𝒳̃) := sup_s‖G−G̃‖_ρ+N^{−1}sup_s|f−f̃|_ρ. *Claim: if K is large enough (absolute), then for ρ₀/2 ≤ ρ−4ϖ < ρ ≤ ρ₀*
 𝒯: 𝔹_ρ → 𝔹_{ρ−4ϖ}, d_{ρ−4ϖ}(𝒯𝒳,𝒯𝒳̃) ≤ N^{−1}A^{K₂}d_ρ(𝒳,𝒳̃) ≤ ½d_ρ(𝒳,𝒳̃).
*Proof.* (1) By B.2, on the strip ρ−ϖ the terms with f in b_z, b_zz, F_z, F_zz are ≤ N^{−2}A^{K₁} ≤ A^{−10}. So |b_z|, |b_zz| ≤ 2A, β := 5A, and |Im b_z| ≤ A sinh ρ₀+A^{−10} ≤ 1/4: Lemma B1 applies on this strip. (2) F_z/m is real on ℝ and |∂_z(F_z/m)|_{ρ−ϖ} = |F_zz/m−F_zb_zb_zz/m³| ≤ CA, hence |Im(F_z/m)| ≤ CAρ₀ = CA^{−3}; as Re m > 0, |E_j(s,s′)|_{ρ−ϖ} ≤ exp(CA^{−2}) ≤ 2 for all j and 0 ≤ s′ ≤ s ≤ A.
(3) By Lemma B1 (i)–(iii), B.2 and |F_z| ≤ 3: ‖q‖_{ρ−3ϖ} ≤ C[N^{−1}(ϖ^{−1}+β)‖G‖_ρ+N^{−1}ϖ^{−2}‖G‖_ρ²+εN·N^{−1}β²ϖ^{−1}‖G‖_ρ] ≤ N^{−1}A^{K₁}. So ‖G⁺‖_{ρ−3ϖ} ≤ 2e^{ρ₀}+2A·N^{−1}A^{K₁} ≤ 5 and |f⁺|_{ρ−3ϖ} ≤ A·Cϖ^{−2}·25 ≤ A^{20}. (4) Differences: δ ≤ N^{−2}A^{K₁}sup_s|f−f̃|_ρ ≤ N^{−1}A^{K₁}d_ρ on the strip ρ−ϖ, and |F_z−F̃_z| is bounded in the same way; so |λ_j−λ̃_j| ≤ |j|N^{−1}A^{K₂}d_ρ, |E_j−Ẽ_j| ≤ 2|∫(λ_j−λ̃_j)|.
By Lemma B1 (iv) every term of q_j−q̃_j is either linear in G−G̃ with the factor N^{−1}A^{K₂} of (3), or a sum of products containing δ or F_z−F̃_z with the factor A^{K₂} and at most one factor |j|; the factors |j| (also the one in E_j−Ẽ_j) cost ϖ^{−1}, on the way from ρ−3ϖ to ρ−4ϖ. For f⁺: N^{−1}|f⁺−f̃⁺| ≤ N^{−1}A·Cϖ^{−2}(‖G−G̃‖_ρ+δ). ∎

Let 𝒳₀ := (0,0), 𝒳_{k+1} := 𝒯𝒳_k ∈ 𝔹_{ρ₀−4(k+1)ϖ}, k < n₀. All these strips have width ≥ ρ₀/2 (4n₀ϖ = ρ₀/2), d(𝒳₁,𝒳₀) ≤ 5, hence d(𝒳_{k+1},𝒳_k) ≤ 5·2^{−k} and d(𝒳_{n₀},𝒳₁) ≤ 10N^{−1}A^{K₂}.

**B.5 The approximate solution.** Let n := n₀, (G,f) := 𝒳_n, F, b from (B2), Θ̄ := F(x₂,s)+N^{−1}G(N(x₁−b),x₂,s). Then b_s = 𝓗F, Θ̄(0) = sin x₂+N^{−1}cos(Nx₁), and by (B1), (B3) the residual 𝓡 := Θ̄_s+v[Θ̄]·∇Θ̄+εΛΘ̄ is 𝖥+N^{−1}𝖦 with 𝖥 = N^{−2}(⟨B⟩(𝒳_n)−⟨B⟩(𝒳_{n−1})), 𝖦_j = (λ_j(𝒳_{n−1})−λ_j(𝒳_n))G_j+q_j(𝒳_{n−1})−q_j(𝒳_n). By the estimates in (4), ‖𝓡(s)‖_∞ ≤ A^{K₃}d(𝒳_n,𝒳_{n−1}) ≤ A^{K₃}2^{4−n} ≤ e^{−A³/2}.
*Gradient.* 𝒳₁ = (G¹,0), G¹ = Re(E₁e^{iZ}), E₁ = exp∫_0^s(ie^{−εs′}cos z/m₁−εNm₁)ds′, m₁ = (1+τ²sin²z)^{1/2}. For real z: |E₁| ≤ 1, |∂_zE₁| ≤ CA², and |E₁| ≥ exp(−A^{−2}(A+A²/2)) ≥ e^{−1}. The difference G−G¹ and its first and second derivatives are ≤ CA^{8}·10N^{−1}A^{K₂} ≤ A^{−1} if K ≥ K₂+10. As ∂₁Θ̄ = G_Z, ∂₂Θ̄ = F_z+N^{−1}G_z−b_zG_Z and |b_z| ≤ s+1 on ℝ, |∇Θ̄(s)| ≤ C(1+s) for s ≤ A.
At s = A, z = π/2: |b_z| ≥ τ(A)−1 ≥ A/2 (τ(A) ≥ A−εA²/2), and for a suitable Z, |G_Z| ≥ e^{−1}−A^{−1} ≥ 1/3; so |∂₂Θ̄(x*,A)| ≥ A/6−3 ≥ A/7 for some x*. Also ‖∇²Θ̄(A)‖_∞ ≤ NA^{K₄}.

**B.6 Comparison; the torus.** Let Θ be the global smooth solution of Θ_s+v[Θ]·∇Θ+εΛΘ = 0, Θ(0) = Θ̄(0), and w := Θ−Θ̄. Then w_s+v[Θ]·∇w+v[w]·∇Θ̄+εΛw = −𝓡. Multiplying by w³ (∫w³Λw ≥ 0, Riesz transforms on L⁴): (‖w‖_4)′ ≤ C(1+s)‖w‖_4+C‖𝓡‖_∞, so ‖w(A)‖_4 ≤ CAe^{−A³/2+CA²} ≤ e^{−A³/4}. Let r := 1/(NA^{K₄}); on B(x*,r) ∂₂Θ̄(A) differs from its value at x* by ≤ 1. With a mollifier η_r at x*, ‖∇Θ(A)‖_∞ ≥ |∫∂₂Θ(A)η_r| ≥ A/7−1−‖w(A)‖_4Cr^{−3/2} ≥ A/8.
θ(x,t) := ε^{−1}Θ(x,t/ε) solves the critical equation, ‖θ(0)‖_∞ ≤ 2ε^{−1} = 2NA² ≤ 4A^{K+2}, ‖∇Θ(0)‖_∞ ≤ √2. Hence G_𝕋(4A^{K+2}) ≥ A/12 for all A ≥ A₀, i.e. G_𝕋(M) ≥ cM^{c₀} with c₀ := 1/(K+2). ∎ (torus)

**B.7 The plane. Lemma T.** *If θ₀ ∈ C^∞(𝕋²) has mean 0, ‖θ₀‖_∞ ≤ M, and θ is its solution, then G_ℝ(M) ≥ sup_t‖∇θ(t)‖_∞/‖∇θ₀‖_∞.* With B.6 (the datum has mean 0) this gives Theorem P on ℝ².
*Proof.* Fix T > 0. For κ ∈ [0,1] let θ^κ be the periodic solution with the datum κθ₀; it has mean 0 and is smooth in (x,t,κ), θ⁰ = 0. Let χ ∈ C_c^∞(B(0,2)), 0 ≤ χ ≤ 1, χ = 1 on B(0,1), and θ̄_R(x,t) := θ^{χ(x/R)}(x,t). *The residual 𝓡_R of θ̄_R in the critical equation on ℝ² tends to 0 in L⁴(ℝ²) as R → ∞, uniformly for t ≤ T.* Let κ = χ(x/R). Then ∂_tθ̄_R(x) = ∂_tθ^κ(x) and ∇θ̄_R(x) = ∇θ^κ(x)+O(R^{−1}), so for |x| ≤ 4R it is enough to show that v[θ̄_R](x)−v[θ^κ](x) and Λθ̄_R(x)−Λθ^κ(x) are O(R^{−1}log R).
Write θ^κ = ΔP^κ with P^κ periodic, smooth in all variables, P⁰ = 0, and Q(x) := P^{χ(x/R)}(x). Then θ̄_R = ΔQ+R^{−1}q with q smooth, bounded with its derivatives, supported in B(0,2R), and v[θ̄_R] = Λ∇^⊥Q+R^{−1}v[q], v[θ^κ] = Λ∇^⊥P^κ, |v[q]| ≤ C log R. For fixed x and κ the function D := ∇^⊥(Q−P^κ) is bounded and D and its derivatives are O((1+|y−x|)/R) at y; so |ΛD(x)| ≤ C∫_{|z|≤1}R^{−1}|z|^{−1}dz+C∫_{1≤|z|≤R}R^{−1}|z|^{−2}dz+C∫_{|z|≥R}|z|^{−3}dz ≤ CR^{−1}log R.
The same argument (without ∇^⊥Λ^{−1}) treats Λθ̄_R. So 𝓡_R has L⁴ norm ≤ CR^{−1}(log R)R^{1/2} on |x| ≤ 4R. For |x| ≥ 4R, |𝓡_R(x)| = |Λθ̄_R(x)| ≤ C∫_{B(0,2R)}(|x|^{−5}+R^{−1}|x|^{−3})dy, with L⁴ norm ≤ CR^{−3/2}.
Now let θ_R be the solution on ℝ² with the datum χ(·/R)θ₀ = θ̄_R(0) ∈ C_c^∞. As in B.6, ‖θ_R(t)−θ̄_R(t)‖_4 → 0 for t ≤ T, and θ̄_R = θ on B(0,R); testing ∂_eθ_R(t) with C_c^∞ functions gives liminf_R‖∇θ_R(t)‖_∞ ≥ ‖∇θ(t)‖_∞. Finally ‖χ(·/R)θ₀‖_∞ ≤ M and ‖∇(χ(·/R)θ₀)‖_∞ ≤ ‖∇θ₀‖_∞+CR^{−1}. ∎

**B.8 Remarks.** (1) *Credit.* Background plus oscillation: Córdoba–Martínez-Zoroa, Guo–Luo (dissipative case). Coordinates of the exact background shear with polynomial bounds: Q. Chen, C. Miao, Y. Xie, arXiv:2610.12011 (inviscid equation, Sobolev norms). (2) *Numerics* (`shear_power.py`; evidence only). The leading term F+N^{−1}Re(E₁e^{iN(x₁−b)}) is confirmed: N²sup|Θ−leading term| ≈ 0.2s² for N = 16, 32, 64, s ≤ 8, and sup|∇Θ| ≈ s in the inviscid case. With viscosity: ratio of Lipschitz norms 2.35 (N = 8, M ≈ 225), 4.4 (N = 16, M ≈ 1.7·10³), 8.7 (N = 32, M ≈ 1.3·10⁴), i.e. about 0.37M^{1/3}.
`exact_system.py` integrates (B1) with 𝖥 = 𝖦 = 0 and agrees with the direct solver up to its time error (≤ 5·10^{−6}; N = 12, 16, 24, with and without viscosity). `iteration.py`: the differences of successive iterates of (B3) decrease by the factor ≈ 1.6/N per step (N = 32, 64, 128, s ≤ 3). `lemma_L.py` tests Lemma B1 (ii), (iii): constants ≤ 0.42 and ≤ 0.1. (3) *Where an auditor should attack:* the cancellation in (B1); the kernel of L_j^{−1} on complex lines and the condition |Im b_z| ≤ 1/4 (strip width ≪ 1/A); the bound |E_j| ≤ 2 uniformly in j; that the losses ϖ^{−1} ≈ A⁷ are paid by N^{−1} at every step while the number of steps A³ exceeds CA²; the slowly varying amplitude in Lemma T.
