# Paper audit 1 (version 2) — `paper/semi-one-sided`

**Status: PASS WITH FIXES.** No stated result of version 2 contains a mathematical error. Every proof in Section 9 is complete and
correct with the stated constants, including the single-verified constants of Theorems E and F, Proposition 9.5 and the proof of
Proposition 9.6. Three textual fixes are required: a false side sentence (§9.3, first sentence), a citation that says Egidi and Veselić
"prove" Kovrijkine's lemma when they only state it (Remark 9.4), and an inaccurate phrase in §1.3. No scope fix is needed. Hygiene
passes.

Audited files: `main.tex` md5 1d83ab3d4714d534e0fc1d85f93cc9db (912 lines) and `main.pdf` md5 74098e9a249de70b89de21c2c4fddfc6
(21 pp.). Both equal the version-2 values in `STATUS.md`. Base: version 1 FINAL, commit `e1a545c`. Line numbers refer to the audited
`main.tex`.

## Required fixes

### Mathematical

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| M1 | §9.3, first sentence (l. 789) | "If $E$ is an interval of length $a$, then $\hat f_E$ is entire of exponential type $\pi a$" is false unless $E$ is centred at $0$: for $E=[c-\frac a2,c+\frac a2]$ the type is in general $\pi(a+2\vert c\vert)$. Remark 9.4 and Proposition 9.5 translate first, so no result is affected. This is hostile fix 3, which was applied in Remark 9.4 but not here. | Replace the whole sentence by: `If $E$ is an interval of length $a$, we may assume, after translating $f$, that $E\subset[-\frac a2,\frac a2]$; then $\hat f_E$ is entire of exponential type $\pi a$ by the Paley--Wiener theorem, and Theorem~F for $q=1$ can be proved without random periodization.` |

### Scope

None. Statements, credits and the description of the open case match the coordinator's verdict on the second pass (details in §5).

### Citation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| C1 | Remark 9.4, second sentence (l. 792) | "Egidi and Veselić [EV, Theorem 4.1 and Remark 4.2] prove this inequality" is inaccurate. [EV] state Theorem 4.1 "where we refer for a proof" to Kovrijkine's thesis and [Ko], and Remark 4.2(3) says that they could reproduce Kovrijkine's proof only with the extra factor 2 in the exponent (arXiv:1609.07020v6, Theorem 4.1, inequality (22), Remark 4.2(3)). | In that sentence replace `prove this inequality` by `state this inequality`, and replace its final `on the right.` by `on the right; they refer to Kovrijkine's work \cite{Ko} for the proof and remark that they could reproduce it only with this extra factor $2$ in the exponent.` |

### Presentation

| # | Location | Problem | Exact replacement text |
|---|---|---|---|
| P1 | §1.3, paragraph after Theorem E (l. 208) | "small rotations, which preserve smallness on a slightly shorter arc": in the proof the rotations go up to $\ell/2$ and smallness is kept on the arc $I'$ of half the length of $I$, which is not "slightly shorter". | Replace `which preserve smallness on a slightly shorter arc` by `which preserve smallness on an arc of half the length`. |

## Optional improvements (not required)

| # | Location | Suggestion |
|---|---|---|
| O1 | l. 219 | `Theorem~F answers Problem~Q for functions` → `Theorem~F answers Problem~Q, with a constant that depends only on $q$, for functions`. Problem Q asks for an absolute constant. |
| O2 | l. 847, last sentence | `the open case consists of functions` → `the results of this paper do not cover functions`. The reduction (L\*) ⇒ Q5 goes one way, and "consists of" reads like a characterization. |
| O3 | l. 831 | `removes the head by operators whose cost does not depend on $\rho$ and ends` → `removes the head by operators and ends`. Proposition 9.6 uses only that $K_1\ge1$ does not depend on $h$; independence of $\rho$ is not used. |
| O4 | l. 58 (abstract) | `The main tool for these results removes` → `The main tool for the last two results removes`. The window result (Theorem A) uses Cauchy's estimate (§1.4), not the Euler operator. |
| O5 | l. 875 and l. 896 (bibliography) | Add the arXiv versions in which the cited statements were checked. Before the final period, append `, \href{https://arxiv.org/abs/1609.07020}{arXiv:1609.07020}` to [EV] and `, \href{https://arxiv.org/abs/math/0012186}{arXiv:math/0012186}` to [Ko]. |
| O6 | `STATUS.md`, [Ko] item | "The text was not accessible from this environment" can be updated. The statement of [Ko, Lemma 1] used in Remark 9.4 is confirmed by the author's preprint arXiv:math/0012186v1 (Lemma 1, inequality (8)); see §6. |

