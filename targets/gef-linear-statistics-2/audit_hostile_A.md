Curated by Paata Ivanisvili

# Hostile audit A of N078 (target `gef-linear-statistics-2`)

Audited file: `constructor_A.md`, md5 e1c971e79e1df46f02fd19a202817ade (checked). Also read: `constructor_A2.md`, `MAIN_READY.txt`, the sheet N078, the N078 block of `catalog/recheck/sweep2_C1.md`, Corollary B3 and Section "Open problems" of `paper/gef-deviations`. Not read: `blind_*`. Audit of 21–22 December 2026 (Pacific time). Scripts: `code_audit_A/`.

## 1. Verdict

| Claim | Verdict |
|---|---|
| Lemma 1 and (3.1) (energy form of the rate function, heavy tails included) | VALID |
| Lemmas 2, 3 | VALID |
| Lemma 4 (i), (ii) (J_{h,a} against J_h) | VALID |
| Lemma 5 (truncation) | VALID |
| Theorem 1(a) (J_h finite, positive, convex, continuous, strictly increasing, J_h(0+) = 0) | VALID WITH FIXES (fix F1; it concerns only h ≤ 0) |
| Theorem 1(b), (c), Corollary 2 | VALID, given the LDP quoted in Section 3 and part (a) |
| "Second open point of the sheet is settled" | YES, with the wording of Section 7 below |
| Novelty | NEW AS FAR AS I CAN TELL as a statement; a short corollary of known facts; credit must be extended (F3) |

**Overall: VALID WITH FIXES.** I found one wrong step. It has a one-line repair.

## 2. Required fixes

**F1 (Section 8, "Finiteness"; a wrong step).** The text says that g_{m,κ} ≤ ½|y|² for every 0 < κ < √m, and for h ≤ 0 it takes m = 2κ². This is false. For |y| ≤ κ one has g_{m,κ} = m(½+log(κ/√m)), and at y = 0 this is ≤ 0 only if m ≥ eκ². With m = 2κ² the value is κ²(1−log 2) > 0, so u(0) > 0, the obstacle condition fails and u ∉ 𝒰. *Repair:* write "0 < κ ≤ √(m/e)" in place of "0 < κ < √m", and "m = 4κ²" in place of "m = 2κ²". Then g_{m,κ}(0) = 4κ²(½−log 2) < 0, and on κ ≤ |y| ≤ √m the inequality is d(τ) = ½τ²−½−log τ ≥ 0 as before. Nothing else changes: ν_u(supp h) = 0, ℓ_h(u) = c_*(h). In the case max h > 0 the text needs only large m, so it is correct once the condition on κ is stated. *Where it matters:* without the repair the finiteness of J_h on (0,c_*(h)) is not proved for h ≤ 0 (or for −h if h ≥ 0), and Section 7 uses it.

**F2 (Section 3 and the sheet text; description of the black box).** "Published LDP" is too strong. The Weyl case is Theorem 5.2 of R. Butez's thesis (NNT 2017PSLED055), in a chapter which says of itself that it is neither pre-published nor submitted. It says (p. 116) that rescaled Weyl polynomials "do not fit perfectly" in the setting of Zeitouni–Zelditch, because the reference measure is not a probability measure and the weight is not continuous on the sphere. Theorem 2.3 of Ghosh–Nishry (2018) and (8.3) of Ghosh–Nishry (2019) are statements with references, without proof. Say this in one sentence, and cite Chapter 1 of the thesis (= Electron. J. Probab. 21 (2016), no. 73) for the lower bound. I checked the proof; see Section 3 below. It is complete up to slips.

