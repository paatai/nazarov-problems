Curated by Paata Ivanisvili

# Hostile paper audit 1: N054, solutions with atoms

- Audited file: `paper/pv-cauchy-structure/main.tex`, version 2, md5 54b051e2e02a2a1e91cace6691cfb0c3 (commit df0008d9b), 19 pages.
- Scope: Section 11 (Proposition 11.1, Remarks 11.2, 11.3), the new sentence in the abstract, the new paragraph at the end of Section 1.2, the new reference. Remark 10.2 (old) was re-checked because Section 11 uses it.
- Auditor 1 of 2, independent; no other report on this target was read. Started 29 December 2026, 17:14 PT, finished 29 December 2026, 17:17 PT.
- Program: `riesz_code_audit1/n054_checks.py` (formula (11.1) for random atoms; the examples of Remarks 10.2 and 11.3; all confirmed).

## 1. Verdict: ACCEPT WITH FIXES (no fatal, no major issue; two minor text fixes, one cosmetic, one optional strengthening)

Proposition 11.1 is proved completely, for finitely or countably many atoms and without compact support. The credits to Melnikov, Poltoratski and Volberg are exact, and the correction to their Theorem 2.6 is right. The abstract omits one hypothesis (existence of the principal values), and one quotation uses a word in a sense that differs from the source.

## 2. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Abstract, new sentence | hypotheses against Proposition 11.1(b) | "C(ν) exists \|ν\|-a.e." is missing (M1) |
| Section 1.2, last paragraph | hypotheses, conclusions, credits | correct |
| Section 11, introduction | C_rν(z_j) does not see m_j; Theorem 2.2 of [MPV] and the place where "no atoms" is used (uniform smallness of \|μ\|(B(t,ε))) | correct; source read (arXiv:0704.0621) |
| (11.2) | mean over B(0,R) ≤ 2πR; both measures finite; z is not an atom | correct |
| (a) | dominated convergence for J_r; diagonal term Σ m_j²(z−z_j)^{−2} (converges absolutely); partial fractions; Fubini for r > 0; sign of the second term; dominated convergence with C_*ν\|z−w\|^{−1} | correct; 1e-20 for six random atoms |
| (b) | C(ν)ν is finite; injectivity of the Cauchy transform on finite measures | correct |
| (c) | k_R ≤ 1, 16/3, 2 in the three ranges, so ≤ 6; k_R → 0; \|Σa_j\|^{1/2} ≤ Σ\|a_j\|^{1/2}; mean of \|u\|^{1/2} ≤ k_R^{1/2}; choice of points z → ∞ | correct without compact support |
| (d) | both equalities; case without atoms gives ν(C) = 0 | correct |
| Remark 11.2 | [MPV, Theorems 2.1, 2.2, 2.6]: numbers, hypotheses; the hyperplane argument; deduction of (d) from the kernels Re(e^{iα}/z) for two values of α | correct; Theorem 2.6 as printed is false for a point mass, the correction is right |
| Remark 11.2, vortices | [ON, Lemma 1.2.1] (machine-read text) | number right, word "stationary" wrong in the sense of [ON] (M2) |
| Remark 11.3(a) | Remark 10.2: residue e/(ab) > 0, mass 1, positive density; near an end point density ~ d^{−1/2}, C_*ν ~ d^{−1/2}, product not integrable | correct (numerically: both times d^{1/2} tend to constants) |
| Remark 11.3(b) | Cauchy transform 1/z outside, −1/z inside; principal value 0 on the circle and at 0 | correct |
| Remark 11.3(c) | square of the transform; residues 1 at ±1; mass √2; principal value 0 on the segment | correct (1e-22) |
| Remark 11.3(d) | Theorem 7 of the companion paper [CPV] | exists and says what is quoted |
| Reference [ON] | Crossref: Trans. AMS 302 (1987), no. 2, 383–425 | correct |

## 3. Issues with complete replacement text

**M1 (minor). Abstract.** The sentence states an equivalence for all measures with integrable maximal function. Proposition 11.1 assumes in addition that the principal values exist |ν|-almost everywhere. Replace "For measures with atoms $m_j\delta_{z_j}$ and an integrable maximal Cauchy transform we show, by the method of Melnikov, Poltoratski and Volberg, that the principal values vanish if and only if the square of the Cauchy transform is $\sum_jm_j^2(z-z_j)^{-2}$ almost everywhere." by

```latex
For measures with atoms $m_j\delta_{z_j}$ whose principal values exist $|\nu|$-almost everywhere and whose maximal Cauchy transform is integrable with respect to $|\nu|$ we show, by the method of Melnikov, Poltoratski and Volberg, that the principal values vanish if and only if the square of the Cauchy transform is $\sum_jm_j^2(z-z_j)^{-2}$ almost everywhere.
```

**M2 (minor). Remark 11.2.** In [ON] a configuration is called *stationary* if it stays similar to itself (this includes relative equilibria and translating configurations); for these Σ_{i<j}m_im_j need not vanish. Lemma 1.2.1 there gives the condition for an *equilibrium*. Replace "this is the classical necessary condition for stationary point vortices \cite[Lemma~1.2.1]{ON}." by

