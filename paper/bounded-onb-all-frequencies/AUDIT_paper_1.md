Curated by Paata Ivanisvili

# Paper audit 1: `paper/bounded-onb-all-frequencies`

- Paper: "Bounded orthonormal bases for exponential sums with arbitrary frequencies", 16 pages.
- Audited file: `main.tex`, md5 bac6b093a9312d2828c2e441cb6aaf4f at the start (01:06 PT) and at the end (see the last line).
- 22 December 2026, Pacific time. First version of this report 01:34, final version 02:08.
- Files: `code_audit1/fixes.diff` (all corrections), `code_audit1/optional_1.diff` and `code_audit1/optional_2.diff` (stronger statements with complete proofs; they need a second check, Section 7).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1 (credit and literature), MINOR 7.

Every numbered statement is correct as printed, and every proof is complete and correct. I found no missing hypothesis and no wrong constant or quantifier. The question of the source is quoted exactly and answered in the form in which it is asked. The one major point is that the literature on uniformly bounded orthonormal bases of function spaces (Rudin's problem, Bourgain, Shiffman, Marzo and Ortega-Cerdà, and three preprints of the last months) is not mentioned, although Theorem 3 is a general theorem about such bases.

## 2. Statement by statement

All steps were derived again by hand. The second column gives the state before this audit according to STATUS.md.

| Statement | Before | Result |
|---|---|---|
| Theorem 1 (Section 6) | twice | correct, complete |
| Theorem 2 (Sections 3, 4) | twice | correct, complete |
| Theorem 3(a) | twice | correct, complete |
| Theorem 3(b) with the exponent 1/2, Proposition 2.6 | once | **complete and correct** |
| Form (1.6) of Theorem 3 | – | correct; holds for every $B>0$ |
| Theorem 4(a) | twice | correct, complete |
| Theorem 4(b) with the exponent 1/2 | once | **complete and correct** |
| Corollary 5 | twice | correct, complete |
| Lemmas 2.1, 2.2 | twice | correct: $2\sqrt2A+(\sqrt2+1)2A<8A$ |
| Lemmas 2.3, 2.4, 2.5 | once | **complete and correct** |
| Remark 2.7 | short version new | **complete and correct** |
| Remark 2.8 | new | **complete and correct** |
| Propositions 3.1, 3.2 | twice | correct, complete |
| Remark 4.1 | proof new | **complete and correct** |
| Remark 4.2 | once | **complete and correct** |
| Lemmas 5.1, 5.2 | combination new | **complete and correct** |

What was checked in the items that had only one check:

- *Lemma 2.3.* (a) comparison of tails for an even log-concave factor. (b) $-\log(1-p)\le\frac{28}{27}p$ for $p\le\frac1{28}$; $\int e^{-3|v|^2/2}d\gamma=2^{-n}$; $\frac38+\frac1{20}-\log2<-\frac14$; $1-\frac12\log2>\frac12$. (c) $\theta'$ is Lipschitz, $\theta=\theta'=0$ outside, so both integrations by parts are legitimate and $\partial^2\rho=0$ almost everywhere outside $\Omega$; $\psi''\theta=6(1-r^4)$; the factor in (2.6) is at most $1+\frac29\cdot\frac16=1+\frac1{27}$.
- *Lemma 2.4.* $2e^{-5}<0.0135$ and $\frac12-(3\cdot0.0135)^{1/2}>\frac14$. The passage from $\mathbb R$ to $\mathbb C$ (factors $\kappa$, $\kappa^2$) is correct.
- *Lemma 2.5.* $\#Y_0\le2Bk/\tau$; $48p/k_j<1/32$; $pm/(32k)\ge p/96$; $-\frac1{96}+3072/C_0=-\frac1{192}$. The union over $y$ costs only $\#Y_0$, because $\Phi_m^{1/p}$ dominates the maximum.
- *Proposition 2.6.* $N2^{-i}\le k_i<N2^{-i}+1$; $2^\sigma\le N$; $q^\sigma\le(k_\sigma/N)^\alpha$ with $\alpha=1/(192\log2)$; both cases $N\le2B$ and $N>2B$.
- *Theorem 4(b).* $|a_\psi|\le1$ from the third inequality of Lemma 5.2 with $n=N$, Bessel constant $T/N\ge1$ from the first one, $\log(T/N)=\log^+(\operatorname{diam}\Xi/N)$.
- *Remark 4.1.* $x-2=\frac32(\cos\vartheta-1)$, $|x-2|\le\frac34\vartheta^2$, $F_n\ge4n^2/\pi^2$ for $\vartheta<1/n$, $F_n\le(\pi/\vartheta)^2$. With $\varepsilon=1$ the two points are separated as soon as $K>20$.
- *Remark 4.2.* Existence of $h$, the zeros of $F$, Taylor and Bernstein ($m^m/(2e)^mm!\le2^{-m}$), disjointness of the intervals $|t-2^j|\le m_j/(4e)$, $m_j^2/4^j\ge c/K^2$, mean over $\{|z|<2\}$.
- *Lemma 5.1.* $\phi_\eta$ is bounded because $|1-i\eta z|\ge(1+\eta^2|z|^2)^{1/2}$ in the closed half-plane. The Poisson bound costs $Cnt\le CTt$, and no factor that depends on $n$ remains. *Lemma 5.2.* $(k+1)4^{-k}\le1$, at most $4$ discs over a point, $2C_3T\rho=1$, the range of $x$ in the discs lies in $[-\frac14,\frac54]$.

Points that STATUS.md recommends for a first check: Proposition 3.1, Steps 4–6 (the key estimate $Q(r)\le a$, the density bound, $\int\eta\le N$) are correct, and so is the example after the proposition ($\int\eta\,dt=N$ holds there exactly). The bound for $\sum_j|m_j|^2$ uses only that the sets $A_j$ are disjoint and have equal length. In Section 6 absorption is applied to the whole space, as it must be.

## 3. MAJOR issue

**M1. The literature on uniformly bounded orthonormal bases of function spaces is missing.** Section 1.4 discusses the problem of Olevskii, but not the question that is closest to Theorem 3 in form and purpose: which finite-dimensional spaces of functions have orthonormal bases that are bounded independently of the dimension? For homogeneous polynomials on complex spheres this is Rudin's problem: J. Bourgain (1985, two variables; 2016, three variables), and for all dimensions two preprints of October 2026 (arXiv:2610.14160, 2610.29946). For sections of powers of positive line bundles B. Shiffman (Contemp. Math. 644, 2015) has a positive fraction of the dimension and a conjecture; J. Marzo and J. Ortega-Cerdà (Bull. Lond. Math. Soc. 47, 2015) have the fraction $1-\varepsilon$, also for polynomials on real spheres; for the latter F. Dai and J. Ran (arXiv:2612.12442, 8 December 2026) have full bases. Also Ovsepian and Pełczyński are cited only for the Haar matrices, not for their characterization of the infinite-dimensional subspaces of $L^2(\mu)$ with a uniformly bounded orthonormal basis. None of these papers contains Theorem 3 or a general theorem of its type, so the claim of novelty stands.

*Fix:* one new paragraph in Section 1.4, after the sentence that ends with "is of the order $(\log(N+1)/N)^{1/2}$; see \cite{KS2}.", and the entries Bo1, Bo2, DR, GFR, MOC, Sh, WZZ in the bibliography. In the same place one sentence and one entry (MOv) for a question that was asked publicly in 2014 and has no answer there: MathOverflow question 156854, orthonormal bases with small $\ell_\infty$ norms for a subspace of $\mathbb R^n$. Theorem 3(b) answers it (Section 7, optional 2).

## 4. MINOR issues

1. **The older paper is described too generously.** Old: "for well separated frequencies, and for polynomial clusters that are far from each other or of which all but one have bounded size." New: "for well separated frequencies, for polynomial clusters that are far from each other, and for two polynomial clusters one of which has bounded size." (Theorems C and H there; nothing is proved for three or more clusters at small distance.)
2. **Atomization needs a credit.** The replacement of a Riesz measure by point masses in the centres of mass (Proposition 3.2) is a standard method. New sentence before "The $\bar\partial$-method for the construction …": "The replacement of a Riesz measure by point masses in Section 3 is a standard method for the approximation of subharmonic functions by logarithms of moduli of entire functions; see [Yu] and [LM]." (Yulmukhametov, Anal. Math. 11 (1985); Lyubarskii and Malinnikova, J. Anal. Math. 83 (2001).)
3. **There is only one arXiv version of the source.** Old: "In the first arXiv version (arXiv:0912.3010v1, p. 2) the wording is". New: "In the arXiv version (arXiv:0912.3010v1, p. 2) the wording is".
4. **Numbering in Ball–Prodromou.** "Theorem 3" is the number in the authors' preprint; in the journal the numbers are different (arXiv:2608.12280 quotes Theorem 4 of the preprint as Theorem 1.4). Old: "(a) follows from \cite[Theorem~3]{BP} with the constant $1$:". New: "(a) follows from a theorem of Ball and Prodromou \cite{BP} with the constant $1$:".
5. **Scope of the convention on constants.** It is stated for Section 2 only, but used everywhere. Old: "The letters $c$, $C$ and $C_0,C_1,\dots$ denote …". New: "Here and in all later sections the letters $c$, $C$ and $C_0,C_1,\dots$ denote …".
6. **(S3)** is Jensen's formula and should be called so; this makes the reference to the book easier to use.
7. **Two meanings of $m_j$ in Section 4.** In Section 4.2 the $m_j$ are the multipliers, in Remark 4.2 they are multiplicities. In the remark they are now $n_j$ (five places).

The exact old and new texts are the hunks of `fixes.diff`; every old text occurs exactly once in `main.tex`. The diff applies with `patch -p1` in the paper folder; the result compiles in three runs without warnings, undefined references or overfull lines (17 pages). No number of a theorem, lemma or equation changes, only numbers in the bibliography.

*Cosmetic, no change proposed:* $\Theta$ (Sections 2.2, 3.2), $\Psi$ (Sections 3, 5) and $T$ (Sections 2.2, 5) have two meanings each, in different sections.

## 5. Consistency with `paper/bounded-onb-exponentials` (version 3.1)

- Its references to this paper are Theorems 1, 3, 4 and Corollary 5; all statements are quoted correctly, and the fixes do not change the numbers.
- Its comment (d) (state of the question) and Section 1.5 here agree: positive answer for a general inner product, open for a weight, positive for $\mathbf 1_{3I}$ in the cases of Theorem 4.
- Both quote the source in the same way. The title in the bibliography is right.
- The only mismatch is MINOR 1.

## 6. Literature: what was opened and searched

- *Source:* the published version (Math. Res. Lett. 17 (2010), p. 530) and arXiv v1 (p. 2): both quotations are exact, including $C_\epsilon N^{1-\epsilon}|I|^{-1}$. Of the 41 papers that cite the source, none treats bounded bases by title; five of them were searched for the words "orthonormal bas…", without result.
- *Olevskii's problem:* arXiv:2608.12280; Kashin (2022); Kashin–Szarek (both papers); Pisier, Remark 3.7; Ball–Prodromou (authors' version). All statements in Section 1.4 about them are correct. The order $(\log(N+1)/N)^{1/2}$ for $N$ unit vectors is in Kashin–Szarek, with a net as extremal example.
- *Clusters:* arXiv:2608.06385, Theorem 5.2 and Claim 5.4: correct; the sum of the diameters there is $\widetilde O(k^{2.75})$.
- *Bounded bases:* arXiv:1404.1508, 1405.5417, 1506.05694, 2610.14160, 2610.29946, 2611.41316, 2612.12442, 2611.10402. arXiv:2611.41316, Lemmas 7.1 and 7.2, has the same two steps "average, then Haar matrices", with a random basis and a logarithm in the first step. No general theorem of the type of Theorem 3 was found, also not in the lists of papers that cite these.
- *Bibliography:* data confirmed in the public databases for all journal articles that are listed there; Gardner, Section 9, and Nazarov, Section 1.1, contain what is used.
- *Searches:* 18 queries in the arXiv listing (until 21 December 2026), 7 web searches, 5 citation lists.

