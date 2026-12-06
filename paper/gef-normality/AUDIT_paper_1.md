# Paper audit 1 — `paper/gef-normality/main.tex` (18 pp.)

"Asymptotic normality of linear statistics of random complex zeroes for rough test functions", Paata Ivanisvili.

## Verdict: PASS WITH MINOR REVISIONS

No mathematical gap was found. I re-derived line by line the proofs of the mixed cumulant bound (**Theorem 1.6** in the compiled
paper; the audit request and the record call it "Theorem 1.5") and of the L^p theorem (**Theorem 1.4(a),(b)**; called "Theorem
1.3(a),(b)" there). Both are correct. This includes the weighted Kac–Rice formula with logarithmic weights, the logarithmic majorant,
Ursell decay via [NS12, Claim 3.3] and the Hölder step. The rest of the paper (§2, §4, Theorem 1.4(c), §6) is also correct; §7
is explicitly a sketch.

The required revisions are one inaccurate attribution and three local presentation defects. Line numbers refer to `main.tex`.

### Required revisions

1. **l.154: attribution.** The bullet "the Hölder argument of \cite[Claim~4.4]{NS12} gives the bound in terms of $L^k$ norms" is
   inaccurate. In the arXiv numbering the paper uses, [NS12, Claim 4.4] proves $|s_k(h)|\le C_k\|h\|_\infty^k A(\operatorname{spt}h)$.
   It bounds every factor by $\|h\|_\infty$ and integrates out $k-1$ points with the uniform bound of Claim 4.2. It contains no
   Hölder inequality. The $L^k$ bound of Lemma 3.6 (translate to $y_1$, then Hölder in $y_1$) is the paper's own variant. Suggested
   text: "a Hölder-inequality variant of the argument of \cite[Claims~4.2 and~4.4]{NS12} gives the bound in terms of $L^k$ norms".
   (l.861, which says that the bound of [NS12, Claim 4.4] is of area order, is correct.)

2. **Lemma 3.4, l.450–467: constants.**
   - (a) The statement (l.450–452) uses one constant $K'_n$ for both parts. In the proof, $K'_n$ is the constant of part (a); it is
     used as such in "(a) gives $|\mu^T(Y)|\le4K'_nr^*_n(d)\mathcal N(Y)$" (l.465). Part (b) is then obtained with the larger constant
     $\max(K''_n,4K'_n)\cdot2C^*_ne^{(\Delta^*_n)^2/2}$. Add "after enlarging $K'_n$" at the end of the proof, or give the constant in
     (b) its own name.
   - (b) l.467: "With $a=D/(n-1)$ and $b=\Delta^*_n$ this gives $r^*_n(d)\le\dots$". The quantity bounded is $r^*_n(d)$, not
     $r^*_n(D/(n-1))$. Take $a=d$ and use $d\ge D/(n-1)$ (so $\frac12a^2\ge\frac12D^2/(n-1)^2$), or state that $r^*_n$ is
     non-increasing.

3. **Notation clashes.**
   - (a) $\eta$ denotes an exponent at l.698 ("$\sum_kR_k^{-\eta}<\infty$ for every $\eta>0$") and a cut-off function from l.700
     on. Rename one of them.
   - (b) $c_1$ is defined at l.526 ($c_1=1+\int|y|\chi$, used in Lemma 4.1 and in the proof of Theorem 1.1). It is reused for an
     unrelated constant in Lemma 6.5(i) (l.760) and in the proof of Theorem 1.5 (l.812, l.816). Rename the second one, e.g. $c_5$.

### Recommended (optional) changes

4. **l.159.** "These results keep the margin $\varepsilon>0$" is slightly loose: [ZG26] proves the sum rules only and contains no central
   limit theorem. Suggested: "Combined with [KY26, Theorem 4.5], these identities give a central limit theorem for Hölder statistics
   of the zeros of $F$ that still requires the margin $\varepsilon>0$; neither paper addresses Q1–Q3."
5. **l.104.** By the definition at l.68, $C^1_0$ is the Lipschitz class, so the second sentence of Theorem 1.3 repeats the first.
   Write "In particular every compactly supported continuously differentiable $h\not\equiv0$ is normal", as in the abstract.
6. **l.169.** Add the convention $\Pi(\emptyset)=\{\emptyset\}$. It is used in (3.6) when $S_\mathsf Z=\emptyset$ and in the expansion
   of $\tilde\mu$ in the proof of Lemma 3.4. ($\mu(\emptyset)=1$ is already set at l.317.)
7. **l.186–188.** Janson's theorem is stated for sequences, while (MM) and (J) are stated for families $X_R$. Add "applied along an
   arbitrary sequence $R_j\to\infty$".
8. **l.71.** [NS11, footnote 1] says that, using the variance estimate, one readily extends the Sodin–Tsirelson *result* to
   $W^2_2$. "Their argument extends" is a slight paraphrase; "their result extends, by the variance bound," is closer.
9. **l.866–907.** The five books are listed without publisher names. This is acceptable, but many journals ask for them, and the
   house writing rule does not require omitting them.

### Note for the coordinator (not a paper revision)

The audit request, the coordinator note in `targets/gef-normality/AUDIT.md` and `paper/gef-normality/STATUS.md` call the mixed bound
"Theorem 1.5" and the L^p theorem "Theorem 1.3". In the compiled paper they are Theorem 1.6 and Theorem 1.4, because Corollary 1.2
shares the theorem counter. The Lipschitz theorem is Theorem 1.3 and the Besov theorem is Theorem 1.5.

---

## 1. Scope and method

- I read `targets/ROLES.md` first, then `main.tex` in full (910 lines) and the provided PDF.
- Record read: `targets/gef-normality/AUDIT.md`, `NOTE.md` and `audit_hostile.md`, the relevant parts of `constructor_A.md`, and the
  verdict tables of `blind_reconstruction.md` and `blind_reconstruction_2.md`.
- Catalog read: `catalog/papers/P064.md` and `catalog/openness/C1_random_zeros.md`.
- Primary sources:
  - NS11: `data/src/P064/main.tex`, plus the text of the journal version.
  - NS12: `data/src/P063/main.tex`.
  - NS10: `data/src/P067/ICM2010-final.tex`.
  - KY26: arXiv v2 TeX, compiled in `/tmp`.
  - ZG26: arXiv v2 TeX.
- I re-derived every step of §§2–6 by hand. One numerical check is reported in §2.1. §7 is a sketch and was checked for consistency
  only.
- `AUDIT_paper_2.md` was not read.

## 2. Mathematics

### 2.1 Preliminaries (§2)

- **(F1)–(F3).**
  - $T_wF$ has covariance $e^{z\bar z'}$, and $|T_wF(z)|e^{-|z|^2/2}=|F^*(z+w)|$.
  - The Edelman–Kostlan identity with $\Delta(|x|^2/2)=2$ gives (2.4).
- **Lemmas 2.1 and 2.2.**
  - Lemma 2.1 holds by Hermite interpolation.
  - Lemma 2.2 is a Bulinskaya-type count: $O(\delta^{-2})$ discs times $O(M^4\delta^6)$ gives $O(M^4\delta^4)$.
- **(F4).** $\rho_m\le C_m$ by [NS12, Thm 1.3], so all moments are finite.
- **Theorem 2.3 = [NS11, Thm 1.1].**
  - Constants in (V1)–(V3): (V2) uses $M\le\pi^3\zeta(3)|\lambda|^4$ and $\widehat{\Delta h}=-4\pi^2|\lambda|^2\hat h$, giving
    $\zeta(3)/(16\pi)$, which is the Forrester–Honner constant.
  - (V4): $\|K\|_1=\frac\pi4\zeta(3)$.
- **(D).**
  - It matches [NS12, Claim 3.3] exactly: arbitrary points $z_1,\dots,z_k$, arbitrary coefficients of $f(z_i)$ and $f'(z_i)$, and
    constants $\Delta(k)$, $C(k)$.
  - Optimising over $t$ gives $r_k(d)=2C^\sharp_ke^{-(d-\Delta_k)^2/2}$.
  - Mixed configurations are a special case: values at potential points, values and derivatives at zero points.
- **(H).**
  - $\|P\|_q\le(q-1)^{D/2}\|P\|_2$ holds for polynomials of degree at most $D$, since they lie in the chaoses of order at most $D$.
  - With $\|P\|_2\le\|P\|_1^{1/3}\|P\|_4^{2/3}$ this gives $\|P\|_2\le3^D\|P\|_1$.
- **Lemma 2.4 (Fock space).**
  - The conditional variance equals $\sup\{|f(0)|^2:\|f\|_\mathcal F\le1,\ f(w_l)=0\}$.
  - The test polynomial has $|p(0)|=\prod\min(1,|w_l|)$ and $\|p\|_\mathcal F\le2^m\sqrt{m!}$.
  - *Numerical check:* 3000 random configurations ($m\le5$, $|w_l|\in[0.003,6.3]$), 60-digit arithmetic, Schur complement of the
    normalised covariance. The smallest ratio of true conditional variance to the bound was 2.54, so the bound held in every case.

### 2.2 Theorem 1.6 (mixed cumulant bound), §3

**Lemma 3.1 (logarithmic majorant).**
- Hölder with exponents $2,2j,\dots,2j$ is correct.
- The derivative factor follows from (H) with $D=2m$ and $p_{W_Y}(0)\mathbb E_cP=\rho_m\le C_m$.
- Potential factor: the conditional variance of $F^*(x_i)$ given $W_Y=0$ equals that of $G(0)$ given $G(z_l-x_i)$, $l\le m$. Here
  $G=T_{x_i}F$ is a GEF and each $G(z_l-x_i)$ is a non-zero multiple of $F(z_l)$.
- Lemma 2.4 gives $\tilde s_i^2\ge\prod\min(1,|x_i-z_l|^2)/(4^mm!)$.
- $\tilde s_i\le1$, hence $|\log\tilde s_i|\le\frac12\log(4^mm!)+\sum_l\log^-|x_i-z_l|$. The constant $a_{j,m}$ is right.
- Continuity of $\mu$ and $\nu$ on $\cO_{j,m}$ follows from locally uniform Gaussian domination.

**Lemma 3.2 (weighted Kac–Rice formula with logarithmic weights).**
- *Step 1.* The hypotheses of (AW) hold for $Z(t)=(F(t_1),\dots,F(t_m))$ on $U_m$:
  - $Z$ is Gaussian with analytic paths;
  - $Z(t)$ is nondegenerate by Lemma 2.1;
  - $\det Z'(t)=\prod|F'(t_l)|^2$, the real Jacobian of a holomorphic map;
  - hypothesis (iv) follows from Lemma 2.2.
- The weight $\Phi(t)\prod_iG_{T,i}(y_i)$ is bounded and continuous; clamping makes $G_{T,i}$ continuous at $0$.
- The marks $(F(x_i))_i$ are jointly Gaussian with $Z$ and do not depend on $t$.
- The paper's (AW) is a correct special case of Azaïs–Wschebor Thm 6.4 as quoted in the record, where the constructor checked it
  against pp. 164–165 of the book. I could not consult the book myself.
- *Step 2.* On the left the integrand is dominated by $\|\Phi\|_\infty n_F(K)^m\prod|\bar U(x_i)|$, which has all moments. On the
  right it is dominated by $\widetilde\Psi p$ and then by $\nu\le K_{j,m}\mathcal N$, with $\mathcal N(x;\cdot)$ locally integrable. Dominated
  convergence is valid on both sides.
- *Step 3.* Two finite signed measures on $U_m\cap K^m$ that agree on $C_c(V)$ agree on Borel sets. The diagonals are null and carry
  no tuples of distinct zeros.
- *Step 4.* Fubini's theorem applies.

**Lemma 3.3 (decoupling).**
- The sandwich $(1\pm r)\Gamma_0$ follows from (D) with $L^I=a^*G_{Y_I}$ and $L^J=b^*G_{Y_J}$.
- $d>\Delta^*_n\ge\Delta_n$ because $r\le\frac14<2C^*_n$.
- Density comparison:
  - $|\det A^{-1}-1|\le Nr(1-r)^{-N-1}$;
  - $w^*A^{-1}w\ge\frac45|w|^2$;
  - $\frac43r|w|^2e^{-4|w|^2/5}\le\frac{40}{9e}re^{-|w|^2/2}$, with $\frac{40}{9e}\approx1.64\le2$;
  - hence the constant $D_N$, which is increasing in $N$.
- Doubling: the Jacobian $2^{j_\star+m_\star}$, the factor $p_{2\Gamma}(\sqrt2v',0)=2^{-N_\star}p_\Gamma(v',0)$ and
  $|\ell_i(\sqrt2v)|\le1+|\ell_i(v)|$ make the powers of 2 cancel exactly.

**Lemma 3.4 (Ursell decay).**
- (a) follows from (3.1), Lemma 3.1 and supermultiplicativity (3.2).
- (b):
  - The graph with threshold $D/(n-1)$ is disconnected.
  - By uniqueness of Möbius inversion, the Ursell function of $\tilde\mu$ is $w$, and $w(Y)=0$.
  - The telescoping step is correct.
  - Lemma 3.3 applies to $Y_{B_0}$ because $r^*_{|B_0|}(d')\le r^*_n(d)$ ($r^*$ is monotone in $n$ and $d$).
  - In every term the $\mathcal N$'s are taken over a partition of $Y$.
  - $(a-b)_+^2\ge\frac12a^2-b^2$ holds.
- Only the bookkeeping of the constants needs fixing; see revision 2.

**Lemma 3.5 (cumulant expansion).**
- The moment formula (3.6) follows from grouping equal indices and Lemma 3.2.
- The map $(\sigma,(\pi_C))\mapsto(\pi,\tau)$ is a bijection onto pairs with $\pi\in\Pi(S_\mathsf Z)$ and
  $\tau\in\Pi(S_\mathsf P\sqcup\pi)$. The inverse is given explicitly and the blocks are non-empty.
- Summation over $\tau$ via (3.1) and uniqueness in (2.1) complete the proof.

**Lemma 3.6 (integrated bound).**
- $\Theta$ depends only on differences, and Hölder in $y_1$ after translation is valid since $\sum1/p_k=1$.
- $\Theta\in L^1$:
  - $\operatorname{diam}^2\ge(n-1)^{-1}\sum|t_k|^2$;
  - each potential variable appears in exactly one logarithmic factor, and $\int\log^-|w|\,dA=\pi/2$;
  - the residual factor $\log^-|t_k|$ (when $y_1$ is a potential point) is integrable against a Gaussian.

**Proof of Theorem 1.6.**
- The exponents $q_i=k$ and $q'_B=k/|B|\in[1,k]$ sum to 1, and $\|\phi^{|B|}\|_{k/|B|}=\|\phi\|_k^{|B|}$.
- Weighted AM–GM gives $\|g\|_k^j\|\phi\|_k^m\le\|g\|_k^k+\|\phi\|_k^k$.
- $C_k$ does not depend on the supports.

**Conclusion.** Theorem 1.6 is completely proved. Only the attribution of the Hölder step (revision 1) and the constants in Lemma 3.4
(revision 2) need attention.

### 2.3 §4 (Theorem 1.1, Corollary 1.2, Theorem 1.3)

- **Lemma 4.1.**
  - $C_\chi,C'_\chi<\infty$ because $\chi$ radial implies $\nabla\hat\chi(0)=0$.
  - The $L^\infty$ bounds use $|y|^\alpha\le1+|y|$, so they are uniform in $\alpha$. The case $\alpha=0$ is correct.
  - The $L^2$ bounds follow from (2.6) and Theorem 2.3.
- **Theorem 1.1.**
  - (2.4) applied to $h_L(\cdot/R)$ gives $\bar n(R,h)=A_{g_R}+N_{\phi_R}-\mathbb E N_{\phi_R}$.
  - Exponents: $2-2k+(2-\alpha)(k-2)+2=-\alpha(k-2)$.
  - The constants depend only on $k$ and $\chi$, uniformly in $\alpha\in[0,1]$.
- **Corollary 1.2** follows from (MM). **Lemma 4.2** follows by monotone convergence.
- **Proposition 4.3.**
  - $R^4M(\lambda/R)\uparrow\pi^3\zeta(3)|\lambda|^4$, so $R\sigma\to s_h$.
  - The representation $\bar n(R,h)=A_{g_R}$ follows by $L^2$ approximation, using (V1) and (V4).
  - With truncation at $T=\log R$, the discarded part is $O(R^{-1}\|b_T\|_2)=o(\sigma)$ and the cumulants are
    $\lesssim(\log R)^{k-2}R^{2-k}$.
- **Theorem 1.3** follows from these. **Remark 4.4:** $\Delta|x|=1/|x|$, $|\hat h|\asymp|\lambda|^{-3}$, so $R^2\sigma^2\asymp\log R$.

### 2.4 §5: Theorem 1.4

**(a)**
- *Tail.* $\|h^>\|_2^2\le T^{2-p}\varepsilon(T)$, so $\operatorname{Var} n(R,h^>)\le C_MR^{4/p}\varepsilon(R^{2/p})=o(\sigma^2)$.
- *Main part.*
  - Theorem 1.6 with $g=0$ gives $|\kappa_k|\le C_kR^2\|h^{\le}\|_k^k$.
  - The split at $\delta T$ is correct, and $R^2T^{k-p}=R^{2k/p}$.
  - Hence $\limsup|\kappa_k|/\sigma^k\le C_kc^{-k}\delta^{k-p}\|h\|_p^p$, which tends to 0 as $\delta\to0$.
  - $\operatorname{Var} X_R/\sigma^2\to1$.
- *Conclusion.*
  - (J) applies with $m=\lfloor p\rfloor+1\ge3$; note $m>p$.
  - Janson's hypotheses hold: all moments are finite, the mean is 0, the variance tends to 1, and $\kappa_k\to0$ for all $k\ge m$.
  - Slutsky's lemma finishes the proof.

**(b)**
- Layer cake gives $\|h^>\|_2^2\le\frac p{p-2}wT^{2-p}$ and $\|h^{\le}\|_k^k\le\frac k{k-p}wT^{k-p}$.
- The ratio is $C_k\frac k{k-p}w(R^{2/p}/\sigma)^k\to0$.

**(c)**
- The identity for $\Delta(|x|^{-s}u)$ and the constant $C_\psi$ are correct.
- The Cauchy criterion via (V2) holds.
- Moments of $Y_\infty$ follow from (2.4), Minkowski's integral inequality and Fatou's lemma.
- Heavy tail: $\mathbb E\sum G_1(a)^q=\infty$ for $q\ge2/s$.
- $c_s=\|X_\infty\|_2\in(0,\infty)$.
- The consequence at l.122 ($h_s\in L^p$ for $s<2/p$) is correct.

### 2.5 §6: Theorem 1.5 (Hölder–Zygmund reading)

- **Parameters.** $\theta\in(\max(a,\frac12),1)$, $\theta<\beta a<1$ and $N_{k+1}\ge2N_k$ all hold.
- **§6.1.** The Lorentz embedding holds because $\|\vartheta_j\|_{L^{p',1}}\asymp2^{2j/p}$. Lemma 6.1 is correct.
- **Lemma 6.2.** $c_b=\pi^{b-1/2}\Gamma(\frac{1-b}2)/\Gamma(\frac b2)$, re-derived from the subordination formula.
- **Lemma 6.3.**
  - Line part: $(1+\frac2{1-b})t^{-b}$.
  - Bumps: the split at $|\zeta|=\Lambda_k/4\pi$ and the dyadic counting are correct.
  - The last sum converges for $J>\beta a/(\beta-1)$.
- **Lemma 6.4.**
  - $\|\widehat{h_0}\|^2_{L^2(\Omega_R)}\ge c'R^{2b-1}$.
  - Each bump contributes at most $R_k^{\beta a+\beta-2-J(\beta-1)}R^{-1/2}$.
  - Hence $\sigma^2\ge cR^{2\theta}$.
- **Lemma 6.5.**
  - (i) holds; it uses $\Lambda_k\ge4\pi$.
  - (ii) line part: $\sigma(R,h_0)\lesssim R^\theta=o(A_k)$ since $\theta<\beta a$.
  - (ii) later bumps: $R_k^{1-Q(1-\beta a)}=o(R_k^{\beta a})$ since $Q>1$.
  - (ii) earlier bumps: bounded by $C$, since $Q\ge\beta(2+a)$.
  - (iii) holds.
- **Lemma 6.6** (positive hole probability) is correct.
- **Proof of Theorem 1.5.**
  - $|V_k|\le2C_J\Lambda_k^{-J}/c_1$ on the hole event $H$.
  - The portmanteau theorem on closed sets gives $\mathbb P\{Z=0\}\ge p_{\rm hole}(1)$ for every subsequential limit $Z$.
- **Remark 6.7.** $q\in(4/(1+2b),1/b)$ is non-empty since $b<\frac12$, and $2/q<\theta$.

### 2.6 §7 (remarks)

§7.1 is explicitly a sketch (l.830), and the paper does not rely on it. It matches the route by which blind reconstruction 1 proved
the cumulant bound, and the pointwise sum rules of [ZG26].

§7.2 (l.856–861) is correct: $\sigma^2\asymp R$ for $\mathbf 1_{D(0,1)}$, while [NS12, Claim 4.4] gives $O_k(R^2)$.

## 3. Cited results and their exact hypotheses

| Citation in the paper | Checked against | Result |
|---|---|---|
| [NS11] Thm 1.1, Lemmas 2.1–2.2, Remark 2.4, Cor 2.5 ($o(R^2)$), Cor 1.3, Prop 5.2, Lemmas 4.1–4.2 ("cf."), §4 split, footnote 1, §1.2 | `data/src/P064` | numbers and contents correct |
| [NS11] Thm 1.2, quoted at l.72–74 | arXiv source and journal text | verbatim |
| [NS12] Thm 1.3, Thm 1.5, Claim 3.3, Claims 4.1–4.4, §4 | `data/src/P063` (claims share the theorem counter, numbered within sections) | correct; Claim 3.3 covers mixed configurations |
| [NS10] §1.3.3; theorem for $\alpha\ge0$; $C^0_0$ = bounded measurable | `data/src/P067` | correct (l.69, l.81, l.101) |
| [AW09] Thm 6.4 | record (book pp. 164–165) | paper's special case is a correct specialization |
| [Jan88] | zbMATH review of the theorem | (J) matches |
| [Jan97] Ch. V; [HKPV09] Cor 3.4.2, §2.4; [BCD11] Ch. 2 | standard statements | used correctly |
| [KY26] Assumption 4.2, Thm 4.5, condition (4.3), reference [47] | arXiv v2 TeX, compiled | quote at l.159 verbatim |
| [ZG26] | arXiv v2 TeX | description at l.159 and l.853 accurate |

Details for the rows that need them:
- **[NS12] Thm 1.3, Thm 1.5.** Thm 1.3 gives the uniform bound on $\rho_k$. Thm 1.5 assumes bounded, clustering correlations and
  $\sigma\ge R^\delta$.
- **[NS12] Claim 3.3.** It allows arbitrary points and arbitrary coefficients of $f(z_i)$ and $f'(z_i)$, so mixed configurations
  are covered.
- **[AW09] Thm 6.4.** The paper's version is a correct special case: discrete parameter space, marks independent of $t$, bounded
  continuous weight. I relied on the record for the book's exact wording.
- **[Jan88].** The theorem assumes $m\ge3$, $\mathbb E\to\mu$, $\operatorname{Var}\to\sigma^2>0$ and $\kappa_j\to0$ for all $j\ge m$. It is stated for
  sequences; see optional change 7.
- **[KY26].**
  - Assumption 4.2 contains the marginal identity (4.3).
  - Thm 4.5 assumes $\operatorname{Var}\ge CL^{-2\alpha+\varepsilon}$.
  - Reference [47] is NS11.
- **[ZG26].**
  - It proves $\int\rho^T_k(\cdot,w)\,dA(w)=-(k-1)\rho^T_{k-1}$ pointwise for every $k\ge2$.
  - In its own words, it "answers the marginal-identity part of Krishnapur and Yogeshwaran's question".
  - It contains no central limit theorem; see optional change 4.

## 4. Consistency with the verified record (`targets/gef-normality/AUDIT.md`)

Each result of the paper corresponds to a verified claim of the record:

| Paper | Record |
|---|---|
| Theorem 1.1 | Theorem C |
| Corollary 1.2 | Q2 (and bounded $h$ with $\sigma\to\infty$) |
| Theorem 1.3 with Proposition 4.3 | Q1, including the separate argument for $W^2_2$ that the record notes |
| Theorem 1.4(a), (b), (c) | the liminf $L^p$ statement, the weak-$L^p$ statement, Prop S / Z1 |
| Theorem 1.5 | Theorem Z, by blind 2's hole-probability route |
| Theorem 1.6 | Lemma M |

The record states Theorem C for $0<\alpha\le1$. The paper's $\alpha=0$ case is the same argument with $[h]_0=2\|h\|_\infty$, and its
consequence (bounded $h$ with $\sigma\to\infty$) is verified in the record.

The record's coordinator note says that Lemma M (Theorem 1.6) and Theorem 1.4(a),(b) are hostile-verified only, pending
`blind_reconstruction_3.md`. This audit re-derived the three proofs line by line and found them correct. That is an additional
independent check, but it is not a blind reconstruction.

`blind_reconstruction_3.md` appeared only after my verification was finished, and I did not use it. I read only its Phase 1 status:
it lists all three items as proved independently, assuming [NS12, Claim 3.3], [AW09, Thm 6.4] and [Jan88]. `AUDIT.md` does not
record this yet.

There is no overclaiming:
- §7 is labelled a sketch (l.156, l.830).
- The case $g=0$ of Theorem 1.6 is credited as a minor variant of [NS12] (l.156).
- The $W^2_2$ case is credited to [ST04] and [NS11, footnote 1] (l.107).
- The Hölder–Zygmund answer is stated as negative (abstract, l.127).
- Q3 is answered "in three readings" (abstract, l.110–121).
- The "compound-Poisson" description that blind 2 said must be dropped does not appear.

## 5. Quotations, attribution and the readings of Q3

- **Q1–Q3 quotation (l.77–80).** It is verbatim from [NS11, §1.4 "Few questions"], in both the arXiv source (l.369–376) and the
  journal text. The only change is that the internal reference is rendered as "Theorem 1.2", which l.81 explains.
- **[NS11, Thm 1.2] quotation (l.72–74).** Verbatim in both versions.
- **[NS10] version (l.81).** The paper correctly reports the condition $r^{2\alpha}\operatorname{Var} n(r,h)\to\infty$ and the theorem for
  $\alpha\ge0$.
- **Attribution.** l.154 needs fixing (revision 1); l.71 is a slight paraphrase (optional change 8). All other attributions are
  accurate:
  - [FH99] for the variance asymptotics;
  - [ST04] for $C^2_0$;
  - [NS12, Thm 1.5] for the power-growth result;
  - [NS11, Prop 5.2] for $|x|^\alpha\psi$;
  - [KY26] and [ZG26] as described above.
- **Readings of Q3 (l.110–127).** The presentation is fair.
  - The paper says, correctly, that $C^\alpha$ is not defined for $\alpha<0$ in [NS11] and [NS10], and translates the hypothesis to
    $\sigma>R^{2/p+\varepsilon}$.
  - It treats the Hölder–Zygmund space, the standard meaning of $C^\alpha$ for $\alpha<0$, and gives a counterexample there. The
    negative answer appears in the abstract, at l.127 and in Remark 6.7.
  - The $L^p$ and weak-$L^p$ readings are natural, since compactly supported $L^{p,\infty}$ functions lie in $B^{-2/p}_{\infty,\infty}$
    (l.111, §6.1). Their sharpness is shown by Theorem 1.4(c).
  - No reading is presented as "the" answer.

## 6. Novelty and bibliography

- **Status of the questions.**
  - The catalog lists P064-Q1, Q2 and Q3 as STILL OPEN.
  - [KY26] (online 17 Nov 2026) needs the power margin, and its authors write that they cannot yet claim it generalizes
    [NS11, Thm 1.2]; the quote was verified.
  - [ZG26] (Oct 2026) proves the sum rules and contains no CLT.
- **Searches (6 Dec 2026).**
  - arXiv queries combining GEF/zeros with linear statistics, normality, cumulants, Hölder or Lipschitz, and hyperuniform CLTs.
  - A general web search.
  - Citation-index lists of works citing NS11 (11), NS10 (2) and NS12 (12) since June 2025.
- **Results.** Nothing addresses Q1–Q3. The nearest new items are:
  - a 2026 paper on functions of bounded variation and hyperuniform point processes (variance estimates only);
  - a 2026 paper on Lipschitz-localized scores (a different setting);
  - a functional CLT for Hardy–Szegő zero counts (a different process);
  - a 2025 survey chapter;
  - papers on hole probabilities, smallest gaps, Weyl–Heisenberg zeros and random polynomials.

  The claim at l.159, "As far as we know, Q1–Q3 have not been answered before", is supported.
- **Bibliographic data, checked against DOI metadata:**
  - FH99: J. Phys. A 32 (1999) 2961–2981.
  - Jan88: Ann. Probab. 16 (1988) 305–312.
  - KY26: doi 10.1007/s13226-026-01080-9, online 2026-11-17, no volume yet; the entry correctly gives only the year.
  - NS10: ICM 2010, Vol. III, pp. 1450–1484.
  - NS11: IMRN 2011, no. 24, 5720–5759.
  - NS12: CMP 310 (2012), no. 1, 75–98.
  - ST04: Israel J. Math. 144 (2004) 125–149.
  - ZG26: arXiv:2610.23697; title and authors match.
  - Books: AT07, AW09, BCD11 (Grundlehren 343), HKPV09 (Univ. Lecture Ser. 51) and Jan97 (Cambridge Tracts 129) are correct apart
    from the omitted publishers (optional change 9).
- All 13 entries are cited, and there are no uncited entries.

## 7. Writing rules

- **Author.** The sole author is "Paata Ivanisvili" (l.45). The PDF author field matches; the creator and producer fields are empty.
- **Company, product, AI and tool names.** A case-insensitive search of `main.tex` finds only the prescribed one-sentence
  acknowledgment at l.864, the last line of text before the bibliography. The other matches are mathematical ("The main tool is…",
  "Tools from Gaussian analysis").

## 8. Compilation and rendering

- I copied `main.tex` to `/tmp/audit1` and ran `pdflatex` twice.
  - No errors, no undefined references or citations, no overfull or underfull boxes.
  - 18 pages; the extracted text is identical to the provided `main.pdf`.
- I inspected rendered pages 1, 7 and 10: formulas, the sans-serif label sets $\mathsf P$ and $\mathsf Z$, and the quotation blocks render
  correctly. Plain-text extraction garbles the sums in the statement of Lemma 3.6, but the rendered page is fine.

---

## Re-review of the revision

### Final verdict: PASS

All three required revisions are made correctly. I re-derived the corrected proof of Lemma 3.4: it is complete, and its constants
match the unchanged statement. None of the other changed passages introduces an error. A copy compiles cleanly in `/tmp`, and its
text is identical to the provided `main.pdf`. No revision remains required.

### R.1 What was compared

- Revised `main.tex`: 910 lines, md5 `025cc9aab9de4b61b1ba08b9df1b79fd`. Revised `main.pdf`: 18 pages, md5
  `754a2fbeb22d4bb97e49931d28f3e8b6`. Both match `REVISIONS.md`.
- Audited `main.tex`: read from the repository history (commit `e7dc6cc`, read-only access), 909 lines, md5
  `921e95abd7687171b12a868d31942b52`, as stated in `REVISIONS.md`.
- A full diff has 17 hunks, at new l.71, 104, 147, 154, 156, 159, 169, 190 (inserted), 458, 466, 468, 699, 761, 813, 817, 830–831
  and 843. Each is an item of `REVISIONS.md`; there is no other change.
- I compiled both versions. All 51 labels have the same numbers in both; only some page numbers shift by one.
- `REVISIONS.md` says that no statement was changed. Strictly, two statements were reworded, as requested and without change of
  content: the "in particular" sentence of Theorem 1.3 (l.104) and the name of the constant in Lemma 6.5(i) (l.761).

### R.2 The three required revisions

**Revision 1 (credit for the Hölder step, l.154 and l.156): made correctly.**
- l.154 now credits "Hölder's inequality in a base point (Lemma 3.6)". This describes the proof of Lemma 3.6: translate by $y_1$,
  then apply Hölder in $y_1$.
- I checked l.156 against [NS12] (`data/src/P063/main.tex`, l.1164–1316):
  - For $g=0$ we have $\mu^T=\rho^T$ and $\mathcal N\equiv1$. Lemma 3.4 is then the analogue of Claim 4.1 (decay of truncated
    correlations), and Lemma 3.5 is the analogue of Claim 4.3 (cumulant expansion).
  - Claim 4.2 is $\sup_{z_k}\int_{\mathbb C^{k-1}}|\rho^T_k|<\infty$, as described.
  - Claim 4.4 is $|s_k(h)|\le C_k\|h\|_\infty^kA(\operatorname{spt}h)$. Its proof bounds $|h|^{p_j}$ by $\|h\|_\infty^{p_j}\mathbf 1_G$ and
    applies Claim 4.2. There is no Hölder inequality.
- The quantitative comparison is correct.
  - In the proof of Theorem 1.4(a) (l.607–617), $T=R^{2/p}$ and $\phi_R=h^{\le}(\cdot/R)$. So $\|\phi_R\|_\infty\le R^{2/p}$ and
    $|\operatorname{spt}\phi_R|\le R^2|\operatorname{spt}h|$.
  - Under the hypothesis $\sigma\ge cR^{2/p}$, Claim 4.4 gives
    $|\kappa_k|\le C_kR^{2+2k/p}|\operatorname{spt}h|\le C_kc^{-k}|\operatorname{spt}h|\,R^2\sigma^k$. This bound is of exact order
    $R^2\sigma^k$ when $\sigma\asymp R^{2/p}$ and $\|\phi_R\|_\infty=R^{2/p}$, while (J) needs $o(\sigma^k)$.
- The case $\sigma\asymp R^{2/p}$ does occur.
  - The line part $h_0$ of §6 lies in $L^p$ for $p=4/(1+2b)$, because $p<1/b$ is equivalent to $b<\frac12$.
  - It has $\sigma(R,h_0)\asymp R^{1/2+b}=R^{2/p}$. The lower bound is in the proof of Lemma 6.4, the upper bound in the proof of
    Lemma 6.5(ii).
- There is no overclaim. The Hölder step is not called new, and the paper still credits [NS12, Claim 3.3] and [NS12, Claims 4.1
  and 4.3].

**Revision 2 (constants in Lemma 3.4, l.458–468): made correctly.** My re-derivation uses three constants:
$K=\max(1,\max_{j+m\le n}K_{j,m})$, $K^\circ_n=\sum_{\pi\in\Pi([n])}(|\pi|-1)!K^{|\pi|}$ and
$K''_n=D_{2n}\sum_\pi(|\pi|-1)!\,|\pi|\,K^{2|\pi|}$.
1. *Crude bound.* Each block of $\pi\in\Pi(Y)$ has $j_B+m_B\le n$, so Lemma 3.1 gives $|\mu(Y_B)|\le K\mathcal N(Y_B)$. With (3.1) and
   (3.2), $|\mu^T(Y)|\le\sum_\pi(|\pi|-1)!K^{|\pi|}\prod_B\mathcal N(Y_B)\le K^\circ_n\mathcal N(Y)$.
2. *The case $n=1$.* Here $K'_1=K^\circ_1=K$. Since $\operatorname{diam}Y=0$, (b) says the same as (a); $c_n$ is needed only for
   $n\ge2$.
3. *The case $n\ge2$, $r^*_n(d)\le\frac14$.* Each $\pi$ telescopes into $|\pi|$ terms.
   - The factor at $B_0$ is bounded by Lemma 3.3. Here $D_{2|B_0|}\le D_{2n}$ and $\nu\le K\mathcal N$. Also
     $r^*_{|B_0|}(d')\le r^*_n(d)\le\frac14$, because $C^*$ and $\Delta^*$ are non-decreasing in $n$ and $r^*$ is non-increasing in
     $d$.
   - The other factors are bounded by $K\mathcal N$ or by $K^2\mathcal N\mathcal N$, using $K\ge1$, $\mu(\emptyset)=1$ and
     $\mathcal N(\emptyset)=1$.
   - The majorants run over a partition of $Y$, so (3.2) applies. Hence $|\mu^T(Y)|\le K''_nr^*_n(d)\mathcal N(Y)$.
4. *The case $r^*_n(d)>\frac14$.* By step 1, $|\mu^T(Y)|\le K^\circ_n\mathcal N(Y)\le4K^\circ_nr^*_n(d)\mathcal N(Y)$. This removes the
   old circular use of $K'_n$.
5. *Both cases together.* $|\mu^T(Y)|\le\max(K''_n,4K^\circ_n)\,r^*_n(d)\,\mathcal N(Y)$.
6. *Gaussian factor.*
   - The inequality $(a-b)_+^2\ge\frac12a^2-b^2$ holds for $a,b\ge0$. If $a\ge b$, then $(a-b)^2-\frac12a^2+b^2=\frac12(a-2b)^2\ge0$.
     If $a<b$, then $\frac12a^2-b^2<0$.
   - Take $a=d$ and $b=\Delta^*_n$. Here $b\ge0$, because (D) has $\Delta_k\ge0$ (l.265).
   - Then $r^*_n(d)\le2C^*_ne^{(\Delta^*_n)^2/2}e^{-d^2/4}$.
7. *Diameter.* The disconnected graph gives $d\ge D/(n-1)$, so $e^{-d^2/4}\le e^{-D^2/(4(n-1)^2)}=e^{-c_n\operatorname{diam}(Y)^2}$. Hence
   (b) holds with $K'_n=2C^*_ne^{(\Delta^*_n)^2/2}\max(K''_n,4K^\circ_n)$.
8. *Part (a) with the same constant.* Since $C^*_n\ge1$ (l.404), $K'_n\ge8K^\circ_n\ge K^\circ_n$, and (a) follows from step 1. This
   matches the statement (l.450–454, unchanged), which uses one constant for both parts.
9. *Later use.* Lemma 3.5 uses (a), and Lemma 3.6 uses (b) with $K'_n$; both are consistent. The old slip "$a=D/(n-1)$" is gone.

**Revision 3 (notation clashes): made correctly.**
- *The exponent $\eta$.*
  - l.699 now says "every negative power of $R_k$ is summable in $k$". This is true, since $R_k\ge2^{2^{k-1}}$.
  - Lemma 6.5(ii) also uses the stronger fact that the tail $\sum_{k'>k}R_{k'}^{\beta a-1}$ is dominated by its first term. This
    holds for the same reason and is not affected.
  - $\eta$ now occurs only at l.701 and l.715, both times as the one-variable cut-off of §6.
- *The cut-off in §7.1.*
  - The undefined two-dimensional cut-off $\eta_T$ is replaced by $\psi_T=\psi(\cdot/T)$. Here $\psi$ is the function of Theorem
    1.4(c): $\psi\in C^\infty_c$, $0\le\psi\le1$, and $\psi=1$ on $D(0,\frac12)$.
  - For $q\in\{1,\operatorname{Re}z,\operatorname{Im}z\}$, $\Delta(q\psi_T)=q\Delta\psi_T+2\nabla q\cdot\nabla\psi_T$.
  - This function is supported in $\{T/2\le|x_1|\le\varrho T\}$, where $\operatorname{spt}\psi\subset D(0,\varrho)$. It is
    $O(T\cdot T^{-2}+T^{-1})=O(1/T)$, as the sketch states.
- *The constant $c_1$.*
  - $c_1$ now occurs only at l.527, 532 and 560 (Lemma 4.1 and the proof of Theorem 1.1).
  - The second constant is now $c_5$, used only at l.761, 813 and 817. The constant $c_0$ of Lemma 6.4 is a separate constant.
  - The family $c_n=1/(4(n-1)^2)$ of Lemma 3.4 is always written with the subscript $n$, so it does not collide with $c_2$ of §4.
    No action is needed.

### R.3 Other changed passages

- **l.71 (footnote).** The sentence now matches [NS11, footnote 1] (`data/src/P064/main.tex`, l.318–324): using the variance
  estimate, the Sodin–Tsirelson result extends to $W^2_2$.
- **l.104.** The tautology is gone. The new sentence follows from the first one and agrees with l.69 and the abstract.
- **l.147 (the norm in [NS11]).**
  - [NS11, Lemma 4.1] (l.1053–1089) states $\|h_H\|_\infty\lesssim\|h\|_{C^\alpha}R^{-\alpha}$ and
    $\|\Delta h_L\|_\infty\lesssim\|h\|_{C^\alpha}R^{2-\alpha}$, with the full Hölder norm.
  - The paper's Lemma 4.1 (l.529–532) has $c_1[h]_\alpha$ and $c_2[h]_\alpha$ for $\alpha\in(0,1]$.
  - The new sentence is therefore accurate. It also corrects the old text, which attributed the seminorm form to [NS11].
- **l.159 (ZG26).** All three assertions are correct:
  - [ZG26] contains no central limit theorem;
  - [KY26, Theorem 4.5] assumes $\operatorname{Var}\ge CL^{-2\alpha+\varepsilon}$;
  - neither paper addresses Q1–Q3.

  The paper leaves out the extra assertion in my suggested wording; nothing is lost.
- **l.169 ($\Pi(\emptyset)=\{\emptyset\}$).** The convention is consistent with every use:
  - (3.6) when $S_\mathsf Z=\emptyset$;
  - the expansion of $\tilde\mu$ when $B\cap I$ or $B\cap J$ is empty, which gives $\mu(\emptyset)=1$, as set at l.317;
  - the bijection in Lemma 3.5.

  It does not conflict with (2.1) and (2.2), which concern non-empty sets. The first formula of (3.1) is never applied to an empty
  configuration, because configurations have $n\ge1$ points.
- **l.190 (Janson).** The sentence is correct. Convergence in distribution as $R\to\infty$ is equivalent to convergence along every
  sequence $R_j\to\infty$. In the proofs of Theorem 1.4(a),(b), the hypotheses of (J) hold along every such sequence.
- **§7.1 (l.830–831).** The title now ends with "(sketch)". The first sentence says that the argument is not used elsewhere and is
  not given in full. Both statements are accurate:
  - the only reference to §7.1 is the pointer at l.156, which now says "a second route";
  - §7.2 uses only Theorem 1.1 and [NS12, Claim 4.4].

### R.4 Compilation and writing rules

- I copied the revised `main.tex` to `/tmp/gefnorm_rr1/build` and ran `pdflatex` three times. The second pass reported a changed
  bookmark file, which is routine. The final log has no errors, no warnings, no undefined references or citations, and no overfull
  or underfull boxes.
- The PDF has 18 pages. Its extracted text is identical to that of the provided `main.pdf`.
- Rendered pages 3, 10 and 17 display correctly. They contain l.147–156, Lemma 3.4 and §7.1.
- The PDF author field is Paata Ivanisvili; the creator and producer fields are empty.
- A case-insensitive search of the revised `main.tex` for company, product, AI and tool names finds only the prescribed one-sentence
  acknowledgment. It is now at l.865, the last line of text before the bibliography.
- The paper folder contains no third-party sources and no auxiliary files.

### R.5 Items not applied, and remaining points

- Optional item 9 (publisher names) was not applied, for the reason given in `REVISIONS.md`. I accept this; the item was optional.
- The note on theorem numbering concerns `targets/gef-normality/AUDIT.md`, not the paper, and remains for the coordinator. The
  record says "Theorem 1.5" and "Theorem 1.3"; the paper has Theorems 1.6 and 1.4.
- Optional style point: at l.154, "Hölder's inequality with respect to a base point" would read more smoothly than "in a base
  point".
- No revision remains required.
