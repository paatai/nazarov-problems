# Revisions after paper audits #1 and #2

Both audits returned PASS WITH MINOR REVISIONS. Every required change from both reports is applied below. Labels A1 and A2 refer to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`; numbers are those of the compiled PDF.

## Required changes

| Audit item | Where | How it was addressed |
|---|---|---|
| A1 R1 = A2 R1 (abstract overclaims; Prop. 5.5 assumes continuity) | Abstract | Changed to "no **continuous** nonlinearity for which this function is a solution can be differentiable at the origin". This matches Prop. 5.5 and §1.4. The weaker alternative (dropping continuity) was not used. |
| A1 R2 ("every spiral" needs $t'<\infty$) | Abstract | "solutions of this spiral type" changed to "spirals of this type that vanish in finite time are incompatible with $C^{1,\alpha}$ nonlinearities". |
| | §1.4, *Smoothness* | Changed to "for every spiral (Definition 5.4) that vanishes in finite time, no nonlinearity for which it is a solution is of class $C^{1,\alpha}$ near the origin". This also removes the undefined word "admissible". |
| | Remark 5.6 | "and for every spiral" changed to "and for every spiral with $t'<\infty$". The remark now says that the Step 0 identity and the Step 1 bound use neither differentiability nor $t'<\infty$, so $\mathrm{Lip}(\mathcal F)\ge\sup_nk_n/2$ still holds for all spirals. |
| | §5.4, consistency | *Smooth case* now reads "it cannot be answered negatively by a spiral that vanishes in finite time, paired with the zero solution". *Intermediate regularity* now reads "a counterexample built from a spiral that vanishes in finite time and has $\inf_nk_n>0$ is excluded". |
| A1 R3 (Step 0 transfers $\|\dot E\|\le k$, which is valid only for the cosine profile) | Prop. 5.5, Step 0 | Rewritten. It defines $\eta,\sigma,a,W,P,\Gamma$ epoch by epoch and lists only what transfers from Lemma 3.2: $E\in C^1$ with $\dot E=\eta E_n^\perp$ (part (a)); $\langle AE,E\rangle=\alpha_na\in[\alpha_{n+1},\alpha_n]$ and identity (3.8) (part (c)). It then derives the time change and applies the chain rule as in Lemma 4.1(b),(c) on $[0,t')$. The bound $\|\dot E\|\le k$ is no longer claimed. |
| A2 R2 (Remark 5.7: no partition of unity is subordinate to closed annuli that touch only along spheres; pairing unstated) | Remark 5.7 | The gluing is now explicit. Set $\mathcal F:=\mathcal F_0$ on $\{\|z\|\ge r_1\}$, $\mathcal F(0):=0$, and on $r_{N+1}\le\|z\|\le r_N$ ($N\ge1$) set $\mathcal F:=\mathcal F_{N-1}+\lambda_N(\|z\|)(\mathcal F_N-\mathcal F_{N-1})$, where $\lambda_N$ is affine with $\lambda_N(r_N)=0$ and $\lambda_N(r_{N+1})=1$. Equivalently, $\mathcal F=\sum_N\psi_N(\|z\|)\mathcal F_N$ with $\psi_0$ supported in $\{\|z\|\ge r_2\}$ and $\psi_N$ in the **overlapping** annuli $r_{N+2}\le\|z\|\le r_N$. The pairing is stated: $\mathcal F_N$ extends the $N$-th tail, which consists of $0$ and all trajectory points with $\|z\|\le r_N$. On the $N$-th annulus only $\mathcal F_{N-1}$ and $\mathcal F_N$ are used, and both interpolate the data there. |

## Optional suggestions applied

- **A1 O1 = A2 O1 (unused Lemma 3.1(e)).** Deleted the item and its proof. Remark 5.6 now notes that, for the solution of Theorem 1.1, $\mathrm{Lip}(\mathcal G)\ge k/2=\gamma_0/16$. So $\frac38\gamma_0$ is optimal for this trajectory up to a factor 6. This uses only Steps 0–1 of Prop. 5.5.
- **A1 O2 (Remark 5.7 had no proof).** "We omit the details" is replaced by "One can show …", followed by a sketch with all constants:
  - on the $N$-th annulus, $\mathrm{Lip}(\mathcal F_N-\mathcal F_{N-1})\le6k_{N-1}$, $\|\mathcal F_N-\mathcal F_{N-1}\|\le6k_{N-1}r_N$ and $\mathrm{Lip}\,\lambda_N\le2/r_N$, which gives the local constant $21k_{N-1}$;
  - a segment argument then gives $\mathrm{Lip}(\mathcal F)\le21k_0\le\frac78\gamma$;
  - for the modulus, $\|\mathcal F(z)\|\le3k_{N-1}\|z\|\le\frac{18}{N+N_0}\|z\|$ and $\log\frac\varepsilon{\|z\|}\le\Theta_{N+1}\le\frac{\pi^2}{12}(N+N_0)^2$, and $18\pi/\sqrt{12}<17$.

  I re-derived each estimate. The remark also now sets $\alpha_0:=1$ explicitly and states that Lemma 3.1 applies with $(k,L)=(k_n,L_n)$.
- **A1 O3 (hedge the openness claims).** Added "to our knowledge" in the abstract, in §1.4 and in §5.4.
- **A1 O4.** "In the last section of [NZ]" changed to "In Section 5 of [NZ]", since the source has appendices after §5. The repeated locator before the block quote was dropped.
- **A1 O5 (bracket clash).** Replaced $\langle\xi\rangle$ by $(1+|\xi|^2)^{1/2}$ in §1.1 and §5.4.
- **A1 O6.** Theorem 1.1 now says "on the real Hilbert space $\mathbb H=\ell^2$" and points to Remark 5.2(c) for complex scalars.
- **A1 O7.** Step 1 of Prop. 5.5 now writes out $|W|^2\ge(k_n\sigma+q_n\eta)^2$ and $\|\Gamma\|=|P|=|W|/a$.
- **A1 O8 = A2 O6 (notation overload).**
  - The projections in Prop. 5.1 are now $\Pi_{\mathcal K},\Pi_{\mathcal R}$.
  - Miller's coefficient is now $Q(t,\zeta)$ and his extinction time $T_*$.
  - In Prop. 5.5, $D\mathcal F(0)$ is now $M_0$.
  - In Prop. 4.2, $\Theta_1,\Theta_2$ are now $\theta_1,\theta_2$ (they clashed with the nodes $\Theta_n$).
  - $M(t)$ is kept for the difference operator in §1.4, in the Miller reformulation and in §5.4, where it plays the same role each time.
- **A1 O9.** "Arch. Rational Mech. Anal." in [BT] and [Mi3] is now "Arch. Ration. Mech. Anal.", consistent with [ESS]. The publisher of Lecture Notes in Math. 316 was **not** added, because the writing rule bars company names.
- **A2 O2.** §1.3 now states the equivalence for "a continuous curve $x$ that vanishes for all large $t$", and adds that $\mathcal G(0)=0$ then holds automatically.
- **A2 O3.** Added one parenthetical sentence: as the title of [Mi1] indicates, Miller also treated ordinary differential equations in Hilbert space, and our reformulation, with a fixed operator $A$, is the one adapted to (1.1). Nothing further about the content of [Mi1] is claimed, because its text was not accessible.
- **A2 O4.** "Kirszbraun proved this for $H_1=H_2=\mathbb R^n$" changed to "for finite-dimensional Euclidean spaces".
- **A2 O5 (credit the energy identity).** §1.4 now credits $\frac{d}{dt}\langle Ae,e\rangle=2\langle(Ae)',e\rangle$ for weak solutions to **[NZ, Lemma 2.3]**, not Lemma 2.1 as suggested. In the source TeX the identity (label `2.1lem`) is preceded by Lemma 2.1 (`techlem`) and Corollary 2.2 (`techcor`), and all of these share the theorem counter.

## Compilation and checks

- `latexmk -pdf main.tex` exits with code 0 and gives 10 pages. There are no LaTeX or package warnings, no undefined references or citations, and no overfull or underfull boxes.
- `latexmk -c` was run afterwards. The folder contains `main.tex`, `main.pdf`, the two audit reports and this file.
- There are no references to the deleted item Lemma 3.1(e), and every cross-reference resolves.
- The only company or product names in the paper are in the required final acknowledgment line, which is unchanged. The PDF metadata lists only the title and the author.
- No git write command was run.
