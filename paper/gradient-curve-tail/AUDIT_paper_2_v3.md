Curated by Paata Ivanisvili

# Paper audit 2 of `gradient-curve-tail`, version 3

*The length of the gradient curve to the sink for the Gaussian entire function: exact order of the tail* (25 pages; problem N064, Nazarov–Sodin–Volberg, GAFA 17 (2007), Question 12.2).
Tuesday, December 22, 2026, 01:07–01:55 PT, final version. `main.tex` at the start and at the end: md5 `d6537d533ce24d67ba5a1feead8220f8`. The report of the parallel auditor was not opened.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL: 0. MAJOR: 0. MINOR: 4** (wording only; exact texts in Section 7, tested in `code_audit2_v3/fixes.diff`).

The main theorem, exp(−26R^{3/2}(log R)^{1/4}) ≤ P{ℓ_z > R} ≤ exp(−cR^{3/2}(log R)^{1/4}) for R ≥ R_0, is proved completely and correctly, and it answers Question 12.2 as printed: both bounds have the same order R^{3/2}(log R)^{1/4} in the exponent. I read the whole paper line by line before I opened the target folders, redid every estimate, and read Sections 1–5 a second time after the literature check.

## 2. Statement by statement

"Complete" means: the printed proof is complete and correct, every inequality recomputed by me.

| Statement | Checked before by others | My result |
|---|---|---|
| Theorem 1.1 | target: two proofs, two hostile audits, two cross-checks | complete (Sections 4 and 5) |
| Theorem 1.2, Section 5 (Lemmas 5.1–5.11, Theorem 5.10) | twice (version 2) | complete; own numerics (Section 6) |
| Corollary 1.3 | sheet | complete; the comparison with \|z−a_z\| uses only the upper bound of [NSV07, Theorem 1.5] |
| Theorem 1.4, Lemmas 2.1–2.4, 3.1, 3.2, Proposition 1.5 | twice (version 2) | complete |
| **Lemma 3.3** | writer only | **complete.** E of the length of [max(t,τ_0−ϑ_s),τ_0) is ≤ ½e^{−2t−2s} by the push-forward identity; Markov; Σx_i^{1/2} = 1; constant 7.537 ≤ 8 |
| **Proposition 1.6** | writer only | **complete.** 2u+2r²/u = 4r+2(u−r)²/u; case t < 0 is covered by 8e²e^{−2k} ≤ 8e⁴exp(−2k−2r²/(M+k)); sum over k ≤ 2R−M; 16e⁸+e⁴ = 47750 < 5·10⁴; trivial for R ≤ 2 |
| **Lemma 4.1** | new constants | **complete.** 5√10 = 15.82 ≤ 16; (a) 32(l+δ/A); (b) 96ϱ, and 14ϱ if δ > Aϱ. The corner of the path lies in D_0 (fix W1) |
| Lemma 4.2 | source | complete; 2^{−100 log R} = R^{−69.3} |
| **Lemma 4.3** | levels m new | **complete.** The bound 28π(4N_q+100𝓛) does not depend on m |
| **Lemma 4.4** | writer only | **complete.** See 3.1 |
| **Lemma 4.5** | writer only | **complete.** (N_q+𝓛)·Σ_k 2^{−k}s(𝓛+log(r/s)+k)² |
| **(4.12)–(4.16), Section 4.5** | new form | **complete.** 5/16 < 1/3; D(q,16r) ⊂ (Γ')* because 1+17r < 32r; μ(Γ_j*) ≥ cR𝓛^{−9/2} |
| **(4.17)–(4.21), Lemma 4.6** | constants new | **complete.** 0.09A ≥ A/12; 1248·16δ = 19968δ; l ≤ l/4+2·10⁴δ is false for l = 3·10⁴δ |
| (4.22)–(4.24) | source | complete |
| Lemma 4.7 | twice | complete; Q'(z) = \|S'(z)\|² |
| **Lemma 4.8** | Vitali discs new | **complete.** See 3.2 |
| Proposition 4.9 | source | complete |
| **Remark after Proposition 4.9** (√(log R) is sharp) | new | **correct.** With K = (R/(ψ√(log R)))^{1/2} both costs get the factor ψ^{1/2}, against Theorem 1.2 |
| Lemma 4.10 | twice | complete; −½+1/12+1/576 < −¼, row sums ¼ |
| **Proposition 4.11** | only the form with w = 32√(log R) | **complete.** See 3.3 |
| Section 4.10 | source | complete; min_j 2^j(1+j)^{−4} = 2/81 (j = 5) |
| Remark 4.12 (sketch) | source `constructor_A_sharp.md` | agrees with the source; the Lipschitz constant 1 of (b−V)^{1/2} recomputed (0.93) |
| Remark 5.12 | – | heuristic, marked as such |

## 3. The steps that carry the proof

**3.1 Counting discs (Lemma 4.4).** If h_q' has no zero and no pole in D(p,8ϱ) and the energy of ψ_m there is < η_0, then ψ_m oscillates by at most η_1 ≤ ½ on a circle of radius s ∈ (4ϱ,8ϱ). For u(p) ≥ −m_0 neither truncation level can be reached, because |u(p)−m| ≤ ½; so u = ψ_m on the circle, and Borel–Carathéodory gives a relative error e^{2η_1}−1 in D(p,2ϱ). For u(p) < −m_0 all of |h_q'| is ≤ e^{1−m_0} in D(p,4ϱ). In both cases (4.10) holds with a larger radius: a contradiction. The number of levels is C(𝓛+log(r/t)) in (a) and one in (b). This is where a logarithm is saved, and it is saved correctly.

**3.2 The packing inequality (Lemma 4.8, Proposition 4.9).** The order of the choices is correct: c_1 (length of the projection), then C_2 (points that are not fine), then C_1 (smallest disc). The value of U_θ at (x_0,g(x_0)) exceeds its maximum over the sides x = x_1, x_2 by at least 1.5ε − 2δϱ − 2M²δ² − ε²R^{1/20} − 2R^{−90} > 0, because ε = δ^{1/2} and R^{−1} ≤ δ ≤ R^{−2/5}; on the sides y = ±b the derivative points inwards. So each good pair of troughs gives an interior local maximum, and disjoint pairs and disjoint discs give different ones. One β serves all discs (W3). The degree grows by 201𝓛 only, since ωr = 𝓛/100. Fatou's theorem gives at most 2 deg h_θ − 2 maxima. No assumption on the position of the zeros is used.

**3.3 The cost of depth (Proposition 4.11).** Depth estimate: capacity ≥ ϱ/2, Green potential < 2.71 everywhere and > 0.57 on D(0,ϱ/2), so the factor is 0.21 > 1/5; the sum of the errors is ≤ −0.1525Δ + small. Case 1: at most CR²·64^{m_0} connected sets, a class modulo 24ℤ[i] with ≥ m_0/576 points, mutual distances ≥ 24 = 12·2. Case 2: θ_0 = 67 > 9e² = 66.50; the clusters are separated as Lemma 4.10 requires; the two types in (4.35) are exhaustive; the union bound over all configurations converges because Δ_0 ≥ C_0𝓛². The exponent is S·min(Δ,S) without a logarithm.

**3.4 The spiral (Section 5).** The tentacle lemma is correct: the backward flow maps the end segment injectively onto 𝒯, |det| = e^{−2τ}⟨X,t⟩, each backward curve spends at least 1/(4v) in S_a and at most 3(s_b−s_a)/v in S; area ≥ (ω/4)e^{−6(s_b−s_a)/v}. The identity of Lemma 5.7 is exact, and it removes the curvature from the drift; what remains is κ' (51.2κ̄' ≤ v) and the neighbouring turns (20Ω̄ ≤ v). The pinning costs (√g/π)L^{3/2}, the time 6√g L^{3/2}. With L = 2R+2√R the sum is at most 25.44R^{3/2}(log R)^{1/4} for R ≥ 5·10^{11}, and 2(λ(L)−R) > 0.

