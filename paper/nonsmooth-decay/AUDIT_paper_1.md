# Paper audit 1: `paper/nonsmooth-decay/`

- **Paper.** *Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity* (`main.tex`, 833 lines; `main.pdf`, 19 pages).
- **Auditor.** Paper auditor 1, working independently; no other paper audit was read.
- **Date.** 2026-12-06.
- **Material used.** `targets/ROLES.md`; `main.tex`, `main.pdf` and `code/`; the verification record `targets/nonsmooth-decay/AUDIT.md`; the Nazarov–Zumbrun source and PDF (`data/src/P134/main.tex`, `data/pdf/P134.pdf`); the sources of the companion papers `paper/backward-uniqueness/main.tex` ([Iv1]) and `paper/smooth-backward-uniqueness/main.tex` ([Iv2]); the arXiv sources of [JZ] (arXiv:2403.14317v2), [PZ1] (1607.03028v2), [PZ2] (1701.04443v1) and [Z1] (1612.06489v1), downloaded to `/tmp` only. All compilation and computation ran in `/tmp/audit_nsd1` on at most two cores.

## 1. Summary

The paper studies $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$, with $A$ bounded and self-adjoint, under the hypothesis $(H_\gamma)$: $\mathcal G(0)=0$ and $\operatorname{Lip}\mathcal G\le\gamma$. This is the size condition of Nazarov–Zumbrun (NZ) without any differentiability. The results are as follows.
- **Theorem A.** For $A=\operatorname{diag}(2^{-n})$ and every $\gamma>0$ there is an exponentially decaying solution that is $C^\infty$ away from $t=1$ and neither differentiable nor Lipschitz at $t=1$. It satisfies $\|x(1-h)-x(1)\|\gtrsim h(\log 1/h)^{1/2}$ and $\|x'(t)\|\asymp(\log 1/|t-1|)^{1/2}$.
- **Theorem B.** The same holds for every $A$ with non-closed range and some positive spectrum.
- **Theorem C.** There are solutions whose non-Lipschitz times form a residual, uncountable, null set.
- **Proposition D and Corollary E.** The converse holds for $\gamma<1$.
- **Theorem 8.3.** $W^{1,p}_{\rm loc}$ regularity holds below a threshold $\gamma_p$ that does not depend on $A$.
- **Theorem 9.1 and Corollary 9.2.** The optimal threshold satisfies $c/p\le\gamma_p^{\rm opt}\le C/\sqrt p$.
- **Corollary 10.3.** Theorem A can be realised with a $C^1$ nonlinearity, via the Johanis–Zajíček extension theorem.

I checked every statement and proof line by line and recomputed every numerical constant. **I found no mathematical error.** All the theorems are correct as stated. The constants are right, including $C_*=329.5489$ and $c_*=6.6421\cdot10^{-6}$. The five scripts in `code/` reproduce their committed outputs byte for byte.

The NZ problem is quoted verbatim, at the correct location, and the paper says plainly that it does not solve it. The novelty claims are accurate and modest, and the searches found no prior work on this question. The paper compiles cleanly (19 pages, no warnings), and the PDF metadata, the author line and the writing rule are all in order.

The required changes are wording and bibliographic fixes only:
- **(R1)** Four sentences describe the scope of the smooth (bilinear) problem inaccurately. Two say that every bounded solution of the bilinear model is smooth by [NZ, Theorem 1.3], which contradicts the paper's own §1.1 and §12. The §12 formulation of the open problem is trivial as stated. The summary of [Iv2] omits a hypothesis.
- **(R2)** One attribution to [NZ, Lemma 2.3] is too broad.
- **(R3)** [PZ2] has since been published.

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.**

## 3. Required changes

### R1. Scope of the smooth (bilinear) problem

Four sentences need to be made consistent with §1.1 (line 62), [NZ, Remark 1.1] and the "Large solutions" item of §12.

**(a) §1.1, line 68.**

Current text:
> For a smooth nonlinearity such as the bilinear model, every bounded solution is smooth by \cite[Theorem~1.3]{NZ}, so the difficulty in this problem is the lack of $L^\infty$ control of large solutions, not their regularity.

Why it must change:
- [NZ, Theorem 1.3] requires (NZhyp) on all of $\mathbb H$. Since $\|D\mathcal G(x)\|\le2\|B\|\|x\|$ for $\mathcal G(x)=B(x,x)$, the bilinear model satisfies (NZhyp) only near $0$.
- At line 62 the paper itself says the theorem "applies to solutions with small supremum norm [NZ, Remark 1.1]".
- §12 says that for the large solutions the problem is about, "neither [NZ, Theorem 1.3] nor our methods apply".
- Even [Iv2] covers the bilinear model only for solutions of norm $<1/(48\|B\|)$.

