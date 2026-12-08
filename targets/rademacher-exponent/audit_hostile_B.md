STATUS (2026-12-08, hostile auditor B, second pass): COMPLETE. Overall verdict: VALID WITH FIXES (all fixes are wording or scope
remarks outside the proofs). Theorem B (kappa* <= 3, log D <= C log^3 loglog, with random constants): VALID. Lemmas B1, B2,
Proposition B3, Corollaries B3', B5: VALID. Theorem B4 and the reduction remark: VALID. Corollary B4' and Remark B6: VALID WITH FIXES
(wording). Novelty: Theorem B, Lemma B1 and Theorem B4 are NEW AS FAR AS WE CAN TELL.

# Hostile audit B — rademacher-exponent (N080): `constructor_B.md` (Theorem B, kappa* <= 3)

Curated by Paata Ivanisvili

## 0. Version audited

- File `targets/rademacher-exponent/constructor_B.md`, md5 `2ae3b12675dfffe9e87a49132cb69f10`. I checked this twice, at the start
  and again before writing this file: the working copy and `git show e3f3fd6f:targets/rademacher-exponent/constructor_B.md` both have
  this md5. Commit e3f3fd6f is "constructor B (kappa* <= 3 claimed; audit pending)".
- Compared against:
  - The final paper `paper/rademacher-exponent/main.tex`, Sections 2, 4, 5 and 7: Definition 2.3 of admissible triples and of
    $D$, Lemma 2.4, Lemmas 4.2–4.4 and Remark 4.5, Lemmas 5.1–5.4, Proposition 5.5, Lemma 7.1, Lemma 7.3, Problem 7.4,
    Proposition 7.5 and Heuristic 7.7.
  - The NNS source `data/src/P090/`: main text Sections 2.3–2.7; Appendix A (approximate spectrum); Appendix B (local
    approximation); Appendix C (Lemmas C.1, C.2 and the proof of the spreading lemma), which is lines 591–801 of
    `appendices_inp_file_v1_3.tex`.
  - Nazarov's 1993 paper, `data/pdf/arch_paper.tex`, Chapter III: Lemmas 3.3, 3.4 and Corollary 3.5, lines 3483–3690.
  - Nazarov's 1995 preprint on large powers of the logarithm of lacunary series. I fetched it from a public web archive to `/tmp`;
    it is not stored in the repository.
- Method:
  - Every displayed inequality was re-derived by hand, and every numerical constant was re-computed.
  - I wrote three independent scripts (§9).
  - The constructor's script was re-run; its output is identical to `code_B/check_lemmaB1_out.txt`.
  - I used only the status line of `blind_reconstruction_B.md`, for the recommendation in §13; I did not read its body.

## 1. External inputs, re-checked in the sources

1. **NNS Lemma C.1** (`appendices_inp_file_v1_3.tex` l. 619–691).
   - The statement has the factor $M^{2n+1}$ (l. 626). The proof gives $M^{2n}$ (l. 648, 674, 689), as paper Remark 4.5(c)
     says.
   - The proof has three steps: local approximation $|g-p^J|\le M^n\Phi$ on each grid interval $J$; Nazarov's $L^2$ Turán lemma
     for $p^J-b$ (at most $n+1$ real frequencies) on each white $J$, with $e=E_\omega\cap J$ and $m(e)\ge\gamma|J|$; and the
     triangle inequality twice.
   - The hypotheses are only these: $g\in\mathrm{Exp}_{\tt loc}(n,\tau,\varkappa,L^2(\Omega))$, $M>1$, $1/(M\tau)\in\mathbb N$
     and $\gamma\in(0,1)$. **No relation between $\gamma$, $M$, $n$ and $\mu(E)$ is used.**
   - The trivial grid ($N=1$, $M=1/\tau$) is allowed.
   - The constructor's restatement (l. 55–64) is faithful. It is in the printed, weaker form with $M^{2n+1}$.
2. **Paper Lemma 4.3 (NNS Lemma 2.2).** $\|\Phi\|\le(C_2n)^{2n}\eps$, uniformly in $M$; all dependence on $M$ sits in the factor
   $M^{2n+1}$ of C.1. By paper Remark 4.5(a), the constants are absolute for every $n$.
   - *Notation clash, harmless:* the paper's $\ell=1/(\tau M)$ is the **number** of grid intervals, while the constructor's $\ell$
     is their **length** and its $N$ is the number.
   - The constructor's $\mathrm{Exp}_{\tt loc}$ is NNS's name for the paper's $\mathrm{Exp}$ (Definition 4.1).
