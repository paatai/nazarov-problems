# AUDIT_paper_2 — paper/quasisymmetry-scale (N083: sign asymmetry at the wavelength scale, NPS §7.2)

Auditor: paper auditor 2. `AUDIT_paper_1.md` appeared during this audit and was not opened.
Audited files (not edited): `main.tex` (md5 dca18737d18801b4c9b54360b8f1b478), `main.pdf` (md5 4cdf7bc9c38d9ebf7e6c10164b0eed8f),
`STATUS.md` (md5 9b855f68ce438c9110b0ea3cbfe085a3). Checksums were the same at the start and at the end of the audit.
Scripts and outputs: `code_audit2/` (single-threaded, 44 KB). Downloads went to /tmp only.

**Status: PASS WITH FIXES**

The main results are correct. I re-derived every proof and every constant: Theorem A (ratio at most 17/log n on the cap
of radius c/n, for every c < j01), Theorem A′ (3/log n for every radius r ≤ c/n), Proposition B, Corollary B′, Lemma C,
Lemma 5.3 and Propositions 7.1–7.2. The required fixes are local text edits. None of them changes a theorem statement or a proof:

- §7 has three sentences that misstate Propositions B and 7.2 and Corollary B′ (M1, M2, M5).
- Two remarks assert mathematical facts without proof (M3 relies only on numerics; M4 is unjustified). Both facts are
  true, and short proofs are supplied below.
- Two sentences in §8 drop the hypotheses c < j01 and K > j01 (S1, S2).
- Two citations to [NPS] use TeX-source labels instead of the printed numbers (C1, C2), and the [NPS] entry does not say
  which version the numbers refer to (C3).
- Three small presentation points (P1–P3).

## Required fixes

Line numbers refer to `main.tex` as audited. "Old" text must be replaced verbatim by "New" text.

I tested the full set (M1–M5, S1–S2, C1–C3, P1–P3, with blocks M3 and M4) on a /tmp copy using
`code_audit2/apply_fixes_check.py`. Each old string occurs exactly once. The patched copy compiles in three pdflatex
passes with no warnings, no undefined references and no overfull boxes, and it still has 14 pages.

### Mathematical

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| M1 | §7.2, paragraph after Proposition 7.2 (l. 528) | The sentence says Proposition 7.2 "does not say that a nonzero limit must fail to be smooth across V". The clause after the colon concerns the zero limit, so it does not support that claim. As phrased, the sentence denies what the proposition gives. The F_n solve the rescaled eigenvalue equation, so by interior elliptic estimates a locally uniform limit off V solves Δb + b = 0 on B_K \ V. A nonzero limit with a C² extension to B_K would therefore satisfy the hypotheses of Proposition 7.2, which is impossible. The intended point is only that the limit may vanish identically. | Old: `It does not say that a nonzero limit must fail to be smooth across $V$: the conclusion $b\equiv0$ is allowed by the statement, for instance when` New: `It does not say that the limit off $V$ is nonzero: the conclusion $b\equiv0$ is allowed by the statement, for instance when` |
| M2 | §7.3 Heuristics (l. 532) | False at radius exactly ϑ_{n,1}. Caps are closed (l. 75), and −P_n(⟨x,·⟩) ≤ 0 on B(x, ϑ_{n,1}) (Proposition B(i), second sentence; Remark 6.1). The correct statement is already in §7.2 (l. 517). | Old: `forces the positivity set to meet every cap of radius $\vartheta_{n,1}$,` New: `forces the positivity set to meet every cap of radius larger than $\vartheta_{n,1}$,` |
| M3 | Remark 6.1, last sentence (l. 488) | "The two radii in Lemma C cannot be interchanged" is a mathematical claim, but the only support given is numerics for n ∈ {20, 50, 200}; `STATUS.md` item 10 says so as well. The claim has a short proof (block M3 below). Minimal alternative: start the sentence with "Numerically, the two radii … appear not to be interchangeable:" and keep the rest. | Replace the whole sentence "The two radii in Lemma~\ref{lem:C} cannot be interchanged: … when $n\in\{20,50,200\}$." by **block M3** below. |
| M4 | Remark 3.10, sentences 4–5 (l. 266); §1.4 (l. 126) relies on them | The claims that "$M_N$ is at least a constant multiple of $\sum_j\lvert\alpha_j\rvert$" and that "the last maximum is at least $\exp(N^{c'})$" are stated without justification; `STATUS.md` item 2 marks them BEYOND. Both are true. A proof from the definitions in [NPS, §6.1–6.2] is in block M4 below. Minimal alternative: replace both sentences by `In \cite{NPS}, $\delta_N$ must satisfy $\delta_NM_N<\kappa_N$ for certain numbers $M_N$ and small $\kappa_N$, and the authors note that their radii decay very rapidly (see the quotation in Section~\ref{sec:intro}).` In that case also replace, in §1.4, `Since the moduli of the coefficients of their polynomials add up to at least $\exp(N^{c'})$ for some $c'>0$, their argument requires radii of order $\exp(-N^{c'})$ or smaller (Remark~\ref{rem:NPS}).` by `Their argument requires very small radii (Remark~\ref{rem:NPS}).` | Replace the two sentences "In \cite{NPS}, $\delta_N$ must satisfy … at least like $\exp(-N^{c'})$." by **block M4** below. |
| M5 | §7.2, first paragraph (l. 517); also §6 before Corollary B′ (l. 470) | The paraphrase of Corollary B′ drops the hypothesis r ≤ π/2, and without it the statement is false for r near π. Counterexample: x = 𝐧, C the great circle in the plane x₂ = 0, r = π − η with 0 < η < 2ϑ_{n,1}/3, w = r, n ≥ 4 even, f = −P_n(⟨e₂,·⟩). Every point of C is within η of ℓ, so every y ∈ B(x,r) \ S has d(y,C) ≥ r/2 − η, and hence d(y,{±e₂}) ≤ 3η/2 < ϑ_{n,1}, where f < 0. So {f>0} ∩ B(x,r) ⊂ S, with f ≢ 0 and r ≥ 4j01/(n+½). This is confirmed numerically in `code_audit2/corBp_counter.py`: for n = 10, 20, 40 the points of B(x,r) \ S lie within η/2 of ±e₂, where f < −0.91. The corollary itself (l. 473) is correct. | l. 517 Old: `around one diameter of a cap of radius $r\ge4\jo/(n+\frac12)$.` New: `around one diameter of a cap of radius $r$ with $4\jo/(n+\frac12)\le r\le\pi/2$.` — l. 470 Old: `is impossible on caps that are large compared with the wavelength.` New: `is impossible on caps of radius at most $\pi/2$ that are large compared with the wavelength.` |

