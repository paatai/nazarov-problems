Curated by Paata Ivanisvili

# AUDIT 2 — paper/correlation-dimension-nonhomogeneous (N188)

Audited version: `main.tex`, md5 6bf09482877ec74ffe7975f359030451 (15 pages); unchanged at the end of the audit. Work: 21 December 2026, 22:28 PT – 23:10 PT.

## Verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 15)

All theorems, propositions, lemmas and remarks are correct as printed, and all proofs are complete. The 15 minor points concern credit, definitions, two literature gaps, one statement that the paper quotes but does not answer although its own example does, and clarity. All replacements are in `code_audit2/fixes.diff` (use `patch -p1` in the paper folder). They were tested together: the result compiles without warnings and without overfull lines (16 pages; the last page has two references).

## 1. Statements and proofs, re-derived step by step

| Statement | Result | Points checked |
|---|---|---|
| Lemmas 2.1, 2.2, 2.4 | correct | closed balls, diameter at most r, monotone in r, the sign of log r, β ≥ 0 |
| Lemma 2.3 | correct | stopping words W_r; the passage W_r^n → W_r^(n+1) keeps the sum equal to 1 and the measure inequality; T ≥ 0 because Σq_k ≤ 1; overlaps are allowed; adding the weights of equal maps lowers T |
| Lemma 2.5, Section 2.3 | correct | distance ≥ δλ_w for incomparable words, ϱ = r/δ, r/R and 2r/δ; Hölder in (b); D_q exists |
| Theorem 1, Lemma 3.1 | correct | the pairs (0,2), (2,0) give one map; 3200 < 3249, 3^7 < 2.16^10, 4^7 < 2.64^10, 2^100 > 3^63; Jensen for 1, 1, 2; s < s_0 if and only if c^(s_0) < 1 − 2√2/3 |
| Lemma 4.1, Proposition 9 | correct | generating function, coefficients −K_j; the powers of 2 and of 24 in the last three displays; ζ determines the map for fixed w; L(w) counts the times 0, …, n−1 |
| Theorem 2 | correct | α, 1−α > 1/3 in case (ii); (4.5); the weights in (c) |
| Proposition 3, (5.1), Remark 5.1 | correct | t = t_0λ_w/λ′_v in both steps; density; the Baire argument for all q; the lines for both systems, slope 45/4 |
| Lemmas 6.1, 6.2, Theorem 4 | correct | code property of {u_1, u_2}; the Frostman exponent; the three maps in (a) are always different |
| Theorem 5 | correct | the first meeting with contraction ≤ ρ depends only on the two words; both pairs of (1.6) belong to 𝒮; a finite 𝒮′ suffices because G > 0 |
| Corollary 6 | correct | Σ is a group; the reading order; a meeting is found before a further letter is needed (also from A = B); the words depend only on the ratios |
| Proposition 7 and the remark after it | correct | both directions; strong separation is used to exclude u = u′ and v = v′ |
| Theorem 8, Remark 7.1 | correct | the two discs are disjoint for λ < 1/3; f_12(0) − f_21(0) = (λR_γ − 1)b; tilted weight 1/2 per letter; Ψ and z_q; other directions; residual set |
| Remark 4.2 | correct | disjoint images, 25 different maps, Σm_a² = 19 |

*Translations and t.* The coincidences in Theorems 1, 2 use only equal differences of translations in both systems at t = 1. In Theorems 4, 5 and Corollary 6 the scaling t_* depends on the maps, not on q or the weights. Nothing is claimed for almost every t if q > 2, where the projection theorem fails in general.

*Definitions.* D_± agree with the source (closed balls, lim inf and lim sup). The survey of Shmerkin and the Annals paper use the lower dimension; the bounds of the paper are for the upper one, so they are stronger (issue M3).

*Scope.* The paper claims nothing beyond its theorems. Statements that are not on the sheet (Theorems 4, 5, 8 for q ≠ 2, Corollary 6, Proposition 7, Remark 4.2, Remark 5.1 for Theorem 2(b)) have complete proofs in the paper; I checked them line by line.

