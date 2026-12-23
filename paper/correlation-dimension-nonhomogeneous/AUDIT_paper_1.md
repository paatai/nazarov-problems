Curated by Paata Ivanisvili

# Paper audit 1: `paper/correlation-dimension-nonhomogeneous` (N188)

Work: Monday 21 December 2026, 22:28 PT to 23:20 PT.
Audited: `main.tex` md5 6bf09482877ec74ffe7975f359030451 at the start and at the end (15 pages; the PDF in the folder has the same text as a fresh compilation; no warnings, no overfull lines).
Read also: `additions.tex` md5 a11c1922e3899044b2d2994b8a682c93 (text for the next version), see Section 6. I did not open the file or the folder of the other auditor.

## 1. Verdict: ACCEPT WITH FIXES

**FATAL 0, MAJOR 0, MINOR 16.** All theorems, propositions, lemmas and remarks are correct as printed, with complete proofs. The fixes concern the abstract, credit, three places where the text can be made exact, and one consequence of Theorem 8 that the paper should state (item 11). `code_audit1/fixes.diff` contains all of them; tested: `patch -p1` applies, three runs of pdflatex give 16 pages without warnings.

## 2. Statements and proofs, line by line

| Statement | Result | What I did |
|---|---|---|
| Lemmas 2.1, 2.2 | correct | closed balls; J_e ⊂ B(x,r) for x ∈ J_e; the sign of log r; β ≥ 0 is used |
| Lemma 2.3 | correct | T is well defined on ℝ; Σq_k ≤ 1 gives T ≥ 0, which is used in the last step; 𝒲_r^n → 𝒲_r^{n+1} replaces exactly the words with ρ_H > r; (2.2) by induction; coinciding maps |
| Lemma 2.4 | correct | direction of all three inequalities; log(ϱr)/log r → 1 |
| Lemma 2.5 | correct | the common prefix is a prefix of u^−, so distances exceed r; Hölder exponents q and q/(q−1); in (c) the factor 2r for balls with arbitrary centre |
| Theorem 1 (a) | correct | 2p² = 361/800, ε² = 1/400; 3200 < 3249; D(μ) > 0.7 by hand and D(μ) = 0.718128986 |
| Theorem 1 (b) | correct | (4/3)^q < (2+2^q)/3 (Jensen); limit of τ_ε; ε_0 depends on q, as stated |
| Theorem 1 (c) | correct | bound < 1 iff s < s_0 iff c^{s_0} < 1 − 2√2/3; 100^{−2/3} < 0.047 < 0.057; also the paragraph after the proof (critical c in (0.0152, 0.0153); β_q(3^{−s}) → s) |
| Lemma 4.1 | correct | generating function, the factorization with y = (1−t)^{1/2}, the coefficients; exact check for 7 values of θ and k ≤ 120, and by enumeration of paths for k ≤ 6 |
| Proposition 9 | correct | powers of 2 and 24 recomputed; for n = 2, 4, 6 in exact arithmetic: the map depends only on (w,ζ), the number of pairs for each ζ, the sums over ζ and w |
| Theorem 2 (a), (b), (c) | correct | s_0 < 1/2, s′ < 1/4; α = 1/2 in (i) and (c); 1/3 < α < 2/3 in (ii); positivity of the right side of (4.2) in all cases |
| Remark 4.2 | correct | 25 different maps with multiplicities m_am_b, Σ = 19²; both systems separated; both quotients irrational; 0.939203 < 0.957071 |
| Proposition 3 | correct | (5.1): ν_t → ν_{t/λ_w} → ν_{tλ′_v/λ_w}, right direction; symmetry of μ′; density of {mβ−nα}; Baire argument with intervals of radius r/R; only D_− is claimed in (b) |
| Remark 5.1 | correct | C ⊂ A; 9/575, 15/64, 45/4 recomputed; the slice has positive dimension and dim(E×E′) < 3/4 |
| Lemmas 6.1, 6.2 | correct | sign in (1.7); disjoint cylinders; (p_up′_v)^qλ_u^{−σ_q} = P_uP′_v uses λ_u = λ′_v |
| Theorem 4 | correct | exponent recomputed; the three maps are always different (item 9); (b) with h_*^n; (c) by (5.1). Test with ratios 2^{−4}, 2^{−7} against 2^{−3}, 2^{−8}: slopes at t_* are 0.356 (q = 5) and 0.332 (q = 8), bounds 0.364 and 0.334, sum of dimensions 0.383 |
| Theorem 5 | correct | meetings form a chain; the first meeting depends only on the two words; 𝒮 has disjoint cylinders and tilted mass 1 (numerically 1.0000000 in two examples); both pairs of (1.6) are in 𝒮 because earlier meetings have larger ratios; the finite subfamily is chosen before Lemma 2.3 is used; merging inequality also if further maps coincide |
| Corollary 6 | correct | Σ is a group; the reading order: after all chosen letters of one side A = B or only the other side is read, so no further letter is needed (13477 lists tested); every reachable difference leads to a meeting (400 systems, exhaustive); all four ratios are g^{kl}; one t_* for all q and all weights |
| Proposition 7 and the remark after it | correct | sums of exact relations; equivalence confirmed on 250 random ratio lists; the case of empty words; T ≥ σ_q from (6.3) |
| Theorem 8 | correct | separation for λ < 1/3; words with S = 0 have no rotation; 4^jK_j first returns; weight 1/2 per letter for every q; Ψ_n ↑ Ψ, limit z ↓ z_q; other directions; Baire. Exact test with cos γ = 3/5, sin γ = 4/5. Computed slopes respect the bound |
| Remark 7.1 | correct | also 1122 and 2211 give equal maps, so log(64/5)/(4 log(1/λ)) would be possible; superseded by the next version |

