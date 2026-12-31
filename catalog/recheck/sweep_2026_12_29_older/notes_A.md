Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# Literature notes, batch A (older and other-field literature): N234 N129 N130 N131 N138 N134 N132 N133 N233

Started 08:05 PT, Tuesday 29 December 2026. First complete version: 09:15 PT; final version: 12:15 PT. "Read" means that I read the statement in the text of the paper; everything else is marked. "[own]" = my derivation, not checked by a second person.

| Problem | Open item in one sentence | Result | Citation |
|---|---|---|---|
| N234 | There is B(x) → 0 (x → 0+) with sup_I\|P\| ≤ e^{B(\|E\|)n+o(n)} sup_{I∖E}\|P\| for all n-term sums with real frequencies and all measurable E ⊂ I | NOTHING (near misses) | see block |
| N129 | A_∞ = 4, i.e. sup_I\|p\| ≤ ((4+o(1))\|I\|/\|J\|)^{n−1} sup_J\|p\| for all n-term sums with real frequencies and all intervals J ⊂ I | NOTHING on the constant; **missing credit** (A ≤ 2e is in print) and an older chain of results for measurable sets | Montgomery 1994, p. 89; Lawton 1983; Dobrowolski 2017; Akhtari–Vaaler 2019 |
| N130 | For some absolute C: if \|f\| and \|f̂\| have on ℝ₋ majorants in distribution Φ, Ψ with e^{Cab}(∫_a^∞Φ²+∫_b^∞Ψ²) → 0 along a sequence a,b → ∞, then f = 0 | NOTHING | see block |
| N131 | κ* = π: for every δ > 0, C(E,Σ) ≤ A_δ e^{(π+δ)\|E\|\|Σ\|} for all E, Σ of finite measure | NEAR MISS: a theorem from number theory gives κ* ≤ 8 log 2 = 5.55 (known so far: 10.59) | Akhtari–Vaaler, Int. J. Number Theory 15 (2019), Theorem 1.1 |
| N138 | ∫_{−1/2}^{1/2}\|Σa_j e(λ_j t)\|dt ≥ cΣ\|a_j\|/j for all complex a_j and all real λ_j with gaps ≥ 1 | NOTHING | see block |
| N134 | \|ĥ(N)\| ≤ Cⁿρ^ϑ for h ∈ H², ‖h‖ ≤ 1, ‖h‖_{L²(F)} ≤ ρ, \|F\| ≥ 1−δ, if at most n of the coefficients below N are nonzero | NOTHING for general heads; **missing credit** for heads in one block; one lead with text not seen | Beauzamy–Enflo 1985, Beauzamy 1986–1995; Bondon 2005 (not seen) |
| N132 | C(E,Λ₁∪Λ₂) ≤ F_R(μ(E)) for all E with μ(E) ≤ 1/2, if R(Λ_i) ≤ R | NOTHING in the literature; **own partial result** (Appendix A, needs an audit): yes for all E if Λ₁, Λ₂ have bounded Sidon constants (e.g. dissociate; not the B₂-sets of the sheet); yes for all Zygmund spectra if E is not rough | tools: Bourgain 1985, Theorem 2; Rudin; [N93]. New for the bibliography: Asmar–Montgomery-Smith 1993, Tsirelson 1975 |
| N133 | C(E,Λ) ≤ exp(B(R)/μ(E)^β) for one β < 2 and all measurable E, all Λ with R(Λ) ≤ R | NOTHING | see block |
| N233 | One F > 0 with ∫_E\|P\|² ≥ F(\|E\|)∫\|P\|² for all E and all P with spectrum in a random set of n^p elements, 1/2 < p < 1, with probability 0.99 for all n | NOTHING in the literature; **own partial result** (Appendix A, needs an audit): (D_β) holds for all β > 0, so β* = 0 and the answer is yes for polynomials with at most (log n)^{1/3} terms, for every p < 1 | Theorem 1 of Appendix A; Horn 1955 |

---

## N234. Turán's lemma when the exceptional set is small

**Theorems that would settle it (and who would care).**
1. *Learning of k-Fourier-sparse signals with outliers* (theoretical computer science): "‖x‖_{[0,T]} ≤ e^{o_ε(1)k}‖x‖_{[0,T]∖E} for every k-sparse x and every E of density ε" (adversarial outliers of small constant density).
2. *Real BCH codes / erasures, conditioning of row-deleted Vandermonde matrices* (coding, numerical linear algebra): for n arbitrary nodes on the unit circle and N = Cn rows, the smallest singular value stays ≥ e^{−B(δ)n} after deletion of any δn rows.
3. *Turán's power sums over index sets with holes* (number theory): |S₀| ≤ e^{B(δ)n+o(n)} max |S_k| over k ≤ Cn outside a set of at most δn indices.
4. *Remez inequality for all shift-invariant spaces of dimension n* (approximation theory).

**Searched** (web, arXiv, zbMATH, Crossref; English and Russian): outliers + Fourier-sparse; Remez + shift-invariant; erasures + BCH over ℂ; row-deleted Vandermonde; power sums with gaps in the index set; neravenstvo Remeza dlya eksponentsial'nykh summ; quasipolynomials.

**Opened.**
- X. Chen, A. De, *Reconstruction under outliers for Fourier-sparse functions* (arXiv:1907.04274), Theorem 8.1, Lemma 8.2: adversarial outliers of density < 1/2 are tolerated only if all coefficients are multiples of a fixed η. The lemma is Jensen's inequality for the lowest coefficient; it says nothing uniform in the coefficients. The introduction states that ρ ≥ 1/k adversarial outliers cannot be tolerated *for recovery*; this is no obstruction to the inequality of N234, which has the factor e^{Bn}.
- D. Kane, S. Karmalkar, E. Price (arXiv:1708.03257) and V. Guruswami, D. Zuckerman (FOCS 2016): outliers in every subinterval, but only for polynomials of degree d (algebraic or trigonometric of degree d), not for n terms.
- G. Halász 1983 contains more than Theorem 1 (which is on the sheet): the article "Turán theory" of the Encyclopedia of Mathematics quotes his bound for long ranges, m, n < N: max_{m<k≤m+N}|g(k)| ≥ (n/(4N^{3/2})) exp(−30n(1/log(N/n)+1/log(N/m))) min_l|b_1+…+b_l| (condition max|z_j| = 1, second main theorem). So long ranges make the rate tend to 0, but only for consecutive indices. Lorch and Russell (Lect. Notes Math. 1354 (1988), 169–177; zbMATH review read) have max_{m<ν≤m+kn}|g(ν)| ≥ |g(0)|(kn+1)^{−1/2}2^{−m−1}exp(−9n/(2(k+1))) for min|z_j| = 1. No holes in the index set in any of these.
- D. Batenkov, G. Goldman (arXiv:2107.09326), R. Shah, J. Urschel (arXiv:2604.15135): Vandermonde matrices with consecutive rows; no deletion of rows.
- O. Friedland, Y. Yomdin (arXiv:1107.0039): discrete sets E' through a "metric span"; the constant 316 stays.

**Second look (12:10 PT; approximation theory, degree instead of number of terms).**
- T. Erdélyi, P. Nevai, *Lower bounds for derivatives of polynomials and Remez type inequalities*, Trans. Amer. Math. Soc. 349 (1997), 4953–4972, Theorem 14 [read]; for exceptional sets of measure s < π/2 already T. Erdélyi, J. London Math. Soc. (2) 45 (1992), 255–264, Theorem 2 (quoted there): for generalized non-negative trigonometric polynomials f of degree N and A ⊂ 𝕋, |A| ≤ s: ‖f‖_∞ ≤ exp(cNs)‖f‖_{L^∞(𝕋∖A)}. This is exactly the form asked for in N234, with rate cs → 0, but N is the degree, not the number of terms. For an n-term trigonometric polynomial of degree D it gives only exp(cDs). Near miss of the same type as the learning-theory papers above.
- A. Brudnyi, Y. Yomdin, *Norming sets and related Remez-type inequalities*, J. Aust. Math. Soc. 100 (2016), 163–181, Section 3 [read]: Turán–Nazarov for fewnomials in several variables, constant (C|I|/|Z|)^m; no gain for small exceptional sets.

