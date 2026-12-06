# Paper audit #1, Version 2: `paper/backward-uniqueness/main.tex`

**Verdict: PASS WITH MINOR REVISIONS.**

I found no mathematical error in Version 2. Every new statement and proof in Sections 5 and 6 is correct and complete. I checked them line by line and recomputed every numerical constant independently, with 30-digit quadrature. Theorems 1.2 and 1.3 state exactly what Sections 5 and 6 prove, with the right quantifiers.

The hypotheses are the audited ones: those of `constructor_B.md`, with the hostile audit's fixes F2–F6 built in. In particular, injectivity of \(A\), the class of \(C^1\) solutions, and the strict bounds \(<1\) appear wherever the audited proofs need them.

The rest of the paper is in order:
- **v1 material.** The Version 1 material is unchanged except for the intended additions, and my three v1 fixes are still in place.
- **Citations.** The new citations (Kato, Dautray–Lions, and the Nazarov–Zumbrun results used in Section 6) say what is claimed.
- **Writing rules.** They are respected.
- **Compilation.** The paper compiles cleanly to the committed 20-page PDF.

The two required changes below are one-sentence wording corrections. One concerns a misdescription of the paper's own case (c). The other concerns an inconsistency about the status of a remark in the source paper. Neither affects any result, and I do not need to see the paper again once they are made.

## Required changes

