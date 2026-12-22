Curated by Paata Ivanisvili

# Second check, N157: the annulus theorem in dimension d ≥ 3, and the step to all bounded radial multipliers (checker A)

Date of the check: Monday, December 21, 2026 (Pacific time). Order of work: sections 0–9 were settled before lead L6 of `sweep2_F.md` was read; section 10 was derived before L6 was read and written after. No file `second_check_*` was read.

Notation of the paper: s = (d−1)/2, p_c = 2d/(d+1), q_c = p_c′ = 2d/(d−1), 𝔩(v) = 1 + log(2+v).

## 0. Verdict

**Main theorem (d ≥ 3, fixed annulus, 1 < p < 2d/(d+1)).** The proof is complete and correct *relative to two imported estimates* (LS) and (RS). I found no gap; only cosmetic remarks (section 5). Both imports are unrefereed. I also read their proofs and found no error (section 6), but that is one reader's check, not a referee report.

**Without the unrefereed imports.** The Bourgain–Demeter cone decoupling theorem (refereed) can replace both imports in the range **1 < p < 2(d+1)/(d+3)**, d ≥ 3 (Theorem U, full proof in section 7). For 2(d+1)/(d+3) ≤ p < 2d/(d+1) I know no refereed replacement.

**Corollary (all bounded radial multipliers).** YES. The annulus inequality at one exponent p₂ implies the full characterization for all 1 < p < p₂, in every dimension d ≥ 2 (Theorem G, full proof in section 10). So:

| range | annulus statement | all bounded radial m | rests on |
|---|---|---|---|
| d ≥ 3, 1 < p < 2(d+1)/(d+3) | proved | proved | refereed theorems + the argument of the preprint (checked here) |
| d ≥ 3, 2(d+1)/(d+3) ≤ p < 2d/(d+1) | proved modulo (LS), (RS) | proved modulo (LS), (RS) | the N158 manuscript and Temur's preprint |
| d = 2, 1 < p < 4/3 | not covered by this paper | not covered | claimed in the companion preprint 2612.04146 (checked elsewhere) |

**Status proposed for N157:** PARTIALLY SOLVED, with the three lines above. For d ≥ 3 the whole question of the sheet is answered affirmatively once the N158 manuscript and Temur's deduction are accepted.

## 1. Source, provenance, reception

* X. Lai (Harbin Institute of Technology), *Radial Fourier multipliers on a fixed annulus*, Hexagon preprint 2612.04130, v1 and v2 both of 19 December 2026 (paper dated December 17, 2026), 37 pp., no DOI. Unrefereed preprint. The TeX sources served for v1 and v2 are byte-identical; the PDFs differ only in the version stamp.
* Automated assistance disclosed by the author. The record of the server says that the text is partly machine-generated and that "some parts of this contribution, but not all, have been checked and understood by a human". This is a reason for a complete check, which was done.
* Reception: no citation, objection, withdrawal or review found (search on December 21, 2026).
* Companion preprint: X. Lai, *Radial Fourier multipliers in the plane*, Hexagon 2612.04146v2, 19 December 2026, 48 pp.: claims d = 2, 1 < p < 4/3, for a fixed annulus AND for all bounded radial symbols, from refereed cone theorems. Only its first pages were read here.
* A. Seeger, *Notes on radial and quasiradial Fourier multipliers* (version of July 1, 2018), states the annulus version as Conjecture III and the general version as Conjecture IV, and says that III "would likely lead to" IV. Theorem G below is a proof of that implication.

## 2. Match with the question of the sheet

Verbatim (with 𝔅(H,f) = P_χ(H∗f), P_χ f = F⁻¹[χ f̂], χ smooth with compact support in ℝ^d∖{0}, A = {a ≤ |ξ| ≤ b}):

> **Theorem A.** Let d ≥ 3 and 1 < p < 2d/(d+1). Then ‖𝔅(H,f)‖_p ≲_{p,d,χ} ‖H‖_p ‖f‖_p for every radial H ∈ L_p(ℝ^d) and every f ∈ L_p(ℝ^d). Consequently, for radial multipliers supported in A, ‖T_m‖_{L_p→L_p} ≍ ‖F⁻¹m‖_p.

> **Theorem 3.1.** Let d ≥ 3 and 1 < p < 2d/(d+1). Then for every smooth annular cutoff χ, every radial H ∈ L_p(ℝ^d) and every complex measure μ with finite cell norm, we have ‖P_χ(H∗μ)‖_p ≲_{d,p,χ} ‖H‖_p ‖μ‖_{cell,p}. In particular, (1.1) holds for every f ∈ L_p(ℝ^d).

Here ‖μ‖_{cell,p} = (Σ_ν |μ|(ν+[0,1)^d)^p)^{1/p}. The core is the discrete inequality (3.2): for finite 1-separated 𝒴 ⊂ ℝ^d, ℛ ⊂ [1,∞), ‖Σ g(y)h(r)F_{(y,r)}‖_p ≲ (Σ |g(y)h(r)|^p r^{d−1})^{1/p}, F_{(y,r)} = χ̌∗σ_r(·−y).

* Object, norms, "iff", uniformity (constant depends on d, p, annulus only): match the "In particular" part of the question.
* Dimension: d ≥ 3 only. Range of p: the full range of the question.
* Not claimed in the paper: general bounded radial m (first part of the question). This follows by section 10.

## 3. What is imported, and where

