Curated by Paata Ivanisvili

# First audit of `paper/gef-linear-statistics` (draft 1, 26 pages)

"Rate functions for smooth linear statistics of zeros of the Gaussian entire function". Audited file: `main.tex`, md5 `f1056a0e3ad43167f31c78dc1c017e8a` (`main.pdf`, md5 `92c60c0ef67e32b5aa6786cd7f8f8878`), unchanged at the end of the audit. 22 December 2026, 04:50–05:46 PT. I read every line of `main.tex`; all proofs were read twice. I did not open the files of the other paper audit.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6.**

All statements are correct and all proofs are complete, also those that only the writer had read. One of the minor points should be settled before the paper is released: a published upper bound of the right order for t = cr³ is not cited (finding 1). The same reference is missing in `paper/gef-deviations` and on the sheet N078, where it also contradicts a sentence on the literature (Section 7).

Files in `code_audit1/`: `fixes.diff` (findings 1–6), `optional.diff` (an extension, Section 5; it needs a second check), `gef-deviations_credit.diff` and `N078_credit.diff` (Section 7), `check_paper.py/.txt`, `check_optional.py/.txt` (own computations).

## 2. The proofs

"Correct" means: complete and correct after a line-by-line check.

| Statement | Verdict | What I checked in particular |
|---|---|---|
| Lemma 2.1, white noise, (2.2) | correct | ∫f = 0, the mollification for bounded h, the law of \|F̂_{Σ+w}(·+w)\| |
| Lemmas 2.2–2.4, (2.5) | correct | all constants, e.g. −log(1−x) ≤ 2x on [0,½], Σ_{m≠0}e^{−a\|m\|²/2} ≤ 5e^{−a/2} for a ≥ 9; Jensen over the lattice shifts |
| Lemma 3.1(a) | correct | ∂_i∂_j log g = \|(Γ_u)_ij\|² ≥ 0, the FKG inequality on (0,∞)ⁿ, the diagonal terms, different ε_i, singular Γ; passage to the field; ε ↓ 0 |
| Lemma 3.1(b) | correct | V = V′+Y, subharmonicity after rotation of Y; order of the limits ε₂ → 0, ε₁ → 0 |
| Lemma 3.2 | correct | the independent copy; monotonicity in Γ |
| Lemma 4.1 | correct | covariance 2e^{−d²/4−d′²/4−\|z−z′\|²/8}; Schur's test with μ = 1/(32π); the error is a surface term C\|Ω\|/ℓ |
| Lemma 4.2, Proposition 4.3 | correct | finiteness of the four functions, continuity of convex limits, the lower bound with a fixed Θ; the o(r²) exceptional squares |
| Section 4.2 | correct | see Section 3.1 below |
| Section 4.3, (1.3) | correct | Jacobian, cancellation of the norm, V, h_k, x_k, asymptotics of Σlog k!, the end point by Fatou's lemma |
| Section 4.4, (4.6) | correct | 2\|s\|log(1/\|s\|) < ½ for \|s\| ≤ 1/10; at most n_L points |
| **Section 4.5** (convexity of p−q) | **correct** | Section 2.1 |
| **Lemma 4.4, Proposition 4.5**, (1.4) | **correct** | Section 2.1 |
| **Lemma 4.6** | **correct** | Section 2.1 |
| Lemma 4.7, end of the proof of Theorem 1 | correct | projection onto the entire functions, invariance, the two integrations by parts, N → ∞ with ε fixed; concavity of a_L^ε−C(I)s² |
| Proposition 5.1 | correct | the increments by Lemma 3.1(a) with w^{(j−1)} ≤ β_j 1_{Q∖E_j}; the case w = 2/π on a set of positive measure |
| Propositions 5.2, 5.3 | correct | mean and variance over the copy, Cantelli's inequality with c₁ independent of r and ε; ε → 0 through M_η, also where J is affine |
| Theorem 2, Remark 5.4 | correct | uniqueness and continuity of θ(κ), both bounds of the principle, (1.7), (1.8) |
| Theorem 3 | correct | (6.1) by monotone convergence, both directions of the criterion, the real-analytic case, attainment in (d) also for κ > κ₊ |
| Lemmas 7.1–7.3, Theorem 4, Remark 7.4 | correct | the Orlicz function, θ_i → θ_* ≤ 4/A₊, weak compactness in L¹ in (b) |
| Section 8.1, Lemma 8.1 | correct | b ≤ ½\|y\|², I_h(tc) ≤ tI_h(c), the comparison (8.1), the function g |
| **Lemmas 8.2–8.4, Theorem 5** | **correct** | Section 2.1 |
| Theorem 6 | correct | the five cases; at t = r² both expressions are 4rt/A₊(1+o(1)) |

