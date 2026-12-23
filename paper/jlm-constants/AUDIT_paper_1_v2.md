Curated by Paata Ivanisvili

# Paper audit 1 of version 2 of `paper/jlm-constants`

"The exact constants in the Jancovici–Lebowitz–Manificat law for the zeros of the Gaussian entire function", version 2.0, 22 pages. Audit of 22 December 2026; first version of this report 04:10 PT.

## 1. Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 7.** Every proof was read line by line twice and recomputed. All theorems are proved; no step has a gap. The claim that the limit exists for every α ∈ [1/2, 2] is correct, and it is an answer to the question as it is printed, with one restriction that the introduction should state at the place where the claim is made (issue 3): at α = 1 the value is a rate function without a closed formula. The other issues concern credit (1, 2, 7), precision (4, 6) and one harmless slip in a proof (5).

The fixes are in `code_audit1_v2/fixes.diff` (unified diff, `patch -p1` inside the paper folder). Tested on a copy: it applies without fuzz, three runs of pdflatex, 22 pages, no warning, no overfull or underfull box, no undefined reference.

### The audited file
| | md5 of `main.tex` |
|---|---|
| assigned | d3451bd60f13a1434ba058ee82baa503 |
| at the end of the audit, and the base of `fixes.diff` | b6c28e3c86f8e0e4302d645790259c76 |

The file was changed at 03:25 PT, during the audit. The two texts were compared with `diff`. They differ in two half-sentences: "(hence also to $S$)" in Lemma 2.5 and "As the points of $\gamma'$ are adjacent to $S'$, we can apply …" in the proof of Lemma 3.1. Both additions are correct: a disc that lies in $S'$ lies in $S\supset S'$. So the verdict holds for both texts. (For the comparison I used one file with the md5 of the assigned text from a folder in /tmp that seems to belong to the second audit. I opened nothing else there, and I did not open `AUDIT_paper_2_v2.md`.)

## 2. Statement by statement

"Before" is the number of earlier checks according to `STATUS.md`; a dash means that the lemma is not listed there on its own.

| Statement | Before | Proof complete and correct? |
|---|---|---|
| Theorem 1.1 (the limit for every α ∈ [1/2, 2]) | 2 | yes |
| Theorem 1.2 (a), (b) (existence of p; both large deviation principles) | 2 | yes |
| Theorem 1.2 (c) (J at 0 and at ∞) | 2 | yes |
| **Theorem 1.3, full range √r ≪ t ≪ r** | 1 | **yes** |
| **Theorem 1.4 as stated: uniform for Cr ≤ t ≤ Kr², error Ct log(t/r), both signs** | 0 | **yes** |
| **Corollary 1.5 (all scales √r ≪ t ≪ r²)** | 1 | **yes** |
| Theorem 1.6 (variational formula, rate T^{−1/8}, factor (1+\|θ\|)^{9/2}) | 2 | yes |
| Theorem 1.7 (J ≤ J_G, J_G at both ends) | 2 | yes, also the new short proof |
| Proposition 5.1 (exact variance, two terms) | 2 | yes; one slip for small r (issue 5) |
| Lemmas 2.1–2.4 (one arc, exponential moments for many points, small values) | – | yes |
| Lemma 2.5, Lemma 3.1, Proposition 3.2, Lemma 3.3 (new form of the decomposition) | – | yes |
| Lemma 4.1 (large deviations by approximation) | – | yes |
| Lemma 4.2 (new proof) | – | yes |
| Lemmas 6.1–6.4 (6.2–6.4 are new) | – | yes |
| Lemmas 7.1–7.4 (additivity, mean flux, compactness) | – | yes |

### The parts that are new against version 1.1

**Theorem 1.4, upper bound (Section 6.3).** With a = t/r, μ = r² ± t, Q = r²ψ(μ/r²): c a² ≤ Q ≤ a². Jensen's formula gives A_ϱ − A_r ≥ Q/2 on the event, for both signs, because (μ/2) log(μ/r²) − (μ−r²)/2 = Q/2. The event A_ϱ ≥ 2 log a costs exp(2ϱ − ϱa⁴), and r⁴Z ≤ Ca³r; so it is negligible for large a. In Lemma 6.1 the constant is exact: ∫_{|w|≤1}|w|^{−τ} = 2πs for τ = 2 − 1/s, and each residue class modulo M contains one element of 𝒲. *No factor log r is lost:* −log(Mλ_k) ≤ r²ψ(k/r²) + ½ log(Cr²) − log(ct) + 1, and ½ log r² − log t = −log a ≤ 0. The sum differs from r⁴Z by at most 2Q ≤ 2Kt.

