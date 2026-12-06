# Audit of `paper/lp-boundary/main.tex` (auditor 1, independent hostile referee)

**Verdict: PASS WITH MINOR REVISIONS.**

I found no mathematical error. Two attribution sentences must be reworded (R1 and R2 below). Everything else is optional.

Line numbers refer to the current `main.tex` (86004 bytes, last modified 2026-12-06 13:23 UTC). The printed numbering used below comes from the compiled `main.aux`: Lemma 3.1 is the Green function lemma, Remark 3.7 is the degree-weights remark, Remark 4.2 is the K4 remark, and Section 7 contains Lemmas 7.1–7.6, Proposition 7.7, Theorem 7.8, Lemmas 7.9–7.11, Theorem 7.12 and Corollary 7.13.

## Required revisions

**R1. Line 437 (introduction of Section 7).**
The text reads: "At $p=2$, Theorem~\ref{thm:A} gives $\E\tau_2(\epsilon)\le4n^3D\LK$, and, for connected $G$, … (Corollary~\ref{cor:F3}). Thus, at $p=2$, the logarithmic factor in~\cite[Theorem~1.3(b)]{GPZ} … can be removed".

- This credits the bound $4n^3D\LK$ to Theorem A. Theorem A alone gives $2n\Tr(\cG)\LK\le2n^4\LK$.
- $2n^4\LK$ removes the logarithm only from the $N^{\beta_2}=N^4$ bound of [GPZ, Theorem 1.2] at $p=2$.
- At $p=2$, [GPZ, Theorem 1.3(b)] reads $\E\tau_2(\epsilon)\le C_2N^3D_G\log(N/\epsilon)$, since $F_*(N,2,D)^{-1}=N^3D$. Removing that logarithm needs the trace bound $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$ from Lemma 3.1(c), which is Corollary 7.13(a).

Suggested replacement:

> At $p=2$, Theorem~\ref{thm:A} combined with the trace bound $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$ gives $\E\tau_2(\epsilon)\le4n^3D\LK$, and, for connected $G$, $\E\tau_2(\epsilon)\le4|V|^3D_G\LK$ and $\E\tau_2(\epsilon)\le4n|E|\Diam(G)\LK$ (Corollary~\ref{cor:F3}). Thus, by Corollary~\ref{cor:F3}, at $p=2$ the logarithmic factor in~\cite[Theorem~1.3(b)]{GPZ}, discussed in~\cite[Remark~5.6]{GPZ}, can be removed, and …

**R2. Line 48 (abstract, sentence about Section 7).**
The text reads: "In a separate section we use the energy method, with all graph parameters taken over the interior, to show that $\E\tau_p(\epsilon)\le C_pn^{\beta_p}\log\frac{2n}\epsilon$ for $p\ge2$, uniformly in the boundary, and that $\E\tau_2(\epsilon)\le4n^3D\LK$".

- This attributes the second bound to the energy method. It is in fact Corollary 7.13(a): the Green-function bound of Theorem A plus the trace bound above.
- Suggested replacement for the end of the sentence: "… uniformly in the boundary; there we also deduce from the $p=2$ bound and a trace estimate for $\cG$ that $\E\tau_2(\epsilon)\le4n^3D\LK$, where $D\ge1$ is …".

I checked every place where this attribution matters. [GPZ, Theorem 1.3(b)] is mentioned only at lines 104 (a verbatim quotation) and 437. The other places that state or compare these bounds are correct: line 120, Remark 3.6 (line 319), Section 1.4 (line 160), line 695 and Problem 9.3 (line 784).

## Optional suggestions

- **O1. Line 699.** The phrase "far below the bound of Theorem~\ref{thm:T4} on this graph" is not meaningful as stated, because $C_p$ in Theorem 7.12 is not explicit.
  - On $K_m$ with one boundary edge, $n=m$, $D=m-1$ and $\theta_3=0$, so the bound has order $m^3(1+\log m)$. The observed values $\E\tau_3(\frac12)\approx1.3$–$1.9\,m^2$ have order $m^2$.
  - Suggested wording: "of order $m^2$, well below the order $m^3\log m$ of the bound of Theorem~\ref{thm:T4}".