**Verdict.** NOTHING. No theorem was found in which the rate per term tends to 0 for general sets of small measure on an interval. In all other fields the exceptional set is an interval, or the bound is C^n.

## N129. Sharp constant in Turán's lemma

**Theorems that would settle it.**
1. A comparison theorem: among all sets of n real frequencies the extrapolation constant sup_I|p|/sup_J|p| is largest, up to e^{o(n)}, when all frequencies coincide (approximation theory; true for real exponents by Descartes systems, Borwein–Erdélyi).
2. The best constant in Turán's first main theorem for m+1 ≤ ν ≤ m+kn when m/n → ∞ and then k → ∞ (number theory; "longer ranges").
3. A sharp sublevel estimate μ{|p| ≤ y} ≤ (c+o(1))(y/‖p‖)^{1/(n−1)} for n-term polynomials (Mahler measure, "Lawton's theorem").
4. The optimal growth of superoscillating n-term sums (physics).

**Searched.** Turán, Halász, Makai, Dancs, Geijsel, Tijdeman; "best possible" + continuous version; Russian vocabulary (lemma Turana, tochnaya konstanta, kvazimnogochleny); Lawton's theorem; superoscillation; extrapolation constants of L-splines.

**Missing credit (text read or quoted exactly).**
- *A ≤ 2e is in print since 1994.* H. L. Montgomery, *Ten Lectures on the Interface between Analytic Number Theory and Harmonic Analysis*, CBMS 84 (1994), p. 89, Lemma 1: for T(x) = Σ_{n≤N}b_n e(λ_n x) with integers λ_n and a closed arc I of length L, max_𝕋|T| ≤ (2e/L)^{N−1}max_I|T|. (Read in his survey *Harmonic analysis as found in analytic number theory*, NATO ASI 2000, p. 282, https://nato-us.org/analysis2000/papers/montgomery.pdf, where it is derived from the first main theorem with the best constant; the page number of the book is quoted from J. Bell's notes on L^p norms of trigonometric polynomials, 2014.) The sheet calls A_∞ ≤ 2e an "elementary remark recorded in the project's openness check".
- *Measurable sets before 1993.* W. Lawton, *A problem of Boyd concerning geometric means of polynomials*, J. Number Theory 16 (1983), 356–362, Theorem 1: if P is monic with k ≥ 2 nonzero coefficients, then m{x ∈ [0,1): |P(e^{2πix})| < v} ≤ C_k v^{1/(k−1)}, C_k explicit by recursion. So for integer frequencies the exponent n−1 for arbitrary measurable sets (with the leading coefficient in place of the norm) is ten years older than [N93, Theorem 1.4].
- E. Dobrowolski, *A note on Lawton's theorem*, Canad. Math. Bull. 60 (2017), 484–489, Theorem 1.1: the same for all P with the height h in place of the leading coefficient, C_k = (k−1)(12√2/π)^{(k−2)/(k−1)}. (This was "Lawton's conjecture"; [N93, Theorem 1.4] had proved it with the constant 16e/π for all k. The number theory papers do not know Nazarov's theorem. For k = 3, 4 Dobrowolski's constants 4.65 and 9.24 are smaller than 16e/π = 13.84.)

**A sharp relative [read].** S. Akhtari, J. D. Vaaler, *Lower bounds for Mahler measure that depend on the number of monomials*, Int. J. Number Theory 15 (2019), 1425–1436, arXiv:1810.12413, Theorem 1.1 and Corollary 1.1: for f(t) = Σ_{j=0}^N c_j e(m_j t), m_0 < … < m_N integers, |c_j| ≤ C(N,j)·exp∫_𝕋log|f|. (Before: Dobrowolski, Smyth, Int. J. Number Theory 13 (2017), 1603–1610: max|c_j| ≤ 2^{N−1}M(f).) So the geometric mean over the full circle has the sharp Turán constant 2: Σ|c_j| ≤ 2^{n−1}exp∫log|f| for n terms, equality for (1+z)^{n−1}.
*Consequence [own, three lines].* For measurable E ⊂ 𝕋, ∫_𝕋log|f| ≤ μ(E)log sup_E|f| + (1−μ(E))log Σ|c_j|, hence
Σ|c_j| ≤ 2^{(n−1)/μ(E)} sup_E|f|.
This is better than [N93, Theorem 1.4], {16e/(πμ(E))}^{n−1}, for μ(E) > 0.155. It concerns integer frequencies and E ⊂ 𝕋 only; nothing follows for A_∞.

**Second look (12:10 PT; approximation theory).**
- *A_∞ ≤ 2e also in a textbook:* P. Borwein, T. Erdélyi, *Polynomials and Polynomial Inequalities*, Springer GTM 161 (1995), p. 297, E.6 b] (page quoted in the next paper, book not seen): |g(0)| ≤ (2e(α+β)/β)^n‖g‖_{[α,α+β]} for g(t) = Σ_{j≤n}a_je^{λ_jt} with Re λ_j ≥ 0.
- T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), 433–464, arXiv:1602.02315, Lemma 12.1 and Theorem 8.1 [read]: for n-term sums with real frequencies, |f′(0)| ≤ (max|λ_j|+2e(n+1))‖f‖_{[−1,1]}, called sharp "up to the factor 2e". The factor comes only from the lemma above, so N129 (in a form uniform in |I|/|J|) would give 4 there. The other results of the paper compare |f(0)| with norms on [0,1]; nothing on extrapolation.
- Where 2e comes from [own, verified numerically]: the sharp constant P_{m,n} = Σ_{j<n}C(m+j,j)2^j of Turán's first main theorem (Makai, de Bruijn) equals Σ_j|ℓ_j(0)| for polynomials of degree n−1 at the nodes m+1,…,m+n. So it is attained when all z_j coalesce. 2e is the growth for n equally spaced points, 4 the growth for intervals, both already for polynomials.

**Verdict.** NOTHING for A_∞ (4 ≤ A_∞ ≤ 2e stays). The credit lines above should go to the sheet.

## N131. The exponent for two sets of finite measure

**Theorems that would settle it.**
1. "Two intervals maximize ‖P_ΣP_E‖ among all pairs of given measures" (time–frequency analysis, Donoho–Stark for two sets; quantum mechanics, joint localization).
2. The sharp Remez inequality for sparse trigonometric polynomials: sup_𝕋|p| ≤ e^{(π/2+o(1))nα}sup_{𝕋∖F}|p|, |F| = α → 0, for all n-term p with integer frequencies (approximation theory; for full spectra it is Tikhonov–Yuditskii).
3. A sharp bound for the condition number of all submatrices F_{S,T} of the Fourier matrix of prime order (numerical analysis).

**Searched.** Donoho–Stark, two sets, rearrangement, submatrices of the DFT, multiband signals, union of intervals, Mahler measure of sparse polynomials; follow-ups of Abreu–Speckbacher until December 2026.

**New bound from another field [own derivation; the cited theorem is read].** κ* ≤ 8 log 2 = 5.545… (the sheet has κ* < 10.6).
*Derivation.* Nazarov's proof of [N93, Theorem 2.2] uses his Turán lemma for the circle only through Σ|c_k| ≤ K^{n−1}sup_{F}|p| for n-term p with integer frequencies and |F| ≥ 1−α, and gives the exponent inf_α (2/α)log K; with K = 16e/(π(1−α)) this is his w = 10.589 at α = 0.811. By the consequence of Akhtari–Vaaler in the block N129 one can take K = 2^{1/(1−α)}, and inf_α 2log 2/(α(1−α)) = 8 log 2 at α = 1/2. In detail: let f be supported in E, scaled to |E| = α/(1+η), let ε² = ∫_{ℝ∖Σ}|f̂|², fix s₀ ∈ Σ, and let g_v(x) = Σ_k f(v(x+k))e^{−2πis₀v(x+k)}, v uniform in [1,1+η]. Then g_v = 0 on a set of measure ≥ 1−α, |ĝ_v(0)| = |f̂(s₀)|/v, and for some v at most (1+Cη)|Σ|+C_η of the frequencies m have s₀+m/v ∈ Σ, while the others have ℓ² norm ≤ C_ηε. So the part p of g_v with the first kind of frequencies is ≤ C_ηε on a set of measure ≥ 1−α−η, and |f̂(s₀)| ≤ C_η 2^{(1+Cη)|Σ|/(1−α−η)}ε. Integrate over s₀ ∈ Σ.
Numerical check of the inequality Σ|c_j| ≤ 2^{(n−1)/μ(E)}sup_E|p| on random sparse polynomials: consistent.
*The same improvement* applies to [N93, Corollary 2.3] (two-sided decay in distribution, sheets N130 and N134): exponent 66 → 5.55+δ, so the threshold 33 for B^{1/p}B'^{1/p'} becomes 2.78. It is only a constant, so not a hit in the sense of the brief; but it halves the gap [π, 10.6).