**R1. The paper misdescribes case (c) of Theorem 1.2.**
- Location: `main.tex` line 105, the paragraph after Theorem 1.2.
- Current text: "Case (c) is a compact version of (a), in which the solution of (a) is sampled on a fine geometric grid of eigenvalues."
- Problem: Theorem 5.11 does not sample the solution of case (a), which is the solution of Theorem 5.5. Theorem 5.11 samples a different member of the bump family of §5.1:
  - the profile is \(\chi_4=\cos^4(\pi w/2)\) instead of \(\chi_2\), because \(\chi_4\in H^3\) is needed for the bound on \(\|F_Y'\|\);
  - the width is \(\delta=\gamma\sqrt{K_4}/(2C_0)\approx4.18\cdot10^{-3}\gamma\) instead of \(\gamma/16\);
  - so the amplitude and the extinction time \(e^{-1}/\delta^2\) are different too.
  
  The sampling is also done on \(X(\Theta)\) in the variable \(u=\log s\), with weight \(\kappa^{1/2}\).
- Fix, for example: "Case (c) is a compact version of (a): a bump of the same type, with a smoother profile and a smaller width, is sampled on a fine geometric grid of eigenvalues (Theorem 5.11)."

**R2. The paper describes the status of [NZ, Remark 1.2] inconsistently.**
- Locations: line 63 and line 755.
- Current text:
  - Line 63 states, without qualification: "By [NZ, Remark 1.2], the constant \(\frac14\) may be replaced by any \(\gamma<1\)."
  - Line 755, after Corollary 6.7, says: "… could be replaced by any \(\gamma<1\). This is not proved in [NZ], so we state Corollary 6.7 under (1.2)."
- Problem: the two sentences disagree. Also, "not proved" does not quite describe the source. NZ Remark 1.2 (source TeX lines 466–477) asserts the extension "with essentially no change in the arguments". It then sketches the change in a footnote: \(\|\mathcal G(x)\|\le\gamma\|x\|\) in step 1, "and similarly in higher-derivative estimates throughout".
- Fix, for example:
  - Line 63: "[NZ, Remark 1.2] states that the constant \(\frac14\) can be replaced by any \(\gamma<1\), and sketches the necessary changes."
  - Line 755: "Since only a sketch is given there, we state Corollary 6.7 under (1.2)."
- Restricting Corollary 6.7 to \(\frac14\) is correct as it stands, and agrees with the hostile audit (`audit_hostile_B.md` §6).

## Optional suggestions

- **O1** (carried over from my v1 re-review). Line 146 says "no nonlinearity for which it is a solution is of class \(C^{1,\alpha}\) near the origin". Proposition 7.4 assumes that \(\mathcal F\) is continuous on all of \(\ell^2\).
  - The statement is still true by localization. Steps 0–5 only use \(\mathcal F\) on a small ball around \(0\) and on the tail of the trajectory inside it.
  - Either add "continuous" or add one sentence saying this.
- **O2.** The last sentence of Theorem 1.3 (line 117) says the assumption \(x_1,x_2\in C^1\) "holds". The precise statement is that it "holds after modification on a null set", which is how the proof of Corollary 6.7 puts it.
- **O3.** Theorem 1.2 gives \(t'\) for cases (a) and (b) only. For parallel treatment, it could also give \(t'=e^{-1}\delta^{-2}\) in case (c), with \(\delta\) from (5.6).
- **O4.** Several letters carry more than one meaning. Each use is defined locally, so nothing is ambiguous, but renaming would help the reader:
  - \(K\): \(A^{-1}\) in §1.4, \(-\Delta\) in the Miller paragraph, the m-sectorial operator in Proposition 6.4, and the constant in Lemma 5.9;
  - \(Q\): the collision operator, \(\langle Ae,e\rangle\) in Proposition 6.2, and \(I-P\) in Lemma 6.5;
  - \(V\): the isometry in Theorem 1.2(b) and Corollary 5.6, and the form domain in Proposition 6.4;
  - \(B\): the bilinear map, \(B(t)\) in §6.3, and \(B_0,B_1,B_2\) in §5.4.
  
  The macros `\cV` and `\cW` are defined but never used. One option is to use `\cV` for the form domain.
- **O5.** Two clauses could be made explicit:
  - In the proof of Proposition 6.4: \(d=y-y_a\) is defined on \((a,\infty)\) independently of \(a_1\), and \(\|d(t)\|\le\|d(a_1)\|\) for \(a<a_1\le t\le b\).
  - In §7.3: Proposition 6.4 applies to the interval version for constant \(P\) after extending \(e\) by \(0\) beyond \(b\) and shifting time.

## 1. What was audited

- **Paper.** `main.tex`: 940 lines, sha256 prefix `59a2d6000c04c0ce`. `main.pdf`: 20 pages, 480221 bytes, sha256 prefix `80fe13691da5f41c`. Neither changed during the audit.
- **Comparison material:**
  - `v1/main.tex`, the version I passed;
  - `REVISIONS.md`, the "Version 2" section.
- **Background:**
  - `targets/backward-uniqueness/constructor_B.md`;
  - `audit_hostile_B.md`, for the verdicts and fixes F1–F6;
  - `blind_reconstruction_B.md`;
  - `AUDIT.md`, second part;
  - the Nazarov–Zumbrun source TeX `data/src/P134/main.tex`.
- **Method.**
  - I read every line of Sections 5 and 6, and every changed line elsewhere.
  - I diffed every v1 block against v2.
  - All numerics and the compile ran in `/tmp`. Apart from this report, I wrote nothing in the repository and ran no git write commands.
  - I did not open `AUDIT_paper_2.md`.

## 2. Section 5: the transport counterexamples

**§5.1 and Lemmas 5.1–5.3 (the moving bump).** All correct.
- I checked by hand:
  - the identities \(\Gamma=(1-e^v)\Psi+\mu e^v\Psi'=\delta\tilde\Gamma(v/\delta)\) and \(\tilde\Gamma=p\chi+e^{\delta w}\chi'\);
  - the scalings (5.2);
  - the time change \(\Theta'=1/\lambda\) with \(\lambda=\lambda_0(1-t/t')=e^{\omega(\Theta)}\).
