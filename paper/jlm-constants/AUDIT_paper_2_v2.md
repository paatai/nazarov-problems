Curated by Paata Ivanisvili

# Paper audit 2 of version 2 of `paper/jlm-constants` (problem N076)

**Final version, 22 December 2026, 04:26 PT.** The first version with the same verdict was saved at 03:49 PT. Section 8 (optional) and Section 9 (comparison with audit 1) are later additions.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4** (and four missing arXiv numbers). No theorem, no proof and no constant changes in substance.

- Audited file: `main.tex`, md5 b6c28e3c86f8e0e4302d645790259c76 (1018 lines, 22 pages); `main.pdf`, md5 da0174c8dd163d0d72834c284a3e8f27.
- The audit began with md5 d3451bd60f13a1434ba058ee82baa503. That file was replaced at 03:25 PT. The two texts differ only in the proof of Lemma 3.1 and in one parenthesis of Lemma 2.5 ("hence also to S"); both changes are right. Everything below holds for the new file.
- I read every proof twice, line by line, and derived each formula again. The second reading was of the new file.
- Verdict, statement table and corrections 1–4 were made without `AUDIT_paper_1_v2.md` and `code_audit1_v2/`. I opened these only after my report had been saved with its verdict (04:20 PT, md5 52bfe34a87e89617f07db293d05e6110); see Section 9. The two reports on version 1 were not used.
- **For the merge use `code_audit2_v2/fixes_merged.diff`**: it contains the corrections of both audits.

## 1. The answer and the question as printed

The question is in arXiv:1003.4237, Section 1.4.3, p. 8 of the PDF. The quotation in Section 1.1 agrees with it word for word. It asks to show that for α ≤ 2 and δ > 0 the limit of r^{−φ(α)} log P{|n(r) − r²| > δr^α} exists, and to find its value.

- *Range.* φ is defined there for α ≥ 1/2 (Theorem 1.3 of the survey), so the question is about 1/2 ≤ α ≤ 2. Theorem 1.1 covers this whole range and every δ > 0, for the same two-sided event.
- *Value.* It is explicit for every α except α = 1. At α = 1 the value is −J(δ), a Legendre transform of a limit, with a variational formula, both asymptotics and a rate of convergence. The abstract, Section 1.2 and Section 1.5 say plainly that no closed formula is known. I see no overclaim.
- *The sheet N076* gives the same answer L(α,δ) for every α. The paper proves more than the sheet in three places, all listed in STATUS.md and all checked here: the full range √r ≪ t ≪ r in Theorem 1.3, the uniform error Ct log(t/r) in Theorem 1.4, and Corollary 1.5. These fill the two gaps between the scales that the sheet still lists under "What remains open" (r(log r)^{−15} to r, and r to r(log r)^{1/2}). That sentence of the sheet can now be replaced by Corollary 1.5.

## 2. Statements

"Complete" means: the proof in the paper is complete and correct as printed.