**Near misses.**
- R. Shah, J. Urschel, *On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices*, arXiv:2604.15135v3 (April 2026), Corollaries 1.2, 1.3 [read]: for F_{S,T} with T contiguous and S arbitrary, log κ(F_{S,T}) ≤ (2N/π)∫_0^{απ/2}log cot φ dφ ± O(log α(1−α)), α = max(|S|,|T|)/N, sharp for two contiguous sets with |S| = |T|. So "two intervals are the worst case" on the level of exponents, on ℤ_N, if one set is an interval. They omit two general sets on purpose (for composite N there are singular submatrices). Earlier: A. Barnett, SIAM Rev. 2022, lower bound exp((π/2)(min(p,q)−pq/N)). Fails for N131: one set must be an interval.
- H. L. Montgomery, *A note on rearrangements of Fourier coefficients*, Ann. Inst. Fourier 26 (1976), and Ph. Jaming, Ann. Inst. Fourier 61 (2011) (known to the project): ∫_E|f|² ≤ 5∫_{E*}|f*|² for all E and all spectra. The factor 5 makes it useless near concentration 1. O. Baeza-Guasch, arXiv:2307.04558v2 (August 2026): constant 1 if the set lies in one period ("no aliasing", WD ≤ 1).
- L. Gomez, H. Huber, A. Mayeli, arXiv:2610.32082: explicit eigenvalue bounds for unions of ν/2 frequency bands, rate π²/(ν log 4N), far from sharp. J. A. Hogan, S. Izu, J. D. Lakey (multiband signals, 2009–2013): numerics and limits of large separation only.
- J.-Y. Lin et al., *Confidence uncertainty*, Phys. Lett. A 592 (2026) 131943, arXiv:2605.04484: two arbitrary sets, but with the trivial bound ‖P_ΣP_E‖² ≤ |E||Σ|; the sharp (prolate) bound only for intervals.

**Verdict.** NEAR MISS (κ* ∈ [π, 5.55]). The value κ* = π for two general sets was not found.

## N130. One-sided decay in distribution (both functions on a half-line)

**Theorems that would settle it.**
1. A quantitative form of Nazarov's one-sided Amrein–Berthier theorem: for fixed f ≠ 0 the numbers inf{∫_{ℝ₋∖E}|f|²+∫_{ℝ₋∖Σ}|f̂|² : |E| ≤ a, |Σ| ≤ b} are ≥ e^{−Cab} for large a, b (harmonic analysis; annihilating pairs of the form half-line ∪ set of finite measure).
2. A Cartwright–Levinson–Beurling theorem in which the one-sided majorant is replaced by its distribution function (quasi-analyticity; Khinchin–Ostrowski property).
3. A lower bound for the joint probability of position in E ⊂ (−∞,0) and momentum in Σ ⊂ (−∞,0) outside small sets (quantum mechanics: quarter-plane localization, backflow, pairs of half-line projections).

**Searched.** English and Russian: one-sided uncertainty principle, half-line, semi-axis, finite measure, annihilating pairs; Logvinenko, Kargaev, Volberg, Khabibullin, Havin–Jöricke; quantum backflow, Bracken–Melloy operator, projections on half-lines; Malman and Limani 2023–2026.

**Opened.**
- A. Limani, *The uncertainty principle in harmonic analysis, lecture notes* (arXiv:2604.24900, April 2026): Section 4 quotes Nazarov's C e^{C|E||F|}; the one-sided statements (Theorem 5.8, Theorem 5.9 of Beurling, Section 5.4) assume a pointwise or tail majorant on the half-line. Nothing in distribution.
- B. Malman, *A critical majorant for the Khinchin–Ostrowski property* (arXiv:2506.06911): one-sided decay of Taylor coefficients against sets of positive measure; tail conditions.
- A. Limani, T. Persson (arXiv:2603.08482, abstract only): sets that carry measures with fast one-sided decay but no measure with ℓ^q coefficients. It shows that one-sided conditions are much weaker than two-sided ones; no contact with majorants in distribution.
- A. M. Berthier, J. M. Jauch, *A theorem on the support of functions in L²(ℝ) and of their Fourier transforms*, Lett. Math. Phys. 1 (1975/76), 93–98 (statement read): if A and B are **semi-bounded** sets of finite measure, then supp f ⊂ A and supp f̂ ⊂ B imply f = 0. This is the first form of the Amrein–Berthier theorem, one year before it. The sets themselves have finite measure, so it is weaker than Nazarov's one-sided theorem (finite measure of the intersections with ℝ₋ only).
- P. Kargaev, A. Volberg, Indiana Univ. Math. J. 41 (1992), 1143–1164 (review read): supports with many gaps; an interval in the complement of the spectrum is assumed.

**Constants.** By the remark in the block N131 the two-sided statement [N93, Corollary 2.3], recalled on the sheet, holds with e^{−(8 log 2+δ)ab} in place of e^{−66ab}.

**Verdict.** NOTHING.

## N138. The McGehee–Pigno–Smith inequality on an interval of length 1