* **(LS)** ‖e^{±2πit|D|}P_{χ₀}g‖_{L_{q_c}(ℝ^d×[R,2R])} ≲ R^{1/q_c} 𝔩(R)^{2/q_c}‖g‖_{q_c}, R ≥ 2. Source: *Theorem 1.2 (critical annular estimate)* of the N158 manuscript: for n ≥ 2, p = 2n/(n−1), φ ∈ C_c^∞(ℝⁿ∖{0}), N ≥ 2: ‖e^{−iT|D|}φ(D/N)f‖_{L^p(ℝⁿ×[1,2])} ≤ C[log(2+N)]^{2/p}‖f‖_p. The rescaling in §2.1 is correct (factor R^{(d+1)/q_c}·R^{−d/q_c}). Only this one-annulus estimate is used; not the Sobolev form, not Bochner–Riesz, restriction or Kakeya consequences. The same statement is Theorem 1.2 of X. Wang's exposition, arXiv:2611.30274 (not an independent proof).
* **(RS)** ‖Σ_θ f_θ‖_{q_c} ≲ 𝔩(D)^{5/q_c}‖(Σ_θ|f_θ|²)^{1/2}‖_{q_c} for arbitrary Schwartz f_θ with Fourier support in D⁻¹-sectors of the D⁻²-neighbourhood of the light cone in ℝ^{d+1}. Source: F. Temur, arXiv:2611.07085v1, Theorem 1, (1.2) with n = d, R = D². Hypotheses match (arbitrary pieces, fixed enlargements and radial bands allowed). It is deduced there from Theorem 1.2, Sections 2–5 and Appendix A of the N158 manuscript.
* Use: (LS) in Lemmas 2.2, 4.1, 9.1, 10.2. (RS) **only** in Lemma 4.2. Lemma 4.2 is used **only** for the L₁ half of Proposition 5.1, i.e. (5.5) and (5.2). The L₂ half (5.3) at step i uses the imports only through the L₁ bound (5.5) of step i−1 (total mass (5.7)); for i = 1 it uses none. Sections 6–8 are unconditional.
* The logarithms are not needed: all scales are fixed powers of U ≈ λ^{p_c}, with exponents fixed by δ, d; so (LS) and (RS) with losses C_ε R^ε, C_ε D^ε suffice.

## 4. Table of the proof

"VALID" means: I re-derived the statement, including constants' dependence and exponents.