3. **Paper Lemma 5.2 (small shifts), with $\varrho=\frac x2$.** We have $n\ge d(\frac x2)$ by (N1) and
   $\eps_0^2=\frac{2(n+1)}{\varrho}\int_E|f-b|^2=\frac{4(n+1)}{x}\int_E|f-b|^2$, as in the constructor.
4. **Other paper results used:**
   - Lemma 5.4, used in Proposition B3: if $(\mathrm C_E)$ fails, the ratio is at most $\frac3y$ for $y<\frac9{10}$.
   - Lemma 7.1(i), used in Theorem B4: the hypothesis $n\ge n_\sigma(\mu)$ is met with equality.
   - Lemma 2.4: $D\le2$ on $[\frac9{10},1]$.
   - Theorem 2.6 ($L^2$ Turán), used in Remark B6.
   - Theorem 1.1, used **only** for $\Lambda_*=\log D(x_*)<\infty$. Any finite bound works here, for example NNS Theorem 2.1.

   All of these were verified in the first pass (`audit_hostile.md`).
5. **NNS Lemma C.2** (l. 698–760). The black contribution is bounded by $(\frac nM+\gamma)\,m(B_\omega)$ (l. 733), so the losses
   are of size about 1 rather than proportional to $\mu(E)$. I confirmed that the constructor does not use C.2.

## 2. Lemma B1 — VALID

Line by line (constructor l. 68–83):
- **Splitting the shifted set.** $(G+s)\setminus G$ splits along $W\sqcup B$. The white part is $\le m(W\setminus G)$, and the
  black part is $\le\sum_{J\text{ black}}m((G+s)\cap J)$. Correct.
- **One black interval.** For black $J=[a,a+\ell)$ and $0\le s\le\ell$:
  $(G+s)\cap J=(G\cap[a-s,a+\ell-s))+s$ and $[a-s,a+\ell-s)\subset[a-s,a)\cup J$. Also $[a-s,a)\subset J_{i-1}$ because
  $s\le\ell$. So the bound $\le\min\{s,m(G\cap J_{i-1})\}+m(G\cap J)$ is correct.
- **Summing over black intervals.** Summing over black $i$ and using that $i\mapsto i-1$ is injective, the leak sum is at most the
  sum over all $i$. Correct.
- **Splitting at $\beta$.** At most $m(G)/(\beta\ell)$ indices have $m(G\cap J_i)\ge\beta\ell$, and each contributes $\le s$. The
  remaining indices contribute at most $m(G\cap(B_\beta)_\omega)$. Correct.
- **$N=1$.** Here $J_{i-1}=J$; the separate argument (black $\mathbb T$ gives the term $m(G)=m(G\cap B)$) removes the leak term.
  Correct.
- **Integration over $\omega$.** Measurability holds because $\omega\mapsto m(E_\omega\cap J)$ is measurable. The edge cases
  $s=0$, $s=\ell$ and $\gamma=1$ are fine.
- **Sharpness.** Equality is attained. For example, take $N=1$, $G=[0,\frac12)$, $s=\frac12$ and $\gamma,\beta\le\frac12$: both
  sides equal $\frac12$. The constructor's alternating example shows that the leak term is needed.
- **Numerics.**
  - The constructor's script, re-run: 1600 configurations, max ratio 0.6668, alternating configurations 0.5. This is identical to
    `code_B/check_lemmaB1_out.txt`.
  - My exhaustive check (§9) covers all $2^{16}$ subsets of $\mathbb Z/16$, every $N\mid16$, every integer $s\le\ell$ and every
    lattice threshold. Integer $\beta l$ is the worst case, because $B_\beta$ is constant on each threshold class and the leak term
    is smallest at the class's upper end. That is 329,121,792 checks: **0 violations, max ratio exactly 1**.
  - Hill climbing on $\mathbb Z/64$ and $\mathbb Z/256$ (500 parameter draws): 0 violations, max ratio 1.