Replace with:
> For a nonlinearity satisfying \eqref{eq:NZhyp} on all of $\HH$, every bounded solution is smooth by \cite[Theorem~1.3]{NZ}. The bilinear model satisfies \eqref{eq:NZhyp} only near $0$, and the problem concerns its solutions that are not small, to which \cite[Theorem~1.3]{NZ} does not apply (Section~\ref{s:open}).

**(b) §1.1, line 78.**

Current text:
> That problem concerns smooth nonlinearities, for which all bounded solutions are smooth, and asks for solutions that are large in $H^1$.

Why it must change:
- The same objection as in (a) applies.
- "Large" has a meaning only for a fixed nonlinearity. The class (NZhyp) is invariant under the same scaling $\mathcal G\mapsto\mathcal G_\lambda=\lambda\mathcal G(\cdot/\lambda)$ that the next sentence uses for $(H_\gamma)$, since $D\mathcal G_\lambda(u)=D\mathcal G(u/\lambda)$ and $D^l\mathcal G_\lambda(u)=\lambda^{1-l}D^l\mathcal G(u/\lambda)$.

Replace with:
> That problem concerns a fixed smooth nonlinearity, the bilinear model, and asks for solutions that are large in $H^1$; \cite[Theorem~1.3]{NZ} covers only its solutions of small supremum norm.

Also append the following after "…which satisfies \eqref{eq:Hg} as well.":
> The same scaling preserves \eqref{eq:NZhyp}; smallness is meaningful only for a fixed nonlinearity such as $B(x,x)$, whose natural scale is $1/\|B\|$.

**(c) §12, first item, line 772.**

Current text:
> The problem quoted in Section~\ref{ss:problem} remains open: for $\cG$ satisfying \eqref{eq:NZhyp}, for instance the bilinear model in a region where it satisfies \eqref{eq:NZhyp}, are there bounded decaying solutions that are not small in $H^1$?

Why it must change:
- As formulated, the answer is trivially yes. $\mathcal G\equiv0$ satisfies (NZhyp), and for $A=\operatorname{diag}(2^{-n})$ the function $x(t)=Me^{-t}e_0$ is a bounded decaying solution whose $H^1$ norm is of order $M$.
- Solutions of the bilinear model that stay in the region where (NZhyp) holds are small in $L^\infty$ by definition. The "Large solutions" item of the same section correctly says the problem concerns solutions that leave that region.

Replace with:
> The problem quoted in Section~\ref{ss:problem} remains open: for the bilinear model $\cG(x)=B(x,x)$ with $B$ fixed, are there bounded decaying solutions that are not small in $H^1$, that is, backward extensions of the stable manifold of \cite{PZ1}? (For the class \eqref{eq:NZhyp} as a whole the question is trivial, since the class contains $\cG\equiv0$ and is invariant under $\cG\mapsto\lambda\cG(\cdot/\lambda)$.)

**(d) §1.5, line 170.**

Current text:
> In the second companion paper \cite{Iv2} it is shown that bounded solutions are real-analytic in time when $\cG$ satisfies Cauchy estimates on a ball containing their values.

Why it must change:
- [Iv2, Theorem A] assumes (NZhyp) on all of $\mathbb H$ in addition to the Cauchy estimates.
- As written, the sentence would cover every bounded solution of the bilinear model, because a quadratic map satisfies Cauchy estimates on every ball. That contradicts (a)–(c) and the abstract of [Iv2].

Replace with:
> In the second companion paper \cite{Iv2} it is shown that bounded solutions are real-analytic in time when $\cG$ satisfies \eqref{eq:NZhyp} and, in addition, Cauchy estimates on a ball containing their values.

### R2. §1.5, line 172: attribution of Proposition D

Current text:
> (part (a) uses the decomposition of \cite[Proposition~6.1]{Iv1} and part (b) the energy argument of \cite[Proposition~6.2]{Iv1}, both based on \cite[Lemma~2.3]{NZ})

Why it must change:
- Only part (b) uses the energy identity, Lemma 2.8 (which is [NZ, Lemma 2.3]), invoked at line 506.
- Part (a) consists of the closed-range decomposition, a contraction, and an ODE in $\operatorname{Ran}A$. Neither part (a) nor [Iv1, Proposition 6.1] uses [NZ, Lemma 2.3].
- The sentence after the proof (line 513) is already correct.

Replace with:
> (part (a) uses the decomposition of \cite[Proposition~6.1]{Iv1}, and part (b) the energy argument of \cite[Proposition~6.2]{Iv1}, which is based on \cite[Lemma~2.3]{NZ})

### R3. Bibliography entry [PZ2], lines 818–819

The current entry ends "…, preprint, arXiv:1701.04443, 2017." The paper is published (Crossref, DOI 10.1016/j.jmaa.2019.02.030). Replace the ending with:
> …, J. Math. Anal. Appl. \textbf{475} (2019), no.~1, 190--202; arXiv:1701.04443.

