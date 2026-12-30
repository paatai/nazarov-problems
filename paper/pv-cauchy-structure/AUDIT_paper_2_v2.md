Curated by Paata Ivanisvili

# Second hostile audit of paper/pv-cauchy-structure, version 2: Section 11 (solutions with atoms; problem N054)

Written 29 December 2026, 16:58 Pacific time. Audited: commit df0008d9b, `main.tex` md5 54b051e2e02a2a1e91cace6691cfb0c3 (19 pages, compiles without errors; the difference to the version before consists of one sentence of the abstract, one paragraph of Section 1.2, Section 11 and the entry [ON]; all of it was read).

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 4. Proposition 11.1 and its proof are correct as they stand; no fix touches the mathematics of the section.

## 1. Table "place – what was checked – result"

| Place | What was checked | Result |
|---|---|---|
| Section 11, first paragraph | MPV Theorem 2.2 (arXiv source opened): their sign convention is (ζ−z)^{-1}, the formula is even in the sign, so it is the same formula; the only use of "no atoms" is the uniform smallness of \|μ\|(B(t,ε)) | correct; see issue 5 |
| Prop. 11.1(a), (11.2) | potential bound 2πR (bathtub), applied to \|ν\| and to C_*ν\|ν\|; measurability of C_*ν (supremum over rational r, Section 2.1) | correct |
| (a), limit of J_r | dominated convergence with the majorant (\|z−w\|\|z−ζ\|)^{-1} in L¹(\|ν\|×\|ν\|); diagonal = Σ m_j²(z−z_j)^{-2}, absolutely convergent because Σ\|m_j\|/\|z−z_j\| < ∞ | correct, also for infinitely many atoms |
| (a), J_r = 2∫C_rν(w)(z−w)^{-1}dν(w) | sign of both terms, Fubini (each term has the majorant r^{-1}\|z−w\|^{-1}) | correct |
| (a), limit r→0 | majorant C_*ν(w)/\|z−w\|; the principal value has to exist at every atom too, this is part of "\|ν\|-a.e." | correct |
| (b) | C(ν)ν is finite; uniqueness of the Cauchy transform of finite measures | correct, both directions |
| (c) without compact support | all three ranges of k_R: \|w\|≤R/2: ≤2\|w\|/R; \|w\|≥4R: ≤2; between: ≤ 16/3; (Σ\|a_j\|)^{1/2} ≤ Σ\|a_j\|^{1/2}, Cauchy–Schwarz for the mean of \|u\|^{1/2}; dominated convergence; choice of points (Chebyshev for two functions) | correct |
| (d) | two equalities; ν = 0 allowed | correct |
| Remark 11.2 | MPV Theorems 2.1, 2.2, 2.6 have these numbers in the arXiv version; the correction to 2.6 is needed (K = 0 on {x_1 = 0} is allowed there, and δ_0 is a counterexample) and sufficient; two directions α give (d) | correct; issues 2, 6 |
| Remark 11.2, vortices | O'Neil, Lemma 1.2.1 (text of the article): *equilibrium* ⇒ Σ_{i<j}Γ_iΓ_j = 0; "stationary" is a wider notion there | wrong word, issue 2 |
| Remark 11.3(a) | example of Remark 10.2: sign of the root (value −ab at 0), positive density, total mass 1, atom e/(ab) < 1; density·C_*ν ≍ 1/distance at the end points | correct |
| Remark 11.3(b) | residues: −1/z inside, 1/z outside; C_*ν bounded | correct; issue 3 |
| Remark 11.3(c) | jump over the segment, ν(ℂ) = √2, (𝒞ν)² | correct (also numerically, 25 digits); issue 3 |
| Remark 11.3(d) | Theorem 7 of the companion paper is the statement "locally integrable off a finite set" | correct |
| Abstract, Section 1.2 | comparison with Prop. 11.1 | issue 1 (one hypothesis missing in the abstract), issue 4 |
| Numerical test | (a) for ν = mδ_2 + √(1−t²)dt with complex m, where C(ν) ≠ 0: error < 10^{-24} at 4 points (`riesz_code_audit2/n054_check_identity.py`) | agrees |