| Item | Verdict | What was checked |
|---|---|---|
| §1: lower bound; ‖T_m‖_{2→2} ≲ ‖K‖_p for p < p_c | VALID | Test function F⁻¹χ; (1+r)^{−s} ∈ L_{p′}(r^{d−1}dr) iff p < p_c. |
| Lemma 2.1 (Bessel) | VALID | Split a(w) = a(0)e^{−w}+w a₁(w): main term a(0)Γ(s)(1−2πiv)^{−s}, rest O(v^{−s−1−j}); d−1−s = s. |
| Lemma 2.2 (one shell) | VALID (LS) | Fourier series in ξ with coefficients uniform in r, Hölder in r for the adjoint; s+1/q_c = (d−1)/p_c. |
| §3.1–3.2: Thm 3.1 ⇒ Thm A, (3.2) ⇒ (3.1) | VALID | Colouring mod 3 gives distance ≥ 2; sampling is an exact expectation; r = l+w; Hölder in w; approximation by finitely many cells. |
| §3.3: (3.3)–(3.6) | VALID | S_L ⊂ E_L^j defined by the sup over balls; (3.3) by definition; (3.5) needs τ = 1/10 < p; Vitali covering with factor 3. |
| Lemma 4.1 | VALID (LS) | Transplantation of g to a shell of radius R = (100Z)^{4d+10}; phase T−\|x−y\| = π_ω(P)−t+O(Z²/R); powers −s+1/q_c+(d−1)/q_c = 0. |
| (4.3)–(4.4) | VALID | π_{ω_θ(v)}P = b+⟨z,v⟩−aκ_D(v), Hess κ_D ≥ I. |
| Lemma 4.2 (masks) | VALID (LS, RS) | Fourier supports: with only the factors l ≥ i present, transverse part O(1/D_i), longitudinal minus last frequency O(1/D_i²), using ⟨v_l,θ_i⟩ = ⟨v_l,θ_i−θ_l⟩ and Z ≥ D_i². Order: RS in θ₁, drop b₁, vector-valued RS in θ₂, … . Khintchine for 2 ≤ q_c ≤ 4. Sampling on 1-separated sets. |
| Prop. 5.1, recursion (5.1) | VALID | m_i* = ((m_{i−1}*)²/E)^{1/q}; fixed point E^{−1/(q−2)} = E^{−s}. |
| (5.6)–(5.8) masses | VALID | v-derivatives cost Z/D because D_l ≤ Z_{i−1} for l < i; the term (Z/D)L_{C,n,θ} pays for them; sum ≤ 𝔩^C m N since Z/D ≤ U^{−4s} ≤ m. |
| (5.9)–(5.11), L₁ half (5.2) | VALID | Outside 7B_j the mask is O(U^{−K}); inside, the tail of φ_i is; \|𝒰\| ≲ (m/A)N; Hölder with (4.6): (m/A)^{1/q}N = m_i*N. |
| (5.12) oscillatory integral | VALID | Cases \|a\| small (non-stationary in v or in the frequency ρ) and \|a\| ≳ R (one nondegenerate critical point): R^{−(d−1)/2}. |
| (5.13)–(5.15), L₂ half (5.3) | VALID | (5.15) is an exact identity: φ̂ only sees frequencies where φ̂_{i−1} = 1. Taylor order J fixed by B, d. Row sum A(H₀+Σ_{H≤T}H^{1−s}) ≲ AU^ε𝔩(U); this is where s ≥ 1, i.e. d ≥ 3, enters. |
| Lemma 6.1 (groups) | VALID | Completed rectangles are disjoint and lie in Ẽ_L∩Q; if there are many groups, one mixed pair has weight 2^{τ(m₀/2−3)} ≥ m₀²P₀. |
| Lemma 6.2 (three shells) | VALID | b₂ ≳ l²/D from l² ≥ C₁²D; area D³/l³, height √D. Monte Carlo test: ratio constant for D = 100, 400, 1600. |
| Lemma 6.3 (incidences) | VALID | O(ul) colours; triples ≤ D^{7/2}l^{−3}A₀³; Hölder. |
| (6.3)–(6.4) kernel K_w | VALID | Angular integral 2 sin(2πD₀ρ)/(D₀ρ); numerical sup of the ratio independent of w (1, 4, 16, 64). |
| Lemma 6.4 (i), (ii) | VALID | l = D^{19/20}: 13/60+2/3 = 53/60 < 19/20. Geometric mean of two bounds removes N_*. (ii) holds even with S³. |
| §7.1, (7.2) | VALID | d ≥ 4: factor t^{1−s} summable; d = 3: not summable, hence Prop. 7.1. Number of colours 9207, absolute. |
| §7.2 dense part (7.8) | VALID | Archimedes' theorem for ⟨θ,·⟩; Chebyshev for bad directions; double count of (P,Q,P′). |
| Lemma 7.2, (7.9)–(7.11) | VALID | Induction hypothesis used only for pairs in distinct later groups, for arbitrary subsets. All exponent inequalities recomputed (they hold; e.g. B_*c_* = 1/4 > 2α, 16(B_*β₀−8α) = 0.987). |
| §7.4, (7.12)–(7.15), Prop. 7.1 | VALID | Identity (7.15) re-derived and tested (error 2·10⁻¹²). Induction closes: C(1+√(1+A₀)) ≤ A₀, C independent of the number of groups. |
| §7.5, (7.16) | VALID | Non-contacts by (7.11) with w = 1, v = t; geometric in t. |
| (8.1), (8.2) | VALID | Curvature error \|z\|²/r; comparison error Z²/L for L ≥ C Z³. |
| Lemma 8.1 | VALID | dx = (vw/D)h^{d−3}dv dw dσ; h² ≤ 3(vw/D)δ (numerically sup = 2); J vanishing moments in one variable suffice. |
| Lemma 8.2 | VALID | Near cubes by (8.5), far pairs by density and (8.3), scales by (7.2) or (6.6), (7.16); D^{2J₁} absorbed by X = (UD)^B, L₀ ≥ X^{B₁}. No dependence on the number of scales. |
| Lemma 9.1 | VALID (LS) | Sampling of the adjoint wave; s+1/q_c = (d−1)/p_c. |
| (9.2) distribution estimate | VALID | Small λ: support ≤ Cu^{−1+dζ}M. Large λ: E = λ^{2−p_c} ≤ U^{1/d}, λ^{−1}E^{−s} = λ^{−2}E = λ^{−p_c}. |
| §9.3 summation | VALID | Σ_n 2^n c_n^{1/p} < ∞ for 1 < p < p₁; exponent of u negative iff p < p_c(1−δ). |
| Lemma 10.2 | VALID (LS) | Three steps: flat limit for radii ≥ R_*(D); rotation average with ‖T_b*T_{b′}‖ ≲ δ^{−C}\|b−b′\|^{−1/4}; scale pigeonholing in n^{1/m}. |
| Lemma 10.3 | VALID | Level sets λ(Q) ≈ tμ(Q), Carleson-type packing; numerical test in d = 1, 2: ratio stable, ≤ 1.2. |
| Theorem 10.1 (d ≥ 2) | VALID (LS) | R^{d(1/q_c−1/p′)} = R^{d(1/p−1/p_c)}; tail off 20Q. Not needed for Theorem A. |

**Attempts to refute the main theorem.** (a) Focusing example K = e(|x|), f = e(−|x|) on R ≤ |x| ≤ 2R: the ratio ‖K∗f‖_p/(‖K‖_p‖f‖_p) behaves like R^{−d(1/p−1/p_c)}, so it is bounded exactly for p ≤ p_c. Computed for d = 3, R = 16,…,512; slopes in log₂R between R = 128 and 512: −0.477, −0.231, −0.126, 0.014, 0.137 at p = 1.2, 4/3, 1.4, 1.5, 1.6; predicted 2−3/p = −0.5, −0.25, −0.143, 0, 0.125. (b) Thin annuli give the sharp Bochner–Riesz exponent d(1/p−1/2)−1/2, no contradiction. (c) The same example gives a loss of one logarithm (to the power 1/q_c) in (LS), (RS); the claimed powers 2/q_c, 5/q_c are larger. (d) d = 2: the row sum in (5.3) grows like T^{1/2}, consistent with the restriction d ≥ 3 of this proof.

## 5. Remarks and small fixes (none affects validity)

1. The introduction calls (LS), (RS) "known estimates"; they should be called unrefereed.
2. In Lemma 4.2 the constant in (RS) is used for sectors enlarged by a factor depending on k; Temur's Theorem 1 allows this.
3. In (7.10) one needs w ≤ t for the density bound; true since w < 2t^{8α}.
4. In (7.2) the factor t^s uses |Y−z| ≍ L on the shell, true since t ≤ L/100.
5. The factor S⁴ in (6.6) can be S³.