**Constants.** `constants_integer.py` proves all decimal expansions of the paper by comparisons of integers (powers and integer roots; no logarithm, no interval library, no code of the paper). `code/constants.py` was run again: all values certified.

## 3. Which notion of non-resonance is contradicted

| Statement | Ratios | (1.3) some quotient irrational | (1.4) all quotients irrational | no exact relation (1.5) |
|---|---|---|---|---|
| Theorem 1 (a), (b), (c) | 1/3, 1/3, 1/4 (or c) against 1/3 | holds, identity fails | does not hold | does not hold (1/3 = 1/3) |
| Theorem 2, Remark 4.2 | 1/16, 1/36 against 1/24; 1/20, 1/21 against 1/420 | holds, identity fails | holds, identity fails | does not hold (1/576; 1/420) |
| Theorems 4, 5 | any, with a doubled resonance | no hypothesis; failure at t_* | no hypothesis | does not hold |
| Corollary 6 | all quotients rational | does not hold | does not hold | does not hold; this is the resonant case, where a failure is expected |
| Theorem 8 (plane) | angles γ, −γ | every map has an irrational rotation, identity fails | | γ + (−γ) = 0 |

The introduction says exactly this: the text after Theorem 1 names (1.3), the text before Theorem 2 names (1.4), and Sections 1.3 and 8 (1) say that the case without exact relations stays open. No sentence claims more. The only place where the notion is not clear is the abstract, which uses "non-resonance" without having introduced it (item 2). Item 8 adds to Corollary 6 that its hypothesis is the negation of (1.3).
The reading of the source is right: Nazarov–Peres–Shmerkin write "Borrowing the terminology of [9]", and Peres–Shmerkin define "algebraically resonant" by "for all j ≤ n and j′ ≤ n′, the ratio … is rational".

## 4. Sources