## 2. Tests by computer (one process; `code_audit2/`)

`exact_checks.py` (rational arithmetic): for all balanced words of length 2, 4, 6 the sum of the q-th powers of the multiplicities is at least the bound in Proposition 9 (q = 2: 48 ≥ 48, 3072 ≥ 3072, 209472 ≥ 208896; q = 3 similar); Lemma 4.1 for four values of θ and k ≤ 60; the maps in Theorem 1, Remarks 4.2, 5.1, 7.1; the number of first-return words; for ratios 1/4, 1/8 against 1/4, 1/32 the two compositions at t_* agree, the stopping set of Theorem 5 has tilted mass 1, and T < σ_q for q = 1.3, 2, 3.5, 8.

`numerics.py` (evidence only; all atoms are sorted and counted, the coincidences are not used):

| Case | bound for D_q^+ | value in the identity | measured slope (smaller scales) |
|---|---|---|---|
| Theorem 1(b), ε = 0.01, q = 2 | 0.9111 | 1 | 0.904 |
| the same, q = 3 | 0.8586 | 1 | 0.856 |
| Theorem 1(a), q = 2 | 0.9862 | 1 | 0.941 |
| Theorem 2(b)(i), (ii), q = 2 | 0.6383, 0.6458 | 0.6568, 0.6593 | 0.631, 0.638 |
| Theorem 2(c), q = 3 | 0.6225 | 0.6576 | 0.613 |
| Theorem 8, λ = 1/4, γ = 1, q = 2, at e_0 and R_γe_0 | 0.4321 | 0.5 | 0.389, 0.393 (another direction: 0.496) |
| the same, q = 4, at e_0 | 0.3323 | 0.5 | 0.320 |

All measured values are consistent with the bounds and below the values in the identities. `code/constants.py` runs and certifies all decimals in the text.

## 3. Sources

Opened and compared: arXiv:0905.3850 (quotation verbatim; Theorems 1.1, 4.1, 5.1), 0705.2628 (Theorems 2, 4, Proposition 6, "algebraically resonant"), 0910.1956 (Theorems 1.4, 1.6), 2308.11399 (Theorem 1.5), 1609.07802 (Lemmas 1.7, 1.8, Theorems 7.2, 8.2, Corollary 8.3, remark d)), 1501.00875 (Section 4.1, Theorem 4.1, both quotations), 1504.04893 (quotation, Section 2.2), 2611.00962 (Theorems 1.1, 1.5, Remark 1.4, Section 7.1), 2410.19648 (introduction), 2501.13729 (Theorem 1.7), 2509.07888v3 (Section 1.2.2), and Hutchinson 1981 (Sections 3.1, 4.4, 5.3). All statements and numbers in the paper agree with them, and the bibliographic data are right. No journal version of the four preprints was found. The question in the survey ("whether Theorem 4.1 remains valid in this setting, for any values of q") is about all self-similar measures of irrational type; Theorem 8 answers it negatively for every q > 1.

## 4. Was the phenomenon seen before?

Searched again, independently: eight queries in the arXiv listing, the citation lists of eight related papers (about 670 entries, up to 18 December 2026), twelve web searches with the given key words, and key-word searches in the texts of about 30 papers, among them arXiv:2611.12607, 2609.36035, 2612.30267, 2607.19813, 2511.14493, 2602.22002, 2409.04608, 1907.07121, 2109.12157, 1406.0204, 1709.05092, 2410.08785. No statement was found that the correlation or L^q identity fails for non-homogeneous systems. The claim "as far as we know new" is fair. Two related works are missing: Simon and Solomyak 1998 (drop of the correlation dimension through pairs of codes of one point; M11) and Rapaport 2017 with Theorem 4.1 of the source (residual exceptional sets; M6).

## 5. Issues (all MINOR) with exact replacements

Every old text occurs exactly once in `main.tex`.

**M1. Abstract, credit.** The source proves the theorem for central Cantor measures and only remarks that the proof extends to homogeneous systems. The abstract says that it was proved for the latter. "Without resonance" is also missing before "non-resonance means".