## 6. The two imports: what I checked

*N158 manuscript, Sections 2–6, 7.1, Appendix A (needed for Theorem 1.2 and for Temur).* I followed every step and recomputed the identities and the powers of h and s. The textbook theorems quoted there (interior and boundary Hölder estimates for concave elliptic equations, Schauder theory, weak Harnack inequality) were not opened. Points checked: null coordinates and Gaussian weights; Lemma 2.1 and Prop. 2.2 (conserved current); Lemmas 3.1–3.3; fiber geometry (Lemma 4.1); energy balance (Prop. 4.2: the wall coefficient of the cofactor vanishes because the null line of H(r) lies in ker H(|Φ|²) and is orthogonal to G(r)); Lemma 4.3; barriers of Prop. 5.1 (powers: h²s^{2d}(hs)^{−n} = (s/h)^{n−2}, d = n−1 there); Lemma 6.1 (two passages, one logarithm each); transfer to ℝⁿ; Theorem A.1 (continuity method, boundary C² estimate by quaternionic rigid motions, Evans–Krylov). Numerical test of Prop. 2.2 with random modes, n = 2, 3, 4: relative column divergence < 2·10⁻²⁸. Symbolic test of Lemma 3.3 for m = 2, 3. **No error found.** Not read: Sections 8–12, Appendices B–E (not needed).

*Temur, Sections 2–6.* Coherent and diagonal currents on the same fiber; monotonicity and amplification of the energy (Lemma 10); second radial comparison by a Wronskian (Lemma 11); at auxiliary radius 1 and wavelength h/S, S = A log(2/h), only O(1) caps are not exponentially small (Lemma 12); localization and temporal reproduction (Lemmas 13–16; in Lemma 13 I checked the scaling of the error symbol, not every derivative bound). Total loss 𝔩^{2/q}·𝔩^{1/q}·𝔩^{2/q}. **No error found.** Automated assistance disclosed by the author.

## 7. Refereed replacement: Theorem U

**Theorem U.** Let d ≥ 3 and 1 < p < 2(d+1)/(d+3). Then (3.2), Theorem 3.1 and Theorem A hold at p. Besides the elementary parts of the paper the proof uses only Theorem 1.2 of Bourgain–Demeter, *Ann. of Math.* 182 (2015).

This contains the Heo–Nazarov–Seeger range (2d−2)/(d+1) for d ≥ 4 (2−4/(d+3) against 2−4/(d+1)), and gives p < 4/3 for d = 3, p < 10/7 for d = 4.

*Proof.* Put q = 2(d+1)/(d−1), p₀ = q′ = 2(d+1)/(d+3), α = (d−1)−2d/q ≥ 0, κ = 1/(q−2). (Any q ≥ 2(d+1)/(d−1) works.)

**(D)** *Decoupling.* If f_θ, θ ∈ Θ_D, have Fourier supports in the sectors of (RS), then ‖Σf_θ‖_q ≤ C_ε D^{α+ε}(Σ‖f_θ‖_q^q)^{1/q}. This is the cited theorem in ℝ^{d+1} with neighbourhood D^{−2}, constant D^{(d−1)/2−(d+1)/q+ε} for the ℓ² sum, and Hölder over O(D^{d−1}) sectors, factor D^{(d−1)(1/2−1/q)}. If only θ with |θ−θ₀| ≤ C/D₀ occur, D₀ ≤ D, the constant is C_ε(D/D₀)^{α+ε}: apply (D) after the Lorentz map A below for the cap at θ₀, which turns D⁻¹-sectors into (D/D₀)⁻¹-sectors and changes both sides by the same Jacobian.

*Lorentz map.* For a cap |ω−θ| ≤ 2/D let A = diag(1, D², D) in the orthonormal frame ((θ,1)/√2, (−θ,1)/√2, θ^⊥) of ℝ^{d+1}. It maps null vectors to null vectors: A(ω,1) = μ(ω′,1) with μ = 1+(D²−1)|ω−θ|²/4 ∈ [1,2], ω′ in a fixed cap, dσ(ω) = (μ/D)^{d−1}dσ(ω′). Hence π_ω(P) = μπ_{ω′}(P′), P′ = A^{−T}P, |P′| ≤ |P|, dP = D^{d+1}dP′.

**(U1)** ‖e^{±2πit|D|}P_{χ₀}g‖_{L_q(ℝ^d×[R,2R])} ≤ C_ε R^{(d−1)/2−(d−1)/q+ε}‖g‖_q. Multiply by a band-limited cutoff in t/R and use (D) with D = R^{1/2}. For one cap the kernel at time |t| ≲ R has bounded L₁ norm, so each piece costs R^{1/q}; and (Σ_θ‖P_θg‖_q^q)^{1/q} ≲ ‖g‖_q for q ≥ 2 by interpolation. The exponent is α/2+1/q.

**(U2)** ‖ℰ_φ g‖_{L_q(B(P₀,Z))} ≤ C_ε Z^ε‖g‖_{L_q(S^{d−1}×ℝ)}. This is the proof of Lemma 4.1 with (U1); the powers of R are −s+[(d−1)/2−(d−1)/q]+(d−1)/q = 0.