**Block M3** (replaces the last sentence of Remark 6.1):

```latex
The two radii in Lemma~\ref{lem:C} cannot be interchanged, even with a larger constant. Let $f=-P_n(\langle\npole,\cdot\rangle)$. For $s>\vartheta_{n,1}$ close to $\vartheta_{n,1}$ the positivity set of $f$ in $B(\npole,s)$ is $\{\vartheta_{n,1}<\vartheta\le s\}$, so $\ratio(f,B(\npole,s))=(\cos\vartheta_{n,1}-\cos s)/(1-\cos s)$, which tends to $0$ as $s\downarrow\vartheta_{n,1}$. On the other hand, $f$ takes positive values in every neighbourhood of each of its zeros (Section~\ref{sec:intro}), so the function $(y,s)\mapsto\ratio(f,B(y,2s))$, which is continuous because circles have measure zero, is positive on the compact set $\{f=0\}\times[\vartheta_{n,1},2\vartheta_{n,1}]$ and has a positive minimum $m_0(n)$ there. For instance, for $s=1.01\,\vartheta_{n,1}$ the first ratio is about $0.02$, whereas the computations reported in Appendix~\ref{app:numerics} give $\ratio(f,B(y,2s))>0.49$ for every zero $y$ of $f$ when $n\in\{20,50,200\}$.
```

**Block M4** (replaces sentences 4–5 of Remark 3.10; uses $\mathcal P_N$ as in fix P3):

```latex
In \cite{NPS}, $\delta_N$ must satisfy $\delta_NM_N<\kappa_N$, where $\kappa_N$ is small and $M_N=\max_{1\le j\le N}\max_{0\le s\le1}|B_j(s)/A_j|\cdot\sum_j|\alpha_j|$, with $P_N^{(j)}(\sqrt{1-s^2})=A_j+sB_j(s)$. Taking $j=1$ and $s=1$, and using $P_N'(1)=N(N+1)/2$ and $|P_N'(0)|=N|P_{N-1}(0)|\le N$, we get $M_N\ge(1-\frac2{N+1})\sum_j|\alpha_j|\ge\frac12\max_{|w|=1}|\mathcal P_N(w)|$ for $N\ge3$. In \cite[\S6.1]{NPS}, $\mathcal P_N(w)=Q_N(r_Nw)$, where $Q_N$ is the Taylor polynomial of degree $N$ of $G(w)=E(w+R)-E(R)$ for a fixed $R>2c_4+1$, $|G-Q_N|\le\frac12$ on $\overline D(0,r_N)$, and $e^{r_N}=N^{1/(2c_6)}$ for a constant $c_6>0$. By Lemma~\ref{lem:E}, $|\mathcal P_N(1)|\ge\exp(e^RN^{1/(2c_6)})-e^{e^R}-2c_4-\frac12$, which is at least $\exp(N^{c'})$ with $c'=1/(2c_6)$ for all large $N$. So in that proof the radii decay at least like $\exp(-N^{c'})$.
```