## 2. Issues with fixes (complete replacement text)

**1 (minor) Abstract: a hypothesis is missing.** Proposition 11.1 assumes that the principal values exist |ν|-almost everywhere. The abstract does not say so. (The hypothesis can probably be derived from the integrability of C_*ν with Theorem 2, Remark 10.1 and known theorems on measures of finite curvature, but the paper does not do this.) Replace the sentence by
```latex
For measures with atoms $m_j\delta_{z_j}$ whose principal values exist $|\nu|$-almost everywhere and whose maximal Cauchy transform is integrable with respect to $|\nu|$ we show, by the method of Melnikov, Poltoratski and Volberg, that the principal values vanish $|\nu|$-almost everywhere if and only if the square of the Cauchy transform is $\sum_jm_j^2(z-z_j)^{-2}$ almost everywhere.
```

**2 (minor) Remark 11.2: "stationary" is the wrong word.** In O'Neil's article "stationary" includes relative equilibria, for which Σ_{i<j}m_im_j need not vanish (two equal vortices that rotate about their centre). Lemma 1.2.1 there gives the condition for *equilibria*. Replace the sentence by
```latex
If $\nu$ consists of finitely many atoms, (c) says that $\sum_{i<j}m_im_j=0$; this is the classical necessary condition for an equilibrium of point vortices, in which all velocities are zero \cite[Lemma~1.2.1]{ON}.
```

**3 (cosmetic) Remark 11.3(b), (c): the hypotheses of Proposition 11.1 are not mentioned, and "does not surround 0" allows a circle through 0**, for which dw/w is not a finite measure. In (b) replace "on a positively oriented circle that does not surround $0$" and the next sentence ("Its Cauchy transform is …") by
```latex
on a positively oriented circle such that $0$ does not belong to the closed disc bounded by it. The principal values exist everywhere and $C_*\nu$ is bounded, because the density is smooth. The Cauchy transform of $\nu$ is $1/z$ outside the circle and $-1/z$ inside.
```
In (c) add at the end:
```latex
Here $C_*\nu$ is bounded, because the density is H\"older continuous and vanishes at the end points; so $\nu$ is a solution by Proposition~\ref{prop:atoms}(b).
```

**4 (cosmetic) Section 1.2, last sentence of the paragraph "Solutions with atoms":** "It" refers grammatically to [MPV, Theorem 2.6]. Replace by
```latex
Proposition~\ref{prop:atoms} does not cover the solutions with atoms for which $C_*\nu$ is not integrable.
```

**5 (cosmetic) First paragraph of Section 11.** In the arXiv version Theorem 2.2 of [MPV] is stated without the words "no atoms" (they are used in the proof, "otherwise μ would have an atom"; for ν = δ_0 the printed formula would read z^{-2} = 0). It helps the reader to say this. Replace "Their proof uses only once that there are no atoms. If atoms are allowed, it gives the following." by
```latex
The hypothesis that there are no atoms is used at one place of their proof and is not repeated in the statement of the theorem; for $\nu=\delta_0$ the formula fails. If atoms are allowed, the proof gives the following.
```

**6 (cosmetic) Remark 11.2.** [MPV, Theorem 2.6] is about kernels that are bounded outside every neighbourhood of the origin. Replace "for a real odd kernel $K$ that is positive on the half-space $\{x_1>0\}$" by
```latex
for a real odd kernel $K$ that is bounded outside every neighbourhood of $0$ and positive on the half-space $\{x_1>0\}$
```

## 3. Own derivation of the decisive steps

