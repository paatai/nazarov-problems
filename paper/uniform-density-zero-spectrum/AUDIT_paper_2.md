Curated by Paata Ivanisvili

# Paper audit 2: `paper/uniform-density-zero-spectrum` (problem N161), draft 1

FINAL VERSION, 22 December 2026, 07:24 PT. Audited: `main.tex` md5 `f62bc7b28ce7e754944c16a339c26422` (the same at the start and at the end), `main.pdf` md5 `3d9182e1ba69e16d223ec37feca721cd`, 18 pages. The report of the other auditor was not opened. `main.tex` was not changed.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 6.** All proofs are complete and correct. This includes every statement that `STATUS.md` marks as new or not formally checked. One statement is not correct as printed, in a trivial way: Theorem 3(a) with the same constant C for all R ≥ 2 (M1; R ≥ 3 is right). The other points concern one wrong problem number, one inaccurate description of a cited theorem, and wording.

`code_audit2/fixes.diff` (md5 `c1d67925be3db1b4c913b421d278f4dd`, `patch -p1`, 8 replacements) contains all fixes. Tested on a copy: three runs, no errors, no warnings, no undefined references, no overfull or underfull boxes, 18 pages.

## 1. The question, and what the paper claims

I opened the source (arXiv:1701.09114). The quotation is exact. In the source Q is the spectrum "in the conditions of the Theorem", and the Theorem is about a function F ∈ L²(ℝ) supported by a set of finite measure; "in addition, F can be chosen as the indicator function of S". So the reading "Q is the spectrum of a nonzero function in L²(ℝ) that vanishes off a set of finite measure" is right, and Theorem 1 answers the question. The paper says clearly, in the abstract, in Section 1.4 and in Section 8, that the case of indicator functions stays open. Title, abstract and introduction claim nothing beyond the theorems.

## 2. Statements and proofs

I read every proof line by line and derived every estimate again.

| Statement | State before | Result, and what I checked in particular |
|---|---|---|
| Lemmas 2.1 to 2.4 | in part checked | complete and correct. 2.1: ⌊(\|x\|/8)^{1/2}⌋ factors are at most ½. 2.3: \|x\|−3 ≥ \|m\|/2 for \|m\| ≥ 8. 2.4: Bernoulli gives β ≥ 1/(2πL√M) |
| Lemma 3.1 (one step) | checked in another form | complete and correct. ε ≥ 1/K; (3.5) for \|n\| ≥ 2K and below; H_n = −G_n for \|n\| > K, and the geometric mean gives the factor 2^{−M}; at most 2Tλ intervals of length 4ε/λ, so the measure is at most 8Tε = η; nothing depends on λ |
| Proposition 4.1 | new form | complete and correct. (4.10) by induction; F+Σ_{i≤N}h_{p_i} = Σ_{A_N}g_p − Σ_{i>N}B_{p_i}, dominated by (C₀+1)Ξ; so convergence in the sense of tempered distributions; V_p−1 has no constant term |
| Lemma 4.2, Proposition 4.3, Corollary 4.4 | new form | complete and correct. The sum in (4.11) is at most C(T²/η)^{12}e^{−c₂T^{1/2}}; (4.14) and the exponent 3 = 6/2; uniform convergence from Ξ₀(0) < ∞; the bound δ^{−2}(1+\|t\|)⁴ |
| **Theorem 2**, general Schwartz f | one check | proof complete and correct. n_i, ρ_i are fixed before λ_i; (5.6) holds for every i ≥ 0; for R ≥ ρ₁/2 the last quotient is less than 1 |
| **Theorem 1**, every measurable f | writer only | proof complete and correct. *Step 1:* f_n is chosen after δ_n and after the bound for Ψ_{n,l}, which does not depend on the frequencies; (5.9): f_{n,l} is an average of translates of f_n with weights (2π/D)\|κ̌(2πh/D)\|, bounded uniformly in D ≥ 1. *Step 2:* Σ_n 2ⁿ4^{−n} < ∞; Ψ_{n,l} = 1 off a set of measure ΣD_nδ_n = δ/2. *Step 3:* π+1 < 5; distance of Z_x and Z_{x′} at least max(ν,ν′). *Step 4:* the order of the limits is right: N₀ and d_* are fixed when R → ∞, then ν₀ → ∞, then n₀ → ∞ |
| **Proposition 5.1** | writer only | proof complete and correct. (a) f₁ is not corrected, its spectrum is bounded. (b) N₁₂(f−f∗φ_σ) → 0; for real f one uses ω/2 twice, and the bounded set costs a constant. (c) values in [−δ/2, 1+δ/2] |
| **Theorem 3(a)** | writer only | proof complete and correct, **statement needs M1**. Lemma 6.1: 3·43+48 = 177, 177/6+12 = 41.5 < 43, 24+43 = 67; the constant in α_p ≤ Ce^{S₀−S_p} is the same for all p. S₀ depends only on f, δ, a. At most S_p^{43} earlier elements, #Y ≤ CS_p^{110}, so the forbidden set of λ has measure at most CS_p^{177}exp(½S_p^{1/2}) < Λ_i. (6.6) and all derivatives of ΣB_p are in order |
| **Theorem 3(b)** | noted in an audit | proof complete and correct. Nazarov's inequality (2.1) with an absolute constant: opened |
| Theorem 4 | checked twice | proof complete and correct. z ∈ (Q+Q)∖Q: both sides are 0. The last step gives every x ∈ Q |
| Corollary 7.2, Proposition 7.1 | checked twice | proofs complete and correct. For λ_i ∈ 2πℤ the index N determines p_i and k, because the last nonzero entry of N belongs to p_i; so (b) can be arranged |
| Remarks 7.3, 8.1, 8.2 | writer only | correct, with the reasons given. 7.3(a): v(r) ≥ v(nr)/n and the continuity of v. 7.3(c): if every F_r were a translate of 1_S, then rα₀ ∈ 2πℤ for all r, so α₀ = 0 |
| Remark 8.3 | no proof claimed | the formula is right; the description is plausible and marked as a description |