I checked block M4 against the arXiv v2 source. The definition of M_N and the expansion L_N^{(j)}(√(1−r²)) = A_{jN} + rB_{jN}(r)
are at source ll. 1505–1545. The relations P_N(z) = Q_N(r_N z), r_N = ½c₆⁻¹ log N and |R_N| ≤ ½ on |z| ≤ r_N are at
ll. 1438–1464. The identity P_N′(0) = N P_{N−1}(0) follows from (1−x²)P_N′ = N(P_{N−1} − xP_N) at x = 0.

### Scope

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| S1 | §8, after Problem 1 (l. 541) | Problem 1 includes K = j01, but Proposition 7.1 assumes c > j01, together with a ≥ a₁ and R ≥ R₁(a). At c = j01 neither Theorem A nor Proposition 7.1 applies. | Old: `By Proposition~\ref{prop:fail} the construction of Section~\ref{sec:proofA} does not give this.` New: `By Proposition~\ref{prop:fail}, for $K>\jo$ the construction of Section~\ref{sec:proofA} (with $a\ge a_1$ and $R\ge R_1(a)$) does not give this.` |
| S2 | §8, after Problem 3 (l. 552) | Problem 3 is posed for every c > 0, but Theorem A′ needs c < j01. For c ≥ j01 no upper bound of order 1/log n is known, since that is Problem 1. | Old: `By Theorem~\ref{thm:Ap}, such a bound would be sharp up to the constant.` New: `For $c<\jo$, Theorem~\ref{thm:Ap} shows that such a bound would be sharp up to the constant; for $c\ge\jo$ a matching upper bound is the subject of Problem~\ref{prob:K}.` |

### Citation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| C1 | Lemma 4.1, optional argument (l. 274) | The paper takes its page and theorem numbers from arXiv:math/0402412v2. In the printed v2, (6.2) is the heuristic area estimate at the start of §6.1, and the two properties of E are (6.3) and (6.4); (6.5) is the Cauchy transform. The numbers "(6.2), (6.3)" are the TeX source labels `eq6.2`, `eq6.3`. | Old: `\begin{lemma}[{\cite[(6.2), (6.3)]{NPS}}]` New: `\begin{lemma}[{\cite[(6.3), (6.4)]{NPS}}]` |
| C2 | Remark 3.10, first sentence (l. 266) | In the printed v2 the basis lemma is Lemma 6.6, because lemmas share the equation counter. "6.1" is Theorem 6.1, the polynomial theorem, which the same remark cites correctly. "Lemma 6.1" is the TeX label `lemma6.1`. | Old: `\cite[Lemma~6.1]{NPS}` New: `\cite[Lemma~6.6]{NPS}` |
| C3 | Bibliography, [NPS] (l. 628) | The entry gives the journal article, but every theorem, section, equation and page number used in the paper comes from arXiv v2. I could not access the journal version, so its numbering and pagination are unverified. `STATUS.md` ll. 10–11 also uses the source labels "Lemma 6.1" and "(6.2)–(6.3)" and source line numbers; update those to the printed numbers too (not part of the paper). | Old: `; arXiv:math/0402412.` New: `; arXiv:math/0402412v2 (theorem, section, equation and page numbers cited in this paper refer to this version).` |

### Presentation

| # | Location | Problem | Exact replacement |
|---|---|---|---|
| P1 | §1.1 (l. 64) | Line numbers of a TeX source file are not a citable location. The numbers themselves are correct: source l. 1602 is the §7.2 heading and the quotation is ll. 1604–1624. The section title and p. 31 suffice. | Old: `; p.~31 of arXiv:math/0402412v2, lines 1602--1624 of the source file)` New: `; p.~31 of arXiv:math/0402412v2)` |
| P2 | §8, after Problem 3 (l. 552) | The introduction paraphrases the footnote (l. 86) and refers to it as "the footnote mentioned above" (l. 107). It never quotes it. | Old: `The footnote of \cite{NPS} quoted in the introduction` New: `The footnote of \cite{NPS} mentioned in the introduction` |
| P3 | Remark 3.10 (l. 266) | Notation clash. With N = n, `P_N` denotes both the polynomial of [NPS, Theorem 6.1] and the Legendre polynomial used in the same remark (A_j = P_n^{(j)}(1)). | Old: `$P_N(w)=\sum_j\alpha_jw^j$` New: `$\mathcal P_N(w)=\sum_j\alpha_jw^j$`; Old: `$\Re f_N=\frac12T_N[P_N(2\,\cdot/\delta)]$` New: `$\Re f_N=\frac12T_N[\mathcal P_N(2\,\cdot/\delta)]$` (block M4 replaces the third occurrence). |

### Optional (not required)

- O1, §1.1 (l. 60). NPS Theorem 1.4 also assumes λ ≥ 3, but only so that the logarithms are defined. One could add "for
  $\lambda\ge3$".