- **O2. Line 65.** [GPZ, Fact 1.1] covers only $1<p<\infty$. For the $p=\infty$ dynamics, the convergence statement is [ANP, (10)].
  - Both [ANP, Fact 1.6] and [GPZ, Fact 1.1] are stated for connected graphs, while the standing assumption at line 57 allows disconnected $G$. A phrase such as "applied to each component of $G$ that meets $I$" would close this.
  - No proof uses the convergence.
- **O3. Lines 818–821 (GPZ entry).** The entry uses the arXiv listing title. I checked the abstract page today: the listing still carries that title, v1 is dated 5 Dec 2025 and v2 is dated 3 Nov 2026.
  - The v2 PDF, from which all quotations are taken, is titled "Sharp polynomial convergence rates for $\ell^p$-relaxation on graphs with boundary".
  - Adding "(version 2 is titled …)" would help readers find the quoted text.
- **O4. Line 166.** "Section~\ref{sec:energy} proves further bounds for $p\ge2$ by the energy method" does not cover Corollary 7.13, which is deduced from Theorem A. A possible addition: "…, and records consequences of Theorem~\ref{thm:A} at $p=2$ in terms of interior parameters".
- **O5 (cosmetic).** The scaffolding comments at lines 47, 49, 165, 167, 420 and 700 do not affect the PDF. They may be deleted before the source is posted. Section 7 itself should stay.

## 1. Scope and method

- I read `targets/ROLES.md` first and followed its rules. I ran no git write command.
- In the repository I wrote only this file. All scratch work is in `/tmp/audP1`: the compiled copy, re-runs of the code, the ANP and GPZ texts, and my own check scripts.
- I did not read any second audit of this paper. A repository-wide search for the GPZ arXiv number printed one incidental line from the companion paper's audit files (`paper/lp-consensus`). I did not open that file, and it played no role.
- Sources:
  - ANP: arXiv:2508.19411, TeX at `data/src/P142/main.tex`, compiled in `/tmp`.
  - GPZ: arXiv:2512.05424v2, e-print source and compiled PDF (49 pages).
  - EPP: arXiv e-print of the journal version.
  - The record: `targets/lp-boundary/AUDIT.md`.
- I read the whole manuscript line by line, including Section 7 and the numerics.

## 2. Mathematics (line by line)

**Sections 1–2.**
- Remark 1.1 (lines 88–90): the coupon-collector argument against the literal reading for $\epsilon$ near 1 is correct.
- Lemmas 2.1–2.3 are correct. The variational proof of uniqueness in Lemma 2.2 uses only the standing assumption, not connectivity of $G$.

**Section 3 (Theorem A).**
- Lemma 3.1:
  - (a) follows from the strong Markov property.
  - (b) $\cG=L_I^{-1}D_I$, and $(L_I^{-1})_{vv}=\rho(v)$ by Cauchy–Schwarz in $\langle\cdot,\cdot\rangle_{L_I}$.
  - (c) gives $\cG(v,v)\le1+d_I(v)$ if $k_v\ge1$, and $\cG(v,v)\le d_I(v)\dist(v,B)$ otherwise.
  - (d) gives $\Tr\cG\le n^3$ and $t_B\le\Tr\cG\le nt_B$.
- Lemma 3.2 is correct.
- Upper bound:
  - Step 1: domination $|e_t|\le G_t$ by linearity and monotonicity.
  - Step 2: the potential $M_t=\sum\cG(v,v)G_t(v)$ has drift $\ge\max_IG_t/n$. The stopped process $N_t=M_{t\wedge T}+(t\wedge T)/(2n)$ is a supermartingale, and monotone convergence gives $\E T(\frac12)\le2n\Tr\cG$.
  - Step 3: the restart through a fresh update sequence (Lemma 2.3(e)) gives $\E T(2^{-k})\le k\,\E T(\frac12)$, with $K=\LK$.
