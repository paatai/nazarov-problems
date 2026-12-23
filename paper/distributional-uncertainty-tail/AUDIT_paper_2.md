Curated by Paata Ivanisvili

# Paper audit 2: `paper/distributional-uncertainty-tail` (problem N130), draft 1

Final version, 22 December 2026, 05:33 PT. Audited: `main.tex` md5 `12df677e896e23afa67562e8f088fed3`, `main.pdf` md5 `561c0c003120677dc573b3c0f847d09b`, 10 pages; both files are unchanged at the end of the audit. The report of the other auditor was not opened. `main.tex` was not changed.

## Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 5.** All statements are correct as printed, and all proofs are complete. This includes every item that `STATUS.md` marks as new: the critical constants 4π² and π² with the second-order terms, the admissibility of the values 4π² and π² themselves, the constant for exceptional sets on the whole line, and Theorem 3. The five MINOR points concern one missing word of normalization, one hypothesis that is not mentioned, credit, and the list of open points. None of them changes a statement.

`code_audit2/fixes.diff` (md5 `beb704477a965aa5f3f1268e91adb082`, `patch -p1`, 11 replacements) contains all fixes. Tested on a copy: three runs, no errors, no warnings, no undefined references, no overfull or underfull boxes, 10 pages.

## 1. The question of the source, and what the paper claims

I compared all quotations with the English version of the 1993 paper that the bibliography describes.
- "What happens if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)?" stands at the end of Section 2.3: exact, including "semiaxis".
- "even the logarithmic factor might have been superfluous" (after Theorem 2.4) and "If the condition of fast decrease is one-sided for both f and f̂, we know much less": exact. The one-sided theorem on sets of finite measure is in Section 2.5, as the paper says.
- (1.1) with 1/130 and e^(−66ab) is Corollary 2.3, (1.2) with e^(97ab log ab) is Theorem 2.4. The definition of a majorant in the paper is the second, equivalent form that the source gives in Section 2.2.

The paper does not answer the question, and it says so. "Both questions are open, and we do not answer them" is right: the first one is question (a) of the sheet N130, the second one is N134. The paper replaces one of the two conditions by a tail condition, or by the complement of an interval. Title, abstract and introduction claim nothing beyond Theorems 1–3 and Corollaries 4 and 5. The abstract states correctly that 4π² and π² are only lower bounds for the constants of the open questions.

**The constant 4π².** The rule is exp(−2M) for the L² masses and the balance Mω = 2πby. With ω = (1+o(1))y/(πa) for E = (−a,0) this gives M = 2π²ab, hence exp(−4π²ab). For E ⊂ ℝ the extremal set is an interval with the centre x, ω = (1+o(1))4y/(πa), so M = π²ab/2 and exp(−π²ab). In the construction of Section 4 the same numbers appear as 2πλ = 4π²(b−β)/μ with μ = 1/a and μ = 4/a. This agrees with the independent computation on the sheet by the Mellin transform (weight 1/(1+e^(2πλ)) at λ = 2πab).

**The tail condition.** σ_f(b) is the full L² mass of f̂ on (−∞,−b), while α_f(a) allows any set E ⊂ ℝ₋ with |E| ≤ a. α_f ≤ τ_f, β_f ≤ σ_f and A_f ≤ T̃_f ≤ T_f hold as stated, and all monotonicity arguments in Corollary 4 go in the right direction. In particular the examples of Theorem 2 are for the *larger* sums τ_f+σ_f and T_f+σ_f, and Theorem 1 is for the *smaller* ones.

## 2. Proofs

I read all proofs line by line and derived every estimate again. "Checks before" is the state according to `STATUS.md`.