- The transport identity \(e^u\partial_tX+X=Y\) (Lemma 5.1) is correct, and so is the bound on the derivative norm, \((b_0/\lambda_0)\|\Psi-\mu\Psi'\|e^{-(1-\mu)\Theta}\).
- The isometry identity \(\|f-aTf\|^2=(1-a)^2\|f\|^2+a\|f-Tf\|^2\) (Lemma 5.2) is correct.
- The reduction of the global chord condition to (P1) and (P2) (Lemma 5.3) is correct. This includes the case \(\Theta_2=\infty\).

**Lemma 5.4 and Theorem 5.5 (case (a), \(A=M_1\)).** All correct.
- The correlation formula for \(\chi_2\) gives \(\|\chi_2-\tau_b\chi_2\|^2\ge\frac13\min\{b^2,1\}\) in every case.
- The norms are exact:
  - \(\|\chi_2\|^2=\frac34\), \(\|\chi_2'\|^2=\frac{\pi^2}4\), \(\|\chi_2''\|^2=\frac{\pi^4}4\);
  - \(\|w\chi_2\|^2=\frac14-\frac{15}{8\pi^2}=0.0600228\) and \(\|w\chi_2'\|^2=\frac{\pi^2}{12}-\frac18=0.6974670\), both confirmed to 30 digits.
- The bounds hold: \(e^{1/16}=1.0644945<1.0645\), \(\|\tilde\Gamma\|\le1.93290<1.94\) and \(\|\tilde\Gamma'\|\le7.16846<7.17\).
  - The true values at \(\delta=\frac1{16}\) are \(1.8121\) and \(5.7028\), so these margins are genuine.
- With \(\delta=\gamma/16\):
  - (P2) holds because \(7.17\sqrt3\,\delta=0.7762\gamma<0.78\gamma\);
  - (P1) holds because \(1.94\,\delta=0.12125\gamma<0.13\gamma<\frac{\sqrt3}2\gamma\).
- The remaining claims are also correct:
  - \(\|x(t)\|=\frac{\sqrt3}2\varepsilon(1-t/t')^{1/\mu}\);
  - \(x\) is \(C^1\) at \(t'\) with \(x'(t')=0\), because \(\mu<1\);
  - the formula for \(g\) and \(t'=256/(e\gamma^2)\).

**Corollary 5.6, Example 5.7 and Remark 5.8 (case (b), kinetic operator).** All correct.
- Corollary 5.6:
  - \(M_\eta D_\eta=\eta D_\eta M_1\), and rescaling time by \(\eta\) gives \(t'=256\eta/(e\gamma^2)\);
  - \(\hat{\mathcal G}\) is \(\gamma\)-Lipschitz because \(\|V^*\|\le1\) and \(V^*V=I\).
- Example 5.7: the map \(V\varphi=m^{-1/2}(\partial_1\nu)^{1/2}\varphi(\nu)\) on \(\{\xi_1>0,\ 0<\xi_2,\xi_3<1\}\) is an exact isometry.
  - Here \(\partial_1\nu=(1+\xi_2^2+\xi_3^2)/\langle\xi\rangle^3\), and \(\xi_1\mapsto\nu\) maps \((0,\infty)\) onto \((0,1)\).
  - The operator is injective, not boundedly invertible, and indefinite.
  - The scope caveat (F6) appears in §1.4, in Example 5.7 and in §7.3.
- Remark 5.8: the spectral-measure criterion is correct. The map \(f\mapsto f\,(d\mu_0/ds)^{-1/2}\) is unitary from \(L^2(ds)\) onto \(L^2(\mu_0)\) and commutes with multiplication by \(s\).

**§5.4 (case (c), the compact variant).** All correct.
- **Facts about \(\chi_4\).**
  - \(\chi_4\in C^3\), \(\chi_4'''\) is Lipschitz, and \(\chi_4\in H^3\). In fact \(\chi_4\in H^4\).
  - \(\chi_4\) is even and nonincreasing on \([0,\infty)\).
  - \(|\chi_4'|=\pi\cos^2(\pi w/2)\sin\pi w\). On \([\frac16,\frac12]\) it is unimodal with minimum \(1.4656\ge\frac\pi4\), attained at \(w=\frac16\).
  - \(\sup|\chi_4'|=2.0405\), so \(\delta\sup|\chi_4'|\le1\).
- **Lemma 5.9.**
  - Monotonicity of \(\rho\) follows from the layer-cake formula and Tonelli. The overlap length of \((-r,r)\) and \((c-r',c+r')\) is \(2\min\{r,r'\}\), and then \((r+r'-c)_+\), so it is nonincreasing in \(c\).
  - For \(c\le(w_2-w_1)/2\), the bound \(\ge m_*c\) holds on \([w_1+c,w_2]\) and on \([-w_2+c,-w_1]\). These two intervals are disjoint, so \(\rho(c)\ge(w_2-w_1)m_*^2c^2\ge Kc^2\).
  - For larger \(c\), monotonicity gives \(\rho\ge K\).
  - With \([w_1,w_2]=[\frac16,\frac12]\) and \(m_*=\frac\pi4\) this gives \(K_4=\pi^2/1728\).
- **Lemma 5.10.**
  - The cells tile \(\mathbb R\), and \(\|(F^2)'\|_{L^1}\le2\|F\|\|F'\|\).
  - Points \(u_n\) with \(n\le0\) lie in \([0,\infty)\subset(-\kappa,\infty)\), where \(F\) vanishes.
- **Theorem 5.11.**
  - The coordinate equation is \(e^{-n\kappa}x_n'+x_n=(\mathcal SY(\Theta))_n\).
  - On \([0,t_1]\), \(t_1<t'\), only finitely many coordinates are active; at each time at most \(2\delta/\kappa+1\) are nonzero.
  - Both \(\|x\|\) and \(\|x'\|\) are bounded, and \(x\) is \(C^1\) at \(t'\).
  - The formula for \(\tilde\Gamma''\) is correct.
  - The four bounds on \(F_X,F_X',F_Y,F_Y'\) hold. I re-derived each from Lemma 5.2, the scalings, Lemma 5.9, \(\|f-\tau_cf\|\le\min\{|c|\|f'\|,2\|f\|\}\) and \(K_4\le\frac{35}{64}=\|\chi_4\|^2\).
  - The conclusions follow: \(\|\mathcal SF_X\|^2\ge\frac12\|F_X\|^2\) and \(\|\mathcal SF_Y\|^2\le(\frac{\gamma^2}4+\frac{\gamma\kappa C_2}{\sqrt{K_4}})\|F_X\|^2\le\frac{\gamma^2}2\|F_X\|^2\). Hence \(\|\mathcal SF_Y\|\le\gamma\|\mathcal SF_X\|\).
  - \(x(t)\ne0\) before \(t'\).
  - The bound \(\sup\|x\|\le\varepsilon\) follows from \(\|\chi_4'\|/\|\chi_4\|\le C_1/(2\sqrt{K_4})\) and the factor \(\frac54\) built into \(b_0\).
  - Every use of \(\kappa\) is an upper bound, so the statement for all \(0<\kappa\le\kappa_*(\gamma)\) is justified.

**Recomputed constants for §5.4.** I computed these with mpmath at 30 digits.

| Quantity | Paper | Recomputed |
|---|---|---|
| \(\|\chi_4\|^2,\ \|\chi_4'\|^2,\ \|\chi_4''\|^2,\ \|\chi_4'''\|^2\) | \(\frac{35}{64},\ \frac{5\pi^2}{16},\ \frac{\pi^4}2,\ \frac{5\pi^6}4\) | exact (0.546875, 3.084251, 48.704546, 1201.7365) |
| \(\|w\chi_4\|,\ \|w\chi_4'\|,\ \|w\chi_4''\|\) | not stated | 0.156611, 0.671436, 2.609741 |
| \(B_0,\ B_1,\ B_2\) | not stated | 2.036181, 9.047749, 44.396654 |
| \(C_0=\max\{B_1,2B_0\}\) | \(\approx9.048\) | 9.047749 (equal to \(B_1\)) |
| \(C_1=\max\{\|\chi_4''\|,2\|\chi_4'\|\}\) | \(\approx6.979\) | 6.978864 (equal to \(\|\chi_4''\|\)) |
| \(C_2=\max\{B_2,2B_1\}\) | \(\approx44.40\) | 44.396654 (equal to \(B_2\)) |
| \(\delta/\gamma\) | \(\approx4.18\cdot10^{-3}\) | \(4.17645\cdot10^{-3}\) (below \(\frac1{16}\), so the second entry of the min applies) |
| \(\kappa_*(\gamma)/\gamma\) | \(K_4/(8C_0C_1)\approx1.13\cdot10^{-5}\) | \(1.130683\cdot10^{-5}\). The other two entries are \(4.26\cdot10^{-4}\gamma\) and \(\frac12\), and \(>10^{-5}\gamma\) holds as stated in Theorem 1.2(c) |

## 3. Section 6: the positive results

- **Proposition 6.1 (closed range).** Identical to v1 Proposition 5.1, which I verified in the v1 audit.
- **Proposition 6.2 (\(A\le0\)).** Correct.
  - [NZ, Lemma 2.3] applies to \(e=x_1-x_2\). It needs only \(e\in L^2_{loc}\), \(Ae\in H^1_{loc}\), and \(A\) bounded and self-adjoint.
  - This gives \(Q'\le-2(1-\gamma)\|e\|^2\) and \(Q(t')=0\), so \(Q\ge0\) on \((0,t']\).
  - \(A\le0\) gives \(Q\le0\) almost everywhere, hence everywhere by continuity. So \(Q\equiv0\), and \(\int_t^{t'}\|e\|^2=0\).
  - Neither \(\mathcal G(0)=0\) nor boundedness of the solutions is used, as the paragraph after Theorem 1.3 says.
- **Remark 6.3.** Correct. With \(A=0\) and \(\mathcal G=I\), every \(L^2_{loc}\) function is a solution. \(A=0\) has closed range and is nonpositive.
- **Proposition 6.4 (\(A\ge0\) injective, \(\|L\|<1\)).** Correct and complete.
  - Complexification preserves the norms, positivity and injectivity.
  - \(V=A^{1/2}\mathbb H\) with \(\|y\|_V=\|A^{-1/2}y\|\) is a Hilbert space, densely and continuously embedded in \(\mathbb H\).
  - The form satisfies \(|k|\le(1+\gamma)\), \(\operatorname{Re}k\ge(1-\gamma)\) and \(|\operatorname{Im}k|\le\frac\gamma{1-\gamma}\operatorname{Re}k\). So it is sectorial with semi-angle \(\arctan\frac\gamma{1-\gamma}<\frac\pi2\), and closed because its form norm is equivalent to \(\|\cdot\|_V\).
  - Kato VI.2.1 and IX.1.24 are applied with their exact hypotheses.
  - \(y=A^{1/2}e\) satisfies \(y'=-\widehat Ky\) in \(V'\), so \(y\in W(a,b)\).
  - The orbit satisfies \(y_a\in C([a_1,b];V)\), via \(\|u\|_V^2\le(1-\gamma)^{-1}\|Ku\|\|u\|\) for \(u\in D(K)\).
  - The Lions–Magenes energy equality gives \(\|d(t)\|\le\|d(a_1)\|\to0\). The identity theorem on the sector then gives \(y(a)=0\).
  - The paper proves directly the orbit-membership step that `constructor_B` took from Dautray–Lions §3, labelled (L2) there. The direct argument is correct.
  - The hypotheses are those of the audited P5.2 with fix F2: \(A\ge0\) injective, \(\|L\|<1\), all weak solutions.
- **Lemma 6.5 (frequency function).** Correct.
  - The identities are right: \(\mathcal E'=-2\mathcal D\), \(\mathcal D'=-\langle P'e,e\rangle-2\langle Ae',e'\rangle\) (this uses \(P=P^*\)), and \(\mathcal D^2\le\langle Ae',e'\rangle\mathcal E\).
  - The frequency satisfies \(\mathfrak q'\le\|P'\|\mathfrak q/(1-\gamma_1)\), and Gronwall gives \((\log\mathcal E)'\ge-2\mathfrak q_*\).
  - The continuation argument with the supremum \(T\) is sound. The limit \(t\uparrow t'\) uses \(e\in C([t_0,t'])\).
  - The hypothesis \(\gamma_1<1\) is fix F3.
- **Proposition 6.6 (\(C^2\), self-adjoint \(D\mathcal G\)).** Correct.
  - \(P(t)=\int_0^1D\mathcal G(x_2+\theta e)\,d\theta\) is self-adjoint with \(\|P\|\le\gamma\).
  - \(P\) is \(C^1\) in operator norm, by differentiating under the integral sign; the integrand's derivative is jointly continuous.
  - The proof then applies Lemma 6.5 on \([t_0,t']\).
  - The paragraph after the statement correctly shows that weak solutions in \(C^1\) solve the equation everywhere and coincide on \([t',\infty)\).
  - The hypotheses are those of the audited P5.3 with F2: injectivity and \(C^1\) solutions.
- **Corollary 6.7.** Correct.
  - [NZ, Theorem 1.3] (source lines 481–484) assumes only that \(A\) is bounded and self-adjoint, that \(\mathcal G\in C^\infty\) satisfies (1.2), and that the solutions lie in \(L^\infty\), as the paper says.
  - It is stated with the constant \(\frac14\). For the sentence that follows it, see R2.
- **Remark 6.8.** Correct.
  - The operators in Theorem 1.1 and Theorem 1.2(a),(c) are \(\ge0\) and injective, and the solutions are \(C^1\) with \(x(0)\ne0\) and \(x(t')=0\).
  - Items (i)–(iii) follow from Proposition 6.4, from Proposition 6.6 (with \(\mathcal G(0)=g(t')=0\)), and from Lemma 6.5 with \(t_0=0\), respectively.
  - The Householder operator \(P=\frac{\|g\|}{\|x\|}H\) is self-adjoint, satisfies \(Px=g\) and has norm \(\|g\|/\|x\|\le\Lambda\).
  - \(\Lambda=\frac38\gamma_0<1\) for Theorem 1.1.
- **Not used.** The paper correctly does not use the generalizations in `blind_reconstruction_B.md` that were never hostile-audited: the linear case without injectivity, and weak solutions in the gradient case.

## 4. Statements versus proofs

- **Theorem 1.2.**
  - (a) is Theorem 5.5, (b) is Corollary 5.6, and (c) is Theorem 5.11.
  - The quantifiers match: \(\gamma\in(0,1]\), \(\varepsilon>0\), a \(C^1\) solution satisfying the equation at every \(t\ge0\), \(\sup\|x\|\le\varepsilon\), nonzero before \(t'\) and zero after.
  - The values of \(t'\) in (a) and (b) match the proofs.
  - The explanatory paragraph needs R1.
- **Theorem 1.3.**
  - (a)–(d) are Propositions 6.1, 6.2, 6.4 and 6.6. The final assertion is Corollary 6.7 together with [NZ, Theorem 1.3]; see O2.
  - The paragraph after it is accurate. (a) and (b) need neither bounded solutions nor \(\mathcal G(0)=0\), and (c) needs no bounded solutions.
- **Abstract, §1.3 and §1.4.** These agree with the body:
  - the two mechanisms;
  - the scope of the positive results ("among \(C^1\) solutions"; "covers all bounded solutions under the smoothness hypotheses of Nazarov and Zumbrun when \(D\mathcal G\) is self-adjoint");
  - "\(A\) must have some positive spectrum", which is the contrapositive of Theorem 1.3(b);
  - the kinetic caveat;
  - "We do not claim novelty for these arguments".
- **Changes in §7.**
  - Remark 7.1(e) is correct. The metric projection onto the ball of radius \(\sup\|x\|\) is 1-Lipschitz and fixes the trajectory, and \(\|\mathcal G\circ r\|\le\gamma\varepsilon\).
  - The new sentence in Remark 7.5 is correct. \(A\le0\) is excluded by Theorem 1.3(b), and \(A\ge0\) with self-adjoint \(D\mathcal G\) is excluded by Corollary 6.7.
  - The §7.3 reduction to the linear question is correct. NZ's estimate (1.3) with \(k=1\) bounds \(x_i'\) on \([t_0,\infty)\), so \(P\in C^1([a,b])\).
  - "Proposition 6.4 answers this for constant \(P\), and Lemma 6.5 for self-adjoint \(P\)" is correct. On a compact interval \(\int\|P'\|<\infty\) holds automatically; see O5.

## 5. Hypotheses versus the audited results

| Paper | `constructor_B.md` | Hostile audit B | Agreement |
|---|---|---|---|
| Thm 1.2(a), Thm 5.5 | Theorem 1 | VALID | same parameters: \(\delta=\gamma/16\), \(\mu=\delta^2\), \(t'=256/(e\gamma^2)\) |
| Thm 1.2(b), Cor 5.6, Ex 5.7 | Cor 4.1 and the kinetic example | VALID (F6) | same hypothesis, an isometry \(V\) with \(AV=VM_\eta\); F6 caveat included |
| Thm 1.2(c), Thm 5.11 | Theorem 4.3 | VALID | same profile, constants, \(\delta\), \(b_0\) and sampling lemma; the paper allows any \(\kappa\le\kappa_*\), which is justified (Section 2) |
| Thm 1.3(b), Prop 6.2 | Prop 4.2 | VALID | identical: \(\Lip<1\), all weak solutions |
| Thm 1.3(c), Prop 6.4 | P5.2 | VALID WITH FIXES (F2) | \(A\ge0\) injective; \(\|L\|<1\); all weak solutions |
| Lemma 6.5 | Lemma 5.3′ | VALID (F3) | \(\gamma_1<1\) |
| Thm 1.3(d), Prop 6.6 | P5.3 | VALID WITH FIXES (F2) | injective; \(C^1\) solutions |
| Cor 6.7 | P5.3, "in particular" | §6 of the audit: rigorous only with \(\frac14\) | stated with \(\frac14\) |
| §7.3 linear question | §5.4 question | F4 | posed for \(P\in C^1([a,b])\) |
| P5.1, P5.5 not included | — | VALID; F5 | the paper makes no smoothness claim for the curves of Theorem 1.2 |

## 6. Integration with Version 1

- **Sections 2–4.** These are identical to v1 except for the section title "The spiral construction" and a new label `s:proof`.
- **Unchanged blocks.** The following are identical to v1:
  - Theorem 1.1;
  - Proposition 6.1 (v1 Proposition 5.1);
  - Definition 7.3, Proposition 7.4 with its proof, and Remark 7.6;
  - Remark 7.1(a)–(d).
- **Additions.** Remark 7.1(e), one sentence in Remark 7.2 and one sentence in Remark 7.5. All are correct.
- **My v1 fixes are in place:**
  - the abstract says "no continuous nonlinearity … differentiable at the origin";
  - "spirals … that vanish in finite time" (abstract and §1.4), and "every spiral with \(t'<\infty\)" (Remark 7.5);
  - Step 0 of Proposition 7.4 no longer transfers \(\|\dot E\|\le k\).
- **Cross-references.** All resolve, and the label numbers in the `.aux` file agree with the map in `REVISIONS.md`. Equation (5.6) and Corollary 5.6 share a number, which is the amsart default and causes no ambiguity.

## 7. Citations

- **[NZ].**
  - Theorem 1.3 assumes only bounded self-adjoint \(A\) (source lines 481–484).
  - Lemma 2.3 is the energy identity.
  - §4 matches the new Boltzmann sentence (source lines 1723–1745): the form \(Aw_z=Q(w,w)\) with \(A=\xi_1/\langle\xi\rangle\) and \(Q\) bilinear, from [MZ1]. Then "some straightforward further reductions [PZ1, Z1]" lead to (1.1) with \(t=z\) and \(\mathcal G=B(x,x)\).
  - Remark 1.2: see R2.
  - §5 is the location of the question.
- **[Ka].** T. Kato, *Perturbation Theory for Linear Operators*, 2nd ed., Grundlehren 132, 1976.
  - Theorem VI.2.1 is the first representation theorem.
  - Theorem IX.1.24 states that an m-sectorial operator with semi-angle \(\theta<\pi/2\) generates a semigroup holomorphic in \(|\arg\zeta|<\frac\pi2-\theta\).
  - §IX.1.6 is the section on holomorphic semigroups.
  - Others cite these theorem numbers the same way, and the hostile audit checked them.
- **[DL].** Dautray–Lions, Vol. 5, *Evolution Problems I* (1992). Its chapters are XIV–XVIII, with Ch. XVIII "Evolution Problems: Variational Methods", whose §1 contains \(W(a,b)\subset C([a,b];\mathbb H)\) and the energy identity. This is the Lions–Magenes lemma, as cited.
- **[AN2] and [BT]** for the frequency-function argument are appropriate. All other references are unchanged from v1, where I verified them.
- **Publishers.** The new entries name no publisher, which is consistent with the rule against company names.

## 8. Writing rules

- **Author.** The only author is Paata Ivanisvili, both in `\author` and in the PDF metadata.
- **Affiliations.** There are no affiliation, address or email lines.
- **Company names.** The only company names are in the final acknowledgment line, "This work was done with Grok Bot and Cursor agents.". The PDF Creator and Producer fields are empty.
- **Front matter.** The title (including the PDF title), the MSC codes and the keywords are appropriate.

## 9. Compilation

I copied `main.tex` to `/tmp/audit1_v2/build` and ran `latexmk -pdf -interaction=nonstopmode -halt-on-error`.
- Exit code 0, 20 pages, 480221 bytes.
- No LaTeX or package warnings, no overfull or underfull boxes, and no undefined or multiply defined references.
- The `pdftotext` output is identical to that of the committed `main.pdf`.

## Re-review of revised version 2

**Final verdict: PASS.**

Both required changes are made correctly. The other edits are wording, notation and one clarified proof sketch; none changes a statement, and I found no new error.

**What I compared.** The revised `main.tex` (941 lines, sha256 prefix `f860fd2b3591e9cd`) and `main.pdf` (21 pages, sha256 prefix `2fea37c3c49bf75a`) against the version audited above (sha256 prefix `59a2d6000c04c0ce`).
- I made a line diff and a token-level diff. They show 29 hunks, all of them listed in `REVISIONS.md`, "Version 2 — revisions after audit".
- Nothing else changed.

**R1 (case (c)) is fixed.**
- Line 104 now reads: "Case (c) is a compact version of (a): a bump of the same type, with a smoother profile and a smaller width, is sampled on a fine geometric grid of eigenvalues (Theorem 5.11)."
- This is accurate: the profile is \(\chi_4\) instead of \(\chi_2\), and the width is \(\delta\approx4.18\cdot10^{-3}\gamma\) instead of \(\gamma/16\).
- The sketch in §1.3 (line 132) was changed to match.

**R2 ([NZ, Remark 1.2]) is fixed.**
- Line 62 now reads: "In [NZ, Remark 1.2], the authors state that the constant \(\frac14\) can be replaced by any \(\gamma<1\) with essentially no change in the arguments, and they sketch the necessary changes in a footnote." This matches the source remark and its footnote (source lines 466–477).
- Line 756 now reads: "… the necessary changes are sketched there in a footnote. Since only a sketch is given, we state Corollary 6.7 under (1.2)."
- The two passages now agree, and Corollary 6.7 is unchanged.

**My optional suggestions O1–O5 were applied correctly:**
- "continuous" was added in §1.4 (line 145);
- "after modification on a null set" was added in Theorem 1.3 (line 116);
- Theorem 1.2(c) now gives \(t'=e^{-1}\delta^{-2}\), which equals \(\lambda_0/\mu\) in Theorem 5.11.

The notation was cleaned up. Every occurrence was renamed and no stale symbol is left:
- \(\mathcal V\) for the form domain in Proposition 6.4;
- \(\mathcal E\) for the energy in Proposition 6.2;
- \(Q:=I-P\) and \(B(t)\) were removed from §6.3;
- \(K_\varphi\) in Lemma 5.9;
- the unused macro `\cW` was deleted.

The two rewritten passages are correct:
- The rewritten derivative in Lemma 6.5, \(\mathcal D'=-\langle P'e,e\rangle+2\langle(I-P)e,e'\rangle=-\langle P'e,e\rangle-2\langle Ae',e'\rangle\), is correct.
- The clarified end of the proof of Proposition 6.4 is correct: \(d\) is defined on \([a,\infty)\) independently of \(a_1\), \(\|d(t)\|\le\|d(a_1)\|\), hence \(d=0\) on \((a,b]\). So is the added parenthesis in §7.3.

**Edits from the other report, all correct:**
- **Remark 7.6.** "(or at \(0\))" is replaced by an explicit argument, which I checked.
  - On a segment through \(0\), \(\|z-z'\|=\|z\|+\|z'\|\).
  - Also \(\|\mathcal F(z)\|\le3k_0\|z\|\) for all \(z\). This is because \(\mathcal F=\mathcal F_0\) for \(\|z\|\ge r_1\), and on each annulus \(\mathcal F\) is a convex combination of maps that vanish at \(0\) and are \(3k_0\)-Lipschitz.
  - So \(\|\mathcal F(z)-\mathcal F(z')\|\le3k_0\|z-z'\|\) on such a segment.
  - A segment that avoids \(0\) meets only finitely many spheres, and the bound \(21k_{N-1}\) on an annulus does not need convexity.
  - The conclusion \(\Lip(\mathcal F)\le21k_0\le\frac78\gamma\) is unchanged.
- **New sentence after Theorem 5.5.** It says the best constant in the chord condition is "about \(0.13\gamma\)". I recomputed the supremum over \(h\) of the ratio given by the identity in the proof of Lemma 5.3:

  | \(\gamma\) | Best constant |
  |---|---|
  | \(1\) | \(0.1325\gamma\) (attained as \(h\to0\)) |
  | \(\frac12\) | \(0.1312\gamma\) |
  | \(\frac14\) | \(0.1308\gamma\) |
  | \(\frac1{16}\) | \(0.1307\gamma\) |

  This agrees with the sentence and with the hostile audit's value \(0.1324\gamma\). The sentence is presented as a numerical observation and is not used anywhere.
- **Remark 5.8.** The added remark that the spectral theorem holds in real Hilbert spaces is correct.

**Compilation.** I ran `cp -r` to `/tmp/audit1_v2r`, then `latexmk -pdf`.
- Exit code 0, 21 pages, 482514 bytes.
- No warnings, no overfull or underfull boxes, no undefined references, and no "??".
- The text is identical to the committed `main.pdf`.
- The `.aux` label map is identical to that of the audited version, so all theorem and equation numbers are unchanged.
- Metadata: author Paata Ivanisvili, empty Creator and Producer fields.
- The writing rules still hold: the author line is unchanged, and company names appear only in the acknowledgment line.