- Lower bound:
  - Proposition 3.3 reproves the converse of [GPZ, Prop. 1.6]: $a(x)=n\E_x\tau_B$, the Markov-property inequality, and the sum-to-integral step.
  - Lemma 3.4 (cut edge) and Lemma 3.5 (lollipop) are correct. With $m=\lceil n/2\rceil$ and $L=\lfloor n/2\rfloor$, $t_B\ge n^3/8$, which gives $\frac{1-\epsilon}{16}n^4$.
  - The factor 64 at line 316 is correct: $2n^4$ against $n^4/32$.
- Remarks:
  - Remark 3.6, spider: $t_B=k^2$, $\cG(u_i,u_i)=2i$ for $i<k$ and $k$ for $i=k$, $\Tr\cG=nk$, and the ratio is $j/2$. All correct.
  - Remark 3.7: the degree-weighted potential $M'_t$ gives $2n^2(\sum_v\deg v)\LK=2n^2(2|E_I|+|\partial E|)\LK$, using $\cG(v,v)\le n\deg(v)$. Correct.

**Section 4 (Theorem B).**
- The hypothesis is the degree in $G$, boundary neighbours included (lines 123 and 129). The proof (line 337) is correct: all dynamics coincide pathwise by Lemma 2.1(d), and $h$ is common to all $p$.
- The citation [ANP, Fact 1.6] is needed there for uniqueness at $p=\infty$, because Lemma 2.2 covers only $p<\infty$.
- Lemma 4.1 ($\Tr\cG\le n^2$) is correct.
- Remark 4.2 correctly shows that the reading "at most two interior neighbours" fails for $1<p<2$. The $K_4$ instance is the ANP example up to $f\mapsto1-f$, and [GPZ, Prop. 4.4] gives $\tau_p(\epsilon)\ge c_p\epsilon^{-(2-p)/(p-1)}$ for every update sequence; this exceeds $16\LK$ for small $\epsilon$. I confirmed this numerically (Section 8 of this report).

**Section 5 (Theorem C).**
- Lemma 5.1 (concavity bounds) is correct.
- The proof is correct:
  - $L\psi=\mu\psi$ for the sine mode, and $Z_t=(1-\mu/n)^{-t}Y_t$ is a martingale.
  - $Y_t\ge nM_t/24$, using $\sum m_x^2\ge n^3/12$ and $4n^2\ge(n+1)^2$.
  - Second-moment bound $\E[(Z_{t+1}-Z_t)^2\mid\cF_t]\le\eta Z_t^2$ with $\eta=48\pi\mu/(n^2(n+1))$, using $(1-\mu/n)^{-2}\le16/9$.
  - $\eta t_\epsilon<48\pi/1510<1/10$, and Chebyshev gives $4(e^{0.1}-1)<0.43$.
  - $-\log(1-x)\le\frac43x$ on $[0,\frac14]$, and $3/(2\pi^2)\ge1/7$, $0.57/7\ge1/13$.
  - The upper bound uses $\Tr\cG=n(n+2)/3$.
- $n\ge33$ is exactly the condition for the range of $\epsilon$ to be nonempty (line 138).
- Side remark, no change needed: the restriction $\epsilon\le\frac14$ is not used in the proof ($\Lambda\ge0$ suffices). The stated range is correct.
- Corollary 5.2 (a) and (b) are correct.
- Line 344 correctly identifies the instance with the segment of [ANP, Theorem 1.7].

**Section 6 (Theorem D).**
- The restart is correct: $\sigma_{k+1}\le\sigma_k+T'_k$ by monotone coupling from $h+2^{-k}\1_I$ with fresh updates, and $\E T'_k=S^+(2^{-k})$.
- The constant $\frac4{\log2}C_p$ is correct, since $K\le2\log_2\frac1\epsilon$ for $\epsilon\le\frac12$.
- Remark 6.2 (a)–(c) is correct.