- **Comparison with the literature.**
  - NNS C.2 bounds the black part by $(\gamma+\frac nM)\,m(B_\omega)$.
  - Nazarov 1993, Lemma 3.4 (arch_paper l. 3611–3636) proves $\mu(E\setminus(E+t))\le\mu(E_w)+(2\gamma+\frac{2n}M)\mu(E)$. There
    $E$ is the **uncontrolled** set, and "black" means that the controlled set has density $<\gamma$; the losses are proportional
    to the uncontrolled set, which is useful when that set is small.
  - Lemma B1 is the dual count, in the regime where the **controlled** set $E$ is small. Its losses are the mass of $E$ in sparse
    intervals plus a leak from $E$-mass in the preceding interval. Neither source contains it.

## 3. Lemma B2 — VALID

- **Threshold scale.** $x\mapsto x\log\frac{12}x$ is increasing on $(0,1]$ (its derivative is $\log\frac{12}x-1>0$) and tends to
  0, so $x_*$ exists. With $B=2000$, $x_*\approx4.57\cdot10^{-7}$ and $L_*\approx17.08\ge2e$ (§9). (3.1) follows from (N4).
- **Monotonicity of $K_C,K_S$.** This also needs $C_2\ge1$, which holds without loss of generality. The constructor states only
  $C_W\ge1$, so this is a cosmetic gap.
- **The shift $s_0$.**
  - $\Delta_t=\Delta_{-t}$ by measure preservation, so $\max_{[0,1/2]}\Delta=\max_{\mathbb T}\Delta$.
  - $t\mapsto\Delta_t$ is continuous, by $L^1$-continuity of translation, and $\Delta_0=0$. Hence a least $s_0$ with
    $\Delta_{s_0}=\frac x{2n}$ exists.
  - For $t\le\tau$ we have $kt\le s_0$, so $\Delta_{kt}\le\frac x{2n}$, and the progression set has measure $\ge\frac x2$. This is
    the same as the paper's Lemma 5.3. Finally, $\tau\le\frac1{2n}<1$.
- **Grid.**
  - If $M_n\tau\le1$: $N=\lfloor\frac1{M_n\tau}\rfloor\ge1$ and $M=\frac1{N\tau}\in[M_n,2M_n)$, since $N+1\le2N$.
  - If $M_n\tau>1$: $N=1$ and $M=\frac1\tau\in[2n,M_n)$.
  - In both cases $1<M\le16n^5$, and $\ell=M\tau\ge2n\tau>s_0$. Correct.
- **(3.2).**
  - $\widetilde E=E\cup W_\gamma$ depends only on $E$, $\gamma$ and $N$, and $N$ depends only on $s_0$ and $n$. So the limit
    $\eps\downarrow\eps_0$ is legitimate.
  - $\int_{\widetilde E}\le\int_E+\int_{W_\gamma}$, then C.1 with $\int_{W\cap E}\le\int_E$, $M^{2n+1}\le(16n^5)^{2n+1}$ and
    $\|\Phi\|^2\le(C_2n)^{4n}\eps^2$.
  - The triple $(\widetilde E,f,b)$ is admissible. Correct.
- **Case (C).**
  - Apply Lemma B1 with $s=s_0\le\ell$ and $\beta=\gamma=n^{-3}$. The leak coefficient is
    $\frac{s_0}{\gamma\ell}=\frac{n\tau\,n^3}{M\tau}=\frac{n^4}M\le\frac1{8n}$ when $M\ge M_n$; for $N=1$ there is no leak.
  - So the gain is $\ge\frac x{2n}-\frac x{8n}-\frac x{8n}=\frac x{4n}$, and $\mu(\widetilde E)\ge\psi(x)$. Correct.
- **Case (S).**
  - If $x^2\ge n^{-3}$, case (S) cannot occur: $\beta_E<n^{-3}\le x^2\le\frac x{32n}$. So in case (S), $x^2<n^{-3}$ and
    $B_{x^2}\subset B_{n^{-3}}$.
  - For intervals with $x^2\le\rho<n^{-3}$: $(1-\rho)\ell\ge(n^3-1)\rho\ell$, since $n^3\rho\le1$.
  - $m(E_\omega\cap(B_{x^2})_\omega)<x^2$.
  - Chain: $(n^3-1)(\beta_E-x^2)>(n^3-1)(\frac x{16n}-x^2)\ge(n^3-1)\frac x{32n}\ge x$. The middle step uses $x\le\frac1{32n}$,
    and the last uses $n^3-1\ge32n$, which holds for $n\ge6$ ($215\ge192$); in fact $n\ge BL\ge10^4$. Correct.
