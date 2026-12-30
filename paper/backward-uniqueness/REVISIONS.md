Curated by Paata Ivanisvili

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

# Version 2

Version 1, as revised above, is archived unchanged in `v1/`. Section and item numbers in the part above refer to it; numbers below refer to the version 2 PDF.

Version 2 adds the results that have since been verified: these are claims (C1)–(C3) in the second part of `targets/backward-uniqueness/AUDIT.md`, checked by the hostile audit `audit_hostile_B.md` and the blind reconstruction `blind_reconstruction_B.md` of `constructor_B.md`. All version 1 content and all fixes listed above are kept.

## Numbering map from version 1 to version 2

| Version 1 | Version 2 |
|---|---|
| §1–§4, Theorem 1.1, Theorem 2.1 to Proposition 4.2 | unchanged; §3 is now titled "The spiral construction" |
| §5.1, Proposition 5.1 (closed range) | §6.1, Proposition 6.1 |
| Remarks 5.2 and 5.3 | Remarks 7.1 and 7.2 |
| Definition 5.4, Proposition 5.5, Remarks 5.6 and 5.7 | Definition 7.3, Proposition 7.4, Remarks 7.5 and 7.6 |
| §5.4 (open problems) | §7.3 |

## Additions

### Front matter and introduction

- **Title.** Now "Backward uniqueness and non-uniqueness for a degenerate evolution equation". The running head and the PDF metadata are updated to match.
- **Classification and keywords.** The MSC adds 35Q20 and 47D06. The keywords add "logarithmic convexity" and "kinetic equations".
- **Abstract.** It now describes both mechanisms and the operators covered by the second one, including the indefinite kinetic multiplier. It also states the positive results with exactly the audited hypotheses. The two version 1 sentences on smoothness are kept and now refer to the first solution.
- **§1.2, "Main results".** This section now contains three theorems.
  - Theorem 1.1 is unchanged.
  - **Theorem 1.2** is new and covers claim (C1). For $\gamma\in(0,1]$ and $\varepsilon>0$ it gives a map $\mathcal G$ with $\mathcal G(0)=0$ and $\mathrm{Lip}(\mathcal G)\le\gamma$, together with a $C^1$ solution with $\sup\|x\|\le\varepsilon$ that is nonzero before a finite time $t'$ and zero afterwards. It does so in three cases:
    - (a) $A=M_1$, multiplication by $s$ on $L^2(0,1)$, with $t'=256/(e\gamma^2)$;
    - (b) every $A$ with a linear isometry $V\colon L^2(0,\eta)\to\mathbb H$ such that $AV=VM_\eta$, with $t'=256\eta/(e\gamma^2)$; this includes the kinetic multiplier;
    - (c) $A=\mathrm{diag}(e^{-n\kappa})$ with $0<\kappa\le\kappa_*(\gamma)$, where $\kappa_*(\gamma)>10^{-5}\gamma$.
  - **Theorem 1.3** is new and covers claims (C2) and (C3). Backward uniqueness holds in four cases:
    - (a) closed range and $\mathrm{Lip}(\mathcal G)<1$ (this is version 1 Proposition 5.1);
    - (b) $A\le0$ and $\mathrm{Lip}(\mathcal G)<1$;
    - (c) $A\ge0$ injective, and $\mathcal G$ linear with $\|\mathcal G\|<1$;
    - (d) $A\ge0$ injective, and $\mathcal G\in C^2$ with self-adjoint derivative and $\sup\|D\mathcal G\|<1$, for solutions in $C^1((0,\infty);\mathbb H)$.

    Cases (a)–(c) cover all weak solutions. A final sentence adds that under (1.2), with $D\mathcal G$ self-adjoint, the $C^1$ assumption in (d) holds for every bounded weak solution, by [NZ, Theorem 1.3].
