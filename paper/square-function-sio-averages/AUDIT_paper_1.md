Curated by Paata Ivanisvili

# N058: paper audit (auditor 1)

**Verdict: ACCEPT WITH FIXES** (0 fatal, 0 major, 2 minor, 5 cosmetic; all replacement texts are below).
**Paper:** `paper/square-function-sio-averages/main.tex`, "From a square function to singular integrals: averages with cancellation in place of energies", version 2.1, 22 pages; md5 of the main.tex that I read: 1c992c659ecf0761087f0bf0b2aa7ec9 (branch commit 9d196bcca).
**Time (Pacific):** start Tue Dec 29 11:41:30 PM 2026; end Wed Dec 30 12:01:19 AM PST 2026. I did not open `EX/n058_AUDIT_paper_2.md`, nor any audit or reconstruction of the target.

## Summary table

| Statement | Verdict |
|---|---|
| Theorem 1.1 (square function of A_ν, constant independent of Λ) | VALID |
| Theorem 1.2 (all odd kernels), s > 1 and s ≤ 1 | VALID |
| Corollary 1.3 | VALID WITH FIX (Issue 2: one sentence on the linear dependence on 𝖭) |
| Theorem 1.4 (local inequality), s ∉ ℤ and s ∈ ℤ | VALID |
| Proposition 1.5 (comparison with the energies) | VALID |
| Lemmas 2.1, 2.2, 3.1, 4.1, 4.2, 4.3, Proposition 5.1 | VALID |
| Lemmas 6.1, 6.2, 6.3, 6.4 | VALID (Issue 7: half a sentence) |
| Lemmas 7.1, 7.2, 7.4, Propositions 7.3, 7.5, 7.6, 8.1 | VALID |
| Lemmas 9.1, 9.3, 10.1, Remarks 3.2, 9.2 | VALID |

**The points that decide the validity** (each derived independently, details below): (1) the absorption: W(δ) < ∞ for δ > 0 by growth, the bound W(δ) ≤ Λ²ν(ℝ^d)+C∫S_ν² is uniform in δ, so W(0) < ∞ and the second absorption removes the term with Λ. (2) In (3.2)–(3.6) and (6.2) nothing depends on j; the factor 2^i of (6.2) gives 2^{3i/2} in the growth of h, which is smaller than 2^{2i}. (3) In (6.11) the constant in front of Θ_j is Cη^N with C independent of η, because n·η^{N+s} ≤ Cη^N. (4) I₀ = I₁ = 0 for all forms that remain at one scale in Section 8. (5) Integration in one more variable preserves the radial cancellation, since ϱ^{s−1}dϱ dv = (cos γ)^{s−1}r^{s′−1}dr dγ.

## Details. Sections 2–5: read line by line, own derivation

| Statement | Result | What I checked |
|---|---|---|
| Lemma 2.1 (a)–(e) | VALID | scaling b^s, constant 2^{s+N} in (b); g(u) = −sφ−|u|φ′ and its radial cancellation; τ∂_τ[m,β_τ]; uniform convergence on relatively compact families |
| Lemma 2.2 | VALID | Tonelli, B(y,r) ⊂ B(x,2r) |
| (3.1) and the absorption (Theorem 1.4 ⟹ Theorem 1.1) | VALID | t runs through [τ2^{−i−1},τ2^{−i}], so τ ≥ 2^iδ and the factor is log 2; Σ_l 2^{−l} = 2 gives the factor 3; for i < 0 the additional part is ≤ |i| log 2·Λ²ν(ℝ^d) and Σ|i|(1+|i|)^{−3} < ∞; W(δ) < ∞ before the absorption; W(0) < ∞ from W(δ) ≤ Λ²ν(ℝ^d)+C∫S² (uniform in δ), then second absorption. ε = 1/(2C₁) is absolute |
| Invariances, (3.2)–(3.6) | VALID | A_{ν′}(y,τ) = t^sA_ν(ty,tτ), R_τν′(y) = t^sR_{tτ}ν(ty); all bounds independent of j |
| Lemma 3.1 | VALID | (c): exponent 5 for the sum over i, then (1+|i|)^{5/2}, sum ≤ (1+log 1/ρ)^{7/2} |
| (4.1)–(4.3), Lemma 4.1 | VALID | ∇I_ρ = −ρ^{s−1}R_ρν; trace formula; iteration a → a−1; case G = 0; k = 0 |
| Lemma 4.2 | VALID | cone condition, m = 0 included; [Mat95, Thm 2.12] is quoted correctly |
| Lemma 4.3 | VALID | D²I_ρ(y) = 0 on T_y; density of ν constant on F, then F = V |
| Proposition 5.1, Theorem 1.4 for s ∉ ℤ | VALID | the three steps; ν ≠ 0 because θ_ν(0,1) = 1 |