**Section 7. All results are correct, including the constants.**
- Lemma 7.1 has a self-contained compactness proof: homogeneity, positivity of $Q$ on the unit circle, and the limits $p-1$ and $p(p-1)/2$ as $y\to x$. So the paper does not rely on the unrefereed GPZ Claims 3.4 and 3.5.
- Lemma 7.2 (a)–(c) is correct.
- Lemma 7.3: $\mathcal D(a,b)\le2p$ on $[-1,1]^2$, the convexity trick for the boundary edges, and $|\Psi_v'(x)-\Psi_v'(y)|\le2p\,d_I(v)$ give the total $2p|E_I|+4p|E_I|=6p|E_I|$.
- Lemmas 7.4 and 7.5 are correct (Hölder along a path; a layer-cake argument with Cauchy–Schwarz).
- Lemma 7.6:
  - Claim (R) is proved with the weights $\varphi$.
  - Case $\alpha<\frac12$: at most $n$ edges per rank gap and $|E_I|\le nD/2$ give $C_\alpha=(\frac1{1-s}+\frac12)^{1-\alpha}$ and $c_\alpha=(3C_\alpha)^{-1}$.
  - Case $\alpha\ge\frac12$: Chebyshev's sum inequality and Hölder give $\sum_{E_S}w\le2n\,w(S)$, hence $\lambda_I=1/(5n^2)$.
  - If $w(S)=0$ then (R) forces $m(S)=0$, so there is no gap.
- Proposition 7.7:
  - Steps (i)–(iii) are correct, with $c'=c_1/(2C_1C_2)$.
  - The order by $f$ gives (c) from $\Delta_pf\ge0$ and (d) from monotonicity.
  - $D^{1-2\alpha}=D^{\theta_p}$.
  - The exponent comparison $n^{(2p-1)/(p-1)}D^{1/(p-1)}\le n^3D^{\theta_p}$ uses $D\le n$, in both ranges of $p$.
- Theorem 7.8: $A_0=3pn^{p+1}/(c_2\epsilon^p)\ge1$, then Markov's inequality, then $\sum_s\min\{1,A_0e^{-as}\}$, and $\log A_0+2\le C\log\frac{2n}\epsilon$.
- Lemma 7.9: $A_1=(3p+2)^{p/2}A$ follows from $(3p)^{2/p}+2^{1-2/p}\le3p+2$, and $A_2=(3p+1)A$ from $P\le\cE+A$.
- Lemmas 7.10 and 7.11 are correct. Theorem 7.12 is correct, including the bounds on $J_1$ and $J_2$, $a=\epsilon^pn^{1-p}\le1<x_0$, and $a/r(a)$.
- Corollary 7.13 is correct:
  - $\cG(v,v)\le1+n\,d_I(v)$, $\Tr\cG\le n(1+2|E_I|)\le2n^2D$, and $\Tr\cG\le2|E|\max\dist(v,B)$.
  - For connected $G$: $n^3D\le N^3D_G$ in both cases. In the case $D=1$ it uses $|E|\ge N-1\ge N/2$.
- The comparison with GPZ is unaffected by edges inside $B$, which GPZ allow and the paper excludes (line 57): removing them only lowers $|E|$ and $D_G$.
- Line 695 is correct: the sharpness at fixed $\epsilon$ follows from the lower bound of [GPZ, Theorem 1.3], whose instances have a single boundary vertex [GPZ, Theorem 4.2].
- The claim at line 166 that no other section depends on Section 7 is correct: no result of Section 7 is referenced outside lines 420–700.

## 3. Quotations and attributions

- **ANP quote (lines 74–83).** It is verbatim against `data/src/P142/main.tex` (lines 2643–2671): Section 6, p. 41, display (133), "subsection 1.6", Question 6.2, and the conjecture with $\beta^*_p=\beta_p$. Line 86 correctly describes the $K_4$ paragraph that follows.
- **GPZ quotes.** All four are verbatim in both the v2 source and the v2 PDF:
  - line 98, "they match up to the logarithmic factor…";
  - line 98, the p. 2 passage "Our notation $n=|V|$ counts all vertices. …";
  - line 104, Remark 5.6 (p. 47);
  - line 104, Question 6.2 (p. 48), including the derived display $8|I|\,|E|\Diam(G)\log(n/\epsilon)$ with $n=|V|$.
