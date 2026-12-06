# Paper audit #1: `paper/backward-uniqueness/main.tex`

**Verdict: PASS WITH MINOR REVISIONS.**

Every theorem, lemma and proposition in the paper is correct, and every proof is complete. I checked them line by line and recomputed every constant. The main theorem states exactly what is proved, with the right quantifiers. All 21 references exist and support the claims attributed to them. The question and setting of Nazarov–Zumbrun are quoted verbatim, and their theorem, remark and section numbers are cited correctly. The paper compiles cleanly. The writing rules are respected.

The three required changes below are small overstatements in the prose. In each case a sentence claims slightly more than the attached proposition proves. None of them affects the main result.

## Required changes

**R1. The abstract claims more than Proposition 5.5 proves.**
- Location: abstract, `main.tex` line 35.
- Current text: "no nonlinearity for which this function is a solution can be differentiable at the origin".
- Problem: Proposition 5.5 assumes that $\mathcal F$ is **continuous**. The introduction states the result correctly (line 103: "No continuous map …").
- Fix, either of:
  - write "no continuous nonlinearity for which …"; or
  - drop "continuous" from Proposition 5.5. This works because differentiability at $0$ gives continuity at $0$. The identity $\mathcal F(\varepsilon e^{-\Theta}E(\Theta))=\varepsilon e^{-\Theta}\Gamma(\Theta)$ then holds for a dense set of $\Theta$, and $\Gamma,\eta$ are continuous. So Steps 0–3 pass to the limit and give the same bounds, and I checked that the conclusion stays true. Add one sentence saying this.

**R2. Some statements say "every spiral" where Proposition 5.5 needs finite extinction time $t'<\infty$.**
- Background: Definition 5.4 allows $t'=\infty$, and Step 4 (hence part (b)) uses $t'<\infty$. For $t'=\infty$ one can have $\sum k_n<\infty$. I see no obstruction to a $C^{1,\alpha}$ nonlinearity in that case, so the claim is unproved there.
- Places to fix:
  - Line 103: "for every solution of the spiral type used here" → "for every spiral (Definition 5.4) with finite extinction time".
  - Line 423 (Remark 5.6): "and for every spiral" → "and for every spiral with $t'<\infty$".
  - Abstract (line 35): "solutions of this spiral type" → "spirals of this type that vanish in finite time".

**R3. Step 0 of Proposition 5.5 transfers slightly more of Lemma 3.2(a) than is valid.**
- Location: line 391.
- Current text: "The proofs of Lemma 3.2(a),(c) … apply with $(k,q,\phi,q^n)$ replaced by $(k_n,q_n,\phi_n,\alpha_n)$".
- Problem: Lemma 3.2(a) also contains $\|\dot E\|\le k$. That bound uses $\eta\le k$, which is specific to the cosine profile with $L=\pi^2/(4k)$. It does not hold for a general $\phi_n$, and it is not needed.
- Fix: list only what transfers:
  - $E\in C^1$ and $\dot E=\eta E_n^\perp$ (Lemma 3.2(a));
  - $\langle AE,E\rangle=\alpha_na$ and identity (3.8) (Lemma 3.2(c)).

## Recommended (optional) changes

- **O1. Lemma 3.1(e) is proved but never used** (lines 184, 208–211). Either delete it, or use it. For example, add to Remark 5.6: "For the solution of Theorem 1.1, Lemma 3.1(e) shows that every admissible $\mathcal G$ has $\mathrm{Lip}(\mathcal G)\ge k=\gamma_0/8$. So the constant $\frac38\gamma_0$ is optimal for this trajectory up to a factor 3." This follows because $\mathcal G(0)=0$ and $\|\mathcal G(y)\|=\|y\|\,|P(L/2)|$ at the midpoints.
- **O2. Remark 5.7 omits its proof** (line 427). It asserts $\mathrm{Lip}(\mathcal F)\le\frac78\gamma$ and $\|\mathcal F(z)\|\le17(\log\frac{\varepsilon}{\|z\|})^{-1/2}\|z\|$ with "We omit the details". The sentence "the exponent 2 … cannot be improved" rests on these bounds. I checked them: they agree with Prop V of `constructor_A.md`, which the hostile audit also verified.
  - Suggested addition (6–8 lines). On the $N$-th annulus write $\mathcal F=F_{N-1}+\lambda_N(F_N-F_{N-1})$. Use $\mathrm{Lip}(F_N-F_{N-1})\le6k_{N-1}$, $\|F_N-F_{N-1}\|\le6k_{N-1}r_N$ and $\mathrm{Lip}(\lambda_N\circ\|\cdot\|)\le2/r_N$ (since $r_{N+1}\le r_N/2$). This gives the local constant $21k_{N-1}$. A segment argument then gives the global constant $21k_0\le\frac78\gamma$. For the modulus, use $\Theta_{N+1}\le\frac{\pi^2}{12}(N+N_0)^2$, which gives $18\pi/\sqrt{12}<17$.
  - Alternatively, phrase the remark as "one can show".