## 4. Optional suggestions

**O1. Mention [NZ, Remark 1.2].** That remark says the size condition $\frac14$ can be relaxed to any $\gamma<1$ "with essentially no change in the arguments". It is not cited. Mention it near Lemma 2.9 and at the optimality remark for Theorem C (line 127), saying either that Lemma 2.9 extends to $\gamma<1$ or that the restriction $\gamma\le\frac14$ is only for convenience. If the lemma extends, the $\frac14$ in $\gamma_p$ (Theorem 8.3) could be relaxed as well.

**O2. Failure on $L^1$ (lines 170 and 568).** [PZ1, Example 4.7] shows only that the multiplier is unbounded on $L^\infty$. Failure on $L^1$ follows by duality, since $T_A^*=T_{-A}$ (Lemma 8.2). Suggested wording: "…but not for $p=\infty$ \cite[Example~4.7]{PZ1}, hence, by duality, not for $p=1$…". The current citation is defensible, because [NZ, §5] attributes both cases to [PZ1, Z1].

**O3. "Uniform" bound (line 150).** The sentence "The uniform $L^p$ bound is known [PZ1,PZ2,Z1]" needs a half-sentence of justification. Those papers prove $L^p$ boundedness for each fixed operator via the Mikhlin–Hörmander theorem. Uniformity in $A$ follows because the Mikhlin bounds $\|m_A\|\le1$ and $\|\omega m_A'\|\le\frac12$ do not depend on $A$, as line 568 notes.

**O4. Notation clash.** Theorem 8.1 uses $A_0$ for the $L^2$ norm bound of $T$, while §4 uses $A_0$ for the restriction of $A$ to the window $W_0$. Rename the constant, for example to $N_0$.

**O5. Lemma 2.2.** The hypothesis $g(t)\to0$ is automatic once $x(t)\to0$ and the chord condition holds. In that case $g(t)$ converges to some $g_\infty$, so $(Ax)'\to g_\infty$, and $g_\infty\ne0$ would make $Ax$ unbounded. A one-line remark would explain why the "if and only if" statement of §1.4 (line 159) needs no such hypothesis.

**O6. Abstract attribution.** Change "the bilinear model of Nazarov and Zumbrun" to "the bilinear model $\mathcal G(x)=B(x,x)$ studied by Pogan and Zumbrun and by Nazarov and Zumbrun". [NZ, Remark 1.1] itself attributes the model to [PZ1, PZ2, Z1].

**O7. MSC code.** Replace 42B15 (multipliers in several variables) with 42A45 (multipliers in one variable). The multipliers here are operator-valued functions of one variable.

**O8. Source of Proposition D (line 172).** "Proposition D is known in substance" points to an unrefereed companion preprint. "is essentially contained in the companion preprint [Iv1]" would be more precise.

**O9. Script label (cosmetic).** `code/check_thmB.py` prints the size bound as "eps = 2a = 1.0", while §7 compares with $\frac87a=0.5714$ from Lemma 4.2. Aligning the printed label with the text would help a reader comparing the two.

## 5. Verification record

### 5.1 Mathematics

Every statement and proof was read line by line.

**§2.**
- Theorem 2.1 (Kirszbraun–Valentine) is stated correctly.
- **Lemma 2.2 (reduction for decaying curves): correct.**
  - The chord condition makes $f(x(t)):=g(t)$ well defined and $\gamma$-Lipschitz on $x([0,\infty))$.
  - Adding the point $x(\infty)=0$ with $f(0)=0$ keeps the Lipschitz bound, by letting $t\to\infty$ and using $x(t),g(t)\to0$.
  - The Kirszbraun–Valentine extension then gives $\mathcal G$ satisfying $(H_\gamma)$, and $(Ax)'=-x+\mathcal G(x)$ holds pointwise.
  - This is the "decaying curves" variant requested in the verification record.
- Remark 2.3 is correct: composing with the metric projection onto the ball of radius $R$ gives a bounded $\mathcal G$.
- Lemma 2.4 (orthogonal series) and Lemma 2.5 (disjoint shells) are correct.
- Lemma 2.6 (the profile $\psi(v)=e^{-1/(v(1-v))}$ and its responses $Z_\rho$): parts (a)–(d) are correct, including $\rho^2e^{-2\rho}\ge4e^{-4}$ on $[1,2]$.
- Lemma 2.7 (spectral facts) is correct.
- Lemma 2.8 is [NZ, Lemma 2.3], quoted correctly.
- Lemma 2.9 matches steps 1–2 of the NZ proof, which use only $\|\mathcal G(x)\|\le\gamma\|x\|$ and the Lipschitz bound.