- O2, Remark 3.9. "solves the equation because for $w=\bar z$, $w_0=\bar z_0$ it is the zonal harmonic". One could add
  that a holomorphic function of $(z,w)$ vanishing on $\{w=\bar z\}$ vanishes identically. The remark is not used
  anywhere. I verified its claims symbolically for n ≤ 5.
- O3, Remark 5.1. The sketch is correct. For completeness one could state that (N1) becomes n ≥ j₀(R,θ) and that (N4) is
  imposed with τ_n replaced by (3/η)(1−η/2)^n.

## Details

### 1. Mathematical verification

Every item below was re-derived by hand, independently of `STATUS.md` and of the target-side audits.

**§2.** Checked:

- z = (x₁+ix₂)/(1+x₃), |z| = tan(ϑ/2), area element 4(1+|z|²)⁻²dm, and Δ = (1+|z|²)²∂∂̄.
- Cap area (2.3): 2π(1−cos r) = 4π sin²(r/2) = 4πε²/(1+ε²).
- Formula (2.5) for P_n^{(j)} and its bound, checked exactly in rational arithmetic for all n ≤ 40.
- Mehler–Heine (2.6) as used.

**§3.**

- **Lemma 3.3.** z^j F(−n,n+1;1+j;ξ) = j!(n−j)!/(n+j)! · P_n^{(j)}(x₃)(x₁+ix₂)^j with ξ = sin²(ϑ/2). I re-derived it
  through Euler's transformation and the Jacobi representation of P_n^{(j)}, a route different from the paper's DLMF
  route. Numerically it holds to 2.3e-83, at points with ϑ up to 3.0, where the hypergeometric sum cancels heavily.
- **Lemma 3.5** (integral formula). Re-derived. For p = 1 both sides equal P_n(cos ϑ), because R_z(z) = 1 and
  R_z(0) = P_n(cos ϑ). Numerically it holds to 9.8e-57 along randomly deformed polygonal paths for polynomials of degree
  up to n+4.
- **Lemma 3.8.** The coefficientwise bound of P_n′(1+w) by (λ_n/2)·I₀(2√(λ_n|w|/2)) is correct. Its consequence
  |R_z′(t)| ≤ λ_n|z|·I₀(2√(λ_n|z||t−z|)) is used in Step 3 with λ_n|z||t−z| ≤ 2λ_nε² ≤ c². The largest numerical ratio
  is 0.999999, approached only as w → 0.
- **Remark 3.10.** The identification holds: e_j = 2^j A_j z^j F_{n,j} with A_j = (n+j)!/(2^j j!(n−j)!), so
  Re f_N = ½T_N[𝒫_N(2·/δ)], and u = e^{−e^R} Re f_N with δ_N = 2 tan(r/2). For the two quantitative claims see M4.

**§4.**

- **Lemma 4.1** matches the construction of E in [NPS, §6.1]: the cut-off χ, the regions with π/2 < 2π/3 < 4π/3, and
  the Cauchy transform.
- **Lemma 4.2** is correct.
- **Lemma 4.3.** Correct with r_j = log j − log log j − R and (9/8)(3/2) = 27/16. The condition e^{1/log j} ≤ 9/8 needs
  j ≥ 4867, which is absorbed in j₀(R).
- **Parameters (R1)–(R3), (N1)–(N4)** are consistent. The hypothesis c < j01 enters only through μ = J₀(c) > 0, in (N3)
  and in a = log(16/μ). This is the reason for c < j01, as Remark 4.12 says. Remark 4.12's "if and only if" is correct
  for closed caps.
- **Tail bound (4.5).** (3/2)(27/32)^{n+1}/(5/32) = 8.1(27/32)^n ≤ τ_n.
- **Identity (4.6)** follows from Lemma 3.5 with h(0) = ½.
- **Proposition 4.8**, step by step:
  - Step 1. Using e^{−x} ≤ 1−x+x²/2 and (R2), |F_R(ζ₁)| ≤ κ_R + 2e^{−a} = κ_R + μ/8.
  - Step 2. (P1) and (P2) hold. For (P3): π^{3/2}2^{−3/2} = 1.9687 < 1.97 and π^{3/2}/4 = 1.3921 < 1.4. Also
    2√2e^{−R} ≤ 5e^{−R/2}. The inequalities 1−cos y ≥ 4y²/π² and 1−e^{−x} ≥ min{x/2, 1/2} hold.
  - Step 3. The integral bound has the correct factor 2λ_nε²A/ρ, and the passage to (R3) and (N4) uses ρ > 1.
  - Step 4. 3μ/16 + 2τ_n − μ/2 + 3μ/16 ≤ −μ/16.