| Statement | Result | Points checked with most care |
|---|---|---|
| Lemma 2.1 | complete | Jensen in D(w,5), Harnack, zeros inside and outside the circle of the arc |
| Lemma 2.2 | complete | lower bound e^{−CJ log(J+1)} of the covariance from a disc of radius 1/4; density ratio (3/τ)^N; 2qR ≤ J with J ≍ q² log(q+1); result exp(C(1+q)⁴n). The use of (2.11) needs d² ≥ 24J, that is C₃ ≥ 118; this is covered by "C₃ large enough" |
| Lemma 2.3, Cor. 2.4 | complete | |
| Lemma 2.5 | complete | P(B_j) ≤ Ce^{−cj²}; sum over the largest bad index; the constant does not depend on the number of arcs |
| Lemma 3.1 | complete | sectors with opening up to 2π; distance to both bounding rays at least x_j/π |
| Prop. 3.2 | complete | nodes of one level are disjoint; N even in the case of the circle; Σ 2^{−k}q_k⁹ < ∞ |
| Lemma 3.3 | complete | L ≤ L_r ≤ 2L; the sectors tend to a strip; uniform integrability |
| Lemma 4.1 | complete | both Hölder inequalities; lim sup Λ_L* ≤ Λ*; no differentiability of the limit is used |
| **Lemma 4.2 (new proof)** | complete | Riemann sum of the entropy; mean by Jensen's formula and the Poisson law; entropy inequality |
| Theorem 1.2(a), (b) | complete | J is finite, continuous and strictly increasing on [0,∞) |
| **Prop. 5.1 (new proof)** | complete | mixed derivative of the covariance of circular means; both coefficients. One reference in the proof does not cover r < 1/2, see fix 2 |
| Lemma 5.2, Theorem 1.2(c) at 0 | complete | V_L/L → c₁/(2π) |
| **Theorem 1.3, full range √r ≪ t ≪ r (checked once before)** | complete | order of the limits r → ∞, L → ∞, q → 1; speed t²/r |
| Lemma 6.1 | complete | circulant determinant, Fischer–Hadamard, factor (1+2s)^M |
| **Theorem 1.4, upper bound (6.8), as stated (not checked before)** | complete | choice s = Q/2 − 2 log a; M ≍ t; −log(Mλ_k) loses only a constant because t ≥ r; so the error is Ct log(t/r) also for t of order r |
| **Theorem 1.4, lower bound, Lemmas 6.2–6.4 (new proof, not checked before)** | complete | both signs; t of order r² with k near 0; ε(u) ≤ Ca^{−4}; the constant C₆ does not depend on B, so B = max(2C₆,1)+1 is allowed |
| Theorem 1.2(c) at ∞ | complete | K = 2, t = δr, r → ∞ |
| **Corollary 1.5 (checked once before)** | complete | subsequences with t/r → 0, a positive number, ∞ |
| Theorem 1.1 | complete | α = 2: Z_{1+δ} < Z_{1−δ} for 0 < δ < 1, and the lower event is empty for δ ≥ 1 |
| Lemmas 7.1–7.4 | complete | exponents 7/8 and 1/8; compactness and continuity of e on {h ≤ c₀} |
| Theorem 1.6 | complete | entropy of the averaged block measure; its mean flux; Fenchel–Moreau for g |
| Theorem 1.7, Remark 8.1 | complete | uniqueness of λ(δ); test function for large δ; 2√π = ζ(3/2)/(2c₁) |

So the statements that STATUS.md lists as "once" or "not yet" are now checked.

## 3. Corrections

All are in `code_audit2_v2/fixes.diff` (use `patch -p1` in the paper folder). Each old text occurs exactly once. The corrected file compiles in three runs without warnings and without overfull or underfull boxes, 22 pages.

**1. MINOR. Credit for the variance of n(r).** Section 5.1 says that the explicit formula (5.1) was not found in the literature. An exact formula was known: T. Prosen, J. Phys. A 29 (1996), 4417–4423, arXiv:chao-dyn/9612005, equations (29) and (30). He writes the variance for a disc with one integral over [0,1] and deduces σr + O(1/r) with σ ≈ 0.36847. Forrester and Honner say this in their paper, directly after (4.16). His formula and (5.1) agree to 14 digits for r = 0.5, 1, 2, 5. The number c₂ does not occur in his paper.

- Old (Section 1.1): `by Forrester and Honner \cite{FH99}. Large fluctuations of $n(r)$ obey`
- New: `by Prosen \cite{Pr96}, with a numerical value of $c_1$, and by Forrester and Honner \cite{FH99}. Large fluctuations of $n(r)$ obey`
- Old (Section 5.1): `The asymptotics \eqref{eq:var-intro} are due to Forrester and Honner \cite{FH99}; for analogous results` … `We have not found the explicit formula \eqref{eq:var-exact} and the second term of the expansion in the literature.`
- New: `Prosen \cite[(29), (30)]{Pr96} found an exact formula for $\Var n(r)$ with one integral over $[0,1]$ and deduced that $\Var n(r)=\sigma r+O(1/r)$ with $\sigma\approx0.36847$. The value $\sigma=c_1$ is due to Forrester and Honner \cite{FH99}; for analogous results` … `The formula \eqref{eq:var-exact} is another form of Prosen's. We have not found the second term of the expansion in the literature.`
- New entry `Pr96` in the bibliography.

**2. MINOR. Proof of Proposition 5.1.** The proposition is for every r > 0, but (4.3), which is used for the moments of n(2r), needs a radius of at least 1.