**§3 (Theorem A).** The parameters are $a=\varepsilon/2$, $\gamma_0=\min\{\gamma,1\}$ and $\Lambda=\gamma_0a/(em_1)$, with bumps on $I_n=(1-2\alpha_n,1-\alpha_n)$ and $\tau_n(t)=2^n(t-1)+2$. I verified:
- Lemma 3.1: convergence, $Ax\in C^1$, smoothness away from $t=1$, and $\|Z'\|^2\le1.2M_0^2$ (the exact factor is $1+(e-1)^2/(2e^2)=1.1998$);
- Lemma 3.2: the chord condition with constant $\gamma_0$, in all cases (both bumped cases, free decay, and pairs $(s,\infty)$);
- Lemma 3.3;
- the size bound $(1+\frac1{2\sqrt3})ae^{-t}$ and $\|x\|_{H^1}^2\le1.83a^2<\varepsilon^2$;
- (iv) with $c=(1-e^{-1})e^{-2}\Lambda J$;
- (v) with $c_1=2^{-1/2}e^{-3}\Lambda J$ and $c_2=(a^2+\Lambda^2(M_0^2+2J^2))^{1/2}$;
- Remark 3.4.

**§4 (Theorem B).** The windows are $W_0=[\frac23\lambda_0,\frac43\lambda_0]$, and $W_k=[b_k/2,b_k]$ in case (P) or $[-b_k,-b_k/2]$ in case (N), with $b_k=\frac43\lambda_k$. I verified:
- the ODE $\alpha\partial_tF_k+F_k=g_k$ for both the causal and the anti-causal responses;
- Lemma 4.1;
- Lemma 4.2: the chord condition via the projection $\pi$, using $[\pi(s),\pi(t)]=[s,t]\cap[S,T']$; the shell part $\frac12(16/15)^{1/2}\frac14\approx0.129\le\frac17$; and $\|x(t)\|\le\frac87ae^{-t/d_0}$;
- the decay $\varepsilon e^{-3t/(4\lambda_0)}$;
- (iv) with $c=(1-e^{-1})\Lambda q_*$.

**§5 (Theorem C).** Correct. I checked:
- the partition of the modes into families $N_j$, with $\Lambda_j=2^{-j}\Lambda$;
- the chord constant $\gamma_0/\sqrt3$ and the size bound $\frac76a$;
- the increments $\ge\Lambda_jJe^{-2}hK_j(h)^{1/2}$;
- that $U_M$ is open and dense, so $L_\infty=\bigcap U_M$ is a dense $G_\delta$ set (Baire);
- that $L_\infty$ is uncountable (Baire again) and null (Lebesgue differentiation for Bochner integrals).

**§6.** Correct.
- Proposition D(a): $\operatorname{Lip}\phi\le\gamma/(1-\gamma)$; $\operatorname{Lip}\Phi\le\|A_R^{-1}\|(1+\gamma+\gamma^2/(1-\gamma))=\|A_R^{-1}\|/(1-\gamma)$; the Lipschitz constant of $\tilde x$ is at most $\|A_R^{-1}\|\|x\|_\infty/(1-\gamma)^2$.
- Proposition D(b): the energy argument with $\varphi=-\langle Ax,x\rangle$.
- Corollary E, including the injective case at line 144.
- Example 6.1.

**§8.**
- Theorem 8.1 (Benedek–Calderón–Panzone) is stated correctly.
- Lemma 8.2 is correct and uniform in $A$:
  - the kernel is $K(t)=\int k_\alpha(t)\,dE(\alpha)$, with $k_\alpha(t)=|\alpha|^{-1}e^{-t/\alpha}$ when $t/\alpha>0$;
  - $\|K(t)\|\le(e|t|)^{-1}$;
  - the increment bound is $4e^{-2}|t-t'|\min(|t|,|t'|)^{-2}$;
  - the Hörmander constant is $16e^{-2}$;
  - the representation off the support holds;
  - duality gives $T_A^*=T_{-A}$.
- Theorem 8.3 is correct: Steps 0–3 (the $H^1$ input, localisation, the Neumann series in $X=L^2\cap L^p$ with a measurable rank-one coupling $B(t)$ satisfying $\|B(t)\|\le\gamma$, and the choice $\gamma_p=\min\{\frac14,\frac1{2C_p}\}$).

**§9.**
- Theorem 9.1 is correct. The amplitudes are $\Lambda_n=\Lambda\kappa^n$ with $\kappa=(1-\gamma^2/C_*^2)^{-1/2}$, and $\beta=\log_2\kappa\ge c_*\gamma^2$ because $-\ln(1-u)\ge u$. I checked the chord cases (a) and (b), the bound $\nu+2-M<5$, both ratio bounds, and the growth bounds.
- Corollary 9.2 is correct. For $\gamma\ge1$ the counterexample is $A=0$, $\mathcal G=\mathrm{Id}$.
- Remark 9.3(a) correctly says the order of $\gamma_p^{\rm opt}$ is unknown.
- Remark 9.3(b) correctly states $\kappa-1<4.61\cdot10^{-6}$.