```latex
this is the classical necessary condition for an equilibrium of point vortices with the circulations $m_j$ \cite[Lemma~1.2.1]{ON}.
```

**C1 (cosmetic). Proof of (a).** Say that the series converges. Replace "The latter is $\int(z-w)^{-2}\nu(\{w\})\,d\nu(w)=\sum_jm_j^2(z-z_j)^{-2}$." by

```latex
The latter is $\int(z-w)^{-2}\nu(\{w\})\,d\nu(w)=\sum_jm_j^2(z-z_j)^{-2}$, an absolutely convergent series.
```

**S1 (optional strengthening, not required).** In the direction "formula ⇒ solution" the existence of the principal values at the atoms need not be assumed. Possible addition after the proof:

```latex
\begin{remark}
Suppose only that $C_*\nu\in L^1(|\nu|)$ and that $(\cC\nu)^2=\sum_jm_j^2(z-z_j)^{-2}$ $A$-almost everywhere. Then $C_r\nu\to0$ weakly in $L^1(|\nu|)$ as $r\to0$; in particular $C(\nu)(z_j)$ exists and equals $0$ for every $j$. Indeed, the functions $C_r\nu$ are dominated by $C_*\nu$, so every sequence $r_n\to0$ has a subsequence along which they converge weakly in $L^1(|\nu|)$ to a function $h$ with $|h|\le C_*\nu$. The first part of the proof of \textup{(a)} and \eqref{eq:atomsgood} give $2\,\cC(h\nu)=(\cC\nu)^2-\sum_jm_j^2(z-z_j)^{-2}=0$ $A$-almost everywhere, so $h=0$ $|\nu|$-almost everywhere.
\end{remark}
```

**Check of the fixes.** All old strings quoted above occur exactly once in `main.tex`. All replacement texts were inserted in a scratch copy: it compiles without errors, undefined references and overfull boxes, and the number of pages does not change (19).

## 4. Own derivation of the decisive steps

**(a)** Let z satisfy ∫|z−w|^{−1}(1+C_*ν(w))d|ν|(w) < ∞ (A-almost every z). Then g(w) = 1/(z−w) ∈ L¹(|ν|), and with N_r = {|w−ζ| > r}
J_r = ∬_{N_r}g(w)g(ζ)dνdν → ∬_{w≠ζ}g(w)g(ζ)dνdν = (∫g dν)² − Σ_j g(z_j)²m_j².
As g(w)−g(ζ) = (w−ζ)g(w)g(ζ), J_r = ∬_{N_r}g(w)(w−ζ)^{−1} − ∬_{N_r}g(ζ)(w−ζ)^{−1}; each integral exists because |w−ζ|^{−1} ≤ 1/r. The first is ∫g(w)C_rν(w)dν(w); the second, with the names exchanged, is minus the same. So J_r = 2∫gC_rν dν → 2∫gC(ν)dν. The atoms enter only through the diagonal, and they are the reason for the additional term; in the integral ∫gC_rν dν the value C_rν(z_j) does not contain m_j, which matches the diagonal removed on the left.

**(b)** If C(ν)ν = 0, the formula is (a). If the formula holds, then 𝒞(C(ν)ν) = 0 almost everywhere, and ∂̄ of this gives π·C(ν)ν = 0.

**(c)** Expansion at infinity: z𝒞ν(z) → ν(C) and z²Σm_j²(z−z_j)^{−2} → Σm_j² in measure on the annuli {R < |z| < 2R} (normalized area), because ⟨|w/(z−w)|⟩_R is bounded by 6 and tends to 0 for fixed w. Two functions that are equal almost everywhere have equal limits in measure. So ν(C)² = Σm_j². No moment and no compact support is needed; the square root in the second estimate only serves to sum over j with Σ|m_j| < ∞.

**(d)** For ν ≥ 0: ν(C)² ≥ (Σm_j)² ≥ Σm_j² = ν(C)². Hence Σ_{i≠j}m_im_j = 0 and ν(C) = Σm_j.

**Remark 11.2.** For a positive measure and K_α(z) = Re(e^{iα}/z) > 0 on the half-plane Re(e^{−iα}z) > 0: if ν is not carried by a line Re(e^{−iα}z) = const, a line of ν-measure zero splits it into two nonzero parts ν', ν''; then ∫C-type energy between the parts is positive and increases as ε → 0, while oddness and the vanishing principal value give the limit 0. So ν is carried by such a line for each α, hence by a point. This confirms the correction.

## 5. The two standard questions

1. *Does the result answer the question of the sheet?* It is a partial result, and the paper says so. It settles solutions with atoms for which C_*ν is integrable; for them the square of the Cauchy transform is determined by the atoms. Solutions with atoms and a non-integrable maximal function are not described (Remark 11.3(d)).
2. *Novelty and credit.* The method and the case without atoms are those of [MPV, Theorems 2.1 and 2.2]; the positive case is in essence [MPV, Theorem 2.6]; the relation Σ_{i<j}m_im_j = 0 is classical. The paper says this at the right places and makes no stronger claim.
