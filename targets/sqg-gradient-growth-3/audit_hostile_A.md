Curated by Paata Ivanisvili

# Hostile audit A (third folder): gradient growth in critical SQG, G(M) ≥ c_a M^a for a < 4/7 (N165)

Audited: `constructor_A.md`, md5 a40d32b734d95e341c36ef93bef652c3 (frozen 08:00 PT). The earlier versions eb258f1e… and 2bec2a69… differ from it only in the last two lines (times, list of files); the mathematics is the same. Also `constructor_A2.md` (errata E1–E5, md5 3a12ee8c66267017db7e08fe0abe8d6c) and, for the plane, the proof of Theorem 2 in `paper/sqg-gradient-growth/main.tex`.
Started 22 December 2026, 07:54 PT. First version: 08:29 PT. Final: 08:31 PT. No `blind_*` file was opened.

**Disclosure.** The coordinator's message of 08:09 PT named the places of E1, E2 and E3 before my line-by-line check reached them. I found the reason and the repair of each one before I opened `constructor_A2.md`, but I cannot claim to have discovered them independently. I found no further error that needs a change of the proof.

## 1. Verdict

| Statement | Verdict |
|---|---|
| **Theorem A** (G_𝕋(M) ≥ c_aM^a and G_ℝ(M) ≥ c_aM^a, every a < 4/7) | **VALID WITH FIXES** (E1, E2, E3 of `constructor_A2.md`: minor and fully specified) |
| **Theorem B** (torus, viscosity κ, gradient ≥ cκ^{−1/2−η} before log(1/κ), η < 1/14) | **VALID WITH FIXES** (the same) |
| **Proposition C** (pointwise Liapunov inequality for the wave activity of a viscous front in a strain) | **VALID** |

**Novelty:** Theorems A and B: NEW AS FAR AS I CAN TELL. Proposition C: the density p is known (stated correctly by the author); the inequality with the strain and the fractional dissipation is new as far as I can tell. N165 stays partial: the true order of G is open.

## 2. The proof, step by step

**2.1 Background (4.1).** Schauder in X₀∩e^⊥ is right (|g| ≤ s, Λ ≥ √10 there). Lemma 1 (c): I recomputed the contributions of the strips d_x ≤ s^{1/2} (≤ Cs^{1/2}) and d_y ≤ Cs^{1/2} (≤ Cs^{1/2}log(1/s)). Signs: on the segment from O′ = (0,π) to O the fluid moves down, u_{b,2} = V₀(y) ≈ −sin y.

**2.2 Symmetry class 𝒦.** θ ↦ −θ(x,−y) and θ ↦ θ(π−x,π−y) map solutions to solutions (checked with the sign of u), so 𝒦 is preserved by uniqueness. The datum is in 𝒦 because q is odd about 0 and even about π/2 and j is even. The modes of 𝒦 are those listed; the only modes with a non-positive part in Q_μ are e and sin y. sin y is controlled by the momentum ∫yθ, whose transport part vanishes because u₂ = 0 on y ∈ πℤ. The absorption (1−1/√2)σ < 0.16 is right (σ ≈ 0.509).

**2.3 L² stability and barrier (4.3, 4.4).** Lemma 2 (i): the identity uses that θ_b ≠ 0 only where |ψ_b| > s and has the sign of ψ_b there. Right. Lemma 4: all four parts of the field were recomputed. The separation of signs in (3) uses (4.7), that is, the definition of t*, and no circle. In (2) the choice p = ℒ costs only a factor e⁵. The viscous term uses the threshold i−1, right. n = 40 steps give m_n ≤ Cκ⁵ < cb³κ². Right.

**2.4 Sharper bounds (4.5).** Steps 1–3 are right: 𝒢(θ(t)) ≥ ℓ(t) with equality up to O(b²) at t = 0, and the linear functional changes by ≤ Cℒ(b² + bε_v + κℒ). The absorption gives W ≤ Cbℒ. **Lemma 5 (iii) is false as printed (E1):** the plateau of the datum is b only on N_{s/16} and is 0 on N_{s/5}∖N_{s/8}, so at t = 0 the integral is ≥ cb. With N′ = N_{s/20} and a cut-off supported in N_{s/16} Step 4 works; see Section 4.