**(U3)** If g(ω,·) = 0 for |ω−θ| > 2/D, then ‖ℰ_φ g‖_{L_q(B(P₀,Z))} ≤ C_ε Z^ε D^{−α}‖g‖_q. By the Lorentz map ℰ_φ g(P) = D^{−(d−1)}ℰ_φ̃ g′(P′) with g′(ω′,t) = μ^{d−1}(φ∗_t g)(ω,μt), whose t-frequencies lie in a fixed annulus, and ‖g′‖_q ≲ D^{(d−1)/q}‖g‖_q. By (U2) the factor is D^{−(d−1)+(d+1)/q+(d−1)/q} = D^{−α}.

**(U4)** *Lemma 4.2 with q in place of q_c:* the left side of (4.6), in L_{p₀}, is ≤ C_ε Z^ε(Σ|a_P|^{p₀})^{1/p₀}. Follow the proof of Lemma 4.2. The Fourier supports are the same. Apply (D) in θ₁, drop b_{1,θ₁} (modulus ≤ 1), apply (D) in θ₂ for fixed θ₁ (only |θ₂−θ₁| ≤ 4/D₁ occur), drop b_{2,θ₂}, and so on. The constants multiply to C_ε D_j^{α+ε}:

‖w_Z V‖_q ≤ C_ε D_j^{α+ε}(Σ_{θ₁,…,θ_j}‖w_Z ℰ_{φ₁}(gλ_{θ₁…θ_j})‖_q^q)^{1/q}.

Each λ_{θ₁…θ_j} is supported in a cap of radius 2/D_j. By (U3) on the balls B(P₀, 2^l C Z) and the decay of w_Z each term is ≤ C_ε Z^ε D_j^{−α}‖gλ_{θ₁…θ_j}‖_q; and Σλ_{θ₁…θ_j}^q ≤ (Σλ)^q = 1. The sampling step is unchanged.

**The rest of the proof with q instead of q_c.**
* Prop. 5.1: m_i* = ((m_{i−1}*)²/E)^{1/q} = E^{−κ(1−(2/q)^i)}. Since κ ≤ s one still has m_i* ≥ U^{−4s}. In (5.5), (5.7), (5.2), (5.3) replace 𝔩(U)^{C_k} by C_η U^η with any η > 0 (all scales are fixed powers of U, so the finitely many losses Z_i^{ε′} are ≤ U^η for small ε′). The L₂ half uses (5.12), which does not see q, and the total mass (5.7).
* Sections 6–8: unchanged.
* Lemma 9.1: by (U1) the constant is L^ε, because s+[(d−1)/2−(d−1)/q] = (d−1)/p₀.
* (9.2) with p₀ in place of p_c: E = λ^{2−p₀} ≤ U, and λ^{−1}E^{−κ} = λ^{−2}E = λ^{−p₀}, because (2−p₀)/(q−2) = p₀−1. The factor L₀^{ε} is ≤ U^{δ/4} for small ε.
* §9.3: unchanged, for 1 < p < p₀. ∎

## 8. What remains if the N158 manuscript is not accepted

* Theorem U (and with section 10 the full characterization) for d ≥ 3, 1 < p < 2(d+1)/(d+3).
* For p₀ ∈ (2(d+1)/(d+3), 2d/(d+1)] the argument needs at q = p₀′: the local smoothing estimate with ε loss **and** the masked estimate (4.6). (RS) fails with ε loss for q > q_c (Temur, Prop. 22), and decoupling loses a power for q < 2(d+1)/(d−1). So for intermediate q a new "local smoothing stable under smooth plank cutoffs" would be needed. The preprint of Gan–He–Li–Wu (arXiv:2502.05973) gives local smoothing for q ≥ 2+8/(3d−3) (d odd), but not the masked version; I do not claim anything from it.
* If (LS) is accepted and (RS) is not: the variant I tried (one density step with balls in (y,r), no angular masks, hence no (RS)) gives only p < (4d−2)/(3d−1), which is smaller than the range of Theorem U for every d ≥ 3. So above 2(d+1)/(d+3) this method needs (RS), or a substitute that is stable under the cutoffs.
* Everything in Section 10 of the paper needs (LS) only.

## 9. Files of the numerical tests

Kept outside the repository (`/tmp/n157A/num`): exponents (sympy), current and cofactor identities, (6.4), (7.15), Lemmas 6.2, 8.1, 10.3, focusing example, constants of §7.

## 10. From the annulus to all bounded radial multipliers

**Theorem G.** Let d ≥ 2, 1 < p₂ < 2d/(d+1), and assume

(Ann) ‖K∗f‖_{p₂} ≤ A‖K‖_{p₂}‖f‖_{p₂} for all radial K ∈ L^{p₂}(ℝ^d) with supp K̂ ⊂ {1/4 ≤ |ξ| ≤ 4} and all f ∈ L^{p₂}.

Let 1 < p < p₂ and let η ≠ 0 be a Schwartz function. Then for every bounded radial m

‖T_m‖_{L^p→L^p} ≍ sup_{t>0} t^{d/p}‖T_m[η(t·)]‖_p = sup_{t>0}‖F⁻¹[m(t·)η̂]‖_p,

with constants depending only on d, p, p₂, A, η.

**Corollary.** Theorem A gives (Ann) for every p₂ < 2d/(d+1), d ≥ 3. So the first question of the sheet has the answer YES for d ≥ 3 and all 1 < p < 2d/(d+1), modulo (LS) and (RS); by Theorem U it has the answer YES for 1 < p < 2(d+1)/(d+3) without (LS) and (RS). The measure version (3.1) is not needed; (1.1) suffices.

The proof is Section 7 of Heo–Nazarov–Seeger (HNS), with their Proposition 6.1 (available there only for p < (2d−2)/(d+1)) replaced by Lemma 3 below.