**Theorem 1.4, lower bound (Section 6.4).** Order of the constants: the constants in (6.9), in Lemmas 6.3 and 6.4 and in (6.12), hence C₆, depend on K only; then B = max(2C₆,1)+1; then a is large with respect to B. Only C_B in Lemma 6.2 depends on B, and it enters only the cost of 𝓔. So the choice is not circular. Checked for both signs:
- *Cost.* log(λ_k/λ_m) ≤ Q_m − r²ψ(k/r²) + ½ log(m/k⁺) + 2, also for k = 0. For the upper sign and t ≥ c₃r² the sum of ½ log(m/k⁺) is at most m ≤ Ct, although k may be near 0; for t < c₃r² one has k > r²/2 on 𝒦. The step from m to r² ± t costs C(Bt + a²).
- *Lemma 6.3.* The bound e^{−r²}v_R ≤ Cx^{2m}ta^{−6}λ_m, with the geometric decay on the far side of 𝒦 (ratio at most 1 − c₄a/r, which beats the factor e^{4i/t} for large a), and e^{−r²}v_H ≥ cx^{2m}λ_m r/a. The quotient is Ca^{−5}·t/r = Ca^{−4}. For the lower sign the ratios are r²/(k+1) and (m−i)/r² ≥ 1/(4K); the claim k₂ ≥ r² + c₄t holds because ½ log(k/m) is bounded by a constant that depends on K, while Q_m ≥ ca².
- *Lemma 6.4* and the conclusion: |log(r/r′)| ≥ 1/(2t), E Θ ≤ Ca^{−2}, 2t·2Ca^{−2} = C₆r/a.

**Theorem 1.3.** The two Hölder inequalities are used with an error Cq′λ²N_r, and N_r ≍ r/L; after division by t²/r the error is C(q)/L, uniformly in r. This is why the logarithmic restriction of version 1.1 disappears.

**Corollary 1.5.** The subsequence argument is complete: the three cases of lim t/r use Theorem 1.3, Theorem 1.2 (b) with the continuity of J, and Theorem 1.4.

**α = 1.** The points named in `STATUS.md` were recomputed: τ_J = (64e^{1/4}J·J!·100^J)^{−1}; the bound (2.11) for d² ≥ 24J; the row sums; (3/τ)^N; 2qR ≤ J with J ≍ q² log(q+1), which gives q³(log q)² ≤ Cq⁴; P(B_j) ≤ C exp(−d_j²/32), d_i² ≥ i²/200 − 1, and exp(C(1+s)⁸) uniformly in the length; the angle to the second ray in Lemma 3.1 also for sectors with an angle larger than π; the levels of the tree with the exponent q_k⁹; the argument for λ⁺ ≤ λ⁻ in Lemma 4.1; the Poisson quotient in Lemma 4.2; the entropy of the averaged block measure and its mean flux in Section 7.4; Fenchel–Moreau with compact level sets.

## 3. The question as printed

arXiv:1003.4237, Section 1.4.3, p. 8, was compared word for word. The quotation in the paper is exact, also the formula of the limit and the sentence "The point α = 1 corresponds to the classical large deviations principle." The function φ is defined for α ≥ 1/2 only; so the range is [1/2, 2], as the paper says. Sheet N076 quotes the same text.

- *Existence of the limit:* proved for every α ∈ [1/2, 2] and every δ > 0. Correct.
- *"… and to find its value":* explicit for α ≠ 1. At α = 1 the value is −J(δ), given by a limit, by a variational formula, by a computable approximation with an error bound, and by both asymptotics. The abstract and Section 1.5 say that no closed formula is known. The sentence "We answer it for all these α" says it without this restriction; see issue 3.
- α = 1/2 and α = 2 are known, and the constant 2/3 for 4/3 < α < 2 is due to Ghosh and Nishry. The paper says so in the abstract, in the table and in the text. Fair.

## 4. Citations, checked in the originals