**(i) The formula (a), directly.** For w ≠ ζ, (z−w)^{-1}(z−ζ)^{-1} = (w−ζ)^{-1}[(z−w)^{-1} − (z−ζ)^{-1}]. Integrate over |w−ζ| > r against dν(w)dν(ζ). The first term gives ∫(z−w)^{-1}C_rν(w)dν(w); the second one is, with −(w−ζ)^{-1} = (ζ−w)^{-1}, the same integral. The left side tends to (𝒞ν(z))² − Σm_j²(z−z_j)^{-2}, because the diagonal of ν×ν has exactly the mass m_j² at (z_j,z_j). So atoms enter only through the diagonal, with the coefficient 1 of m_j² and not 2: the mass m_j is not seen by C_rν(z_j).

**(ii) A second derivation for finitely many atoms, from the atom-free theorem of [MPV].** *Lemma.* If C_*ν ∈ L¹(|ν|) and ν({a}) = m ≠ 0, then ∫_{w≠a}|w−a|^{-1}d|ν|(w) < ∞. Proof: for w ≠ a let ρ = |w−a|. The jump of r ↦ C_rν(w) at r = ρ is ∫_{|ζ−w|=ρ}(w−ζ)^{-1}dν(ζ) = m/(w−a) + E with |E| ≤ ρ^{-1}|ν|(B(a,2ρ)∖{a}). So 2C_*ν(w) ≥ ρ^{-1}(|m| − |ν|(B(a,2ρ)∖{a})), and C_*ν(w) ≥ |m|/(4ρ) if ρ is small. ∎
In particular the principal value exists at every atom as an absolutely convergent integral, if C_*ν ∈ L¹(|ν|). Now let ν = Σ_{j≤n}m_jδ_{z_j} + σ, σ without atoms. By the lemma C_*σ ≤ C_*ν + Σ|m_j||w−z_j|^{-1} is in L¹(|σ|), so (𝒞σ)² = 2𝒞(C(σ)σ). The mixed terms are computed with partial fractions: m_j(z−z_j)^{-1}𝒞σ(z) = 𝒞(m_j(w−z_j)^{-1}σ)(z) + m_j(z−z_j)^{-1}C(σ)(z_j), and Σ_{j≠k}m_jm_k(z−z_j)^{-1}(z−z_k)^{-1} = 2Σ_jm_j(z−z_j)^{-1}Σ_{k≠j}m_k(z_j−z_k)^{-1}. The sum is Σm_j²(z−z_j)^{-2} + 2𝒞(C(ν)ν). This agrees with (a).

**(iii) (c) without compact support.** The decisive bound is sup_{R,w}k_R(w) < ∞. By the bathtub principle ∫_{R<|z|<2R}|z−w|^{-1}dA ≤ 4πR for all w, so k_R(w) ≤ 4|w|/(3R); this gives k_R ≤ 16/3 for |w| ≤ 4R, and for |w| ≥ 4R one has |z−w| ≥ |w|/2. The function |Σ_j…|^{1/2} is used because (z−z_j)^{-2} is not integrable at z_j; the exponent 1/2 turns Σ|m_j|² into Σ|m_j| < ∞, which allows dominated convergence over j. Correct.

**(iv) Attempts at a counterexample.** Two atoms: C(ν)(z_1) = m_2/(z_1−z_2) ≠ 0, and (c) excludes them as well. Atoms that accumulate at an atom (z_k = 2^{-k}, masses ±2^{-k}, δ_0): C_*ν(0) < ∞, but C(ν)(0) does not exist; here C_*ν(z_k) ≈ 2^k, so C_*ν ∉ L¹(|ν|), in agreement with the lemma. Unbounded supports: (c) uses only finite total mass. Positive solutions with mass in an atom and in a density (Remark 10.2): C_*ν ∉ L¹(ν), as (d) requires. No counterexample.

## 4. Does the section claim more than it proves?

No. The introduction says that the result is what the proof of [MPV, Theorem 2.2] gives if atoms are allowed, and that part (d) is in essence [MPV, Theorem 2.6]; this is the right credit. The section does not say that N054 is solved, and it names what it does not cover (C_*ν not integrable). Not checked: the published version of [MPV] (the publisher's page was not accessible from this machine); the numbers of the theorems were compared with the arXiv version only.