**2.5 Maximum principle with cut-offs (4.6).** Lemma 6: right; the terms with ∇χ cancel at the maximum point. I checked the four material derivatives: (a) the shrinking width a(2−t/ℒ) beats Cbℒ if a ≥ Cbℒ²; (b) xu₁ > 0 because |y| ≤ Ca/X is small there; (c) D_tτ = 1+O(x²+bℒ/d(y)) and the cut-off moves with the speed 1+ν > 1; (d) y_b moves with the rate λ₀/2 < 0.8λ₀. The set {|ψ_s| ≤ 4a} also contains strips around the other lines x ∈ πℤ. So one has to put χ = 0 for |x| ≥ r₁. This is smooth, because for |y| ≥ π/2 the component near x = 0 is thin (|x| ≤ Ca/d_A), and χ_X = 1 on supp χ_a for π/4 ≤ |y| ≤ 3π/4. The text only says that the supports lie in {|x| < r₁}; this is the precise meaning.

**2.6 Strain, T and the comparison front (4.7).** I recomputed 𝒦(z,z′), (4.13), (4.15) and K₁ = 3x′y′/(π|z′|⁵); θ_b = 0 near O gives λ₀ = −∫K₁θ_b. In λ(t)−λ₀ the plateau b sgn(sin y′) drops out by oddness in x′, on a set that is symmetric in x′. (4.17) was checked on the Fourier side; κ̃ stays in [κ/2, 2κ]. Lemma 7: B_y is even and decreasing (convolution of two symmetric decreasing functions), and (a), (b) are right.

**2.7 Plateau (4.8, 4.10).** Lemma 8 and both corollaries: right. The key inequality of (α), ℓ₁³ ≪ κ^{2ϵ}R_T^{−(1+ϵ)}, has the margin ϵ(1/2−η) only; it is strict for every η < 1/14, which is enough. Lemma 10 (i): the replacement χ(z₀)v(z′)−V ≤ (χ(z₀)−χ(z′))v₊(z′) on N′ is right (V ≥ χv₊), and so are the discs of radius c₃ℓ₁ and the term outside N′. (ii): the lower cut-off y_b(t) makes the source from |y′| ≤ Y/8 at most Cκy₀^{−7/2}𝗆_i in S and in J. (iii) follows from sup-bounds. Right.

**2.8 Velocity near O (4.9).** u₂[B] = 0, B drops out of λ by parity in x′. In (i) the kernel over (C) gives −λy plus a remainder; its largest term is ρb²ℓ₁^{−4}, right. (ii) by Cauchy–Schwarz in x′ (L² norm of (x²+y²)^{−3/2} is cy^{−5/2}). (iii) with the difference kernel k(z−z′)−k(z−z̄′). Right.

**2.9 The functional (4.11), Statement C.**
- *Transport.* ∂p/∂θ = Z−y, ∂p/∂y = −w, ∂p/∂t = ∫_B^θ𝒴_tdq with 𝒴_t = −λ𝒴+κ(ΛB/B_y)(𝒴). This gives the formula in the text. The sign of the term −w(u₂+λy) is right.
- *Dissipation.* I expanded the identity with 𝔅 (all terms cancel except 𝔅(Z+σ)−𝔅(Z′)−B(Z′)(Z+σ−Z′)), which is ≥ 0 because B increases. No monotonicity of θ in y is needed. ∫k(a,σ)da = 1/(πσ²), so the y-part is the one-dimensional Λ. For z′ outside D_i, Z′ = y′ and p^♭ = 0, and the difference Λθ−Λθ^♭ gives the last term of Lemma 11 with the right sign.
- *Hypotheses of Proposition C.* Boundedness of p at the time considered makes the integral for Λp converge. The derivatives of p need not be bounded: at a fixed z only smoothness near z and boundedness far away are used. Any smooth field u is allowed, also λ ≤ 0. Right.
- *Lemma 12.* (a)–(c), (e), (f): right. In (e) one uses |B(y)| ≤ b+H_* for |y| ≤ Y₀, which holds because b⁺−B(Y₀) ≥ cκ/ℒ² ≫ H_*. (d) needs E3.
- *Proposition 13.* Step 5: the folding gives 2ww′𝒦, and Schur's test gives a constant that does not depend on δ. Step 7: the case L > a_y is covered by p ≥ cκb and L ≤ Cκb/H_*. The cut-offs in x have the good sign because xu₁ > 0. Right.
- *Proposition 14.* The feedback through the top of the box has the factor ρκY₀²Y^{−4} = κ^{2/9+2η+4ϵ}ℒ⁴, and R_t𝒫_i is estimated against the constant R_tŜ(t). The iteration from α_{−1}, α₀ ≤ κ^{−2} is right.