- Old: `and $n(x)\le n(2r)$ for $x\le2r$, where $n(2r)$ has finite moments by \eqref{eq:decomp}.`
- New: `and $n(x)\le n(r+1)$ for $x\le r+1$, where $n(r+1)$ has finite moments by \eqref{eq:decomp}.`

**3. MINOR. Credit for the white noise.** Section 1.3 says that the representation of F by white noise is due to Tsirelson. He calls it well known (proof of Theorem 5.25 in arXiv:1909.03238, with a reference to a book of 1968).

- Old: `The representation of $F$ by white noise, the splitting of $F$ into independent parts by cutting the noise along lines, and H\"older's inequality iterated over a hierarchy of scales are due to Tsirelson \cite[Sections~1, 4, 6 and~7]{Ts08}, \cite[Theorem~5.25]{Ts19}.`
- New: `The representation of $F$ by white noise is well known; see the proof of \cite[Theorem~5.25]{Ts19}. The splitting of $F$ into independent parts by cutting the noise along lines, and H\"older's inequality iterated over a hierarchy of scales, are due to Tsirelson \cite[Sections~1, 4, 6 and~7]{Ts08}, \cite{Ts19}.`

**4. MINOR. One more paper on the winding number.** J.-M. Azaïs, F. Dalmao and J. R. León, Ann. Inst. Henri Poincaré Probab. Stat. 59 (2023), 1183–1202, arXiv:2004.10333, prove the asymptotics of the variance and the central limit theorem under weaker conditions.

- Old: `variance and central limit theorem are in Buckley and Feldheim \cite{BF18}.`
- New: `variance and central limit theorem are in Buckley and Feldheim \cite{BF18}, and in Aza\"is, Dalmao and Le\'on \cite{ADL23} for more general processes.`
- New entry `ADL23` in the bibliography.

**Cosmetic.** arXiv numbers for BDFZ20 (1709.06760), NY25 (2403.03603), ST04 (math/0210090) and ST05 (math/0312258), as the other entries have them.

## 4. Citations

"Original" means that I opened the text and compared the statement.

| Source | Checked | Result |
|---|---|---|
| NS10 | original: Section 1.4.3, Theorem 1.3, Corollary 1.2, the constant 3e²/4 | right |
| NSV08 | original: Theorem 1; Section 3.2 ends with exp(−cR^{3α−2}), no logarithm | right |
| Kr06 | original: Theorems 3 and 4 | right |
| Ni10 | original, versions 1 and 2: 3e²/4 and e²/4, error O(r^{18/5}) | right |
| ST05, ST04 | original: Theorem 2 of ST05 | right |
| GN19 | original: Theorem 6; Section 4.4 ("We leave the details for the reader" is about the cases p > 1); (8.1) and Section 8.2 | right |
| GN18 | original: Theorem 5.2 and the remark on 1 < a < 2 | right |
| FH99 | original: (4.16) gives c₁ after multiplication by 2πr | right; names Prosen, see fix 1 |
| NS11 | original: Theorem 1.1, Lemma 2.2 | right |
| FL22 | original: Propositions 1.2 and 2.4; the regime 1/2 ≤ γ ≤ 1 is covered there | right |
| JLM93 | not freely available; (2.9a), (2.9b) confirmed only through FL22, which names these two formulas for the same rate function | right as far as seen |
| AFH26 | original: abstract and introduction | right |
| BS17, SWY23, BF18 | original: Theorem 1 of BS17, abstracts of the other two | right |
| LEH09 | original: Section 4, the quotation is exact | right |
| BNPS18 | original: Section 2.1, Lemmas 10 and 15 | right |
| Ts08, Ts19 | original: Sections 1, 4, 6, 7; Theorem 5.25 | right, except fix 3 |
| BDFZ20, NY25 | abstracts | right |
| SZ08, all journal data | Crossref | right |
| DZ98, HKPV, DLMF | from memory; the expansion 10.40.1 was computed again | right |

## 5. Novelty

Nothing found that contains Theorem 1.2, 1.3, 1.6 or 1.7, or Theorem 1.4 for 1 < α ≤ 4/3. The attribution to Ghosh and Nishry in the table and in Section 1.3 is fair. Searched on 22 December 2026, 03:35–04:08 PT:

