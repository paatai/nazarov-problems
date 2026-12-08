# AUDIT_paper_2 — paper/sat-composition/main.tex ("Strongly asymptotically Toeplitz composition operators")

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Audited files: `main.tex` (md5 65669d12a39c74b719f36a23dee34baa),
`main.pdf` (md5 475212468dabf716fd115f04d8a0c28e), `STATUS.md`. Third-party material was downloaded to /tmp only.

**Status: PASS WITH FIXES.** No mathematical error and no gap. Every proof was re-derived independently, and the scope matches the
verified list. The nine items beyond the verified list are each fully proved or labelled (numerical or "can also be proved by the
method of"). R1–R4 and the S4 rotation exclusion are applied, and the hygiene checks pass. Five required fixes remain, all wording:
four citation or credit fixes and one unproved side claim in §9.

## 1. Required fixes

In the table, `\|` is markdown escaping for `|`. The exact LaTeX of every replacement is repeated verbatim in §2.

### Mathematical
None.

### Scope
None.

### Citation
| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | §1.1, line 58: `\cite[\S1; p.~2 of the authors' preprint dated December~1, 2005]{NS}` | In that preprint the quoted outline paragraph is in the unnumbered Introduction (p. 2). Its §1 is "Uniform Asymptotic Toeplitzness", which starts after the quoted passage. | `\cite[Introduction; p.~2 of the authors' preprint dated December~1, 2005]{NS}` |
| C2 | §1.2, line 72: `\cite[p.~15]{NS}` | The published article has pages 193–210, so "p. 15" refers to the preprint. This is said at line 405 ("of the preprint") but not here. | `\cite[p.~15 of the preprint]{NS}` |
| C3 | Remark 7.2 (line 369), §1.2 (line 74), bibliography | Published special cases of Remark 7.2 are not credited. M. Salehi Sarvestani (2020), Propositions 3.1 and 3.2, read in full: for $W=C_{\psi,\varphi}=T_\psi C_\varphi$ with $\psi\in H^\infty$, $W$ is SAT with symbol 0 if $\|\varphi\|<1$ a.e.; and for $\varphi(0)=0$, $\varphi\ne z$, $\psi\ne0$, SAT implies $\|\varphi\|<1$ a.e. | (a) In Remark 7.2, before `We do not know whether this remark is contained in \cite{LMMN}.` insert the sentence S-C3a of §2. (b) Line 74: replace `and weighted composition operators on Banach spaces of holomorphic functions \cite{LMMN}.` by `and weighted composition operators on $H^2$ \cite{Sa} and on Banach spaces of holomorphic functions \cite{LMMN}.` (c) Add the bibitem S-C3c of §2 between [Ru] and [Sh1]. |
| C4 | Sentence before Lemma 8.5, line 408 | It does not say that Lemma 8.5 *is* the known inequality (`STATUS.md` lists it as KNOWN). NS quote exactly this inequality, $\sum_{k\le n}\|\widehat{\varphi^n}(k)\|^2\le\sum_{k\le n}\|\widehat{\psi^n}(k)\|^2$ for $\varphi^n=\psi^n\circ\omega$, as "a corollary of Littlewood's Subordination Theorem [Littlewood, *Lectures on the Theory of Functions*, Theorem 215, p. 168]" (preprint p. 13). | Replace the sentence by S-C4 of §2. |

### Presentation
| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §9, line 497: `can decay arbitrarily slowly.` | Unproved assertion. It is true, by an easy example. | Replace `can decay arbitrarily slowly.` by S-P1 of §2. |

## 2. Replacement texts (verbatim LaTeX)

S-C3a (Remark 7.2, inserted before the last sentence):
```latex
For $|\varphi|<1$ a.e.\ on $\T$, where $W$ is SAT, and for $\varphi(0)=0$, where $W$ is SAT if and only if $|\varphi|<1$ a.e.\ on $\T$, this is due to Salehi Sarvestani \cite[Propositions~3.1 and~3.2]{Sa}.
```

S-C3c (bibliography, between [Ru] and [Sh1]; the DOI resolves through doi.org to the journal's article page; it is registered
with a non-Crossref agency):
```latex
\bibitem[Sa]{Sa}
M. Salehi Sarvestani, \emph{Toeplitzness of weighted composition operators}, Math. Anal. Contemp. Appl. \textbf{2} (2020), no.~1, 1--8. \doi{10.30495/MACA.2020.679850}
```

S-C4 (replaces the sentence before Lemma 8.5):
```latex
For inner functions we use the following partial-sum form of Littlewood's subordination theorem. It is classical: Nazarov and Shapiro quote it as a corollary of Littlewood's subordination theorem (from Littlewood's \emph{Lectures on the Theory of Functions}, Theorem~215) and derive \eqref{eq:NS17} below from it \cite[proof of Theorem~3.3]{NS}. We include the short proof.
```

S-P1 (replaces `can decay arbitrarily slowly.` in §9):
```latex
can decay arbitrarily slowly: if $\varphi=zG$ with $G$ outer, $|G|=e^{-h}$ on $\T$ and $0<h\le1$ a.e., then $m(E)=0$, so the limit is $0$ by Corollary~\ref{cor:origin}, while $T_n1=G^n$ and $\|T_n1\|^2=\int_\T e^{-2nh}\dd m\ge e^{-2}m\{h<1/n\}$, which tends to $0$ as slowly as we like for a suitable $h$.
```
Build check: all of C1–C4 and P1 were applied to a /tmp copy of `main.tex` (each target string occurs exactly once). Three
pdflatex passes gave 13 pages, no warnings and no undefined citations or references.

Check of S-P1: $\varphi(0)=0$, $|\varphi|<1$ a.e. on $\T$, so $\varphi$ is not a rotation and Corollary 8.2 gives the limit
$\int_E|f\circ\varphi|^2\,dm=0$. Also $S^{*n}C_\varphi S^n1=S^{*n}(z^nG^n)=G^n$, so $\|T_n1\|^2=\int e^{-2nh}\,dm$. The
distribution function $t\mapsto m\{h<t\}$ can be any nondecreasing function with limit $0$ at $0$.

## 3. Optional suggestions (not required)
- O1 (Lemma 3.1): the second formula is the one NS use in the proof of their Theorem 3.3 (their (16): "the norms of the vectors
  $S^{*n}C_\varphi S^n1=S^{*n}\varphi^n$ are bounded away from zero"). The sentence `The second formula is used in \cite[(16)]{NS}.`
  could be added after the lemma.
- O2 (proof of Corollary 8.3): "By (8.1), β = |φ′| on V, so V ⊂ E" reads as if V ⊂ E followed from (8.1). In fact it holds because
  |φ| = 1 on V and φ is continuous on 𝔻 ∪ V. Suggested wording: `Since $|\varphi|=1$ on $V$, $V\subset E$, and $\beta=|\varphi'|$ on $V$ by \eqref{eq:analyticbeta}.`
- O3 (Remark 8.4(c)): the last sentence ("Excising small arcs ..., one is in the situation of that proof") is a sketch. The remark
  only offers an alternative proof of a statement already proved, so this is acceptable. Saying "(sketch)" would make it explicit.
- O4 (`STATUS.md`, not the paper): the same "§1" mislabel as in C1 appears in its first bullet ("outline paragraph of §1") and in
  the §1.1 row of the results table ("[NS, §1, p. 2 of the preprint]"). The page reference for (17) is fine.

## 4. Details

### 4.1 Referee pass (paper alone, plus the companion paper)
Every argument was re-derived independently. Summary of the checks:
- **Lemma 3.1.** $S^{*n}h=P_+(\bar\zeta^nh)$ for $h\in H^2$, so $S^{*n}C_\varphi S^nf=S^{*n}(\varphi^n\,f\circ\varphi)=P_+(\psi^n g)$
  with $g=f\circ\varphi$. Then $\|P_+\psi^n\|^2=\sum_{k\ge n}|\widehat{\varphi^n}(k)|^2$. Correct.
- **Lemma 3.2** (dual norms of $P_\pm$): correct.
- **Lemma 3.3.** SAT implies the Cesàro means converge strongly to the same limit, and by [NS, Theorem 2.2] they converge weakly
  to 0 for φ ≠ id. Correct. NS Theorem 2.2 says exactly "Every composition operator on H² is MWAT. Except for the identity, each has
  asymptotic symbol ≡ 0".
- **Lemma 4.1** (sawtooth geometry): components of the complementary set have length ≥ 2h, and the Carleson constant
  $(1+\sqrt2)\ell$ for arc length on ∂Ω ∩ 𝔻 is correct.
- **Lemma 4.2** (Cauchy–Carleson). Three steps:
  1. Truncation at radius s. Only finitely many gaps of T∖K are longer than 2(1−s), so the truncated boundary is a finite
     piecewise-affine cycle.
  2. The cycle has index 0 at every point outside the closed truncated region. This follows from the radial homotopy
     λ ↦ (1−λ)(1−h)+λu_s inside the region; pinched regions and V = T are included.
  3. s → 1 by dominated convergence.

  The constant depends only on the Carleson constant, so the estimate is uniform in n. Correct.
- **Forward part** (Lemma 5.1, Proposition 5.2): on a box over a small arc at a point of O_>, |φ(z)| < |z| (the estimate
  |z − ζ₁| ≤ 3ρ/4 < ρ checks). Cauchy moves the negative frequencies of $1_K\psi^ng$ onto curves where $|\psi|^n\to0$, and the
  Carleson bound plus dominated convergence give $\|P_-(1_K\psi^ng)\|\to0$ for $g\in L^2$ (polynomials first, then density with
  the n-uniform bound). Correct.
- **Backward part** (Lemma 6.1, Proposition 6.2):
  - The sets ω_j are Borel (via a countable dense set). Egorov plus inner regularity give compacta K with J < 1 − η on a sawtooth
    region with h = 1/(4j).
  - On that region G = z/φ is holomorphic, satisfies |G| ≤ 1 and has radial limit ψ̄ on K ⊂ E.
  - Lemma 4.2 then gives $\|P_+(1_K\psi^ng)\|\to0$. Correct.
- **Null set.** $\{\beta=1\}\cap E$ is null for non-rotations by [WAT, Lemma 4.1]; the hypotheses match. Correct.
- **Theorem A.** A compact subset of $E\cap O_>$ of nearly full measure is covered by finitely many boxes (Lebesgue number).
  $E\setminus O_>=E_<\cup(E\cap Z)$ with ε = min{δ/2, m(E_η)/2}, and the off-E term tends to 0 by dominated convergence.
  Correct.
- **Theorem B.** All equivalences (a)–(e) are correct, including (e): if φ′ has a radial limit c at ζ ∈ E, then
  $1-|\varphi(r\zeta)|\le|\varphi(\zeta)-\varphi(r\zeta)|=(1-r)(|c|+o(1))$, so β(ζ) ≤ |c|. Conversely, Julia–Carathéodory and
  Lemma 2.2(b) give the nontangential limit $\beta\bar\zeta\varphi$ of φ′. The rotation case (a)–(e) all fail is correct, as is the
  value $m(E\cap O_>)>0$.
- **Remark 7.1** (BEYOND item 1): fully proved. $\bar\psi^n$ has modulus ≤ 1 and modulus 1 on E. Conjugating the strong limit by
  the bounded $C_\varphi$, $C_\varphi^*$ preserves strong convergence. Correct.
- **Remark 7.2** (BEYOND item 2): fully proved. Theorem A with $g=u\,(f\circ\varphi)\in L^2$ gives $v_n\to v$, then $v=\psi v$,
  $|v|=1_{E\cap O_>}|u|$ and $u\ne0$ a.e., so ψ = 1 on a set of positive measure, and [Du, Theorem 2.2] applied to φ(z) − z gives
  φ = id. The rotation case is also correct. Credit: see C3.
- **(8.1), Corollary 8.2, Corollary 8.3** (BEYOND item 8, the reflection):
  - D ∩ 𝔻̄ is convex, so a continuous logarithm L exists, and Re L = 0 on D ∩ T.
  - After a Möbius map, [Ru, Theorem 11.14] applies to iL. Its disc condition holds because the image of D ∩ 𝔻 is (image of D) ∩
    upper half plane.
  - V ⊂ E. The set V ∩ {|φ′| > 1} is open, so it is null if and only if it is empty.

  Correct.
- **Remark 8.4.**
  - (a) Correct.
  - (b) Correct. Since T∖V = (T∖J) ∪ {endpoints}, the hypotheses transfer. The literal converse of [NS, Theorem 3.4] is false by φ₂
    (BEYOND item 3, rigorous; see Example 8.11).
  - (c) BEYOND item 4. q = zφ′/φ is holomorphic near V, and q = β = |φ′| on V by Lemma 2.2(b). q ≡ 1 forces φ = cz with |c| = 1.
    The rest is a sketch of an alternative proof (O3); it is consistent with NS pp. 17–18, where ‖φ′‖_∞ < 1 is used only on J₁.
- **Lemma 8.5** (BEYOND item 7): the three-line proof is complete. $(F-F_N)\circ\omega=\omega^{N+1}(R\circ\omega)$, and then
  Littlewood. Credit: see C4.
- **Corollary 8.6.** Correct.
  - (b): $|\varphi'|=(1-|b|^2)/|1-\bar b\zeta|^2>1\iff\cos t>|b|=|a|$.
  - (c): via (8.7), or via Proposition 8.8.
- **Proposition 8.8.** $J_\varphi=Q(\omega)J_\omega$ with Q continuous on 𝔻̄, Q = |τ′| on T and $Q\ge q_0=(1-|a|)/(2(1+|a|))$.
  Löwner's lemma is proved through Fourier coefficients. Correct.
- **Example 8.9** (BEYOND item 5). Correct.
  - (a): β = c/(1 − cos t) on T∖{1}, and $e^{-c}>1-c$.
  - (b): $|(b_r^2)'|=2(1-r^2)/|1-r\zeta|^2$ and $r^2-(3r^2-1)/(2r)=(1-r)^2(2r+1)/(2r)>0$; the value is 1 for r < 1/3.
- **Corollary 8.10 and its illustration** (BEYOND item 9). E∖E_fin ⊂ O_> by Lemma 2.2(c). For B of [WAT, Example 7.5] (β ≡ ∞),
  O_> = T and Theorem A give ‖T_nf‖ → ‖f∘B‖. T_n → 0 weakly is the main theorem of [WAT], since B is not a rotation. Correct.
- **Example 8.11** (BEYOND item 6, the closed form):
  - $\xi\zeta/(\xi-\zeta)^2=-1/|\xi-\zeta|^2$ and the substitution θ = τ − x are correct. The decomposition and the antiderivative
    were checked by hand and symbolically.
  - $g(\pi-x)=g(x)$, $g(0+)=\pi$, $g(\pi/2)=4-\pi$.
  - For g < π, the identity $g-\pi=2\sin x\,k(x)$ and the bound $\sin x\,k\le4\sin^2(x/2)[(\sin x+\cos x)-\tfrac\pi2(1+\cos x)]<0$
    were re-derived.
  - (i) is correct.
  - (ii) is correct: positivity of g comes from the integral, and min g = 4 − π is labelled numerical.
  - (iii) is correct: χ′ is absolutely continuous and χ″ has bounded variation, so the coefficients are O(k⁻³), H and H′ are
    continuous on 𝔻̄, and ‖φ_w′‖_∞ ≥ w/2. The values w* ≈ 1.418 and 7.32 are labelled numerical.
- **Appendix A.** The aliasing bound $e^{-30}$ and the Laguerre generating function ([DLMF, §18.12]) are correct. The predicted
  values for automorphisms (|a| = 0.2, 0.5, 0.8), for S_c (c = 0.7, 1.5) and for zeros ±0.5 (value 1) were re-derived analytically.

### 4.2 Companion paper
`paper/wat-conjecture/main.tex` was compiled in /tmp to read its label numbers. Its Lemma 2.2, Lemma 4.1, (2.1), §2.2, Remark 5.6,
Example 7.2(b), Example 7.5 and Lemma 5.1 exist under these numbers and say what is attributed to them. Its main theorem (T_n → 0
weakly for every non-rotation) is used only in the illustration after Corollary 8.10. As §1.2 says, "We use two lemmas from [WAT],
but not its main theorem" for the proofs.

### 4.3 Numerics (evidence only; `code_audit2/`, single-threaded, 24 KB)
`spot_checks.py` (outputs in /tmp only):
- **Closed form (8.12).** It matches mpmath quadrature at 11 points to $6\cdot10^{-31}$. The decomposition and the antiderivative
  were verified symbolically at 200 random points (errors $10^{-14}$, $2\cdot10^{-13}$).
- **Extrema of g.** On a grid of 2·10⁵ points, max g = 3.14154 < π and min g = 0.8584073464 = 4 − π, at π/2.
- **β on V.** The Herglotz integral for β agrees with $(w/2\pi)g$ to 12 digits.
- **Threshold w\*.** $w^*=1.4178$ (bisection, exact Fourier coefficients of χ, 2·10⁵ terms), with the maximum of $|\varphi_w'|$
  attained at t = 1.28, off E₀. The maximum over E₀ is below w/2, consistent with (iii).
- **Table 2 predictions.** Reproduced to all printed digits: 0.04569, 0.10652, 0.17620 and 0.5. Also 2π/(4 − π) = 7.3196.
- **Table 1 predictions.** Reproduced to 10⁻⁶: 0.433826, 0.583891 and 1. The Example 8.9(b) closed form agrees with a 2·10⁶-point
  grid for r = 0.2, 0.5 and 0.8.
- **Corollary 8.6(c).** It holds on 300 random finite Blaschke products of degree ≤ 5; the minimum margin is $-4\cdot10^{-6}$, the
  grid error.

`theoremA_check.py` (an independent FFT computation of $S_n=\sum_{k\ge n}|\widehat{\varphi^n}(k)|^2$):
- **Automorphisms.** S_n converges to arccos|a|/π: |a| = 0.5 gives 0.333352 at n = 3200 (prediction 1/3), and |a| = 0.8 gives
  0.204837 (prediction 0.204833).
- **φ₄.** S_n minus the off-E mass is 0.106566 at n = 1024 and 0.106583 at n = 4096, against the prediction 0.106520. S₄₀₉₆ − pred
  is 1.6·10⁻³, and the off-E mass is 1.558·10⁻³, which matches $\sqrt{\pi/(2nw)}/(2\pi)$. This agrees with the R4 wording of
  Appendix A.
- **φ₁.** $S_n<10^{-6}$ at n = 256 and 1024, as stated.

### 4.4 Citations
- **DOIs.** All 11 DOIs resolve on Crossref to the cited works, with matching volume, issue, pages and year (`code_audit2/check_dois.py`).
  There are 18 bibitems, as in `STATUS.md`.
- **[NS] (preprint of 1 Dec 2005, author-hosted; /tmp only).**
  - The outline quote is verbatim on p. 2, in the unnumbered Introduction (C1).
  - Propositions 3.1 and 3.2, Theorem 3.3 ("If φ is an inner function other than the identity map, then C_φ is not strongly
    asymptotically Toeplitz"), (16), (17), Theorem 3.4 (with ‖φ′‖_∞ = sup over U, p. 15), Theorem 2.2, §2 Remark (c), §3 and §4
    (Adjoint Asymptotic Toeplitzness) all match.
  - In the proof of Theorem 3.4 the bound is used only on J₁ (pp. 17–18).
  - The partial-sum inequality is quoted from Littlewood's Lectures, Theorem 215 (p. 13 of the preprint; C4).
- **[Sh2]** (author's offprint with the published pagination): the definition on p. 136 and the quoted sentence on p. 137 are verbatim.
- **[CL]** (arXiv:1308.2214): Theorem 1.3 (a non-identity automorphism gives C_φ and C_φ* not SAT) is as described. **[CN]**: the
  paper states its content only through [CL, Theorem 1.3] and its topic (adjoints). That is appropriate, and I did not check [CN]
  beyond this.
- **[ABR]** (authors' free edition): 1.17 is "Solution of the Dirichlet problem for the ball", and Theorem 6.39 is "If f ∈ L¹(S),
  then P[f] has nontangential limit f(ζ) at almost every ζ". Both match their uses.
- **Book theorem numbers not seen in the source.** [Du, Theorems 2.2 and 9.3], [Fo, Theorem 2.33], [Ru, Theorems 10.35 and 11.14],
  [CM, Theorem 2.44], [Po, Proposition 4.15], [Sh1, Ch. 1 and 4] and [DLMF, §18.12] are consistent with the standard numbering as I
  know it, and with [WAT], where both paper audits corroborated them. [LP], [Pr] and [Lö] are cited only for the named classical
  results.
- **[BH].** The definition (strong convergence) is as reported by NS and [Sh2].

### 4.5 Literature and novelty
- **The 2023 weighted-composition paper (LMMN).**
  - Full text not accessible: there is no arXiv version, the publisher returned 403, the zbMATH contents are unavailable for
    licensing reasons and its web page is behind a challenge, and the institutional portal has no PDF. The co-author's 2023 thesis
    PDF is behind a challenge page; its abstract lists three other articles, so the thesis does not contain this paper.
  - What I could read is its abstract: it gives "a function-theoretic characterization of uniformly asymptotically Toeplitzness
    and mean weakly asymptotically Toeplitzness for weighted composition operators" and "also investigate[s] strong and weak
    asymptotic Toeplitzness". It works on Banach spaces of holomorphic functions, including Hardy–Orlicz-type spaces.
  - Its indexed reference list has 25 items, among them [NS], [BH], [CL], Feintuch 1989, Jung 2018, Contreras–Hernández-Díaz 2001
    and Yao 2017. It includes neither [Sh2], [CN] nor the 2020 paper of C3.
  - The paper's hedge ("we could read only its abstract" in §1.5; "We do not know whether this remark is contained in [LMMN]" in
    Remark 7.2) is accurate and sufficient. A partial SAT result there cannot be excluded.
- **The 2020 weighted-composition paper** (M. Salehi Sarvestani, read in full). It has the weighted analogues of NS Propositions
  3.1–3.2, which are special cases of Remark 7.2 (C3), and an adjoint result for φ(0) = 0. Nothing on φ(0) ≠ 0.
- **The 21 works citing [NS]** (bibliographic index; `code_audit2/citing_ns.py`), checked by title and abstract. None characterizes
  SAT of C_φ on H² for φ(0) ≠ 0. Examples:
  - exact Toeplitzness on weighted Bergman spaces (2026);
  - norm convergence (2020);
  - C_φ*C_φ, which is always SAT (2013);
  - several variables [CL];
  - adjoints [CN];
  - Dirichlet series (2017).

  Jung 2018 (asymptotic T_u-Toeplitzness of weighted composition operators on H²) has no accessible abstract. It is a different
  notion, but it may contain weighted SAT special cases. This is a residual risk for Remark 7.2 only, and no fix is required.
- **Assessment.** Theorems A and B, the limit and the bound in Corollary 8.6, and the "only if" half and the limit in Corollary 8.3
  are "new as far as we can tell" or "as far as we know". These hedged statements are justified.

### 4.6 Hygiene
- The author line is exactly "Curated by Paata Ivanisvili" (`\NoCaseChange`; no affiliation, address or email), and the PDF Author is
  the same. Creator and Producer are empty.
- The acknowledgment is exactly the prescribed acknowledgment sentence. It is the only line of the unnumbered Acknowledgments
  subsection, just before the bibliography.
- A case-insensitive search of `main.tex` and of the PDF text for company, AI-lab, product and email-domain names finds them only in
  that sentence (line 558). My own files contain none.
- **Clean build.** A /tmp copy built with 3 pdflatex passes: exit 0, no warnings, no undefined references, no overfull boxes, 13
  pages. The text of the repository PDF is identical (pdftotext diff) to the fresh build.
- The md5 values in `STATUS.md` match the files.
- The [WAT] reference is "Curated by Paata Ivanisvili, The WAT conjecture for composition operators, preprint, 2026".

### 4.7 The nine items beyond the verified list (`STATUS.md`)
| Item | Verdict |
|---|---|
| 1. Remark 7.1 (strong operator convergence) | fully proved (§4.1) |
| 2. Remark 7.2 (weighted) | fully proved; credit fix C3 |
| 3. φ₂ against the literal converse of NS Theorem 3.4 | fully proved (O(k⁻³) coefficients; ‖φ₂′‖_∞ ≥ 1; SAT by (i)); the w ∈ (w\*, 2] statement is labelled numerical |
| 4. Remark 8.4(c) | correct; the finiteness argument is proved, and the rest is a labelled alternative-proof sketch (O3) |
| 5. Example 8.9 | fully proved |
| 6. Example 8.11, the written evaluation | fully proved (by hand, symbolically and numerically) |
| 7. Lemma 8.5, the three-line proof | fully proved; credit fix C4 |
| 8. Corollary 8.3, the reflection proof | fully proved (§4.1) |
| 9. Corollary 8.10, the illustration | fully proved (from Theorem A and the main theorem of [WAT]) |

### 4.8 Required fixes of the earlier audits, credits, and scope
Comparison with `targets/sat-composition/AUDIT.md`, `audit_hostile.md`, `constructor_A.md` and `blind_reconstruction.md`. This was
done after the independent pass above.
- **R1 and S4 (rotations).** "Not a rotation" is a hypothesis of Corollaries 8.3 and 8.6 and of the §1.3 bullets; Corollary 8.6(b)
  has a ≠ 0, and Remark 8.4(a) gives φ(z) = −z. Applied.
- **R2.** No statement calls Corollary 8.3 "the converse". Remark 8.4(b) states the sharpening precisely and shows that the literal
  converse is false. The paper's counterexample (φ₂) is rigorous; it replaces the audit's identity example (which does not fit the
  hypotheses with J ≠ T) and the numerical φ_w examples. Applied.
- **R3.** Example 8.11(iii) says that NS's proof, localized to compact subarcs, covers all w ≤ 2, and that Corollary 8.3 adds non-SAT
  for w > 2 and the limit. Applied.
- **R4.** Appendix A gives about n^(−1/2) for φ_w, an error of about 1.5·10⁻³ at n = 4096 (1.0–1.8·10⁻³), and agreement to about
  10⁻⁴ only for S_n minus the off-E mass. Applied, and consistent with my numerics.
- **Optional items O1–O5 of the hostile audit.**
  - O2: the Lemma 8.5 proof is included.
  - O3: piecewise-affine truncated contours are in Lemma 4.2.
  - O4: strong operator topology, in Remark 7.1.
  - O5: the credits are in §1.5.
- **Credits to Nazarov–Shapiro.**
  - Corollary 8.2 is [NS, Propositions 3.1 and 3.2].
  - The non-SAT statement in Corollary 8.6 is [NS, Theorem 3.3], and (8.7) is [NS, (17)].
  - The method of the "if" half of Corollary 8.3 is NS's proof of Theorem 3.4.
  - Lemma 3.3 rests on [NS, Theorem 2.2].
  - The quotes and the problem attribution are NS's and Shapiro's.

  All are present and accurate, apart from the locator fixes C1 and C2.
- **Scope.**
  - Theorems A and B (including the L² form, the constructor's Remarks 4.4 and 5.3, and (e)) and the corollaries are within the
    coordinator's VERIFIED verdict, as hedged there.
  - No rate or uniformity is claimed, and H^p, Bergman spaces and adjoints are listed as open.
  - Nothing in the verified list is weakened. No scope fix is needed.

## Re-review of revision 1

**Verdict: PASS.** No required fix remains.

Audited files: `main.tex` (md5 b915598a2a34448d87d7437b828d565f) and `main.pdf` (md5 ae3de05d31f734c07575ce03a264667a). These
are the values recorded in `STATUS.md`. `REVISIONS.md` was read; `AUDIT_paper_1.md` was not.

### Method
- **Diff.** A word-level diff of revision 1 against my stored copy of revision 0 (md5 65669d12a39c74b719f36a23dee34baa) has 16 hunks,
  with 17 changes. Each is listed in `REVISIONS.md`, and there is no unlisted change.
- **Unchanged parts.** There is no hunk in any theorem, lemma, proposition or corollary statement, in any proof other than the
  wording of Corollary 8.3's proof, in the numbering, in any displayed equation, constant or table, or in Appendix A.

### My required fixes
| Fix | Location in revision 1 | Result |
|---|---|---|
| C1 | §1.1, line 58 | `\cite[Introduction; p.~2 of the authors' preprint dated December~1, 2005]{NS}`, verbatim. Correct. |
| C2 | §1.2, line 72 | `\cite[p.~15 of the preprint]{NS}`, verbatim. Correct. |
| C3(a) | Remark 7.2 | S-C3a verbatim, followed by "; for φ(0) = 0 the equivalence also follows from these propositions together with Corollary 8.2". The added clause is true. For φ(0) = 0 and φ ≠ id, Propositions 3.1–3.2 (with weight u) give W SAT ⟺ \|φ\| < 1 a.e. For non-rotations, Corollary 8.2 gives the same criterion for C_φ. The rotations ωz, ω ≠ 1, are covered by the same propositions with weight 1. Correct. |
| C3(b) | §1.2, last sentence | "weighted composition operators on $H^2$ \cite{Sa} and on Banach spaces of holomorphic functions \cite{LMMN}", verbatim. Correct. |
| C3(c) | Bibliography, between [Ru] and [Sh1] | S-C3c verbatim; it renders as "M. Salehi Sarvestani, Toeplitzness of weighted composition operators, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8. doi:10.30495/MACA.2020.679850". There are 19 bibitems. Correct. |
| C4 | Sentence before Lemma 8.5 | S-C4 verbatim. Correct. |
| P1 | §9, Problem 1 | S-P1 verbatim, followed by ", since \|G\| on 𝕋 can be prescribed". The clause is true: for $h\in L^1$ the outer function $G=\exp(-H_h)$, with $H_h$ the Herglotz integral of h, has $\|G\|=e^{-h}$ a.e. Correct. |

### Other changes (all checked; no error introduced)
- **Abstract.** The arc consequence now reads "for maps other than rotations that extend continuously to an open set V of the
  circle on which they are unimodular and that have radial limits of modulus less than 1 almost everywhere off V, the criterion
  |φ′| ≤ 1 on V". These are exactly the hypotheses and the conclusion of Corollary 8.3. The inner-function part ("inner functions φ
  that are not rotations", the value of the limit, the lower bound arccos|φ(0)|/π "attained by automorphisms") matches
  Corollary 8.6.
- **§1.3, the sentence after Theorem B.** "For φ other than the identity, whether C_φ is SAT depends only on E and on β restricted to
  E." This is correct by Theorem B. The restriction is needed: the identity and the rotations ωz, ω ≠ 1, have the same E = 𝕋 and
  β ≡ 1, but only the identity is SAT.
- **§1.3, first bullet.** "(take V the interior of the arc J ≠ 𝕋)" is consistent with Remark 8.4(b).
- **§1.2, the sentence on [WAT].**
  - Lemmas 2.2 and 2.3 are indeed proved in §2.4 ("we recall the short proofs").
  - The main theorem of [WAT] is cited only in the illustration after Corollary 8.10 (line 467). The other citations of [WAT] are
    to its Lemmas 2.2, 4.1 and 5.1, to (2.1), §2.2, Remark 5.6, and Examples 7.2(b) and 7.5.

  The sentence is correct.
- **§1.1, WAT definition.** "only" is deleted. WAT means weak convergence, which includes SAT; this is NS's definition. Correct.
- **(F1).** "[ABR, Theorems 6.13 and 6.39]" was checked in the authors' free edition. Theorem 6.13 says that P is an isometry of
  L^p(S) onto h^p(B) for 1 < p ≤ ∞, which is the Poisson representation of bounded harmonic functions. Theorem 6.39 gives
  nontangential limits of P[f] for f ∈ L¹. Correct.
- **Proof of Corollary 8.3.** "Since |φ| = 1 on V, V ⊂ E, and β = |φ′| on V by (8.1);" is my optional suggestion O2. Correct.
- **Remark 8.4(c).** The added sentence "This is only a sketch of an alternative proof; Corollary 8.3 is proved above." is my O3.
  Correct.
- **Example 8.11.** "sin x + cos x ≤ √2 < π/2 ≤ (π/2)(1 + cos x)" is correct on (0, π/2], where cos x ≥ 0.
- **§9, Problem 2.** "mainly through Lemma 3.2, Lemma 3.3 (via [NS, Theorem 2.2]) and the Cauchy–Schwarz inequality in Lemma 4.2"
  is an accurate description; Lemma 3.3 rests on NS Theorem 2.2.

### Build and hygiene
- **Build.** A /tmp copy of `main.tex` built with three pdflatex passes: exit 0 and 13 pages. The log has no LaTeX or package
  warning, no undefined reference or citation, and no overfull or underfull box; the only "Rerun" matches are info lines saying
  the auxiliary file is unchanged.
- **Comparison with the repository PDF.** The text (pdftotext) is identical, and so is the byte size. The md5 differs only through
  build metadata.
- **PDF metadata.** Title is the paper's title, Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- **Names.** The author line, `pdfauthor` and the acknowledgment are unchanged from revision 0. The acknowledgment is still the
  prescribed acknowledgment sentence. A search of `main.tex` and of the PDF text finds company, AI-lab and product names only in
  that sentence.