- **Bounds.**
  - $\log(1+X(1+Y))\le\log4+\log X+\log Y$ for $X,Y\ge1$.
  - The listed bounds on $\log X$ and $\log Y$ follow from $2n+1\le5BL$, $4n\le8BL$, $\log n\le\log(2B)+\log L$,
    $\log\frac{4(n+1)}x\le\log(12BL)+L$ and $\log\frac1{x^2}\le2L$. Correct.
  - Numerically, the empirical $C_5$ is about $1.5$–$1.8\cdot10^5$ for $C_W=C_2\in\{1,10,10^3\}$; it is dominated by $K_C$, and
    the $K_S$ part is about $2.5$–$2.9\cdot10^4$ (§9).
- **Toy check of the dichotomy** (§9). 1000 random multi-fibre sets with $n=3,6,7$, covering both grid branches and both cases:
  0 violations of the case (C) gain, of the case (S) intermediate and final bounds, of $M\in[M_n,2M_n)$, of leak $\le\frac x{8n}$
  and of the B1 instance.

## 4. Proposition B3 and Theorem B — VALID

- **Proposition B3.**
  - If $y>x_*$, the ratio is $\le D(x_*)$ by the definition of $D$ as a supremum over $\mu(E)\ge x_*$.
  - If $y\le x_*$, use Lemma 5.4 or Lemma B2 at $y$. Then use that $K_C,K_S$ are non-increasing, $\psi$ is increasing and $D$ is
    non-increasing; $\mu(\widetilde E)\ge\psi(y)\ge\psi(x)$ gives $D(\mu(\widetilde E))\le D(\psi(x))$. Correct.
