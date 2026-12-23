Curated by Paata Ivanisvili

# N188: hostile audit A of `constructor_A.md`, and of `constructor_A2.md`

Role: hostile auditor. Work 20:16–21:30 PT, 21 December 2026.
Audited versions: `constructor_A.md` md5 695db88dd32cd87719bf6c2f197005ba; `constructor_A2.md` md5 e39334126e63009335d01bc98ab52085 (Part II).
I did not read any `blind_*` file. My code and its output are in `code_audit_A/`. Third-party papers were kept outside the repository.

## 0. Verdicts

**Part I (`constructor_A.md`)**

| Claim | Verdict |
|---|---|
| Lemma A (sub-system bounds D_q^+ from above), Lemma B (D_q for strong separation) | **VALID** |
| Theorem 1, both parts (q=2 with the explicit weights; every q∈(1,∞) with small ε) | **VALID** |
| Theorem 2 (normalized Hausdorff measures, third ratio c ≤ 1/100) | **VALID** |
| Theorems 3, 3′, Proposition 3″ (all pairs of ratios incommensurable) | **VALID** |
| Proposition 4 (dense set of λ for D_+, residual set for D_−) | **VALID** |
| Proposition 5 (slices) | **VALID** |
| §8 (reading of the question), §9 (literature) | **VALID WITH FIXES** (additions, §5 below) |
| §11 (proposed sheet text) | **VALID WITH FIXES** (F1–F5 in §5 below; accepted text in §6) |

**Part II (`constructor_A2.md`)**

| Claim | Verdict |
|---|---|
| Theorem A, Theorem B, Lemmas 1–3, Proposition C, Corollaries D, D′ | **VALID** |
| Proposition 4.1, Lemma 4.2 and its consequence | **VALID WITH FIXES** (one hypothesis to be written out, §8) |
| (M) | correctly tagged as open |
| Theorem E, Theorem E′ (planar measures) | **VALID** |

**Novelty.** *New as far as we can tell; elementary.* I found no source that records the failure of the correlation-dimension (or L^q) identity for non-homogeneous measures, in the full texts of 399 works or by web search (§4). So the sheet becomes **"answered here"**, not "solved in the literature", with the precise scope in §1.

**Scope in one sentence.** The source asks a question, not a conjecture, and leaves the arithmetic hypothesis unwritten; the answer is *no* for the correlation dimension under the authors' own notion of non-resonance (some quotient log λ_i/log λ′_j irrational), and also if all quotients are irrational, in both cases already for normalized Hausdorff measures; nothing is claimed, and nothing follows, for systems without an exact relation Πλ_i^{n_i}=Πλ′_j^{m_j}.

## 1. What the source asks, and what each theorem answers

Text of arXiv:0905.3850v1, §5, pp. 18–19 (the text available under the DOI of the published version has the same paragraph): "It is not hard to see that the proof of Theorem 1.1 extends, with minor modifications, to the restrictions of Hausdorff measure to pairs C, C′ of homogeneous self-similar sets satisfying the strong separation condition. In the case of sets, it is possible to reduce the general self-similar case to the homogeneous one […]. However, for measures such reduction does not work, and we do not know if Theorem 1.1 is valid for measures on arbitrary self-similar measures."

* **Status of the statement:** an open question ("we do not know if"), not a conjecture.
* **Dimension:** Theorem 1.1 is a statement about the correlation dimension D for every λ≠0; Hausdorff and packing dimension follow from it ((1.7) there).
* **Measures:** the phrase is garbled. Narrow reading: Hausdorff measures on arbitrary (non-homogeneous) self-similar sets. Wide reading: arbitrary self-similar measures, so arbitrary weights. The homogeneous case is not the question.
* **Arithmetic hypothesis:** not written for the general case. The paper uses the terminology of its reference [9] ("Borrowing the terminology of [9] […] algebraic resonance"), and [9] (Peres–Shmerkin) defines it for general systems: "We say that these two i.f.s. are algebraically resonant if for all j ≤ n and j′ ≤ n′, the ratio log|r_j|/log|r′_{j′}| is rational." The sentence on sets refers to Theorem 2 of [9]: "If there exist j, j′ such that log(|r_j|)/log(|r′_{j′}|) is irrational, then dim(K+K′)=min(dim(K)+dim(K′),1)". So "some pair is incommensurable" is the authors' own notion, and it is also the condition printed on the sheet.