*Cutoffs.* Fix a radial ψ₀ ∈ C_c^∞(|x| ≤ 1/10) whose Fourier transform vanishes to order 10d at 0 and is ≠ 0 on 1/4 ≤ |ξ| ≤ 4; ψ = ψ₀∗ψ₀. Fix a radial η₀ with supp η̂₀ ⊂ {1/2 < |ξ| < 2} and Σ_{s∈ℤ}η̂₀(2^{−s}ξ)² = 1 for ξ ≠ 0. Put η_* = F⁻¹[η̂₀/ψ̂]. For a function u write u_s = 2^{sd}u(2^s·).

**Lemma 1 (no band limitation).** ‖ψ∗H∗f‖_{p₂} ≤ C‖H‖_{p₂}‖f‖_{p₂} for radial H and all f.

*Proof.* Let ζ be a smooth dyadic partition, Σ_kζ(2^{−k}ξ) = 1, supp ζ ⊂ {1/2 ≤ |ξ| ≤ 2}, and ζ̃ = 1 on supp ζ, supp ζ̃ ⊂ {1/4 ≤ |ξ| ≤ 4}, both radial. The multiplier ψ̂ζ(2^{−k}·) has a kernel with L¹ norm ≤ Cγ_k, γ_k = 2^{10dk} for k ≤ 0, γ_k = C_N2^{−Nk} for k > 0. If K̂ lives in {2^{k−2} ≤ |ξ| ≤ 2^{k+2}}, dilation of (Ann) gives ‖K∗f‖_{p₂} ≤ A2^{−kd/p₂′}‖K‖_{p₂}‖f‖_{p₂}. Use this for K = F⁻¹[ζ̃(2^{−k}·)Ĥ] and sum: Σ_kγ_k2^{−kd/p₂′} < ∞. ∎

**Lemma 2 (gain at p = 1).** Let ℓ ≥ 0, 𝒲^ℓ the dyadic cubes of side 2^ℓ, and H radial, supported in {|x| ≥ 2^ℓ}. Then ‖ψ∗H∗g‖₁ ≤ C2^{−ℓ(d−1)/2}‖H‖₁Σ_{W∈𝒲^ℓ}|W|‖g1_W‖_∞.

*Proof.* By Minkowski's inequality it suffices to take H = σ_r, r ≥ 2^ℓ (total mass ≍ r^{d−1}), and g supported in one W. Then ψ∗σ_r∗g lives in a shell of radius r and width C2^ℓ, of measure ≤ Cr^{d−1}2^ℓ. Since |σ̂_r(ξ)| ≤ Cr^{d−1}(1+r|ξ|)^{−(d−1)/2} and ψ̂ vanishes at 0 to high order, ‖ψ̂σ̂_r‖_∞ ≤ Cr^{(d−1)/2}. Cauchy–Schwarz gives ‖ψ∗σ_r∗g‖₁ ≤ C(r^{d−1}2^ℓ)^{1/2}r^{(d−1)/2}2^{ℓd/2}‖g‖_∞ = Cr^{d−1}·2^{−ℓ(d−1)/2}·2^{ℓd}‖g‖_∞. ∎

**Lemma 3 (HNS Prop. 6.1 for 1 < p < p₂).** Let 1/p = (1−θ)+θ/p₂, ε = (1−θ)(d−1)/2 > 0. For ℓ ≥ 0, s ∈ ℤ and H radial, supported in {|x| ≥ 2^ℓ},

‖ψ_s∗H_s∗g‖_p ≤ C2^{−ℓε}‖H‖_p(Σ_{W∈𝒲^{ℓ−s}}|W|‖g1_W‖_∞^p)^{1/p}.

*Proof.* By dilation s = 0. By density we may take H, g bounded with compact support (in the application g ∈ L¹∩L^∞, so H∗g is defined directly); normalize ‖H‖_p = 1 and Σ|W|a_W^p = 1, a_W = ‖g1_W‖_∞. Let 1/p(z) = 1−z+z/p₂ for 0 ≤ Re z ≤ 1, H_z = |H|^{p/p(z)}sgn H (radial, same support), g_z = Σ_W a_W^{p/p(z)−1}g1_W, and for a simple function v with ‖v‖_{p′} = 1, v_z = |v|^{p′(1−1/p(z))}sgn v. Then Φ(z) = ∫(ψ∗H_z∗g_z)v_z is bounded and analytic in the strip. On Re z = 0: ‖H_z‖₁ = 1, Σ|W|‖g_z1_W‖_∞ = 1, |v_z| ≤ 1, so |Φ| ≤ C2^{−ℓ(d−1)/2} by Lemma 2. On Re z = 1: ‖H_z‖_{p₂} = 1, ‖g_z‖_{p₂} ≤ (Σ|W|‖g_z1_W‖_∞^{p₂})^{1/p₂} = 1, ‖v_z‖_{p₂′} = 1, so |Φ| ≤ C by Lemma 1. At z = θ we have H_z = H, g_z = g, v_z = v. The three lines theorem gives the claim. ∎

(As p₂ → 2d/(d+1), ε → d(1/p−1/p_c); by the focusing example in section 4 no larger ε is possible.)

**Sufficiency for η = η_*.** Let B = sup_{t>0}‖F⁻¹[m(t·)η̂_*]‖_p < ∞. Let f be Schwartz with f̂ compactly supported in ℝ^d∖{0} (dense in L^p). Put h_s = F⁻¹[η̂_* m(2^s·)], so h_s is radial and ‖h_s‖_p ≤ B, K_s = 2^{sd}h_s(2^s·), f_s = (η_*)_s∗f. Comparing Fourier transforms, T_m f = Σ_sψ_s∗ψ_s∗K_s∗f_s, a finite sum.

