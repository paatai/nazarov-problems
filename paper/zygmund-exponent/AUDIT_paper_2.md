# Paper audit 2: `paper/zygmund-exponent/main.tex`

**Status: PASS WITH FIXES** (paper auditor 2, 2026-12-08). I found no gap in any proof. Eight local text changes are required:
2 mathematical (two side statements that are false as written), 3 scope (the Swiss-cheese hypotheses are dropped in the abstract,
in §1.2 and in §8), 0 citation, and 3 presentation (two summary items in §1.2 that are false as written, and one unlabelled sketch).
None of them affects a main theorem or a proof.

Audited files: `main.tex` (md5 `b7e697bcd409929077dddd796171a0be`), `main.pdf` (md5 `72d04bd96a03673a2e813dc94bc64e89`, 17 pages),
`STATUS.md`. Independence: `AUDIT_paper_1.md` was not read. I read the paper first and re-derived every result from it alone (using
[Na1] only for the results the paper quotes). Then I read `STATUS.md`, and only after that the target folder (`AUDIT.md`,
`audit_hostile.md`, `blind_statements_L2.md` and both blind reconstructions). "l." refers to lines of `main.tex` unless written "[Na1] l.".

## 1. Required fixes

### 1.1 Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | Proposition 6.5, last sentence of the statement (l. 644) | "The same holds for every $\Lambda\supset S_p+N$" asserts that $T_J$ on $L^2_\Lambda$ has at least $\lceil p/2\rceil$ eigenvalues in $[0,\mu p4^{1-p}]$. This is false for $\Lambda=\{0,1,2,\dots\}\supset S_p$. There $L^2_\Lambda$ is the Hardy space and $T_J$ is the Toeplitz operator with symbol $\chi_J$, which has no eigenvalues (Coburn's lemma). Directly: if $T_\varphi f=\lambda f$ with $\varphi$ real and $f\ne0$, then $(\varphi-\lambda)\lvert f\rvert^2$ is a real function with spectrum in the negative integers, hence $0$; since $f\ne0$ a.e., $\varphi\equiv\lambda$. The conclusion about $V$ is true for every $\Lambda\supset S_p+N$, because the proof gives $e_NW\cap V^\perp=\{0\}$. The eigenvalue count is true for $\Lambda\in\mathcal Z_R$, where $T_J-\mu I$ is Hilbert–Schmidt. This covers $\Lambda_\infty$, the only case used. | Replace "The same holds for every $\Lambda\supset S_p+N$, $N\in\Z$; for instance for $\Lambda_\infty$ and arcs of length $\frac1{12\pi ep_l}$." by "The same holds for every $\Lambda\in\cZ_R$ with $\Lambda\supset S_p+N$, $N\in\Z$ (for such $\Lambda$ the operator $T_J-\mu I$ is Hilbert--Schmidt, as in the proof of Lemma~\ref{lem:bad}, so the spectrum of $T_J$ in $[0,\frac\mu4]$ consists of eigenvalues of finite multiplicity); for instance for $\Lambda_\infty$ and arcs of length $\frac1{12\pi ep_l}$. The statement about $V$ holds for every $\Lambda\supset S_p+N$." |
| M2 | Remark 4.6, last sentence (l. 441) | "grows with exponent $1$" is false without a lower bound on $N(\mu)$. If $N(\mu)$ is bounded, Theorem 1.4 of [Na1] (with Chebyshev's inequality) gives $\log\sup=O(\log\frac1\mu)$. Corollary 4.5 gives exponent at most $1$. Exponent exactly $1$ needs $N(\mu)$ large enough to contain $S_p$: for $\mu\le\frac1{9\pi e^2}$ and $p\in(x,2x]$, $x=\frac1{3\pi e^2\mu}$, one has $S_p\subset[0,2p^2)\subset[0,8x^2]$. | Replace "grows with exponent $1$." by "grows with exponent at most $1$ (Corollary~\ref{cor:span}), and with exponent exactly $1$ if moreover $N(\mu)\ge\frac{8}{9\pi^2e^4\mu^2}$ for small $\mu$ (Proposition~\ref{prop:lower}, since $S_p\subset[0,2p^2)$)." |

### 1.2 Scope

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| S1 | Abstract (l. 46), the sentence beginning "We prove the power $1$, up to a logarithmic factor, for periodic multi-scale" | The sentence drops $\rho\le\frac1{n+1}$ and the conditions $4\mid\rho Q$, $d_1<\mu/2$, $M\ge8$ of Corollary 5.9; Definition 5.1 allows any $\rho\in(0,1)$. As written, it claims the power $1$ for every periodic multi-scale set with at most $8R/\mu$ levels, which is not proved. | Replace the sentence by: "We prove the power $1$, up to a logarithmic factor, for periodic multi-scale (``Swiss cheese'') sets with at most $n=[8R/\mu(E)]$ levels of holes of relative size at most $\frac1{n+1}$ (under mild divisibility and size conditions), uniformly in the ratio of consecutive scales, although the one-step bound gives nothing uniform for these sets." |
| S2 | §1.2, item (4) (l. 140) | The hypotheses $4\mid\rho Q$, $d_1<\mu/2$ and $M\ge8$ of Corollary 5.9 are missing. "Uniformly in $Q$" holds only on this family. | Replace "the scales decreasing by a factor $Q$), $\log C(E,\Lambda)\le$" by "the scales decreasing by a factor $Q$, with $4\mid\rho Q$, $d_1<\mu/2$ and $M\ge8$), $\log C(E,\Lambda)\le$". |
| S3 | §8: Problem 8.5 (l. 729) and "Summary of the scope" (l. 732) | The same omission. "Periodic Swiss cheese with at most $n$ levels" refers to Definition 5.1, which puts no bound on $\rho$. | In l. 732 replace "for periodic Swiss cheese with at most $n$ levels (uniformly in the ratio of scales)" by "for periodic Swiss cheese with at most $n$ levels of holes of relative size at most $\frac1{n+1}$ (uniformly in the ratio of scales)". In l. 729 replace "by Corollary~\ref{cor:Z3} it cannot be built from periodic Swiss cheese with at most $n$ levels." by "by Corollary~\ref{cor:Z3} its sets $E$ cannot be periodic Swiss cheese sets satisfying the hypotheses of that corollary." |

### 1.3 Citation

None required. All bibliographic data and every cited statement I could check are correct (§3.4). An optional precision for [Ma]
is in §2.

### 1.4 Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §1.2, item (1) (l. 130) | The hypothesis $0<\tau\le1$ of Theorem 3.1 is missing. Without it the statement is false, as Remark 3.8(1) says. For example, $f\equiv1$ has $\kappa=0$ and $\tilde\kappa^2=\gamma$, while $(A''n^2/(\tau\gamma))^{2n}\gamma<1$ for large $\tau$. | Replace "(Theorem~\ref{thm:B}). A function $f\in L^2(\T)$" by "(Theorem~\ref{thm:B}). Let $0<\tau\le1$. A function $f\in L^2(\T)$". |
| P2 | §1.2, item (5) (l. 141) | (i) "$D_1(m)\ge\exp(c_1/m)$" is stated for all $m$. It fails at $m=1$, where $D_1(1)=1<e^{c_1}$; Proposition 6.2(ii) has the range $0<m\le\frac1{9\pi e^2}$. (ii) "On arcs of length $\mu\asymp1/p$ … at least $\frac1{24\pi e\mu}$ eigenvalues": for $\mu<\frac1{24\pi ep}$ this number exceeds $p=\dim L^2_{S_p}$. So the claim is false for small implied constants and unproved for large ones. Proposition 6.5 has $\mu=\frac1{12\pi ep}$. | Replace "in particular $D_1(m)\ge\exp(c_1/m)$ with $c_1=\frac{2}{3\pi e^2}$" by "in particular $D_1(m)\ge\exp(c_1/m)$ for $0<m\le\frac1{9\pi e^2}$, with $c_1=\frac{2}{3\pi e^2}$". Replace "On arcs of length $\mu\asymp1/p$" by "On arcs of length $\mu=\frac1{12\pi ep}$". |
| P3 | Remark 3.8(2) (l. 373) | The remark asserts an alternative proof of Theorem 3.1 "with another absolute constant" (via [Na1, Lemma 3.3] and a limit $\varepsilon\to0$), but does not carry it out. `STATUS.md` lists it as a sketch; the paper does not label it. | Replace "(2) An alternative proof" by "(2) (Sketch, not used in this paper.) An alternative proof". |

## 2. Recommended changes (optional)

1. **Remark 5.10(1) (l. 594).** The proof also uses $Q\ge36$ (l. 546; the constant $\frac{72}{35}$ at l. 557), not only $Q\ge16$.
   Replace "The proof uses $Q\ge16$ only, which is automatic;" by "The proof uses only $Q\ge36$, which follows from $\rho Q\ge4$ and $\rho\le\frac19$;".
2. **Corollary 4.7(ii) (l. 449).** "In particular $E$ is not a union of at most $\exp(c\mu^{1-\beta})$ arcs" follows directly from
   Corollary 4.3. From the first half of (ii) it follows only with a smaller $c$: a union of $K$ arcs contains arcs of length
   $\ge\mu/(2K)$ of total measure $\ge\mu/2$, and $\log\frac{2K}\mu>\log K$. Replace "; in particular $E$ is not" by
   "; and, by Corollary~\ref{cor:arcs}, $E$ is not".
3. **Remarks 4.4 and 4.6 (l. 422, 441).** The dependence of Mandelbrojt's constant on $R$ is not tracked, so "$\log C\lesssim RK/\mu$"
   and "$\log C\lesssim RN/\mu$" should read "$\log C\lesssim_R K/\mu$" and "$\log C\lesssim_R N/\mu$". §1.2 writes $\exp(B(R)/\mu)$; the
   fact that $B$ depends on $\Lambda$ only through $R$ deserves one sentence. For example, after "without the logarithm \cite{Ma},
   \cite{Be}, \cite{Mi}" add: "Here $B$ depends only on $R$: otherwise finite subsets of spectra in $\cZ_R$ with larger and larger
   constants, translated far apart, would form one spectrum satisfying (a) with $\sigma=\frac12$ for which (c) fails."
   (I checked this gluing argument: the union still has at most $2(1+\sqrt{2R})\sqrt N$ elements in every window of length $N$ if the
   translations grow fast enough.)
4. **Remark 7.2, last sentence (l. 695).** (ML1) is the doubling inequality; the displayed bound is what (ML1) gives through
   Proposition 7.1(a). Replace "verifies the conclusion of (ML1), $C(E,\Lambda)\le e^{w_{A'}(\mu)}$, on periodic Swiss cheese" by
   "verifies the bound $C(E,\Lambda)\le e^{w_{A'}(\mu)}$, which (ML1) gives through Proposition~\ref{prop:implications}(a), on the
   periodic Swiss cheese sets of that corollary".
5. **[Ma] (l. 752).** The published abstract of [Be] places "a theorem of Mandelbrojt" on p. 84 of [Ma]. Whether p. 84 contains exactly
   the equivalence quoted from [Na1] in §1.1 cannot be checked without the book. Replace "Cited as in \cite{Be}, where the theorem
   quoted in \S\ref{sec:problem} is located on p.~84." by "Cited as in \cite{Be}, which refers to p.~84 for Mandelbrojt's theorem."
6. **[Zy] (l. 776).** Add the identifier "(Zbl 0032.06301)".
7. **Proof of Proposition 6.5, last sentence (l. 648), after fix M1.** State the min–max principle used for infinite $\Lambda$, e.g.
   "For $\Lambda\supset S_p+N$ use the subspace $e_NW\subset L^2_\Lambda$: it meets $V^\perp$ only in $0$, and for $\Lambda\in\cZ_R$ the
   min--max principle below the essential spectrum $\{\mu\}$ gives the eigenvalues."

## 3. Details

### 3.1 Mathematics re-derived independently

Every numbered result is VALID, apart from the two sentences in M1 and M2. The checks:

- **§2.** Lemma 2.1: $Q_F=T_F-mI$ has zero diagonal and $\lVert Q_F\rVert_{HS}^2=\sum_{r\ne0}N_\Lambda(r)\lvert\hat\chi_F(r)\rvert^2\le Rm(1-m)$. So at
  most $[4R(1-m)/m]$ eigenvalues of $Q_F$ are $\le-\frac m2$; there are none if $m\ge\frac{4R}{4R+1}$, and then $C(F,\Lambda)\le2/m$.
  Lemma 2.2: there are $n+1$ shifts and at most $n$ constraints from $V_{E_t}$. Since $E_t+kt\subset E$, this gives
  $\kappa^2=\frac{4(n+1)}\mu\int_E\lvert f\rvert^2$.
- **§3, Theorem 3.1** (Lemmas 3.2–3.7).
  - Step 0: measurable choice (countably many values on Borel sets; $\kappa_1\downarrow\kappa$).
  - Step 1: Theorem 1.4 of [Na1] on each component arc of $\{\lvert q_a\rvert<\eta^n\}$, with $\eta=\pi\delta/(16e)$, gives components
    of length $<\delta$.
  - Step 2: the frequencies fall into at most $n$ classes $J+\frac1t\mathbb Z$. The second inequality of [Na1, Lemma 2.1] gives
    $\int_{\tau/2}^{\tau}\sum_{k\ne0}\chi_G(k/t)\,dt\le\tau^2\mu(G)$.
  - Step 3: covering argument with gaps $\ge2\delta/\tau$, using an infimum (no closedness is needed).
  - Lemma 3.4: $t_0$ avoids a set of measure $\le\tau/4$. Root projection gives $\lvert z-\zeta\rvert\le\frac2{1+r}\lvert z-z_j\rvert$, hence
    $\lvert P\rvert\le2^d\lvert q\rvert$ and $\mathrm{dist}(\lambda,\Pi_j)\ge\frac\delta\tau\theta_\tau$. Also $K_1(n)\le(333n(n+1))^n$, since $384e/\pi=332.26$.
  - Lemma 3.5 is [Na1, Lemma 3.2], checked in the source.
  - Lemma 3.6: $\lvert m-\lambda_j\rvert\le\frac3\tau\theta_\tau$.
  - Lemma 3.7: finite differences with error $\le2\pi rh$, Chebyshev, and the quasi-polynomial Turán constants $316$ and $632$
    ($8(n+1)^2(4n+5)\le632\cdot4^n$).
  - Final constant: $1941504e=5{,}277{,}555<A''=5.3\cdot10^6$.
- **Remark 3.3.** Bernstein–Walsh ([Ra, Thm 5.5.7]) with the Green function of the complement of an arc of normalized length $\ell$.
  Its maximum on $\mathbb T$ is $\log\cot\frac{\pi\ell}4$, attained at the point opposite the midpoint (explicit conformal map; checked
  numerically). Hence $\mu(F)\le\frac4\pi\arctan\frac\delta{4e}<\delta$ ($=0.117\,\delta$), so [Na1] l. 3138–3140 is correct.
  Remark 3.8(1): $\tau\le1$ cannot be dropped (example in P1). Remark 3.8(3): the slips at [Na1] l. 3314, 3323, 3403 and 4003 are as described.
- **§4.**
  - Theorem 4.1: $(C_\tau)$ gives the shift step for all $t<\tau$, then Theorem 3.1 with $\gamma=\mu$.
  - Lemma 4.2: $\tau_E\ge\mu/(2Kn)$ for $K$ arcs.
  - Corollary 4.3: $2KA''n^3/\mu^2\le A_1KR^3/\mu^5$ with $A_1=1024A''$.
  - Corollary 4.5: $\lvert f\rvert^2$ is a real trigonometric polynomial of degree $\le N$, so every sublevel set has at most $N$
    components; then the bathtub comparison applies, with constant $\lvert f\rvert$ treated separately.
  - Corollary 4.7: the worst factor is $\frac{32R}\mu c=\frac12$.
- **§5.**
  - Lemma 5.2 holds.
  - Proposition 5.3: for $\rho=\frac1{n+1}$, $\bigcap_{k\le n}(E-k\,d_L/(n+1))=\emptyset$, which forces $\tau_{E'}\le d_L/(n+1)$.
  - Lemma 5.4: lattice shifts $t\in d_{j+1}\mathbb Z$ leave levels $>j$ invariant. With $\frac12+\frac98\cdot\frac{128}{119}=1.71008<1.711$ this
    gives $\mu(E_t)\ge0.572\mu>\mu/2$.
  - Lemma 5.5: reflecting the roots of $q$ into the disc gives $\lvert P(w^K)\rvert\le(2K)^d\lvert q(w)\rvert$; $K=4$ gives $8^n$, squared $64^n$.
  - Lemma 5.6: (a) with at most $n$ frequencies (recurrence of order $\le n$ along a progression); (b) the residues avoid the hole
    block. Remark 5.7 correctly records the counterexample with $n+1$ frequencies.
  - Theorem 5.8:
    - holes are filled coarse to fine with jump $T_j=\rho d_j$ (Claims 1 and 2);
    - the recursion is $S_j\le(1+n(n+1))S_{j-1}+(n+1)64^n\kappa^2$;
    - $\lvert C_L\rvert\ge Md_1-\frac{72}{35}d_1$ uses $Q\ge36$;
    - $M\ge3$ suffices as stated, since only $\lvert C_L\rvert>0$ and $Md_1\le1$ (no wrap-around) are used.
  - Corollary 5.9: $\ell\ge0.742Md_1\ge\frac8{11}\mu$, then Corollary 4.3 on $C_L$; the constants check.
  - Remark 5.10:
    - (2): $b=8R(1+\frac1n)^L/n<1$ since $n\ge22R>8eR$, $\mu\in(\frac{8R}{n+1},\frac{8R}n]$, and $d_1\le e\mu/8$;
    - (3): Bertrand;
    - (4): $\mu$ does not depend on $Q$, so $\tau_E\to0$ at exactly fixed $\mu$.
- **§6.**
  - Lemma 6.1 holds.
  - Proposition 6.2: vanishing-moment test vector and constants; (ii) via Bertrand.
  - Proposition 6.3: differences inside a block are separated from differences between blocks, so $R(\Lambda_\infty)=1$; $p_1$ is odd.
  - Remark 6.4: Hadamard ratio $q$ gives at most $1+\log_q(N+1)$ elements per window. For harmonic-analysis Sidon sets, Rudin's
    $\sqrt p$ bound gives $O(\log N)$ per window.
  - Proposition 6.5 (apart from M1): min–max on the $p$-dimensional space, $(\frac p{12m})^m\le4^{-m}$, $p\le4^{p-2}$.
  - Remark 6.6 (Cauchy interlacing) and Remark 6.7 hold.
- **§7.** Proposition 7.1(a) is a geometric sum. Proposition 7.1(b) uses backward comparison: $m_k\le2m_{k-1}$ gives
  $d(m_k)\le2^{1+\alpha}(m_k-m_{k-1})$, the sum is at most an integral of the decreasing $F$, and
  $1+\frac{2^{1+\alpha}}{1+\alpha}\le\frac{2^{2+\alpha}}{1+\alpha}$; only $A\ge1$ is needed. Remark 7.2 holds in both directions; Remark 7.3 holds.
- **§1 and §8.**
  - §1.1: $\exp(B\mu^{-\beta})$ on $\{\lvert f\rvert<e^{-\lambda}\lVert f\rVert\}$ gives $\mu\le(B/2\lambda)^{1/\beta}$, hence $\log^s(1+1/\lvert f\rvert)\in L^1$ for $s<1/\beta$.
  - §1.3 is an explanation consistent with Corollary 4.7.
  - Problems 8.1–8.5 are posed as problems, and the heuristic in Problem 8.4 is labelled.

### 3.2 Items beyond the verified list (`STATUS.md`)

| Item | Verdict |
|---|---|
| Corollary 4.7 | Proved (optional wording, §2 item 2). |
| Proposition 6.3 | Proved. |
| Proposition 7.1(b), new proof (backward comparison, constant $2^{2+\alpha}$) | Proved; it also removes the condition $AR/\mu\ge4$ of the earlier proof. |
| Remark 3.3 (Green function, $\frac4\pi\arctan\frac\delta{4e}$) | Proved. |
| Remark 6.4 (Hadamard count; Rudin route, $O(\log N)$) | Proved (from [Ru]). |
| Remark 5.10(1), (2), (4) | Proved; (1) has the "$Q\ge16$ only" slip (optional, §2 item 1). |
| Theorem 5.8, intermediate constant | Proved. |
| Proposition 5.3, lower bounds | Proved. |
| Remark 3.8(1), (2) | (1) proved; (2) is a sketch without a label: fix P3. |
| Proposition 6.5, extension to $\Lambda\supset S_p+N$ | False as stated for general $\Lambda$; true for $\Lambda\in\mathcal Z_R$ and for the statement about $V$: fix M1. |
| §1.1, $\log^s$ integrability for $s<1/\beta$ | Proved. |
| Remark 4.6, last sentence | False as stated (no lower bound on $N(\mu)$): fix M2. |
| Remark 7.2 | Proved (optional wording, §2 item 4). |

### 3.3 Hostile-audit fixes

All are applied.
- "Sidon" means $B_2$ ($R=1$) throughout: defined at the start of §6, and Remark 6.4 contrasts it with harmonic-analysis Sidon sets.
- The arc case is credited to Mandelbrojt and to Belov and Mikheev in §1.2 ("We do not claim the case of arcs"), Remark 4.4 and §1.4.
- [Na1] l. 3138–3140 is not called wrong: Remark 3.3 proves the statement correct by Bernstein–Walsh, and l. 3138–3140 are cited only there.
- Also applied:
  - $p_1$ odd in Proposition 6.3;
  - the slips at [Na1] l. 3403 and 4003;
  - $R\ge1$ as a standing assumption (l. 123);
  - Lemma 5.6(a) with at most $n$ frequencies, with Remark 5.7 (the level-2 blind reconstruction fix);
  - the full hypotheses of Theorem 5.8 in §5. They are not in the abstract or the summaries: fixes S1–S3.

### 3.4 Citations

All 13 entries checked. DOI metadata (authors, title, journal, volume, issue, pages, year) were re-fetched on 2026-12-08 and match the
bibliography. Sources were downloaded to `/tmp` only.

| Key | Bibliographic data | Cited statement |
|---|---|---|
| [Be] | DOI 10.1070/SM1976v028n03ABEH001659 matches (Math. USSR-Sb. 28 (1976), no. 3, 389–419). | Its abstract presents a new proof of "a theorem of Mandelbrojt (… ONTI, Leningrad–Moscow, 1937, p. 84)" and of generalizations. This supports the credit in §1.2 and §1.4 and the locator in [Ma]. |
| [ET] | DOI 10.1112/jlms/s1-16.4.212 matches. | Source of the sets $S_p$ (classical). |
| [Iv] | Companion paper `paper/rademacher-exponent/main.tex`, with the same author line. | Its abstract matches Remark 6.7 (power $6\to4$ via an $O(\log\frac2\mu)$ spectral subspace). |
| [LW] | DOI 10.1016/0022-247X(80)90241-3 matches. | Eigenvalue asymptotics on the real line, as Remark 6.6 says. |
| [Ma] | ONTI, Leningrad–Moscow, 1937; consistent with [Be]. The book was not inspected, as `STATUS.md` states. | p. 84 as in [Be] (optional precision, §2 item 5). |
| [Mi] | DOI 10.1070/SM1975v027n04ABEH002525 matches. | Cited as "see also". |
| [Na1] | Zbl 0822.42001; archived source = `data/pdf/arch_paper.tex`. | Every quotation and line reference checked in the source, including Theorems 1.4, 1.5, Lemma 2.1 (second inequality), Lemmas 3.2, 3.3, Corollary 3.5 (l. 3862–3866), Theorem 3.6, Corollary 3.7, the class EP (l. 2916–2926, 3795–3804), l. 3138–3140, 3697–3718, 3754–3776, 3911–4073, 4180–4211, §4.3 (l. 5326–5362), and the slips. |
| [Na2] | Archived `logp.tex` (the URL in the bibliography). | l. 44–52 (the bounds for $\beta^*$; $\frac4p+\varepsilon$ for $\Lambda(p)$ difference sets); the name "Mandelbrojt–Belov–Miheev theorem". |
| [NNS] | DOI 10.1090/S1061-0022-2014-01300-3 matches; arXiv:1301.0529. | Theorem 1.1 with the power $6$; exceptional subspace of dimension of order $\log^2\frac2\mu$. |
| [Ra] | DOI 10.1017/CBO9780511623776 matches. | Bernstein's lemma, Thm 5.5.7. |
| [Ru] | DOI 10.1512/iumj.1960.9.59013 matches. | $\lVert f\rVert_p\le C\sqrt p\lVert f\rVert_2$ for Sidon sets (Remark 6.4). |
| [Sa] | DOI 10.1007/s00220-023-04752-3 matches; arXiv:2101.06985. | Theorem 4.3 / Appendix A: Nazarov's $\frac4p+\varepsilon$ for $D\Lambda\in\Lambda(p)$, citing [Na2] dated 1995. |
| [Zy] | Ann. Soc. Polon. Math. 21 (1948), 52–69, matches Zbl 0032.06301. | Zygmund's theorem as recalled in [Na1]. |

### 3.5 Scope

The paper says throughout that it is a partial answer:
- the abstract: "This paper is a partial answer: it does not determine $\beta^*$"; "Whether $\beta^*<2$ remains open";
- the "Scope" paragraph in §1.1, the §8 summary and Problem 8.1.

Nowhere does it claim $\beta^*<2$ or the power $1$ for general sets. The novelty language ("As far as we can tell, the bounds for
$K\ge2$ arcs, for spectra of bounded span, and for Swiss-cheese sets are new"; the arc case is not claimed; Theorem 3.1 is presented
as Nazarov's estimate with a complete proof) matches the literature section of the hostile audit. The only scope defects are S1–S3.

### 3.6 Hygiene

- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The PDF Author field is "Curated by Paata Ivanisvili", and the
  creator and producer fields are blank. There is no affiliation, address or e-mail. [Iv] uses the same author line.
- **Acknowledgment.** The acknowledgment (l. 734–735) matches the prescribed sentence exactly. I found no other company, AI-lab or
  product names in `main.tex`, in the extracted text of `main.pdf`, or in `STATUS.md`.
- **Build.** A clean copy in `/tmp`, three pdflatex passes: 17 pages, no warnings, no undefined references or citations.
- **md5.** Both values in `STATUS.md` match the files. The paper directory holds no auxiliary build files.
- **Paper's own script.** `code/check_constants.py`, rerun in a `/tmp` copy, gives "25 checks, 0 failed". Its output is identical to
  the saved `check_constants_output.txt`.

### 3.7 Numerical spot checks (evidence only)

The scripts are `code_audit2/checks_a.py` and `code_audit2/checks_b.py` (single-threaded; outputs in `checks_a.out` and
`checks_b.out`). All checks pass.

- Lemma 6.1: $R(S_p)=1$ and gaps $\ge p+1$ for odd primes $p\le59$.
- Proposition 6.2(i): checked by exact eigenvalues for $p\in\{3,5,7,11,13\}$ ($\log C$ far above the bound, e.g. $15.40$ vs $7.55$ at $p=3$).
- Proposition 6.5: the counts $\ge\lceil p/2\rceil$ hold for $p=3,5,7,11$.
- Proposition 6.3: $R=1$ on the first two blocks ($p_1=3$: block sizes $3,127$; $p_1=5$: $5,337$).
- Inequalities on random samples (maximum observed ratio, which must be $\le1$): root projection (Lemma 3.4) $1.000$; root reflection
  (Lemma 5.5) $0.704$; Lemma 4.2 $1.000$. The bathtub component count (Corollary 4.5) had no violations.
- Swiss cheese on exact grid models:
  - Lemma 5.4: $\min\mu(E_t)/\mu\in\{0.648,0.630,0.700,0.733\}$ over four parameter sets, all $\ge0.572$;
  - Proposition 5.3: the intersection is empty for $(n,Q)=(3,16),(5,24),(4,40)$;
  - Theorem 5.8: Claims 1 and 2 and $C_L\subset A_L$ hold on five parameter sets. The bound
    $\lvert C_L\rvert\ge Md_1-\frac{72}{35}d_1$ holds for $Q=36,48$ and fails for $Q=16$ ($2d_1(1+\frac1{16})=2.125\,d_1>\frac{72}{35}d_1$). This is
    expected, because in the paper $Q\ge36$ is automatic; it shows that $Q\ge36$ is really used (optional item 1 in §2);
  - Lemma 5.6(b): exhaustive for $n\le8$, $Q<80$, with no violations.
- Remark 3.3: the maximum of the Green function on $\mathbb T$ equals $\log\cot\frac{\pi\ell}4$ for $\ell\in\{0.01,0.05,0.2,0.5,0.9\}$.
- Constants of §3 and §5 recomputed; Proposition 7.1(b) recursion against the stated bound (maximum ratio $0.43$).

### 3.8 Comparison with the verified scope

The verified claims Z1–Z6 (`AUDIT.md`: hostile audit plus blind reconstructions at levels 1 and 2) correspond to the paper as follows:

| Claim | In the paper |
|---|---|
| Z1 | Theorems 3.1 and 4.1, with $A''=5.3\cdot10^6$. |
| Z2 | Corollaries 4.3 and 4.5: $\tau=\mu/(2Kn)$, bathtub. The paper's $A_1=1024A''$ is smaller than the constructor's $32768A''$ and is derived correctly. |
| Z3 | Theorem 5.8 and Corollary 5.9, under $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $d_1<\mu/2$, $M\ge8$, $L\le n$, with the same final constant. Level 2 found $Q\ge16n^2$ unnecessary, and the paper drops it. The paper's Theorem 5.8 takes $M\ge3$, a slight extension that I checked in §3.1. |
| Z4 | Proposition 6.2. |
| Z5 | Proposition 6.5 (apart from the extension sentence, M1). |
| Z6 | Proposition 7.1. |

I found no discrepancy in substance between the paper and the verified scope. The problems found here concern only items beyond the
verified list (M1, M2, P3) and the summaries of verified results (S1–S3, P1, P2).

## Re-review of revision 1

**Verdict: PASS.** No required fix remains. (Paper auditor 2, 2026-12-08, same rules as above; `AUDIT_paper_1.md` still not read.
I read `REVISIONS.md`, `STATUS.md` and the revised paper.)

Revised files: `main.tex` (md5 `60eaa1b059091b4321d0d8a51df759d4`) and `main.pdf` (md5 `a8f26972a21a278c1b62cb75ee8d7938`, 18 pp.).
I compared them with my `/tmp` copy of revision 0 (md5 `b7e697bcd409929077dddd796171a0be`). Both versions have 780 lines, and exactly
19 lines differ: l. 46, 107, 130, 140, 141, 145, 148, 152, 373, 441, 449, 594, 644, 648, 695, 729, 732, 752 and 776. This is exactly the
list in `REVISIONS.md`. No environment was added or removed (172 begin/end lines in both versions), so the numbering is unchanged.

### My eight required fixes

| Fix | Location | Revision 1 | Check |
|---|---|---|---|
| M1 | Proposition 6.5: statement (l. 644) and proof (l. 648) | The bound for $\dim V$ is stated for every $\Lambda\supset S_p+N$. The eigenvalue count is stated only if moreover $\Lambda\in\mathcal Z_R$ for some $R$, i.e. $R(\Lambda)<\infty$, with my parenthesis ($T_J-\mu I$ Hilbert–Schmidt, so the spectrum in $[0,\frac\mu4]$ consists of eigenvalues of finite multiplicity). The proof adds that for $R(\Lambda)<\infty$ the spectrum of $T_J$ in $[0,\mu)$ consists of eigenvalues of finite multiplicity, so the min–max principle applies there. | Correct. The Hardy-space counterexample ($\Lambda=\{0,1,2,\dots\}$, $R=\infty$) is excluded, and $\Lambda_\infty$ ($R=1$) is still covered. |
| M2 | Remark 4.6, last sentence (l. 441) | "grows with exponent at most $1$ (Corollary 4.5), and with exponent exactly $1$ if moreover $N(\mu)\ge\frac{8}{9\pi^2e^4\mu^2}$ for small $\mu$", with the reason, plus the new sentence "Some lower bound on $N(\mu)$ is needed: …". | Correct, and I checked the threshold. In the proof of Proposition 6.2(ii) with $m=\mu\le\frac1{9\pi e^2}$, $x=\frac1{3\pi e^2\mu}$ and $p\le2x$, one has $S_p\subset[0,2p^2)\subset[0,8x^2]=[0,\frac{8}{9\pi^2e^4\mu^2}]$, and $\ell_p\ge\mu$. So the supremum is at least $C(J_p,S_p)\ge e^{c_1/\mu}$ with $S_p\in\mathcal Z_1$. Since $\frac{8}{9\pi^2e^4}\approx0.0017<1$, the bound is $<\mu^{-2}$, as stated. The upper bound is Corollary 4.5 with $\log N(\mu)=\mu^{-o(1)}$. |
| S1 | Abstract (l. 46) | "for a family of periodic multi-scale (``Swiss cheese'') sets with at most $n=[8R/\mu(E)]$ levels of holes of relative size at most $\frac1{n+1}$ (under mild divisibility and size conditions), uniformly in the ratio of consecutive scales; for holes of relative size exactly $\frac1{n+1}$ the one-step bound gives nothing uniform for these sets." | Correct. The last clause is now limited to $\rho=\frac1{n+1}$, where Proposition 5.3 applies, which is more accurate than before. |
| S2 | §1.2, item (4) (l. 140) | "under the side conditions $4\mid\rho Q$, $d_1<\mu/2$ and $M\ge8$ of Theorem 5.8 and Corollary 5.9" | Correct. Taken together these are the hypotheses of Corollary 5.9; $M\ge8$ comes from the corollary. |
| S3 | Problem 8.5 (l. 729); §8 "Summary of the scope" (l. 732) | Both now name the Swiss-cheese sets of Corollary 5.9 with the full hypotheses (at most $n$ levels, $\rho\le\frac1{n+1}$, $4\mid\rho Q$, $d_1<\mu/2$, $M\ge8$). | Correct. |
| P1 | §1.2, item (1) (l. 130) | "Let $n\ge1$ and $0<\tau\le1$." and "on a set $G$ of measure $\gamma>0$". | Correct; matches the hypotheses of Theorem 3.1. |
| P2 | §1.2, item (5) (l. 141) | "for $0<m\le\frac1{9\pi e^2}$" and "On arcs of length $\mu=\frac1{12\pi ep}$". | Correct; matches Propositions 6.2(ii) and 6.5. |
| P3 | Remark 3.8(2) (l. 373) | Begins "(Sketch, not used in this paper.)". The last sentence is shortened to "This route gives Theorem 3.1 with another absolute constant." | Correct; the sketch is now labelled. |

### Other changes

None introduces an error.
- **Scope consistency.** l. 145 ("for the Swiss-cheese sets of Corollary 5.9 are new"), l. 152 (end of §1.3), Remark 7.2 (l. 695),
  Problem 8.5 and the §8 summary all name the family of Corollary 5.9 and list its hypotheses correctly.
- **Remark 7.2 (l. 695).** "verifies the bound $C(E,\Lambda)\le e^{w_{A'}(\mu)}$, which (ML1) gives through Proposition 7.1(a), on the
  periodic Swiss-cheese sets of that corollary (…)". This is correct: the bound of Corollary 5.9 has this form with an absolute $A'$,
  since $R\ge1$ and $R/\mu\ge1$.
- **[Ma] (l. 752).** "whose abstract refers to a theorem of Mandelbrojt on p. 84 of this book". This is exactly what the abstract of
  [Be] supports.
- **Content-neutral items, each checked:**
  - l. 107, the note "[the source prints $[0,\mathbb N]$ here]": verified at [Na1] l. 5356–5357.
  - l. 148, "l. 4088–4095": verified. The quoted passage runs from "Unfortunately" at [Na1] l. 4088 to "$\nu>\frac{\mu(E)}{2n}$." at
    l. 4095; the old start, l. 4087, was off by one.
  - l. 441, "the proof of Theorem 3.6 (§1.3), $\log C\lesssim R^2\mu^{-2}\log\frac R\mu$": correct, and more accurate than before.
    Theorem 3.6 as stated gives $\mu^{-2-\varepsilon}$; its proof, which is Proposition 7.1(b) with $\alpha=1$, $c=\frac1{32}$, gives this bound.
  - l. 449, Corollary 4.7(ii) "and, by Corollary 4.3,": correct. With $c=1/(64R)$, Corollary 4.3 gives
    $\log C\le\frac14\mu^{-\beta}+O(\frac R\mu\log\frac R\mu)$.
  - l. 594, Remark 5.10(1) "only $Q\ge36$, which follows from $\rho Q\ge4$ and $\rho\le\frac19$": correct (l. 546).
  - l. 776, [Zy] "(Zbl 0032.06301)": correct.
- **Nothing else changed.** Apart from the extension clause of Proposition 6.5 and the justification in Corollary 4.7(ii), no theorem,
  lemma, corollary or constant changed. The 19 changed lines contain no displayed formula. The title, the author line and the
  acknowledgment line are untouched.

### Build, hygiene and md5

- **Build.** A `/tmp` copy, three pdflatex passes, exit code 0. The log has no warnings, no undefined references or citations, no
  overfull or underfull boxes and no rerun request. The PDF has 18 pages, and its text has no "??".
- **Committed PDF.** The committed `main.pdf` has the same size as my build (507673 bytes) and the same extracted text, so it is the build
  of the current `main.tex`.
- **md5.** `main.tex` `60eaa1b059091b4321d0d8a51df759d4` and `main.pdf` `a8f26972a21a278c1b62cb75ee8d7938` match `STATUS.md`.
- **Metadata and names.** The PDF Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty. No company or AI-lab names
  were introduced.
- **Code.** `code/` is unchanged: same md5 as in my first audit, where it gave "25 checks, 0 failed".

### Optional (not required)

- **Remark 4.6, last sentence.** "Theorem 1.4 of [Na1] gives $\log C(E,\Lambda)=O(\log\frac1\mu)$" leaves the Chebyshev step implicit,
  since Theorem 1.4 bounds the supremum. "Theorem 1.4 of [Na1], with Chebyshev's inequality as in the proof of Lemma 3.7(b), gives"
  would be exact. The sentence is true as written.