**F3 (Section 11 and the sheet; credit).** Add:
- S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019), §§2.1–2.4 and §8.3: truncation at N = αr², the functional I_α, the LDP for fixed α, and the remark that their Theorem 6 is "an effective version of the LDP for the zeros of the GEF". The scheme "truncate, use the LDP, let α → ∞" is theirs (for the number of zeros in a disc and for linear statistics conditioned on a hole).
- A. Nishry, A. Wennman, Comm. Pure Appl. Math. 77 (2024), no. 3, 1766–1849, §1.5 and §9: the obstacle problem behind I_α (I_α = Dirichlet integral + constant), truncation and linear statistics, conditioned on a hole.
- T.-C. Dinh, S. Ghosh, H. Wu, arXiv:2402.11672: on a compact Riemann surface the rate function is −∫U_μω−∫U_μdμ with max U_μ = 0, i.e. ∫dU_μ∧d^cU_μ−2∫U_μω. This is the formula of Lemma 1, and ℰ is its planar form.
What is new here: the statement for unconditioned linear statistics, Lemma 4 (passage a → ∞ with an obstacle-preserving cut-off), and Lemma 5 with a fixed.

**F4 (wording).** (i) The status line calls J_h(c) "the minimum energy"; existence of a minimizer is not proved, so write "infimum". (ii) In the sheet text replace "for larger c the probability is 0" by "for c ≥ (1/π)‖h‖_{L¹} the probability is 0". (iii) Say that Δv ≥ −2 is meant in the sense of distributions, so that Δv is a signed measure and ∫hΔv makes sense for continuous h.

## 3. The black box, checked at the source (attack 1)
- *Statement.* Coefficients N_ℂ(0,1) (explicit in Théorème 9 of the introduction of the thesis, the same theorem), speed n², topology: weak convergence of probability measures on ℂ, good rate function I−inf I with I as quoted, for all μ ∈ M₁(ℂ), including ∫log(1+|z|²)dμ = ∞. The zeros are those of P_n(√n z). This is exactly the case used. The exponent n+1 of the density changes nothing at speed n².
- *Form of the density.* I recomputed it: Π_{i≠j}|z_i−z_j|·(∫Π|z−z_k|²e^{−n|z|²}dA/π)^{−(n+1)}; the transfer to the sphere has total exponent −(n−1)+(n+1)−2 = 0 for the factors 1/(1+|z_k|²), so there is no confinement term. The rate function follows. Slips in the thesis, all harmless: the factor n² is missing in (5.3) (it is there in (5.4) and in Theorem 5.5); "−log" is missing in (5.13); J_W is defined without the square of the distance.
- *Upper bound.* Bernstein–Markov inequality, continuity of the supremum term, cut-off of the logarithm: complete.
- *Lower bound.* Called a sketch, but the reduction to the Coulomb gas on the sphere without confinement is complete. One point is not mentioned there: J_n(μ) ≤ J_n(σ)+δ is needed on B(σ,ε) uniformly in n. It holds because J_n decreases to J_W and all these functions are continuous on a compact space (Dini). The remaining bound for the gas without confinement is proved in full in Chapter 1 (pp. 65–70 of the thesis).
- *Independent check of speed and normalization (mine; it does not use the LDP).* Let u ∈ 𝒰 be radial, φ = ½|w|², T_u(x) = sup_ρ(x log ρ−u(ρ)). By Cauchy's estimates and the independence of the coefficients
 P{|F(rw)| ≤ e^{r²u(w)} for all w} = exp(−r⁴·2∫_0^∞(T_u−T_φ)dx+o(r⁴)).
 Put u_ε = φ+ε(u−φ). Then (d/dε)T_{u_ε}(x) = −(u−φ) at the point where the supremum is attained, so 2∫(T_u−T_φ)dx = −∫v d(ν_u+ν_φ) = (1/2π)∫|∇v|²+(2/π)∫|v| = ℰ(u). So ℰ is the exact Gaussian cost for every radial u. Numerical test with random u: agreement to 4 digits.
- *Known constants.* ℰ(u_p) = |∫_p^{q(p)}x log x dx| = Z_p for all p ≠ 1, the constants of Ghosh–Nishry (2019, Theorem 6), by hand and numerically; p = 0 gives e²/4.

## 4. The proof, line by line
**Lemma 1 (attack 2).** (1/2π)ΔK_μ = μ−ω, ∫k(·,w)dω = −½ (also at w = ∞), S_μ ∈ (−∞,0], I_W = −∫K_μdμ+2S_μ: correct. Energy identity: with c_l > 0, both sides equal ½+Σc_l|μ̂_{lm}|². The right side increases to its limit. On the left −P_{2t}k ≤ −k+Ct because Δ(−k) is bounded above, and −P_{2t}k → −k pointwise, to +∞ on the diagonal; dominated convergence or Fatou. No moment of log(1+|z|²) is used, so heavy tails are covered. The constant: ½+(1/2π)∫|∇K_μ|²+2S_μ with ∫φdω = S_σ−S_μ; S_μ cancels. (3.1): the factor of the linear term is −2a²·(1/π)·(1/a)·(1/a) = −2/π. Correct.