### 2.1 The proofs that only the writer had read

1. **Section 4.5: complete and correct.** ρ and G are independent, |Ĝ|² ≤ N, and ψ_ε(ρv) = log ρ+ψ_{ε/ρ}(v). M(s,·) is monotone, and it changes by at most |s||D||log(η/η′)|. For s ≤ 0 the part ρ > B contributes at most e^{M(s,ε/B)}, for s ≥ 0 the part ρ < 1/B at most e^{M(s,Bε)}; this is absorbed because E ρ^{s|D|} = e^{|D|(q(s)+o(1))} and q ≥ 0. B depends on s, but the limit η → 0 is taken for each s separately, and m(·,η) is convex for each η. So p−q is convex on (−2/π,∞). The case s ≥ 0, which the paper leaves to the reader, works with the same two expressions.
2. **Section 4.6: complete and correct; p(−2/π) = (log 2π−γ)/π.** Lemma 4.4: the induction gives ΣL_{A_i} ≤ ΣL_{E_j}, and t²k_t → |D|. Proposition 4.5: K = N(3τ−3τ²+τ³) ∈ [τN,3τN]; dϱ has mass (2N−2β)/(2K) = 1 and is non-negative; (4.10) has the right constant Γ(K)/Γ(N). Step 3: (4.11) needs only x−N log x ≥ N−N log N; (ii) is the Vandermonde identity (finding 5); (iii) and (iv) use (4.11) only for t ≤ N, which is enough since max(y,|w_k|²)^{−σ} ≤ max(y,min(|w_k|²,N))^{−σ}; 1+Cσ² per point follows from E cosh(σ(X−X′)). Step 4: with σ = c₁τ² the exponent is at most −c′τ⁴N+Cτ²log N+log(CN/σ), and τ⁴N ≥ τ^{−2}. In the conclusion one may divide by |D| ≤ πN because p ≥ 0. (1.4) follows by convexity, since the upper bound at −2/π is attained.
3. **Lemma 4.6: complete and correct.** Both inequalities (4.12) are cases of (3.2), with the weights |s|1_Q, |s|1_{Q′} on the grid and α on the points of S and S′. The passage α ↑ 2 is allowed, because the densities are bounded and continuous. The space {**σ**G} with the norm of G in L²(e^{−δ|z|²}) lies in the space of the functions that vanish on S, with an embedding of norm at most C_H; this is C_H²K_S ≥ δ**σσ̄**e^{δzw̄}. The exponent s/δ is in [−2/π,0), so (4.1) applies, and the bound is independent of ε. The density of (F̂(l))_{l∈S} at 0 is at most (πν₋)^{−|S|} ≤ 1.
4. **Sections 8.3–8.6: complete and correct.** The coefficient λ_r is a fixed number, so N coefficients correspond to N zeros and no integration over a leading coefficient is needed; Lemma 8.2 holds for every λ_r ∈ (0,1]. (8.4): I recomputed κ_β = β²(½log β−¼), also numerically. Lemma 8.3: the sup bound for |P_r|, the maximum principle for v̂, and the smearing radius r^{−4} cost only O(r² log r). Lemma 8.4: λ_r = e^{−δr²} makes Σ_{k<N}|ζ_k|² → 0 on 𝒢′; the price is 2αδ.
5. **Smaller changes: correct.** Proposition 5.1 with w = 2/π, Remark 5.4, Lemma 2.4 for translates of the lattice, Lemma 7.1, and the estimate of x_k (x_k = (k+1)/j · P{Poi(N) = N−j} ≤ Ne^{−j²/(2N)}).

## 3. The special points