Old (1):

```latex
Let $\mu$ and $\mu'$ be the natural measures of two homogeneous self-similar sets with strong separation and incommensurable contraction ratios. Nazarov, Peres and Shmerkin proved that the correlation dimension of the convolution of $\mu$ and $\mu'$ is as large as possible, for every relative scaling of the two measures. They left open whether this holds for arbitrary self-similar measures. We show that it does not if non-resonance means that some quotient $\log\lambda_i/\log\lambda'_j$ of logarithms of contraction ratios is irrational.
```

New (1):

```latex
Nazarov, Peres and Shmerkin proved that the correlation dimension of the convolution of the natural measures of two central Cantor sets with incommensurable contraction ratios is as large as possible, for every relative scaling of the two measures. They noted that the proof extends to homogeneous self-similar sets with strong separation, and they left open whether the result holds for arbitrary self-similar measures without resonance. We show that it does not if non-resonance means that some quotient $\log\lambda_i/\log\lambda'_j$ of logarithms of contraction ratios of the two systems is irrational.
```

**M2. Abstract, precision.** "Drop" is not explained. In Corollary 6 the comparison is with the sum of the dimensions, not with the minimum of the sum and 1. And the answer to the question in the survey is negative.

Old (2):

```latex
We also give conditions under which an exact relation forces a drop for some relative scaling.
```

New (2):

```latex
We also give conditions under which an exact relation makes the $L^q$ dimension of the convolution smaller than the sum of the two dimensions, for some relative scaling.
```

Old (2b):

```latex
This answers a question in a survey of Shmerkin.
```

New (2b):

```latex
This gives a negative answer to a question in a survey of Shmerkin.
```

**M3. Versions of the L^q dimension.** The papers cited use the lower dimension or dyadic sums. The paper should say why its bounds apply to them. The Hausdorff dimension of a measure is used (Sections 1.1, 1.5) but not defined.

Old (3):

```latex
For $q=2$ this is the \emph{correlation dimension}, and we write $D_\pm=D_2^\pm$ and $D=D_2$.
```

New (3):

```latex
For $q=2$ this is the \emph{correlation dimension}, and we write $D_\pm=D_2^\pm$ and $D=D_2$. In \cite{Sh15,Sh19} the $L^q$ dimension is defined as $D_q^-$, and in \cite{GSSY,Sh19,SU} the integral $I_q$ is replaced by the sum of $\nu(Q)^q$ over dyadic cubes $Q$, which gives the same numbers. Since $D_q^-\le D_q^+$, our upper bounds for $D_q^+$ apply to all these versions. The Hausdorff dimension of $\nu$ is $\dimH\nu=\inf\{\dimH A:A\text{ Borel},\ \nu(A)>0\}$.
```

**M4. Citation** for the existence and uniqueness of the attractor and of the self-similar measure.

Old (4):

```latex
the unique nonempty compact set with $E=\bigcup_if_i(E)$. The system is \emph{homogeneous}
```

New (4):

```latex
the unique nonempty compact set with $E=\bigcup_if_i(E)$; see \cite[Sections~3.1 and~4.4]{Hu}. The system is \emph{homogeneous}
```

**M5. The trivial inequality.** The title, the abstract and Section 1.4 speak of a loss, but the paper never says that "≤" always holds in (1.1), (1.2).

Old (5):

```latex
D_q(\mu*S_t\mu')=\min\bigl(D_q(\mu)+D_q(\mu'),1\bigr)\qquad\text{for every }t\ne0.
\end{equation}
```

New (5):

```latex
D_q(\mu*S_t\mu')=\min\bigl(D_q(\mu)+D_q(\mu'),1\bigr)\qquad\text{for every }t\ne0.
\end{equation}
The left side is never larger than the right side, even with $D_q^+$ in place of $D_q$. Indeed, $\nu=\mu*S_t\mu'$ satisfies $\nu(B(x+ty,(1+|t|)r))\ge\mu(B(x,r))\,\mu'(B(y,r))$, so $I_q(\nu,(1+|t|)r)\ge I_q(\mu,r)\,I_q(\mu',r)$; and $D_q^+\le1$ for all measures on $\R$ with bounded support, as one sees from Lemma~\ref{lem:pieces} below and H\"older's inequality by covering the support with at most $C/r$ disjoint intervals of length $r$.
```