| Statement | Checks before | Result, and what I checked in particular |
|---|---|---|
| Lemma 2.1 | new form | proof complete and correct; Jensen's inequality on each set, entropy term ≤ log(m+1), sets with ω_i = 0 |
| **Lemma 2.2 (two scales)** | new | proof complete and correct. (ii): for fixed i and k → ∞ along a subsequence with \|h_k(z)\| ≥ η, (i) gives M_kω_z(G_k) ≤ 2πb_ky+C, and M_k/b_k → ∞ gives ω_z(G_k) → 0. Then M_iω_z(G_i) = 2πb_iy−v_i(z) ≥ 2πb_iy−S for every i is the contradiction. It needs the hypothesis (2.2) only for the subsequence, which is what Section 3.2 uses |
| Lemma 2.3 | new | proof complete and correct; sign of the vertical sides, s → 0 in L², domination by y^(−1/2)e^S |
| Lemma 2.4 | known in substance | proof complete and correct; σ_f(b) = 0 is excluded by the same estimate |
| Lemma 3.1(i), (ii) | (i) verified, (ii) new | proof complete and correct. (ii): λ is the common value at the two end points, ρ ≥ 2/(d²+1) ≥ λ between x_1 and x_2 because d ≤ (a−d)/2; cubic terms ≤ 18/a³, and 18/4 < 5 |
| **Theorem 1, (1.3)** | C > 4π² verified; the term K(a+b) new | proof complete and correct. For x < 0 the first term of v_k is 2πb_ky·x/(a_k+x) ≤ 2π(b_k/a_k)xy. No assumption on b_k/a_k is used. M_k/b_k → ∞ also if a_k/b_k → ∞ |
| **Theorem 1, (1.4)** | new (a weaker form checked once) | proof complete and correct. 8M_k/(πa_k) = 4πb_k−(8K/π)(1+θ_k); the terms with θ_k have the right sign because 4π(d²−5) ≥ 4π+8K/π; the claim is uniform in θ_k. The step from two intervals to bounded support is correct |
| **Proposition 4.1** | new | proof complete and correct. e^(2πibx)f = H·e^(2πiβx)Γ_1 is in H², so σ_f(b) = 0. I computed Φ′ and Φ″ again: the constants are at most 6.7 and 7.1 in case 1 (9 is used) and 25.5 and 51.6 in case 2 (58 is used). β ≤ β_0+b/2 < b. The exponents are as printed |
| **Theorem 2** | weaker form verified; (1.5) and (1.6) new | proof complete and correct; the sets 𝒰_n are open and dense, K_k → ∞ is used only through K_k > K |
| **Lemma 5.1** | new | proof complete and correct; density ½S_c on each of the two lines, evenness in the convolution |
| **Lemma 5.2** | new | proof complete and correct. Step 2: κ increases, preserves the measure, does not increase distances, and κ(s) ≥ s; so both inequalities in (5.3) have the right direction. Step 3: G−\|Im ξ\| and h are bounded, W−πa\|Im ξ\| is bounded and harmonic in both half-planes; P(ζ_2 < ζ_1) ≤ 3e^(−πδ/4c); E\|B−s\|² = 2c²; E N* ≤ C/c makes the error vanish for fixed δ. The limits √((b+x)(ρ−x)) and (2/π)arcsin√((ρ−x)/(b+ρ)) agree with the classical formulas for the Cauchy process |
| **Theorem 3** | new | proof complete and correct. The bound tends to −∞ exactly if C′ > π². It uses φ_k ≢ 0, which is true for large k but not said (N5) |
| **Corollary 4** | (i), (iv) in part verified | proof complete and correct; the duality g = conj(f̂) exchanges α, σ with β, τ |
| Corollary 5 | constant > 4π²L verified; equality new | proof complete and correct |
| Remarks in Sections 1.2 and 1.3 | new | correct: translation and modulation of τ_f, σ_f; no uniform N; the critical constant 2π for decay at all scales follows from Theorem M of the companion paper with p = 2, B = B′ < C/2, and the Gaussian satisfies the bound with C = 2π |

All eight points of `STATUS.md`, Section 4, "Points that a referee should check first", are in order; they are covered by the table and by Section 1. If Theorem 3 had to be removed, the paper would still be complete; there is no reason to remove it.

## 3. Findings (all MINOR)

Exact texts are in the appendix.
1. **N1 (Section 1.1, source).** The sheet N130 has two sources. The first one, the announcement of 1992 (p. 121 of the Russian original), is not cited. I compared the page: it says that a good analogue of the one-sided Morgan theorem for decay in distribution could not be obtained. One sentence and one reference are added.
2. **N2 (Section 1.5).** The admissibility of C = π² is open for T_f(a)+β_f(b) as well, not only for T̃_f(a)+β_f(b); compare Corollary 4(iii).
3. **N3 (Section 3.2).** The proof starts with ‖f‖ = 1 without a reason. Add "As above we may assume that ‖f‖ = 1".
4. **N4 (Lemma 5.2, Step 3, credit).** The two limits are the mean exit time and the exit probability of the Cauchy process, which are known (Getoor 1961; Blumenthal, Getoor and Ray 1961). Say so and keep the direct proof.
5. **N5 (end of the proof of Theorem 3).** Lemma 5.2 needs φ_k ≢ 0; add that ‖φ_k‖ → 1. The parameter ε is superfluous: with D_k = {|φ_k| > e^(−M_k)} Chebyshev's inequality still gives |D_k∖Σ_k| ≤ 1. The text becomes shorter.