*House style:* author line, pdfauthor, Acknowledgments subsection and its sentence are exactly as required; no other names, no e-mail addresses, no internal jargon; abstract and introduction claim nothing beyond the theorems; "as far as we know" stands with the claim of novelty; existence without construction is said in the abstract and in Section 1.5.

## 7. Optional additions (separate diffs, need a second check)

Both diffs are made against `main.tex` with `fixes.diff` applied. They are independent of each other; all four combinations were compiled without warnings (18, 18 and 20 pages). The numbers of Theorems 1–4 and Corollary 5 do not change.

**`optional_1.diff`: a stronger Theorem 4 for the unperturbed space $L^2(3I)$.**

- (a) $C(k+\log K)^{1/2}$ in place of $C(Kk)^{1/2}$. Proof: the same functionals with a common net for all merged groups, combined with all phases $\omega\in\{1,i,-1,-i\}^{k''}$. The Bessel constant is $C4^kK$, and Theorem 3(b) turns it into $k+\log K$. For $k=1$ this contains the bound in (b).
- (b) $C(1+\log^+\min\{\operatorname{diam}\Xi/N,N\})^{1/2}$. So **every** set of $N$ frequencies has a basis, orthonormal in $L^2(3I)$, with the bound $C(1+\log N)^{1/2}$ on $I$. This answers partly the question in Section 1.5, where the bound grows with $\operatorname{diam}\Xi/N$. Proof: a Nikolskii inequality up to the end points, $\sup_{3I}|f|\le Cn\|f\|_{L^2(3I)}$, from the trace of the derivative on $e^{\sigma y}H(\Lambda)$ in $L^2(-\infty,0)$ (Lemma 7.1); cross terms of two sets with a gap $g$ are at most $CN^2(g^{-1}+e^{-g/N^3})$ (Lemma 7.2); cut at all gaps of length at least $CN^6$, use the known bound for each part, and orthonormalize symmetrically. Numerical checks (evidence only; `check_endpoint.py`, `check_crossterms.py`): the trace identity holds to 15 digits, the kernel at the end point is at most $n^2/3$ on $[-1,2]$, and the norm of the cross terms is between $0.01$ and $0.5$ times $n^2/g$.
- If it is used, comment (d) of the older paper can be sharpened; it stays correct as it is.