Opened and compared (arXiv versions, current version numbers checked): [NPS] Theorem 1.1, the remark after it, Section 5 (the quotation is verbatim); [PS] Theorems 2 and 4, definition of resonance; [HS] Theorems 1.4, 1.6; [BKPW] Theorem 1.5; [SU] Theorems 1.1, 1.5, Remark 1.4, Sections 7.1, 8.1; [Sh19] Lemmas 1.7, 1.8, Theorems 7.2, 8.2, Corollary 8.3 with remark d); [Sh15] definition of irrational type, Theorems 3.1, 4.1, end of Section 4.1; [GSSY] Theorem 2.1 and the text after it; [AHW] introduction; [Us] Theorem 1.7; [BKT] Section 1.2.2 (version 3). All statements are used with the right hypotheses, and all numbers are right. The bibliographic data agree with Crossref and arXiv. [Hu], Section 5.3, Theorem (1), contains also that the normalized Hausdorff measure is the self-similar measure with weights λ_i^s. [Ma] I could not open; the numbers 4.14 and 8.10 agree with citations in other papers.
Missing or incomplete credit: items 1, 10, 11, 16.
Earlier work: five web searches, the newest 40 arXiv entries on convolutions, projections and slices of self-similar measures, and the passages on resonance in ten recent papers. I found no earlier example for Theorems 1, 2, 8.

**On item 11.** Shmerkin's remark d) ("the homogeneity assumption is likely an artifact of the proof") concerns slices of planar self-similar sets. The paper quotes it but does not say that its own planar system contradicts it: E contains the attractor of f_1f_2 and f_2f_1, which has dimension s/2 and lies on a line, while max(dim E − 1, 0) = 0. This takes three lines and should be in the paper. It is of interest beyond that: versions 1 and 2 of arXiv:1609.08053 (M. Wu; Annals 2019) state in Remark 1.7 (2) that the slicing theorem extends to systems z ↦ λ_iO_{ξ_i}z + t_i with all ξ_i irrational. This is false for ξ_2 = −ξ_1. The sentence is not in version 3 and not in the published paper, so I would not mention it in the text. I found the observation nowhere.

## 5. Issues and exact replacements

FATAL: none. MAJOR: none. MINOR: 16. Each old text occurs exactly once in `main.tex`; the new texts are tested together.

**1.** Abstract, credit. Theorem 1.1 of the source is proved for the central Cantor sets C_a, C_b. For homogeneous sets with strong separation the source only says that the proof "extends, with minor modifications" (the paper quotes this correctly in Section 1.1).

Old:
```latex
be the natural measures of two homogeneous self-similar sets with strong separation and incommensurable contraction ratios. Nazarov,
```
New:
```latex
be the normalized Hausdorff measures on two central Cantor sets with incommensurable contraction ratios. Nazarov,
```

**2.** Abstract. "Non-resonance" is used without having been introduced; the reader cannot know what "it does not if non-resonance means" refers to.

Old:
```latex
They left open whether this holds for arbitrary self-similar measures. We show that it does not if non-resonance means that some quotient
```
New:
```latex
They left open whether this holds for arbitrary self-similar measures without resonance. We show that it does not if ``without resonance'' means that some quotient
```

**3.** Abstract, order of quantifiers. The weights depend on q (Theorems 1(b), 2(c)).

Old:
```latex
and for suitable weights the $L^q$ dimension drops for every given $q>1$. All our examples
```
New:
```latex
and for every given $q>1$ there are weights for which the $L^q$ dimension drops. All our examples
```

**4.** Section 1.1. The Hausdorff dimension of a measure is used in Sections 1.1, 1.5, 7 but not defined.

Old:
```latex
and we write $D_\pm=D_2^\pm$ and $D=D_2$.
```
New:
```latex
and we write $D_\pm=D_2^\pm$ and $D=D_2$. The Hausdorff dimension $\dimH\nu$ is the infimum of $\dimH A$ over all Borel sets $A$ with $\nu(\R^d\setminus A)=0$.
```

**5.** Theorem 2(b)(ii). The bound 0.6458 is a rounded number without a formula, so the statement depends on the script. There is a closed form: α(1−α) = 4·24^{−2s}, hence the bound is 2s − log(9/2)/(2 log 24) = 0.645799….

Old:
```latex
D_+(\mu*\mu')\le0.6458<\dimH E+\dimH E'=0.659\ldots .
```
New:
```latex
D_+(\mu*\mu')\le2\dimH E-\frac{\log(9/2)}{2\log24}=0.645\ldots<\dimH E+\dimH E'=0.659\ldots .
```