| Citation | Result |
|---|---|
| [NS10] Section 1.4.3, Theorem 1.3, Corollary 1.2; printed constant 3e²/4 | correct; Theorem 1.3 is stated there for α ≥ 1/2 (issue 6) |
| [NSV08] Theorem 1 (α > 1/2), Section 3 (bound exp(−cr^{3α−2})) | correct |
| [Kr06] Theorems 3 and 4 | correct |
| [Ni10] both arXiv versions, 3e²/4 and e²/4, error O(r^{18/5}) | correct |
| [GN19] Theorem 6, Section 4.4 (details for p > 1 left to the reader), (8.1) | correct |
| [GN18] Theorem 5.2 and the remark on 1 < α < 2, no proof given | correct |
| Z_p in (1.5) against the formula of [GN19] | the same (by parts, and numerically to 10 digits) |
| [FL22] Theorem 1.1, Propositions 1.2, 2.4; [JLM93] (2.9a), (2.9b) | correct ([JLM93] through the statement in [FL22]) |
| [BS17] Theorem 1; [SWY23]; [BF18] Theorems 1, 3; [BDFZ20] | correct |
| [LEH09], quotation "are not simple functions, but rather unknown and more complicated functionals" | exact |
| [AFH26] Theorems 1.1, 1.2 | correct |
| [NS11] Theorem 1.1, Lemma 2.2; [FH99]; [SZ08] | correct |
| [BNPS18] Section 2.1, Lemmas 10 and 15 | correct |
| [Ts08] Sections 1, 4, 6, 7; [Ts19] Theorem 5.25 | correct, except for the white noise representation (issue 2) |
| [DZ98] Theorem 2.3.6, Sections 6.2, 6.5.3; [DLMF] 10.40.1 | correct |

All journal data (volume, number, pages, year) agree with Crossref. 26 entries, all cited; no missing and no double label.

## 5. Novelty

Searched on 22 December 2026: arXiv, Crossref, the works that cite [NSV08], [GN18], [GN19], [BF18] in a citation index (up to December 2026), and the web. No earlier result was found for: the limit at α = 1, the upper bound with the constant 2/3 for 1 < α ≤ 4/3, the uniform statement of Theorem 1.4, large deviations of the winding number of a stationary Gaussian process, and the second term of the variance. The formula (5.1) itself is a one-line consequence of a printed formula (issue 1).

## 6. House style

Author line and pdfauthor: `Curated by Paata Ivanisvili`. The disclosure sentence occurs exactly once, in the unnumbered Acknowledgments. No other product, company, model or assistant names, no names of project members, no e-mail addresses, no internal jargon. PDF metadata: creator and producer empty. Outside `main.tex`: `REVISIONS.md` does not begin with the line `Curated by Paata Ivanisvili`.

## 7. Issues (all MINOR), with exact replacements

Every old text occurs exactly once in `main.tex`. All replacements are in `fixes.diff`.