**3.5 The same order.** Upper bound: time 2T = R²/(32K) and depth S_jK_j ≥ cR√(log R)·K, both of order R^{3/2}(log R)^{1/4} for K = R^{1/2}(log R)^{−1/4}. Lower bound: g = 2√(log L), L ≈ 2R, hence (6+1/π)√g L^{3/2} = 4(6+1/π)(1+o(1))R^{3/2}(log R)^{1/4}. Same power of R and of log R.

## 4. Sources

Opened and compared: [NSV07] arXiv v3 (Theorems 1.2–1.5, 4.3, Lemmas 2.4–2.6, 7.2, 9.3, 9.5, Proposition 8.2, §§8.1, 9.2, 12.2; the quotation is verbatim and complete, pages 49–50); [HPZ21] v2 ((1.8), Lemma 12, Proposition 6: √π/4); [CPPR10a] v2, §4; [CPPR10b] v1, §4, Lemmas 4.1, 4.2; [KN06] v2 (Proposition 1: 2n−2; Theorem 1: 5n−5); the companion paper [Iva] (§§2.1, 2.3, 6.1, 6.2, (N2), Lemmas 2.1(b), 2.2, 6.1(c), 6.2, Propositions 4.1, 6.3; title correct), title of [Iva2]; abstract of [DK21] (length ≤ r·A(n,d)). All are quoted with the right numbers and hypotheses. [Mil06, Theorem 8.6] and [Mat95, Theorem 2.1] read in the text of the books: Fatou's theorem on attracting orbits, 5r-covering for closed balls of bounded radius. [Ran95, Theorems 5.3.2(a), 3.3.4] and [CG93, Theorem III.2.2] checked through later papers that quote number and statement. The bibliographic data of the nine articles and lecture notes with a DOI agree with the DOI registry.