## Section 6 (integers s): read line by line, own derivation

| Statement | Result | What I checked |
|---|---|---|
| (6.2), (6.3) | VALID | (i+m+5) terms, Σ(1+|l|)³, factor 2^i from (3.5) with l = i, ν_j(B(0,2^{i+1}))/ν_j(B(0,2^i)) → 2^s (spheres are null sets of 𝓗^s⌊V); j(i) does not depend on m |
| (6.4), heights, (6.5) | VALID | k_0−k_y = y·∇ψ; supports; rotation O_j: 𝒜 and R_ρ are invariant, so (6.1)–(6.3) stay true with the same V |
| (6.6) | VALID | A_{ν_j′}(y,2) = A_{ν_j}(2^iy,2^{i+1}); 2^{2i} from the dilation times 2^i(1+i)⁶ from (6.2); C independent of i |
| Lemma 6.1 | VALID | (6.7) by successive integration; supp ψ̃_l ⊂ B(0,2^{i+e+1}); PT controlled by the matrix ∫Py⊗Py dν_j |
| Lemma 6.2, Step 1 (6.8) | VALID | |
| Lemma 6.2, Step 2 (6.9), (6.10) | VALID | y_b depends on η and j only; Chebyshev with κ = η/2; ν_j(B(p_b,η/4)) ≥ cη^s for j ≥ j(η) |
| Lemma 6.2, Step 3 (6.11) | VALID | ‖m_b‖_{C^N(S)} ≤ Cη^{N+s} (all terms ϱ^n∂^n r_b ≤ Cη^N); same integral over y+V, change of plane ≤ C|P^⊥y|η^{N−1+s}; Σ_b gives η^{N−1}(1+log 1/η)³ ≤ Cη^{N−2}; ‖q′‖_{C^N} ≤ C·n·η^{N+s} ≤ Cη^N with C independent of η: correct, this is the constant in front of Θ_j |
| Lemma 6.2, Step 4 | VALID | moments of κ up to order N−1; Θ_j < ∞; η is fixed before j |
| Lemma 6.3 (F = 0) | VALID | antisymmetry, errors O(α_j²), (F_j⊗F_j)(𝒢) = O(1) because F_j has order N+1 uniformly; 𝒢_1 = Φ_w * div Ψ |
| Lemma 6.4 (h linear) | VALID | errors O(α_j); φ_w*h = m_wh ⟹ Δh = 0; growth: (2^{3i})^{1/2}·2^{−2i} = 2^{−i/2}; a = 0 from R^wν_j(0). The lower semicontinuity on the ball B(0,2^i) (not a cylinder) is harmless: the part |P^⊥z| > κ carries mass O(α_j²) |
| Section 6.6 | VALID | N ≥ 4 gives η^{N−2} → 0 and k ∈ C^{N−1}, N−1 ≥ 1; ∫_V k(w+τLw)dw = 0 for all τ |

So Theorem 1.4 and Theorem 1.1 are proved as stated.

## Sections 7 and 8: read line by line, own derivation; identities also checked symbolically