**Theorems that would settle it.**
1. A Hardy inequality for the Paley–Wiener space at the critical density: for every 1-separated (λ_j) there is F ∈ L^∞(−½,½), ‖F‖ ≤ C, with F̂(λ_j) = u_j/j (|u_j| = 1) up to an error ≤ 1/(2j) (sampling and interpolation; Beurling's interpolation problem at the critical density).
2. An Ingham inequality at the critical time with a weaker weighted norm on the coefficients (control theory: observability at T = 2π/γ with loss).
3. A two-sided Hardy inequality for systems e^{i(n+α sgn n)t} with jumps of the phase (Russian school: Moiseev, Sedletskii; basis properties at the critical shift ¼).

**Searched.** English and Russian; Ingham at the critical time, weighted Ingham inequalities, Haraux, Komornik–Loreti, Mehrenberger; Hardy–Littlewood and Hardy inequalities for nonharmonic series (Sedletskii, *Nonharmonic analysis*, 2003); Littlewood's conjecture for real frequencies; sampling and interpolation in L^p_π, p ≤ 1 (Flornes); Dirichlet polynomials.

**Opened or checked.**
- K. M. Dyakonov, *Generalized Hardy inequalities and pseudocontinuable functions*, Ark. Mat. 34 (1996), 231–244 (abstract read): Σ|f̂(n_k)|/k ≤ C‖f‖₁ on H¹ holds exactly under a regularity condition on (n_k); integer frequencies, one-sided spectrum.
- I. Klemes, *A note on Hardy's inequality*, Canad. Math. Bull. 36 (1993), 442–448 (abstract read): a two-sided inequality from the proof of Littlewood's conjecture (dyadic ℓ² block norms of the positive coefficients are bounded by ‖f‖₁ plus the same quantity for the negative ones). The 1-periodic extension of f·φ, φ a cutoff on [−½,½], has integer frequencies, so one could try to apply it; but every block of ½+ℤ then spreads over all of ℤ with weights 1/|k|², and nothing better than the known loss at one junction comes out.
- S. Hudson, M. Leckband (1992), P. Jaming, K. Kellay, C. Saba (on the sheet): T = ∞, T > 1.
- Control theory at the critical time (Haraux, Mehrenberger, Baiocchi–Komornik–Loreti; surveys of Komornik and Zuazua): only L² statements; at T = 2π/γ the lower bound fails for λ_n = n ± ¼ and holds in special cases.

**Second look (12:05 PT; interpolation vocabulary).** Searched for the dual form (bounded functions with spectrum in an interval of length 1 that take values of size 1/j at a 1-separated sequence; Bernstein spaces, critical density): only density theorems (Beurling, Landau), nothing at the critical density with weights 1/j. MathOverflow 136717 (2013), answer by M. Lewko: quotes Nazarov's inequality for intervals longer than 1 only. M. Sababheh, J. Contemp. Math. Anal. 50 (2015) (known to the project): functions on ℝ.

**Verdict.** NOTHING. T = 1 is still called open in the surveys found.

## N134. Semi-one-sided uniqueness without the logarithm

**Theorems that would settle it.**
1. *Prediction theory:* if n observations at arbitrary places of the infinite past are missing, the one-step prediction error grows at most by C^n·(entropy factor), uniformly in the pattern ("worst pattern = the last n observations").
2. *Coefficient problems:* a Rogosinski-type inequality for bounded functions without zeros in which n coefficients at arbitrary places are prescribed to vanish (sheet, (9)(b)).
3. *Mahler measure:* |ĥ(N)| ≤ C^n exp(ϑ∫log|h|) for power series with n terms below z^N and arbitrary terms above it.
4. *Pseudocontinuation:* a quantitative theorem for functions in H²+span{z^{−k}: k ∈ K} on sets of positive measure.

**Searched.** Prediction with missing observations (Bondon, Pourahmadi, Cheng, Miamee, Kasahara, Inoue, Moklyachuk); Mahler measure and number of monomials; concentration at low degrees; pseudocontinuation, Privalov spectra; outer functions with small coefficients; Bernstein-type inequalities in H^p.

**Missing credit: heads in one block next to N.** The case K = {1,…,n} of the lemma, |ĥ(N)| ≤ C^nρ^ϑ, is the "generalized Jensen inequality for functions with concentration at low degrees":
- B. Beauzamy, P. Enflo, *Estimations de produits de polynômes*, J. Number Theory 21 (1985), 390–412 (as quoted in the papers below): if Σ_{j≤k}|a_j| ≥ dΣ|a_j|, then ∫log|P| − log Σ|a_j| ≥ C(d,k), independent of the degree.
- B. Beauzamy, Numer. Math. 49 (1986), 221–225; J. Math. Anal. Appl. 145 (1990), 137–144 (k = 1, sharp: ½∫log(|f|/‖f‖_∞)dθ/2π ≥ c with e^c(1−2c) = d; review read); J. Reine Angew. Math. 433 (1992), 1–44, http://www.scmsa.eu/BB_Publications/BB_H2_Estimates.pdf [read: H² version; Theorem 3.1 bounds the measure of {|f| < ε}, so it is exactly a statement about small values on large sets].
- A. K. Rigler, S. Y. Trimble, R. S. Varga, Rocky Mountain J. Math. 19 (1989), 353–373: C(d,k) as an extremal problem over bounded analytic functions. S. Radenović, Publ. Elektrotehn. Fak. Ser. Mat. 5 (1994), 9–12 (review read): C(1,k) ≥ −2k, C(d,k) ≥ −2k(1+o(1)).
- B. Beauzamy, *A generalized Jensen's inequality for bounded analytic functions*, Illinois J. Math. 39 (1995), 196–203 [statement read]: ‖f‖_∞ = 1 implies ∫log|f| ≥ (1+r)/(1−r)·log max_{|z|=r}|f| for 0 ≤ r < 1, sharp for every r; so ∫log|f| ≥ max_r (1+r)/(1−r)·log(dr^k) if (Σ_{j≤k}|a_j|²)^{1/2} ≥ d. This is the argument by which the sheet removes a block of head terms ("Cauchy's estimate on the circle of radius ½"). None of these papers treats gaps: "concentration" always means the first k+1 coefficients.

**A sharp relative with gaps [read].** Akhtari–Vaaler 2019 (block N129): for a polynomial h with n terms below z^N and T terms above it, |ĥ(N)| ≤ C(n+T, n)·exp∫log|h|, sharp, for arbitrary positions. So the missing lemma holds for every head if h has at most A(n+log(1/ρ)) terms above N [own, two lines: exp∫log|h| ≤ √2ρ^{|F|}, and C(n+T,n) ≤ (e(n+T)/n)^n]. This is the polynomial form of [N93, Lemma 2.5]. It gives no new case of N134: there the terms above N are not restricted, and with few of them one is in the two-sided situation. The proof (Mahler's M(P') ≤ deg P·M(P), applied from both ends) needs a finite degree; this is where the factor log(1/G) comes from.

**Lead, text not seen.** P. Bondon, *Influence of missing values on the prediction of a stationary time series*, J. Time Ser. Anal. 26 (2005), 519–525. Abstract: "simple bounds for the prediction error variance" for missing values; behind a paywall, no copy found. To be checked: whether the upper bound depends on the number n of missing values only. (Unlikely: for a fixed spectral density the pattern K = {d,…,nd} costs more than {1,…,n} if d > n and the density has period 1/d.)

**Verdict.** NOTHING for general heads.

## N132. Zygmund's theorem for a union of two spectra

**Theorems that would settle it (for μ(E) ≤ ½).**
1. A Zygmund theorem for all Sidon sets with constants that depend only on the Sidon constant and on μ(E) (harmonic analysis on groups; would settle unions of two independent sets, which are Sidon sets with an absolute constant).
2. The uniform form of Mikheev's theorem: for Λ(p)-sets, p > 2, C(E,Λ) depends only on μ(E) and the Λ(p)-constant.
3. A stable form of Piccard's theorem (two finite sets of integers with distinct differences and the same difference set are congruent): see the lead below.
4. Dimension-free small-ball estimates for polynomials on 𝕋^t whose exponents form two independent sets (probability; anti-concentration for Steinhaus sums).

**Searched.** Sidon sets + small ball / positive measure; strict 2-associatedness; uniformizable Λ(2); Mikheev (English, Russian); anti-concentration on tori; phase retrieval with collision-free supports; Golomb rulers; topological Sidon sets.

**Opened (not on the sheet).**
- N. Asmar, S. Montgomery-Smith, *On the distribution of Sidon series*, Ark. Mat. 31 (1993), 13–26, arXiv:math/9201235, Theorem 1.3 [read]: c^{−1}P(‖Σa_nr_n‖ ≥ cα) ≤ μ(‖Σa_nγ_n‖ ≥ α) ≤ cP(‖Σa_nr_n‖ ≥ α/c) for Banach-valued a_n, c depending on the Sidon constant only. Near miss for theorem 1: the factor c^{−1} on the left allows |f| to be small on a set of measure 1−c^{−1}, so sets E of small measure are not reached.
- A. H. Fan, Y. P. Zhang, *Local inequalities for Sidon sums and their applications*, Acta Math. Sci. 25B (2005), 305–316 (review read): Khinchin–Kahane inequalities on every compact set K (Sidon sets "of the first kind") or on K with interior points; the constants depend on K, not on |K| only. The source is M. Déchamps-Gondim, *Ensembles de Sidon topologiques*, Ann. Inst. Fourier 22 (1972), 51–79.
- B. S. Tsirelson, Teor. Veroyatn. Primen. 20 (1975), 652–655 (abstract read): for a Hadamard sequence (real frequencies) and a set A of positive measure there is one function F, ∫e^{αF} < ∞, with |f| ≤ F a.e. for all f with this spectrum and |f| ≤ 1 on A. Uniform in f, but F depends on A. Belongs to the previous results of N132, N133 and N128.
- H. Queffélec, M. Queffélec, *Diophantine approximation and coboundary equations*, HAL hal-04431858 (2024), Lemma 3.1 [read]: for Λ(p)-sets, p > 2, C(E,Λ) is bounded by a function of the Λ(p)-constant for μ(E) ≥ b, b close to 1 depending on the same constant. This is the trivial range (Hölder).
- K. E. Hare, *The support of a function with thin spectrum*, Colloq. Math. 67 (1994), 147–154, Theorem 1 [read]: sets without parallelepipeds of arbitrarily large dimension are strictly 2-associated with every non-empty open set (G connected). Nothing new for N132: only open sets, constants depend on the set and on Λ, and for Λ(4)-sets the statement for all sets of positive measure is Mikheev's (sheet).
- K. Hare 1988, J. Fournier 1987 (known): constants depend on E.