The seven points of `STATUS.md`, "Points that a referee should check first", are in order. I read Lemma 3.1, Section 4, Section 5 and Section 6.1 a second time after the report was written, and found nothing new.

## 3. Findings (all MINOR)

Exact texts are in the appendix.
- **M1 (Theorem 3(a), statement).** "There is a constant C such that |spec F∩(x−R,x+R)| ≤ C(log R)^C for all R ≥ 2" does not follow from the proof. At R = 2 the right side is C(log 2)^C ≤ 1/(e|log log 2|) = 1.0037 for *every* C, and for C = 220 it is about 10^{−33}, while an interval of length 4 may lie inside spec F. The proof gives C′(log R)^{220}. For R ≥ 3 we have log R > 1, and one constant is enough. *Fix:* R ≥ 3 in the statement and in the proof. The abstract (R ≥ R₀) is right. The statement D in `MAIN_READY_A3.txt` of the target has the same slip.
- **M2 (Section 1.4).** The problem on D*(spec 1_S) < 1 is Problem 2 in the companion paper [Iv] (its label in the source is `prob:M3`, but the printed number is 2). *Fix:* [Iv, Problem 2].
- **M3 (Section 1.3).** "In these theorems the new function has a uniformly convergent Fourier series or integral" is not right for [KP]: Theorem 1.8 there gives uniformly bounded partial Fourier integrals.
- **M4 (after Theorem 2).** "The order of growth in (1.1) is the best possible" is not precise for an arbitrary ω. What is true: the condition ω(R) → ∞ is necessary.
- **M5 (Section 1.4).** "The two forms are equivalent" has no reason. It is true, but not obvious: if |S| > 0, then Λ has exactly one element λ₀ in [−W,W], and by the symmetry of the spectrum the spectrum lies in (Λ−λ₀)+[−W,W]. Indeed, for x = λ+r and −x = λ′+r′ in the spectrum, λ+λ′ and 2λ₀ differ by at most 4W, so they are equal. *Fix:* two half-sentences.
- **M6 (Section 5.2, Step 2).** C₁ is already the constant of Lemma 4.2. *Fix:* C_g.