**§10.** Compared against [JZ] arXiv v2: Example 20(b), Definition 22 (strict derivative with respect to a set), Definition 24 (condition (W)) and Theorem 34. All correct.
- Lemma 10.1: the local chord bound $(e^2m_1/J)N(s)^{-1/2}$.
- Lemma 10.2:
  - $t\mapsto x(t)$ extends to a homeomorphism of $[0,\infty]$ onto $S$;
  - $D$ is continuous on $S$;
  - $D(z)$ is a strict derivative with respect to $S$ at every point;
  - $\sup_S\|D\|\le\gamma_0$, with $D=0$ at $x(t)$ for $t\ge1$ and at $0$.
- Corollary 10.3:
  - (LE) holds with constant 1 (Kirszbraun–Valentine);
  - (LA1) holds with some constant $C_A$ by [JZ, Example 20(b)];
  - with $\gamma_0=\min\{1,\gamma/(16C^3)\}$, Theorem 34 gives a $C^1$ extension with Lipschitz constant $16C^3\gamma_0\le\gamma$.
- Remark 10.4, including $(e^2m_1/J)^2\approx2400$.

**§11.** Remark 11.1 is correct. The jump of $x''$ equals $\varepsilon e^{-(n+1)L}q^{-2(n+1)}(k\pi/L)(e_{n+2}-e_n)$, using $\ddot E=\eta'E^\perp-\eta^2E$ and $e^{-L}\le e^{-2\pi^2}<q^2$. So the solution is $C^{1,1}$ but not $C^2$.

**§12.** The problem formulation needs fixing; see R1(c).

### 5.2 Constants

I recomputed these independently with 30-digit arithmetic. All agree with the paper and with `code/constants_output.txt`.

| quantity | paper | recomputed |
|---|---|---|
| $m_1=\max\lvert\psi'\rvert$ | 0.07757846 | 0.0775784604 (at $v=0.303340$) |
| $J=\int_0^1e^v\psi$ | 0.01170153 | 0.0117015339 |
| $\int_0^1\psi$ | 0.00702985 | 0.0070298584 |
| $q_*=4e^{-4}\int\psi$ | $5.1502\cdot10^{-4}$ | $5.15025\cdot10^{-4}$ |
| $\|Z'\|^2/M_0^2$ factor | $\le1.2$ | 1.199788 |
| $(1+\frac1{2\sqrt3})a$, with $a=\frac12$ | 0.64434 | 0.644338 |
| $C_*=2^{11/4}e^2m_1/J$ | 329.55 | 329.548859 |
| $c_*=1/(2C_*^2\ln2)$ | $6.64\cdot10^{-6}$ | $6.642092\cdot10^{-6}$ |
| $c_*^{-1/2}=(2\ln2)^{1/2}C_*$ | 388.0 | 388.0141 |
| $\kappa(\gamma=1)-1$ | $<4.61\cdot10^{-6}$ | $4.60398\cdot10^{-6}$ |
| $(e^2m_1/J)^2$ | $\approx2400$ | 2399.80 |
| Hörmander constant | $16e^{-2}$ | 2.16536 |

### 5.3 Numerical section (§7, Remarks 9.3(b) and 10.4(b))

I reran `constants.py`, `check_thmA.py`, `check_thmB.py`, `check_thmC.py` and `check_power.py`, single-threaded. Each output is identical to the committed `*_output.txt` (empty diff). Every number quoted in the text agrees with the outputs:
- **Theorem A:** largest chord ratio 0.249915 and 0.995461 (text: 0.24992 and 0.99546); residual $\le5.29\cdot10^{-9}$; $\max\|x\|e^t=0.500088$; shell part growing from $6.81\cdot10^{-3}$ to $2.36\cdot10^{-2}$; ratio 1.05 to the lower bound.
- **Theorem B:** chord ratios 0.1326 and 0.5287 in case (P), 0.0748 and 0.3083 in case (N); residual $\le2.45\cdot10^{-9}$.
- **Theorem C:** chord ratios 0.0709 and 0.2646; the increments stay above the bound for all $h\ge2^{-42}$.
- **Power law:** largest ratio $0.1397\,\gamma_\kappa\le0.14\,\gamma_\kappa$; fitted slope 0.7500 for $\kappa=2^{1/4}$.

The text correctly says that the proofs do not depend on computation.

### 5.4 Quotation and scope

**Verbatim:** confirmed against the TeX source. NZ's (1.1) is mapped to `eq:main`, and NZ's reference [8] is [PZ1].

**Location:** confirmed. The quotation is in §5, "Discussion and open problems", second paragraph, at lines 1782–1784 of `data/src/P134/main.tex`. That is p. 18 of arXiv:2203.14862v1, the only arXiv version. The published version is Kinet. Relat. Models 15 (2022), no. 4, 729–752.