- **GPZ numbered citations.** All are correct: Fact 1.1, Theorem 1.2, Theorem 1.3 (with $F_*$ and $\theta_p$ as in GPZ (6)–(7), including $\theta_2=1$), Corollary 1.4, Proposition 1.6, Section 1.4, Section 2.2, p. 1 (coincidence of the dynamics for degree $\le2$), Claims 3.4 and 3.5, Proposition 3.2, Lemma 3.8, Proposition 3.9, Theorem 4.2, Proposition 4.4, and Proposition 5.1. "Version 2 of November 2026" (line 94) matches the arXiv date of 3 Nov 2026.
- **"All lower bounds of [GPZ, ANP] for $p\ge2$ are at a fixed error threshold" (lines 104 and 138).** This is correct. It includes [GPZ, Prop. 5.1(b)], which has the form $\max\{(1-\epsilon)n^*t_B/2,\ n^*H_{n^*}\}$.
- **ANP Theorem 1.7 and Fact 1.6.** They are cited correctly (lines 106, 129, 337 and 344).
- **EPP.** [EPP, Theorem 2.1(b)] gives $8\Diam(G)|E|\lceil\log_2(1/\epsilon)\rceil$ by dyadic iteration. It is correctly credited at lines 106 and 160 as the origin of the dyadic structure, with the conversion as in [GPZ, Section 1.4].
- **Others.** Wilson's method (line 160) and the companion paper's negative answer to ANP Question 6.1 (line 106) are correct.

## 4. Novelty claims compared with the record

- Section 1.4 (line 160) and Remark 3.7 agree with `targets/lp-boundary/AUDIT.md`:
  - the novelty of Theorem A is the boundary-free Green weighting $\cG(v,v)\le n^2$;
  - GPZ's own degree-weighted scheme already gives a logarithm-free $p=2$ bound, with constant $\sum_v\deg v$;
  - dyadic stopping and restarts are credited to EPP and GPZ.
- The lower bound is correctly described as the GPZ converse, reproved here, combined with a new exact lollipop computation.
- Theorem B is presented as a direct consequence of Theorem A, with credit to [GPZ, p. 1].
- The paper does not claim the conjecture for any $p>2$ (lines 50, 156).
- The claims in Section 7 (line 437) match the record (T2, T4, F3), apart from R1.

## 5. Bibliography (lines 795–833)

- ANP: the title matches the arXiv listing; v1 is dated 26 Aug 2025, so "(2025)" is correct.
- DeGroot: J. Amer. Statist. Assoc. 69 (1974), no. 345, 118–121. Confirmed from the DOI metadata.
- EPP: Random Structures Algorithms 65 (2024), no. 4, 857–895. Confirmed from the DOI metadata.
- Gan: the title matches arXiv:2609.03856, dated 3 Sep 2026.
- GPZ: the authors, the listing title and "(2025); version 2 (2026)" are correct. See O3 for the v2 PDF title.
- Iva: the title matches `paper/lp-consensus/main.tex`.
- Wilson: Ann. Appl. Probab. 14 (2004), no. 1, 274–325. Confirmed from the DOI metadata.

## 6. Numerics and reproducibility

- **Labelling.** All numerics are clearly labelled as evidence: line 168, Section 7.6 (line 699, "evidence only"), the opening of Section 8 (line 704, "no proof uses it"), and the captions of Tables 1–3.
- **Numbers.** Every number quoted in Section 7.6, in Section 8, in Tables 1–3 and at line 418 ("at most about 11%") matches the shipped outputs in `paper/lp-boundary/code/`, up to the stated rounding.
- **Re-runs.** I copied `code/` to `/tmp/audP1/code` and re-ran five of the seven commands in `run_all.sh`: `p2`, `cycle`, `scale 4`, `const 3` and `bdry 3`.
  - All five regenerated outputs are identical to the shipped `out_*.txt` except for wall-clock timings: the fixed seeds reproduce the results bit for bit.
  - I did not re-run `scale 2.5` and `scale 3`, which use the same code path as `scale 4`.
- **Methods.** The methods stated at line 704 match the code: safeguarded Newton–bisection with tolerance $10^{-14}$, averages for $p=2$ or degree $\le2$, Gauss–Seidel sweeps to $10^{-13}$, and dense linear algebra for $\Tr\cG$ and $t_B$.
- **Early stopping.** The code stops early using the running maximum, which is valid for the superharmonic starts it is used with.