- *arXiv* (15 queries: Gaussian entire function; Jancovici–Lebowitz–Manificat; random complex zeros/zeroes; Gaussian analytic functions with large deviation; zeros with moderate deviations; winding with large deviations; overcrowding; hole probability; charge fluctuations). All 22 papers with "Gaussian entire function" in the abstract were seen.
- *Crossref* since 2019 (4 queries), *zbMATH* (3), *HAL* (3), *DataCite* (5, and 3 for Zenodo alone), a general web search (2).
- *Hexagon*: catalogue and API, 20 queries (Gaussian entire, Jancovici, random zeros, winding, large deviation, classes 60F10 and 30B20): no related text.
- *World Research State*: the complete index of its 12,195 papers and of its 17,678 questions (both read at 04:08 PT). No paper there takes a question from NS10, NSV08, NS11, GN18, GN19, FL22, BS17, BF18, Ts08, Ts19, Kr06, NY25 or AFH26. By title and by question there are only near misses (holes and overcrowding for determinantal processes, basins of the Gaussian entire function, the signed charge of zeros).
- *Seen and not relevant for the claims*: arXiv:2610.23697 (sum rules), 2605.17296, 2602.24193 (holes for other weights), 2406.20003 and 2012.12298 (variance of the charge), 2303.14808 (real zeros), 2609.08991 and 2609.06583 (Hardy–Szegő zeros), 2610.34229 (annuli), Zenodo 25225186 and 25035326.

## 6. Style and build

- Author line, `pdfauthor` and running head: `Curated by Paata Ivanisvili`. Version line: Version 2.0, 22 December 2026.
- The sentence of the acknowledgment occurs exactly once. No other product, company, model or assistant names; no e-mail addresses.
- Three runs of `pdflatex`: 22 pages, no warnings, no overfull or underfull boxes, no undefined references. The text of the PDF in the folder is identical with my build.
- Unrefereed preprints are marked as such.

## 7. Numerical evidence

`code_audit2_v2/check_v2.py`, output `check_v2.txt`; nothing in the audit depends on it.

- Formula (5.1), Prosen's formula and c₁r + c₂/r agree; r³ times the remainder tends to 0.01397.
- Z_p of (1.5) and the formula of Ghosh and Nishry agree for seven values of p; Z₀ = e²/4.
- Lemma 4.2: the exact mean of n(r) for a function s with two bumps tends to δ.
- Theorem 1.4: for r = 30, 200, 1000 and t/r = 4 to 120, both signs, the two bounds of the proof differ from −r⁴Z by at most 20 t log(t/r), and the factor does not grow with r or t/r.
- Section 6.4: in all of 1600 samples of the conditional law (r = 10, 16; t/r = 3, 5; both signs) the event ±(n(r) − r²) > t occurred.

- `code_audit2_v2/check_p.py`, output `check_p.txt`: simulation of Φ(T) on 200,000 samples for T = 1 to 32. The slope of log E e^{θΦ(T)} in T is 0.00727 for θ = 1/2 and 0.0289 for θ = 1; (c₁/4π)θ² gives 0.00733 and 0.0293. The slope of Var Φ(T) is 0.0583; c₁/(2π) = 0.0586. So the constant in Theorem 1.2(c) at 0 is confirmed by a computation that uses only the covariance of the process.

## 8. Optional addition: p is differentiable

Section 1.5 says that it is not known whether p is differentiable. It is. The text with a complete proof is in `code_audit2_v2/optional_differentiability.diff`. **It has been read only by me and needs a second reader before it is used.** It is not a part of the verdict.

*New Theorem 1.8.* (a) p is continuously differentiable on ℝ. Hence I and J are strictly convex, and every Q at which the maximum in Theorem 1.6(b) is attained has the mean flux e(Q) = p′(θ). (b) For |θ| ≤ Θ and all T ∈ ℕ, |p(θ) − T^{−1} log E e^{θν_T}| ≤ K(Θ)/T, and the same for Φ(T). For bounded θ this replaces the rate T^{−1/8} of Theorem 1.6(c) by 1/T.