Old:
```latex
$s+\log2/\log24=0.65932\ldots$, and the bound in case (ii) is $0.64579\ldots$.
```
New:
```latex
and $s+\log2/\log24=0.65932\ldots$. In case (ii) we have $\alpha(1-\alpha)=4\cdot24^{-2s}$, so the bound in (a) is $2s-\log\frac92/(2\log24)=0.64579\ldots$.
```

**6.** After Proposition 3. (1.1) contains "for every t ≠ 0", so it cannot "hold for almost every t".

Old:
```latex
On the other hand, \eqref{eq:identity} holds for Lebesgue almost every $t$;
```
New:
```latex
On the other hand, the equality in \eqref{eq:identity} holds for Lebesgue almost every $t$;
```

**7.** Section 1.3. Theorems 1(a) and 2(b)(i) are for q = 2 only.

Old:
```latex
treat self-similar measures with other weights, for every $q>1$.
```
New:
```latex
treat self-similar measures with other weights, for $q=2$ and for every given $q>1$.
```

**8.** Corollary 6. Say that the hypothesis is exactly the negation of (1.3) ("algebraically resonant"). Then the reader sees which case of the trichotomy is treated. (If all quotients are rational, all logarithms are rational multiples of log λ′_1.)

Old:
```latex
Suppose that all numbers $\log\lambda_i$ and $\log\lambda'_j$ are rational multiples of one number. Then the systems
```
New:
```latex
Suppose that \eqref{eq:some} does not hold, that is, all numbers $\log\lambda_i$ and $\log\lambda'_j$ are rational multiples of one number. Then the systems
```

**9.** Proof of Theorem 4(a). The three maps are always different, so the case distinction is not needed.

Old:
```latex
In Lemma~\ref{lem:sub}, with the weights of equal maps added, the sum is at least $\rho^{q(s+s')-T}(2^q+2)$, with equality if the three maps are different. So $T\le q(s+s')-\log(2+2^q)/\log(1/\rho)$, and $D_q^+(\nu)\le T/(q-1)$ gives (a).
```
New:
```latex
By \eqref{eq:tstar} the values of these three maps at $0$ are $h_*(0)$ and $h_*(0)\pm(f_{u_1}(0)-f_{u_2}(0))$, so the maps are different. By Lemma~\ref{lem:sub}, $D_q^+(\nu)\le T/(q-1)$ with $\rho^{q(s+s')-T}(2^q+2)=1$. This is (a).
```

**10.** Section 1.5, credit. For homogeneous planar systems the identity is known for all q > 1, not only for q ≤ 2; and the statement on the Hausdorff dimension needs its reference here.

Old:
```latex
is stated for all unit vectors $e$ and $1<q\le2$ \cite[Theorem~4.1]{Sh15}. A planar
```
New:
```latex
is stated for all unit vectors $e$ and $1<q\le2$ \cite[Theorem~4.1]{Sh15}. Under the open set condition it holds for all $q>1$ \cite[Theorem~8.2]{Sh19}. A planar
```

Old:
```latex
the corresponding identity for the Hausdorff dimension holds, and according to
```
New:
```latex
the corresponding identity for the Hausdorff dimension holds \cite[Theorem~1.6]{HS}, and according to
```

**11.** **Recommended addition: slices of planar sets.** The paper quotes the expectation that homogeneity is not needed for slices, and the question of [GSSY] (which is about projections of planar measures), without saying that the system of Theorem 8 answers both in the negative. See Section 4. The new remark has a complete proof; it also gives the missing reference to Wu, who proved the slicing theorem independently. The remark is my own addition and has only my check, so someone else should read its six lines before it goes in.

Old:
```latex
They note that homogeneity ``is critical for our method, and it would be interesting to know whether it can be dropped''. For slices of planar self-similar sets the homogeneity assumption is called ``likely an artifact of the proof'' in \cite[remark~d) after Corollary~8.3]{Sh19}.
```
New:
```latex
For projections of planar measures they note that homogeneity ``is critical for our method, and it would be interesting to know whether it can be dropped''. For slices of planar self-similar sets the homogeneity assumption is called ``likely an artifact of the proof'' in \cite[remark~d) after Corollary~8.3]{Sh19}. The system in Theorem~\ref{thm:planar} shows that it cannot simply be dropped in either case, even if every map contains an irrational rotation (Remark~\ref{rem:planarslices}).
```