**Lemma 2.** Discs: D̄(w_0,5R_0) ⊂ D̄(0,6R_0), D(0,3R_0) ⊂ D(w_0,4R_0), D(0,2R_0) ⊂ D(w_0,3R_0), all for R_0 ≥ 1. Harnack constants (5+3)/(5−3) = 4 and (4+3)/(4−3) = 7. 1/log(5/4) = 4.48. Correct. **Lemma 3.** Correct (C_0 = 18R_0², B = E/2).

**Lemma 4(i).** Correct; u_a has mass a because it equals u^{(a)} outside a disc. **Lemma 4(ii) (attack 3).** (5.1): the unit squares that meet D(0,√a/2) lie in D(0,√a) if a ≥ 8. g_b is subharmonic (jump 2√b of the radial derivative, C¹ at √b). (5.2): e(½) = 0.295, e(1) = 0, e' changes sign only at 1/√3: correct. ũ = max(u,g_b) is subharmonic, ≤ ½|w|² everywhere (also for |w| > √a, since sup(u−½|w|²) = 0), equal to ½|w|² for |w| ≥ √b, and in W^{1,2}_loc: ũ ∈ 𝒰. The energy of ũ: the gradient on A costs at most (4/π)∫_A|v|, the L¹ part does not increase. The annuli [√b_{j−1},√b_j) are disjoint, their number 𝒥 depends on ε, E, h only, and D(0,R_0) ⊂ D(0,√b_j/2). The first part of A gives CE²/b_0 by Chebyshev and (5.1). The choice b_0, then 𝒥, then a_0 is legitimate. The case of an empty constraint set (value ∞) is consistent.

**Lemma 5 (attack 4).** Order of choices: ε, B, then a, then r. E_1: (4eR_0²/a)^{k/2} ≤ e^{−3k} for a ≥ 4e⁷R_0². E_2: √k!r^{−k} ≤ 1 for k ≤ r², and there are at least r² such k. E_3: E e^{X/2} < ∞. v_F(w_0) ≥ −B−1 at the same point w_0 needs a ≥ B+1 and r² ≥ log 2. The bad set has |𝒟| ≤ C/a², and ∫_𝒟 ≤ C/a by Cauchy–Schwarz with constants that do not depend on a. Correct. Last statement: correct.

**Section 7 (attack 5).** ε_r is deterministic. Upper bound: a may depend on ε and B because the left side does not contain a; then B → ∞, then ε → 0. Lower bound: P{n̄ > cr²} ≥ exp(−(ℰ(u)+o(1))r⁴)−3exp(−(ℰ(u)+1)r⁴); the additive term is harmless. Continuity of J_h at an interior point is what is used, and part (a) gives it. No circular use of (b) in (a).

**Section 8 (attack 6).** Convexity, positivity, J_h(tc) ≤ tJ_h(c) and strict monotonicity: correct; strictness needs 0 < J_h(c) < ∞, hence F1. Continuous h: Lemma 3 controls ν_u on D(0,R_0+1), and Lemma 5 controls n((R_0+1)r); the order (ε, B or u) → η → r is correct. c_*(h_η): both alternatives are treated correctly. For h ≤ 0 and c ≥ c_*(h) the event {n̄ > cr²} is empty. Numerically, for h = −(1−|w|²)_+³ (c_* = ¼), J_h(c) increases to e²/4 as c ↑ ¼, the hole constant, as it must.