*Proof in three steps.*
1. Lemma 7.5: the error Δ_{m,n} of one cut agrees with the error computed from the noise in D strips on each side, up to Ce^{−cD²}, outside an event of probability Ce^{−cD²}. This is the one-arc estimate in the proof of Lemma 2.5.
2. Lemma 7.6: let ϱ_n be the law with density e^{θΦ(n)}/Z_n. The integral γ(m,n) of e^{q|Δ_{m,n}|}, q = 8Θ, against ϱ_m ⊗ ϱ_n is bounded uniformly in m and n. For a function of the noise near the cut, two further cuts and Hölder's inequality give the factor G^{1/2}, where G is the maximum of γ(k,l) over k + l < m + n. The factor e^{CD} of the density near the cut is beaten by e^{−cD²}. So γ(m,n) ≤ C·G^{1/2}, and induction on m + n gives the bound. It follows that Z_{m+n}/(Z_m Z_n) lies between two positive constants, which is (b).
3. If p had a corner at θ₀ with one-sided derivatives x₁ < x₂, then by (b) every limit law μ of Φ(T)/T under ϱ_T would have atoms of mass at least e^{−2K} at x₁ and at x₂. Cutting [0,T] at λT and using step 2, μ would have an atom of mass at least c₀ at λx₁ + (1−λ)x₂ for every λ ∈ (0,1), with the same c₀. This is impossible.

*What changes.* If it is accepted, the sentence "nor whether p is differentiable" on the sheet N076 changes too. In the paper: a theorem after Theorem 1.7, one sentence in Section 1.5, one in Section 4.1, and the new Section 7.5. No existing number changes. The diff applies to the audited file alone, after `fixes.diff` and after `fixes_merged.diff`; each time three runs give 24 pages without warnings.

*Evidence.* In the simulation log Z_{2T} − 2 log Z_T stays bounded: for θ = 1 it is 0.013, 0.019, 0.018, 0.017, 0.016 for T = 1, 2, 4, 8, 16.

## 9. Comparison with audit 1

Audit 1 (md5 96cf7da8ef7cc0e7e2f7442e8110f68d) has the same verdict: ACCEPT WITH FIXES, no fatal and no major issue. It confirms the same statements, also the three that had been checked once or not at all. Its seven minor issues are right. Three of them are also in my list (moments of n near r, white noise, Azaïs–Dalmao–León). About the others:

- *Kiro and Nishry, arXiv:1911.13051, Section 2.1.* I had missed this. Checked in the original: (2.1) with G(z) = e^z gives the integral printed in audit 1, and the geometric series turns it into (5.1); the values agree to 13 digits for r = 0.5, 1, 2, 5. So (5.1) follows in one line from a printed formula. Audit 1 does not have Prosen (1996), who was the first. Both belong in Section 5.1.
- *"We answer it for all these α"*: I agree with the longer sentence. It says at once that there is no closed formula at α = 1.
- *Abstract, scaling by 2π*: right; J is the Legendre transform of 2πp.
- *The survey states (1.3) for α ≥ 1/2*: right.
- *Lacroix-A-Chez-Toine et al.* (finite Ginibre ensemble): the data agree with Crossref.

`fixes_merged.diff` has 17 replacements: all corrections of both audits, with one common text for Section 5.1. Each old text occurs exactly once. Three runs give 22 pages without warnings; all entries of the bibliography are cited. `fixes.diff` alone contains only my corrections.

## 10. Files

| File | md5 |
|---|---|
| `code_audit2_v2/fixes.diff` | 2ab19730edad8674cbe8740c6da59cad |
| `code_audit2_v2/fixes_merged.diff` | c721b2d6a6c03413c0f45bc06be5e688 |
| `code_audit2_v2/optional_differentiability.diff` | 0d2e5d08dbb102a5062d0b464f0459e8 |
| `code_audit2_v2/check_v2.py` | 9c5f2c7d88e80d2f4e29fe1e19070294 |
| `code_audit2_v2/check_v2.txt` | 5b5b28ed99f39fd4b094e3f8b54ad43f |
| `code_audit2_v2/check_p.py` | 00ebcc5e918ab609364eb87f704e1691 |
| `code_audit2_v2/check_p.txt` | f8d8e86a8471cd899c5c2d9feab063af |

`main.tex` was not changed by me. No git command that writes was run.
