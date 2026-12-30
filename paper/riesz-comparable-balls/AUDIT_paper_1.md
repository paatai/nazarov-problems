Curated by Paata Ivanisvili

# N050 (N041, N045): paper audit 1 of `paper/riesz-comparable-balls`, version 1.0

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 3 (M1–M3; three sentences outside of the proofs). Cosmetic: 2 (C1, C2).

- Read: `main.tex` at commit babe29bbb, md5 23dfeea21c0bfa26762b94289dda09c3 (1535 lines), and `main.pdf`, md5 f63c287aa2c60591e08a8dd4790513cd (33 pages).
- Time: 06:28 PT, 30 December 2026. Automated reader. The report of auditor 2 was not opened.
- **All proofs are complete and correct.** I derived every step again, twice, with all cases and with the order of the constants. So Theorem 1.1 is proved for all s in (0,d) and all d ≥ 2; for s ≤ 1 it is taken from the literature (Remark 12.1, checked).
- No statement of a theorem, proposition, lemma or corollary has to be changed.

## 1. Statements

Numbers as in the PDF.

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1 (all 0 < s < d) | VALID | (a) s > 1: Theorem 1.2; (b) n ≥ 2: Theorem 1.7; s ≤ 1: Remark 12.1 |
| Theorem 1.2, norm | VALID | also for infinite measures: restriction to B(x₀,R), R ≥ 4Nb |
| Theorem 1.3 | VALID | the stronger (8.4) is proved |
| Corollaries 1.4, 1.5 | VALID | 1.4(ii): sign and decay of Ψ checked |
| Theorem 1.6, local form | VALID | constants depend on s, d, C₀, A only |
| Theorem 1.7, integers | VALID | |
| Theorem 1.8, rigidity | VALID | c_* depends on d and C₀ only |
| Theorem 1.9, local dimensions | VALID | κ = 1/C₄ |
| Lemmas 2.1, 2.2, 2.3 | VALID | 2.3 also checked numerically |
| Proposition 3.1; Lemmas 3.2, 3.3, 3.4 | VALID | integers: Section 11 |
| Proposition 4.1; Lemmas 4.2, 4.3, 4.4, 4.5, 4.6 | VALID | 4.4 for integers: § 4.4 |
| Proposition 5.1 | VALID | |
| Lemmas 6.1–6.7, Corollary 6.8 | VALID | |
| Lemmas 7.1, 7.2, 8.1 | VALID | |
| Lemma 9.1, Proposition 9.2, Lemmas 9.3, 9.4, 9.5 | VALID | |
| Lemma 9.6 | VALID | one reason in Step 1 should be named: C1 |
| Corollary 9.7 | VALID | |
| Lemmas 10.1, 10.2, Proposition 10.5 | VALID | Theorems 10.3, 10.4 are quoted correctly |
| Lemmas 11.1–11.8, Corollary 11.9, Lemmas 11.10, 11.11, 11.12 | VALID | |
| Remarks 12.1–12.4 | VALID | 12.2, last sentence: true, without proof (O4) |
| Remark 12.5 | VALID WITH FIX | M3 |
| Section 1.1, "qualitative form" of the first question | VALID WITH FIX | M1 |
| Section 1.5, what remains open | VALID WITH FIX | M2, C2 |

## 2. Issues, with exact replacement texts

### M1 (minor). Section 1.1, last part of the paragraph on the first question, line 73

Literally false as it stands: for μ = δ₀ all truncations vanish on L²(δ₀), so R_μ is bounded, and ℋ^s(supp μ) = 0. The words "without atoms" are missing. (In ENV14 the norm is taken in L^∞ of the Lebesgue measure; there atoms do no harm.) All theorems of the paper have this hypothesis or one that excludes atoms.

Old:

```latex
is $R_\mu$ unbounded for every measure $\mu\ne0$ with $\cH^s(\supp\mu)<\infty$ \cite{ENV14,JN19}?
```

New:

```latex
is $R_\mu$ unbounded for every measure $\mu\ne0$ without atoms and with $\cH^s(\supp\mu)<\infty$ \cite{ENV14,JN19}?
```

### M2 (minor). Section 1.5, paragraph "Open", second sentence, line 191