## 5. Consistency (attack 7)
- *Small c.* There is no c² regime at this scale. For h ∈ C² one has J_h(c) ≥ 4c/max(−Δh) and J_h(c) ~ 4c/max(−Δh) as c → 0, in agreement with the law −4rt/A_+ for r ≪ t ≪ r³ and with Corollary B3 of the earlier paper. The Gaussian c² law belongs to t ≪ r. Numerics for h = (1−|w|²)_+³: J_h(c)·A_+/(4c) = 1.169, 1.074, 1.033, 1.015 for c = 10⁻³, …, 10⁻⁶.
- *Large c.* J_h(c) = (c²/2M²)log c+O(c²): numerics give J/c²−½log c between 2.1 and 2.3 for 4 ≤ c ≤ 64, in agreement with Corollary B3.
- *Consequence worth stating.* By monotonicity and continuity of J_h the limit is the same for every t = t(r) with t/r³ → c ∈ (0,c_*(h)). Together with parts (b), (d) of the sheet, the first-order asymptotics are known for all t with t/r → ∞ (for h ≤ 0 except t/r³ → c_*(h)).

## 6. Match with the question and novelty (attacks 8, 9)
*Match.* The survey sentence asks about t comparable to r and t much larger than r. The sheet and the problem list of the earlier paper name two open points; the claim settles the second one (t = cr³). The value is the infimum of a variational problem, not a closed formula. The rate function for t ≍ r stays open. The normalization t = c'r³ ↔ c = c'σ‖Δh‖_{L²} is correct.

*Searches (21 December 2026).* Read in the relevant parts: Butez's thesis (Chapter 5, lower bound in Chapter 1), Ghosh–Nishry 2018 (§2.2) and 2019 (§§2, 8), Nishry–Wennman (§§1, 4.1, 9), introductions of Dinh–Ghosh–Wu 2024 and Wu–Xie (arXiv:2406.19114). Searched by keyword in the full text: Butez 2016, Tsirelson 2008 and 2019, the survey arXiv:2504.15083 (2025), arXiv:2602.24193 (2026, holes for other weights; conditional bounds). The list of all 32 works in OpenAlex with "Gaussian entire function" in title or abstract (to 15 December 2026) and web searches for large deviations of linear statistics, vague-topology LDPs, obstacle problems, hole events on Riemann surfaces. Nearest results: Ghosh–Nishry 2019, Theorem 6 (indicator of a disc) and §8.5 (upper bound e^{−c'r⁴}, stated without proof); Nishry–Wennman (holes of general shape); all others are conditional on a hole. No statement on existence or value of the limit for unconditioned smooth linear statistics at t = cr³ was found.
*Verdict:* new as far as I can tell; modest in depth: it is the contraction principle for a known LDP plus a truncation argument.

## 7. Wording I accept for the sheet
```latex
\textbf{Theorem.} Let $h\not\equiv0$ be real, continuous and compactly supported, and let $c>0$; if $h\le0$, let $c<\frac1\pi\|h\|_{L^1}$. Then
\[
\lim_{r\to\infty}r^{-4}\log\mathbb P\{r\,\bar n(r,h)>cr^3\}=-J_h(c),\qquad
J_h(c)=\inf\Bigl\{\frac1{2\pi}\int|\nabla v|^2+\frac2\pi\int|v|\Bigr\},
\]
where the infimum is over compactly supported $v\in W^{1,2}(\C)$ with $v\le0$, $\Delta v\ge-2$ in the sense of distributions, and
$\frac1{2\pi}\int h\,\Delta v\ge c$. The function $J_h$ is positive, convex, continuous and strictly increasing. If $h\le0$ and
$c\ge\frac1\pi\|h\|_{L^1}$, the probability is $0$. For the other sign replace $h$ by $-h$. The value is given by a variational problem of
obstacle type; no closed formula is claimed.

\emph{Proof in brief.} [as in Section 13 of constructor\_A.md, with:] The large deviation principle for zeros of Weyl polynomials
(Zeitouni--Zelditch; for this case Butez, thesis, 2017, Theorem~5.2) gives the limit for the polynomial.

\emph{Credit.} The large deviation principle; truncation at degree $\alpha r^2$ and the functional: Ghosh--Nishry (2019); obstacle form of the
rate function: Nishry--Wennman (2024), Dinh--Ghosh--Wu (2024). New as far as we can tell: the limit for linear statistics.

\emph{Still open:} the exact rate function for $t\asymp r$.
```