- **§1.3, "Ideas of the constructions".** Adds a paragraph on the transport mechanism and a paragraph on how the paper is organized.
- **§1.4.**
  - *Forward uniqueness:* adds that for $A\le0$ the energy argument gives Theorem 1.3(b).
  - *Degeneracy and sign of $A$* (formerly *Degeneracy of $A$*): adds that $A$ must also have some positive spectrum, and that the kinetic multiplier is covered by Theorem 1.2(b). The scope caveat of fix F6 (below) is included.
  - *Smoothness:* points to Theorem 1.3(d) and Corollary 6.7 for the self-adjoint case. It says that the smooth case remains open in general, in particular for indefinite $A$ and for non-self-adjoint $D\mathcal G$.
  - *Classical backward uniqueness:* explains when the classical arguments do apply. This is when $A\ge0$ is injective and the coefficient $M(t)$ is either constant, or self-adjoint and $C^1$. It also says that no novelty is claimed for the proofs of Theorem 1.3(c),(d).
  - *Cascades* and the paragraph on Miller's examples now also mention the second mechanism.
- **§1.1, Boltzmann motivation.** Now says that the equation is first put in the form $Aw_z=Q(w,w)$, with $A$ the multiplier [MZ]. Only after further reductions does it take the form (1.1) [PZ], as described in [NZ, §4].

### New Section 5: transport in the logarithmic spectral variable (claim C1)

- **§5.1, the moving bump.**
  - Lemma 5.1: regularity and the transport identity.
  - Lemma 5.2: the isometry identity $\|f-aTf\|^2=(1-a)^2\|f\|^2+a\|f-Tf\|^2$.
  - Lemma 5.3: reduces the chord condition, for all pairs of times including the end point, to the two profile inequalities (P1) and (P2).
- **§5.2.**
  - Lemma 5.4: the profile $\chi_2=\cos^2(\pi w/2)$, with a translation lower bound and its norms.
  - Theorem 5.5: $A=M_1$ with an explicit solution, using $\delta=\gamma/16$, $\mu=\delta^2$, $t'=256/(e\gamma^2)$ and $b_0=\varepsilon\delta^{-1/2}$.
- **§5.3.**
  - Corollary 5.6: transfer to every $A$ with $AV=VM_\eta$, via the dilation $D_\eta$ (`constructor_B.md` Corollary 4.1).
  - Example 5.7: the kinetic multiplier $\xi_1/(1+|\xi|^2)^{1/2}$ on $L^2(\mathbb R^3,m\,d\xi)$, with an explicit isometry. This operator is injective, not boundedly invertible, and indefinite.
  - Remark 5.8: a spectral sufficient condition for the hypothesis of Corollary 5.6.
- **§5.4, the compact diagonal variant** (`constructor_B.md` Theorem 4.3).
  - Lemma 5.9: a translation lower bound for even monotone profiles, with $K_4=\pi^2/1728$.
  - Lemma 5.10: sampling on the grid $\{-n\kappa\}$.
  - Theorem 5.11: the profile $\chi_4=\cos^4(\pi w/2)$, the explicit constants (5.6), and $\kappa_*(\gamma)\approx1.13\cdot10^{-5}\gamma$.
- **Bounded variant.** Composition with the metric projection onto a ball is Remark 7.1(e). It applies to Theorems 1.1 and 1.2.

### New Section 6: backward uniqueness (claims C2 and C3)

- **§6.1.**
  - Proposition 6.1: version 1 Proposition 5.1, unchanged.
  - Proposition 6.2: $A\le0$ and $\mathrm{Lip}(\mathcal G)<1$, for all weak solutions, using the energy identity [NZ, Lemma 2.3].
  - Remark 6.3: the example $A=0$, $\mathcal G=I$ shows that "$<1$" cannot be weakened to "$\le1$" in Propositions 6.1 and 6.2.