**`optional_2.diff`: consequences of Theorem 3 (Section 2).**

- Remark 2.7: the bound in (b) is best possible for all $B\ge1$ and all $N\ge1+\log B$ (orthogonal sums of nets), not only for $N\approx\log B$.
- New remark on subspaces $W\subset\mathbb F^n$ with $\gamma=\max_k|P_We_k|^2$: an orthonormal basis with $|w_j(k)|^2\le C\gamma(1+\log(1/\gamma))/N$. The question 156854 asks for $\sum_j\max_k|w_j(k)|^2\le\gamma(\log N)^{C}$; the answer is no in general, with a proof.
- New Section 2.6: if $\sum_{y\in Y}|f(y)|^2\le A_1N\|f\|^2$ and $\sup|f|\le A_2\max_Y|f|$ on an $N$-dimensional space $V$, then $V$ has an orthonormal basis bounded by $CA_1^{1/2}A_2$. Consequence, with a complete proof: for a line bundle $L$ over a compact complex manifold with $\dim H^0(M,L^k)\ge c_Lk^m$ (in particular for positive $L$) the spaces $H^0(M,L^k)$ have orthonormal bases bounded uniformly in $k$. **This is the conjecture of Shiffman** (arXiv:1404.1508, Section 1); I found no earlier proof. Before it is claimed, a separate literature check is advisable. It may deserve a paper of its own.