Old:
```latex
This is less than $s$ because $128/9<2^4$.
\end{remark}
```
New:
```latex
This is less than $s$ because $128/9<2^4$.
\end{remark}

\begin{remark}[slices]\label{rem:planarslices}
Let $E$ be the attractor of a homogeneous planar system $z\mapsto\lambda R_\gamma z+c_i$ with $\gamma/\pi\notin\Q$ and the open set condition. Then $\dimH(E\cap\ell)\le\max(\dimH E-1,0)$ for every line $\ell$ \cite[Corollary~8.3]{Sh19}; for strong separation see also \cite[Theorem~1.6]{Wu}. This bound fails for the attractor $E$ of the system in Theorem~\ref{thm:planar}, although both maps contain irrational rotations. To see this, let $F\subset E$ be the attractor of the maps $f_1\circ f_2(z)=\lambda^2z+\lambda R_\gamma b$ and $f_2\circ f_1(z)=\lambda^2z+b$. These maps send $E$ into the disjoint sets $f_1(E)$ and $f_2(E)$, so $\dimH F=\log2/\log(\lambda^{-2})=s/2$. As $\lambda R_\gamma b-b$ is orthogonal to $e_0$, the projection $\Pi_{e_0}$ is constant on $F$, and $F$ lies on a line $\ell$. So $\dimH(E\cap\ell)\ge s/2>0=\max(\dimH E-1,0)$.
\end{remark}
```

Old:
```latex
\bibitem[Us]{Us} S.~Usuki, \emph{On the $L^q$ dimension of stationary measures for M\"obius iterated function systems}, unrefereed preprint, arXiv:2501.13729, 2025.
```
New:
```latex
\bibitem[Us]{Us} S.~Usuki, \emph{On the $L^q$ dimension of stationary measures for M\"obius iterated function systems}, unrefereed preprint, arXiv:2501.13729, 2025.

\bibitem[Wu]{Wu} M.~Wu, \emph{A proof of Furstenberg's conjecture on the intersections of $\times p$- and $\times q$-invariant sets}, Ann. of Math. (2) \textbf{189} (2019), no.~3, 707--751, arXiv:1609.08053.
```

**12.** Section 1.6. "Natural measures" is not defined in the text.

Old:
```latex
For natural measures and large $q$ a failure of
```
New:
```latex
For normalized Hausdorff measures and large $q$ a failure of
```

**13.** Section 1.6. For a given q the weights have to be chosen (Theorem 1(b)).

Old:
```latex
The point of Theorem~\ref{thm:some} is that the identity fails for $q=2$ and for every fixed $q>1$.
```
New:
```latex
The point of Theorem~\ref{thm:some} is that the identity fails for $q=2$ and, with suitable weights, for every given $q>1$.
```

**14.** Remark 4.2. Section 1.3 says that all examples contain an exact relation; name it here as well.

Old:
```latex
$\log20/\log420$ and $\log21/\log420$ are irrational. Let
```
New:
```latex
$\log20/\log420$ and $\log21/\log420$ are irrational. The exact relation is $\frac1{20}\cdot\frac1{21}=\frac1{420}$. Let
```

**15.** Section 6.4. The letter g denotes a number and, in the same section, the maps g_j.

Old:
```latex
There are $g\in(0,1)$ and positive integers $a_i,b_j$ with $\lambda_i=g^{a_i}$ and $\lambda'_j=g^{b_j}$.
```
New:
```latex
There are $\kappa\in(0,1)$ and positive integers $a_i,b_j$ with $\lambda_i=\kappa^{a_i}$ and $\lambda'_j=\kappa^{b_j}$.
```

Old:
```latex
All four ratios are $g^{kl}$, so
```
New:
```latex
All four ratios are $\kappa^{kl}$, so
```