- **§6.2, Proposition 6.4.** $A\ge0$ injective and $L$ linear with $\|L\|<1$, for all weak solutions. The proof is written out in full. It uses complexification, a sectorial form on $V=A^{1/2}\mathbb H$, the holomorphic semigroup [Ka, Theorems VI.2.1 and IX.1.24, §IX.1.6], the Lions–Magenes lemma [DL, Ch. XVIII, §1] and the identity theorem. The paper proves directly two steps that `constructor_B.md` takes from the literature: that the semigroup orbit lies in $C([a_1,b];V)$, and the passage to the limit $a_1\downarrow a$.
- **§6.3.**
  - Lemma 6.5: the frequency-function argument for $\frac{d}{dt}(Ae)=-(I-P(t))e$, with $P(t)$ self-adjoint and $C^1$ on $[t_0,t')$, $\|P\|\le\gamma_1<1$ and $\int\|P'\|<\infty$.
  - Proposition 6.6: $C^2$ maps with self-adjoint derivative and $\sup\|D\mathcal G\|<1$, for $C^1$ solutions.
  - Corollary 6.7: all bounded weak solutions, under (1.2) with self-adjoint $D\mathcal G$.
  - Remark 6.8, consequences for the examples. No linear map, no $C^2$ map with self-adjoint derivative, and no self-adjoint $C^1$ family $P(t)$ with $\int\|P'\|<\infty$ can generate the solutions of Theorems 1.1 and 1.2(a),(c). A pointwise Householder choice of $P(t)$ shows that the obstruction is regularity in time.

### Section 7 (version 1 §5, from Remark 5.2 on)

- **Remark 7.1(e)** is new: bounded nonlinearities via the metric projection.
- **Remark 7.2** has one added sentence linking it to Lemma 6.5 and Remark 6.8.
- **Remark 7.5** has one added sentence. By Theorem 1.3(b) and Corollary 6.7, a counterexample with $A$ injective and $\mathcal G$ satisfying (1.2) would need either an indefinite $A$ or a derivative $D\mathcal G$ that is not self-adjoint.
- **§7.2** is retitled "Why the nonlinearity cannot be smooth for the first mechanism".
- **Open problems (§7.3).**
  - *The smooth case.* Records the positive answers for $A\le0$ and for $A\ge0$ with self-adjoint $D\mathcal G$, and notes that $D\mathcal G$ is in general not self-adjoint for a bilinear $\mathcal G$. It states the elementary reduction, using [NZ, Theorem 1.3] and the proof of Proposition 6.6, to a linear question with a coefficient $P\in C^1([a,b];\mathcal L(\mathbb H))$. That question is answered for constant $P$ (Proposition 6.4) and for self-adjoint $P$ (Lemma 6.5), and is otherwise posed as a question, not claimed.
  - *Intermediate regularity.* Notes that the transport solutions were not studied in this respect.
  - *Prescribed operators.* Records that Theorem 1.2 covers every operator that contains some $M_\eta$ as a part, and the eigenvalue ratios that both constructions need. It also says that the operator obtained after the reductions in [NZ, §4] was not checked.

### References

- **Added:** [DL] Dautray–Lions, Vol. 5, and [Ka] Kato, *Perturbation Theory for Linear Operators*, 2nd ed. This gives 23 references in total.
- **Publisher names** are omitted, as in version 1.

## Hypotheses, and what is not claimed

- **Fix F2 (injectivity and solution class).**
  - Theorem 1.3(c) and Proposition 6.4 assume that $A$ is injective.
  - Theorem 1.3(d) and Proposition 6.6 assume that $A$ is injective and that the solutions are $C^1$.
  - All bounded weak solutions are covered only under (1.2) with self-adjoint $D\mathcal G$ (Corollary 6.7).
  - The generalizations without injectivity or without the $C^1$ assumption are supported only by the blind reconstruction, and are not claimed.
- **Fix F3 (bound below 1).** Lemma 6.5 assumes $\|P(t)\|\le\gamma_1<1$, and Remark 6.8(iii) assumes $\sup_t\|P(t)\|<1$.
- **Fix F4 (regularity of the coupling).** The open problem poses the linear question for $P\in C^1([a,b];\mathcal L(\mathbb H))$, where Lemma 6.5 applies to self-adjoint $P$. Nothing is claimed for less regular couplings.
- **Fix F5 (sampled curve).**
  - `constructor_B.md` Proposition 5.1 (non-differentiability at $0$) is not included, so the gap it flags for the sampled curve does not arise.
  - For Theorem 1.2(c), the paper claims only what Remark 6.8 proves.
  - The paper says explicitly that the regularity of the nonlinearities in Theorem 1.2 was not studied.
- **Fix F6 (kinetic scope).** §1.1, §1.4 and Example 5.7 say three things: the result concerns the multiplier in the form $Aw_z=Q(w,w)$ of [NZ, §4]; the operator obtained after the further reductions was not checked; and our nonlinearities are unrelated to the collision operator.
- **Fix F1** concerns numerical values quoted in `constructor_B.md`. None of them appear in the paper.
- **Not included as results** from `constructor_B.md`:
  - Propositions 5.1 and 5.5;
  - R5.4, except for the elementary reduction, which is posed as an open question;
  - the heuristics in its §§5.4–5.5.
- **[NZ, Remark 1.2].** That remark (any $\gamma<1$ in place of $\frac14$) is not proved in [NZ]. So Corollary 6.7 is stated under (1.2) with the constant $\frac14$, and the paper says so.

## Verification

- **New proofs.** Every new proof was re-derived while writing and compared with `constructor_B.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md`. The checks covered:
  - the transport identity and the exact reduction in Lemmas 5.1–5.3;
  - the integrals in Lemma 5.4;
  - the inequalities $1.94\,\delta<0.13\gamma$ and $7.17\sqrt3\,\delta<0.78\gamma$;
  - the scaling and sampling estimates in Theorem 5.11;
  - the isometry in Example 5.7;
  - in Proposition 6.4: that the form is sectorial and closed, that the orbit is continuous in $V$, and the energy identity;
  - the derivative formulas and the continuity argument in Lemma 6.5.
- **Numerical constants.** The following were recomputed by a script using high-precision arithmetic: the norms of $\chi_2$, $\chi_4$ and their derivatives; $B_0$–$B_2$ and $C_0$–$C_2$; $\delta$ and $\kappa_*(\gamma)$; $\min|\chi_4'|$ on $[\frac16,\frac12]$; and $e^{1/16}$. Results: $C_0=9.0477$, $C_1=6.9789$, $C_2=44.397$ and $\kappa_*(\gamma)=1.1307\cdot10^{-5}\gamma$.
- **Small corrections made while writing.**
  - The operator $V\to V'$ is written $\widehat K$, to avoid a clash with $\mathcal K=\ker A$.
  - The semigroup orbit is called $y_a$.
  - §5.1 now assumes $\chi\not\equiv0$, which the strict inequality in Lemma 5.3 needs.

## Compilation and checks (version 2)

- **Build.** `latexmk -pdf main.tex` exits with code 0 and gives 20 pages. There are no LaTeX or package warnings, no undefined references or citations, and no overfull or underfull boxes.
  - `\raggedbottom` was added to avoid underfull vertical boxes.
  - `\texorpdfstring` is used for the mathematics in the title of §5.2.
- **Cleanup.** `latexmk -c` was run afterwards. The folder contains `main.tex`, `main.pdf`, the two audit reports, `STATUS.md`, this file and `v1/`. Neither `v1/` nor `STATUS.md` was modified.
- **Author, acknowledgments and names.** The author line and the acknowledgments are unchanged from version 1, and the company-name check gives the same result. The PDF metadata lists only the new title and the author.
- **Git.** No git write command was run.

# Version 2 — revisions after audit

Version 2 received two independent audits: `AUDIT_paper_1_v2.md` (PASS WITH MINOR REVISIONS) and `AUDIT_paper_2_v2.md` (PASS, optional suggestions only). Below, A1 and A2 refer to these two reports. The audited file is the committed version 2 `main.tex`, whose sha256 prefix `59a2d6000c04c0ce` matches the one recorded in audit 1. No mathematical statement or proof was changed.

## Required changes (audit 1)

| Audit item | Where | How it was addressed |
|---|---|---|
| A1 R1 (also A2 O1): case (c) does not sample the solution of (a) | §1.2, the paragraph after Theorem 1.2 | Now reads: "Case (c) is a compact version of (a): a bump of the same type, with a smoother profile and a smaller width, is sampled on a fine geometric grid of eigenvalues (Theorem 5.11)." |
| | §1.3, the paragraph on the transport mechanism | For consistency, "case (c) by sampling the bump" is now "case (c) by sampling a smoother and narrower bump of the same type". |
| A1 R2 (also A2 O2): the two statements about [NZ, Remark 1.2] disagree | §1.1 | Now reads: "In [NZ, Remark 1.2], the authors state that the constant $\frac14$ can be replaced by any $\gamma<1$ with essentially no change in the arguments, and they sketch the necessary changes in a footnote." This matches the source remark and its footnote. |
| | §6.3, after Corollary 6.7 | Now reads: "By [NZ, Remark 1.2], the constant $\frac14$ in (1.2) can be replaced by any $\gamma<1$; the necessary changes are sketched there in a footnote. Since only a sketch is given, we state Corollary 6.7 under (1.2)." Corollary 6.7 itself is unchanged. This also supersedes the statement in the Version 2 section above ("Hypotheses, and what is not claimed") that the remark is not proved in [NZ]. |

## Optional suggestions applied

- **A1 O1 (also A2 O4, first note).** §1.4, *Smoothness*, now says "no **continuous** nonlinearity for which it is a solution is of class $C^{1,\alpha}$ near the origin". This matches the hypothesis of Proposition 7.4.
- **A1 O2 (also A2 O3).** The last sentence of Theorem 1.3 now says that the $C^1$ assumption holds "after modification on a null set", as the proof of Corollary 6.7 already did.
- **A1 O3.** Theorem 1.2 now also gives $t'=e^{-1}\delta^{-2}$ in case (c), with $\delta$ from (5.6). This is the value $t'=\lambda_0/\mu$ used in Theorem 5.11.
- **A1 O4 (notation).** These clashes were removed:
  - the form domain in Proposition 6.4 is now $\mathcal V$, so it no longer clashes with the isometry $V$ of Theorem 1.2(b) and Corollary 5.6;
  - the unused macro for $\mathcal W$ was deleted;
  - the energy in Proposition 6.2 is now $\mathcal E(t)=\langle Ae(t),e(t)\rangle$, as in Lemma 6.5 (it was $Q$);
  - Lemma 6.5 no longer introduces $Q:=I-P$;
  - the introduction to §6.3 no longer introduces $B(t)$, and writes the frequency directly as $\langle(I-P(t))A^{-1/2}y,A^{-1/2}y\rangle/\|y\|^2$;
  - the constant of Lemma 5.9 is now $K_\varphi$, consistent with $K_4$.

  The other letters were not renamed: $K=A^{-1}$ in §1.4 and $K=-\Delta$ in the Miller paragraph (both version 1 text), the m-sectorial operator $K$ in Proposition 6.4, Miller's coefficient $Q(t,\zeta)$, the collision map $Q(w,w)$, the bilinear map $B$ and the constants $B_0$–$B_2$. Each is defined where it is used, and audit 1 notes that nothing is ambiguous.
- **A1 O5.**
  - In the proof of Proposition 6.4, the text now says that $d=y-y_a$ is defined on $[a,\infty)$ and does not depend on $a_1$. It then says that $\|d(t)\|\le\|d(a_1)\|$ for $a<a_1\le t\le b$, and hence $d=0$ on $(a,b]$.
  - In §7.3, "Proposition 6.4 answers this for constant $P$" is followed by "(extend $e$ by $0$ beyond $b$ and shift time)".
- **A2 O4 (second note).** In Remark 7.6, "(or at $0$)" is replaced by an explicit argument.
  - A segment that does not contain $0$ is split at the finitely many spheres it crosses.
  - For a segment that contains $0$, the argument uses $\|\mathcal F(z)\|\le3k_0\|z\|$. This holds for all $z$, because $\mathcal F=\mathcal F_0$ for $\|z\|\ge r_1$, and on each annulus $\mathcal F$ is a convex combination of maps $\mathcal F_N$ with $\mathcal F_N(0)=0$ and $\mathrm{Lip}(\mathcal F_N)\le3k_N\le3k_0$.
  - The conclusion $\mathrm{Lip}(\mathcal F)\le21k_0\le\frac78\gamma$ is unchanged.
- **A2 O5.** One sentence after the proof of Theorem 5.5 says that the constants of Lemma 5.4 are not optimized. It adds that, numerically, the best constant in the chord condition for that solution is about $0.13\gamma$. I recomputed this from the identity in the proof of Lemma 5.3: $0.1324\gamma$ for $\gamma=1$ (attained as $h\to0$), and about $0.131\gamma$ for smaller $\gamma$. This agrees with both audits and with the hostile audit.
- **A2 O6.** Remark 5.8 now notes that the spectral theorem holds in real Hilbert spaces as well.

## Optional suggestion not applied

- **A2 O4, third note.** This suggests sharpening "factor 6" in Remark 7.5 to $24/11$. That would replace a proved lower bound by a sharper one that needs its own proof, so it changes the mathematics. Remark 7.5 is unchanged.

## Compilation and checks (after audit)

- **Build.** `latexmk -pdf main.tex` exits with code 0 and gives 21 pages; it was 20 before, and the added sentences push the last five references onto page 21. There are no LaTeX or package warnings, no undefined references or citations, no overfull or underfull boxes, and no "??" in the PDF text.
- **Cleanup.** `latexmk -c` was run afterwards. The folder contains `main.tex`, `main.pdf`, the four audit reports, `STATUS.md`, this file and `v1/`. Neither `v1/` nor `STATUS.md` was modified.
- **Diff.** A word-level diff of the audited `main.tex` against the revised one shows only the changes listed above.
- **Author, acknowledgments and names.** The PDF metadata, the author line and the acknowledgments are unchanged. Company names appear only in the required acknowledgment line.
- **Git.** No git write command was run.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 2, status revision (22:03 PT, 21 December 2026): status of the smooth case

The question of [NZ, Section 5] for smooth nonlinearities under (1.2) has been answered since, in the negative (`targets/smooth-backward-nonuniqueness/AUDIT.md`; sheet N181). Exactly five lines of `main.tex` changed:
- l. 44 (abstract): "to our knowledge, the smooth case remains open in general" → "the smooth case in general was open when this paper was written, and it has been answered since, in the negative (see the note in the last section)".
- l. 145 (Section 1, "Smoothness"): "remains open in general, in particular for ..." → "was open when this paper was written; it has been shown since that it can fail, for a positive operator A and with DG not self-adjoint (see the note in Section 7.3)".
- l. 845 (Remark 7.5, "Scope"): "A smooth counterexample, if one exists, would need a genuinely different geometry" → "needs ...; such counterexamples have been found since this paper was written"; "would moreover need" → "moreover needs".
- l. 859 (Section 7.3, "The smooth case"): "To our knowledge, the question remains open in general" → "was open when this paper was written", followed by a dated note with the result (no proof; "will be given elsewhere"); at the end of the paragraph the answer (negative) to the linear question.
- l. 861 (Section 7.3, "Intermediate regularity"): the answer (yes, even for G in C^∞); the remarks that follow concern the constructions of the paper.
No statement, proof, number or reference of the paper changed. `main.tex` md5 b820b3207a46093390661d99afdd5633; `main.pdf` 21 pages, md5 078215fd57b7425607800d26d4ff2d9e; four runs, clean log.

**30 December 2026, 15:17 PT: one reference.** Section 7.3, note of 21 December 2026. Old: `The proof will be given elsewhere (problem N181 of this collection).` New: `The proof is in the companion paper \emph{Smooth counterexamples to backward uniqueness for a degenerate evolution equation and for parabolic equations} (2026), Theorem~1.1 \cite{Iv}.` Checked there: Theorem 1.1 with M_l = (l!)^s, s > 1, is the statement of the note (same operator, bound, solutions and extinction time). New reference [11]; the old references [11] to [23] are now [12] to [24]. No other change. `main.tex` md5 `306456cd42c7018928e95b93d71ebb6c` (before: `fe88d0463ac9db22498097f7c37aa6fc`), `main.pdf` md5 `fd246e9efd74e869bb355cc8f1c8993b` (changes with every build), 21 pages as before.