Theorem 1.6 controls the places with (Z1) **and** (Z2). Places with (Z1) but without (Z2) are not controlled either: one very dense spot of small mass near x destroys (Z2) at (x,r), and the places where (Z1) fails can have very small mass. The sheet N041 and Remark 12.5 ("at the places where the density is almost maximal") say it correctly.

Old:

```latex
By Theorem~\ref{thm:local} what is missing in the first question are the places where light and heavy balls of the same radius lie close to each other.
```

New:

```latex
By Theorem~\ref{thm:local} the part of the energy \eqref{eq:wolff} that is not yet controlled comes from the places where the density is not almost maximal, in the sense of (Z2), or where light and heavy balls of the same radius lie close to each other.
```

### M3 (minor). Remark 12.5, fourth sentence, line 1500

No example or source is given. For d−1 < s < d the claim is false, because there is no nonzero reflectionless measure with growth at all (JN19, Proposition 3.3); for the other non-integer s the same is expected, and for integers I know no example. The source text D says only that measures with unbounded quotients remain.

Old:

```latex
For a general reflectionless measure with growth the quotient of $\nu(B(x,r))$ and $\nu(B(y,r))$ for $x,y\in\supp\nu$ can be unbounded, and then the special points say nothing about the others.
```

New:

```latex
For a general reflectionless measure with growth we cannot exclude that the quotient of $\nu(B(x,r))$ and $\nu(B(y,r))$ for $x,y\in\supp\nu$ is unbounded, and then the special points say nothing about the others.
```

### C1 (cosmetic). proof of Lemma 9.6, Step 1, line 1017

The kernels jump on |x−y| = τ, on the boundary of B' and on |y| = R. A bounded total variation is not enough to pass to the limit there; what is needed is that no mass concentrates on these sets. This follows from the L² bound (9.8), but it is not said.

Old:

```latex
As $(\sfa_j\nu_j)\otimes\nu_j\to c_0^2\,\fa(x)\,dx\,dy$ weakly, with bounded total variation on compact sets, and $\varphi_j\to\varphi$ uniformly, they converge to
```

New:

```latex
We have $(\sfa_j\nu_j)\otimes\nu_j\to c_0^2\,\fa(x)\,dx\,dy$ weakly, and no mass concentrates on this null set, because $\iint_S|\sfa_j(x)|\,d\nu_j(x)\,d\nu_j(y)\le C_R\,(\nu_j\otimes\nu_j)(S)^{1/2}$ for Borel sets $S\subset B(0,R)^2$ by \eqref{eq:heights}. As $\varphi_j\to\varphi$ uniformly, the remaining parts converge to
```

### C2 (cosmetic). Section 1.5, paragraph "Open", first sentence, line 191

SQ says that other kernels of the same kind "give a few further pairs, which we do not list"; "are settled in" is a little too much, and "d is large" can be made exact.

Old:

```latex
Both questions remain open for general measures if $\min(s,d-s)$ is larger than $14$ and $d$ is large (some of these pairs are settled in \cite{SQ}).
```

New:

```latex
Both questions remain open for general measures if $\min(s,d-s)>14$ and $d\ge59$, and $d\ge60$ if $s$ is an integer (the method of \cite{SQ} settles a few of these pairs, which are not listed there).
```

## 3. Optional improvements (no errors)

**O1.** Section 1.5, integers: why Theorem 1.7 for general measures is contained in theorems on sets, line 189. Old:

```latex
In codimension one Theorem~\ref{thm:rect} is contained in \cite{NToV14b}, and for $d\le59$ or $\min(n,d-n)\le14$ in \cite{SQ}.
```

New:

```latex
In codimension one Theorem~\ref{thm:rect} is contained in \cite{NToV14b}, and for $d\le59$ or $\min(n,d-n)\le14$ in \cite{SQ}; note that a measure as in this theorem is comparable to $\cH^n$ on its support, by its growth and \eqref{eq:G2}.
```

**O2.** Section 8, first inequality of Theorem 1.2: the growth is used again in Section 10 for integers, line 842. Old:

```latex
(This is well known, also for other kernels.)
```

New:

```latex
(This is well known, also for other kernels; the argument is valid for all $s\ge1$.)
```

**O3.** proof of Lemma 11.5: the word "this", line 1283. Old:

```latex
and this is at most $\frac12P(r_i)$.
```

New:

```latex
and this is at most $\frac12P(r_i)$, since $C_ac_a\le\frac18$.
```