- **O3. Hedge the openness claims.** Write "to our knowledge" in "remains open" (abstract line 35; line 103; line 431).
- **O4. Line 55.** "In the last section of [NZ]" → "In Section 5 of [NZ]". The source has two appendix sections (A, B) after §5.
- **O5. Line 47.** Define $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$. The bracket otherwise clashes with the inner-product notation $\langle\cdot,\cdot\rangle$.
- **O6. Theorem 1.1.** Say "real $\ell^2$", or point to Remark 5.2(c) for complex scalars. Section 3 fixes real scalars.
- **O7. Step 1 of Proposition 5.5** (line 397). It says "As in the proof of Lemma 3.1(b)", but that proof gives an upper bound. Write the lower bound out: $|W|^2\ge\sin^2\phi\,(k\sigma+q\eta)^2+\cos^2\phi\,(k\sigma+q\eta)^2$.
- **O8. Notation overload (cosmetic).**
  - $M$ has four meanings: the formal operator in §1.4, Miller's $U^*PU$, $D\mathcal F(0)$, and $\int_0^1D\mathcal G$.
  - $P$ is the profile, Miller's coefficient perturbation, and the projections $P_{\mathcal K},P_{\mathcal R}$.
  - $T$ is the epoch length and Miller's extinction time.
  - "Positive" is used in the sense of positive definite; injectivity is also stated, so this is harmless.
- **O9. Bibliography style.**
  - Make "Arch. Rational Mech. Anal." ([BT], [Mi3]) and "Arch. Ration. Mech. Anal." ([ESS]) consistent.
  - Optionally add the publisher (Springer, Berlin) for LNM 316.

---

## 1. Scope and method

- **Version audited.**
  - `main.tex`: 507 lines, sha256 prefix `83261ad24394158e`, last changed in commit `c031889` (2026-12-06 07:06 UTC).
  - `main.pdf`: sha256 prefix `47d369846a0f554f`.
- **Read in full:**
  - `main.tex`;
  - the source TeX `data/src/P134/main.tex` (§1, §2 step 1, §4, §5, bibliography);
  - `targets/backward-uniqueness/constructor_A.md`, `AUDIT.md`, `audit_hostile_A.md`, `NOTE.md`, `literature.md`;
  - the first part of `blind_reconstruction.md`.
- **Not read:** `AUDIT_paper_2.md` (as instructed) and `constructor_B.md` (not needed).
- **Independent computations** (run in `/tmp`; nothing written to the repository except this file):
  - symbolic checks with sympy for a generic profile $\phi$;
  - numerical suprema with mpmath;
  - Crossref, OpenAlex, zbMATH and arXiv API queries;
  - web searches for the content of Miller (Bull. AMS 1973), Del Santo–Prizzi (2005) and the table of contents of Benyamini–Lindenstrauss.

## 2. Compilation

`latexmk -pdf` was run in a copy (`/tmp/audit1_compile`):
- exit code 0, 10 pages;
- 0 LaTeX or package warnings, 0 undefined references or citations;
- 0 overfull or underfull boxes;
- `pdftotext` of the fresh build is **identical** to `pdftotext` of the committed `main.pdf`, so the committed PDF matches the TeX;
- the layout of pages 1, 5 and 9 was inspected visually; there are no rendering problems;
- all 21 `\bibitem`s are cited, and all cross-references resolve to the intended objects. Examples: "(3.7) and (3.6)" in Step 0 are `eq:E` and `eq:P`, and "Section 5.4" is the open-problems subsection.

## 3. Fidelity to the source (Nazarov–Zumbrun, arXiv:2203.14862)

| Paper's claim | Source TeX | OK |
|---|---|---|
| Equation $(d/dt)(Ax)=-x+\mathcal G(x)$; $\mathbb H$ separable; $A$ bounded self-adjoint | `maineq`, l. 432–435 | ✓ |
| Weak $L^2_{loc}$ solution: $x\in L^2_{loc}$, $Ax\in H^1_{loc}$, equation in $L^2_{loc}$ | l. 442–443 | ✓ |
| Case of interest: $A$ one-to-one but not boundedly invertible | l. 447–448 | ✓ |
| Hypotheses (1.2): $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\frac14$, all $\sup\|D^j\mathcal G\|<\infty$ | `gprop`, l. 437–440 | ✓ (index renamed $k\to j$, harmless) |
| Main result is "Theorem 1.3": $C^\infty$ on $(0,\infty)$, exponential decay with all derivatives | `mainthm`; remarks share the theorem counter, so `Brmk`=1.1, `gammarmk`=1.2, `mainthm`=1.3 | ✓ |
| "[NZ, Remark 1.2]: $\frac14$ may be replaced by any $\gamma<1$" | `gammarmk`, l. 466–477 | ✓ |
| Boltzmann: $A$ = multiplication by $\xi_1/\langle\xi\rangle$ on a weighted $L^2$; $\mathcal G=B(x,x)$ [MZ, PZ]; "[NZ, §4]" | §4 `s:applications`, l. 1723–1745 (NZ cite MZ1 and PZ1, Z1) | ✓ |
| Backward-uniqueness question "i.e., whether $L^\infty(0,+\infty)$ solutions agreeing on $t\geq t'>0$ must agree on $t>0$" | l. 1785–1786 | ✓ verbatim |
| Block quote "We note that forward uniqueness … small Lipschitz norm." | l. 1790–1796, §5 `s:discussion` | ✓ verbatim; only `\ref{mainthm}`→"1.3" and `\cite{PZ1}`→`\cite{PZ}` changed |

The numbering was checked on the arXiv source. That source thanks the referees, so it is the post-refereeing text.

## 4. The main theorem matches the proof

Theorem 1.1 states: for all $\gamma>0$ and $\varepsilon>0$ there exist $A$, $\mathcal G$ and $x$ with the listed properties, where $t'$ is the explicit number $\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$. Each property is proved as follows.