| Theorem | Measures | Hypothesis on the ratios | Contradicts |
|---|---|---|---|
| 2 | Hausdorff | some pair | the identity in the narrow reading and in the authors' terminology. This is the decisive one |
| 1 | special weights | some pair | the wide reading only; alone it would not answer the narrow one |
| 3′ | Hausdorff | every pair | the narrow reading even with the stronger hypothesis |
| 3 | special weights | every pair | the wide reading, stronger hypothesis |

None of them contradicts the identity under the hypothesis "no exact relation Πλ_i^{n_i}=Πλ′_j^{m_j}". In print this kind of condition is called natural for slices: Algom–Hochman–Wu (arXiv:2410.19648, introduction): "It might be expected to hold under the natural arithmetical condition, namely when span_ℚ{log α_i}∩span_ℚ{log β_j}={0}". All examples of the constructor violate it. An expert may therefore say that the question was meant with this stronger condition; the sheet must say clearly which question is answered. The constructor does this in §8; the proposed text needs F1 and F2.

## 2. The proofs, line by line

**Lemma A.** T is well defined (strictly increasing function from 0 to ∞); Σq_k ≤ 1 by total mass, so T ≥ 0; this sign is used in the last step and is correct. The stopping family 𝒲_r is finite, and (2), (3) are preserved when H is replaced by {Hk}: (3) because q_Hh_H(·) is applied to an inequality between positive measures and h_Hh_kν=h_{Hk}ν. ν(B(x,Lr)) ≥ q_H for x∈h_H(J) uses one term of (3); the integral uses (3) again; so 𝒞^{(q)}(Lr) ≥ Σq_H^q ≥ (ρ_min r)^T. The sign of the logarithms is right, so the bound is one for the *upper* dimension D_q^+. Repeated maps are allowed; merging can only increase Σq_k^qρ_k^{−T}. No limit interchange occurs.
**Lemma B.** For w≠w′ in 𝒲_r the common prefix u is a proper prefix of both, so λ_u ≥ λ_{w^−}>r and the distance is ≥ λ_uδ>rδ. Upper and lower dimension agree. Correct.

**Theorem 1.** Images [0,1/3], [3/8,5/8], [2/3,1]: disjoint. Relation (5): g_aμ∗g_bμ′=k_{(a+b)/2}ν with weights (1−ε)(¼,½,¼). Independence enters only in "convolution of the two inequalities", which is legitimate for positive measures. Sum of squares (19/20)²·3/8=1083/3200>1/3. General q: strict Jensen for (¼,½,¼), continuity in ε, D_q(μ)+D_q(μ′)→2 log 2/log 3>1. Quantifiers are as stated (ε_0 depends on q). Correct.
**Theorem 2.** The normalized Hausdorff measure is the self-similar measure with weights 3^{−s},3^{−s},c^s, so (4) holds with ε=c^s; s>log 2/log 3 because 2·3^{−s}<1; ε<100^{−log 2/log 3}=0.054719…<1−(8/9)^{1/2}=0.057190…. The margin is small but the inequality is certified (`constants_exact.py`), also by the hand computation in the text. Correct.
**Theorems 3, 3′.** (a) 𝒫_M is prefix-free in the product alphabet. (b) For w∈ℛ, |w|=|v|=2k, both contractions are 24^{−2k}, so the piece of μ×μ′ is mapped by x+y to a genuine copy of ν. (c) λ_{w_1…w_{j−1}} depends on the types only; the first letters enter through (e_1+e_1′)/2; multiplicities 1,2,1 with equal weights. (d) Bookkeeping: 4^{2k−1}·6·4^{−2k}=3/2; (p_ap_b)²24^{2T}=𝐀𝐁z²; 4𝐀𝐁=1−δ². (e) Φ(z)=1 at z²=8/(9(1−δ²))<1 since δ²<1/9; the limit M→∞ is taken in a monotone sequence of finite sums at a fixed z, then z↓z_*. Correct. The coincidences used are all exact coincidences within a type (my count for word length ≤ 18 gives exactly the predicted numbers).
**Sub-measure argument in general.** μ ≥ cκ gives lower bounds for 𝒞_μ, hence *upper* bounds for D_±; used in this direction everywhere. The exponentially small mass of the sub-system is taken into account (the factor (1−ε)^{2n}, respectively the tilted weights).
**Proposition 4.** (12) is right (λ_0=λλ′_v/λ_w). In (b) the inequality 𝒞_{ν_λ}(2r) ≥ 𝒞_{ν_{λ_1}}(r) for |λ−λ_1|·diam ≤ r is right, and only the lower dimension is claimed. Consistent with the a.e. statement: the bad set is residual but Lebesgue-null.
**Proposition 5.** Theorems 1, 2: C⊂E, so the diagonal slice of E×C has dimension log 2/log 3>dim E+dim C−1. Theorems 3, 3′: m=45/4, n=9/575 recomputed. Correct.