*Decomposition.* Let Sf(x) = (Σ_s sup_{|y|≤10d2^{−s}}|f_s(x+y)|²)^{1/2}; ‖Sf‖_p ≤ C‖f‖_p (Peetre; Fefferman–Stein). Let Ω_j = {Sf > 2^j}, open and of finite measure, and Ω_j* = {M1_{Ω_j} > 100^{−d}}, M the uncentred maximal operator over cubes; |Ω_j*| ≤ C|Ω_j|. Let 𝒬_j^s be the dyadic cubes Q of side 2^{−s} with |Q∩Ω_j| ≥ |Q|/2 > |Q∩Ω_{j+1}|. If f_s ≢ 0 on Q then Sf > 0 on Q, so Q lies in exactly one 𝒬_j^s. Let 𝒲_j be the maximal dyadic cubes W with 20W ⊂ Ω_j*; they are disjoint and the cubes 4W have bounded overlap (Whitney). For Q ∈ 𝒬_j^s every x ∈ 20Q has M1_{Ω_j}(x) ≥ 20^{−d}/2 > 100^{−d}, so Q lies in a unique W ∈ 𝒲_j, of side 2^{−s+ℓ}, ℓ ≥ 0. Put A_{s,W,j} = Σ_{Q∈𝒬_j^s,Q⊂W}f_s1_Q. Then f_s = Σ_jΣ_{W∈𝒲_j}A_{s,W,j}.

For x ∈ Q∖Ω_{j+1}, Q ∈ 𝒬_j^s: ‖f_s1_Q‖_∞ ≤ sup_{|y|≤10d2^{−s}}|f_s(x+y)| ≤ Sf(x) ≤ 2^{j+1}, and |Q∖Ω_{j+1}| ≥ |Q|/2. Hence
(i) Σ_{W∈𝒲_j}Σ_s‖A_{s,W,j}‖₂² ≤ 2∫_{Ω_j*∖Ω_{j+1}}(Sf)² ≤ C2^{2j}|Ω_j|;
(ii) Σ_{W∈𝒲_j}|W|‖A_{s(W),W,j}‖_∞^p ≤ C2^{jp}|Ω_j| for every choice W ↦ s(W).

For W of side 2^{−s+ℓ} split h_s = h_s1_{|x|≤2^ℓ}+h_s1_{|x|>2^ℓ}, and correspondingly K_s = K_s^{sh}+K_s^{lg} (depending on ℓ).

We use, for 1 ≤ τ ≤ 2, (iii) ‖Σ_sψ_s∗u_s‖_τ ≤ C(Σ_s‖u_s‖_τ^τ)^{1/τ}: trivial for τ = 1, Plancherel and Σ_s|ψ̂(2^{−s}ξ)| ≤ C for τ = 2, interpolation between.

*Short range.* Fix j and let G_j be the sum over s and W ∈ 𝒲_j of ψ_s∗ψ_s∗K_s^{sh}∗A_{s,W,j}. Each term lives in 4W ⊂ Ω_j*. By bounded overlap and (iii) with τ = 2, ‖G_j‖₂² ≤ C sup‖ψ̂_sK̂_s^{sh}‖_∞²Σ_WΣ_s‖A_{s,W,j}‖₂². For radial H and p < 2d/(d+1), |Ĥ(ξ)| ≤ C‖H‖_p(∫₀^∞r^{d−1}(1+r|ξ|)^{−(d−1)p′/2}dr)^{1/p′} = C‖H‖_p|ξ|^{−d/p′}, so ‖ψ̂Ĥ‖_∞ ≤ C‖H‖_p. With (i): ‖G_j‖₂² ≤ CB²2^{2j}|Ω_j|. As |supp G_j| ≤ C|Ω_j|, Hölder gives ‖G_j‖_τ^τ ≤ CB^τ2^{jτ}|Ω_j| for 0 < τ ≤ 2. The dyadic interpolation lemma (HNS Lemma 2.2, with exponents p/2 and 2) gives ‖Σ_jG_j‖_p^p ≤ CB^pΣ_j2^{jp}|Ω_j| ≤ CB^p‖Sf‖_p^p. (Proof of the lemma: split G_j = Σ_nG_{j,n} by 2^{j+n} ≤ |G_j|/B < 2^{j+n+1}. For fixed n, |Σ_jG_{j,n}|^p ≤ CΣ_j|G_{j,n}|^p pointwise, since the nonzero terms have sizes comparable to distinct powers of 2; Chebyshev with both exponents gives a factor 2^{−c|n|}; sum in n.)

*Long range.* Let A_{s,W} = Σ_{j:W∈𝒲_j}A_{s,W,j}; for fixed s, W the summands have disjoint supports, so ‖A_{s,W}‖_∞^p ≤ Σ_j‖A_{s,W,j}‖_∞^p. By Minkowski in ℓ, (iii) with τ = p, and Lemma 3 applied to h_s1_{|x|>2^ℓ}, the long range part has norm at most

CΣ_ℓ(Σ_s‖ψ_s∗K_s^{lg}∗Σ_{W: side 2^{ℓ−s}}A_{s,W}‖_p^p)^{1/p} ≤ CBΣ_ℓ2^{−ℓε}(Σ_jΣ_{W∈𝒲_j}|W|‖A_{s(W),W,j}‖_∞^p)^{1/p},