Search of December 22, 2026 for earlier work on the tail of ℓ_z: nothing found. A preprint of December 2026 on basins (Zenodo 25026503) concerns the number of neighbours (Question 12.3), not the length. "New as far as we know" is fair, and so is the credit to Khavinson, Świątek and Neumann and to Nazarov, Sodin and Volberg.

## 5. Comparison with the verified sources and the sheet

- `targets/gradient-curve-tail-3/exact_order_B.md` (md5 451f73d5…) with `blind_reconstruction_A.md`: Section 4 has the same structure. All deviations listed in `STATUS.md` were checked above; each is correct, and none weakens the result. Lemma 4.4 with the levels m replaces three lemmas of the source and is simpler.
- The fixes of the target audits are in the text: W1 (corner in D_0), W3 ("The functions U_θ do not depend on i …"), W4 ("in which f has no zeros"). W2 and W5 are not needed in this form.
- `targets/gradient-curve-tail-2` contains weaker bounds only; nothing in the paper depends on it.
- Sheet N064: the paper claims the theorem of the sheet and items (i), (iii), (iv). Beyond the sheet are Proposition 1.6 (better than item (ii); reason in `STATUS.md`) and the remark on sharpness after Proposition 4.9. Both have complete proofs, checked here.

## 6. Numerics, build, house style

- `code/check_spiral.py`: the rerun gives exactly `check_spiral.txt`.
- Own scripts in `code_audit2_v3/` (evidence only). `constants.py`: all numerical constants of Sections 3–5; maximum of B(L)/(R^{3/2}(log R)^{1/4}) = 25.4348 at R = 5·10^{11}. `conditions.py`: (C1)–(C13) at L = 10^{12} and on a grid up to 10^{298}; Lemma 5.4(c), (d) on random samples. `spiral_model.py`: the model F at L = 3000 and 30000: on the crest the drift is v to three digits, for |y| ≤ ½ both components of −∇U_F agree with the main terms of Lemma 5.7 to three digits, and |F|e^{−|z|²/2} = √(2π)e^{−vs−y²} to 0.3 %; at L = 1000 a backward gradient curve follows the whole arm (time·v/length = 0.9999, distance from the arm ≤ 0.05).
- Build: 25 pages, no warnings, no overfull or underfull boxes, text identical to `main.pdf`.
- Author line, pdfauthor and Acknowledgments as prescribed; no jargon; no spelling errors found.

## 7. Issues (all MINOR), exact texts

1. **Abstract.** The sentence is not exact when the curve has a long arc at an unusual depth: then |∇U| need not be small on it (the proof treats 2^j > (log R)^{10} by the crude bound (4.16)).
   Old: `Unless the travel time is unusually large, a gradient curve of length $R$ has an arc`
   New: `Outside events of smaller probability, a gradient curve of length $R$ has an arc`
2. **Proof of Lemma 4.1.** Length and |U(E)| need a measurable set.
   Old: `Let $E$ be any subset of $\Gamma'$ on which`
   New: `Let $E$ be any Borel subset of $\Gamma'$ on which`
3. **Section 4.4, after (4.10).** Say once why the sets in Lemma 4.5 and Section 4.6 are measurable. After `Then $\varrho_q(p)>0$, and \eqref{eq:slow} holds for $\varrho=\varrho_q(p)$.` add
   `By continuity, for every $\varrho>0$ the set $\{\varrho_q\ge\varrho\}$ is relatively closed in $D(q,r)\setminus\cZ_f$; so the sets that we define below by means of $\varrho_q$ are Borel sets.`
4. **Lemma 4.8, Step 3.** Ambiguous fraction.
   Old: `(2\omega r)^k/k!\le(e\cL/50k)^k\le e^{-8k}$` New: `(2\omega r)^k/k!\le\big(\frac{e\cL}{50k}\big)^k\le e^{-8k}$`

`code_audit2_v3/fixes.diff` (md5 ba8bd3451110d1db266526efdd34f9b0, `patch -p1` in the paper folder) contains the four changes. Tested on a copy: it applies, 25 pages, no warnings, no overfull boxes.

## 8. Notes for the coordinator (no change of the text)

- `code/` still contains `sim_flow.*`, `check_grid.*`, `check_constants.*`. Version 3 does not use them, and their comments quote numbers of version 2.1 (Section 7, Theorem A, (4.1)). Remove them from the folder that is made public.
- After acceptance the sheet N064 needs the new title and version, "Theorem D" → Theorem 1.2, and Proposition 1.6 in place of item (ii), as `STATUS.md` says.