## Details

### 1. Method
- Read `targets/ROLES.md`, the coordinator's verdict on the second pass at the end of `targets/semi-one-sided/AUDIT.md`,
  `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`, `STATUS.md` and `REVISIONS.md`. The other version-2 paper
  audit was not read.
- Read all of `main.tex`, and `git diff e1a545c` (174 insertions, 9 deletions).
- Checked every proof in Section 9 line by line by hand, then cross-checked numerically (§8). Sources were downloaded to /tmp only.
  No git write command was run, and the paper was not edited.

### 2. Changes outside Section 9
The diff outside Section 9 consists of: three theorem environments in the preamble; the abstract (l. 58); in §1.3 the paragraph after
(L\*) (l. 192) and the new block "Arcs and combs" with $A_{M,\alpha}$, Theorem E, $\alpha_f^{(q)}$, Theorem F and Corollary F.1
(l. 194–225); the last sentences of §1.4 (l. 230); a new last paragraph of §1.5 (l. 235); §1.6 (l. 238); in §8 the lead sentence
("or of $F$", l. 710), a fifth list item (l. 716) and Remark 8.2 (l. 720); §10 (formerly §9: first paragraph and open questions
(1)–(3)); and the bibliography ([EV], [Ko], [PW]).

Each of the nine deleted version-1 lines is replaced by a line that keeps the version-1 statement and adds a qualification or a
pointer to Section 9:
- abstract: "small on half of the circle" becomes "small on a set $F$ of at least half of the circle", and "The main new tool" becomes
  "The main tool for these results"; the $64+\varepsilon$, $C\le\pi$ and reduction claims are kept;
- the (L\*) paragraph, §1.4, §1.6 and the lead sentence of §8;
- Remark 8.2, now qualified by "For sets $F$ that contain neither a comb nor an arc of length bounded below";
- the §10 paragraph;
- open questions: (1) gains the qualification, and the old (2) on Theorem A is kept inside the new (3).

No version-1 theorem, lemma, proposition, constant or proof changed. All version-1 labels are unchanged and in the same order. The
seven new labels (`sec:arcs`, `lem:annihilate`, `rem:rotations`, `rem:intervals`, `rem:kovrijkine`, `prop:classical`,
`prop:weights`) all lie in Section 9.

### 3. Section 9, line by line
1. **Rotation operators (l. 736).** For finitely supported $\mu$, $T_\mu h=\sum_sc_sh(e^{2\pi it_s}\cdot)$ has coefficients
   $\hat\mu(k)\hat h(k)$, and $\|T_\mu h\|_2\le\|\mu\|\,\|h\|_2$ because rotations are isometries. Convolution multiplies the
   transforms and is submultiplicative in total variation. Correct.
2. **Lemma 9.1.** $\hat\mu_j(k)=\frac12(1-e^{2\pi i(k-k_j)\varepsilon_j})$, so $\hat\mu(k_j)=0$ and
   $|\hat\mu(N)|=\prod_j|\sin\pi m_j\varepsilon_j|$. The atoms are subset sums of the $\varepsilon_j\le\ell/(2n)$, so they lie in
   $[0,\ell/2]$, and there are at most $2^n$ of them. Set $X=n/\ell$.
   - If $m_j\ge X$, then $\varepsilon_j=1/(2m_j)$ and the factor is $1$.
   - If $m_j<X$, then $\pi m_j\varepsilon_j=\frac\pi2\,m_j/X\in(0,\frac\pi2)$, and Jordan's inequality gives $\ge m_j/X$.

   Since $s$ distinct positive integers have product $\ge s!$, and $X\ge n$, we get
   $X^s/s!\le X^n/n!\le(eX/n)^n=(e/\ell)^n$. Correct.
