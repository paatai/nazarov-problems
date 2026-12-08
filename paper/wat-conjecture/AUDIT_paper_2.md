# Paper audit 2: `paper/wat-conjecture/main.tex` (The WAT conjecture for composition operators)

**Status: FINAL (2026-12-08). Verdict: PASS WITH FIXES.**

The proof of Theorem A (the WAT conjecture) and Corollary B (Shapiro's question) is complete and correct. I re-derived every
step from the paper alone, with the exact hypotheses of the cited classical theorems, and found no gap. The scope matches the
verified verdict, and hygiene passes. Five fixes are required, all minor and fully specified below:
- one mathematical: Example 7.5 claims "Blaschke product" but proves only "inner"; the claim is not used elsewhere;
- four citation fixes: statements are attributed to Nazarov–Shapiro and to Shapiro's 2007 paper in a form those sources do not
  contain.

Auditor: paper auditor 2 (independent; the other paper audit was not read).
Audited files, as found on 2026-12-08 (md5 values match `STATUS.md`):
- `main.tex` c045b9bd289e06dec322ae5cc7604024;
- `main.pdf` d29c7ab1d52c2e3bf102b13ecca8d554;
- `STATUS.md` b4fdc94134bd436f731aa4d060861409.

Numbering below is the compiled numbering of `main.pdf`. Line numbers refer to `main.tex`. References are named by their labels
in the PDF:
- [Sh1] Shapiro's 1993 book, [Sh2] his 2007 paper, [Sh3] his 2010 survey, [Sh4] his 2012 notes;
- [AK1] the 2019 journal paper of Abi-Khuzam, [AK2] his 2019 preprint;
- [Shy] Shayya 2011.

The LaTeX keys (`Sh07`, `Sh10`, `AK19`, ...) appear only inside replacement texts.

---------------------------------------------------------------------------------------------------------------------------

## 1. Required fixes

Exact texts are LaTeX as it should appear in `main.tex`. "Replace A with B" means a verbatim substitution at the stated line;
each A occurs exactly once in `main.tex`. I applied all required and optional replacements together to a /tmp copy. Three
pdflatex passes give no errors, no warnings and 12 pages, with the same three underfull boxes in the bibliography; P1 removes
the hyperref warnings.

### 1.1 Mathematical

| ID | Location | Problem | Exact replacement text |
|----|----------|---------|------------------------|
| M1 | Example 7.5, l. 435 | "This is a Blaschke product" is stated, but the argument given (Jensen's inequality for the tail product R_K) shows only that the boundary modulus of B is 1 a.e., i.e. that B is inner. It does not exclude a singular inner factor. Nothing later uses more than innerness and the location of the zeros, so this is a gap in a side claim only. | Replace `Its zeros are the $2^k$-th roots of $s_k$` with `The singular inner factor of $B$ is also that of $R_K=B/P_K$, since $P_K$ is a finite Blaschke product, so its value at $0$ has modulus at least $R_K(0)$; since $R_K(0)\to1$, this factor is trivial. The zeros of $B$ are the $2^k$-th roots of $s_k$`. (Acceptable alternative: replace `This is a Blaschke product:` with `This is an inner function:`.) |

### 1.2 Scope

None. Theorem A and Corollary B are claimed as proved; this matches the verified verdict (N166 and N228 SOLVED). Rates are
stated as open (abstract, opening of §7, §9), and novelty is hedged ("As far as we can tell", with the search described).
Details in §6.

### 1.3 Citation

| ID | Location | Problem | Exact replacement text |
|----|----------|---------|------------------------|
| C1 | §1.2 (l. 91) and Remark 4.6(a) (l. 286) | [NS, Proposition 2.3] is stated for an *open subset* V of the circle ("on an open subset V of ∂U"), not for an arc. With "open arc", two statements fail. In §1.2, the "in particular" step to [NS, Corollary 2.4] breaks: for an inner function whose singular set is null but has two or more points, V is a union of several arcs. Remark 4.6(a) likewise does not cover the setting of Corollary 2.4 that it claims to cover. The argument of Remark 4.6(a) is local and works verbatim for open sets. | l. 91: replace `only on an open arc $V$` with `only on an open set $V\subset\T$`. l. 286: replace `across an open arc $V\subset\T$` with `across an open set $V\subset\T$`. |
| C2 | §1.2, l. 91 | [NS, §2, Remark (c)] says only that nontrivial rotations are not WAT. The identity's symbol 1 appears in Remark (b), and it is trivial anyway. | Replace `Rotations other than the identity are not WAT, and the identity is WAT with symbol $1$ \cite[\S2, Remark~(c)]{NS}.` with `Rotations other than the identity are not WAT \cite[\S2, Remark~(c)]{NS}, and the identity, being Toeplitz, is WAT with symbol $1$.` |
| C3 | §1.2 (l. 91), Remark 5.6 (l. 363), Example 7.2(a) (l. 411) | The formula \(\widehat{\varphi^n}(n)=\varphi'(0)^n\) is attributed to [NS, Proposition 2.1], whose statement is only "WAT with asymptotic symbol 0". The formula is the case f = g = 1 of identity (7) in the proof, and it is not written there. | l. 91: replace `then $C_\varphi$ is WAT with symbol $0$; here $\wh{\varphi^n}(n)=\varphi'(0)^n$ \cite[Proposition~2.1]{NS}.` with `then $C_\varphi$ is WAT with symbol $0$ \cite[Proposition~2.1]{NS}; here $\wh{\varphi^n}(n)=\varphi'(0)^n$, since $\varphi^n=z^n(\varphi/z)^n$.` l. 363: replace `compare \cite[Proposition~2.1]{NS}, where $\wh{\varphi^n}(n)=\varphi'(0)^n$.` with `compare \cite[Proposition~2.1]{NS}; here $\wh{\varphi^n}(n)=\varphi'(0)^n$.` l. 411: replace `here $c_n=\varphi'(0)^n$ \cite[Proposition~2.1]{NS}.` with `here $c_n=\varphi'(0)^n$, since $\varphi^n=z^n(\varphi/z)^n$; compare \cite[Proposition~2.1]{NS}.` |
| C4 | §1.2, l. 91 | Shapiro's 2007 paper ([Sh2] in the PDF) does not contain the statement that the Cesàro means of the squared moduli of the diagonal entries tend to 0. The statement also does not follow from his theorem "in particular": his Theorem 4 gives strong convergence to 0 of the (C, α) means of the operators, and this implies nothing about means of squared moduli. The statement is in [NS, proof of Theorem 2.2], via Wiener's mass point theorem (preprint p. 10), and Shayya's 2011 paper credits it to [NS]. The paper's attribution follows [AK2, (1.2)], which credits it to the 2007 paper. | Replace `Shapiro \cite{Sh07} showed that every composition operator is mean asymptotically Toeplitz in a stronger sense; in particular, for a non-rotation, the Ces\`aro means of` with `Shapiro \cite{Sh07} showed that every composition operator is mean asymptotically Toeplitz in a stronger sense: for every $\alpha>0$ the $(C,\alpha)$ means of $S^{*n}C_\varphi S^n$ converge in the strong operator topology. The proof of \cite[Theorem~2.2]{NS} also shows that, for a non-rotation, the Ces\`aro means of`. The rest of the sentence, from the squared moduli through `(see \cite[(1.2)]{AK19}).`, stays unchanged. |

### 1.4 Presentation

None required. Optional improvements (no effect on correctness):
- **P1 (l. 506).** The heading causes three hyperref warnings ("Token not allowed in a PDF string", reported at input line 507),
  which `STATUS.md` does not mention. Replace `\subsection*{The family $S_w$}` with
  `\subsection*{The family \texorpdfstring{$S_w$}{S\_w}}`.
- **P2 (§9, l. 482).** The reduction for d = 1 silently replaces ν by −ν when x is replaced by −x. Replace
  `(after replacing $f(x)$ by $f(-x)$ if necessary, $f$ is` with
  `(after the change of variables $x\mapsto-x$ if necessary, which replaces $f(x)$ by $f(-x)$ and $\nu$ by $-\nu$, $f$ is`.
- **P3 (Example 7.2(b), l. 413).** (F2) needs β(ζ) < ∞ first; this follows from analyticity as in Remark 4.6(a). Replace
  `continues analytically with $|S_w(\zeta)|=1$, so $\beta(\zeta)=|S_w'(\zeta)|` with
  `continues analytically with $|S_w(\zeta)|=1$, so $\beta(\zeta)<\infty$ as in Remark~\ref{rem:fincases}(a), and $\beta(\zeta)=|S_w'(\zeta)|`.

---------------------------------------------------------------------------------------------------------------------------

## 2. Referee read of the main proof (paper alone): complete, no gap found

I did this read before opening any of the verified-scope files. Each step was re-derived from the paper's text and the stated
classical theorems.

- **(1.1)–(1.2), WAT iff every diagonal tends to 0.** The matrix entries are
  \(\widehat{\varphi^{n+\alpha}}(n+\beta)=\widehat{\varphi^N}(N-k)\) with \(N=n+\alpha\) and \(k=\alpha-\beta\). The uniform bound
  \(\|S^{*n}C_\varphi S^n\|\le\|C_\varphi\|\) and density of polynomials give WOT convergence. Correct.
- **(F1)–(F6) and (2.1).** The hypotheses are stated correctly and checked against the sources (§4). The Julia–Carathéodory theorem
  is used in the form with the *unrestricted* lower limit, which is the form in the cited book. (2.1) is Schwarz–Pick, with the
  two-line proof correct.
- **Lemma 2.2.**
  - (a) A contradiction argument gives J > c on a full one-sided neighbourhood \(\mathbb D\cap D(\zeta_0,\delta)\). Lower
    semicontinuity of β and openness of \(O_>\) follow.
  - (b) \(E_{fin}\subset E\) and \(\varphi'(\zeta)=\beta\bar\zeta\varphi(\zeta)\) as an angular limit, by (F2). \(E_{fin}\) is
    \(F_\sigma\), and \(\varphi'\) is Borel on it.
  - (c) The covering \(E\subset E_{fin}\cup(E\cap O_>)\) holds: β ≤ 1 implies β < ∞, and β = ∞ implies β > 1.

  Correct.
- **Lemma 3.1** (\(\widehat{\varphi^n}(n-k)=\int_E\psi^n\zeta^k\,dm+o(1)\)).
  - \(\varphi^n\bar\zeta^n=\psi^n\) a.e.
  - The part on \(\mathbb T\setminus E\) tends to 0 by dominated convergence, since \(|\psi|<1\) a.e. there.
  - \(\int_E\psi^n g\,dm=\int w^n\,d\lambda_g=\widehat{\lambda_g}(-n)\).

  Correct, including the weighted form with g ∈ L¹(m).
- **Proposition 3.3** (the Rajchman reduction).
  - (i)⇔(ii) holds by positivity of \(\lambda_0\).
  - (ii)⇒(iii) holds via \(|\lambda_g|\ll\lambda_0\), density of trigonometric polynomials in \(L^1(\lambda_0)\), and
    \(\widehat{p\lambda_0}(j)=\sum a_i\widehat{\lambda_0}(j-i)\).

  Correct.
- **Lemma 4.1** (the critical set is null).
  - \(G=z\varphi'-\varphi\) is holomorphic, with nontangential limit \((\beta-1)\varphi(\zeta)\) at every point of \(E_{fin}\).
  - (F3) needs only: F holomorphic in \(\mathbb D\), with nontangential limit 0 at each point of a measurable set of positive
    measure. These hypotheses are met; the critical set Z is Borel.
  - \(G\equiv0\) gives φ = cz, and \(|c|=1\) because \(Z\subset E\ne\emptyset\).

  Correct.
- **Lemma 4.2** (differentiability relative to Lusin–Egorov compacta).
  - \(\omega_j\) is Borel (the sup may be taken over rational r), finite, decreasing and tends to 0. Lusin, Egorov and inner
    regularity give the compact set K.
  - The point \(z=(1-h)\zeta\) satisfies \(|z-\zeta_0|\le2h<3(1-|z|)\), so \(z\in\Gamma_3(\zeta_0)\).
  - The radial integral \(\varphi(\zeta)-\varphi(z)=\int_{1-h}^1\varphi'(r\zeta)\zeta\,dr\) is legitimate: the integrand is
    bounded and the radial limit exists.
  - The bound \(h(\Omega(h)+|\varphi'(\zeta)-\varphi'(\zeta_0)|)\) uses ζ ∈ K and continuity of \(\varphi'|_K\).
  - \(2h/\pi\le|\zeta-\zeta_0|\le h\) for h < 1/2.

  Correct.
- **Lemma 4.4** (lower-Lipschitz push-forward).
  - \(K_j\) is closed. I checked this: take a limit of points \(\zeta_0^{(i)}\in K_j\); each \(\zeta\in K\cap D(\zeta_0,1/j)\)
    eventually lies in \(D(\zeta_0^{(i)},1/j)\).
  - The inverse on \(K_j\cap I\) is j-Lipschitz.
  - Covering constant: a set of chordal diameter d ≤ 1 lies in an arc of normalized length \(\arcsin(d/2)/\pi\le d/4\).

  Correct.
- **Theorem 4.5.** I re-derived the expansion
  \(\psi(\zeta)-\psi(\zeta_0)=(\beta_0-1)\varphi(\zeta_0)(\zeta\zeta_0)^{-1}(\zeta-\zeta_0)+o(|\zeta-\zeta_0|)\). The
  ε-exhaustion argument is correct.
- **Lemma 5.1.** On \(\mathbb D\cap D(\zeta_0,\delta)\) with δ ≤ 1/2, \(1-|\varphi(z)|>c(1-|z|)\ge1-|z|\) for some c > 1, and
  \(|z|>1/2\). So \(\psi=\varphi/z\) maps the lens into \(\mathbb D\). Correct.
- **Lemma 5.2** (the explicit conformal map of the lens).
  - A Möbius map sends the lens to a sector of opening α ∈ (0, π).
  - The power π/α is injective on the widened sector, since \((\alpha+2\varepsilon)\pi/\alpha<2\pi\).
  - The extra part of the sector goes to arguments in \((-\varepsilon\pi/\alpha,0)\cup(\pi,\pi+\varepsilon\pi/\alpha)\). These
    avoid −i, the pole of the Cayley map, because \(\varepsilon\pi/\alpha<\pi/2\).
  - \(h^{-1}(\mathbb D)=G\).
  - The Taylor argument for (b) gives \(|\Lambda(rt)-\zeta|/(1-|\Lambda(rt)|)\to1<2\).

  Correct.
- **Lemma 5.3** (local Löwner lemma).
  - Set \(V=u\circ g\). Then \(V(0)=\int V^*\,dm\ge\int_{\tilde\Lambda^{-1}(L')}V^*\,dm\); only \(V^*\ge0\) is used elsewhere.
  - At \(\zeta\in(E\cap L')\setminus N\), the radial limit of V at \(t=\tilde\Lambda^{-1}(\zeta)\) is \(f(\psi(\zeta))\). This uses
    the nontangential approach of Lemma 5.2(b), and that the nontangential limit equals the radial limit.
  - Change of variables with \(|\tilde\Lambda'|\le M(L')\) on the compact subarc.
  - Harnack bound \(P(g(0),\xi)\le(1+|g(0)|)/(1-|g(0)|)\).
  - Step 2 passes from continuous f to open sets (monotone convergence) and then to Borel sets (outer regularity of m).

  Correct.
- **Theorem 5.4.**
  - (a) A finite cover by half-radius arcs, with \(L'_j\subset L_j\).
  - (b) \(O_>\) is σ-compact.

  Correct. The theorem states only the per-compact bound in the *source* variable. Remark 5.5(i) correctly explains why a locally
  bounded density in the target variable is false. I re-derived the automorphism example: \(\Theta_\psi'=\beta-1\), with a
  simple zero at \(\theta_+=\arccos a\), so the density is at least a multiple of \(|w-w_+|^{-1/2}\) on one side.
- **Proof of Theorem A** (§6). The covering, then \(|\lambda_k|\le\lambda_0\ll m\), then Riemann–Lebesgue, then Lemma 3.1.
  Correct.
- **Corollary B.** The maximum principle splits the maps into unimodular constants and self-maps; a rotation ωz gives
  \(c_n=\omega^n\). Correct.

---------------------------------------------------------------------------------------------------------------------------

## 3. The 13 items beyond the verified list (`STATUS.md`)

Each item was checked line by line. All are fully proved, except the side claim fixed by M1.

| # | Item | Verdict |
|---|------|---------|
| 1 | Weighted forms: Theorem A(a), Lemma 3.1, Proposition 3.3(iii)–(iv) | Proved (\(\lambda_g\ll\lambda_0\); dominated convergence off E). |
| 2 | Proposition 6.2 (ν ≥ 1) | Proved. (F3) is applied to \(z\varphi'-\nu\varphi=z^{\nu+1}(\varphi/z^\nu)'\), and the relative derivative has modulus \(\lvert\beta-\nu\rvert\). The lens uses c ∈ (ν, β(ζ₀)), so \(c(1-\lvert z\rvert)\ge\nu(1-\lvert z\rvert)\ge1-\lvert z\rvert^\nu\). The covering \(E\setminus E_{fin}\subset\{\beta=\infty\}\) holds. |
| 3 | Proposition 7.1 (exponential decay if β > 1 on 𝕋) | Proved (compactness; Cauchy's formula on \(\lvert z\rvert=r\) gives \(r^kq^n\); \(\lambda_0\le Cm\) from Theorem 5.4(a) with K = 𝕋). |
| 4 | Example 7.2(b) (\(S_w\)) | Proved. I checked \(\lvert S_w'\rvert=2w/\lvert1-\zeta\rvert^2\), β(1) = ∞ via \(1-e^{-x}\ge(1-e^{-1})\min(x,1)\), and the threshold w = 2 (minimum at −1). Optional P3 makes the finiteness of β explicit. |
| 5 | Proposition 7.3 (lacunary products) | Proved (local uniform convergence of the product; exact coefficient formula; β bound). |
| 6 | Remark 7.4 | Proved. |
| 7 | Example 7.5 | β ≥ 2^{k−1}/k², β ≡ ∞, \(E_{fin}=\emptyset\), \(\lambda_0\le Cm\) and exponential decay: all proved. "Blaschke product" is not proved; see **M1**. |
| 8 | Remark 4.6, written proofs | Proved. In (a), the analytic continuation gives a bounded φ′ on the segment. In (b), Nevanlinna-class radial limits come from (F1) and (F3). In (c), I checked \(\lvert\zeta-z_n\rvert\le2\lvert\zeta-rz_n\rvert\), which gives β ≤ 8Σ, and the integrability of \(\Sigma^a\) for a < 1/2. In (a), the reference to [NS, Corollary 2.4] needs **C1**. |
| 9 | Proposition 8.1 | Proved. The bound \(\lvert\Theta\rvert<1\) holds because Θ(w) is the multiplier at the attracting fixed point of a non-automorphism. If Θ were inner, then {Θ = 1} would be null by (F3), the Poisson integral of σ would have nontangential limit 0 a.e., σ would be singular, and this contradicts σ ≪ m. |
| 10 | Lemma 4.4, covering constant d/4 | Correct (\(\arcsin x\le\pi x/2\)). |
| 11 | Lemma 5.2, explicit construction | Correct (see §2). |
| 12 | §9 | Correct. For d = 1 the half-spaces of lattice points are exactly {ξ > 0} and {ξ < 0}; the reduction to Proposition 6.2 is right (optional P2 for the sign of ν). \(\varphi_t(z)=z(z+t)/(1+tz)\) has \(c_n=t^n\). "The averaged bounds of [Shy, AK1, AK2] have constants depending only on φ(0)" is supported by all three papers (§4). |
| 13 | Appendix A, bounded exact densities for \(B_K\) | Correct. \(\lvert B_K\rvert\le\lvert G\rvert\) because \(G=B_4\) and the other factors are self-maps. The maximum principle for G/z on the annulus gives \(\lvert G\rvert<\lvert z\rvert\), even though G/z has a pole at 0. The constant of Lemma 5.3 is uniform in K because \(\lvert g(0)\rvert\le\lvert G(z_0)\rvert/\lvert z_0\rvert<1\). |

---------------------------------------------------------------------------------------------------------------------------

## 4. Citations

Sources were downloaded to /tmp only.

**Bibliographic data.** All 14 DOIs printed in the bibliography resolve, and the registry metadata match: title, authors,
volume, pages. The items without a DOI match zbMATH or the source itself: Saksman, zbMATH 1148.47001; Privalov, zbMATH 0073.06501
(1956, 2nd ed.); Nazarov's problem list (archived copy of 2008-08-28); the 2012 notes (author's web page); the 2019 preprint
(arXiv:1909.06634).

**Quotes and pinpoints.**
- **[NS]** was checked against the authors' preprint dated December 1, 2005 (21 pp., journal template). The paper itself states
  that its page numbers refer to this preprint.
  - The WAT Conjecture is verbatim on p. 8, immediately after Proposition 2.1.
  - The absolute-continuity sentence is verbatim on p. 10, after the proof of Theorem 2.2.
  - Theorem 2.2 is the MWAT theorem; its proof uses Wiener's mass point theorem and "no mass point". Remark (c) and
    Proposition 3.1 match the paper's use; Proposition 2.1 needs **C3**.
  - Proposition 2.3 is stated for an open *subset* V (**C1**); Remark (c) covers only nontrivial rotations (**C2**).
  - Corollary 2.4 and §3 (Theorems 3.3, 3.4) match.
  - The §1 and §3 statement numbers of the journal version agree with the preprint: the 2010 survey cites the journal version
    as Theorem 1.1, Propositions 3.1 and 3.2, and Theorems 3.3 and 3.4, with the same content.
- **[Na]**: the quote of problem 10 is verbatim.
- **[Sh2]** (2007) was checked against the author-hosted PDF. Its abstract and Theorem 4 give strong convergence to 0 of
  strongly regular (including (C, α), α > 0) transforms for every non-identity φ. Its closing remarks say that weak convergence
  of the untransformed sequence is "still not known". There is no statement about mean squares (**C4**).
- **[Sh3, p. 137]** was checked against the publisher's offprint on the author's page, which carries the published pagination
  117–139. P. 137 says: "I conjecture that in this result the requirement that ϕ fix the origin can be dropped ... This
  proble[m], too, appears to be open." Match. `STATUS.md` lists this as unchecked; it is now checked.
- **[Sh4]** (notes, February 9, 2012): "Open Problem [2, page 8]", and \(d_n=O(1/\sqrt n)\) for \(\exp((z+1)/(z-1))\) by van der
  Corput. Match.
- **[Shy]** (2011), checked against the full text: the torus conjecture, as Shayya himself states it, matches the paraphrase in §9
  (half-space S, ν ∈ −S, \(\hat f(0)\ne0\), the integral over \(\{|f|=1\}\)). His block-average constant "depends only on
  φ(0)". He credits the mean-square statement to [NS]. `STATUS.md` says §9 relies on the abstract of [AK2]; Shayya's own wording
  now confirms it.
- **[AK1]** (journal, 2019): the constant is \(C=\log(16/|\varphi(0)|^2)\), and the averaged rates are 1/log N and
  1/(log N log log N). Match.
- **[AK2]** (preprint, 2019):
  - The p. 2 quote is verbatim.
  - "(1.2)" is the Cesàro mean-square statement, credited there to [Sh2] (the source of **C4**).
  - "only available when k = 0" for Shayya's measure.
  - Constants depend only on φ(0).
- **[ABR]**: 1.17, Theorem 6.13(b), Corollary 6.15, Theorem 6.39 and Theorem 6.42 match their uses. Checked against the authors'
  PDF of the 2nd edition.
- **[Ge]**: (2.1.4) is exactly the quoted Lagrange inversion identity (arXiv version of the cited journal paper).
- **[DLMF] 18.12.13**: the Laguerre generating function, with α = −1. Match.
- **[BH]** is cited only for the notion of asymptotic Toeplitz operators (strong convergence). This is consistent with how [Sh2]
  and [Sh3] describe it.
- **[Cl], [Sa], [CMR], [LP], [Pr], [Lö]** are cited only for the theorems named after their authors or as general references; no
  pinpoint needs checking.

**Theorem numbers from books.** The task asked for verification where possible and neutral wording otherwise. Every pinpoint is
either verified directly or corroborated by independent secondary sources, so no neutral-wording fix is needed.
- [ABR]: verified directly.
- [Sh1, Ch. 1] and [Sh1, Ch. 4]: verified from the publisher's table of contents. Ch. 1 is "Littlewood's Theorem" (pp. 9–20)
  and Ch. 4 is "The Angular Derivative" (pp. 55–76); the prologue is unnumbered or Chapter 0.
- [CM, Theorem 2.44] (Julia–Carathéodory, with the unrestricted lower limit): corroborated by several independent citing works.
- [Po, Proposition 4.15] (Löwner's lemma): corroborated by a later paper of the book's author citing "Proposition 4.15" of the
  book for it. In any case the paper says "see", and proves the local version it uses.
- [Fo, Exercise 2.44] (Lusin) and [Fo, Theorem 2.33] (Egorov): corroborated by course notes and solution sets.
- [CL, p. 146] (Privalov's uniqueness theorem): corroborated by two citing papers and the table of contents (Ch. 8, pp. 144–166).
- [Ka, Ch. I, §2] (Riemann–Lebesgue): corroborated at section level by a citing paper that gives "Chap. I, Theorem 2.8".

---------------------------------------------------------------------------------------------------------------------------

## 5. Numerical spot checks (evidence only, never proof)

The script is `code_audit2/audit2_checks.py`. It runs single-threaded, and its output is in `code_audit2/audit2_checks_out.txt`
(24 KB in total). FFT values for Cauchy integrals carry the aliasing bound \(r^N/(1-r^N)\). All quoted values are reproduced.

| Check | Paper | Reproduced |
|-------|-------|------------|
| A. \(S_w\): \(c_n=e^{-nw}L_n^{(-1)}(2nw)\), 60 vs 120 digits; FFT at n = 400 | values for w = 1, 1.9, 2, 2.1, 3; \(n^{1/3}\lvert c_n\rvert\approx0.56\) at w = 2; FFT agreement 4e−15 | all values agree to the quoted digits; 0.564; FFT agreement ≤ 3.7e−15 |
| B. Table rows, \(\sqrt n\lvert c_n\rvert\), n = 250…4000 | automorphism 0.19–0.72; \(S_1\) 0.026–0.73 | 0.192–0.717; 0.026–0.732 |
| C. Remark 5.5(i), √ε × window-average density | 1.177, 1.268, 1.301, 1.311 → 1.316 | 1.1770, 1.2680, 1.3005, 1.3111; limit 2/√(2κ) = 1.3161 |
| D. Lemmas 5.1–5.3 on an explicit lens for \(S_1\) at \(e^{i\pi/3}\) (β = 2) | J > c, ψ maps the lens into 𝔻, Λ maps 𝔻 into G, constant ≥ density | min J = 1.687 > 1.5; min of \((\lvert z\rvert-\lvert S_1(z)\rvert)/(1-\lvert z\rvert)\) = 0.687 > 0; inf J → 2 on shrinking lenses; \(\varphi'/(\bar\zeta\varphi)=\beta\) to 1e−15; round trip 1e−14; C = 3.849 ≥ 1.1926 |
| E. Proposition 8.1(b), \(\varphi=M_{0.6}(z^2M_{0.3}(z))\) | agreement 5e−10 (n ≤ 80); max \(\lvert\Theta\rvert\) = 0.757 | 8.4e−14; 0.7573 |
| F. Proposition 7.1 for \(S_3\) | the case k = 0: \(\lvert c_n\rvert\le q^n\) | sampled min J = 1.46 > c = 1.4 on 0.9 ≤ \(\lvert z\rvert\) < 1; bound holds at all tested n, r |
| G. Appendix A, \(\max_{\lvert z\rvert=0.8}\lvert G\rvert\) | 0.736 | 0.7360; sampled \(\lvert G\rvert/\lvert z\rvert\) < 1 on the annulus |

---------------------------------------------------------------------------------------------------------------------------

## 6. Comparison with the verified scope (done after §§2–5)

Files: `targets/wat-conjecture/AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`.

**Verified verdict.** The coordinator records the main theorem as VERIFIED (hostile audit and blind reconstruction): N166 SOLVED,
N228 SOLVED (case k = 0), and rates open. The verified audits required wording fixes R1, R3 and R4, and recommended R2.

**The paper's claims match this verdict.**
- Theorem A and Corollary B are proved; "rotations are the only exceptions".
- The abstract says "In general no rate of decay is obtained"; §7 opens with "Theorem A gives no rate"; §9 lists rates as open.
- "As far as we can tell, Theorem A and Corollary B are new", with the search described. [Sh3], [Sh4] and [AK2] are cited as
  describing the problem as open, and I verified all three.
- The numerics are labelled consistency checks that no statement depends on.

**The verified fixes are applied.**
- R1: Remark 5.6 now uses \(J_\varphi=1+|z|J_g\) and Julia's lemma.
- R2: Remark 4.6(b), (c) now contain proofs.
- R3: Appendix A gives exact densities, labels histogram averages as such, and makes no claim about random-zero products.
- R4: Theorem 5.4 states only the per-compact source bound, and Remark 5.5(i) explains why the target-side reading is false.

**Proof routes.** Each step of the paper follows a verified route.
- Lemma 4.1 uses \(z\varphi'-\varphi\): hostile O2 and blind W2.
- Lemma 4.2 uses the radial point in \(\Gamma_3(\zeta_0)\), the constructor's route checked by the hostile audit.
- Lemmas 5.1–5.3 follow the blind reconstruction's lens route (blind Lemmas 6.1–6.3: explicit Möbius–power–Cayley map and Harnack
  constant), not the constructor's polar box with Carathéodory and reflection.
- The Remark 5.5(i) numerics coincide with the blind reconstruction's §9 values, and I reproduced them independently.

**Nothing in the paper goes beyond the verified scope** except the 13 items of §3, which I checked here.

---------------------------------------------------------------------------------------------------------------------------

## 7. Hygiene

- **Author.** The author line is exactly "Curated by Paata Ivanisvili" (`\author{\NoCaseChange{...}}`), on page 1 and in the
  running heads. The PDF Author field is exactly the same string. Creator and Producer are empty. The PDF has 12 pages.
- **Acknowledgment.** Exactly the sentence prescribed in `targets/ROLES.md`.
- **Name search.** I searched `main.tex`, the PDF text, `STATUS.md` and this audit's files for a list of company, product and
  AI-lab names. The only hits are in the prescribed acknowledgment sentence; there were otherwise only false positives inside
  ordinary words.
- **Clean build.** pdflatex was run three times in a /tmp copy. There are no errors, no undefined references or citations, and no
  overfull boxes. There are three underfull boxes, with badness 1117, 2035 and 1242, as stated in `STATUS.md`; they are in
  bibliography entries (`main.tex` lines 527–528, 539–540 and 593–594). The three hyperref warnings of P1 are harmless. The
  text of the rebuilt PDF is identical to that of the committed `main.pdf`.
- **md5 values.** All match `STATUS.md` (see the header).
- **This audit.** It wrote only this file and `code_audit2/` (24 KB, single-threaded). Third-party sources stayed in /tmp. No git
  write command was run, and the other paper audit was not read.

---------------------------------------------------------------------------------------------------------------------------

## 8. Residual risk

- The main chain rests on classical theorems whose hypotheses were checked exactly: Julia–Carathéodory, Lusin–Privalov, Lusin,
  Egorov, the Poisson representation and Fatou's theorem. It also rests on two elementary new arguments, the lens construction and
  the local subordination, which were re-derived here.
- No step depends on numerics.
- The novelty claim is hedged appropriately. A literature search cannot exclude an unindexed resolution.

---------------------------------------------------------------------------------------------------------------------------

## Re-review of revision 1

**Verdict: PASS.** No required fix remains. (Re-review of 2026-12-08.)

The re-reviewed files are revision 1: `main.tex` md5 6513adb26ac2bb355ad99d88e55bae03 and `main.pdf` md5
24e420ded2d86535b487fb813b14fa59. I compared them with the audited original (see the header of this report) and read
`REVISIONS.md` and the revised paper. I did not read the other paper audit.

### R1. My required fixes

- **M1 (Example 7.5, l. 435): applied verbatim.** "This is a Blaschke product" is kept. My sentence on the singular inner
  factor of \(R_K=B/P_K\) is inserted before "The zeros of \(B\) are the \(2^k\)-th roots of \(s_k\)". The claim is now
  proved.
- **C1 (§1.2, l. 91, and Remark 4.6(a), l. 286): applied.** Both places now say "open set \(V\subset\mathbb T\)".
  - In §1.2 the fix is merged with the other audit's fix of the hypothesis. The text now reads: "\(\lvert\varphi\rvert=1\) on
    an open set \(V\subset\mathbb T\) across which \(\varphi\) continues analytically and \(\lvert\varphi\rvert<1\) a.e. on
    \(\mathbb T\setminus V\)". This matches the hypotheses of [NS, Proposition 2.3] more closely than my replacement did.
  - The "in particular" step to [NS, Corollary 2.4] is now valid. Take for \(V\) the complement of the singular set: there
    \(\varphi\) continues analytically with \(\lvert\varphi\rvert=1\), and \(\mathbb T\setminus V\) is null.
  - The local argument of Remark 4.6(a) works on any open set.
- **C2 (§1.2, l. 91): applied, reworded.**
  - [NS, §2, Remark (c)] now supports only "Rotations other than the identity are not WAT".
  - The identity is treated separately: "trivially WAT with symbol 1, since \(S^{*n}S^n=I\)". This is correct because
    \(S\) is an isometry.
- **C3 (l. 91, l. 363, l. 411): applied in all three places.**
  - At l. 91, [NS, Proposition 2.1] is attached to "WAT with symbol 0", and the formula is justified by
    \(\varphi^n=z^n(\varphi/z)^n\).
  - At l. 411 the text is my replacement, verbatim.
  - At l. 363 the formula reads \(\widehat{\varphi^n}(n)=g(0)^n=\varphi'(0)^n\), after "compare [NS, Proposition 2.1]; here".
    This is correct, because the first sentence of Remark 5.6 defines \(g=\varphi/z\).
- **C4 (§1.2, l. 91): applied, with two correct additions from the other audit.**
  - The Cesàro mean-square statement is now credited to the proof of [NS, Theorem 2.2]. [Sh2] is credited only with the
    strong convergence of the \((C,\alpha)\) means.
  - Addition 1: "for a non-rotation the diagonals tend to 0 in the Cesàro \((C,\alpha)\) sense (see [Shy, §1])". This
    follows from [Sh2, Theorem 4]: for \(\varphi\) other than the identity, the \((C,\alpha)\) means of
    \(S^{*n}C_\varphi S^n\) tend strongly to 0. Up to an index shift, each diagonal is a sequence of matrix entries of these
    operators. Shayya's introduction states the same fact and credits it to [Sh2].
  - Addition 2: "[Shy, (2)]" is placed next to "[AK2, (1.2)]". Shayya's display (2) is the mean-square statement, and he
    credits it to [NS], consistent with the new wording.
  - Pinpoint caveat: the copies of Shayya's paper available to me do not show section numbers. The cited sentence is in the
    Introduction, which is the paper's first section. So "§1" is right if the sections are numbered and harmless if they
    are not.

### R2. The other changes

I checked each change against its source or re-derived it. None introduces an error.

- **§1.4, l. 118.** "Lemma 3.1 and Corollary 3.2 only recall it" replaces "our Section 3 only recalls it". Lemma 3.1 is the
  Nazarov–Shapiro identity, and Corollary 3.2 is their sufficient condition \(\lambda_0\ll m\). The narrower wording is
  accurate.
- **(F5), l. 146 (Folland parenthesis).**
  - [Fo, Theorem 2.33] (Egorov) holds for any finite measure.
  - [Fo, Exercise 2.44] (Lusin) is stated for functions on an interval.
  - Parametrizing \(\mathbb T\) by \([0,2\pi)\) and using the inner regularity of \(m\) transfers it to the circle.
- **[Sh3] (LaTeX key `Sh10`).** The text is unchanged. Section 4 of this report already verified it, including the pinpoint
  p. 137.
- **Appendix heading, l. 506 (\texorpdfstring).** The original build gave three hyperref warnings "Token not allowed in a PDF
  string"; the revised build gives none. The printed heading is unchanged.
- **Lemma 5.2, l. 312 (power branch).**
  - The branch \(w^{\pi/\alpha}=\lvert w\rvert^{\pi/\alpha}e^{i\pi\arg w/\alpha}\), \(-\varepsilon<\arg w<\alpha+\varepsilon\),
    is well defined and holomorphic, since the sector has opening \(\alpha+2\varepsilon<2\pi\).
  - It agrees with the principal power when \(\alpha+\varepsilon\le\pi\).
  - When \(\alpha+\varepsilon>\pi\), which \(0<\varepsilon<\alpha/2\) allows, the old "principal power" jumps across the
    negative axis inside the sector. So the fix is a real gain in precision.
  - The rest of the proof is unchanged and correct.
- **Remark 5.5(i), l. 353.** "compact subset" matches Theorem 5.4(a), which is stated for compact \(K\subset O_>\).
- **Rate sentences, l. 416 (§7) and l. 474 (§9).**
  - The new wording is "the decay is exponential unless the closed set \(\{\beta\le1\}\) is nonempty". This is the
    contrapositive of Proposition 7.1, which gives exponential decay when \(\beta>1\) on \(\mathbb T\).
  - The old wording, "slow decay can only come from ...", suggested more localization than the paper proves.
- **Optional wording fixes.**
  - l. 469: Gessel's \(\psi\) is renamed \(H\), with a note. The displayed identity is [Ge, (2.1.4)] with \(H\) for \(\psi\).
    Elsewhere \(H\) occurs only in the Hardy-space notation \(H^2\) and \(H^\infty\), so the symbols do not clash.
  - l. 482 (my P2) and l. 413 (my P3): my texts, verbatim.
  - l. 416: see the rate sentences above.

Optional and pre-existing (not introduced by revision 1, and not affecting the verdict):

- **The problem.** In the proof of Lemma 5.2, the clause "C maps ... the closed lower half-plane minus \([0,\infty)\) into
  \(\mathbb C\setminus(\mathbb D\cup I)\)" fails at the pole \(s=-i\) of the Cayley map.
- **Why the conclusion still holds.** On the rest of the sector the power map takes arguments in
  \((-\varepsilon\pi/\alpha,0)\cup[\pi,\pi+\varepsilon\pi/\alpha)\). Since \(\varepsilon\pi/\alpha<\pi/2\), its image misses
  \(-i\).
- **Possible wording:**
  - replace `and it maps the rest of the sector into the closed lower half-plane minus $[0,\infty)$;` with
    `and, since $\eps\pi/\alpha<\pi/2$, it maps the rest of the sector into the closed lower half-plane minus $[0,\infty)\cup\{-i\}$;`
  - replace `and the closed lower half-plane minus $[0,\infty)$ into` with
    `and the closed lower half-plane minus $[0,\infty)\cup\{-i\}$ into`.

### R3. Nothing else changed

- **Changed lines.** A line-by-line comparison with the audited original shows the same number of lines and exactly 15
  changed lines: 91, 118, 146, 286, 312, 353, 363, 411, 413, 416, 435, 469, 474, 482 and 506. All of them are listed in
  `REVISIONS.md`.
- **Location.** None of these lines lies inside a theorem, lemma, proposition, corollary or definition environment. They are
  in:
  - prose (§1.2, §1.4, §7, §8, §9 and the appendix heading);
  - the list of classical facts in §2 ((F5));
  - Remarks 4.6, 5.5 and 5.6;
  - Examples 7.2 and 7.5;
  - the proof of Lemma 5.2.
- **Constants.** A character-level diff shows no changed number, constant or estimate. Every insertion is wording, a
  citation pointer or a short justification. The justifications are \(\varphi^n=z^n(\varphi/z)^n\), \(g(0)^n\),
  \(S^{*n}S^n=I\), the branch formula, and Gessel's identity written with \(H\).
- **Numbering.** All 55 cross-reference labels have the same numbers in the original and revised builds.

### R4. Build and md5

- **Clean build.** pdflatex was run three times on a /tmp copy of `main.tex`:
  - there are no errors, warnings, undefined references or citations, and no overfull boxes;
  - the PDF has 12 pages, and its Author field is exactly "Curated by Paata Ivanisvili";
  - the only box messages are three underfull boxes in bibliography entries (badness 1117, 2035 and 1242), as `STATUS.md`
    and `REVISIONS.md` state.
- **Reproducibility.** The text of the rebuilt PDF is identical to that of the committed `main.pdf`. A second rebuild, with
  the timestamp pinned to the committed file's creation date (SOURCE_DATE_EPOCH with FORCE_SOURCE_DATE=1), reproduces
  `main.pdf` byte for byte.
- **md5 values.** `main.tex` is 6513adb26ac2bb355ad99d88e55bae03 and `main.pdf` is 24e420ded2d86535b487fb813b14fa59, as
  recorded in `STATUS.md` and `REVISIONS.md`. `STATUS.md` also records the audited original (c045b9bd289e06dec322ae5cc7604024
  and d29c7ab1d52c2e3bf102b13ecca8d554), matching the header of this report.

### R5. Hygiene

- This section names no company, product or AI lab. I checked it against the same list of company, product and AI-lab
  names as in Section 7.
- In this round I wrote only this section. No git write command was run, the other paper audit was not read, and
  third-party sources stayed in /tmp.

---------------------------------------------------------------------------------------------------------------------------

## Confirmation of revision 2

**Verdict: PASS.** (2026-12-08.)

- **Diff.** I ran `git diff f95166f -- paper/wat-conjecture/main.tex`. Commit f95166f holds revision 1 (`main.tex` md5
  6513adb26ac2bb355ad99d88e55bae03).
  - The diff changes one line, l. 312, in the proof of Lemma 5.2.
  - A character-level comparison shows exactly three insertions: `, since $\eps\pi/\alpha<\pi/2$,` after "and", and
    `\cup\{-i\}` after each of the two occurrences of `minus $[0,\infty)$`.
  - Together they are my two clause replacements from the re-review of revision 1, verbatim.
  - Nothing else changed. The line count is the same, and all cross-reference labels keep their numbers and pages.
- **Argument.**
  - On the rest of the sector (\(-\varepsilon<\arg w<0\) or \(\alpha\le\arg w<\alpha+\varepsilon\)) the power map takes
    arguments in \((-\varepsilon\pi/\alpha,0)\cup[\pi,\pi+\varepsilon\pi/\alpha)\).
  - That set lies in the closed lower half-plane and misses \([0,\infty)\). Since \(\varepsilon<\alpha/2\) gives
    \(\varepsilon\pi/\alpha<\pi/2\), it also misses the ray through \(-i\). So the first amended clause holds, for the
    reason stated.
  - The Cayley map \(C(s)=(s-i)/(s+i)\) is finite off \(-i\). It sends the open lower half-plane minus \(-i\) outside the
    closed disc, and \((-\infty,0)\) onto the open arc \(\mathbb T\setminus\overline I\). So the second clause holds.
  - "h is holomorphic and injective on W" is now fully justified.
  - A sampling check (200000 random choices of α, ε and points) agrees.
- **Build.** pdflatex was run three times on a /tmp copy of `main.tex`:
  - there are no errors, warnings, undefined references or overfull boxes;
  - the PDF has 12 pages, and its Author field is exactly "Curated by Paata Ivanisvili";
  - the only box messages are the three pre-existing underfull boxes in the bibliography (badness 1117, 2035 and 1242);
  - the amended clauses render correctly.
- **Reproducibility.** The text of the rebuilt PDF equals that of the committed `main.pdf`. A rebuild with the timestamp
  pinned to the committed file's creation date reproduces `main.pdf` byte for byte.
- **md5 values.** `main.tex` cca3860f5ae7031871596cc5811f6983 and `main.pdf` 899052b98d2a2cdb37ce8d7ff8375924 match the
  revision-2 values in `STATUS.md` (Status section) and in `REVISIONS.md`.
  - Bookkeeping only, not a paper issue: the header entry of `STATUS.md` ("Paper: ... revision 1", lines 17–18) still lists
    the revision-1 values. It is correctly labelled, but it could be updated to revision 2.
- **Hygiene.** This section names no company, product or AI lab. I wrote only this section, and ran only read-only git
  commands (`git diff`, `git show`).