## 4. Citations

- *Nazarov 1993* (English version of 1992): opened; see Section 1. *Nazarov 1992*: p. 121 opened.
- *Companion papers* [SOS] and [OSM]: opened. [SOS, Propositions 1.1, 4.3, 9.5], the open question on the two constants (last section there), [OSM, Theorem M, Proposition 3.1]: numbers and contents are right. In [SOS] the quantity for one interval is T̃_f.
- *Malman, Theorem A*: opened (arXiv version 2); the statement is right after the reflection x ↦ −x. That the paper is accepted by Amer. J. Math. is recorded in the project's log; the arXiv record does not mention it, and I did not verify it.
- *Morgan, Demange, Havin–Jöricke, Garnett*: data agree with Crossref or DataCite (for the memoir of Demange Crossref gives the volume 1; the number 119 in the paper is right, see Numdam). *Rudin, Theorem 19.2* and *Garnett, Chapter II* were not opened by me; both facts are standard.
- The two references that I propose to add (N4) and the English data of the 1992 paper (N1) agree with Crossref.

## 5. Novelty

arXiv (10 queries: one-sided uncertainty principles, half-lines, decay in distribution, Amrein–Berthier, Morgan, annihilating pairs, generic functions), DataCite (3 queries, including Zenodo records), 22 December 2026: nothing on L² tails on two half-lines, on critical constants of this kind, or on generic sharpness. "New as far as we know" is justified. The credit to the companion papers (constants 32, 512/π², π, 2π) is fair.

## 6. House style and build

In order. Author line and PDF author are exactly "Curated by Paata Ivanisvili"; creator and producer are empty; the Acknowledgments consist of the prescribed sentence, which occurs once. No other names of products, companies or assistants, no e-mail address, no internal jargon. The draft builds without warnings, and the text of the PDF agrees with `main.tex`. The paper is well written.

## 7. Optional: a second-order term in Theorem 3

`code_audit2/optional_1.diff` (md5 `3fc8ae8c7a237f47ea84a4cdcd19dd9d`; applies after `fixes.diff`; compiled without warnings, 10 pages). **It needs a second check before it is used.** The same proof, with M_k = (π²/2)a_kb_k+(K/4)(a_k+√b_k log a_k), gives more than Theorem 3 at the same length:

> For every f ≢ 0 there are K and N such that T̃_f(a)+β_f(b) ≥ exp(−π²ab−K(a+√b log a)) for all a, b ≥ N.

*Proof.* A modulation e^(2πimx)f with m ≥ 0 does not change T̃_f and does not increase β_f. So let ‖f‖ = 1 and f̂ ≢ 0 on (0,X), and let K = 2π²(X+2). If the inequality fails along a_k, b_k → ∞, Lemma 5.2 with b = b_k+1, ρ = x+1, M = M_k gives for 0 < x ≤ X and B_k = b_k+X+2

  log|φ_k(x)| ≤ ½log a_k + π(X+2)a_k/√B_k − K(a_k+√b_k log a_k)/(2π√B_k) = (½−π(X+2)√(b_k/B_k)) log a_k → −∞,

so f̂ = 0 on (0,X), a contradiction. Theorem 3 follows, because (a+√b log a)/(ab) → 0. This is parallel to Theorem 1. The second term has the wrong sign for the admissibility of C = π², which stays open.

## 8. For the later changes in other files

I checked the list in Section 6 of `STATUS.md` against the two companion papers and the sheet N130: the proposed changes are correct consequences of this paper (best constants π² in Theorem A and, for one interval, in Theorem F of [SOS]; lower bounds 4π² and π² for the open questions). For one interval the admissibility of C = π² itself is not known; the list says this.

## Appendix: exact replacements

Every old text occurs exactly once in the audited `main.tex`.

**N1**