- **Corollary 4.11.** The rectangle has area at most π(ρ+1) by (R2), and the spherical area element is at most 4.
- **Theorem A.** With ρ = (log n)/8: 1.01·2·8 = 16.16 ≤ 17. Also 17 log λ_n ≤ 34 log n + 17/n ≤ 35 log n.
- **Question (b).** The paper's choice C = 35, K = max{1/c, √2 c} works, because (c/n)√λ_n ∈ (c, √2 c].
- **Remark 4.13** is labelled heuristic. Its one proved claim, |u_n| ≤ 2 off the half-strip, follows from Step 1, (4.10)
  and |P_n| ≤ 1.

**§5.**

- **Theorem A′.** With ρ = ½ log n > 4: 1.01·1.25·2 = 2.525 < 2.53 ≤ 3. Also 3/log n ≤ 7/log λ_n. The function u depends
  on r, as the statement says.
- **Remark 5.1.** The sketch is correct. With ρ = (1−η) log n the tail is Σ_{j>n} (3/2)(θρ/log j)^j ≤ (3/η)(1−η/2)^n.
- **Remark 5.2.** The constant (2K + o(1))/log n is correct, because the strip has width πε/ρ.
- **Lemma 5.3.** The lowest-order homogeneous part of u at a zero is harmonic, so it equals Re(αz^k). The ratio tends
  to ½ because the error O(|z|^{k+1}) moves only an angular band of width O(|z|) around the nodal rays.

**§6.**

- **Proposition B(i).** The strong maximum principle gives f < 0 on the open cap of radius s > ϑ_{n,1}. Green's identity
  on {ϑ < ϑ_{n,1}} then applies with ∂_νZ = −sin ϑ_{n,1} P_n′(cos ϑ_{n,1}) < 0. Optimality also holds.
- **Proposition B(ii).** The Sturm comparison of √(sin ϑ) P_n(cos ϑ) with √ϑ J₀((n+½)ϑ) is correct. Numerically,
  (n+½)ϑ_{n,1}/j01 lies in [0.9798, 0.999999995] for all n ≤ 60 and for n ∈ {100, 200, 500, 1000, 3000}.
- **Corollary B′.** The cap of radius ½(r − w/2) centred on the perpendicular great circle, at distance ½(r + w/2) from
  x, lies in B(x,r) \ S. This uses r ≤ π/2, so that the distance from that centre to C equals its distance to x.
  The "in particular" clause holds. See M5 for the paraphrase that drops r ≤ π/2.
- **Lemma C.** The area quotients are 4cos²(s/2) ≤ 4, and 1/sin²(s/2) < 2 when 2s > π. Both were also checked numerically.
- **Remark 6.1.** The first part is elementary. For the last sentence see M3. The numbers reproduce: for n = 20 and 50
  and s = 1.01ϑ_{n,1}, ratio(f, B(𝐧,s)) = 0.0197 while min_y ratio(f, B(y,2s)) = 0.492; for s = 1.05ϑ_{n,1} the values
  are 0.093 and 0.498.

**§7.**

- **Proposition 7.1.** Steps 1–3 of Proposition 4.8 indeed use only (R2), n ≥ j₀(R), λ_nε_n² ≤ c²/2 and
  1 < ρ ≤ ½ log n. The choices of a₁ and R₁(a) are correct. Mehler–Heine gives −P_n(cos(y/n)) ≥ 3m₀/4. The condition
  y₂ < min{c, j02} makes −J₀ positive on [y₁, y₂]. Both relative-area limits are correct.
- **Proposition 7.2.** Correct: b ≤ 0 off V, hence everywhere because V has empty interior. Then b < 0 by the strong
  maximum principle, and Green's identity against J₀(|y|) on {|y| < j01} ⊂⊂ B_K gives a contradiction.
- **Paragraph after Proposition 7.2.** See M1.
- **§7.3** begins "Nothing in this subsection is proved". The slit-disc and sector facts are correct:
  J_{1/2}(t) = √(2/(πt)) sin t > 0 on (0, π). For the false sentence about caps of radius ϑ_{n,1}, see M2.

**§8.** The three problems are well posed. See S1, S2 and P2.

### 2. Numerical spot checks (`code_audit2/`)

All checks are evidence only. They were run single-threaded with high-precision and ball arithmetic.