- **Theorem B, the supremum argument.**
  - $S\ne\emptyset$ gives $x^\#\in(0,x_*]$. The choice of $x\in S$ is possible because $x^\#/(1+\frac1{4n(x^\#/2)})<x^\#$.
  - $n(x)\le n(x^\#/2)$ gives $\psi(x)>x^\#$. Every point $y>x^\#$ satisfies $\log D(y)\le F(y)$: either $y\notin S$, or $y>x_*$
    and then $\log D(y)\le\Lambda_*\le F(y)$.
  - The values $D(\psi(x))$ and $D(2x)$ are finite by paper Theorem 1.1.
  - $\Lambda_*\ge0$, because $E=Q$ gives $D\ge1$. Correct.
- **Steps 1–4.** I re-computed every constant.
  - $\frac1{4n}-\frac1{32n^2}\ge\frac1{5n}$ (as $n\ge2$) and $\frac1{5n}\ge\frac1{10BL}$.
  - $u\ge L-0.01$, $u^2\ge0.99L^2$ (as $L\ge5.4$), and $\log u\ge\log L-0.0019\ge0.99\log L$. This gives
    $\phi'\ge2.94L^2\log L$.
  - $u\ge0.87L$ (as $L\ge5.39$) and $\log u\ge\log L-0.14\ge0.86\log L$, so $3(0.87)^2(0.86)=1.953\ge1.9$.
  - $1.9\log2=1.317\ge1.3$, and $C_6\ge BC_5/0.29\ge C_5/1.3$.

  All correct.
- **Numerical check of the induction** (§9).
  - On 4001 log-spaced points $L\in[L_*,10^6]$, using exact mpmath differences and $C_6=BC_5/0.29$:
    - $\min[F(x)-F(\psi(x))]/\log K_C(x)=2.89$;
    - $\min[F(x)-F(2x)]/\log K_S(x)=2.7\cdot10^5$.
  - The smallest $C_6$ that works on the grid is about $3.8\cdot10^8$; the constructor's is $1.1\cdot10^9$.
  - The exact cost of the all-cheap branch, which dominates Proposition B3, is about $3\cdot10^8L^3\log L$ for
    $L\in[25,80]$. Meanwhile cost$/L^3$ keeps growing, from $8.4\cdot10^8$ to $1.33\cdot10^9$. So the $\log\log$ factor is
    intrinsic to this recursion, not an artifact of the bound; this agrees with constructor §7.1.
- **The displayed consequence.**
  - For $\nu\le\frac1{100}$: $L(\nu)=\log6+\log\frac2\nu\le3.6\log\frac2\nu$, and
    $\log L(\nu)\le\log3.6+\log\log\frac2\nu\le3\log(e+\log\frac2\nu)$.
  - $\Lambda_*$ is absorbed using $\log\frac2\nu\ge\log2$.
  - $(\mathrm{DI}_\kappa)$ for $\kappa>3$ follows by taking $b=0$; this is admissible for $f\ne0$, and $f=0$ is trivial.
  - Since $\kappa^*$ is an **infimum** (paper l. 80), **$\kappa^*\le3$ holds exactly**. This answers paper Problem 8.1 ("Is
    $\kappa^*\le3$?") affirmatively. $(\mathrm{DI}_3)$ itself remains open.

## 5. Corollaries B3', B5 — VALID

- **B3'.** The unrolling is rigorous by induction on the number of remaining $\psi$-steps.
  - Branches that pass $x_*$ before $2\nu$ end in the $e^{\Lambda_*}$ terminal.
  - Before passing $2\nu$ there is at most one doubling step. The number of $\psi$-steps is
    $\le\lceil\log2/\log(1+\frac1{4n})\rceil\le2.78n+1.35\le4n+1$.
  - $\min\{2\nu,\frac9{10}\}=2\nu$ for $\nu\le x_*$.
  - The prefactor is $O(L^2\log L)$.
- **B5(a)** is Theorem B.
- **B5(b).**
  - From (a): $2\lambda<C\Lambda^3\log(e+\Lambda)$.
  - If $\lambda<1$: $u<1$, so $2e^{-cu}\ge1$.
  - If $\lambda\ge1$: $u^3\le\lambda\le\lambda^3$ gives $u\le\lambda$, and $c^3\le1/C$ gives the contradiction.
  - Correct. This improves paper Corollary 1.2(b), which has $e^{-c\lambda^{1/4}}$.
- **B5(c).**
  - $\log(e+\lambda)/\sqrt\lambda$ is decreasing: the sign computation is correct, since $y\log y-2y+2e$ equals $e$ at $y=e$ and is
    increasing.
  - The substitution $\lambda=\lambda_pv^6$ gives $6p\lambda_p^pv^{6p-1}dv$.
  - $\Gamma(y)\le2(2y)^{y-1}$, hence $12p\,\Gamma(6p)\le2(12p)^{6p}$.
  - $\log(e+\lambda_p)\le\log(e+A^3)+4\log(e+p)$, and $12(4+\log(e+A^3))^{1/3}/(cA)\le1$ for large $A$.
  - The part on $\{|f-b|\ge1\}$ is $\le p^p$, as in the paper.

  Correct. The final sum $3(Ap)^{3p}\log^p(e+p)+p^p$ is not written out, but it is trivially $\le(C'p)^{3p}\log^p(e+p)$.

## 6. Theorem B4, Corollary B4', reduction remark

- **Theorem B4 — VALID.**
  - Lemma 7.1(i) applies. C.1 applies with $N=1$, $M=\frac1\tau>1$ and $\gamma=\frac\mu2<1$, so $W=\Omega_W\times\mathbb T$.
  - $\mu\le\frac\mu2+P(\Omega_W)$, so $P(\Omega_W)\ge\frac\mu2$.
  - $\|f(\omega,\cdot)-b(\omega)\|_{L^2(\mathbb T)}\ge\|f\|-|b(\omega)|$, by the triangle inequality, since $b(\omega)$ is constant in
    $\theta$. This is $\ge\frac{19}{20}\|f\|$.
  - The constant and its logarithm are correct ($2n+1\le5\sigma BL$, and $\log\frac{4(n+1)}{\mu^\sigma}$ is absorbed).
  - The "in particular" holds for all $\mu<1$, since $L\le3.58\log\frac2\mu$.
  - *Cosmetic:* "for every $\omega$, $\|f(\omega,\cdot)\|=\|f\|$" is true for the pointwise $L^2(\mathbb T)$-sum. For $f$ as an
    element of $L^2(Q)$, write "for a.e. $\omega$" (paper Lemma 2.1(a)). Nothing changes.
- **Corollary B4' — VALID WITH FIXES (wording only).**
  - The proof is correct. $\tau=\frac\ell{2n}<1$. The sub-arcs $[a,a+\ell'-nt]$ are disjoint and have length $\ge\frac{\ell'}2$
    because $nt\le\frac\ell2\le\frac{\ell'}2$. Then apply Theorem B4 with $\sigma=1$, and use $\log(2n)\le C+L$.
  - **Fix F2:** the sentence "This generalizes paper Lemma 7.3" (l. 270) is inaccurate. Paper Lemma 7.3 (l. 672–677) allows every
    $\ell\in(0,\frac14]$, with arcs of length in $[\ell,2\ell]$ and gaps $\ge\ell$. It gives one step with gain $\frac98$ at cost
    $\exp(C\log^2\frac{12}\mu)$, **independent of $\ell$**. B4' gives a complete bound whose cost $\exp(CL\log\frac1\ell)$ blows up
    as $\ell\to0$. Neither implies the other. Replace "generalizes" by "complements: for $\ell\ge\mu^A$ it gives the complete
    exponent-2 bound with no iteration".
  - *Minor:* in the NNS example, $\ell=2e^{-CN}\ge\mu=2^{1-N}e^{-CN}$. Write "$\ell\ge\mu$" rather than "$\ell\approx\mu^C$".
- **Reduction remark — VALID.** On $(\mathrm C_E)$ sets, Theorem B4 with $\tau=s_0/n$ gives $C_7L(L+\log\frac n{s_0})$. So
  $s_0\ge e^{-L^2}$ gives $O(L^3)$ and $s_0\ge x^A$ gives $O(L^2)$. Sets failing $(\mathrm C_E)$ have ratio $\le\frac3x$.

## 7. Remark B6 and the gap discussion (constructor §7)

- **Remark B6 — VALID WITH FIXES (scope wording).**
  - The computation is correct.
    - The cross term vanishes, because $\mathbb E[r(\cdot,\theta)1_X]=P(X)\,\mathbb E\,r(\cdot,\theta)=0$ by independence.
    - $\mathbb E[|r(\cdot,\theta)|^21_X]=2^{-s}\|r\|^2$.
    - Turán with $s$ frequencies has exponent $2s-1\le2s$.
    - $m(G)\|r\|^2\ge(m(G)/A)^{2s}\|r\|^2$ for $s\ge1$, and $s=0$ is trivial.
    - $s\le\log_2\frac1\mu$ and $m(G)\ge\mu$.
  - The statement is explicitly for $\int_E|f|^2$, i.e. $b=0$.
  - **Fix F3:** the conclusions "not extremal for the inequality" and "hard for the method, not for the inequality" should say "for
    $(\mathrm{DI}_\kappa)$, i.e. $b=0$". The spreading method bounds $D(\nu)$, which includes random constants. For $b\ne0$ the
    splitting fails, since $b$ may depend on $\xi_j$ with $j\notin S$, and then $\mathbb E[(p_S-b)\bar r\,1_X]\ne0$ in general.
    Whether $X\times G$ is easy for the random-constant inequality is not shown.
- **§7.1 — correct as an upper-bound accounting.** My recursion numerics (§4) corroborate it. The [heuristic] lower-cost claim and
  the two [sketch] implications (a), (b) are properly labelled. Their per-doubling arithmetic ($n\cdot n$, respectively
  $\frac n{\log n}\cdot n\log n$) is right.
- **§7.2 [heuristic] — Fix F4 (wording).** The constructor calls the paper's statement "superseded" (l. 305). But that statement,
  paper l. 743, is conditional: "with white intervals at a scale comparable to $n\tau/\Delta$". Theorem B works at scale
  $M\tau\le16n^5\tau\ll n\tau/\Delta=2n^2\tau/\mu$. Lemma B1 removes the premise; it does not refute the heuristic. Say "sidestepped
  (its premise is removed by Lemma B1)". The rest of §7.2 is heuristic and labelled as such.
- **§7.3** is fine. The conjecture is labelled, and the implication B7 $\Rightarrow\kappa^*\le3-\delta$ checks out:
  $L^{1-\delta}$ steps per doubling at cost $e^{CL\log L}$, over $O(L)$ doublings.
- **§7.4.** Items (a)–(c) are fine.
  - **Fix F5:** item (d) cites Nazarov's small-exceptional-set Turán lemma (cost $e^{O(n\eta)}$). That lemma is proved for
    **integer** frequencies on $\mathbb T$ (with $m(e)\ge\frac13$). The local polynomials $p^J$ have **real** frequencies on short
    intervals, where the analogue is open (`NOTE.md` l. 127–128). Add this caveat; the conclusion "not promising" is unchanged.
- **§8** (numerics) and **§9** (openness) are accurate; I re-checked both (§§9–10 below).

## 8. Quantifiers, random constants, reliance on unproved parts

- **Constants.** Every constant is absolute: $B$ (paper Lemma 5.1), $C_W$ (NNS C.1), $C_2$ (paper Lemma 4.3), the dimension
  constants, $x_*$, and $\Lambda_*=\log D(x_*)\le C\log^4\frac2{x_*}$.
- **Uniformity.** Every inequality is per admissible triple, and $D$ is a supremum over all triples. Nothing depends on the
  coefficients of $f$, or on $b$ beyond $\|b\|_\infty<\frac1{20}\|f\|$. So the result is uniform in $f$, $b$ and $E$.
- **Random constants.** Theorem B and B5 hold with random constants. $b$ enters only through paper Lemmas 2.4, 5.2 and 5.4, NNS
  C.1 (with $b\in L^2(\Omega)$) and the triangle inequality in B4. All of these are stated with $b$. B6 is for $b=0$ only (Fix F3).
- **Reliance.** The proofs use only verified results:
  - paper Theorem 1.1, for the finiteness of $\Lambda_*$;
  - paper Lemmas 2.1, 2.4, 4.3, 5.1, 5.2, 5.4, 7.1(i) and Theorem 2.6;
  - NNS Lemmas 2.1, 2.2 and C.1.

  Nothing heuristic or open is used in any proof: Heuristic 7.7, Problem 7.4 and Proposition 7.5 appear only in remarks.

## 9. Independent numerics (`code_hostile_B/`, run at `nice -n 10` under `timeout 600`, one core)

| Script | What it checks | Result (`*_out.txt`) |
|---|---|---|
| `check_B1_exhaustive.py` | Lemma B1, exhaustive on all $2^{16}$ subsets of $\mathbb Z/16$ (all $N$, $s$, lattice $\gamma,\beta$), plus hill climbing on $\mathbb Z/64$ and $\mathbb Z/256$ | 329,121,792 checks, 0 violations, max ratio 1 (sharp); climbing: 0 violations, max ratio 1 |
| `check_B2_dichotomy.py` | Lemma B2 measure part on (atoms)$\times\mathbb Z/K$: grid choice, leak $\le\frac x{8n}$, B1 instance, case (C) gain $\ge\frac x{4n}$, case (S) bounds | 1000 random sets ($n=3,6,7$; both grid branches and both cases): 0 violations |
| `check_recursion.py` | $x_*$, empirical $C_5$, the two induction inequalities on $L\in[L_*,10^6]$, exact cost of the all-cheap branch | margins 2.89 and $2.7\cdot10^5$; branch cost about $3\cdot10^8L^3\log L$ |
| `arxiv_search.py` | 11 arXiv API queries, newest first | no work on the exponent (§10) |

## 10. Literature and novelty

**Searches (2026-12-08):**
- OpenAlex: all works citing NNS (record W1975783709, 20 works), with titles and abstracts screened. The two 2026 journal items are
  qualitative users and were already in the first-pass list: Dostoglou–Valettas, arXiv:2510.08717; Michelen–Yakir,
  arXiv:2511.21455.
- arXiv API, 11 queries (`code_hostile_B/arxiv_search_out.txt`): "Rademacher Fourier series", random signs log,
  log-integrability, logarithmic integrability, distributional inequality, small shifts, Turán random signs, Rademacher small ball
  Fourier, Nazarov spreading, Rademacher Taylor series, random analytic functions range. None is about the exponent.
- Web searches for an improved exponent or a $\log^3$ bound found nothing.
- The first pass (`audit_hostile.md` §4: about 30 citing works and 15 TeX sources) found that every quantitative user quotes 6.
- Nazarov's own related works:
  - The 1993 paper, Lemma 3.4: the opposite regime, see §2.
  - The 1995 lacunary preprint: its main lemma gains $\frac\mu{4n}$ at cost $(An^5/\mu^2)^{3n}$. That is a $\mu$-dependent
    per-step cost, as in NNS, with no analogue of Lemma B1 or of the cheap/sparse dichotomy.

**Verdicts:**
- **Theorem B** ($\kappa^*\le3$; $\log D\lesssim\log^3\log\log$): **NEW AS FAR AS WE CAN TELL.** It improves NNS's 6 (the
  literature) and our own 4, and answers paper Problem 8.1.
- **Lemma B1: NEW AS FAR AS WE CAN TELL** as stated and used. It is elementary counting, the dual of Nazarov 1993 Lemma 3.4; the
  novelty is in its use, losses proportional to $\mu(E)$, so that $\gamma$ and $M$ can be polynomial in $n$.
- **Theorem B4 / Corollary B4': NEW AS FAR AS WE CAN TELL**, but modest: a single application of NNS Lemma C.1 on the trivial grid.
- B5 consists of new corollaries of Theorem B.

## 11. Verdict table

| Result | Verdict | Note |
|---|---|---|
| Lemma B1 | VALID | sharp (equality attained); exhaustive check |
| Lemma B2 | VALID | cosmetic: $C_2\ge1$ without loss of generality |
| Proposition B3 | VALID | |
| Theorem B ($\kappa^*\le3$) | VALID | constants and recursion re-checked; $\log\log$ is intrinsic to the recursion |
| Corollary B3' | VALID | |
| Corollary B5(a)–(c) | VALID | |
| Theorem B4 | VALID | cosmetic: "a.e. $\omega$" |
| Corollary B4' | VALID WITH FIXES | F2: "complements", not "generalizes", Lemma 7.3 |
| Reduction remark | VALID | |
| Remark B6 | VALID WITH FIXES | F3: conclusions are for $b=0$ |
| §7.1–§7.4 | labelled heuristics are fine | F4 ("sidestepped"), F5 (real frequencies) |
| Ledger (§10 of the constructor) | accurate | after F2–F5 |

## 12. Fixes (all minor and fully specified)

- **F1 (cosmetic).** In Lemma B2, also assume $C_2\ge1$, for the monotonicity of $K_C,K_S$. In Theorem B4, write "for a.e.
  $\omega$". In the write-up, note the clash between the constructor's $\ell$ and $N$ and the paper's $\ell$ in Lemma 4.3.
- **F2.** In Corollary B4', replace "generalizes paper Lemma 7.3" by "complements"; Lemma 7.3 covers arbitrarily short arcs at an
  $\ell$-independent per-step cost. Write $\ell\ge\mu$ for the NNS example.
- **F3.** In Remark B6, add "(for $b=0$, i.e. for $(\mathrm{DI}_\kappa)$)" to the conclusions; the random-constant version for
  $X\times G$ is not covered.
- **F4.** In §7.2(i), replace "superseded" by "sidestepped"; the paper's Heuristic 7.7 assumes white intervals at scale
  $\approx n\tau/\Delta$.
- **F5.** In §7.4(d), note that the small-exceptional-set Turán lemma is known only for integer frequencies.
- **F6 (optional).** In B5(c), write out the final sum $3(Ap)^{3p}\log^p(e+p)+p^p\le(C'p)^{3p}\log^p(e+p)$.

## 13. Overall verdict and recommendation

**Overall: VALID WITH FIXES.** I found no mathematical gap. The fixes are scope and wording remarks, none of them in the proofs of
B1, B2, B3 or Theorem B.

**Recommendation:**
- Record $\kappa^*\le3$, in the precise form $\log D(\nu)\le C\log^3\frac2\nu\log(e+\log\frac2\nu)$ with random constants, as
  **hostile-verified**. It answers paper Problem 8.1.
- Keep open: $(\mathrm{DI}_3)$ exactly, Problem 7.4 (DL with $\log^2$), and $\kappa^*<3$.
- The status line of the independent `blind_reconstruction_B.md` reports both H1 ($\kappa^*\le3$ with $\log\log$) and H2 (exponent
  2 for coarse sets) as VALID. After the two are compared, proceed to a paper revision (v2) that incorporates F1–F6. That revision
  should:
  - state Lemma B1 with the comparison to NNS C.2 and Nazarov 1993 Lemma 3.4;
  - present B4/B4' as complements of Lemma 7.3;
  - rephrase the conclusion of Heuristic 7.7.