1. **Existence of the free energy.** For s < 0 the logarithm of the moment is superadditive (Lemma 3.1(a)), and the part of a large square that is not covered contributes at least 0; so the limit is a supremum, also in the critical case s = −2/π. For s > 0 the paper does not use superadditivity. It compares with ψ_ε, where disjoint squares become independent with a surface error, and removes ε by the independent copy; the error s(δ+½C_δ²ε²) is uniform in L. Independence of the shape is not stated; it follows in two lines (finding 2).
2. **The variational formula at t = κr.** Upper bound: splitting into f₊ and f₋ by Lemma 3.1(b), level sets for f₋. Lower bound: Proposition 5.3. Both give the same J, for every κ > 0 and also on the affine part. **There is no gap between upper and lower bounds**, neither here nor in Theorem 4(a) or Theorem 5.
3. **One formula for all t.** Correct. For t ≪ r it needs J(κ) ~ κ²/(2σ²‖Δh‖²) and Theorem A(i), for r ≪ t ≪ r³ the slopes 4/A₊ of J at ∞ and of I_h at 0 and Theorem A(ii), for t ≍ r³ the continuity of I_h, for t ≫ r³ Theorem A(iii). I compared all quoted statements with `gef-deviations` 2.4 and `tsirelson-moderate` 1.2; numbers and hypotheses agree. With finding 3 the upper bound for r ≪ t ≪ r³ no longer depends on the interpolation theorem. The excluded case ±h ≤ 0, t/r³ → ‖h‖₁/π is a real exception: without a condition on {h ≠ 0} the formula is false there (Section 5).
4. **Smoothness of h.** Theorem 2 needs C² (used for f continuous and bounded). Theorem 4 gives the exact class of bounded functions for which the speed at t ≍ r is r². Theorem 5 needs only continuity. The text says this correctly.
5. **p(−2/π).** Correct, see 2.1. The upper bound comes from an exact product formula, which I confirmed by simulation for N = 2, 3, 4, 6; the lower bound is Proposition 4.5.
6. **What was asked, what is answered.** Nazarov and Sodin (ICM 2010, Section 1.4.4) state that there are no results for t comparable to or much larger than r. The quotation is exact. The paper gives the asymptotics of the logarithm of the probabilities to first order for all these t, with the exception in item 3. The introduction and "What stays open" say so without exaggeration.
7. **Part A4 (regularity of p) and Section 7 of the status file.** Nothing has to be added: all statements of `NOTE_A4.md` are in the paper (Theorem 1(b),(c), Theorem 3(b),(c), Remark 7.4), with the credits, and the two unproved points are in "What stays open". I checked the references that the writer had not opened; see Section 6.

## 4. Findings (all MINOR; `fixes.diff` contains all of them)

In each case the old text occurs exactly once in `main.tex`.

**1. Credit for t = cr³ (Section 1.4).** The paper says that an upper bound e^{−c′r⁴} "is stated without proof" in the literature. There is a published proof. A. Drewitz, B. Liu and G. Marinescu, *Gaussian holomorphic sections on noncompact complex manifolds*, J. Inst. Math. Jussieu 24 (2025), 1197–1262 (arXiv:2302.08426), Theorem 1.2, prove P{|⟨p⁻¹[Div ψ_p]−c₁(L,h),φ⟩| > δ} ≤ e^{−cp^{n+1}} for smooth test forms φ with compact support. The scaled Bargmann–Fock space is their Example 3.5; for n = 1 and p = r² this is P{|n̄(r,h)| > δr²} ≤ e^{−cr⁴} for h ∈ C₀^∞. For compact manifolds the result is Theorem 1.5 of B. Shiffman, S. Zelditch and S. Zrebiec, *Overcrowding and hole probabilities for random zeros on complex manifolds*, Indiana Univ. Math. J. 57 (2008), 1977–1997 (arXiv:0805.2598). These are upper bounds with an unspecified constant, so Theorem 5 is still new.
- Old: `An upper bound of the form $e^{-c'r^4}$ for the probabilities is stated without proof in \cite[Section~8.5]{GN19}.`
- New: `For smooth $h$ the upper bound $\PP\{|\nbar(r,h)|>cr^2\}\le e^{-c'r^4}$ follows from a theorem of Drewitz, Liu and Marinescu on Gaussian holomorphic sections \cite[Theorem~1.2 and Example~3.5]{DLM}; a bound of this form was stated before, without proof, in \cite[Section~8.5]{GN19}. For compact manifolds the corresponding bound is due to Shiffman, Zelditch and Zrebiec \cite[Theorem~1.5]{SZZ}.`
- Two new entries in the bibliography, before `\bibitem{FKG}` and before `\bibitem{Ts08}` (text in `fixes.diff`).

**2. Independence of the shape (Section 5.1).** After the proof of Proposition 5.1 insert: `In particular, the squares in Theorem~\ref{thm:p}(a) can be replaced by other sets: we have $r^{-2}\cL(s\one_{rE})\to|E|\,p(s)$ for $-\frac2\pi\le s\le0$ and every bounded Borel set $E$. For $s>0$ the same is true if $|\partial E|=0$. This follows from Proposition~\ref{prop:reg}(b) with $w_1=\one_E$ and $w_2=0$, Lemma~\ref{lem:copy}(a) and \eqref{eq:down}.`