**1. Credit for the variance formula (Section 5.1). The most important of the seven.** The paper says "We have not found the explicit formula (5.1) … in the literature." But Kiro and Nishry (arXiv:1911.13051, J. Lond. Math. Soc. 104 (2021), formulas (2.1), (2.2) and Claim A.2; they refer to Kahane's book, p. 195) have an exact formula for every Gaussian Taylor series. For G(z) = e^z it is

Var n(r) = (1/2π) ∫_{−π}^{π} 2r⁴(1−cos φ) / (exp(2r²(1−cos φ)) − 1) dφ,

and the geometric series gives (5.1) term by term. (Compared numerically for r = 0.5, 1, 2, 3: equal to 10 decimals.) Version 1.1 cited this paper; the citation was dropped in version 2.
- Old: `have an exact formula for the variance of all linear statistics of the zeros. For the disc the variance takes the following form, for which we give a direct proof. We have not found the explicit formula \eqref{eq:var-exact} and the second term of the expansion in the literature.`
- New: `have an exact formula for the variance of all linear statistics of the zeros. Kiro and Nishry \cite[Section~2.1]{KN21}, who refer to a book of Kahane, have one for the number of zeros of any Gaussian Taylor series in a disc; for $F$ it reads` [display] `If one expands the integrand in a geometric series, one gets the formula \eqref{eq:var-exact} below; we give a direct proof. We have not found the second term of the expansion in the literature.` And the entry [KN21].

**2. Credit for the white noise representation (Section 1.3, "The methods").** Tsirelson himself calls the representation well known, in [Ts08] before Lemma 6.2 and in [Ts19] in the proof of Theorem 5.25, and refers to Klauder and Sudarshan (1968). The cut and the iterated Hölder inequality are his.
- Old: `The representation of $F$ by white noise, the splitting of $F$ into independent parts by cutting the noise along lines, and H\"older's inequality iterated over a hierarchy of scales are due to Tsirelson`
- New: `The representation of $F$ by white noise is well known (see \cite[Lemma~6.2]{Ts08}). The splitting of $F$ into independent parts by cutting the noise along lines, and H\"older's inequality iterated over a hierarchy of scales, are due to Tsirelson`

**3. The claim of the answer (Section 1.1).** See Section 3 above.
- Old: `We answer it for all these $\alpha$.`
- New: `We prove that the limit exists for all these $\alpha$, and we determine it. For $\alpha\ne1$ the value is explicit. For $\alpha=1$ it is given by the rate function of a large deviation principle, for which we have a variational formula but no closed formula.`

**4. Abstract.** J is not the Legendre transform of p but J(x) = 2πI(x/2π) with I = p*.
- Old: `This function is the Legendre transform of the limiting cumulant generating function`
- New: `Up to a scaling by $2\pi$, this function is the Legendre transform of the limiting cumulant generating function`

**5. Proof of Proposition 5.1.** The decomposition (4.3) is stated for radii ≥ L ≥ 1. So it gives the moments of n(2r) only for r ≥ 1/2, but the proposition is for all r > 0.
- Old: `and $n(x)\le n(2r)$ for $x\le2r$, where $n(2r)$ has finite moments by \eqref{eq:decomp}.`
- New: `and $n(x)\le n(2r+1)$ for $x\le2r$, where $n(2r+1)$ has finite moments by \eqref{eq:decomp}.`

**6. Section 1.1.** (1.3) is for α > 1/2, as in [NSV08]; the survey states it for α ≥ 1/2, and this is the reason why α = 1/2 belongs to the question.
- Old: `Nazarov and Sodin state \eqref{eq:JLM} as Theorem~1.3 and write:`
- New: `Nazarov and Sodin state \eqref{eq:JLM}, for all $\alpha\ge\frac12$, as Theorem~1.3 and write:`

**7. Two further references (recommended, not necessary).** The rate function of the finite Ginibre ensemble at the scale of the perimeter: Lacroix-A-Chez-Toine et al., Phys. Rev. E 100 (2019), 012137 (named in [FL22]). Variance and central limit theorem for winding numbers under weaker assumptions: Azaïs, Dalmao, León, Ann. Inst. Henri Poincaré Probab. Stat. 59 (2023), 1183–1202.
- Old: `who also have the analogue of the case $\frac12<\alpha<1$. These proofs use`
- New: `who also have the analogue of the case $\frac12<\alpha<1$; see also Lacroix-A-Chez-Toine et al.~\cite{LGC19} for the finite Ginibre ensemble. These proofs use`
- Old: `variance and central limit theorem are in Buckley and Feldheim \cite{BF18}.`
- New: `variance and central limit theorem are in Buckley and Feldheim \cite{BF18} and, with real variables and for more general processes, in Aza\"is, Dalmao and Le\'on \cite{ADL23}.` And the two entries.

## 8. Numerical checks (evidence only)

`code_audit1_v2/checks.py`, output `checks.txt`; own program.
1. Var n(r) for r = 0.5, 1, 2, 4: formula (5.1) agrees with a simulation of 40 000 samples within 1.3 standard errors; the expansion with two terms is good from r = 2 on. The integral of issue 1 gives the same values as (5.1).
2. Z_p: definition and formula of Ghosh and Nishry agree for p = 0, 0.5, 0.99, 1.01, 1.5, 2, 3; Z_{1±0.01}/(2/3·10^{−6}) = 0.995 and 1.005.
3. Theorem 1.4 for r = 12, 40, 120, 400, a = 3, …, 120, both signs: (upper bound of Lemma 6.1 + r⁴Z)/(t log a) ≤ 11, (−log P(𝓔) − r⁴Z)/(t log a) between 10 and 18, a⁴ max ε(u) ≤ 131, |𝒦|/t ≤ 2.9. At fixed a all these numbers settle as r grows, as the theorem says.
4. J_G(δ)/(2√π δ²) → 1 for δ → 0; (J_G(δ) − ⅔δ³)/(δ log δ) decreases from 7.1 (δ = 2) to 4.5 (δ = 16).

## 9. For `STATUS.md` after the merge

Theorem 1.4 as stated, Theorem 1.3 in the full range and Corollary 1.5 have one more complete check by this audit. The same holds for the new proofs of Lemmas 2.5, 3.1, 3.3, 4.2, 6.2–6.4 and Proposition 3.2.