## 3. Numbers

`constants_exact.py` uses my own interval arithmetic with rational end points (no floating point): Theorem 1: D(μ)=0.718128986…, D(μ′)=0.630929753…, sum 1.349058739…, bound 0.986167597…. Theorem 2: bound <0.9953 (0.97679 for c=1/100). Theorem 3: sum 0.656798513…, bound 0.638267827…. Theorem 3′: s=0.441217197…, δ=0.177013779…, sum 0.659321489…, bound 0.645799416…. All values in the constructor's file are confirmed. A new run of `code_A/verify_constants.py` and `check_blocks.py` reproduces `code_A/output.txt`.
`collisions_theorem3.py` gives **finite exact certificates** for Theorems 3 and 3′ that use neither return words nor a limit: with *all* balanced words of length 12 (Theorem 3) or 16 (Theorem 3′) the exact number of coincidences already forces D_+<D(μ)+D(μ′) (bounds 0.65529<0.65679 and 0.65891<0.65932).
`energy_theorem1.py` (floating point, test only): 𝒞_ν(2·3^{−n}), n ≤ 7, is consistent with the proved lower bound; slopes at λ=1 are 0.92–0.934, at two generic λ 0.99.

## 4. Literature

**Searched.** (i) Citation lists (two services, 21 December 2026) of the source, Peres–Shmerkin 2009, Hochman–Shmerkin 2012, Shmerkin 2019, Galicer et al. 2016, Shmerkin's surveys of 2015, 2019 and 2021, Shmerkin–Solomyak 2014, Saglietti–Shmerkin–Solomyak 2018, Bárány et al. 2023, Algom–Shmerkin 2024, Algom–Hochman–Wu 2024, Shmerkin–Usuki 2026: 400 different arXiv works; I scanned the full text of 399 for (non-homogeneous / resonance / projection / convolution) near (L^q, correlation dimension, Frostman exponent), with and without words of failure, and read every hit; for the 30 arXiv works citing the source I read every passage where it is cited. (ii) arXiv listing searches; 20 web searches. (iii) Read in the relevant parts: all papers cited in §9 of the constructor's file, and Corso–Shmerkin 2409.04608, Algom–Shmerkin 2407.16262, Jin–Sahlsten 2611.12607 and 2609.29301, Algom–Rodriguez Hertz–Wang 2607.15635, Pyörälä 2511.14493, Jiang–Li–Li–Wu 2607.19813, Bárány–Kolossváry–Troscheit 2509.07888, Falconer's 2026 survey 2602.22002, Hochman's survey for the 2018 congress, the 2017 Oberwolfach report 47, Yavicoli's thesis (2019). **Not seen:** the text of the 2023 book of Bárány–Simon–Solomyak (only its table of contents); talk slides; a few theses.