**3. The interpolation theorem is not needed (Sections 5.1 and 9).** The introduction says this for the slope of J only. In fact Proposition 5.2 for θ = 4/A₊ and Markov's inequality give, uniformly in t > 0, log P{r n̄ ≥ t} ≤ −4rt/A₊+r²P(4/A₊)+o(r²), which contains the upper bound in Theorem A(ii). After the proof of Proposition 5.2 insert this formula with two sentences (text in `fixes.diff`). After (9.2) insert: `(The inequality $I_h(c)\ge\frac{4c}{A_+}$ holds for all $c$, since $\cl(v)=\frac1{2\pi}\int v\,\Delta h\,dA\le\frac{A_+}{2\pi}\int|v|\,dA\le\frac{A_+}4\,\cE(v)$ for $v\in\cV$.)`

**4. Length of the abstract.** With the macros written out it has more than 1920 characters, the limit of arXiv. Replace "Together with the results of two companion papers … close to the largest possible value." by `Together with two companion papers this gives one formula for the logarithmic asymptotics of the probabilities, uniformly in $t$, except if $\pm h\le0$ and $t$ is close to its largest possible value.` Then it has 1917.

**5. Step 3(ii) in Section 4.6.** The formula E_μ|T(z)|² = h′_nΣ|z|^{2k}/h′_k is correct, but "by the orthogonality of the monomials" is too short. New: `(ii) The product $\prod_{i<j}|z_i-z_j|^2\,|T(z)|^2$ is the square of the modulus of the Vandermonde determinant of $z_1,\dots,z_n,z$. By the orthogonality of the monomials this gives $\E_\mu|T(z)|^2=h_n'\sum_{k\le n}|z|^{2k}/h_k'$.`

**6. A letter used twice.** `\varrho` is the radius of the disc in Sections 4.2 and 4.5 and a probability measure in Section 4.6. In Section 4.6 write `d\varpi` for the measure (four places).

`fixes.diff` was tested on a copy: `patch -p1` applies, three runs of pdflatex, no warnings, 26 pages, md5 of the result `7905c351e0c8e3d144f426bba4e824ce`.

## 5. Optional: the case that Theorem 6 excludes (`optional.diff`; needs a second check)

The paper leaves out ±h ≤ 0, t/r³ → c_* = ‖h‖₁/π. The methods of Section 8 give the following. Let h ≤ 0, G = {h ≠ 0}, and let I_h(c_*−) be the limit of I_h(c) as c ↑ c_*.

- **Proposition.** Suppose that for some x₀ the closure of G is contained in x₀+λ(G−x₀) for every λ > 1, for example that G is convex. Then r^{−4}log P{F has no zeros in rG} → −I_h(c_*−), and for h ∈ C²₀ the formula of Theorem 6 holds for all t₀ ≤ t < r³‖h‖₁/π.
- **Remark.** A condition on G is needed. For h(x) = −(1−4|x|²)²(1−|x|²)³ in the unit disc and 0 outside, G is the disc without the circle |x| = ½. Almost surely no zero lies on the circle |z| = r/2, so P{r n̄ > t} decreases to the hole probability of the disc D_r, e^{−(e²/4+o(1))r⁴}, as t ↑ c_*r³. But I_h(c_*−) ≤ (e²/16)(1−log 2) < 0.15, while e²/4 > 1.8. So for some t(r) < c_*r³ the formula of Theorem 6 is wrong by a factor larger than 12.

Idea of the proof: functions v_k with ℓ_h(v_k) → c_* have a limit v with Δv = −2 in G and energy at most I_h(c_*−). The function λ²v(x/λ) has Δ = −2 in a neighbourhood of the closure of G and energy λ⁴𝓔(v). After smoothing, the construction of Lemma 8.4 gives polynomials without zeros near rG and with |P_r(rx)| ≥ e^{−C r²} on G, where C does not depend on α; for large α the function F−P_r is smaller, and so F has no zeros in rG. The full text is in `optional.diff` (one page; it can be applied with or without `fixes.diff`; no warnings; 27 pages). It changes one sentence after Theorem 6 and one in "What stays open". For the hole probability it cites A. Nishry, IMRN 2010, no. 15, 2925–2946 (disc) and Section 9 of [NW] (Jordan domains with a piecewise smooth boundary). A discretized minimum problem gives 1.847 for the disc (e²/4 = 1.8473) and 0.1415 for the disc without the circle ((e²/16)(1−log 2) = 0.1417); see `check_optional.txt`.

## 6. Citations