## 4. Citations

- *Opened, 15 of the 21 items (besides the companion paper):* Nazarov–Olevskii (quotation, Theorem, Remark, (1) of the source); Nazarov 1993, English version (inequality (2.1); §3.5 with condition (3.3) and the intervals I_k); Kozma–Olevskii (Theorem 1, Definition 1); Amit–Olevskii (Theorem 1); Jaming–Kolountzakis (Lemma 2.1, Proposition 2.7, Problem 2(b)); Kislyakov–Perstneva (introduction, Theorems 1.3 and 1.8, references); Olevskii 1985 (Section 1, Theorem 2.1); Aleksandrov, Russian original (Theorem 5.12 with its proof, for Π = ℝ); Bourgain–Brezis–Mironescu, HAL version (Theorem B.1); Kargaev–Volberg (introduction, Theorem 3.1 with §3.3: the Fourier transform vanishes on intervals of infinite total length); Ivanishvili–Kislyakov, Russian original (introduction, §1, Theorem 1); both papers of Kislyakov of 2018, Russian originals (the theorem on indicator functions; Theorem 1 on ℝⁿ); Bourgain–Dyatlov, arXiv version (Theorem 4 and (1.5)); Jaye–Mitkovski, arXiv version (introduction).
- Numbers and contents are right, except M3. In [IK] and [Ki3] the sets that contain the spectrum contain a translate of every finite or bounded set, so the remark on their uniform density in Section 1.3 is right. The sentences on Men'shov's method and on Arutyunyan agree with Olevskii's Section 1.
- *Companion paper* [Iv]: Theorem 1 (separation means "more than 4W"), Problem 1: right; Problem 3: M2.
- *Not opened, 5 items:* Kargaev, Benedicks, Amrein–Berthier, Arutyunyan, Kislyakov 1984. The sentences on them agree with the introductions of Kargaev–Volberg (p. 1144), Ivanishvili–Kislyakov (pp. 25–26) and Kislyakov 2018 (p. 116).
- *Bibliographic data* of all 17 entries with a DOI agree with Crossref (for [Al] Crossref has the last page 375, Math-Net.Ru 374).

## 5. Novelty

arXiv (8 queries: support of finite measure, uniform density, correction theorems, annihilating pairs), OpenAlex (works that cite the source: six listed, none on uniform density), 22 December 2026: nothing on uniform density zero, no correction theorem with such spectra, nothing on powers of log R. "As far as we know" is justified. The credits to Men'shov's method, to Aleksandrov and to Nazarov's inequality are fair and precise.

## 6. House style and build

In order. Author line and PDF author are exactly "Curated by Paata Ivanisvili"; creator and producer are empty; the Acknowledgments consist of the prescribed sentence, which occurs once. No other names of products, companies or assistants, no e-mail address, no internal jargon. The draft builds without warnings. The text is clear and well organized; Section 1.5 helps a lot.

## 7. Optional: Theorem 2 for functions of class C⁴

`code_audit2/optional_1.diff` (md5 `503a6563441975b692ca8c4cb49fdc26`; to be applied after `fixes.diff`; compiled without warnings, 18 pages): a new Remark 8.4 and one sentence after Problem 4. **It needs a second check before it is used.** It answers a part of Problem 4 (which continuous functions with compact support can be corrected with an arbitrary ω → ∞).

> Theorem 2 holds for every f ∈ C⁴(ℝ) with compact support.

*Proof.* Four integrations by parts give |c_{j,m}(f)| ≤ C_f(1+|j|)^{−12}(1+|m|)^{−4}, since κ̌ is a Schwartz function. f̂ is smooth, so the expansion (2.4) holds for f. Take η_{(j,m)} = cδ(1+|j|)^{−2}(1+|m|)^{−4/3} with 2Σ_rη_r ≤ δ. Then Ξ₀(t) ≤ C_fδ^{−2}(1+|t|)^{−6}Σ_{j,m}(1+|j|)^{−12+4+6}(1+|m|)^{−4+8/3}, and both exponents are less than −1. The rest of Section 5.1 uses only (5.2), 2Σ_rη_r ≤ δ and f ∈ C₀∩L¹. ∎