**Lead for the constructors (torsion-freeness).** The obstruction of the sheet and of the second sweep (L7) lives in groups with torsion. The known rigidity theorem that separates ℤ from finite groups is Piccard's: two Golomb rulers with the same difference set are congruent, except for one family with 6 marks (S. Piccard 1939; G. S. Bloom, J. Combin. Theory A 22 (1977), 378–379; A. Bekir, S. W. Golomb, IEEE Trans. Inform. Theory 53 (2007), 2864–2867), while perfect difference sets violate it in cyclic groups. Weighted form: J. Ranieri et al., arXiv:1308.3058 (phase retrieval, collision-free supports). In the exact case g₁ = −g₂ on 𝕋 the two spectra are homometric, and this is what one would need approximately, on a set E. No stability version was found.
A remark in the same direction [own, unchecked]: for 0 ≤ w ≤ 1 let H = Σ|ŵ(r)|e_r and X = P_{Λ₂}M_wP_{Λ₁}, Λ₁∩Λ₂ = ∅. The off-diagonal part O of X*X satisfies ‖O‖²_HS ≤ R(1+‖H‖₄⁴): in Σ_{λ≠λ'}|Σ_μ conj ŵ(μ−λ')ŵ(μ−λ)|² every quadruple (a,b,c,b+c−a) of values μ−λ', μ−λ, μ'−λ' occurs at most R times. So only the diagonal, that is, the mass of |ŵ|² on Λ₂−λ, can produce many bad directions as long as ‖H‖₄ is bounded.