**O4.** Remark 12.2: the numbers behind the last sentence, line 1488. Old:

```latex
this can be seen with discs of dimension $\ls$ or $\us$ that are thickened at a small scale.
```

New:

```latex
this can be seen with discs of dimension $\ls$ or $\us$ that are thickened at a small scale. (For $b=s-\ls\le\frac14$ and a disc of dimension $\ls$, thickened at the scale $\delta$, the inner integral in \eqref{eq:main} is at least $c\,\frac{\delta^{-2b}-1}{2b}$, and $\int|R_\eps\mu|^2\,d\mu\le C\delta^{-2b}\mu(\R^d)$, where $c$ and $C$ do not depend on $b$ and $\delta$; take $\delta=\exp(-\frac1b)$.)
```

**O5.** Section 1.5, first paragraph: the sets in EV11 are not corner Cantor sets, line 187. Old:

```latex
and Eiderman and Volberg \cite{EV11} for the natural measures of symmetric Cantor sets;
```

New:

```latex
and Eiderman and Volberg \cite{EV11} for the natural measures of symmetric Cantor sets (in \cite{EV11} of a regularized form of these sets);
```

O4 was derived and checked numerically for d = 2, ⌊s⌋ = 1, b = 0.2, 0.1, 0.05: the mean of |Rμ|²·δ^{2b} stays near 3.3, while (1−δ^{2b})/(2b) is 2.2, 4.3, 8.6. If the paper should stay at 33 pages, leave O4 out. O5: see the introduction of arXiv:1012.0941.

Each old text occurs exactly once in `main.tex`. With all ten changes the paper compiles without errors and undefined references (34 pages).

## 4. The places where D, D2 and D3 are joined, and the points of STATUS.md

- **No circle.** Section 11 (from D3) uses only Section 2, Lemmas 3.2 and 9.3 and the computation of Lemma 6.2; the integer part of Section 4 does not use Proposition 3.1. So Propositions 3.1 and 4.1 are both available for all s before Section 5.
- **Classes.** 𝒩 is defined with the weak growth (2.1). All blow-ups in Sections 3, 4 and 11 start with (2.1) only; the full growth is used only from Lemma 6.3 on ("bounded density"). In Lemma 11.5 the procedure stops for every exponent a > 0.
- **From D to Section 6 for all s.** Lemmas 6.1–6.5 use (1.5) only, for integers too; the integer enters in Lemmas 6.6 and 6.7. c_* does not depend on Λ.
- **D2 without the condition (L).** (L) is replaced by the hypothesis θ(z,2^i t) ≥ κ₁ up to the top scale r̄, and by β = 1 above it. (9.8) holds for all i, since δ_j² ≥ 1/(2N_j).
1. C₉ = 2·3^d·C₀·D serves for all M, because the limit support has dimension ≤ m. Lemma 4.5: the sum is ≤ 2K·C₉^i·b(r) ≤ T(r)/2, and the claim holds up to i_*+1. Lemma 4.6: 1/9 + 1/16 < 1/2.
2. After the rotation W_j = W the matrix A_j has block form; div_W K = (n+1)|z−P_W z|²/|z|^{n+3} ≥ 0; B_j and c_j are bounded, because ν has a density on W.
3. Lemma 6.3: both ends, two cases each. Lemma 6.5: translates; the holes come from m > s and growth.
4. Lemma 9.5: the cancellation comes from ∫ψ²𝖺 dν_j = 0. End of Proposition 9.2: the lower bound cτⁿ of the denominators does not depend on j.
5. Proposition 10.5: c₇ is fixed before ε_F, C₁₂ does not depend on κ₁, the contradiction is c₆/2 ≤ c₆/8 + c₆/8. Theorem 10.3 applies: 𝒞 is closed and r_ξ = r_*/R ≤ 1.
6. Lemma 11.4: Q₁ and C_a do not depend on B_a; the sum of Γ is ≤ 6. Lemma 11.5: 1−x ≥ 4^{−x} on [0,1/2].
7. Lemma 11.6: at most C·A^{1/4} steps, total length C·A^{3/4} ≪ c_a·A; upper bound with l = 1−4η.
8. Lemma 11.8: b² = ω₀G is defined on the support only, and this is enough; the pairs with |y−z| ≥ M' give the factor log A. Lemma 11.12: m_l ≤ C·A^{3/4} at the start, each step gains A^{−1/4}: three steps. S_l ≥ A^{−3/4} is used in (11.12).
9. Theorem 1.2 for infinite measures, Corollaries 1.4(ii), 1.5 and Remark 12.1 are correct.
- **Consistency with examples.** ℋ^k|_L and parallel k-planes over a lattice of rank m are reflectionless with comparable balls. They satisfy (2.1) exactly if s−1 < k and k+m < s+1, as Theorem 1.9 demands, and they have growth only for k = s, m = 0, as Theorem 1.8 demands.