## 7. Writing rules and compilation

- **Authorship.** Paata Ivanisvili is the sole author (line 39, and `pdfauthor` at line 8).
- **Acknowledgment.** The prescribed acknowledgment sentence is line 793. It is the last line of the text, directly before the bibliography, and the companion paper uses the same placement.
  - It is the only place where the tools are named.
  - Searching the source and `code/` for tool and company names found nothing else.
- **Compilation.** A copy compiled in `/tmp/audP1/paper` (three pdflatex passes) gave a clean final pass: no warnings, no overfull or underfull boxes, no undefined or multiply defined labels. The result has 21 pages, with the correct title and author in the PDF metadata.
- **Shipped PDF.** The text of the shipped `main.pdf` (from `pdftotext`) is identical to the fresh build, and the PDF is newer than `main.tex`.

## 8. Independent numerical checks (scripts `/tmp/audP1/checks1.py`, `/tmp/audP1/checks2.py`)

- **Exact formulas.**
  - Lemma 3.5 is exact for $2\le m\le11$, $1\le L\le11$, and $t_B\ge n^3/8$ holds for $3\le n\le199$ with the paper's choice of $m$ and $L$.
  - Spider (Remark 3.6): $\Tr\cG=nk$ and $t_B=k^2$ for $j\le5$, $k\le7$.
  - Cycle: $\cG(i,i)=2i(n+1-i)/(n+1)$ and $\Tr\cG=n(n+2)/3$ for $n\le59$.
- **Random graphs.** I tested 1500 random instances, including disconnected $G$, many boundary vertices, and a subfamily with interior degree $\le2$. Lemma 3.1(a), (c), (d), Lemma 4.1 and both trace bounds of Corollary 7.13 held, with no violation beyond $3\cdot10^{-14}$.
- **Theorem C constants.**
  - $48\pi/1510=0.09987$ and $4(e^{0.1}-1)=0.4207$.
  - $\sum m_x^2\ge n^3/12$ for all $n<5000$.
  - The smallest $n$ with $\log2\le n^2/1510$ is $33$.
- **Remark 4.2 ($K_4$, $p=1.5$).** The alternating order is the fastest, since repeating a vertex changes nothing. It needs 506 updates for $\epsilon=10^{-3}$ and 5008 for $\epsilon=10^{-4}$, against $16\LK=160$ and $224$.
- **Section 7 lemmas.**

| Lemma | Test | Result |
|---|---|---|
| 7.5 | 300 instances, exact $\Phi_B$ by enumerating all subsets | min of $\lambda_{\min}/(\Phi_B/n)$ = 1.000 (equality cases, up to rounding) |
| 7.4 | $q\in\{1,1.5,2,3,4.5\}$, 400 graphs | max ratio = 1.000 (equality cases) |
| 7.6 | 500 tests, $a_{ij}$ built from $p$-superharmonic snapshots of the dynamics, $p\in\{2,2.2,2.5,2.8,3,4,6\}$ | min $\lambda_{\min}/\lambda_I$ = 3.38; hypothesis (c) held to $3\cdot10^{-15}$ |
| 7.3 | 150 runs, $p\in\{2,2.5,3,5\}$ | max of $\Phi(f_t)/(6p|E_I|)$ after the cover time = 0.019 |
| 7.11 | 300 random parameter sets | max ratio = $1+9\cdot10^{-12}$ (equality case, quadrature error) |

## Re-review of the revision

**Final verdict: PASS.**

Both required revisions are resolved. Every other changed passage is correct, and the revision introduces no new error; there is one optional wording remark, on line 163. No statement, proof, constant or number changed.

**Files.**
- The revised `main.tex` (829 lines, md5 `470bfbdf84dfccf34cecf124b65e0665`) and `main.pdf` (md5 `1de3b325889a3697807cfada61e2babf`) match `REVISIONS.md`.
- I diffed the revised source against my saved copy of the audited version, whose md5 `36eb89fcabc6f604c9bbb6d4b9141fb3` is the "before" value in `REVISIONS.md`. The diff has 13 hunks, each matching an item in `REVISIONS.md`; there are no unlisted changes.
- I did not read the second audit; for its requests I relied only on `REVISIONS.md`.
- Line numbers below refer to the revised file.