**Two examples that limit possible proofs [own; checked numerically for q = 103].** (1) *Large torsion does not help.* In F_q², q prime, take f(a,b) = q^{−1/2}Σ_{x≠0}(x/q)e_q(ax+b/x) (Salié sum). Its spectrum {(x,1/x)} has R = 2, ‖f‖₂² = 1−1/q, but f = 0 whenever ab is a non-residue, that is, on almost half of the group. So even for **one** Zygmund spectrum the uniform theorem fails in groups whose only torsion is of order q → ∞. A proof for ℤ must use small shifts, not only "no small torsion" (in particular, an ultraproduct argument that uses only that the limit group is torsion-free cannot work). (2) *Popular differences are not the only obstruction.* In F_q^k let a_i(x) = (x, λ_ix²a+t_ixb+c_i), b_i(y) = (y, μ_iy²a+t_i'yb+c_i) with a, b, c_1, c_2, … independent, λ_i = 1−t_i²/τ, μ_i = λ_iτ/t_i², t_i' = τ/t_i, and t_i ≠ 0, t_i² ≠ τ distinct. Then Λ₁ = {a_i(x)}, Λ₂ = {b_i(y)} have R = 1, no difference λ₂−λ₁ is popular, but one unimodular g (a chirp with all |ĝ| ≤ 1/q) maps the q−3 orthogonal functions A_i = q^{−1/2}Σ_xe_{a_i(x)} to B_i = ±q^{−1/2}Σ_ye_{b_i(y)}. So the count in `targets/zygmund-union-2/NOTE_below_half.md`, Section 5, is false in these groups if σ is replaced by a unimodular function. (Over number fields the same family of frequencies does not work: the condition at the primes above 2 fails.)

**Own partial results (unchecked), Appendix A:** Theorem 1: a uniform Zygmund theorem for all sets with bounded Sidon constant S (Σ|f̂| ≤ S‖f‖_∞), with constants that depend only on S and on μ(E) (this is theorem 1 of the list above; it answers N132 for two dissociate or Hadamard spectra and all E, but **not** for two B₂-sets, which the sheet calls "Sidon sets"). Theorem 2: N132 for all Zygmund spectra and all sets E whose indicator is approximated by functions φ with bounded ‖Σ|φ̂(r)|e_r‖_q, for example level sets of lacunary sums. What is missing for N132 in general: spectra that are only Λ(4), together with rough sets E. Appendix B: the test case (B₂-set and R ≤ 2) and the mixed case reduce to rough sets; normal form of a counterexample (two ℓ²-valued functions of constant length with different spectra that coincide on a set of positive measure; some cross difference must have ≥ mN/4 representations); the obstruction (missing flow invariance between the scales L and √L); a necessary condition for a counterexample (B4: the diffuse part is not conditionally Gaussian given the popular differences).

**Verdict.** NOTHING in the literature; two older papers for the bibliography, one lead; two partial results of my own that need an audit.

## N133. The power of 1/μ(E) in Zygmund's theorem

**Theorems that would settle it.**
1. A bound C(E,Λ) ≤ exp(B/μ(E)^β), β < 2, for B₂-type sets (R bounded); or for all sets with at most C√N elements in every interval of length N (quasi-analyticity: Mandelbrojt's theorem for measurable sets instead of arcs).
2. log-integrability of order s > ½, uniformly, for functions with such spectra (Mahler measure, nodal sets of toral eigenfunctions).
3. A lower bound: spectra with R bounded and sets E with C(E,Λ) ≥ exp(c/μ(E)^{1+c}).

**Searched.** B₂ sequences + log-integrability; Mandelbrojt, Turán, Hirschman–Jenkins, lacunary quasi-analyticity; sublevel sets; Mahler measure of lacunary polynomials; Sartori, Nishry, Sodin.

**Opened.** Nothing treats B₂-type spectra beyond the papers on the sheet. W. Lawton, arXiv:1904.09373 (2019): sublevel sets for n+1 real frequencies, exponent 1/n, no use of the arithmetic of the spectrum. Tsirelson 1975 (block N132): Hadamard gaps, ∫e^{αF} < ∞ for the uniform upper function.

**Verdict.** NOTHING.

## N233. Random spectra with n^p elements

**Theorems that would settle it.**
1. *Frames:* a random harmonic frame (n^p random rows of the n×n Fourier matrix) is numerically erasure-robust for every erasure rate 1−m < 1 (this is an exact reformulation, noted in `targets/random-sparse-zygmund-4/SKETCH.md` (a9)).
2. *Phase retrieval:* the strong complement property for such frames at every level.
3. *Subspaces of ℓ₂^n:* the span of n^p random characters is "spread": every unit vector has at least (1−m)n coordinates ≥ F(m)/√n (Kashin-type decompositions, error correction over the reals).
4. A uniform Zygmund theorem for Λ(q)-sets, q > 2 (would follow from theorem 2 of the block N132).

**Searched.** Erasure-robust frames (Fickus–Mixon, Wang, Fickus–Jasper–Mixon–Peterson), strong complement property, strong restricted isometry (Voroninski–Xu), spread subspaces (Guruswami–Lee–Wigderson), Kashin splittings for bounded orthonormal systems (Talagrand 1998; Guédon–Mendelson–Pajor–Tomczak-Jaegermann 2007, 2008), majorant property for random sets (Mockenhaupt–Schlag 2008), small-ball method.

**Opened.**
- Y. Wang, *Random matrices and erasure robust frames*, arXiv:1403.5969, Theorem 1.1 [read]: Gaussian n×N frames, every erasure rate up to 1−n/N; union bound over the patterns, needs independent rows. M. Fickus, D. Mixon, arXiv:1202.4525: Gaussian frames up to about 15 % erasures; difference-set frames through coherence. No result for random Fourier frames.
- arXiv:2611.06736 (November 2026; smallest singular values of all row submatrices, phase retrieval): i.i.d. entries.
- Talagrand; Guédon et al.: L¹–L² equivalence on the whole index set for a chosen subset of characters, with logarithmic loss; nothing about arbitrary subsets of the coordinates.

**Own partial result (unchecked):** Theorem 1 of Appendix A gives (D_β) for all β > 0, so β* = 0 in item (ix) of the sheet: for polynomials with at most (log n)^{1/3} terms the answer is yes for every p < 1.

**Verdict.** NOTHING in the literature. In all these fields "for every subset of rows" is proved by a union bound, which needs independent rows.

---

# Appendix A. Uniform Zygmund theorems for Sidon sets, and for all Zygmund spectra if E is not rough [own proofs, unchecked; not literature]

G is a compact connected abelian group (𝕋, 𝕋^t, …), Γ its (torsion-free) dual, L²_Λ = {f ∈ L²(G) : spec f ⊂ Λ}. For φ ∈ L² let H_φ = Σ_r|φ̂(r)|e_r. If 0 ≤ a_r ≤ b_r for all r, then ‖Σa_re_r‖_{2n} ≤ ‖Σb_re_r‖_{2n}; hence ‖φ‖_{2n} ≤ ‖H_φ‖_{2n} and ‖H_{φψ}‖_{2n} ≤ ‖H_φ‖_{4n}‖H_ψ‖_{4n}.

**Terminology.** Here a *Sidon set* is a set with finite Sidon constant: Σ|f̂| ≤ S‖f‖_∞ for all polynomials f with spec f ⊂ Λ. The sheet N132 calls the sets with R(Λ) ≤ 1 (B₂-sets) Sidon sets. That is a different and much larger class: a B₂-set can have about √N elements in [1,N], a set with Sidon constant ≤ S has at most C_S·log N. So Theorem 1 does **not** settle "the smallest open case" of the sheet (two B₂-sets) nor its test case.

**Theorem 1.** For every S there is ω_S(η) → 0 (η → 0) such that μ{|f| ≤ η‖f‖₂} ≤ ω_S(η) for every G, every Sidon set Λ ⊂ Γ with Sidon constant ≤ S and every f ∈ L²_Λ. Equivalently, C(E,Λ) ≤ F(S,μ(E)) for all E of positive measure. The same holds for unions of k Sidon sets with constants ≤ S (F then depends also on k).

**Theorem 2.** For a function A(η,q) let 𝓔(A) be the class of all E ⊂ G such that for all η > 0 and even q some φ has ‖1_E−φ‖_q ≤ η, ‖H_φ‖_q ≤ A(η,q). Then C(E,Λ₁∪…∪Λ_k) ≤ F(k,R,A,μ(E)) for all E ∈ 𝓔(A) and all Λ_j with R(Λ_j) ≤ R.

*Consequences.*
(1) **N132** has a positive answer for all E if both spectra have bounded Sidon constants, for example dissociate, quasi-independent, independent or Hadamard sets (ratio ≥ q). This is the statement named as missing in `targets/zygmund-union-2/NOTE_below_half.md`, Section 4 ("a uniform Zygmund theorem for Sidon sets … would suffice").
(2) **(D_β)** of the sheet N233 holds for every β > 0: by Horn's theorem M is a union of ⌈1/β⌉ linearly independent (so quasi-independent) sets. So β* = 0, and by item (ix) of the sheet, for every p < 1, with probability → 1, the inequality of **N233** holds for all E and all P with spectrum in A_n and at most (log n)^{1/3} terms.
(3) For N132 there remain sets E that are "rough", i.e. in no class 𝓔(A). Unions of ≤ k arcs and their dilates lie in one class (known, sheet); so do the level sets {Σ_jc_jcos(2πλ_jx+φ_j) > s}, Σ|c_j|² = 1, (λ_j) Hadamard with ratio ≥ 3, uniformly in c, φ, s, λ (φ = a polynomial of the sum; μ{|S−s| ≤ δ} → 0 uniformly by [N93, Theorem 3.6]).
(4) For N127, part (i): uniform estimates in μ(E), without a rate, for all Sidon sets.

**Tools.**
(K1) Rudin: ‖f‖_q ≤ C₀S√q‖f‖₂ for f ∈ L²_Λ, q ≥ 2. For unions of k sets: C₀S√(kq).
(K2) J. Bourgain, *Sidon sets and Riesz products*, Ann. Inst. Fourier 35 (1985), 137–148, the Theorem of Section 2, (1) ⇒ (4) [text seen; also in arXiv:0709.4386, §4, condition (CB)]: there is δ = δ(S) > 0 such that every finitely supported measure p ≥ 0 on Λ has a quasi-independent D ⊂ Λ with p(D) ≥ δp(Λ). (For a union of k Sidon sets apply this to the part of largest mass; δ is replaced by δ/k.) The constant depends on S only (explicit in arXiv:0709.4386; or: if finite sets Λ_n with constants ≤ S had δ_n → 0, place them in different coordinates of ⊕Γ_n; the union is Sidon with constant ≤ πS). In a torsion-free group a quasi-independent set D has R(D) ≤ 2.
(K3) Nazarov's Turán lemma: ∫_E|P|² ≥ c_n(m)‖P‖₂² for all trigonometric polynomials P with n terms on G, if μ(E) ≥ m. (From 𝕋 to G by restriction to one-dimensional closed subgroups on which the n frequencies stay distinct.)
(K4) If V+B ⊂ Λ with V infinite, then |B| ≤ n(S) := C₁S². *Proof.* Choose v_1,…,v_M ∈ V with v_i−v_j ∉ B−B for i ≠ j, and put Q = Σ_{b∈B}e_b, F = Q·Σ_ie_{v_i}. Then ‖F‖₂² = M|B|. Counting only the solutions of Σ_k(v_{i_k}+b_k) = Σ_k(v_{j_k}+b'_k) in which the i_k are distinct and (j_k) is a permutation of (i_k) gives ∫|F|^{2s} ≥ s!·M(M−1)…(M−s+1)·∫|Q|^{2s}. With (K1) and M → ∞: ‖Q‖_{2s} ≤ C₂S|B|^{1/2}. The set {Re e_b ≥ ½ for all b ∈ B} has measure ≥ 6^{−|B|} (cover a closed subgroup of 𝕋^B by 6^{|B|} cubes). For s = |B| this gives ½·6^{−1/2}|B| ≤ C₂S|B|^{1/2}. ∎

**Proof of Theorem 1.** *Step 0 (limit object).* If it fails, there are G_n, Λ_n (constants ≤ S), polynomials f_n ∈ L²_{Λ_n} with ‖f_n‖₂ = 1, μ{|f_n| ≤ 1/n} ≥ m > 0. Take ultraproducts: the internal group *G, internal Λ, Loeb probability space X of *G, on which *G acts by measure-preserving translations; °φ denotes the standard part of an internal function φ. Let 𝒮 = {°φ : φ internal polynomial, spec φ ⊂ Λ, ‖φ‖₂ finite}. By (K1) 𝒮 ⊂ ∩_qL^q(X) and ‖°φ‖_q = °‖φ‖_q. We get f ∈ 𝒮, ‖f‖₂ = 1, with Z(f) = {f = 0}, m ≤ μ(Z(f)) < 1. We show that no f ∈ 𝒮∖{0} has μ(Z(f)) > 0.
Call E ⊂ X *approximable* if for all standard η > 0 and even q there is an internal polynomial φ with ‖1_E−°φ‖_q ≤ η and ‖H_φ‖_{2q} finite. Approximable sets are closed under complements, finite intersections (products φψ), translations by *G (|φ̂| does not change) and limits in measure; so they form a σ-algebra.

*Step 1: Z(f) is approximable.* Let f = °φ_0. Since spec H_{φ_0} ⊂ Λ, all ‖H_{φ_0}‖_q are finite; the same holds for P(|φ_0|²), P a standard polynomial. By (K1) ∫e^{λ|f|²} < ∞ for small λ > 0, so polynomials are dense in L^q of the law of |f|², for every q. Hence 1_{Z(f)} is a limit in L^q of functions P(|f|²) = °P(|φ_0|²).

*Step 2: finite dimension.* Let E be approximable, μ(E) = m' > 0. Claim: there are standard N₀, ε₁ > 0 such that dim{g ∈ 𝒮 : g = 0 on E'} ≤ N₀ for all E' ⊂ E with μ(E∖E') ≤ ε₁.
Let n = n(S), c = c_n(m'/2), η > 0 small, φ as in the definition of approximable for (η, 4), ε₁ = min(η⁴, m'/2). If the claim fails, then for every standard N there are E' and N orthonormal functions in 𝒮 vanishing on E'; replacing them by internal ones and using overspill we get an internal E' with μ(E') ≥ m'/2, ‖1_{E'}−φ‖₄ ≤ 3η, an infinite N and internal orthonormal polynomials γ_1,…,γ_N with spectrum in Λ and ∫_{E'}|γ_i|² ≤ 1/N. Put ρ(v,u) = N^{−1}Σ_iγ̂_i(v)·conj γ̂_i(u), p(v) = ρ(v,v). Then p is a probability on Λ, p ≤ 1/N, |ρ(v,u)|² ≤ p(v)p(u), ‖ρ‖_HS = N^{−1/2}, and for ψ ∈ L²: N^{−1}Σ_i∫ψ|γ_i|² = Σ_rψ̂(r)M(r), where M(r) = Σ_{v∈D_r}ρ(v,v+r), D_r = {v ∈ Λ : v+r ∈ Λ}. Let 𝔭 denote the Loeb measure of p.
(a) *Popular differences.* For standard κ > 0 at most n/κ of the r have 𝔭(D_r) ≥ κ. Otherwise ∫#{r in a set of L > n/κ such r : v ∈ D_r}d𝔭(v) > n, so for some B with |B| = n+1 the internal set V = ∩_{r∈B}D_r has 𝔭(V) > 0; it is infinite, since p ≤ 1/N, and V+B ⊂ Λ, contrary to (K4). So the group 𝔥 generated by {r : 𝔭(D_r) > 0} is countable. In the same way, for 𝔭-almost every v the class C(v) = Λ∩(v+𝔥) has at most n elements (the exceptional set is a countable union of sets V_B = {v : v+B ⊂ Λ}, |B| = n+1, 0 ∈ B ⊂ 𝔥, with 𝔭(V_B) = 0). Consequently Σ_{r∈𝔥}|°M(r)| ≤ n, and with Ξ := Σ_{r∈𝔥}1̂_{E'}(r)°M(r) we have Ξ ≥ c. *Proof of the last statement.* For finite symmetric F ⊂ 𝔥 containing 0 let Ω_F be the internal set of all v ∈ Λ such that |Λ∩(v+F)| ≤ n and Λ∩(u+F) = Λ∩(v+F) for all u ∈ Λ∩(v+F). The sets K = Λ∩(v+F), v ∈ Ω_F, form an internal partition of Ω_F, and 𝔭(Ω_F) → 1 as F ↑ 𝔥 (v ∈ Ω_F as soon as F ⊃ C(v)−C(v)). By (K3) N^{−1}Σ_iΣ_K∫_{E'}|Σ_{v∈K}γ̂_i(v)e_v|² ≥ c·p(Ω_F). The left side is Σ_{r∈F}1̂_{E'}(r)Σ_{v∈Ω_F∩D_r}ρ(v,v+r), and the difference to Σ_{r∈F}1̂_{E'}(r)M(r) is at most n·p(Λ∖Ω_F)+o(1). Let F ↑ 𝔥. ∎
(b) *Unpopular differences are negligible:* N^{−1}Σ_i∫φ|γ_i|² ≈ Σ_{r∈𝔥}φ̂(r)°M(r). For ε > 0 use (K2) repeatedly to get disjoint quasi-independent internal D_1,…,D_k ⊂ Λ, k = k(ε,S), with p(Λ∖∪D_j) ≤ ε. Let γ'_i be the part of γ_i with spectrum in ∪D_j. Since |⟨φg,h⟩| ≤ ‖φ‖₂‖g‖₄‖h‖₄, replacing γ_i by γ'_i changes both sides by O(√ε). Fix l ≠ j and κ > 0, let 𝒫 be the finite set of all r with p{v ∈ D_l : v+r ∈ D_j} ≥ κ (so 𝒫 ⊂ 𝔥), φ' = φ−Σ_{r∈𝒫}φ̂(r)e_r, and P_j the projection onto L²_{D_j}. Then N^{−1}Σ_i‖P_jφ'P_lγ_i‖² = Σ_{v,v'∈D_l}ρ(v,v')T(v',v), T(v',v) = Σ_{u∈D_j}φ̂'(u−v)·conj φ̂'(u−v'). The diagonal contributes at most κ‖φ‖₂². The off-diagonal part T° satisfies ‖T°‖²_HS ≤ 2‖H_φ‖₄⁴: put a = u−v, b = u−v', a₁ = u'−v, so that u'−v' = a₁+b−a; for given a ≠ b and a₁ there are at most R(D_l) ≤ 2 pairs (v,v') with v−v' = b−a, and they determine u, u'. So it contributes O(N^{−1/2}) ≈ 0. Hence the terms with r ∉ 𝒫 contribute at most κ^{1/2}‖φ‖₂. For l = j the terms with r ≠ 0 are the form of an operator with HS norm ≤ 2^{1/2}‖φ‖₂, so they contribute O(N^{−1/2}); the corresponding parts of M(r), r ≠ 0, are ≈ 0, because {v ∈ D_j : v+r ∈ D_j} has at most 2 elements. Let κ → 0 (with ε fixed), then ε → 0.
(c) *Contradiction.* |N^{−1}Σ_i∫φ|γ_i|²| ≤ ‖φ−1_{E'}‖₂·max_i‖γ_i‖₄²+1/N ≤ C_Sη+o(1), and |Ξ−Σ_{r∈𝔥}φ̂(r)°M(r)| ≤ n‖1_{E'}−φ‖₁ ≤ 3nη. By (b) c ≤ Ξ ≤ (C_S+3n)η+o(1), which is false for small η. ∎

*Step 3: shifts.* Let 0 ≠ f ∈ 𝒮, Z = Z(f), 0 < μ(Z) < 1. Take N₀, ε₁ for E = Z (Step 1, Step 2). Put t_0 = 0 and choose t_1,…,t_{N₀} ∈ *G successively such that E_k = ∩_{i<k}(Z−t_i) satisfies 0 < μ(E_k∖(Z−t_k)) ≤ ε₁/N₀. This is possible: replace Z by an internal set; in each connected group G_n the continuous function t ↦ μ(E_k∖(Z−t)) vanishes at t = 0 and has mean μ(E_k)(1−μ(Z)), so it takes every small positive value. The functions f_i = f(·+t_i) ∈ 𝒮, i ≤ N₀, vanish on E_{N₀+1} ⊂ Z, and μ(Z∖E_{N₀+1}) ≤ ε₁; so they are linearly dependent. Let k be the largest index with a nonzero coefficient. Then k ≥ 1, and f_k is a combination of f_0,…,f_{k−1}, which vanish on E_k. So E_k ⊂ Z(f_k) = Z−t_k up to a null set, a contradiction. ∎

**Proof of Theorem 2.** Use the same proof with the following changes. (K1) is replaced by ‖g‖₄ ≤ k^{1/2}(1+R)^{1/4}‖g‖₂; (K2) by D_j = Λ_j (disjoint); R(D_l) ≤ 2 by R(Λ_l) ≤ R; and (K4) by: if V+B ⊂ Λ, V infinite, 0 ∈ B, then |B| ≤ k. (Otherwise for every v ∈ V two points v+b, v+b' lie in one Λ_j, and some difference b'−b ≠ 0 has infinitely many representations in one Λ_j.) So n = k. Step 1 is replaced by: if f = 0 on an approximable set E with μ(E) > 0, let E_f be the largest approximable subset of Z(f) (it exists since the approximable sets form a σ-algebra). In Step 3 use E_f instead of Z. The sets E_k+t_k are approximable and lie in Z(f), hence in E_f, which gives the contradiction. ∎

**Remarks.** (i) For general Zygmund spectra only ‖H_f‖₄ < ∞ is available, so Step 1 fails; this is what is missing for N132. (ii) Connectedness of the groups G_n is used in Step 3 and in (K3). Example (1) in the block N132 (in F_q², q → ∞, one Zygmund spectrum with R = 2 has functions that vanish on half of the group) shows that Nazarov's theorem for one spectrum needs more than a torsion-free limit group. It does not show this for Theorems 1 and 2. *Correction:* earlier versions said so; the audit of the project (F2) found that this is wrong for Theorem 1 and unproved for Theorem 2. (iii) No rate is obtained.
**Hostile check (29 December, 13:30–14:45 PT): no gap in Theorems 1 and 2. Four precisions.** (P1) A quasi-independent set does not contain 0, so in (K2) assume 0 ∉ Λ, or add the set D_0 = {0}; in Step 2 this is harmless, because p ≤ 1/N. (P2) In (K3) take c_n(m) nonincreasing in n, since the classes K in (a) may have fewer than n elements. (P3) For the intersection of approximable sets take the approximation at the exponent 2q. (P4) In Step 2 the internal set E′ has measure ≥ m′/2 only up to an infinitesimal; write c_n(m′/3).

**Points to check.** The overspill in Step 2 (the family γ_i and E' depend on N, φ does not); the choice of the order of limits κ → 0, ε → 0 in (b); the density of polynomials in Step 1 (law of |f|² with exponential moments); the use of Bourgain's theorem with a constant that depends only on S. *Why δ(S) in (K2) is uniform:* the proof in arXiv:0709.4386, §4, gives δ explicitly from the constant in (K1), which is C₀S; without the proof: if Λ_n ⊂ Γ_n were finite sets with Sidon constants ≤ S and δ_n → 0, then ∪Λ_n ⊂ ⊕Γ_n (Λ_n in the n-th coordinate, 0 removed) would be one Sidon set with constant ≤ CS, and Bourgain's theorem for it gives one δ > 0 for all n, a contradiction.

---

# Appendix B. The test case of the sheet N132: what the method gives, and the obstruction [own, unchecked]

Test case of the sheet: Λ₁ with R ≤ 1 (a B₂-set), Λ₂ with R ≤ 2. Mixed case: Λ₁ of Sidon constant ≤ S, R(Λ₂) ≤ R. Notation as in Appendix A.

**B1. What carries over.** Theorem 2 also holds in the mixed case: use (K2) on Λ₁ and D = Λ₂ in Step 2(b). (K4) becomes |B| ≤ n(S)+1, because an infinite V with v+b, v+b′ ∈ Λ₂ for all v ∈ V would give infinitely many representations of b′−b in Λ₂. So in both cases only rough sets E remain. Step 1 of Theorem 1 does not carry over, since it needs all ‖H_{P(|f|²)}‖_q < ∞. Example: for f₂ = n^{−1/2}Σ_{v∈B}e_v, B a B₂-set of n elements in [1,Cn²], ‖H_{|f₂|²}‖₄⁴ = ‖f₂‖₈⁸ ≥ n²/(4C) (Cauchy–Schwarz for the number of solutions of x₁+…+x₄ = y₁+…+y₄).

**B2. Normal form of a counterexample** (from the identity Θ = 1+2Re Ψ in the reader's note). Suppose C(E,Λ₁∪Λ₂) is not bounded in terms of μ(E) (R(Λ_i) ≤ R). Then Step 3 shows that Step 2 fails for E = Z(f): there are E′ ⊂ Z(f) with μ(E′) = m > 0 and internal orthonormal γ_1,…,γ_N, N infinite, with spec γ_i ⊂ Λ, vanishing on E′. Let U = N^{−1/2}(γ_i¹)_i and W = N^{−1/2}(γ_i²)_i, with values in ℓ²_N. Since Σ_{r≠0}|M_{ll}(r)|² ≤ R/N, |U|² ≡ a₁ and |W|² ≡ a₂ a.e., with a₁+a₂ = 1. U+W = 0 on E′ forces a₁ = a₂ = ½. Then Ψ = ⟨U,W⟩ has |Ψ| ≤ ½, Ψ̂(r) = 0 for r ∉ Λ₁−Λ₂ (so ∫Ψ = 0), and Ψ = −½ on E′; hence m ≤ ½, which is the known theorem. So, *in the ultraproduct*: N132 (and the test case) fails if and only if there are Hilbert-space valued functions U with spectrum in Λ₁ and W with spectrum in Λ₂ (Λ_i internal, R(Λ_i) ≤ R), both of constant length 2^{−1/2}, with U = −W on a set of positive measure. (Conversely, such a pair gives a scalar counterexample: with F = U+W, ∫_{E′}|F|² ≈ 0 and ∫|F|² = 1, so some coordinate function ⟨F,e⟩ has ∫_{E′}|⟨F,e⟩|² ≈ 0·‖⟨F,e⟩‖². For standard Λ no such pair exists, by Mikheev's theorem; the content is the uniformity.) A scalar f₁ with R(spec f₁) ≤ 1 and |f₁| constant has only one term, so the vector values are essential.
Also |Ψ̂(r)|² ≤ ρ₁₂(r)Σ_a|ρ(a,a−r)|², ρ₁₂(r) = #{(a,b) ∈ Λ₁×Λ₂ : a−b = r}. So ‖Ψ‖₂² ≤ max_rρ₁₂(r)/N, while ‖Ψ‖₂² ≥ m/4: **some cross difference has at least mN/4 representations**. A counterexample must contain displaced copies of large parts of Λ₁ in Λ₂ (in the test case, many equal values i(a)).

**B3. The obstruction (five lines).** In Step 2(b) the unpopular differences contribute at most N^{−1/2}R^{1/2}‖H_φ‖₄² for any φ that replaces 1_{E′}. If spec γ_i lies in a window of length L, the flow invariance of Z(f) (x ↦ x+s/L, s finite) allows φ = ψ∗K_T with frequencies |r| ≤ L/T, T finite. The crude bound ‖H_φ‖₄⁴ ≤ (2L/T+1)‖φ‖₂⁴ needs L/T = o(N); the reader's coset estimate suffices if n(L/T)² = o(N), where n(ℓ) is the largest number of points of Λ in a window of length ℓ. But N ≤ n(L) ≤ 2(2RL)^{1/2}+2. So in both cases T must be infinite, T ≫ √L for dense B₂-sets, while analytic continuation along the flow controls f(x+t/L) only for finite t. A set that is periodic with period T₀/L, T₀ infinite, is invariant (up to null sets) under all finite flow times, but in general not under times of order T₀, so the invariance itself gives no more. A second flow at scale 1/√L exists for spectra in a two-dimensional progression with sides √L (e.g. the Erdős–Turán sets {2px+(x² mod p)}: translations by j/(2p), j ∈ ℤ, act only on the second coordinate), but only along a discrete subgroup. There, vanishing on a set of j of positive density does not force vanishing (sin(πz/2) vanishes on all even j). I found no substitute for the missing invariance on scales between L and √L.

**B4. A probabilistic necessary condition for a counterexample.** Let f = P+S be a counterexample as in Step 0, P = Σ over the atoms (coefficients that are not infinitesimal), S the diffuse part, and let 𝒞 be the σ-algebra generated by the characters e_r, r in the countable group generated by the atoms and the popular differences. *If S is, given 𝒞, a (possibly degenerate) centred Gaussian variable, then there is no counterexample:* the conditional probability of {S = −P} is 1 where E[|S|²|𝒞] = 0 and P = 0, and 0 elsewhere, so Z(f) ∈ 𝒞 up to a null set; every set in 𝒞 is a limit of polynomials in finitely many characters, hence approximable, and the proof of Theorem 2 applies to E_f = Z(f). So a counterexample needs a diffuse part whose conditional law, given the popular differences, is not Gaussian. For the constructors this suggests looking for a conditional central limit theorem for diffuse sums over B₂-sets, or for structured B₂-sets where it fails, like the chirps of example (2) in the block N132.