**Scope:** honest. Three places say the smooth/bilinear problem remains open:
- the abstract;
- §1.1 ("We do not solve this problem"; "We stress that this is not the problem quoted above");
- §12.

The Lipschitz question is posed as the paper's own Question. Only the *description* of the smooth problem needs the corrections in R1.

### 5.5 Citations and attributions

Statement-level checks, by reference:
- **[NZ]:** Theorem 1.3, Remarks 1.1 and 1.4, Lemma 2.3, and both §5 passages (the multiplier paragraph, and the "preliminary question" about backward uniqueness for small Lipschitz constant, NZ source lines 1790–1795) are all correct. Remark 1.2 is not cited (O1).
- **[PZ1]:** the §4 Mikhlin–Hörmander paragraph and Example 4.7 are correct; the bibliography states that it uses v2 numbering. As the linear prototype, Example 4.7 is described accurately at lines 165 and 388: disjointly supported unit forcings on $[e^{-(n+1)},e^{-n})$, comparable to the mode time scales, give an unbounded response. On $p=1$, see O2.
- **[PZ2]:** the §1 citation is correct, but the bibliographic data are out of date (R3).
- **[Z1]:** Lemma 1.3 is correct.
- **[JZ]:** Definitions 22 and 24, Example 20(b) and Theorem 34 are correct; the text states that it uses v2 numbering. J. Funct. Anal. 289 (2025), no. 9, 111061 is confirmed on Crossref.
- **[Iv1]:** Theorem 1.1, Lemma 2.2 and Propositions 6.1 and 6.2 are correct. On Proposition 6.1 and [NZ, Lemma 2.3], see R2.
- **[Iv2]:** the summary of the main theorem omits a hypothesis (R1(d)).
- **Standard references:** [BCP], [Gr] §§5.3 and 5.6, [RRT], [Ki], [Va], [BL], [DU] Ch. II and [MZ] are cited correctly. The bibliographic data of [MZ], [NZ], [PZ1] and the [Z1] proceedings volume are confirmed on Crossref.
- **Companion preprints:** both are cited as "Curated by Paata Ivanisvili, …, companion preprint, 2026", as ROLES.md requires.

### 5.6 Novelty

**arXiv API searches:**

| query | hits | relevant result |
|---|---|---|
| `abs:"degenerate evolution equation" AND abs:Lipschitz` | 0 | — |
| `abs:"instantaneous smoothing" AND abs:degenerate` | 4 | only NZ |
| `all:Zumbrun AND all:degenerate` | 11 | the Pogan–Zumbrun / Zumbrun / NZ series; none on Lipschitz nonlinearities or failure of smoothing |
| `abs:"degenerate evolution" AND abs:smoothing` | 0 | — |
| `abs:"backward uniqueness" AND abs:"degenerate evolution"` | 0 | — |
| `abs:"steady Boltzmann" AND abs:degenerate AND abs:smoothing` | 1 | NZ |
| one Lipschitz / self-adjoint / degenerate query | 1 | irrelevant |

**Other searches:**
- OpenAlex lists 0 works citing NZ.
- General web searches, for the equation with a Lipschitz nonlinearity and for follow-ups to NZ in 2022–2026, returned only NZ, [PZ1], [PZ2], [Z1] and the Pogan–Zumbrun centre-manifold paper.

**Conclusion.** No earlier construction of non-Lipschitz or non-differentiable decaying solutions of this equation was found. The paper acknowledges that its tools are classical: the Kirszbraun–Valentine extension of a chord condition, orthogonal free-decay responses that exploit the $L^\infty$-unboundedness of $(i\omega A+I)^{-1}$, the Baire category theorem, and Benedek–Calderón–Panzone. Once R2 is made, §1.5 states accurately what is new (Theorems A, B, C and 9.1, and Corollary 9.2) and what is known. One limitation: closed-access literature could not be searched from here.

### 5.7 Compilation and form

**Compilation:**
- I compiled `main.tex` in `/tmp/audit_nsd1/build` with three pdflatex passes. The log reports "Output written on main.pdf (19 pages, 497249 bytes)".
- The log contains no warnings: no undefined references or citations, and no overfull or underfull boxes.
- All fonts are Type 1 and embedded.
- The text of the rebuilt PDF is identical to the committed `main.pdf` (empty `pdftotext` diff).

**PDF metadata:**
- Title is the paper title, and Author is "Curated by Paata Ivanisvili".
- Creator, Producer, Subject and Keywords are empty.
- The only custom key is the standard TeX engine banner, which contains no company name.

**Author line:** page 1 reads exactly "Curated by Paata Ivanisvili", set with `\NoCaseChange` as ROLES.md prescribes. There is no `\address`, `\email`, `\thanks` or `\urladdr`.