| Statement | Result | What I checked |
|---|---|---|
| Lemma 7.1 | VALID | ∫ϱ^{−s}ξ′(log ϱ)ϱ^{s−1}dϱ = ∫ξ′ = 0; ξ ∈ C^{N+1} gives k ∈ C^N; Markov (1+l)^{2N}, D_l; ΣA_ν(x,e^{A₁}t_i)² ≤ C∫A_ν²dt/t. No cut-off is needed |
| Fields X, Y, Z, H_x, H_y, H_z, (7.4), area, (7.5) | VALID | by computer algebra: divergence 0, H(16 area²) = 0, the three brackets, (7.5) |
| Lemma 7.2, Proposition 7.3 | VALID | (7.6)-identity by normal ordering; the three pairs (−H_x,−H_y), (H_x,−H_z), (H_y,H_z); 2H_x = …; λ(4λ+1) ∈ 𝒥 |
| Coordinates (7.7), m_s | VALID | Jacobian 8e^{6ϱ}; H_x, H_y, H_z in (ϱ,t,γ) by computer algebra |
| Lemma 7.4 | VALID | field identity with (γ−e^{−t})H_x+e^{−t}H_y; divergence with respect to m_s; k smooth at ±1 for s > 1; ∬k₁ = ¼∬M log(1−γ²); the second use of (1) kills the moments of η₁′ |
| Proposition 7.5 | VALID | 1−4E_s² ↔ 1−∂_ϱ² |
| Proposition 7.6 | VALID | η-integral: t_j^{−2s}e^{2sη} = t^{−2s}; partition in r down to r = 0; factor 2^{−is}; both factors have the form (7.3) at the scales t_j and 2^{−i}t_j; (7.10) justifies the interchange |
| Proposition 8.1 | VALID | support q ≤ t_j/16, p ∈ (¼,4)t_j; three identities (8.2), moments (8.3); telescoping sums (2)–(4); I₀ = I₁ = 0 for the forms in (2), (4), (5) recomputed; supports are in I = (2^{−6},2³) |
| Theorem 1.2, s > 1 | VALID | φ = 0 on (0,δ/2], = 1 on [2δ,∞); sign −ΣT_{ni}; Σ_{j,k} absolutely convergent because ν is finite; exponents: D_n·(D_nn^{𝖠−4a})^{1/2} summable for large a |

## Sections 9 and 10: read line by line, own derivation

| Statement | Result | What I checked |
|---|---|---|
| (9.1), Lemma 9.1 | VALID | dϱ dv = r dr dγ, ϱ^{s−1} = (r cos γ)^{s−1}, so ϱ^{s−1}dϱdv = (cos γ)^{s−1}r^{s′−1}dr dγ; (cos γ)^{s−1} integrable for s > 0; ‖k̄‖ ≤ 2; 4·2R = 8R; boundary part 4·2R+4R = 12R |
| Theorem 1.2, s ≤ 1 | VALID | K′ odd, C^M (g has compact support in (−1,1)), of order s′; growth 2Λ gives 4Λ²; the three ranges of |u|; |h−v| < |x−y| < R−|h| gives |v| < R; (1/R)∫₀^R max(τ,δ/2)^{−2s}dτ → 0; constants independent of R |
| Lemma 9.3 | VALID | ¾-inequality; μ(E′) ≤ C₁(𝖭/D)²μ(B); D_{k+1} ≥ 2D_k; |x_∞−x_k| ≤ (3/2)ρ_k, so B_k ⊂ B(x_∞,3ρ_k); atom of mass ≥ ∏(1−½4^{−k})μ(B) |
| Corollary 1.3 | VALID, up to the quoted T1 theorem (see "Quoted results") | testing condition (9.3) with Λ = C𝖭 |
| Lemma 10.1 | VALID | C₀; compactness on U₁₆; (10.1) at (y,4) and (0,4) gives y·∫∇ψ dν = 0; ν = c𝓗^k on W∩U₂, θ_ν(0,ρ) ~ ρ^{k−s} gives k = s; β_{ν_n}(0,1)² ≤ C(ν_n(B(0,32))+1)D² |
| Proposition 1.5 | VALID | ν_{x,t}: factors t^s; log 64; Lemma 2.2 with r = 16t |

## Quoted results (compared with the sources)