**A lead, not proved.** For the weighted question of Section 1.5: for $w=\mathbf 1_{[a,b]}$ the reproducing kernel $K$ of $H(\Xi)$ satisfies $(\partial_x+\partial_y)K(x,y)=K(x,b)\overline{K(y,b)}-K(x,a)\overline{K(y,a)}$, and $\int_{I_1}(|K(x,a)|^2+|K(x,b)|^2)dx$ is the derivative of the bounded monotone function $\int_{I_1}K(x,x)dx$ of the end points. So one can choose $a$, $b$ near the end points of $3I$ such that this integral is at most $CN$, and then the component of $K$ that belongs to two different groups $i$, $j$ at a distance $D_{ij}$, large compared with their diameters, has a Hilbert–Schmidt norm on $I_1\times I_1$ of at most about $\alpha_i\alpha_j/D_{ij}$ with $\sum_i\alpha_i^2\le CN$. This suggests that different groups interact on $I$ only weakly, through functions that are concentrated near the end points, and that a loss that grows with $N$ may be avoidable.

## 8. End

md5 of `main.tex` at the end: bac6b093a9312d2828c2e441cb6aaf4f (unchanged). md5 of the diffs: `fixes.diff` 43218f0b2a3f2f76df27b056f1eed6de, `optional_1.diff` 48906ee1216c91c624636e692f9da24b, `optional_2.diff` 0114d38c6d11c3380996f06b926ca074.