**Writing rule:** compliant.
- I scanned `main.tex`, the PDF text and all ten files in `code/` case-insensitively. The scan covered names of technology companies, AI labs and their products (about forty patterns, plus generic terms).
- The only match is the prescribed acknowledgment sentence at `main.tex` line 781, under "Acknowledgments", the last text before the references.
- The publisher imprints in the bibliographic data of [4] and [15] are not technology companies or AI labs, and are standard.

**Exposition:** clear and well organised. The paper runs through results, then the mechanism, related work and novelty, and the organisation section. Numbering is consistent and all cross-references resolve.

### 5.8 Consistency with the verification record (`targets/nonsmooth-decay/AUDIT.md`)

The paper's claims lie within what the record marks VALID, and the record's fixes are implemented:
- The decaying-curve variant of the reduction lemma is Lemma 2.2.
- The Hörmander condition, uniform in $A$, is Lemma 8.2.

Two further points are consistent with the record:
- The record's independent constant $c_*\approx1.2\cdot10^{-4}$ is larger than the paper's $6.64\cdot10^{-6}$, so the paper's claim is the weaker one.
- The record's unverified claim $C_p\asymp\sqrt p$ is not made in the paper; Remark 9.3(a) says the order is unknown.

## Re-review

- **Date.** 2026-12-06, second round.
- **Revised files.** `main.tex` (832 lines, md5 68ca4122…); `main.pdf` (19 pages, md5 1e74e85c…); `code/check_thmB.py` and `code/check_thmB_output.txt`. The writer's notes are in `REVISIONS.md`.
- **Method.** I diffed the revised `main.tex` against the version audited above (a byte-identical copy kept in `/tmp`) and read every changed passage in context. The other paper audit was not read. Line numbers below refer to the revised file.

### Required items

All six required changes have been made, and each is correct.

**R1(a), §1.1, lines 62 and 68: done.**
- Line 68 now says that the quoted problem concerns $\mathcal G(x)=B(x,x)$, because the manifold of [PZ1] consists of solutions of that model. I checked this against the [PZ1] source: there $Q(u)=B(u,u)$, with $B$ bounded, symmetric and bilinear.
- Line 68 also says that this map satisfies (NZhyp) on all of $\mathbb H$ only if $\mathcal G\equiv0$, so [NZ, Theorem 1.3] applies only to solutions of small supremum norm. The proof is correct: $z\mapsto D\mathcal G(z)=B(z,\cdot)+B(\cdot,z)$ is linear, and a linear map with bounded norm on all of $\mathbb H$ vanishes. Then $B$ is antisymmetric, so $B(x,x)=0$.
- Line 62 now says that only the bound on $D\mathcal G$ fails away from $0$. That is also correct, since $\mathcal G(0)=0$, $D^2\mathcal G$ is constant, and the higher derivatives vanish.
- The old claim that every bounded solution of the bilinear model is smooth is gone from the whole file.

**R1(b), line 78: done.** "That problem concerns a fixed smooth nonlinearity, the bilinear model, …" is correct. The appended scaling sentence is correct, because $D\mathcal G_\lambda(u)=D\mathcal G(u/\lambda)$ and $D^l\mathcal G_\lambda(u)=\lambda^{1-l}D^l\mathcal G(u/\lambda)$.

**R1(c), §12, line 774: done.** The new item "The bilinear model" asks the question for a fixed $B$.
- It now explains correctly why the question is trivial for the class (NZhyp) as a whole. The example works: $x(t)=Me^{-t}e_0$ solves the equation for $\mathcal G\equiv0$ and $A=\operatorname{diag}(2^{-n})$. Its norm is $\|x\|_{H^1(0,\infty)}=M$ exactly, since $\|x\|_{L^2}^2=\|x'\|_{L^2}^2=M^2/2$.
- The old "Large solutions" item has been merged into this one, and the result is consistent with §1.1.

**R1(d), §1.5, line 170: done.** The hypotheses stated for [Iv2, Theorem A] now match that theorem exactly (lines 88–101 of its source): $\mathcal G\in C^\infty$ satisfying (NZhyp), plus Cauchy estimates for $l\ge2$ on a closed ball containing $x(t)$ for almost every $t$.

**R2, line 172: done.** [NZ, Lemma 2.3] is now attributed to part (b) only.

**R3, bibliography line 819: done.** The [PZ2] entry now reads J. Math. Anal. Appl. 475 (2019), no. 1, 190–202, which matches Crossref.

### Other changed passages

I found no new error in any of them.

**Front matter.**
- The new final sentence of the abstract is accurate.
- The MSC code 42A45 is the right one.

**§1.**
- **Line 127.** The new pointer to the comment after Lemma 2.9 is fine. The sentence introducing Proposition D now says it "follows from the arguments of the companion paper [Iv1]", which is accurate.
- **Line 150.** The text now separates the fixed-$A$ bound from its uniformity in $A$; both statements are correct.
- **Line 154.** The sharpness claim for [NZ, Remark 1.4] with $r=1$ is correct.
  - A $C^1$ map with $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|\le\frac14$ is $\frac14$-Lipschitz, so Lemma 2.9 gives $H^1_{\rm loc}$ solutions.
  - Corollary 10.3 with $\gamma\le\frac14$ gives a solution that is not Lipschitz.