where s(W) is defined by side(W) = 2^{ℓ−s(W)}. By (ii) this is ≤ CBΣ_ℓ2^{−ℓε}(Σ_j2^{jp}|Ω_j|)^{1/p} ≤ CB‖Sf‖_p. So ‖T_mf‖_p ≤ CB‖f‖_p.

**Arbitrary η; necessity.** Since T_m[η(t·)] = F⁻¹[m(t·)η̂](t·), the two suprema in the theorem agree. Necessity: ‖T_m[η(t·)]‖_p ≤ ‖T_m‖t^{−d/p}‖η‖_p. Conversely let B_η = sup_t‖F⁻¹[m(t·)η̂]‖_p < ∞. Choose χ ∈ C_c^∞(ℝ^d∖{0}) with φ = χη̂ ≢ 0; then sup_t‖F⁻¹[φm(t·)]‖_p ≤ CB_η. As m is radial, the same holds for φ(λR·), R a rotation, λ in a compact subset of (0,∞). By compactness finitely many sets {φ(λ_iR_i·) ≠ 0} cover supp η̂_*; so ζ₀ = Σ_i|φ(λ_iR_i·)|² > 0 there, and η̂_*m(t·) = Σ_i[(η̂_*/ζ₀)·conj φ(λ_iR_i·)]·φ(λ_iR_i·)m(t·), a finite sum of L¹ kernels convolved with functions bounded in L^p by CB_η. Hence B ≤ CB_η. ∎

**Which part of the annulus theorem is needed.** Only (Ann) at a single exponent p₂ > p. In particular "Conjecture III on (1,p_*) implies Conjecture IV on (1,p_*)" holds for every d ≥ 2 and p_* ≤ 2d/(d+1).

## 11. Comparison with the first check and with lead L6

* Lead L6: claims exactly the implication of section 10, by the same route (product inequality + support bound at p = 1 + bilinear interpolation ⇒ HNS Prop. 6.1; then HNS §7). It is correct. Differences: section 10 gives the complete proof; it needs only (1.1), not Theorem 3.1; it needs one exponent p₂ > p; it holds for d ≥ 2.
* First check (`sweep2_F.md`, block N157, read after sections 0–10 were written). *Agreement:* same statements, same inputs (critical annular estimate and Temur's square function estimate), (3.2) only for coefficients dominated by a product, d ≥ 3 annulus part conditional on N158-type claims. *Differences:* (a) its step-by-step reading concerns the companion paper (d = 2); for the annulus paper it records the statements and inputs, not a check of the proof, so sections 3–6 here are the first complete check known to me (checker B works in parallel; not read). (b) It lists general bounded radial m for d = 3, and for d ≥ 4 with p ≥ (2d−2)/(d+1), as "not claimed by anybody"; section 10 proves this from the annulus inequality. (c) It proposes CLAIMED / UNCLEAR; I propose PARTIALLY SOLVED with the breakdown of section 0, because Theorem U gives a range from refereed inputs. (d) Its remark that Gan–He–Li–Wu gives the ε-loss version for d ≥ 3 is consistent with section 8.

## 12. Open doubts

1. (LS) and (RS) are unrefereed. My reading found no error, but the consequences (Kakeya, restriction, Bochner–Riesz in all dimensions) are so strong that expert review should be awaited before N157 is marked SOLVED for p ≥ 2(d+1)/(d+3).
2. Theorem U is new here (it is not stated in the preprint). It depends on the correctness of Sections 5–9 of the preprint and on (U1)–(U4). It should be read once more by a second person.
3. d = 2 depends on the companion preprint.

## 13. Proposed text for the sheet (at most 10 lines)

> **Status (December 2026): PARTIALLY SOLVED.** X. Lai [La1] (unrefereed preprint) proves the annulus statement for d ≥ 3 and all 1 < p < 2d/(d+1), using a critical local smoothing estimate and a reverse square function estimate for the cone, both from unrefereed 2026 manuscripts (see N158 and [Te]). The proof was checked in this project relative to these inputs. If they are replaced by the Bourgain–Demeter decoupling theorem [BD], the same argument gives the range 1 < p < 2(d+1)/(d+3) for d ≥ 3 (project note). The annulus inequality at one exponent p₂ implies the characterization ‖T_m‖_{p→p} ≍ sup_t t^{d/p}‖T_m[η(t·)]‖_p for all bounded radial m and all 1 < p < p₂, d ≥ 2 (project note: bilinear interpolation with an L¹ bound, then [HNS, §7]). Hence for d ≥ 3 the question is answered affirmatively for p < 2(d+1)/(d+3), and in the full range modulo the two unrefereed inputs. For d = 2 the full statement is claimed in [La2] (unrefereed).

Bibliography entries:
* [La1] X. Lai, *Radial Fourier multipliers on a fixed annulus*, Hexagon preprint 2612.04130v2 (2026).
* [La2] X. Lai, *Radial Fourier multipliers in the plane*, Hexagon preprint 2612.04146v2 (2026).
* [Te] F. Temur, *The square function estimates for cones in arbitrary dimensions and elliptic quadrics*, arXiv:2611.07085 (2026).
* [BD] J. Bourgain, C. Demeter, *The proof of the ℓ² decoupling conjecture*, Ann. of Math. **182** (2015), 351–389.
* [Se] A. Seeger, *Notes on radial and quasiradial Fourier multipliers*, lecture notes, version of July 1, 2018 (Conjectures III and IV).