**16.** Section 1.1 (optional). A recent preprint uses the name "arithmetic non-resonance" for exactly the condition (1.3); this supports the reading of the question. The problem sheet cites it for this purpose.

Old:
```latex
So non-resonance means
\begin{equation}\label{eq:some}
```
New:
```latex
So non-resonance (``arithmetic non-resonance'' in \cite{ARW}) means
\begin{equation}\label{eq:some}
```

Old:
```latex
Paper No. e70177, arXiv:2410.19648.
```
New:
```latex
Paper No. e70177, arXiv:2410.19648.

\bibitem[ARW]{ARW} A.~Algom, F.~Rodriguez Hertz, and Z.~Wang, \emph{Absolutely continuous convolutions and projections of fractal measures}, unrefereed preprint, arXiv:2609.36035, 2026.
```

**Not in the diff (optional).**
(a) In Theorem 2(a), 4α(1−α) = 16p²p̂²·24^{2D(μ)}. So the bound is log(2/(9p²p̂²))/(2 log 24), without D(μ), in analogy to β_2(p) = log(2/(3p²))/log 3 in Lemma 3.1.
(b) The numbers of the displays (2.3), (5.2) and (6.2) are not referred to.
(c) `code/constants.py` prints the certified digits, not "the enclosures", as its first comment says.

## 6. `additions.tex` (text for the next version), md5 a11c1922e3899044b2d2994b8a682c93

Read line by line; **correct, no change needed**.
- *Block 1, 3 (a).* σ is the reflection in the perpendicular bisector of the fixed points; σf_1σ = f_2; Π_{e_0}σ = Π_{e_0}; so h_{w̄} = h_w for S(w) = 0. The classes have 2^{L(w)} words and one map (exact check for all words of length ≤ 10, three parameter sets; the number of different maps is the Catalan number). Σ over a class: 2^{−L}2^{(L−n)q}; θ = 2^{q−1}; d_q < s by (2^{q−1}−1)² > 0.
- *(7.2).* Equality for all k ∈ ℤ, because both k and −k occur.
- *(b).* D_q^− is non-increasing in q; one G_δ set for all q.
- *(c).* The number of words with the same |S| is 2^{ℓ_n}; P(N ≥ n) ≤ 8·3^{−n/2} (exact check for n ≤ 60); k ≥ 1; the formula for F; 121/1560 < 0.08, 7999/60840 < 0.14; 2k arcs; 8ε, 315ε, 630, 5040; Fubini and Borel–Cantelli. The first version of the block, with λ ≤ 1/10 (31/90, 499/810, 16ε, 126ε, 252, 2016), is correct as well. Test with 60 digits, words of length 21: I_2(Π_{e_0}μ, λ^k)·3^{k/2} for k = 4, 8, 12, 16, 20 is 1.69, 1.86, 1.93, 1.97, 1.98 (λ = 1/40) and 1.69, 1.87, 1.96, 2.00, 2.02 (λ = 1/10), so it converges as it should.
- *Block 2.* The upper bound follows from a_0 = 1, a_j ≤ 0. *Blocks 4a, 4b.* t_* = 1 in both cases; equality in Theorem 4(a) in the example; the condition s + s′ ≤ 1 is ρ ≤ 1/4.
- *Merge.* The 16 fixes and all blocks together compile without warnings (17 pages). Remark 7.1 is dropped; the new remark on slices (item 11) stays, at the end of Section 7. It explains the limit s/2 of d_q as q → ∞. In item 11 the reference to Theorem 8 stays correct.

## 7. Writing

Clear and short; no undefined symbols except dim_H of a measure (item 4); author line, Acknowledgments sentence (once) and metadata as required; no other names of tools or companies, no addresses. All labels, references and citations are resolved; all entries of the bibliography are cited.

## 8. Files in `code_audit1/`

`fixes.diff` (md5 e858650cebdd1b7ee0a72bc84be8b44c); `constants_integer.py`, `structure_exact.py`, `planar_exact.py`, `numeric_float.py` with outputs `.out` (one process, together less than one minute of CPU time). The first three use exact arithmetic except where the output says "float".