**M6. Almost every t; residual sets.** The reason for the almost sure statement in the general case is missing. For absolute continuity, residual sets of exceptional parameters are known.

Old (6):

```latex
On the other hand, \eqref{eq:identity} holds for Lebesgue almost every $t$; see the remark after \cite[Theorem~1.1]{NPS} and \cite[Chapter~9]{Ma}. So for the lower correlation dimension the set of exceptional $t$ is a null set, but it is residual.
```

New (6):

```latex
On the other hand, $\mu\times\mu'$ has the correlation dimension $D(\mu)+D(\mu')$, so \eqref{eq:identity} holds for Lebesgue almost every $t$; see the remark after \cite[Theorem~1.1]{NPS} and \cite[Chapter~9]{Ma}. So for the lower correlation dimension the set of exceptional $t$ is a null set, but it is residual. For absolute continuity, residual sets of exceptional parameters occur even for homogeneous systems; see \cite[Theorem~4.1]{NPS} for convolutions and \cite[Theorem~1.1]{Ra} for projections of planar self-similar measures.
```

Old (6b):

```latex
\bibitem[Sh15]{Sh15} P.~Shmerkin,
```

New (6b):

```latex
\bibitem[Ra]{Ra} A.~Rapaport, \emph{A self-similar measure with dense rotations, singular projections and discrete slices}, Adv. Math. \textbf{321} (2017), 529--546, arXiv:1703.09977.

\bibitem[Sh15]{Sh15} P.~Shmerkin,
```

**M7. Section 1.3.** Parts (a) and (b)(i) are for q = 2 only.

Old (7):

```latex
treat self-similar measures with other weights, for every $q>1$.
```

New (7):

```latex
treat self-similar measures with other weights; Theorem~\ref{thm:some}(b) and Theorem~\ref{thm:all}(c) cover every $q>1$.
```

**M8. Section 1.5.** For homogeneous planar systems the identity is known for all q > 1, not only for q ≤ 2.

Old (8):

```latex
is stated for all unit vectors $e$ and $1<q\le2$ \cite[Theorem~4.1]{Sh15}.
```

New (8):

```latex
is stated for all unit vectors $e$ and $1<q\le2$ \cite[Theorem~4.1]{Sh15}; under the open set condition it holds for all $q>1$ \cite[Theorem~8.2]{Sh19}.
```

**M9. Theorem 8.** It is not said why z_q exists and is unique.

Old (9):

```latex
(1-z^2)^{1/2}=\tfrac14(2^q-2)\,z^2 .
\end{equation}
Then
```

New (9):

```latex
(1-z^2)^{1/2}=\tfrac14(2^q-2)\,z^2 .
\end{equation}
It exists and is unique, because on $[0,1]$ the left side decreases from $1$ to $0$ and the right side increases from $0$. Then
```

**M10. Slices of planar sets.** Section 1.6 quotes the opinion that homogeneity in Corollary 8.3 of the Annals paper is "likely an artifact of the proof" and leaves it there. The example of Theorem 8 shows at once that homogeneity cannot simply be dropped. Checked: f_1f_2 and f_2f_1 are homotheties with ratio λ², so their attractor lies in E and on a line and has the dimension s/2 > 0, while dim_H E = s < 1. This statement is new in the paper and not on the sheet; the proof is complete in the remark.

Old (10a):

```latex
is called ``likely an artifact of the proof'' in \cite[remark~d) after Corollary~8.3]{Sh19}.
```

New (10a):

```latex
is called ``likely an artifact of the proof'' in \cite[remark~d) after Corollary~8.3]{Sh19}. The example of Theorem~\ref{thm:planar} shows that it cannot simply be dropped (Remark~\ref{rem:planarslice}).
```