3. **Theorem E(i).** The reduction from $n'$ to $n$ is valid because $e/\ell>1$. For $0\le t\le\ell/2$, $e^{2\pi it}I'\subset I$.
   $T_\mu h$ kills every coefficient below $N$: either $\hat h(k)=0$, or $k=k_j$ and $\hat\mu(k_j)=0$. Minkowski on $I'$ gives
   $\|\tilde B\|_{L^2(I')}\le\|\mu\|\,\|h\|_{L^2(I)}\le\rho$, using $|I\setminus F|=0$. Jensen on $I'$ (measure $\nu=\ell/2$) and on
   its complement gives $\int\log|\tilde B|^2\le\nu\log\rho^2+H(\nu)\le\nu\log\rho^2+\log2$, so $G(\tilde B)\le\sqrt2\rho^{\ell/2}$.
   (H1) and division by $|\hat\mu(N)|\ge(\ell/e)^n$ finish the proof. The case $\tilde B\equiv0$ is handled. Correct.
4. **Theorem E(ii).** $\cos2\pi(Ms-\alpha)=\mathrm{Re}(e^{-2\pi i\alpha}z^M)$, so $A_{M,\alpha}$ is the preimage of $A_{1,\alpha}$
   under $z\mapsto z^M$ and is invariant under $M$-th roots of unity. With $r\equiv N\pmod M$, $0\le r<M$, the indices $j\ge0$ with
   $j\equiv r$ are exactly $r+kM$, $k\ge0$. Character orthogonality gives
   $z^rh^\sharp(z^M)=M^{-1}\sum_\zeta\zeta^{-r}h(\zeta z)$, and the head of $h^\sharp$ below $N'$ comes from indices $r+k'M<N$, so
   it has at most $n$ terms. Cauchy–Schwarz, invariance of Lebesgue measure under $z\mapsto z^M$, and $\zeta A=A$ give
   $\int_{A_{1,\alpha}}|h^\sharp|^2\le\int_A|h|^2\le\rho^2$. Part (i) with $\ell=\frac12$ then gives $\sqrt2(2e)^n\rho^{1/4}$, and
   the case $N<M$ ($N'=0$) is fine. Correct, and independent of $M$.
5. **Remark 9.2.** Informal and accurate. The exponent $\frac14<\frac12$ is consistent with Remark 8.3.
6. **Theorem F.**
   - **Choices.** $E_k$ is a near-minimizer for $\alpha_f^{(q)}$. $\Sigma_k$ attains $\beta_f(b_k)$ by Lemma 2.1(iii). $\delta_k\le\frac12$ and $\log\delta_k\le-Ca_kb_k$ for large $k$.
   - **Reduction.** Lemma 2.6 is applied exactly as in Proposition 8.1(c): $u=\frac14$, $\Lambda=0$, far part of measure
     $\le b_k+|\lambda|$, $s\le16a_k(b_k+|\lambda|)$, $\rho^2=\frac53\delta_k\le1$, and $\hat h(D)=\hat B(0)$ because $L=0$.
   - **Why $F$ contains an arc of length $\frac1{2q}$.** $F=\{g=0\}$, and $\{g\ne0\}$ lies in the image of $\omega E_k$ (proof of
     Lemma 2.2(b)). That image is a union of at most $q$ arcs of total length $\le\omega a_k\le\frac12$, so its complement is a
     union of at most $q$ open arcs of total length $\ge\frac12$. One of them has length $\ge\frac1{2q}$, and if the image is
     empty, the complement is all of $\mathbb T$.
   - **Constants.** Theorem E(i) with $\ell=\frac1{2q}$ gives $\sqrt2(2eq)^s\rho^{1/(4q)}$. Then
     $\log|\hat f_{E_k}(\lambda)|\le O(1)+\frac12\log a_k+16\log(2eq)a_k(b_k+|\lambda|)-\frac C{8q}a_kb_k$, which tends to
     $-\infty$ exactly when $C>128q\log(2eq)$. Lemma 2.3 concludes.

   Correct.
7. **Corollary F.1.** $\alpha_f^{(1)}(a)\le2\int_{a/2}^\infty\Phi^2$ for the interval centred at $x_0$. Correct.
8. **Remark 9.3.** In the first case $\Sigma_k\subset[-T,-T/2]$ with $\Lambda_k=0$. In the second, $\Sigma_k\subset[-2b_k,0)$,
   $\Lambda_k=2b_k$ ($\kappa=2$), and the condition of Theorem C is vacuous, so $T_k$ is arbitrary. The thresholds $48\log2$ and
   $192\log2+384\log384\approx2418.1$ agree with Theorems A and C. Correct.
9. **§9.3, first sentence.** False as written; see M1.
10. **Remark 9.4.**
    - **Statement of [Ko, Lemma 1].** Matches the source (§6).
    - **Algebra.** $\int_S|\phi|^2\le2\delta$ by (`eq:fE`). $|S|\ge b$. Chebyshev gives $|A|\ge\frac b2$ with
      $|\phi|^2\le4\delta/b$ on $A$. $|J|\le3b$, so $|A|/|J|\ge\frac16$. Since $\lambda\in J$, $X\le|\phi(x_0)|$.
    - **Constants.** $Y\le\sqrt a\,e^{12\pi ab}/X$, because $4|J|\le12b$. Also $(6c_K)^{\log_2Y}=Y^{\kappa}$ with $Y\ge1$; replacing
      $Y$ by its upper bound needs $\kappa\ge0$, which is automatic because any admissible $c_K$ is $\ge1$.
    - **Threshold.** $X^{1+\kappa}\le(\sqrt a\,e^{12\pi ab})^\kappa2\delta^{1/2}$ gives the displayed bound, and then the threshold
      $C>24\pi(1+\kappa)$. With [EV] constants, $\kappa=2\log_272\approx12.34$ and $24\pi(1+\kappa)\approx1005.8$.

    Mathematics correct; the citation needs C1.
11. **Proposition 9.5.**
    - **Paley–Wiener.** After translation, $\psi_\pm=e^{\pm\pi ia\xi}\phi\in H^2(\mathbb C_\pm)$, and
      $|\phi|=e^{\pi a|\mathrm{Im}\,\xi|}|\psi_\pm|$.
    - **Jensen step.** The Poisson-majorant inequality, Jensen on $S$ and on its complement with $Q_\xi\le1/(\pi y)$, and the
      binary-entropy bound give $\log|\phi(\xi)|\le\pi ay+\frac12w\log\delta-\frac12\log(\pi y)+\frac12\log2$.
    - **Circle averaging.** Average over $\lambda+Re^{it}$, using $\overline{|\sin|}=2/\pi$ and $\overline{\log|\sin|}=-\log2$. This
      gives $2aR+\log(2/\sqrt{\pi R})$; the real points form a null set.
    - **The kernel $K$.** $Q$ at $\xi=\lambda+Re^{it}$, $s=\lambda+R\sigma$ equals
      $R^{-1}|\sin t|/(\pi|\sigma-e^{it}|^2)$, and the substitution $u=\cos t$ gives
      $\pi^{-2}\int_{-1}^1du/(1+\sigma^2-2\sigma u)=(\pi^2\sigma)^{-1}\log|(1+\sigma)/(1-\sigma)|$, with $K(0)=2/\pi^2$, and
      $\int K=1$.
    - **Lower bound for $\bar w$.** $\bar w=\int_{(-\infty,-\lambda/R)}K-\int_{(\Sigma-\lambda)/R}K$, and Cauchy–Schwarz gives the
      term $\pi^{-1}(2b/R)^{1/2}$.
    - **$\|K\|_2^2$.** Via $\tanh$/$\coth$: $4x^2/\sinh^2x$ and $4x^2/\cosh^2x$ integrate to $2\pi^2/3$ and $\pi^2/3$, so
      $\|K\|_2^2=2/\pi^2$.
    - **Consequence.** $\delta_k=2\delta_{E_k}+2\beta_f(b_k)+e^{-2Ca_kb_k}$ dominates $\int_{\mathbb R_-\setminus\Sigma_k}|\phi_k|^2$,
      because $\Sigma_k$ attains $\beta_f(b_k)$. $R_k=32b_k/\pi^2$ gives the term $\frac14$, $w\to\frac14$, and
      $(64/\pi^2-C/8)a_kb_k\to-\infty$ exactly when $C>512/\pi^2\approx51.88$.

    Correct.
12. **§9.4, weight paragraph.** $\|e^{-W}h\|_2^2\le\rho^{-2}\rho^2+1=2$. If $h$ has no head,
    $\hat h(N)=e^{W(0)}\widehat{e^{-W}h}(N)$. $\mathrm{Re}(1+e^{it})^2=2\cos t(1+\cos t)$ is $\le4$ on the arc and $\le0$ off it, so
    $\mathrm{Re}\,W\ge-\log\frac1\rho$ on $A_{1,\alpha}$ and $\ge0$ off it. $\min_{|w|\le1/2}\mathrm{Re}(1+w)^2=\frac14$. Correct
    (O3 is optional).
13. **Proposition 9.6.** $|v_r|^2=P_{r\zeta_0}$, $\|v_r\|_2=1$, and the coefficients below $N$ vanish. Admissibility for $r$ near 1
    uses $\rho>0$. $\|e^{-W}v_r\|_2^2\to e^{-2\mathrm{Re}W(\zeta_0)}$, and $\sup_{|z|\le r_0}\mathrm{Re}W\ge\mathrm{Re}W(0)\ge m_0$. The
    sentence on $\rho=0$ is correct. Correct.
14. **The remaining case (l. 847) and §10.** Consistent with Theorem E, §8, Remark 8.2 and the open questions. Open question (2)
    (thick by arcs at one scale, constants independent of $M$) is a genuine subcase: such $F$ need contain neither a comb nor an arc
    of length bounded below.

### 4. Constants against the verified list
- Theorem E(ii) implies constructor Theorem 1, $\sqrt2\cdot51200^n\rho^{1/32}$, because $2e<51200$ and $\frac14\ge\frac1{32}$.
- Theorem E(i) implies constructor Corollary 4.3, $\sqrt2(100\cdot8^{m^2})^n\rho^{1/(8m)}$ with $m=\lceil6/\ell^2\rceil$: here
  $e/\ell\le100\cdot8^{m^2}$ and $\ell/2\ge1/(8m)$.
- The threshold $128q\log(2eq)$ is below the thresholds of constructor Theorem 2: $1024\log51200$ for $q=1$, and
  $6144q^2\log(100\cdot8^{576q^4})$ in general.

So every statement of the paper implies the verified statement it replaces. The stronger constants rest on the paper's own proofs,
which I checked completely (§3). Proposition 9.6 states exactly the verified constructor Proposition 6.1 (with $\rho>0$); its proof
follows blind Proposition 6 and is correct.

### 5. Scope and credits
- The credits match the coordinator's verdict:
  - Theorem E, and Theorem F for $q\ge2$, are "new as far as we can tell"; the case of an arc "may be known to experts" (l. 235).
  - Theorem F for $q=1$ and Corollary F.1 are "partly known", via Paley–Wiener and [Ko, Lemma 1] (l. 225, l. 235, Remark 9.4).
  - Averaging over rotations with an annihilating measure is "not claimed as new".
  - The pointwise analogue is called classical.
- Problem Q is not claimed solved: the abstract says "partial answer", §1.6 says "We do not answer Problem Q", and §10 says "Problem Q
  remains open". The open case is stated in §9.4 and in §10 (1) and (2).
- Each of the BEYOND items 1–9 in `STATUS.md` either has a complete proof in the paper, which I checked, or is an informal remark.
  Correctly absent: constructor §7, the blind file's 22.263, and the hostile auditor's 432.

### 6. References
- **[Ko].** The published text was behind a browser-verification page. I read the author's preprint arXiv:math/0012186v1
  (19 Dec 2000, same title) in /tmp. Its Lemma 1, inequality (8), reads: $\phi$ analytic in $D(0,5)$; $I$ an interval of length 1
  with $0\in I$; $E\subset I$ of positive measure; $|\phi(0)|\ge1$; $M=\max_{|z|\le4}|\phi|$. Then
  $\sup_I|\phi|\le(C/|E|)^{\ln M/\ln2}\sup_E|\phi|$. This is exactly the statement in Remark 9.4, after translating $x_0$ to $0$. [EV]
  cite it as "Lemma 1 in [21]" with [21] the published paper, which supports the numbering. DOI and bibliographic data are correct.
- **[EV].** Read arXiv:1609.07020v6 (29 Sep 2020; it points to the journal DOI) in /tmp. Theorem 4.1 uses $D(z_0,5)$, the maximum over
  $|z-z_0|\le4$, $|\phi(z_0)|\ge1$, and $(12/|A|)^{2\log M/\log2}$, which matches Remark 9.4. It is introduced with "where we refer
  for a proof" to Kovrijkine's thesis and [Ko], and Remark 4.2(3) gives the factor-2 caveat; hence C1. The publisher's page was
  blocked, so the published numbering was not checked directly. DOI and bibliographic data are correct (21 (2020), no. 12,
  3757–3790).
- **[PW].** DOI 10.1090/coll/019. Title, authors, series and year are correct. The theorem is used in its standard form.
- **[Na, Theorem 1.5, l. 1237–1246].** Lines 1237–1246 of `data/pdf/arch_paper.tex` (md5 347f6f8b717c4c5e0c658726c2e49bb3) are
  exactly Theorem 1.5, Turán's lemma for exponential sums.
- **[Ga, Ch. II].** Cited for the Poisson-majorant inequality in $H^p$ of the half-plane. This is standard; the reference is
  unchanged from version 1, and I did not re-check it page by page.
- All other references are unchanged from version 1.

### 7. Hygiene
- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 52) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5).
  pdfinfo gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
- **Acknowledgment.** l. 863 is byte-identical to the mandated sentence (equal md5 of the line).
- **Names.** In `main.tex` and the PDF text, names of technology companies, AI labs or their products occur only in that mandated
  sentence.
- **Build.** A clean build of a /tmp copy (pdflatex, three passes) gives no errors, warnings, undefined references or citations, and
  no overfull or underfull boxes. It has 21 pages, and its extracted text is identical to that of the committed `main.pdf`.
- **md5.** `STATUS.md` (version 2) lists the md5 values given at the top of this report, and they match the files.

### 8. Reproducibility and my own checks
- **Writer's scripts.** `code/check_v2.py` (28/28) and `code/check_constants.py` (44/44) were rerun from a /tmp copy; the outputs are
  byte-identical to the committed output files.
- **My script.** `code_audit1_v2/check_audit1_v2.py` uses numpy and mpmath, single-threaded, and runs in about 2 s; the folder is
  24 KB. Its output, `code_audit1_v2/check_audit1_v2_output.txt`, reports 20/20 checks passed:
  - **Lemma 9.1, 250 cases.** Atoms, norm, annihilation and $|\hat\mu(N)|\ge(\ell/e)^n$ hold; the maximal ratio
    $(\ell/e)^n/|\hat\mu(N)|$ is $0.368$.
  - **Theorem E(i), operator identities.** The multiplier identity, the vanishing head and the Minkowski step hold for random $h$.
  - **Theorem E(ii), comb identities.** The residue-class identity, the coefficient transfer, the comb as a preimage, and the comb
    integral inequality hold.
  - **Truncated extremal test of Theorem E(i).** This is evidence only, not a proof. A Lagrange-dual upper bound for
    $\sup|\hat h(N)|$, over $h$ with a given head and 400 tail coefficients, was computed for $\ell\in\{\frac12,\frac14\}$,
    $\rho\in\{10^{-2},10^{-3},10^{-4}\}$, and empty, dense and lacunary heads (24 cases). All values are below
    $\sqrt2(e/\ell)^n\rho^{\ell/2}$; the maximal ratio is $0.52$.
  - **Theorem F geometry.** In 3000 random configurations of $q$ intervals, the longest complementary arc times $2q$ is at least
    $1.0386$.
  - **Constants.** $128\log(2e)=216.72$; the implications of §4 hold for $q\le1000$ and 2000 values of $\ell$; Remark 9.3 gives
    2418.13; Remark 9.4 gives $\kappa=12.34$ and $1005.80$, and its algebra was tested at random points.
  - **Proposition 9.5.** The value of $R_k$ and $512/\pi^2=51.876$; $K$ equals the circle average of $Q$ (mpmath quadrature);
    $\int K=1$; $\|K\|_2^2=2/\pi^2$; the two integrals $\int x^2/\sinh^2$ and $\int x^2/\cosh^2$; the averages of $|\sin|$ and
    $\log|\sin|$; $K$ is even and positive.
  - **§9.4 weight and Proposition 9.6.** The weight inequalities hold, and $|v_r|^2=P_{r\zeta_0}$ with $\|v_r\|_2=1$.

### 9. Limits of this audit
- The published texts of [Ko] and [EV] were not accessible, so the statements were checked in the authors' arXiv versions.
- The search for an earlier statement of Theorem E was limited to the cited sources and their references. The paper's hedged wording
  ("as far as we can tell", "may be known to experts") is appropriate.

## Re-review of version 2, revision 1

**Verdict: PASS.** All three of my required fixes (M1, C1, P1) are correctly applied. The other audit's scope qualifications are
accurate. Nothing else changed in the paper, and the build is clean.

Re-reviewed files (commit `41b2fce`): `main.tex` md5 5082bc3013f94738230855b9a402ee97 (912 lines) and `main.pdf` md5
c3139111112bf76b69a04c44754cb357 (21 pp.).

Base: the first version-2 draft, `main.tex` md5 1d83ab3d4714d534e0fc1d85f93cc9db (commit `fba5abd`). The commit `4f9b0f8` named in
the request is not in this clone, so the diff was taken against `fba5abd`, whose `main.tex` has the md5 given in the request. I read
`REVISIONS.md` ("Version 2, revision 1") but not the other version-2 audit.

1. **Only the six listed passages changed.** `git diff fba5abd 41b2fce -- paper/semi-one-sided/main.tex` has six one-line hunks:
   l. 58 (abstract), l. 208 (§1.3), l. 238 (§1.6), l. 789 (§9.3), l. 792 (Remark 9.4) and l. 851 (§10). The line count is unchanged.
   A token-level diff of each line shows changes only in the phrases listed in `REVISIONS.md`. No theorem statement, constant or
   proof changed, and all label numbers and their page references are identical to my build of the draft.
2. **M1 (l. 789): applied verbatim.** "If $E$ is an interval of length $a$, we may assume, after translating $f$, that
   $E\subset[-\frac a2,\frac a2]$; then $\hat f_E$ is entire of exponential type $\pi a$ …".
3. **C1 (l. 792): applied, with the same content as my replacement text.** "Egidi and Veselić [EV, Theorem 4.1 and Remark 4.2]
   state this inequality … on the right, referring to Kovrijkine's work [Ko] for the proof; they remark that they could reproduce
   the proof only with this extra factor 2 in the exponent." This matches arXiv:1609.07020v6: Theorem 4.1 is introduced with "where
   we refer for a proof", and Remark 4.2(3) gives the factor-2 caveat.
4. **P1 (l. 208): applied verbatim.** "which preserve smallness on an arc of half the length".
5. **Scope qualifications from the other audit: accurate.**
   - **Abstract.** "when $F$ contains an arc of fixed length (with constants depending on its length) or a comb of equally spaced arcs
     (with absolute constants)". Theorem E(i) gives (L\*) with $C=\sqrt2e/\ell$ and $\vartheta=\ell/2$. Theorem E(ii) gives
     $C=2\sqrt2e$ and $\vartheta=\frac14$, independent of $M$ and $\alpha$.
   - **§1.6 and §10.** "when $F$ contains a comb, and when $F$ contains an arc of length bounded below, with constants depending on
     that bound (Theorem E)". An arc of length $\ge\ell_0$ contains one of length $\ell_0$, so Theorem E(i) with $\ell_0$ gives
     constants that depend only on $\ell_0$.
   - **Other mentions.** The remaining unqualified ones make no claim of absolute constants and are consistent with the new wording:
     §1.4, l. 230 ("removes every head without a logarithm"); Remark 8.2, l. 720 ("covers this head"); and §9.4, l. 847 ("an arc of
     length bounded below"). Optionally, l. 847 could also get "with constants depending on that bound", for uniformity.
6. **Build.** I built a /tmp copy with three pdflatex passes; all exit 0. There are no warnings, no undefined references or
   citations, no over- or underfull boxes and no rerun request. The result has 21 pages and 526077 bytes, and its extracted text is
   identical to that of the committed `main.pdf`. The two PDFs differ in 70 bytes only: the creation and modification dates and the
   document ID. pdfinfo gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty.
7. **Hygiene.** The author line (l. 52), `pdfauthor` (l. 5) and the acknowledgment (l. 863) are unchanged. The acknowledgment is
   byte-identical to the mandated sentence, and names of technology companies or AI labs occur only in that line.
8. **`STATUS.md`.** The section "Version 2: status" (l. 368–369) gives `main.tex` 5082bc3013f94738230855b9a402ee97 and `main.pdf`
   c3139111112bf76b69a04c44754cb357, 21 pp. Both match the files.
   - Housekeeping, not blocking: the header of "# Version 2" (l. 244–247) still says "awaiting two independent paper audits". It also
     lists the first-draft md5 values without marking them as the first draft. The status section at the end is current.

My optional items O1–O6 were not taken. They remain optional.