- Read in the sources, statement and credit correct: [NS10] Section 1.4.4 (quotation exact); [Ts08], [Ts19] (condition t log²r/r → 0); [GN19] Section 8.5; [ButT] Theorem 5.2 and the remark that the class of [ZZ] does not contain this case; [ZZ] (smooth metrics on O(1), Bernstein–Markov condition); [But]; [NW] (Dirichlet integral with obstacle); [DGW]; [Kri]; [LOS] Theorem 2 (real vectors, negative powers and a convex function); [BCE] Theorem 1 (it gives superadditivity for s > 0, as the paper says); [Cha] (same projection argument).
- From reviews and from [LOS]: [Wei] proves the inequality for negative exponents also for permanental vectors, which covers |V_i|² for circular complex vectors, so the credit for w = 0 is right. [Be], [CE]: the reviews confirm the subject and the symmetry or orthogonality assumption; [Ho] is used for the standard L² estimate.
- Data of all published references compared with Crossref or zbMATH: correct. [SW]: zbMATH has 107–113, as in the paper (Crossref has 107–114). No reference is uncited or missing.

## 7. The same credit in other texts

- `paper/gef-deviations`, version 2.4 (md5 `0fb14e759d0d5e647af768bb6b45c33f`): the sentences "it was the only unconditional estimate for smooth linear statistics in the range t ≳ r that we found in the literature" and "we found no unconditional large or huge deviation result … other than Sodin's estimate and the bound of [GN19, §8.5]" are not correct in view of Drewitz–Liu–Marinescu. `gef-deviations_credit.diff` corrects them and adds both references (tested on a copy, no warnings, 25 pages). The theorems there are not affected.
- Sheet N078 (md5 `004c3d950b6a03421100bd7a80b823d1`): the same correction in three sentences, `N078_credit.diff` (tested on a copy).
- The patches in Section 6 of `STATUS.md` for the two companion papers: every old text still occurs exactly once, and the theorem numbers quoted there are right.

## 8. Novelty

Searches on 22 December 2026 in arXiv, Crossref, zbMATH, HAL, DataCite and Zenodo, the index of the World Research State and Hexagon: linear statistics, deviations, exponential moments and free energy for zeros of Gaussian entire and analytic functions, random polynomials and random holomorphic sections, 2008–2026. Apart from the papers in finding 1 I found nothing that overlaps with Theorems 1–6. Recent papers on the Gaussian entire function (sum rules for zeros, arXiv:2610.23697; sampling, arXiv:2508.20746; smallest distances, arXiv:2604.26316; hole events with other weights, arXiv:2602.24193) treat other questions. The sentence "As far as we know, Theorems 1–6 are new, except for the facts that we have quoted" is justified after finding 1.

## 9. House style

Author line and pdfauthor are correct. The disclosure sentence is there once, in the unnumbered Acknowledgments. No forbidden names, no e-mail addresses, no internal words. The text claims nothing beyond the theorems. Three runs of pdflatex: no warnings, 26 pages. Some labels are never used; this has no effect.

## 10. Own computations (`check_paper.txt`)

Independent of the writer's script: the inequality (3.2) for three correlated variables by quadrature; Σ_N by the product formula and by simulation (N = 2, 3, 4, 6) and its asymptotics up to N = 50000; moments of ∫_D U for three discs and five values of s, with a rough extrapolation that lies between q(s) and the bound (1.3) for s < 0 and above q(s) for s > 0; the estimates (ii)–(iv) of Section 4.6 for the exact determinantal process; the kernel inequality in Lemma 4.6 for a 5×5 part of the lattice 3Z² (smallest eigenvalue 0 up to rounding); the identities in Lemma 4.7 for N = 1, 2; the density of the zeros in Section 8.4 (total mass 1 for N = 2, 3), κ_β, and the energy e²/4 of the hole in the unit disc. Everything agrees with the paper.

## 11. Files

| file in `code_audit1/` | md5 |
|---|---|
| `fixes.diff` | cba16d5856a6dbdab00ee3b27a7b2cc5 |
| `optional.diff` | a8d3c9a05ee7bbc0d0485ffd014b98d6 |
| `gef-deviations_credit.diff` | b4750b8cc29eae191423dd8d76a5c7dd |
| `N078_credit.diff` | 9f4f6857459548a5faa5287156d23577 |
| `check_paper.py` | 14184183e1bf371734d1f8f793cd3ef3 |
| `check_paper.txt` | 548869167e7f8309311d9f08c77b9dd1 |
| `check_optional.py` | c4345a70a0d49b73b29de4e4f14c5cc6 |
| `check_optional.txt` | 82424cd5f209c7760ab1056454ee535d |