| Quotation in the paper | Source opened? | Result |
|---|---|---|
| Question of the source, p. 6 of arXiv:1612.04754 | yes | verbatim correct |
| [JNT18, Theorem 1.3] (i)–(iv), [Theorem 1.2] | yes | correct, including the two remarks in parentheses; but the source fixes d ≥ 2 (Issue 1) |
| [JNT18, Section 1.4] (ii) ⟹ (iii) | yes | correct |
| [JNT18, Theorems 1.1, 1.2] by compactness; [Theorem 3.1], [Theorem 3.2] | yes | correct: Σ D²I ≤ CΣ𝒮^A(Q), Σ β²D²I ≤ CΣ𝒮^A(Q) for all measures with sup D_μ(Q) < ∞ |
| [JNT18, Lemmas 4.2–4.4], φ-symmetric measures | yes | correct (Mattila–Preiss formula, growth lemma, growth at infinity) |
| [JNT18, Section 8], [Section 11] | yes | content correct; the name there is "cylinder blow-up argument", not "cylindrical blow-up" (Issue 4) |
| [CPT16] for θ(x,t)−θ(x,2t), s ∉ ℤ | yes | correct |
| [Tol17], s = 1, d = 2, corona decomposition | yes | correct (for measures with linear growth) |
| [JNRT20], s ∈ (d−1,d); [DT26], s = d−1 | yes | correct; for s = d−1 this is [DT26, Corollary 1.4], with norms ≤ C‖R_μ‖. Volume 321, no. 1634 confirmed |
| [GS19], [JN19, Appendix A] | abstract / as quoted in [JNT18, Theorems B, D] | correct |
| [Tol05, Theorem 4] | yes (author's version) | exact form that is needed: μ of growth degree n, (a) ⟺ (c) with ‖T_{μ,ε}χ_Q‖_{L²(μ|Q)} ≤ Cμ(Q)^{1/2} and the same for T*; here T* = −T. It is qualitative; for the bound C𝖭 see Issue 2 |
| [Tol01, Theorem 1.3] | yes (arXiv:math/0006039) | weakly bounded and T_ε1, T_ε*1 ∈ BMO_ρ(μ) uniformly ⟹ bounded; growth exponent n ∈ (0,d] real |
| [SFD, Section 2.3], verification of the hypotheses of [Tol01, Theorem 1.3] | yes | correct; read again: s ≤ 1 is not used; μ is divided by 𝖭, so the bound C𝖭 is linear in 𝖭 |
| [Mat95, Theorems 1.23, 2.12] | from memory | standard, correctly used |
| [NTV97], [NTV03] | not opened | only as the origin of the T1 theorem |

Own papers: [SFR, Definition 1.1, Theorem 1.2] (positive pairs: min(s,d−s) ≤ 14; d ≤ 58; s ∈ ℤ, d ≤ 59; s odd, d = 60): Sections 1.1 and 1.7 of the paper are correct. [SFR, Theorem 1.5] (for φ bounded, Borel, bounded support, φ ≥ 1 on [0,1), up to a multiple) and [SFR, Theorem 1.7]: quoted correctly. [SFR, Sections 8 and 9] = "Forms at one scale", "Two scales": correct. [SFD, Lemma 2.2, Sections 1.1 and 2.3]: correct. [JNT18, Lemma 2.4] (growth, G. David): correct.

Remark 9.2: derived again. φ₁ is the Abel inversion of φ in one variable; φ₁(r) = (1/π)∫₁² |φ′(y)|(y²−r²)^{−1/2}dy ≥ 1/(2π) on [0,1), so 2πφ₁ is admissible in [SFR]; the last component of the kernel of order s+1 is odd and gives only boundary terms of the size max(R−|h|,δ/2)^{−s}. The remark is correct.

## Issues

No fatal issue and no major issue. Two minor and five cosmetic ones; line numbers refer to the main.tex with the md5 above.

**Issue 1 (minor).** Section 1.1, line 74. The source fixes d ≥ 2 (first sentence of the introduction of [JNT18]); the paper allows d ≥ 1. Replace the sentence of line 74 by

```latex
Jaye, Nazarov and Tolsa \cite[Theorem~1.3]{JNT18} proved that the following conditions are equivalent if $\mu$ has no atoms. (There $d\ge2$. The case $d=1$ follows if one regards $\R$ as a line in $\R^2$: every kernel $K$ in (i) for $d=1$ is the restriction to this line of the kernel $K(|x|)\,g(\frac x{|x|})$ on $\R^2$, where $g\in C^\infty(S^1)$ is odd and $g(1,0)=1$.)
```

(Checked: this kernel is odd, smooth off 0, of the right size and equal to K on the line; (ii)–(iv) are the same for the line and the plane.)

**Issue 2 (minor).** Section 9.2, proof of Corollary 1.3, line 987. The bound C𝖭 for the norms is claimed, but [Tol05, Theorem 4] is a qualitative equivalence; the scaling argument is only in [SFD, Section 2.3]. After "In this form the theorem is stated in \cite[Theorem~4]{Tol05}." insert

```latex
(The bound is linear in $\mathsf N$ by scaling. If $\mathsf N=0$, then $\mu=0$. If $\mathsf N>0$, then the measure $\mu/\mathsf N$ has growth $C$ and satisfies \eqref{eq:testing} with $C$ in place of $C\,\mathsf N^2$. So the norms for $\mu/\mathsf N$ are at most $C$, and the norms for $\mu$ are $\mathsf N$ times as large.)
```

(Checked: ∫_Q|T(1_Qμ/𝖭)|²d(μ/𝖭) = 𝖭⁻³∫_Q|T(1_Qμ)|²dμ ≤ C𝖭⁻¹μ(Q). The constant in the T1 theorem depends only on d, s and the constants in its hypotheses.)

**Issue 3 (cosmetic).** Line 992: the outline of the PDF says "proof of Proposition 1.4", the proposition is 1.5. Replace

```latex
\texorpdfstring{\ref{prop:compare}}{1.4}   ->   \texorpdfstring{\ref{prop:compare}}{1.5}
```

**Issue 4 (cosmetic).** Section 1.5, line 169: the words in quotation marks are not those of the source (title of its Section 11: "The cylinder blow-up argument"). Replace

```latex
``cylindrical blow-up''   ->   ``cylinder blow-up argument''
```

**Issue 5 (cosmetic).** Lines 1063–1064: the reference `Kal17` (Kallenberg) is not cited in this version. Delete the entry (then 19 references; STATUS.md says 20).

**Issue 6 (cosmetic).** Section 10, line 994: the section is said to be independent of Sections 3–5 and 7–9, but the proof of Lemma 10.1 says "As in the proof of Lemma 3.1". Replace the first sentence by

```latex
This section uses only Section~\ref{s:avg}, Sections~\ref{ss:translation} and~\ref{ss:heights}, and once more the limit argument in the proof of Lemma~\ref{lem:limit}.
```

**Issue 7 (cosmetic).** Proof of Lemma 6.4, Step 2, line 607: the bound is on the ball B(0,2^i) of ℝ^d, the limit lives on V, and the cylinder over V∩B(0,2^i) is not contained in the ball. Replace "By lower semicontinuity the mean value" by

```latex
By lower semicontinuity (first on smaller balls; by \eqref{eq:height} the points with $|P^\perp y|\ge\kappa$ have $\nu_j$-measure $O(\kappa^{-2}\alpha_j^2)$, so they do not contribute in the limit) the mean value
```

## Optional improvements

1. Lines 886–898: the new cut-off `\phi` is printed next to `\ph` (= `\varphi`) of the square function; call it `\phi_\delta`.
2. Bibliography, Tol01: add `arXiv:math/0006039` (Section 1.8 says that such papers are quoted from the arXiv version; Theorem 1.3 has the same number there).
3. Line 167: "characterizes, for s=1 and d=2, *among the measures with linear growth* those for which the Cauchy transform is bounded".
4. Section 1.3: [JNT18, Theorem 3.1] is a sum over cubes; write `\cite[Theorem~3.1 and (2.3)]{JNT18}`, as in [SFR].
5. Section 1.3 and Section 10 use θ(x,t) = t^{−s}ν(B(x,t)), (1.13) the smooth θ_ν(x,ρ); one half-sentence in Section 1.8 would prevent a confusion.
6. Line 50 uses `\NoCaseChange`, which exists only in LaTeX kernels since June 2022; with an older installation the file stops with an error. `\providecommand{\NoCaseChange}[1]{#1}` before `\begin{document}` avoids this.

## Sheet (`problems/N058-…/problem.tex`, the version on the same commit)

Read: Statement, "Previous results", Theorem 4, Theorem 5 with its text, "Credits, novelty, and what remains open". It agrees with the paper. The quotation from pp. 5–6 and the quotation "a new direct proof" (p. 3) are verbatim. Theorem 5, (E), is stated with the additional term Λ²ν(ℝ^d), and the sheet says correctly that the second proof removes it. The ranges of pairs agree with [SFR, Theorem 1.2]. Remarks: (a) "Precise restatement": the source has d ≥ 2; write "Fix $d\ge2$ (as in the source) and $0<s<d$" or add the sentence of Issue 1. (b) After the two paper audits "draft, paper audit pending" in the list of papers has to be updated. Theorems 1–3 of the sheet and their proofs were not audited again.

## Formal points

First page and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgments sentence: exact. No other names of companies or products, no e-mail addresses, no "??" in the PDF, 22 pages. I compiled the paper and a copy with all replacement texts of Issues 1–7: both have 22 pages and no undefined references.

## Literature and novelty

Search on 29 December 2026 (web, arXiv; also the survey arXiv:2607.16457 of July 2026): no source with Theorem 1.4, with Theorem 1.1 for integers s, or with a proof of (iii) ⟹ (i) without the energies. The credits in Sections 1.1, 1.3 and 1.5 are fair. Section 1.4 states the weak point openly: for s ∉ ℤ the intermediate quantity is comparable to the Wolff energy, and the proof uses compactness.