**2.10 End (4.12, 4.13).** Under (H) at the time T, p ≥ cbκ on a strip of height cκ, so ∫p ≥ cbκ²ρ, which contradicts Prop. 14. The constants C₅ and c₂ depend only on η; no estimate depends on c₂. Scaling to κ = 1: right.

**2.11 Order of the constants.** s (absolute, for Lemma 1, the absorptions in Lemma 2 (iii) and λ₀ ≥ 0.95) → r₁(s,η) → n = 40 → ϵ(η) → N(ϵ) → constants → c₂ → κ₀(η). Lemma 3 uses only Lemma 2; Lemma 4 uses Lemma 3; Lemma 5 uses Lemmas 3, 4; Section 4.6 uses Lemma 5 (ii); Lemmas 8–14 use the earlier ones and are needed only on [0,T]. No circle.

**2.12 Torus → plane.** Theorem 2 of the paper needs a non-zero datum of mean zero and ‖θ₀‖_∞ ≤ M; both hold. I read its proof again (approximate solution with frozen amplitude χ_R(x), logarithmic cut-off, Gronwall in L²(ℝ²)): no objection.

## 3. Exponents
I derived every inequality again and checked it in exact arithmetic (`code_audit_A/exponents.py`, 69 inequalities, linear in η, compared at η = 0 and η = 1/14). All hold for 0 < η < 1/14. The margins that vanish as η → 1/14 are the two that force this restriction, κb²ℓ₁^{−3} ≪ H_* and κb/d₁ ≪ H_* (both are 3/2−3η, up to multiples of ϵ, against 5/4+η/2), and the ϵ-bookkeeping: Y₀ ≪ Y, (α), (β) and three terms in Prop. 14. The meaning: the functional tolerates a plateau error κ^{5/4+η/2}, the far part of the plateau produces κ^{3/2−3η}, since the plateau lemma allows only ℓ₁³ ≲ 1/R_T. In the constructor's list the exponents are all right.

## 4. Errata E1–E5 (`constructor_A2.md`)
- **E1. Correct and complete.** (iii′) with N′ = N_{s/20} follows from Step 4 with supp j₂ ⊂ [−s/16, s/16]; the straddling pairs and the near pairs on one side both give Cκbℒ, far pairs Cκ. The three facts used later are right: the L¹ bound, symmetry in x, distance ≥ c_s from {|x| ≤ r₁} to the complement of N′. I followed the consequences: (4.16); Lemma 9 (i), (iii), region (C); Lemma 10 (i), (ii), where supp χ ⊂ {|ψ_s| ≤ 4bℒ³} ⊂ N′; (4.18), where the smaller r₁ is needed so that j = 1. The set N_{s/5} in Steps 1–3 of Lemma 5 stays: only |θ| ≤ Cb is used there. No exponent changes.
- **E2. Correct.** With (H) on [0,ℒ], (4.16) holds on [0,ℒ], so R_ℒ ≥ κ^{−0.9} > b/κ and T < ℒ. The negation of (H) is exactly the statement of Theorem B. (In the original form, (H) on [0,T], the negation gives a large gradient at some time ≤ T, but T ≤ ℒ was known only under (H).)
- **E3. Correct.** For y ≥ Y/2: b⁺−B(Z) ≤ Cκ^{1+ϵ} ≪ cκ ≤ b⁺−B(2δ_t), so Z > 2δ_t. (For Z < 0, b⁺−B(Z) ≥ b.)
- **E4, E5.** Right (the L² distance in the simulation is 0.068 → 0.081).