- **Line 170, multiplier citations.**
  - [PZ2, §1] (source line 490), [Z1, Lemma 1.3] ("$<\infty$ for $1<p<\infty$, but not for $p=1,\infty$") and [NZ, §5] all state both the boundedness and the two failures.
  - [PZ1, §4] gives the boundedness, and [PZ1, Example 4.7] the failure at $p=\infty$.
  - The duality step is correct. The adjoint symbol is $(-i\omega A+I)^{-1}=m_{-A}(\omega)$, and time reflection $R$ gives $RT_AR=T_{-A}$. So unboundedness of $T_A$ on $L^\infty$ implies unboundedness of $T_{-A}$ on $L^\infty$, and hence unboundedness of $T_A=T_{-A}^*$ on $L^1$.
- **Line 172, novelty list.** Accurate.

**§2.**
- **Line 204, new remark after Lemma 2.2.** The argument that $g(t)\to0$ is automatic is correct. The chord condition and $x\to0$ give a limit $g_\infty$, and $(Ax)'\to g_\infty$. Then $\langle Ax(t),g_\infty\rangle\ge\frac12\|g_\infty\|^2t-C$ for large $t$, which contradicts $Ax(t)\to0$ unless $g_\infty=0$.
- **Line 289, new comment after Lemma 2.9.** It quotes [NZ, Remark 1.2] and its footnote sketch accurately. It also states correctly that the paper uses Lemma 2.9 only for $\gamma\le\frac14$.

**§3, line 386: Remark 3.4(a).** The restricted ranges are correct. For $y(t)=x(t+1-t_0)$, the bound (iv) needs $t_0-h\ge0$, that is, $h\le\min\{\frac12,t_0\}$; the bound (v) holds for $t\ge0$.

**§8.**
- The renaming to $N_0$ is complete: $N_0$ now appears only in §8, and $A_0$ only in §4.
- The paragraph after Lemma 8.2 (line 570) is correct apart from one wording point; see optional item 1 below.

**§12, line 776: "Intermediate regularity".**
- The question is now well posed and non-trivial.
- The $C^1$ case is settled by Corollary 10.3.
- The $C^2$ case is correctly stated as conditional on [NZ, Remark 1.4], which NZ indeed state without a separate proof.

**`code/check_thmB.py`.**
- Only the docstring and the printed label changed.
- I reran it in `/tmp`, and it reproduces the committed output exactly.
- The old and new outputs differ only in the four labels, which now read $\frac87a=0.5714$, as in §7 and Lemma 4.2.
- The other scripts and outputs are unchanged.

### Compilation and form

**Compilation.**
- Three pdflatex passes in `/tmp/audit_nsd1/build2`: "Output written on main.pdf (19 pages, 501251 bytes)".
- The log has no warnings, no overfull or underfull boxes, and no undefined references.
- All fonts are embedded.
- The text of the rebuilt PDF is identical to the committed `main.pdf`.
- Every `\ref`, `\eqref` and `\cite` resolves, and every bibitem is cited.

**Metadata.**
- Title is the paper title, and Author is "Curated by Paata Ivanisvili".
- Creator, Producer, Subject and Keywords are empty.
- Page count is 19.
- The author line on page 1 is unchanged.

**Writing rule: compliant.** I scanned `main.tex`, the PDF text, `code/` and `REVISIONS.md`. The only match is the prescribed acknowledgment sentence (line 781), which is still the last text before the references.

### Optional (not blocking)

1. **Line 570.** "For each fixed $A$, … and its failure for $p=\infty$ in [PZ1, Example 4.7]" can be read as asserting the failure for every $A$. That is false: $T_0=I$, and $T_A$ is bounded on $L^\infty$ whenever $A$ is boundedly invertible. Suggested wording: "…and its failure for $p=\infty$, for a particular diagonal $A$, in [PZ1, Example 4.7]". Line 170 already says "in general".
2. **Line 78.** This sentence is unchanged, but it sits in a revised paragraph. "for Lipschitz nonlinearities, bounded decaying solutions are $H^1$ in time" holds for constants $\gamma\le\frac14$ (Lemma 2.9), not for every Lipschitz constant. For $\gamma=1$, the choice $A=0$, $\mathcal G=\mathrm{Id}$ admits every bounded measurable solution. Suggested wording: "for Lipschitz nonlinearities with constant at most $\frac14$".

### Final verdict (re-review)

**PASS.** All required changes have been made correctly, the other revised passages contain no new errors, and the paper compiles cleanly to 19 pages with correct metadata. The two optional wording points above do not affect any result.