Old (10b):

```latex
This is less than $s$ because $128/9<2^4$.
\end{remark}
```

New (10b):

```latex
This is less than $s$ because $128/9<2^4$.
\end{remark}

\begin{remark}[slices]\label{rem:planarslice}
For homogeneous planar systems with an irrational rotation and the open set condition, the upper box dimension of $E\cap\ell$ is at most $\max(\dimH E-1,0)$ for every line $\ell$ \cite[Corollary~8.3]{Sh19}. For the system in Theorem~\ref{thm:planar} this is false. The maps $f_1f_2=f_1\circ f_2$ and $f_2f_1$ are $z\mapsto\lambda^2z+\lambda R_\gamma b$ and $z\mapsto\lambda^2z+b$. Their attractor $\{\sum_{j\ge0}\lambda^{2j}a_j:a_j\in\{\lambda R_\gamma b,b\}\}$ is contained in $E$ and in a line $\ell$ with the direction $(\lambda R_\gamma-1)b$. As $f_1f_2(E)\cap f_2f_1(E)=\emptyset$, its dimension is $\log2/(2\log(1/\lambda))=\frac s2$. So $\dimH(E\cap\ell)\ge\frac s2>0=\max(\dimH E-1,0)$.
\end{remark}
```

**M11. Earlier work.** Coinciding codes and the correlation dimension: Simon and Solomyak. The old sentence "For a single measure" would then need the words "without exact overlaps".

Old (11):

```latex
For a single measure, a drop of the $L^q$ dimension for large $q$ was found by Usuki
```

New (11):

```latex
For self-similar measures with overlaps, Simon and Solomyak \cite{SiSo} expressed the drop of the correlation dimension, under additional assumptions, by the size of the set of pairs of codes of the same point. Without exact overlaps, a drop of the $L^q$ dimension of a single measure for large $q$ was found by Usuki
```

Old (11b):

```latex
\bibitem[SU]{SU} P.~Shmerkin and S.~Usuki,
```

New (11b):

```latex
\bibitem[SiSo]{SiSo} K.~Simon and B.~Solomyak, \emph{Correlation dimension for self-similar Cantor sets with overlaps}, Fund. Math. \textbf{155} (1998), no.~3, 293--300.

\bibitem[SU]{SU} P.~Shmerkin and S.~Usuki,
```

**M12. Terminology.** "Natural measures" is not defined; the paper says "normalized Hausdorff measures" elsewhere.

Old (12):

```latex
For natural measures and large $q$ a failure of
```

New (12):

```latex
For normalized Hausdorff measures and large $q$ a failure of
```

**M13. Notation.** S_t is a scaling and S_i a random walk.

Old (13):

```latex
Let $S_0=0,S_1,S_2,\dots$ be simple random walk on $\Z$, and let
```

New (13):

```latex
Let $S_0=0,S_1,S_2,\dots$ be simple random walk on $\Z$ (not to be confused with the scalings $S_t$), and let
```

**M14. Proposition 9** has a hypothesis that always holds, and the proof of Theorem 2 verifies it twice. It can be removed.

Old (14a):

```latex
\end{equation}
if the right side is non-negative.
\end{proposition}
```

New (14a):

```latex
\end{equation}
\end{proposition}
```

Old (14b):

```latex
Then $24^{-2k(q-1)\beta}$ is the product of the last two factors, and Lemma~\ref{lem:scales}
```

New (14b):

```latex
Then $24^{-2k(q-1)\beta}$ is the product of the last two factors. As $I_q(\nu,r)\le1$ for all $r$, this implies $\beta\ge0$, and Lemma~\ref{lem:scales}
```

Old (14c):

```latex
As $\alpha(1-\alpha)\le\frac14$, the last term in \eqref{eq:main} is at most $\log\frac98/(2\log24)<\log2/\log24=D(\mu')$. So the right side of \eqref{eq:main} is positive and \eqref{eq:main} holds; it is the first inequality in (a). It is strictly less than $D(\mu)+D(\mu')$ if
```