## 5. Fixes and wording
- **F1–F3** = E1–E3. The corrected text of Lemma 5 (iii), the lines before (4.16), the splitting of (C) in Lemma 9 and the definition of N′ in Lemma 10 must be used in every later version.
- **W1.** Section 6: "He and Kiselev used it … in the inviscid *modified* equation". Their Theorem 1.1 covers the family α ∈ (0,1), which contains SQG (α = 1/2). Write "in the inviscid SQG equation and its modified versions".
- **W2.** Proposed sheet text, (iii): "Then pointwise ∂_tp+u·∇p+κΛp ≤ …" holds if θ takes values between inf B and sup B everywhere. In the proof θ is of size one outside the box, so write: "Inside a box around O, up to an error from outside the box, one has pointwise …".
- **W3.** Sheet, last paragraph: "the scenario itself should give every exponent below 2/3" → "a heuristic count suggests that the scenario could give every exponent below 2/3 (not proved)".
- **W4.** Sheet, *Credit*: add "That a hyperbolic point compresses fronts exponentially is classical for SQG (Constantin–Majda–Tabak, Nonlinearity 7 (1994), 1495–1533; for smooth inviscid solutions He–Kiselev, Duke Math. J. 170 (2021))."

**Accepted wording:** the theorem and the "Mechanism" paragraph as proposed; "Proof in brief" with W2; "What remains open" with W3; "Credit" with W4. The status line must say "partial", as now; the new lower bound replaces $c\,(M/\log M)^{1/2}$ in it.

## 6. Novelty
Searches (22 December 2026): seven web searches (lower bounds for ‖∇θ‖_∞ in critical SQG, sharpness of the double exponential, small-scale creation, fronts at a hyperbolic point with dissipation, wave activity with fractional dissipation, Killworth–McIntyre and Dritschel, Constantin–Majda–Tabak); the theorems and the passages on growth in Kiselev–Nazarov–Volberg, He–Kiselev and Guo–Luo; and a recent paper on global regularity of critical SQG (arXiv:2608.24375), whose bound C_αK^{1/α} with α ~ 1/M is an upper bound and does not improve Ce^{CM}. No lower bound for G(M) with a rate was found except the one of this project. Known ingredients (credited by the author): p up to the sign (Killworth–McIntyre 1985, McIntyre–Shepherd 1987, Dritschel 1988), energy–Casimir functionals (Arnold), the symmetry class with energy and momentum (Kiselev–Nazarov, Drivas–Elgindi–Jeong), strain at a hyperbolic point (Constantin–Majda–Tabak), Córdoba–Córdoba.

## 7. Numerical checks (evidence only, `code_audit_A/`)
- `exponents.py`: Section 3.
- `checks_numeric.py`: (1) the dissipation inequality behind Proposition C in two dimensions for 12 random non-monotone fronts θ = B(y+g): the difference is positive everywhere (smallest value 10^{−6} of the size of the terms); (2) Lemma 12 (a)–(d) on 80 000 random configurations: all quotients bounded as claimed; (3) Schur constant of Prop. 13, Step 5: 12.6, uniformly in y/δ; (4) coercivity in Lemma 2 (iii) for the modes sin ky, k odd (the only ones with a negative part besides e); (5) E1: ∫_{N_{s/5}}|θ₀−b sgn(sin y)| stays ≥ 0.6b as h₀ → 0, the integral over N_{s/20} tends to 0.

## 8. Not checked
The author's simulation (illustration only). The cited books and papers beyond the parts named in Section 6.