> In Theorem 2 and in this extension F has an integrable Fourier transform. So the construction cannot give all continuous functions with compact support.

*Proof.* F = −Σ_p h_p in the sense of tempered distributions, and the Fourier transform of h_p has an L¹ norm of at most CK_pα_p ≤ Cα_pη_p^{−2}. By (4.13) and η_p ≤ η_r for p ∈ 𝒫_r the sum over p is at most CΣ_r|c_r|η_r^{−2} < ∞. By Olevskii's Theorem 2.1 with p = 1 (opened: [Ol], p. 194) there is a function h in the Hölder class of order ½ on the circle that agrees with a function with an absolutely convergent Fourier series at most on a null set. Let χ ∈ C_c^∞ be 1 on [0,2π]. If F has an integrable Fourier transform and F = hχ off a set of measure less than 2π, multiply F by a smooth function that is supported in (0,2π) and equal to 1 on a large part of this interval, and make the product periodic. This gives a function with an absolutely convergent Fourier series that agrees with h on a set of positive measure, a contradiction. ∎

## 8. For the merge

- The note proposed in `paper/density-zero-spectrum/REVISIONS.md` is correct in content (Theorem 1; "a shorter proof of Theorem 1" is Corollary 7.2 here). It has one insertion in §1.1. The sentences in lines 53, 144, 799 and 811 of that paper need a dated remark of their own, as the coordinator asks.
- `code_audit2/check_constants.py` with its output (evidence only): constants of Lemmas 2.4 and 3.1 in 40 random cases, the Fourier series before (5.9), the exponents of Lemma 6.1, and M1.

## Appendix: exact replacements

Every old text occurs exactly once in the audited `main.tex`.

**M1**

Old:
```
|\spec F\cap(x-R,x+R)|\le C(\log R)^C\qquad\text{for all }x\in\R\text{ and all }R\ge2 .
```
New:
```
|\spec F\cap(x-R,x+R)|\le C(\log R)^C\qquad\text{for all }x\in\R\text{ and all }R\ge3 .
```
Old:
```
\emph{Counting.} Let $R\ge2$ and
```
New:
```
\emph{Counting.} Let $R\ge3$ and
```
Old:
```
We have made no attempt to find a good exponent. If
```
New:
```
Since $\log R>1$, this is the assertion, with a larger constant $C$. We have made no attempt to find a good exponent. If
```

**M2**

Old:
```
see \cite[Problem~3]{Iv}
```
New:
```
see \cite[Problem~2]{Iv}
```

**M3**

Old:
```
In these theorems the new function has a uniformly convergent Fourier series or integral, which we do not claim in Theorem~\ref{thm:main}.
```
New:
```
In these theorems the new function has a uniformly convergent Fourier series or integral, or at least uniformly bounded partial Fourier integrals \cite{KP}; we claim nothing of this kind in Theorem~\ref{thm:main}.
```

**M4**

Old:
```
By the theorem of Benedicks $|\spec F|=\infty$, so in this case $\omega$ cannot be bounded, and the order of growth in \eqref{eq:omega} is the best possible.
```
New:
```
By the theorem of Benedicks $|\spec F|=\infty$. So in this case the left side of \eqref{eq:omega} with $x=0$ tends to infinity, and the condition $\omega(R)\to\infty$ is necessary.
```

**M5**

Old:
```
the two forms are equivalent, but the proof given here is shorter.
```
New:
```
the two forms are equivalent. Indeed, if $|S|>0$, then $\Lambda$ has exactly one element $\lambda_0$ in $[-W,W]$, and since the spectrum is symmetric, it lies also in $(\Lambda-\lambda_0)+[-W,W]$. The proof given here is shorter.
```

**M6**

Old:
```
are at most $C_1(1+|t|)^{-2}$ with a constant $C_1$ that does not depend on the frequencies.
```
New:
```
are at most $C_g(1+|t|)^{-2}$ with a constant $C_g$ that does not depend on the frequencies.
```