### Required revisions

- **R1 (line 432): resolved.**
  - The sentence now reads "Theorem~\ref{thm:A} combined with the trace bound $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$, which follows from Lemma~\ref{lem:green}(c), gives $\E\tau_2(\epsilon)\le4n^3D\LK$".
  - The conclusion now reads "Thus, by Corollary~\ref{cor:F3}, at $p=2$ the logarithmic factor in~\cite[Theorem~1.3(b)]{GPZ} … can be removed".
  - Both now match the proof of Corollary 7.13. The switch from $|V|$ to $N$ is consistent, since $N:=|V|$ is defined at line 69.
- **R2 (line 47, abstract): resolved.** The bound $4n^3D\LK$ is now introduced with "there we also deduce from the $p=2$ bound and a trace estimate for $\cG$", so it is no longer credited to the energy method.
- **Other mentions.** I re-checked every mention of [GPZ, Theorem 1.3(b)] and of the bounds $4n^3D\LK$ and $4N^3D_G\LK$. They are at lines 47, 102 (the verbatim quotation of GPZ Remark 5.6), 104 (the consensus bound), 432, 679 (the statement of Corollary 7.13) and 690, and all are now correctly attributed. Lines 118, 315 and 778 are unchanged and correct.

### Other changed passages (all correct)

- **Line 63 (convergence citations).**
  - In the sources, GPZ Fact 1.1 is stated for $p\in(1,\infty)$ and finite connected graphs. ANP (10) is the $p=\infty$ convergence, stated right after ANP Fact 1.6 and in its setting, a finite connected graph with boundary and no edges inside $B$.
  - The reduction to components is valid. A component of $G$ that meets $I$ contains a boundary vertex by the standing assumption at line 55, which also excludes edges inside $B$, as ANP does. The updates that fall in the component form an i.i.d. uniform sequence on its interior, and infinitely many of them occur a.s.
- **Lines 102 and 136 (the "fixed threshold" sentences).** I re-checked every lower bound for $p\ge2$ in the sources.
  - ANP:
    - the converse of its main theorem, $\tau_p(\frac12)\ge\tilde c_pN^{\beta_p}$;
    - the average-degree converse, $\tau_p(\frac12)\ge\tilde c_p/F(N,p,D)$;
    - the cycle theorem, $\mathrm{osc}(f_t)\ge\frac12$ for $t\le n^3/2048$;
    - the Lipschitz-learning converse, $\tau_\infty(\frac12)\ge cN\Diam(G)^2$;
    - the converse in Theorem 1.7, $\tau^*(\frac12)\ge cn^3$ on the segment.
  - GPZ:
    - the lower bounds for $p\ge2$ in Theorems 1.2 and 1.3, namely (5) and (9), both at $\tau_p(\frac12)$. The GPZ abstract itself says "for $p\ge2$, lower bounds match the polynomial dependence on size and degree at fixed accuracy".
    - the converse in Proposition 1.6, (17), and Proposition 5.1(b), (137), both bounded in $\epsilon$;
    - the star of Remark 5.6, where $\E_{f_0}\tau_2(\epsilon)=n_*H_{n_*}$ for $f_0=\1_I$ and $n_*=|I|$.
  - GPZ's lower bounds that grow as $\epsilon\to0$ are Theorem 1.2 (4), Theorem 1.3 (8), Proposition 4.4 and Theorem 4.8 (the joint lower bound of its Section 4.3). All are restricted to $p\in(1,2)$.
  - So both new sentences are accurate.
  - The qualifier "worst-case data" fits, and the sentences stay true if EPP is included:
    - The only $\epsilon$-dependent consensus lower bound I found in the sources is a claim in EPP: $\E\tau_\epsilon\ge c\epsilon^{-4}\log^2n$ for $n^{-1/9}\le\epsilon<\frac12$, for i.i.d. standard normal opinions on the cycle. That is random data, not worst-case data.
    - EPP's lower bounds for arbitrary opinions are at threshold $\frac12$.