New (14c):

```latex
So \eqref{eq:main} is the first inequality in (a). Its right side is strictly less than $D(\mu)+D(\mu')$ if
```

Old (14d):

```latex
We have $\theta>1$, so $\theta^2>2\theta-1$, and $\theta^2/(2\theta-1)\le\theta\le2^{q-1}$. So the last term in \eqref{eq:main} is positive and at most $\frac12\log2/\log24<D_q(\mu')$, and \eqref{eq:main} gives the asserted bound.
```

New (14d):

```latex
We have $\theta>1$, so $\theta^2>2\theta-1$ and the last term in \eqref{eq:main} is positive. So \eqref{eq:main} gives the asserted bound.
```

**M15. Proof of Corollary 6.** "The final value of B" is unclear.

Old (15):

```latex
then $A$ is equal to the final value of $B$, so $A\ge B$.
```

New (15):

```latex
then $A$ is equal to the value that $B$ has after the last of these letters of $\omega'$, so $A\ge B$.
```

## 6. Text for the next version: `additions.tex` (md5 a11c1922e3899044b2d2994b8a682c93)

This file appeared in the paper folder during the audit; it is not part of `main.tex`. I read it as well, because it will be merged with these fixes. **Verdict: correct, no change needed.**

- Block 1, 3 (a): e_0 is orthogonal to the fixed point z_2 of f_2; σf_1σ = f_2; hence h_w = h_w̄ for S(w) = 0. A class has 2^L different words and one map, 2^(−nq) Σ_w θ^L with θ = 2^(q−1), and (4^(q−1)/(2^q−1))^k gives d_q; d_q < s because (2^(q−1) − 1)² > 0. Equation (7.2) holds in both directions.
- (b): the intersection over rational q, and the monotonicity of D_q^− in q (Jensen), are correct.
- (c): P(N ≥ n) = 2^(−n) E 2^(ℓ_n); the factor 2·3·(4/3)^(1/2) < 8; the letter N does not depend on γ; |G| ≤ 121/1560 < 0.08, |G′| ≤ 7999k/60840 < 0.14k; 1/50 + 0.0776 < 0.1; 2k arcs with length ≤ 4ε/k each; 315/50 > 2π; 8·630 = 5040; Fubini, Markov's inequality and Borel–Cantelli are used correctly.
- Block 2 (sum ≤ 1), Blocks 4a, 4b (t_* = 1, equality in Theorem 4(a)): correct.
- `additions_checks.py`: (7.3) for random parameters and all words of length ≤ 10, where different classes give different maps; both bounds of Lemma 4.1; P(N ≥ n)·3^(n/2) ≤ 2.31 for n ≤ 300 (exact); the constants; the transversality estimate. The measured exponents at e_0 approach d_q: for λ = 1/4 they are 0.3915 (q = 2, d_2 = 0.3962) and 0.3256 (q = 4, d_4 = 0.3256). The bound with z_q in draft 1 is correct but not sharp.

*Merge.* With `additions.tex`, M9 is not needed (z_q disappears), and the remark of M10 goes to the end of the new Section 7. All other replacements remain as they are. A trial merge of the blocks with all my replacements compiles without warnings (17 pages).

## 7. Remarks without replacement

- For homogeneous systems with strong separation, all weights and 1 < q ≤ 2 an explicit statement is Theorem 6.5 of Shmerkin and Solomyak, Trans. Amer. Math. Soc. 368 (2016), 5125–5151; it may be cited next to Theorem 7.2 of the Annals paper.
- In Lemma 2.3 the weights are called q_k and the exponent q. The letter p or w for the weights would be easier to read.
- Remark 7.1 gives a weaker bound than Theorem 8 and can be deleted (`additions.tex` does this).

## 8. Files

`code_audit2/fixes.diff` (md5 cbfb4521634c9bab207105fd6a88c454), `exact_checks.py`, `numerics.py`, `additions_checks.py` with their outputs (`.out`).