- **The operator $A$.** It is bounded, self-adjoint, positive (definite), compact and injective (§3.1). It is not boundedly invertible: a compact operator on an infinite-dimensional space never is, and §3.1 also shows $\|Ae_n\|\to0$.
- **The value of $t'$.** $t'=T/k=\pi^2(1-k/2)/(4k^2)=\frac{16\pi^2}{\gamma_0^2}(1-\frac{\gamma_0}{16})$ (checked; $15\pi^2$ for $\gamma_0=1$).
- **The Lipschitz bound.** $\mathrm{Lip}(\mathcal G)\le3k=\frac38\gamma_0\le\gamma$ and $\mathcal G(0)=0$ (Prop 4.2 and Lemma 2.2).
- **Regularity.** $x\in C^1([0,\infty);\mathbb H)$ (Lemma 4.1(b)).
- **(i)** holds at every $t\ge0$, including $t=t'$, where $(Ax)'(t')=0=\mathcal G(0)$.
- **(ii) and (iii)** follow from Lemma 4.1(a) and (3.10).
- **The "In particular" clause** follows from Lemma 2.2. The two solutions differ at every $t\in[0,t')$, hence on a set of positive measure, which is what non-uniqueness of $L^2_{loc}$ classes requires.

The theorem answers the question as posed. The class is Lipschitz maps with small constant and $\mathcal G(0)=0$; the solutions are weak (in fact $C^1$), small in $L^\infty$; and $A$ is injective but not boundedly invertible. The paper does not claim failure for a prescribed $A$ (Open problems, "Prescribed operators"), and it does not claim anything about smooth $\mathcal G$.

## 5. Line-by-line mathematical check

### 5.1 Introduction (§1.3–1.4, heuristic and expository claims)

- **"$\exists\,\Lambda$-Lipschitz $\mathcal G$ ⟺ chord condition (1.3)."** Necessity holds because $g=\mathcal G\circ x$, which is continuous, so a.e. equality upgrades to everywhere. Sufficiency is Kirszbraun–Valentine. ✓
- **Free equation damps $e_n$ at rate $q^{-n}$, so the drift is toward slower modes.** ✓
- **Angular speed $\eta/\langle AE,E\rangle$; costs $\approx\eta$ and $\approx k$.** Consistent with the exact moving-frame components $\langle\Gamma,E^\perp\rangle=(k\sigma+(1-k\cos^2\phi)\eta)/a$ and $\langle\Gamma,E\rangle=-k\sigma\eta/a$. ✓
- **Forward-uniqueness energy computation.** ✓
- **"For positive $A$, backward uniqueness ⟺ the energy of a nonzero difference never vanishes in finite time."** ✓, given monotonicity.
- **"Closed range ⟹ backward uniqueness" (Prop 5.1); spectrum of $A$ is $\{q^n\}\cup\{0\}$.** ✓
- **Formal $w$-equation.** $w=A^{1/2}e$, $(Ae)'=-(I-M)e$ ⟹ $w'=-K^{1/2}(I-M)K^{1/2}w$. ✓ An $M(t)$ with $\|M(t)\|\le\mathrm{Lip}$ exists, e.g. the rank-one map $d\otimes e/\|e\|^2$. ✓
- **Miller's equation in NZ form**, recomputed:
  - $u=K^{-1/2}x$ and $\nabla u=Ux$, so $(Ax)'=K^{-1/2}u_t=K^{-1/2}\bigl(-Ku+\operatorname{div}(PUx)\bigr)=-x-U^*PUx$.
  - $U^*=-K^{-1/2}\operatorname{div}$, because $\int\operatorname{div}V=0$ on $\mathbb T^2$.
  - $U$ is an isometry, since $\|\nabla K^{-1/2}f\|^2=\langle KK^{-1/2}f,K^{-1/2}f\rangle$.
  - $\|M\|\le\sup_\zeta\|P\|$, and the mean of $u$ is conserved by periodicity.
  - All ✓. The sign "$-x-M(t)x$" is correct.

### 5.2 Section 2

- **Calculus facts.** Standard. ✓
- **Theorem 2.1 (Kirszbraun–Valentine).** Correctly stated: arbitrary nonempty $S$, same constant. ✓ The complex case via $\operatorname{Re}\langle\cdot,\cdot\rangle$ is also correct. ✓
- **Lemma 2.2.**
  - $\mathcal G_0$ is well defined and $\Lambda$-Lipschitz by (2.1).
  - $g=0$ on $(t',\infty)$, and $g(t')=0$ by continuity, so $0=x(t')\in S$ and $\mathcal G_0(0)=0$.
  - The weak-derivative argument is correct.
  - $A$ is only assumed bounded, which suffices. ✓
- **Converse remark.** ✓

### 5.3 Section 3

- **(3.1).** $L=\pi^2/(4k)=2\pi^2/\gamma_0$ ✓. Properties of $A$ ✓.
- **(3.2)–(3.5).** Each checked:
  - $\phi'=\frac{\pi^2}{4L}\sin\frac{\pi\ell}L=k\sin\frac{\pi\ell}L$ and $\phi(L-\ell)=\frac\pi2-\phi(\ell)$;
  - $|\eta'|\le k\pi/L=4k^2/\pi$;
  - $\sigma'=\eta\cos2\phi$, $a'=-2k\sigma\eta$ and $q\le a\le1$ (symbolic residuals $0$). ✓
- **Lemma 3.1, recomputed exactly:**
  - (a) $\sigma=\eta=0$ at both ends. ✓
  - (b) $|W|\le k\sigma+\eta\le\frac32k$, so $|P|\le\frac{3k}{2q}\le\frac{12}7k$. ✓
  - (c) The displayed formula for $W'$ agrees with $dW/d\ell$ for a **generic** $\phi$ (sympy residual $0$). The three terms have norms $\le\eta(k\sigma+\eta)\le\frac32k^2$, $\le k\eta\le k^2$ and $\le|\eta'|<\frac43k^2$ (since $4/\pi<4/3$). So $|W'|\le\frac{23}6k^2$, a Euclidean-norm bound by the triangle inequality. This removes the $\sqrt2$ of `constructor_A.md`, legitimately. Then $|P'|\le\frac87\cdot\frac{23}6k^2+\frac{64}{49}\cdot\frac32k\cdot k^2$, with $k\le\frac18$ in the last term, which equals $(\frac{92}{21}+\frac{12}{49})k^2=\frac{680}{147}k^2\le\frac{85}{147}k$. **All fractions verified exactly.** ✓
  - (d) $\frac{12}7+\frac{85}{147}=\frac{337}{147}=2.2925<3$. ✓
  - (e) $|P|^2\ge|W|^2\ge\frac12(\frac{3k}2)^2=\frac98k^2$. ✓ But (e) is unused (O1).
  - Numerical suprema (bounds in parentheses):

    | $k$ | $\sup\|P\|/k$ (1.714) | $\sup\|P'\|/k$ (0.578) | $\sup\|P-P'\|/k$ (2.293) | $\|P(L/2)\|/k$ ($\ge1$) |
    |---|---|---|---|---|
    | $1/8$ | 1.550 | 0.229 | 1.591 | 1.535 |
    | $1/16$ | 1.520 | 0.109 | 1.530 | 1.517 |
    | $1/80$ | 1.503 | 0.021 | 1.504 | 1.503 |

- **Lemma 3.2.**
  - (a) Both one-sided derivatives vanish at the nodes. ✓
  - (b) The isometry argument is correct, and $\Gamma$ is $C^\infty$ on each $J_n$ since $a\ge\frac78$. ✓
  - (c) Identity (3.8) and $\langle AE,E\rangle=q^na$ were verified by hand and symbolically for a generic $\phi$, which matters for the transfer in Prop 5.5. ✓
- **Moving-frame formulas.** $\langle AE,E_n^\perp\rangle=-q^nk\sigma$, $\langle AE_n^\perp,E_n^\perp\rangle=q^n(1-k\cos^2\phi)$, $\langle\Gamma,E\rangle=-k\sigma\eta/a$ and $\langle\Gamma,E_n^\perp\rangle=(k\sigma+(1-k\cos^2\phi)\eta)/a$ (sympy residuals $0$). ✓
- **Lemma 3.3.**
  - $\int_0^L\sin^2\phi=\int_0^L\cos^2\phi=L/2$ by the symmetry, so each epoch has length $q^nT$ and $\tau(nL)=T(1-q^n)/k\uparrow t'$.
  - $\tau$ never attains $t'$, so $\tau$ is a bijection onto $[0,t')$.
  - The inverse is $C^1$ with $\Theta'=1/\langle AE,E\rangle$. ✓

### 5.4 Section 4

- **Lemma 4.1(a).** ✓, including strict decrease on the closed interval $[0,t']$.
- **Lemma 4.1(b), the new direct proof that $x$ is $C^1$ at $t'$.**
  - If $\Theta(s)\in J_m$, then $\|\dot E-E\|=(1+\eta^2)^{1/2}$ (since $\dot E\perp E$), $e^{-\Theta(s)}\le e^{-mL}$ and $\langle AE,E\rangle\ge q^{m+1}$. So $\|x'(s)\|\le c_m=\frac{\varepsilon(1+k^2)^{1/2}}q(e^{-L}/q)^m$. ✓
  - $e^{-L}\le e^{-2\pi^2}\approx2.7\cdot10^{-9}<\frac78\le q$, so $c_m\downarrow0$. ✓
  - For $t<s<t'$ with $\Theta(t)\in J_n$, every $r\in[t,s]$ has $\Theta(r)\in J_m$ with $m\ge n$, so $\sup_{[t,s]}\|x'\|\le c_n$. The mean value inequality holds on $[t,s]\subset[0,t')$, and letting $s\uparrow t'$ uses continuity at $t'$ from (a). So the left difference quotient is at most $c_{n(t)}\to0$. The right derivative is $0$, and $x'(t)\to0$. **Correct and complete.** ✓
- **Lemma 4.1(c).** $g=\varepsilon e^{-\Theta}(E+A(\dot E-E)/\langle AE,E\rangle)=\varepsilon e^{-\Theta}\Gamma$ by (3.8). ✓
- **Proposition 4.2.**
  - Step 1: $h$ is continuous and piecewise $C^1$ with $\|\dot h\|\le3k\varepsilon e^{-\Theta}$; only finitely many nodes lie in $[\Theta_1,\Theta_2]$. ✓
  - Step 2 covers every case:
    - $s<t<t'$: radial monotonicity plus the triangle inequality;
    - $s<t'\le t$: $\|g(s)\|\le\frac{12}7k\|x(s)\|$;
    - $t'\le s<t$: trivial.
  - The bound is uniform over pairs that are arbitrarily many epochs apart, and the pair with $t=t'$ falls under the second case. ✓
- **Proof of Theorem 1.1.** ✓

### 5.5 Section 5

- **Proposition 5.1 (closed range ⟹ backward uniqueness; new).** Checked step by step.
  - For self-adjoint $A$ with closed range, $\operatorname{ran}A=(\ker A)^\perp$. $A_{\mathcal R}$ is a bounded bijection of $\mathcal R$, with bounded inverse by the open mapping theorem. ✓
  - $u=A_{\mathcal R}^{-1}P_{\mathcal R}(Ax)\in H^1_{loc}$, since $A_{\mathcal R}^{-1}P_{\mathcal R}$ is bounded linear. $P_{\mathcal K}(Ax)'=0$, because $Ax$ takes values in the closed subspace $\mathcal R$. ✓
  - $v=P_{\mathcal K}\mathcal G(u+v)$ a.e. For each $u$ the map $v\mapsto P_{\mathcal K}\mathcal G(u+v)$ is a contraction with constant $\lambda=\mathrm{Lip}(\mathcal G)<1$. From $\|\psi(u)-\psi(u')\|\le\lambda(\|u-u'\|+\|\psi(u)-\psi(u')\|)$ one gets $\mathrm{Lip}(\psi)\le\lambda/(1-\lambda)$. ✓
  - $u'=\Phi(u)$ a.e. with $\Phi$ Lipschitz. $d=u_1-u_2$ is absolutely continuous on compacts of $(0,\infty)$ and vanishes on $[t',\infty)$, since it is $0$ a.e. there and continuous. Backward Gronwall gives $d\equiv0$, and then $x_i=u_i+\psi(u_i)$ a.e. ✓
  - No boundedness of the solutions and no condition $\mathcal G(0)=0$ is needed; the paper claims neither. ✓
  - The remark that follows is correct: closed range ⟺ $0$ is not an accumulation point of $\sigma(A)$, and injective with non-closed range ⟺ dense non-closed range. ✓ This settles item (I2) of the hostile audit, which concerned non-injective finite-dimensional $A$.
- **Remark 5.2.**
  - (a) $x_c(t)=x(t/c)$ gives $\frac d{dt}(cAx_c)=(Ax)'(t/c)$. ✓
  - (b) The direct-sum operator is positive and injective. It is compact because the block norms $2^{-j}\to0$ make it a norm limit of finite sums of compact operators. Block $j$ equals the construction with $\gamma_0\to2^{-j}$ rescaled by $c=2^{-j}$. Rescaling preserves the chord condition, since $g_c(t)=g(t/c)$, and $\Lambda=\frac382^{-j}\le\gamma$. ✓
  - (c) ✓
  - (d) $\frac{337}{147}k=\frac{337}{1176}\gamma_0\approx0.2866\gamma_0<0.3\gamma_0$, and $\frac{12}7<\frac{337}{147}$ covers the pairs with $0$. ✓
- **Remark 5.3.**
  - From $\frac d{dt}\langle Ax,x\rangle=-2\|x\|^2+2\langle g,x\rangle$ and $\langle g,x\rangle=\|x\|^2\langle\Gamma,E\rangle=-\|x\|^2k\sigma\eta/a$, one gets the displayed formula with $N=1/\langle AE,E\rangle=q^{-n}/a$. ✓
  - Since $1\le1+k\sigma\eta/a\le1+k^2/(2q)$ and $t'<\infty$, extinction forces $N$ to be unbounded. In fact $N$ is nondecreasing ($a'\le0$, continuous at the nodes) and tends to $\infty$. ✓
  - The Dirichlet-quotient identity is correct. ✓
- **Definition 5.4 and Proposition 5.5 (merged smoothness obstruction; new as merged).**
  - Step 0. $E\in C^1$ needs only $\phi_n\in C^1$ with flat ends. $\tau$ is a $C^1$ bijection onto $[0,t')$. Continuity of both sides upgrades the a.e. identity to all $\Theta$. $\Gamma=0$ at the nodes, so $\mathcal F(r_ne_n)=0$, and $\mathcal F(0)=0$ since $r_n\to0$ by $\sum L_n=\infty$. ✓ (wording issue R3)
  - Step 1. $|W|^2\ge(k_n\sigma+q_n\eta)^2$ because $k_n\sigma+\eta\ge k_n\sigma+q_n\eta\ge0$, which uses $\phi_n\in[0,\frac\pi2]$ and $\eta\ge0$; and $a\le1$. ✓
  - Step 2. $\|Me_n\|\le\beta(r_n)$ and $\|Me_{n+1}\|\le\beta(r_{n+1})\le\beta(r_n)$, so $\|\Gamma\|\le\|ME\|+\beta(r_n)\le3\beta(r_n)$. ✓
  - (a) gives $k_n/2\le3\beta(r_n)$ (via the intermediate value theorem at $\phi_n=\frac\pi4$). ✓
  - Step 3. $\frac\pi2\le3\beta(r_n)L_n/q_n$, so $L_n\ge\pi q_n/(6\beta(r_n))\ge\pi/(12\beta(r_n))\ge\pi$ once $\beta(r_n)\le\frac1{12}$. ✓
  - Step 4. $t'\ge\sum\alpha_{n+1}L_n$, so $\alpha_n\to0$. $\log(1-u)\ge-2u$ on $[0,\frac12]$ (by concavity, the chord slope is $-1.386$), so $\sum k_n=\infty$. ✓
  - Step 5. On $[r_{n+1},r_n]$, $\beta\ge b_{n+1}$ and $\int dr/r=L_n$. The dyadic set $D$ has $\sum_Db_n\le2b_{n_1}$, and $n\notin D$ gives $b_{n+1}^2/b_n\ge b_n/4$. ✓
  - Consequences:
    - the $(\log)^{-p}$ case, using $\int u^{-2p}du<\infty$ for $p>\frac12$;
    - the $C^{1,\alpha}$ case, using $\beta(r)\le Cr^\alpha$ from the integral (or mean-value) formula;
    - the bounded-$D^2$ case, with $\alpha=1$.

    All ✓.
- **Remark 5.6.** Steps 0–1 indeed do not use differentiability, which gives $\mathrm{Lip}(\mathcal F)\ge\sup k_n/2$. ✓ (wording issue R2)
- **Remark 5.7.**
  - $k_n\le\gamma/24\le\frac18$, so Lemma 3.1 applies with $L_n=\pi^2/(4k_n)$.
  - $\alpha_n\le(N_0/(n+N_0))^3$ via $1-u\le e^{-u}$ and $\sum_{j<n}\frac1{j+N_0}\ge\log\frac{n+N_0}{N_0}$.
  - $L_n=\pi^2(n+N_0)/12$, so $t'\le\frac{\pi^2N_0^3}{12}\sum(n+N_0)^{-2}<\infty$.
  - The tails are $3k_N$-Lipschitz, by the Prop 4.2 argument with $\sup_{n\ge N}3k_n=3k_N$. $21k_0\le\frac{21}{24}\gamma=\frac78\gamma$, and the modulus constant is $18\pi/\sqrt{12}=16.32\le17$.
  - Sharpness: $\beta^p\lesssim(\log)^{-p/2}$ is integrable against $dr/r$ for $p>2$, while $\beta^2$ is not. So "the exponent 2 cannot be improved" is correct.
  - All consistent ✓; the details are omitted in the paper (O2).
- **Open problems.**
  - $M\in C^1([t_0,\infty);\mathcal L(\mathbb H))$ follows from NZ Theorem 1.3, since $x_i$ is $C^\infty$ with bounded derivatives on $[t_0,\infty)$ and $D^2\mathcal G,D^3\mathcal G$ are bounded. ✓
  - The flat-profile claim holds: $W$ is flat at both ends when $\phi_n$ is flat, so $\Theta\mapsto\varepsilon e^{-\Theta}\Gamma$ is $C^\infty$ across the nodes. ✓

## 6. Citations (all verified to exist; bibliographic data checked)

The metadata sources were Crossref DOIs, zbMATH Open, OpenAlex and the arXiv API.

| Key | Verified data | Claim in the paper | Supported? |
|---|---|---|---|
| AN1 | CPAM 16 (1963) 121–239, doi 10.1002/cpa.3160160204 | log-convexity method | ✓ |
| AN2 | CPAM 20 (1967) 207–229 | same | ✓ |
| BT | ARMA 50 (1973) 10–25 | backward uniqueness | ✓ |
| BL | AMS Colloq. Publ. 48 (2000), Zbl 0946.46002 | Chapter 1 (Lipschitz extensions) contains the Kirszbraun–Valentine theorem | ✓ |
| DP1 | JMPA (9) 84 (2005) no. 4, 471–491 | Osgood continuity is necessary and sufficient (zbMATH review: "this condition is also necessary") | ✓ |
| DP2 | Ann. Mat. Pura Appl. (4) 201 (2022) no. 1, 93–110 (Zbl 1485.35257); arXiv:2009.05659 (title matches) | "see also" | ✓ |
| ESS | ARMA 169 (2003) no. 2, 147–157 | half-space version, Navier–Stokes motivation | ✓ |
| Fi | J. Math. Sci. 106 (2001) no. 3, 3078–3086 | divergence-form elliptic counterexample | ✓ |
| Gh | Nonlinear Anal. 10 (1986) no. 8, 777–790 | backward uniqueness | ✓ |
| Ki | Fund. Math. 22 (1934) 77–108 | Euclidean case of the extension theorem | ✓ |
| Ku | PAMS 135 (2007) no. 8, 2415–2421 | backward uniqueness | ✓ |
| LM | Math. Scand. 8 (1960) 277–286 | origin of abstract backward uniqueness | ✓ |
| Ma | Math. Phys. Anal. Geom. 1 (1998) no. 3, 273–292 | divergence-form elliptic counterexample | ✓ |
| MZ | KRM 2 (2009) no. 4, 667–705 | Boltzmann coordinate change (as cited by NZ) | ✓ |
| Mi1 | LNM 316 (1973) 85–101 (Symposium on non-well-posed problems and logarithmic convexity, Edinburgh 1972; Zbl 0265.35019) | Miller's constructions | ✓ |
| Mi2 | Bull. AMS 79 (1973) 350–354 | Theorem 1 there. Coefficients $C^\infty$ in $(x,y)$, $A(t),C(t)$ Hölder-$\frac16$ in $t$, ratio arbitrarily close to 1. $u\in C^\infty$, $u=0$ for $t\ge T$, never $\equiv0$ on open sets before $T$. All functions $2\pi$-periodic. Step $n$ passes from $\propto\cos\lambda_nx\,e^{-\lambda_n^2t}$ to $\propto\cos\lambda_{n+1}y\,e^{-\lambda_{n+1}^2t}$. | ✓ (every detail matches) |
| Mi3 | ARMA 54 (1974) 105–117 | full version | ✓ |
| NZ | KRM 15 (2022) no. 4, 729–752, doi 10.3934/krm.2022012 (Zbl 1491.35344, which links arXiv:2203.14862) | source | ✓ |
| Pl | Bull. Acad. Polon. Sci. Sér. Sci. Math. Astronom. Phys. 11 (1963) 95–100 (Zbl 0107.07901) | elliptic, Hölder coefficients, no unique continuation (also confirmed by Miller's introduction) | ✓ |
| PZ | KRM 12 (2019) no. 1, 1–36 | $H^1$ stable manifolds | ✓ |
| Va | Amer. J. Math. 67 (1945) 83–93 | Hilbert-space extension theorem | ✓ |

Titles match the published titles, including "selfadjoint" (Bull. AMS) versus "self-adjoint" (ARMA) for Miller.

The novelty statement is suitably hedged ("We are not aware of earlier examples …") and agrees with `literature.md`.

## 7. Clarity and completeness

- **Strengths.**
  - The paper is well organized and self-contained. The reduction to the chord condition (Lemma 2.2) and the radial-monotonicity argument (Prop 4.2) are presented cleanly.
  - Every proof is complete at referee level. The only proof deferred is that of Remark 5.7, which is labeled "We omit the details".
  - The scope is stated honestly: smooth $\mathcal G$ and prescribed $A$ are left open.
- **Minor points.** These are listed in O3–O9 above. Two more:
  - the heuristic §1.3 uses $k,\eta,E,L$ before their definitions, which is acceptable for an overview;
  - $\mathrm{Lip}(\cdot)$ is used without a definition, which is standard.

## 8. Writing rules

- The sole author is "Paata Ivanisvili" (TeX `\author` and PDF `/Author`).
- There is no `\address`, `\email`, `\thanks` or `\date`, so there are no affiliations or e-mails to be wrong.
- Company or product names appear only in the final acknowledgment line, exactly "This work was done with Grok Bot and Cursor agents." A grep of the TeX and of the PDF text for other company or AI names found nothing.
- The PDF metadata `/Creator` and `/Producer` are empty.

## 9. Summary for the coordinator

| Item | Result |
|---|---|
| Mathematical correctness | Correct throughout. New material verified: $85/147$, $337/147$, the $C^1$ proof at $t'$, Prop 5.1, Prop 5.5, Miller translation, Remarks 5.2/5.3/5.7 |
| Theorem as stated equals what is proved | Yes |
| Source fidelity (quotes and numbering) | Exact |
| Citations | 21/21 exist and support the claims |
| Compiles | Yes, clean; committed PDF in sync |
| Writing rules | Satisfied |
| Required changes | R1–R3 (wording precision only) |

---

## Re-review of revised version

**Final verdict: PASS.**

All three of my required changes are made correctly. The revisions introduce no mathematical error. One optional wording point remains (see the end of this section).

**What was re-reviewed.**
- Revised `main.tex`: 511 lines, sha256 prefix `d79d9e470ff48d58`. Revised `main.pdf`: 376 956 bytes.
- I compared it with the version audited above (commit `c031889`) using a read-only `git diff`: 44 lines inserted and 40 deleted. I re-read every changed passage in context.
- I also read `REVISIONS.md`. I did not read `AUDIT_paper_2.md`.

### My required changes

**R1 is done.**
- The abstract now reads "no **continuous** nonlinearity for which this function is a solution can be differentiable at the origin". This matches Proposition 5.5 and the *Smoothness* paragraph of §1.4.

**R2 is done.** All four "every spiral" statements now carry the finite-extinction-time condition, and each matches Proposition 5.5:
- Abstract: "spirals of this type that vanish in finite time are incompatible with $C^{1,\alpha}$ nonlinearities".
- §1.4 *Smoothness*: "for every spiral (Definition 5.4) that vanishes in finite time …".
- Remark 5.6: "for every spiral with $t'<\infty$".
- §5.4 has two consistent rewordings: in *The smooth case*, "a spiral that vanishes in finite time, paired with the zero solution"; in *Intermediate regularity*, "a spiral that vanishes in finite time and has $\inf_nk_n>0$". Both follow from Proposition 5.5. In the smooth case it applies because NZ's hypotheses (1.2) bound $D^2\mathcal G$. In the $C^1$ case it applies because $\mathcal G$ is differentiable at $0$.
- Remark 5.6 also gained a new claim, which I checked: the Step 0 identity and the Step 1 bound use neither differentiability nor $t'<\infty$. This is true because $\mathcal F(0)=0$ needs only continuity and $r_n\to0$, which follows from $\sum L_n=\infty$. So $\mathrm{Lip}(\mathcal F)\ge\sup_nk_n/2$ holds for every spiral.

**R3 is done.** Step 0 of Proposition 5.5 is rewritten. It now defines $\eta,\sigma,a\in[q_n,1],W,P,\Gamma$ epoch by epoch and transfers only the following:
- $E\in C^1$ with $\dot E=\eta E_n^\perp$. This needs only $\phi_n\in C^1$, $\phi_n(0)=0$, $\phi_n(L_n)=\frac\pi2$ and $\phi_n'=0$ at both ends.
- $\langle AE,E\rangle=\alpha_na\in[\alpha_{n+1},\alpha_n]$.
- Identity (3.8). Its coefficient computation in Lemma 3.2(c) holds for a generic profile (sympy residual $0$, §5.3 above), and $\alpha_n$ cancels.

From these, Step 0 derives what it needs:
- $\tau$ is a $C^1$ bijection of $[0,\infty)$ onto $[0,t')$ with $C^1$ inverse, since its derivative is continuous and at least $\alpha_{n+1}>0$ on $J_n$;
- the chain rule then gives $x\in C^1([0,t'))$ and $(Ax)'+x=\varepsilon e^{-\Theta}\Gamma$.

Each step is correct. The cosine-specific bound $\|\dot E\|\le k$ is no longer claimed, and Lemma 3.2(b) is no longer invoked.

### Other revisions (no new errors)

**Remark 5.7: the new gluing sketch is correct.** I re-derived every constant.
- *Setup.* $k_n=3/(n+N_0)\le3/N_0\le\gamma/24\le\frac18$, so Lemma 3.1 applies with $(k,L)=(k_n,L_n)$.
- *Finite extinction.* $\alpha_n\le\exp(-\sum_{j<n}k_j)\le(N_0/(n+N_0))^3$, and $t'\le\frac{\pi^2N_0^3}{12}\sum_n(n+N_0)^{-2}<\infty$.
- *Tails.* The $N$-th tail is exactly the set of trajectory points with $\|z\|\le r_N$, together with $0$, because $\|x\|=\varepsilon e^{-\Theta}$ decreases strictly. Its data are $3k_N$-Lipschitz by the argument of Prop 4.2, since $k_n$ decreases and $\frac{12}7k_N\le3k_N$ handles the pairs with $0$.
- *Gluing.*
  - On each sphere $\|z\|=r_N$ both formulas give $\mathcal F_{N-1}$, so the definition is consistent.
  - The supports are as stated: $\psi_N$ equals $\lambda_N$ on the $N$-th annulus and $1-\lambda_{N+1}$ on the $(N+1)$-th, so $\operatorname{supp}\psi_N\subset\{r_{N+2}\le\|z\|\le r_N\}$.
  - Trajectory points in the $N$-th annulus lie in both the $(N-1)$-th and the $N$-th tail, so $\mathcal F$ interpolates all the data.
- *Local constant.* On the $N$-th annulus the Lipschitz constant is at most $3k_{N-1}+\frac2{r_N}\cdot6k_{N-1}r_N+6k_{N-1}=21k_{N-1}$. The bound $r_{N+1}\le r_N/2$ holds because $L_N\ge\pi^2N_0/12\ge6\pi^2>\log2$.
- *Segment argument.* A segment that avoids $0$ meets only finitely many spheres, each at most twice, since the norm is strictly convex. For a segment through $0$, use $\|\mathcal F(z)\|\le3k_{N-1}\|z\|$. Then $21k_0=63/N_0\le\frac78\gamma$.
- *Modulus.* $3k_{N-1}=\frac9{N+N_0-1}\le\frac{18}{N+N_0}$ (as $N+N_0\ge2$). Also $\Theta_{N+1}=\frac{\pi^2}{12}\bigl((N+1)N_0+\frac{N(N+1)}2\bigr)\le\frac{\pi^2}{12}(N+N_0)^2$, and $18\pi/\sqrt{12}\approx16.32<17$.
- *Sharpness.* $\beta(r)\le17(\log\frac\varepsilon r)^{-1/2}$ makes $\int\beta^p\,dr/r$ finite for $p>2$. So the claim that the exponent 2 is sharp is now proved in outline, with all constants.

**Remark 5.6 (factor 6).** $\mathrm{Lip}(\mathcal G)\ge k/2=\gamma_0/16$, and $\frac38\gamma_0=6\cdot\frac{\gamma_0}{16}$, so the new sentence is correct. Lemma 3.1(e) is deleted, and no reference to it remains.

**Proposition 5.5, Step 1.** The lower bound is now written out: $|W|^2\ge(k_n\sigma+q_n\eta)^2$ and $\|\Gamma\|=|P|=|W|/a$. Correct.

**New citation [NZ, Lemma 2.3].** Correct.
- In the source, all theorem-like environments share one counter numbered by section.
- §2 opens with Lemma 2.1 (`techlem`), Corollary 2.2 (`techcor`) and Lemma 2.3 (`2.1lem`).
- Lemma 2.3 states exactly that $\frac d{dt}\langle Ax,x\rangle=2\langle(Ax)',x\rangle$ for bounded self-adjoint $A$, $x\in L^2_{loc}$ and $Ax\in H^1_{loc}$.

**Other edits checked.**
- $\xi_1/(1+|\xi|^2)^{1/2}$ matches the source's definition $\langle\xi\rangle:=\sqrt{1+|\xi|^2}$ (source line 1731).
- "In Section 5 of [NZ]" is correct, and the block quote is unchanged.
- Theorem 1.1 now says "real Hilbert space" and points to Remark 5.2(c).
- §1.3 is now restricted to continuous curves that vanish for large $t$. The added "$\mathcal G(0)=0$ automatically" is correct, since for large $t$ the equation gives $0=\mathcal G(0)$.
- "Kirszbraun … for finite-dimensional Euclidean spaces" is correct.
- The Miller parenthetical only paraphrases the title of [Mi1] and claims nothing about its content.
- The notation changes ($\Pi_{\mathcal K},\Pi_{\mathcal R}$; $Q$, $T_*$; $M_0$; $\theta_1,\theta_2$) are complete; a grep finds no leftovers.
- The journal abbreviations are now consistent.
- Not adding the LNM publisher was correct: my optional O9 conflicted with the rule against company names.

### Compilation and writing rules

- A copy of the folder (`cp -r` to `/tmp/audit1_rev`, with auxiliary files removed) compiles with `latexmk -pdf`: exit code 0, 10 pages.
- The log has no warnings, undefined references, or overfull or underfull boxes.
- `pdftotext` of the fresh build is identical to that of the committed `main.pdf`.
- The PDF metadata lists the title and the author "Paata Ivanisvili", with empty Creator and Producer.
- The author is unchanged. The acknowledgment line "This work was done with Grok Bot and Cursor agents." is unchanged and is still the only mention of a company or product; a grep found no others.

### Remaining optional point (not required)

**Line 103 (§1.4) is slightly broader than Proposition 5.5 as stated.**
- The sentence now says "no nonlinearity for which it is a solution is of class $C^{1,\alpha}$ near the origin". Proposition 5.5 assumes $\mathcal F$ is continuous everywhere.
- The sentence is still true. Suppose $\mathcal F$ is $C^{1,\alpha}$ on a ball $B(0,\rho)$. Then the a.e. identity becomes an everywhere identity on the part of the trajectory inside the ball. $\mathcal F(0)=0$ by continuity at $0$, and Steps 2–5 and the consequences use only large $n$.
- Optional fixes: write "no continuous nonlinearity …", which mirrors the preceding sentence; or note in Proposition 5.5 that continuity of $\mathcal F$ near $0$ suffices for the $C^{1,\alpha}$ and $D^2$ conclusions.