- **Lines 104 and 432 (the GPZ §1.4 display).** The quotation is correct.
  - The GPZ v2 source, §1.4 "Background and history" (source line 483), reads: "Converting their continuous-time normalization, in which the total update rate is $n$, Theorem 2.1 (b) there implies that $\E[\tau_2^{\rm cons}(\epsilon)]\le8n|E|\cdot\Diam(G)\lceil\log_2(1/\epsilon)\rceil\le4n^3D\lceil\log_2(1/\epsilon)\rceil$".
  - In GPZ, $n=|V|$ and $D=D_G$ is the average degree (GPZ §1.2). With $N=|V|$ this is exactly the paper's $8N|E|\Diam(G)\LK\le4N^3D_G\LK$. The second inequality holds because $|E|=ND_G/2$ and $\Diam(G)<N$.
  - $D_G$ is defined at line 98, before its use at line 104. "As a consequence of [EPP, Theorem 2.1(b)]" matches the source.
  - Describing Corollary 7.13 ($4n|E|\Diam(G)\LK$ and $4N^3D_G\LK$) as the boundary analogue of this display is accurate.
- **Line 158.** GPZ p. 1 reads "for every $p>1$ they are linear whenever every interior vertex has degree at most 2". The new wording ("the update is the average for every $p$ (Lemma 2.1(d); cf. [GPZ, p. 1])") is accurate.
- **Line 163.** Correct. The Organization sentence now also says that Section 7 "records consequences of Theorem~\ref{thm:A} at $p=2$", which covers Corollary 7.13 (my O4).
  - Optional: the phrase "in terms of interior parameters", which I proposed in O4, is slightly loose. Two of the three bounds of Corollary 7.13 use $N$, $D_G$, $|E|$ and $\Diam(G)$.
  - Deleting the phrase would fix this. No change is required.
- **Line 504.** GPZ Lemma 3.8 labels its hypotheses (a)–(c) and an "extra condition" (d), which gives the improved constant $\lambda_*$:
  - (a) $a_{i,j}=0$ off $E$;
  - (b) $x_i=0$ on $B$;
  - (c) $\sum_{j<i}a_{j,i}\ge\sum_{j>i}a_{i,j}$ on $I$;
  - (d) $a_{i,j}\le a_{i,k}$ for $i<j<k$ with $i\sim j$ and $i\sim k$.

  The paper's (c) and (d) are GPZ's (c) and (d). The paper needs (d) only for $\alpha\ge\frac12$, which is consistent with the GPZ proof. GPZ's (a) and (b) are built into the paper's setting: weights only on edges, and $x|_B=0$. So "with the labels of [GPZ, Lemma 3.8]" is accurate.
- **Line 694.** Correct, and it resolves my O1, since the comparison is now between orders. With $n=m$, $D=m-1$ and $\theta_3=0$, the bound of Theorem 7.12 has order $m^3\log m$.
- **Line 763.** All nine tree instances in `out_scale_{2.5,3,4}.txt` have max ratio 1.000, i.e. the maximum is attained at $k=0$.
- **Line 815.** The added title matches the `\title` of the GPZ v2 source.
- **Scaffolding.**
  - All six comment lines are gone, and no line of `main.tex` starts with `%`.
  - The paragraph structure is unchanged: the abstract (lines 46–48) and the Organization paragraph (lines 162–164) are each still one paragraph.
  - Section 7 starts at line 416 and is intact.

### Compilation and writing rules

- **Compilation.** I compiled fresh copies twice, in `/tmp/audP1/rev/build` and `/tmp/audP1/rev/build2`, each time with three pdflatex passes. Every pass exited with code 0.
  - The final log has no warnings, no undefined or multiply defined references, and no overfull or underfull boxes.
  - The PDF has 21 pages, the correct title and author in its metadata, and no "??".
  - Its `pdftotext` output is identical to that of the shipped `main.pdf`.
- **Writing rules.** Paata Ivanisvili is still the sole author. The prescribed acknowledgment sentence is line 787, directly before the bibliography, and it is still the only place where the tools are named.

No further revisions are required.