| Check | Script | Result |
|---|---|---|
| Lemma 3.3, n ∈ {1,2,5,13,30,60}, j ∈ {0,1,⌊n/2⌋,n}, random points with ϑ ∈ [0.01, 3.0] | `checks.py lemma33` | worst relative discrepancy 2.3e-83 |
| (2.5), exact value and bound | `checks.py lemma33` | all n ≤ 40, all m: no failure |
| Lemma 3.5, n ∈ {1,3,10,25}, random polynomials of degree ≤ n+4, deformed paths | `checks.py lemma35` | worst scaled discrepancy 9.8e-57 |
| Lemma 3.8, n ∈ {1,2,3,5,10,40,150} | `checks.py lemma38` | max ratio 0.999999 (only as w → 0) |
| Remark 3.9, n ≤ 5 | `checks.py riemann` | PDE residual 0; equals 1 on the characteristics; R(t,0;z,z̄) = R_z(t) |
| Proposition B(ii) | `checks.py propB` | (n+½)ϑ_{n,1}/j01 ≤ 0.999999995 < 1 |
| (P3), R ∈ {1,2,4,8,12}, ρ ∈ {1.01,2,10,50}, random and adversarial endpoints off the half-strip | `checks.py p3` | max of ∫_Γ b_R / (5e^{−R/2}+ρe^{−e^R/2}) = 0.2512 (paper: ≤ 0.26) |
| Constants of §4–§5 | `checks.py consts` | 8.1, 27/16, 1.9687, 1.3921, 16.16, 2.525; (R3) needs R > 16.61 at c = 2 (paper: "R > 16") |
| Appendix, Table 1 | `checks.py consts` | H-fractions 0.47895 and 0.39178 (paper: 0.4788, 0.3919); surrogate maxima 5.8e21 and 1.4e37 (paper: 6e21, 1e37) |
| Remark 6.1 | `checks.py rem61` | see §6 above |
| Sign mechanism, n = 480, ρ = 2.5, R = 1.5, surrogate exp(e^R(e^ζ−1)), ball arithmetic | `sign_spot.py` | Off the half-strip (5 points): u is negative and within 0.07 of −P_n(cos ϑ) for c = 1 and 2; for c = 2.7, u > 0 wherever −P_n > 0. Inside the strip u reaches 2.7e12. This matches Table 1 and Proposition 7.1. |
| Corollary B′ needs r ≤ π/2 | `corBp_counter.py` | see M5 |

### 3. The NPS quotation and the citations

- **Quotation (§1.1).** It is verbatim against the arXiv v2 source, ll. 1604–1624. The location, §7.2 "At which scale
  does quasisymmetry break?" on p. 31 of v2, is correct. The adaptations are stated in the paper: "Theorem 1.5" for
  `\ref{thmsharp}`, and the citation keys DF1 and N mapped to DF and Na. The macro change from `\A` to `\Area` is
  immaterial.
- **Footnote (l. 86).** The paraphrase of the footnote on p. 3 (source ll. 201–206) is accurate: for radii below
  (λ log log λ)^{−1/2} the method gives a/log λ.
- **Theorem numbers.** [NPS, Theorem 1.4], [NPS, Theorem 1.5] and [NPS, Theorem 6.1] are correct in v2. The paraphrase
  of Theorem 1.4 omits λ ≥ 3 (optional O1). The references to §6, §6.1, §6.2, §7.1 and §7.2 are correct. The two
  exceptions are C1 and C2.
- **References.** All twelve exist and none is invented. Each was checked against DOI metadata, zbMATH, the arXiv
  listing or the PDF:

| Key | Verified data | Content check |
|---|---|---|
| NPS | Amer. J. Math. 127(4) (2005) 879–910, doi:10.1353/ajm.2005.0030; arXiv:math/0402412v2 | full text of v2 (source and PDF); journal version not accessible |
| DF | Invent. Math. 93(1) (1988) 161–183, doi:10.1007/BF01393691 | cited only inside the NPS quotation, as in NPS |
| Na | Ann. Inst. Fourier 41(1) (1991) 259–265, doi:10.5802/aif.1256 | as above |
| Ba1 | Bonn. Math. Schr. 23 (1965), Zbl 0173.08901 | title matches; text not accessible |
| Ba2 | J. Reine Angew. Math. 221 (1966) 48–84 and 176–196, doi:10.1515/crll.1966.221.48 and .176, Zbl 0134.08902 | title matches; text not accessible |
| BP | Sitzungsber. Bayer. Akad. Wiss. 1965 (1966) 113–146, Zbl 0162.15801 | title matches; text not accessible |
| BR | Lecture Notes in Math. 791 (1980), doi:10.1007/BFb0103468, Zbl 0439.30035 | contains the chapter "On the function theory of the Peschl–Bauer equation", which supports "see [BR]" |
| DLMF | Release 1.2.8 of 2026-09-15 | equations 15.9.7, 14.6.1, 14.9.3, 14.3.1, 15.10.1 say what the paper uses them for |
| MW | arXiv:2604.22567v2 (21 May 2026), "Sign-balance of random Laplace eigenfunctions" | Proposition 5.4(b) gives, on S^d, a volume-bias greater than ε for C/T < r < 1/(C√T). The paper's paraphrase is correct, and slightly weaker than the original. The paper says it did not check the proof. |
| Sz | 4th ed., AMS Colloq. Publ. 23 (1975), Zbl 0305.42011 | standard |
| Ve | North-Holland Ser. Appl. Math. Mech. 1 (1967), Zbl 0146.34301 | standard; the description "Riemann-function representation for analytic coefficients" is accurate |
| Wa | arXiv:2609.11444v2 (22 Sep 2026), Zhehui Wang, title as cited | concerns harmonic functions in R^n, n ≥ 3, and uses the NPS function E with a contour outside Π₊; the paper's description is accurate |