**Result.** No source states that the identity fails, or that incommensurability of some or of all pairs is not enough. The closest passages, verbatim:
1. Shmerkin, Ann. of Math. 189 (2019), remark d) after Corollary 8.3 (planar slices; *not quoted by the constructor*): "The hypothesis that α/π is irrational is necessary: if C is the middle-thirds Cantor set, then the diagonal of C × C is an affine copy of C. However, the homogeneity assumption is likely an artifact of the proof." So the expectation in print was that homogeneity can be dropped.
2. Shmerkin's survey, arXiv:1501.00875, §4.1: "The problem of whether Theorem 4.1 remains valid in this setting, for any values of q, remains open." (Setting: arbitrary planar self-similar measures of irrational type.)
3. Galicer et al., §2.2: "The assumption that each rule is homogeneous is critical for our method, and it would be interesting to know whether it can be dropped"; §6.4: "Unfortunately, L^q dimensions do not play nicely with integral representations, but Hausdorff dimension does."
4. Shmerkin–Usuki, arXiv:2611.00962v1, Remark 1.4: "It is plausible that (1.3) holds assuming only that" (1.4) [no exact relation]; §7.1: "A necessary condition for Definition 7.1 is" (7.1), i.e. necessary for their *definition*; "the latter can fail whenever α_i=β_j for even one pair i, j", where "the latter" is again Definition 7.1. (1.3) is the slicing bound. No statement about necessity for (1.2) or (1.3). Confirmed: v1 is the only version; the source is not in their bibliography.
5. Corso–Shmerkin, §5, on products of several *homogeneous* measures: "may have projections with L^q-dimension drop. In fact, this is the case as soon as λ_i=λ_j for some i≠j". This is ordinary resonance between two homogeneous factors.
6. Relatives of the mechanism for one measure: Usuki, arXiv:2501.13729, Theorem 1.7; also Bárány–Kolossváry–Troscheit, arXiv:2509.07888, §1.2.2 (*not in the constructor's list*): an analytic system with strong exponential separation for which "the natural measure exhibits a dimension drop of the L^q dimension for large q" (two maps with a common fixed point).
The web summary "Shmerkin and Wang" mentioned by the constructor could not be reproduced; one of my searches produced a similar unsupported attribution. Neither has a document behind it.

**Assessment.** Theorems 1 and 2 are a perturbation of the resonant pair (C,C): the L² norm varies continuously when a map of small weight is added, the hypothesis "some pair" does not. For large q the failure under "some pair" is even immediate from the slice C⊂E and [Sh, Lemmas 1.7, 1.8]. An expert will call this easy. It is nevertheless a correct answer to the question as printed, and it contradicts an expectation in print (item 1). I accept: *new as far as we can tell, elementary*.

**Citations of the positive results** (checked at the source).
* Hochman–Shmerkin, Theorem 1.4: exact. "Regular IFS" there means C^{1+ε}, orientation preserving, f_i((0,1)) pairwise disjoint subintervals of (0,1) (not strong separation); the "minimality assumption" holds "when there are d rationally independent numbers among the numbers λ(f_j^{(i)})"; all λ≠0. Applies to all examples.
* Bárány–Käenmäki–Pyörälä–Wu, Theorem 1.5: exact; no separation; "independent" is implied by log λ(f_i)/log λ(g_j)∉ℚ for some pair.
* Packing dimension: correct via exact dimensionality.
* Shmerkin–Usuki, Theorem 1.1: exact, for the systems with the **open set condition** (Theorem 7.1: strong exponential separation) and the Diophantine condition along infinitely many N; every q∈(1,∞), every r≠0, arbitrary weights. The examples violate the condition (1/3=1/3; 16·36=24²), so there is no conflict.
* Shmerkin 2019, Theorem 7.2: exact (homogeneous, exponential separation).

## 5. Required fixes (all minor)

* **F1 (sheet text, "What this means").** "So 'without resonance' must exclude exact relations Πλ_i^{n_i}=Πλ′_j^{m_j}" is an overclaim. Only some relations are shown to be harmful; for a relation such as 1/3=1/3 with one map of ratio 1/3 on each side and otherwise independent ratios nothing is proved (and by Proposition C of the second file the method gives nothing). Write "must exclude **at least some** exact relations".
* **F2 (sheet text).** Say explicitly that every example contains an exact relation and that nothing is claimed without one.
* **F3 (sheet text).** "If this is done in a quantitative way, the identity is true" must include the separation hypothesis: "under the open set condition".
* **F4 (sheet text).** In "Proof in brief" say that ν is a compactly supported probability measure, the family is finite, and 0<ρ_k<1.
* **F5 (sheet, "Previous results").** Update two bullets: "Most recent confirmation of openness" quotes a sentence about (1.3), the slicing bound, not about (1.2); "What remains open" must no longer list "bare non-resonance" as open for the correlation dimension. Optional: for [HS] replace "strongly separated" by "with disjoint images f_i((0,1))".
* **F6 (constructor's §9, for the record).** Add quotations 1 and 6 of §4 above.

No fix concerns a theorem or a proof.

## 6. Accepted wording for the sheet

Status line: "Answered in the negative for the correlation dimension under the non-resonance conditions 'some quotient log λ_i/log λ′_j irrational' and 'all quotients irrational', also for normalized Hausdorff measures; positive for the Hausdorff dimension (known). Open: correlation dimension when there is no exact relation between the ratios and no Diophantine condition is assumed; overlaps." Not acceptable: "solved" without this qualification.

The following text compiles in the template of the sheet (preamble: `\newtheorem*{theorem*}{Theorem}`; new bibliography item `Us`).

```latex
\section{Our progress}
\textbf{For the correlation dimension the answer is negative} if ``without resonance'' means
that $\log\lambda_i/\log\lambda'_j\notin\mathbb Q$ for some $i,j$. For sets this is the authors'
own notion (\cite{PS} calls two systems ``algebraically resonant'' if all these quotients are
rational), and under it the identity is true for sets \cite[Theorem~2]{PS} and for the Hausdorff
dimension of measures \cite{HS,BKPW}. The answer is still negative if
$\log\lambda_i/\log\lambda'_j\notin\mathbb Q$ for \emph{all} $i,j$, and in both cases the
measures can be normalized Hausdorff measures on strongly separated sets. All our examples
contain an exact relation $\prod\lambda_i^{n_i}=\prod(\lambda'_j)^{m_j}$, $(n,m)\neq0$; they say
nothing about systems without such relations. Write $D_+$, $D_-$ for the upper and lower
correlation dimension.

\begin{theorem*}
\textup{(1)} Let $\mu$ be the self-similar measure of $x/3$, $(x+2)/3$, $x/4+3/8$ with
weights $\frac{19}{40},\frac{19}{40},\frac1{20}$, and $\mu'$ the Cantor measure. Then
$D(\mu)+D(\mu')>1.3$, but $D_+(\mu*\mu')\le\log(3200/1083)/\log3<0.987$. For every
$q\in(1,\infty)$ there are weights $(p,p,1-2p)$ for which the $L^q$ dimensions satisfy
$D_q^+(\mu*\mu')<1<D_q(\mu)+D_q(\mu')$.

\textup{(2)} Let $E$ be the attractor of $x/3$, $(x+2)/3$, $cx+t$ with $0<c\le1/100$,
$\log c/\log3\notin\mathbb Q$, $[t,t+c]\subset(\frac13,\frac23)$, and let $\mu,\mu'$ be the
normalized Hausdorff measures on $E$ and on the middle-third Cantor set $C$. Then
$D(\mu)+D(\mu')=\dim E+\dim C>1$, but $D_+(\mu*\mu')<1$.

\textup{(3)} Let $E$, $E'$ be the attractors of $x/16$, $x/16+\frac12$, $x/36+\frac14$,
$x/36+\frac34$ and of $x/24$, $x/24+\frac12$, and let $\mu,\mu'$ be the normalized
Hausdorff measures. Both quotients $\log16/\log24$, $\log36/\log24$ are irrational,
$D(\mu)+D(\mu')=\dim E+\dim E'=0.6593\ldots<1$, but $D_+(\mu*\mu')\le0.6458$.

\textup{(4)} In each of these examples there is a constant $D_0<\min(D(\mu)+D(\mu'),1)$ such
that $D_+(\mu*(\mu'\circ S_\lambda^{-1}))\le D_0$ for a dense set of $\lambda$ and
$D_-(\mu*(\mu'\circ S_\lambda^{-1}))\le D_0$ for a residual set of $\lambda$. (For almost every
$\lambda$ the identity is true, by the projection theorem.)
\end{theorem*}

\emph{Proof in brief.} Let $\nu$ be a compactly supported probability measure with
$\nu\ge\sum_kq_k\,\nu\circ h_k^{-1}$ for finitely many maps $h_k(x)=\rho_kx+c_k$, $0<\rho_k<1$,
$q_k>0$. Then $D_+(\nu)\le T$, where $\sum_kq_k^2\rho_k^{-T}=1$; weights of equal maps are added
first. (1), (2): for $\nu=\mu*\mu'$ the two maps of ratio $\frac13$ give
$\nu\ge(1-\varepsilon)(\frac14k_0\nu+\frac12k_1\nu+\frac14k_2\nu)$, where $k_d\nu$ is the image
of $\nu$ under $x\mapsto(x+2d)/3$ and $\varepsilon$ is the weight of the third map; so
$D_+(\nu)\le(\log\frac83+2\log\frac1{1-\varepsilon})/\log3$, which is $<1$ for
$\varepsilon<1-\sqrt{8/9}$. (3): $16\cdot36=24^2$, so a word of the first system with equally
many letters of ratio $\frac1{16}$ and $\frac1{36}$ has the same contraction as every word of the
same length of the second system. Take the first-return words; in their first letters there is
an exact overlap with multiplicities $1,2,1$. With $s=\dim E$, $s'=\dim E'$ and
$\delta=2\cdot16^{-s}-2\cdot36^{-s}$ the equation for $T$ becomes, in the limit of long words,
$\frac32\bigl(1-\sqrt{1-(1-\delta^2)24^{2(T-s-s')}}\bigr)=1$, which gives
$T=s+s'-\log(9(1-\delta^2)/8)/(2\log24)$. (4) follows from
$D_\pm(\mu*S_\lambda\mu')\le D_\pm(\mu*S_{\lambda\lambda'_v/\lambda_w}\mu')$ for all words $w,v$
(here $S_\lambda\mu'=\mu'\circ S_\lambda^{-1}$) and from Baire's theorem.

\emph{What this means.} The correlation dimension sees exponentially small parts of the
measure; an exactly resonant sub-system of zero $\mu\times\mu'$-measure can dominate it. So for
the correlation dimension ``without resonance'' must exclude at least some exact relations
$\prod\lambda_i^{n_i}=\prod(\lambda'_j)^{m_j}$. If all of them are excluded in a quantitative
(Diophantine) way, the identity is true under the open set condition
(\cite[Theorem~1.1]{ShU}, unrefereed preprint). For the pairs of sets in (1)--(3) the slicing
bound $\dim((A\times B)\cap\ell)\le\max\{\dim(A\times B)-1,0\}$ also fails for some line $\ell$
that is not parallel to an axis.

\emph{Novelty.} The examples are elementary. We found no source that records them; we searched
the full texts of the arXiv papers that cite \cite{NPS}, \cite{PS}, \cite{HS}, \cite{Sh} or
\cite{GSSY}, up to December 2026. A related mechanism for a single measure (two maps with a
common fixed point) is in \cite[Theorem~1.7]{Us}.

\emph{What remains open.} Whether the absence of exact relations suffices, without a
Diophantine condition; arbitrary overlaps in the two systems. (The sentence ``It is plausible
that (1.3) holds assuming only \ldots'' in \cite{ShU} refers to the slicing bound, which is their
(1.3); the $L^q$ identity is their (1.2).)
```

Optional addition (from Part II, Theorem E):

```latex
\emph{A related question in the plane.} The survey arXiv:1501.00875, Section~4.1, states as open
whether, for any $q$, $D_q(\Pi_e\mu)=\min(D_q(\mu),1)$ holds for all unit vectors $e$,
$\Pi_e(z)=\langle z,e\rangle$, when $\mu$ is a non-homogeneous planar self-similar measure of
irrational type. The same argument shows that this can fail for every $q>1$: let $R_\gamma$ be
the rotation by $\gamma$, $\gamma/\pi\notin\mathbb Q$, $0<\lambda<\frac13$, $t\neq0$, and let
$\mu$ be the self-similar measure of $\lambda R_\gamma z$, $\lambda R_{-\gamma}z+t$ with weights $\frac12,\frac12$. If
$e\perp(\lambda R_\gamma-1)t$, then $D_q^+(\Pi_e\mu)<D_q(\mu)=\log2/\log(1/\lambda)<1$. For $q=2$:
the six words of length $4$ with two letters of each kind are homotheties of ratio $\lambda^4$,
and four of them have the same image under $\Pi_e$; so
$D_+(\Pi_e\mu)\le\log(128/9)/(4\log(1/\lambda))$.
```

## 7. A shorter example for "every pair" (optional; additional to the constructor's file)

An earlier sweep file of this project (`catalog/recheck/sweep2_G.md`, N188) has, for equal weights, an example that needs no return words and no limit. I checked it and its Hausdorff-measure version in exact arithmetic (`second_example.py`). Let f_i(x)=x/20+i/5, g_j(x)=x/21+11/20+j/5 (i,j=0,1,2), let μ be the normalized Hausdorff measure of the attractor of these six maps (3·20^{−s}+3·21^{−s}=1, s=0.59330…), and μ′ that of the attractor of the nine maps f_i∘g_j (ratio 1/420, s′=log 9/log 420=0.36376…). Both systems are strongly separated; log 20/log 420 and log 21/log 420 are irrational. For ν=μ∗μ′,
 ν ≥ (420^{−s}/9)Σ_{i,j,k,l}h_{ijkl}ν, h_{ijkl}(z)=z/420+f_ig_j(0)+f_kg_l(0),
and h depends only on (i+k,j+l); the multiplicities are products of 1,2,3,2,1, with sum of squares 19². Lemma A gives D_+(ν) ≤ 2s−log(361/81)/log 420=0.93920…<0.95707…=s+s′. The statement "every pair incommensurable, Hausdorff measures" is thus proved in three lines. If the sheet uses it in place of (3), the coordinator should let someone else check it first; it is my addition only in the Hausdorff version.

## 8. Part II: `constructor_A2.md`

**Theorem A.** λ_* is well defined and non-zero (words with equal ratio are incomparable; strong separation), h_{u_1,v_1}=h_{u_2,v_2} at λ_*. (i) four resonant pairs of weight ρ^{s+s′}, multiplicities 1,1,2: exponent recomputed, agrees. (ii) 2^n products give one map h_*^n. (iii), (iv) correct. The restriction s+s′ ≤ 1 is needed only for "the identity fails", as stated.
**Theorem B.** Meetings form a chain; factorization into primitive pairs is unique; regeneration on cylinders gives infinitely many meetings if ψ(q)=1. The stopping set 𝒮 has disjoint cylinders and tilted mass 1 and contains both pairs of (D). The merging inequality is right also when other maps coincide with h_*. A *finite* subfamily is chosen before Lemma A is used. Correct. Independent test (`pinning_check.py`): ratios {1/4,1/8} and {1/4,1/16}, λ_*=56/15: the bounds of Lemma A computed from the exact list of maps are 0.7338<0.7528 (natural weights) and 0.7071<0.7161 (weights ½), and the observed slopes at λ_* are 0.71 against 0.75 at a generic λ; for four choices of weights, among them (0.02,0.98)/(0.98,0.02), the missing tilted mass drops below the gain G.
**Proposition C, Lemma 3.** Correct. (Shorter proof of the first part: if no letter i_0 and no letter j_0 exists, a sum of exact relations has at least two letters on each side; permute the letters.)
**Corollary D.** The synchronized process visits every meeting; S is a group; from every reachable difference a meeting has positive probability within a bounded number of steps. Correct for all q and all weights with one λ_*. **Corollary D′.** Correct (every positive P is a vector of tilted weights; mean zero and bounded integer steps give recurrence).
**Proposition 4.1.** Correct. *Fix:* for λ<0 the inequality in (M) is needed for the pair (μ,S_{−1}μ′) as well; the hypothesis should say so. **Lemma 4.2 and consequence.** Correct (last common ancestor; w_m²≍P_uP′_ve^{−Sk}; Chebyshev). The remarks on Liouville ratios are marked as heuristic; they must not be used on the sheet.
**(M)** is open; nothing in the file proves or refutes it.
**Theorem E, E′.** Separation for λ<1/3; words with S=0 have no rotation, so Π_e(f_wμ)=h_w(Π_eμ); h_{12}=h_{21} for e⊥(λR_γ−1)t; tilted weight ½ per letter for every q; Ψ_q(1)=1+¼(2^q−2)>1. For q=2, z²=2√2−2 and the bound 0.4321 for λ=¼ are right. `planar_theoremE.py`: exact certificate at word length 4 (18/16>1); the true number of coincidences in direction e_0 is even larger than the one used (for length 2k ≤ 12 the number of different images is the k-th Catalan number), so the bound is not sharp. E′: both words w_1, w_2 lie in 𝒮 because S has constant sign on their proper prefixes. Correct.
**What Theorem E answers.** It is a negative answer to the question quoted in §4, item 2, for every q>1, with the definition of "irrational type" of that survey. No answer was found in the works citing the survey. *Wording fix:* "Theorem E shows that such relations must be excluded" → "at least some such relations" (same reason as F1).
**Novelty of Part II.** New as far as we can tell; Corollary D is expected by experts (exact overlaps in the commensurable case are folklore for sets). The conjecture "the identity holds if and only if (D) fails" may be mentioned only as a conjecture; "only if" is proved for s_0+s_0′ ≤ 1.

## 9. Files

`code_audit_A/`: `constants_exact.py` (Theorems 1–3′, rational interval arithmetic), `collisions_theorem3.py` (finite exact certificates for Theorems 3, 3′), `second_example.py` (§7), `energy_theorem1.py` (falsification test), `planar_theoremE.py`, `pinning_check.py` (Part II); outputs in `output.txt`.