## 5. Sheets

- **N041** (items (i)–(iv) under "Measures with comparable balls"), **N045** (theorem there), **N050** ((a), (b), "final form", "what is left"): they agree with Theorems 1.1–1.3, 1.6–1.8, Corollary 1.4 and Remark 12.5. No mathematical change.
- After the merge three places have to be updated (N041 line 207, N045 line 109, N050 line 112): "a paper with complete proofs, `paper/riesz-comparable-balls`, is in preparation" becomes "a paper with complete proofs of all these statements: `paper/riesz-comparable-balls/main.pdf`, passed two independent paper audits".
- **N052** does not mention the result yet. The text in INTEGRATION.md, part (d), agrees with Theorem 1.8 and can be used as it is.

## 6. Sources and credits

- **Quoted theorems, compared with the originals:** Edelen–Naber–Valtorta, Definitions 2.1, 2.5 and Corollary 2.13(U) (arXiv:1612.08052); Azzam–Tolsa, Theorem 1.1 (1501.01572); Jaye–Nazarov II, Theorem A.1, Question 1.2(a), Proposition 3.3 (1507.08329); Nazarov–Tolsa–Volberg, Main Lemma 2.1 and the remark on higher codimension (1212.5431); Jaye–Nazarov–Tolsa, Section 11 (1612.04754). All are used within their hypotheses.
- **Opened for the credits:** 1409.8556 (reflectionless measures I), 1109.2260 (ENV14), 1602.02821 (JNRT20, Theorem 1.1), 1001.2986 (Tol11, Theorem 1.1), 1012.0941 (EV11, introduction; it also quotes the theorem of Mateu and Tolsa for all 0 < s < d), 0801.1855 (ENV10, abstract only). The name of the conjecture agrees with Jaye–Nazarov II. The statements on the companion papers SQ, NI, BC, CI and RA agree with their abstracts and theorems, except for C2.
- **Not opened:** Br02, Br03 (theorem on h-sets, used only for examples), KP02, Leg99, MPV05, MT04, MV95, Vih96, AS97, and UR26 (the DOI page refuses programs). What the paper says about Leg99 and MV95 in Remark 12.1 is the standard form of these theorems. No other proof depends on this list; MPV05 (s < 1) is quoted through Jaye–Nazarov II and JNRT20.
- **Novelty.** The claims are careful: nothing is claimed for Ahlfors–David regular sets; the known pairs (d ≤ 58 or 59, min(s,d−s) ≤ 14) are named; the mechanism of UR26, Vihtilä's idea, and Jaye–Nazarov's scheme are credited. For the known pairs Theorem 1.2 follows from SQ, as the paper says (checked).
- Bibliography: 26 entries, all cited, none missing. Crossref confirms all printed data that I looked up; MV95 and AS97 were not found there and agree with my memory only.

## 7. Formal points

- First page and pdfauthor "Curated by Paata Ivanisvili"; the sentence in the acknowledgments is exact; no names of companies or products elsewhere (text of the PDF searched); no "@", no "??".
- A new build (three runs) gives 33 pages and exactly the same text as `main.pdf`; no undefined references, no overfull boxes; only harmless hyperref warnings about formulas in bookmarks.
- STATUS.md: md5, page number and the table of the sources are correct.

## 8. Numerical checks (only where they decide a doubt)

Lemma 2.3 (random points and fields in d = 2,…,5: always positive); the identity and the trace formula in Lemma 11.8, Step 2 (error 10⁻¹³); the identity in Lemma 9.5; Lemma 11.10 (quotient bounded, 0.9–1.5, for clouds near (n−1)-planes); the sign in (4.2); Remark 12.2 (see O4). Nothing contradicts the text.