The Bauer and Bauer–Peschl citations support only generic statements: these authors represented solutions of
(1 ± zz̄)²w_{zz̄} ± n(n+1)w = 0 through holomorphic functions. Their titles name exactly these equations, which is
consistent with the paper. Their contents were not checked beyond the titles and the zbMATH data.

### 4. Scope and novelty

- **Scope.** PARTIAL is stated consistently in the abstract, §1.3, §1.5 ("Scope"), the start of §8 and `STATUS.md`.
  Question (b) is answered affirmatively for every c ∈ (0, j01); Question (a) is open. The only scope slips are S1 and S2.
- **Novelty claims** are hedged: "As far as we know, Theorems A and A′ are new". Proposition B is called folklore, and
  Lemma C and Corollary B′ elementary. For Wang, "which we have not refereed"; for MW, "whose proof we did not check".
- **Literature check.** A citation-index search found 54 works citing [NPS]. None of them, nor anything else I found,
  answers Question (b), so the novelty claim is plausible.
- **Numerical evidence** is labelled as such throughout, and no proof depends on it. Remark 6.1 (M3) is the one place
  where a claim rests on numerics.

### 5. Hygiene and build

- **Build.** A /tmp copy compiled with three pdflatex passes and gave no warnings: no undefined references or citations
  and no overfull or underfull boxes. The result has 14 pages. The text of the shipped `main.pdf` is identical to the
  rebuild.
- **Author and metadata.** The author line is exactly "Curated by Paata Ivanisvili". The PDF Author field is the same,
  and the Creator and Producer fields are empty. There is no affiliation, address or e-mail.
- **Acknowledgment.** The sentence (l. 600) matches the required wording verbatim. Apart from that mandated sentence, the
  paper, `STATUS.md` and `code/` contain no company or product names. The bibliography contains publisher names as
  standard bibliographic data (BR, Ve).
- **Rendering.** The title page and Table 1 render cleanly.

### 6. Items `STATUS.md` lists as beyond the verified list

Each item is numbered as in `STATUS.md`.

| Item | Status after this audit |
|---|---|
| 1. Remark 3.9, the Riemann function | correct (symbolic for n ≤ 5, and by the analytic-continuation argument); not used |
| 2. Remark 3.10, M_N ≳ Σ\|α_j\| and the exp(N^{c′}) bound | true; proof in block M4 (required, M4) |
| 3. Remark 5.1 | correct as a sketch (optional O3) |
| 4. Remark 5.2 | correct |
| 5. Lemma 5.3 | correct, at every zero |
| 6. Proposition 7.1 | correct |
| 7. Proposition 7.2 | correct; the sentence after it needs M1 |
| 8. Corollary B′, "in particular" clause | correct (under r ≤ π/2; its paraphrase in §7.2 needs M5) |
| 9. Lemma C for δ ≥ ¼ and for 2s > π | correct |
| 10. Remark 6.1, last sentence | true; proof in block M3 (required, M3) |
| 11. Problem 3 and the remark after it | needs S2 and P2 |

### 7. Relation to the target-side files

I read `targets/quasisymmetry-scale/AUDIT.md`, `NOTE.md`, `audit_hostile.md` and `blind_reconstruction.md`. The paper
incorporates the hostile audit's F2 (Remark 4.13 labelled heuristic), F3 (Lemma C for all s ≤ π) and F4 (the
"nonzero limit that extends across V" formulation, l. 528). The sentence that follows the F4 formulation is the one
fixed by M1.

The blind reconstruction's compactness argument against the reversed Lemma C is the argument of block M3. Its remark
that Corollary B′ fails for r > π/2 is respected by the corollary itself, but not by its paraphrase in §7.2 (M5).

## Re-review of revision 1

Files: `main.tex` (md5 027c8ed299e0a01dd2da715c4b7311a7), `main.pdf` (md5 07bde101451d1d5464130e435bb4b66d), `REVISIONS.md`
(md5 d1782a64af710fe78262deadd3da79d2) and `STATUS.md` (md5 db35e4f69aaa2a7d020b0685a545843d). I did not edit the paper.
I did not open `AUDIT_paper_1.md`; I only compared its checksum with the one recorded in `STATUS.md`.

**Verdict: PASS.** No required fix remains.

Method: I compared revision 1 sentence by sentence with revision 0 (md5 dca18737…). I also compared it with my own patched
copy, made by applying this audit's replacement texts verbatim (`code_audit2/apply_fixes_check.py`). Every difference from
that copy is a merged passage or a change listed in `REVISIONS.md`. Nothing else changed.

### Required fixes of this audit

All fifteen required fixes of this audit are applied correctly:

| Fix | Status in revision 1 |
|---|---|
| M1 | Applied, merged with audit 1. The new sentence says that Proposition 7.2 does not say the limit off V is nonzero, so it does not force that limit to be singular across V. That is correct: the proposition forces singularity only for a nonzero limit. The example, with F_n → 0 locally uniformly on B_K \ V, is consistent with the statement. |
| M2 | Applied verbatim in §7.3: "every cap of radius larger than ϑ_{n,1}". |
| M3 | Applied, merged with audit 1. The proof is complete. It takes n ≥ 2, so that ϑ_{n,2} exists. For ϑ_{n,1} < s < ϑ_{n,2} the positivity set is the annulus, and the ratio tends to 0 as s ↓ ϑ_{n,1}. The map (y,t) ↦ ratio(f, B(y,t)) is continuous and positive on the compact set {f=0} × [2ϑ_{n,1}, 2π], which covers every s ≤ π allowed in Lemma C; for t ≥ π the ratio is constant. This gives ratio(f, B(y,2s)) ≥ m_n > 4·ratio(f, B(𝐧,s)), and likewise for any larger constant. The cited fact is in the paragraph that follows Question (a) in §1.2, so the pointer is exact. The numerical example is kept as an example. |
| M4 | Block M4 is in Remark 3.10 verbatim. The last sentence now reads "with their parameters R and r_N replaced by our R and ρ", which is consistent with the block's use of the NPS parameter R. |
| M5 | Corrected in both places. §7.2 uses my text verbatim. The §6 sentence uses audit 1's text, which states width at most r and 4j01/(n+½) ≤ r ≤ π/2, exactly as in Corollary B′. |
| S1 | Applied, merged with audit 1. It adds "with c = K" and "ρ_n → ∞", which is the correct description of the hypotheses of Proposition 7.1. |
| S2 | Applied verbatim. |
| C1, C2 | Applied verbatim: [NPS, (6.3), (6.4)] and [NPS, Lemma 6.6]. |
| C3 | Applied, merged: "the theorem, section, lemma, equation and page numbers cited in this paper refer to this version". `STATUS.md` now uses printed v2 numbers and no source line numbers. Its remaining "Lemma 6.1" mentions refer to the constructor's lemma, not to [NPS]. |
| P1, P2 | Applied verbatim. |
| P3 | Applied. Both occurrences now read 𝒫_N, and the third is replaced by block M4. No P_N denoting the NPS polynomial remains. |

### Other changes (from audit 1 or for consistency)

I checked each of these changes and found no error:

- **Abstract, §1.1 and §1.2.** They add λ ≥ 3 and discs of radius below the injectivity radius. This is faithful to
  [NPS, Theorem 1.4] (λ ≥ 3) and to NPS footnote 1 on p. 2, which says "The radii of all metric balls are assumed to be
  less than the injectivity radius of the metric". The injectivity radius of S² is π, as §1.2 states.
- **§1.3.** "Our choice of n₀(c) tends to ∞ as c → j01" is true. By (R2), R(c) ≥ log a(c) → ∞, and j₀(R) → ∞.
- **§1.3, Remark 4.12 and §7.1.** The qualifier "in the parameter range of Proposition 7.1", or "considered there", is
  accurate.
- **Remark 3.9.** The new parenthesis is correct. The left side is holomorphic on the connected set
  {(1+zw)(1+z₀w₀) ≠ 0} ⊂ C⁴. It vanishes on the maximal totally real set w = z̄, w₀ = z̄₀, because the restriction of
  𝓡_{zw} there is ∂∂̄ of the zonal harmonic. Hence it vanishes identically.
- **§4.1.** "As w → ∞ within the support of ∂̄χ" is correct. On that support, Re w → ∞ forces |Im w| ∈ [2π/3, 4π/3].
- **Remark 5.1.** The completion is correct; it is my optional item O3.

### Statements, constants, build and checksums

- **Statements and constants.** I compared the 19 statement environments (theorems, propositions, lemmas, corollaries
  and problems). Only the optional citation argument of Lemma 4.1 changed, which is fix C1. The only numeric literals
  removed are 1602, 1624, 6.1 and 6.2, from P1, C1 and C2. No constant changed.
- **Build.** A /tmp copy of `main.tex` compiled with three pdflatex passes: no warnings, no undefined references or
  citations, no overfull or underfull boxes, 14 pages. The PDF Title and Author ("Curated by Paata Ivanisvili") are
  unchanged, and Creator and Producer are empty. The text of the shipped `main.pdf` is identical to the rebuild. The
  author line and the acknowledgment are unchanged.
- **Checksums.** The md5 values in `STATUS.md` match the files: revision 1 `main.tex` and `main.pdf`, the revision 0
  values, `AUDIT_paper_1.md` (0603600f…) and `AUDIT_paper_2.md` (ab9768ee…). The last one is the version before this
  section was appended, so appending this section changes this file's checksum.