Old:
```
At the end of \cite[Section~2.3]{N93} he asks:
```
New:
```
In \cite[p.~121]{N92} he had remarked that he had no good analogue, for decay in distribution, of the one-sided form of Morgan's theorem. At the end of \cite[Section~2.3]{N93} he asks:
```

**N1b**

Old:
```
\bibitem[N93]{N93}
```
New:
```
\bibitem[N92]{N92}
F.~L.~Nazarov, \emph{On the theorems of Tur\'an, Amrein--Berthier, and Zygmund}, Zap. Nauchn. Sem. POMI \textbf{201} (1992), 117--123 (Russian); English transl. J. Math. Sci. \textbf{78} (1996), no.~2, 195--198, \href{https://doi.org/10.1007/BF02366034}{doi:10.1007/BF02366034}. The page number in the text refers to the Russian original.

\bibitem[N93]{N93}
```

**N2**

Old:
```
We also do not know whether the constant $\pi^2$ itself is admissible for $\TT_f(a)+\beta_f(b)$.
```
New:
```
We also do not know whether the constant $\pi^2$ itself is admissible for $\TT_f(a)+\beta_f(b)$ or for $T_f(a)+\beta_f(b)$.
```

**N3**

Old:
```
Suppose that \eqref{eq:lower2} fails for some $f$ with $\|f\|=1$ and some $K>0$. There are
```
New:
```
Suppose that \eqref{eq:lower2} fails for some $f\not\equiv0$ and some $K>0$. As above we may assume that $\|f\|=1$. There are
```

**N4**

Old:
```
\emph{Step 3: the limit $c\to0$.} Let $0<\delta<1$,
```
New:
```
\emph{Step 3: the limit $c\to0$.} For small $c$ the walk is close to a Cauchy process with the time step $c$. The mean exit time of this process from $D^*$ and the probability that it leaves $D^*$ on the left side are known explicitly \cite{Get,BGR}. We need only one inequality and prove it directly. Let $0<\delta<1$,
```

**N4b**

Old:
```
\bibitem[Dem]{Dem}
```
New:
```
\bibitem[BGR]{BGR}
R.~M.~Blumenthal, R.~K.~Getoor, and D.~B.~Ray, \emph{On the distribution of first hits for the symmetric stable processes}, Trans. Amer. Math. Soc. \textbf{99} (1961), 540--554, \href{https://doi.org/10.1090/S0002-9947-1961-0126885-4}{doi:10.1090/S0002-9947-1961-0126885-4}.

\bibitem[Dem]{Dem}
```

**N4c**

Old:
```
\bibitem[HJ]{HJ}
```
New:
```
\bibitem[Get]{Get}
R.~K.~Getoor, \emph{First passage times for symmetric stable processes in space}, Trans. Amer. Math. Soc. \textbf{101} (1961), 75--90, \href{https://doi.org/10.1090/S0002-9947-1961-0137148-5}{doi:10.1090/S0002-9947-1961-0137148-5}.

\bibitem[HJ]{HJ}
```

**N5a**

Old:
```
We choose $\eps\in(0,1)$ with $(1-\eps)C'>\pi^2$ and put $D_k=\{\xi<0:|\varphi_k(\xi)|>e^{-(1-\eps)M_k}\}$. This is an open set, and $|D_k\setminus\Sigma_k|\le e^{-2\eps M_k}\le1$. So $|D_k|\le b_k+1$.
```
New:
```
Let $D_k=\{\xi<0:|\varphi_k(\xi)|>e^{-M_k}\}$. This is an open set, and $|D_k\setminus\Sigma_k|\le1$ by Chebyshev's inequality. So $|D_k|\le b_k+1$. The norm of $\varphi_k$ in $L^2(\R)$ tends to $1$, so $\varphi_k\not\equiv0$ for large $k$.
```

**N5b**

Old:
```
$b=b_k+1$, $M=(1-\eps)M_k$ and $\rho=x+1$
```
New:
```
$b=b_k+1$, $M=M_k$ and $\rho=x+1$
```

**N5c**

Old:
```
-\frac{(1-\eps)C'}\pi\cdot\frac{a_kb_k}
```
New:
```
-\frac{C'}\pi\cdot\frac{a_kb_k}
```

**N5d**

Old:
```
Since $(1-\eps)C'>\pi^2$, the right side tends
```
New:
```
Since $C'>\pi^2$, the right side tends
```
