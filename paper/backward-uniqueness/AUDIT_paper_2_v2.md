# Paper Auditor #2: audit of Version 2

**Paper.** *Backward uniqueness and non-uniqueness for a degenerate evolution equation* (v2, 20 pp.), `main.tex`. Compared with v1 (`v1/main.tex`), which I passed earlier.

**What I used.** The paper itself. `REVISIONS.md` "Version 2", only for the list of changes. The Nazarov–Zumbrun source (arXiv:2203.14862). Kato's book and the table of contents of Dautray–Lions Vol. 5, to check the new citations. I did not read `AUDIT_paper_1.md` or anything under `/workspace/targets/`, and I ran no git write command.

## Verdict: **PASS**

No changes are required. I checked every new statement and proof line by line: the new Section 5, the new Section 6, and the new text in Sections 1 and 7. I recomputed every constant, exactly where possible, and tested the constructions numerically. All of it is correct.

The v1 mathematics is unchanged. The two new citations are accurate. The writing rules are met, and a temporary copy compiles cleanly to 20 pages. Six optional suggestions (O1–O6) are at the end.

---

## 1. Scope of the changes; v1 material intact

Running `diff v1/main.tex main.tex` gives 26 lines removed and 455 lines added.

- **§2 Preliminaries**, including Theorem 2.1 (Kirszbraun–Valentine) and Lemma 2.2 (Reduction): byte-identical to v1.
- **§3 (spiral construction) and §4 (proof of Theorem 1.1):** identical to v1, except for the new section title "The spiral construction" and a new label `s:proof`.
- **Proposition 6.1 (closed range):** v1's closed-range proposition, moved here verbatim.
- **Unchanged statements** (checked by diffing §7 of v1 against §7 of v2): Theorem 1.1, Definition 7.3, Proposition 7.4 (the smoothness obstruction) with its proof, and Remarks 7.1(a)–(d) and 7.6.
- **New material:**
  - Theorem 1.2 and §5.
  - Theorem 1.3 and §6 (except Proposition 6.1).
  - Remark 7.1(e).
  - A new final sentence in Remark 7.2 (pointing to Lemma 6.5 and Remark 6.8), and one new sentence in Remark 7.5.
  - The §7.2 title now says "for the first mechanism".
  - In §7.3 (open problems), the paragraphs "The smooth case" and "Prescribed operators" are rewritten, and "Intermediate regularity" gains one sentence.
  - Revised §1.2–1.4, abstract, title, keywords and MSC.
  - Two new references, [DL] and [Ka].

## 2. Section 5 (Theorem 1.2): line-by-line check

### 2.1 The moving bump (§5.1)

- **(5.1)–(5.2).** SymPy confirms the identity \(\Gamma(v)=\delta\tilde\Gamma(v/\delta)\): \(\Gamma(\delta w)-\delta\tilde\Gamma(w)\equiv0\). The four scaling identities follow from the substitution \(v=\delta w\). In particular \(\|\Gamma\|=\delta\cdot\delta^{1/2}\|\tilde\Gamma\|\). The support claims are correct.
- **Time change.** The three identities \(e^{-\Theta}=(1-t/t')^{1/\mu}\), \(e^{\omega(\Theta(t))}=\lambda_0e^{-\mu\Theta}=\lambda(t)\) and \(\Theta'=1/(\mu t'(1-t/t'))=1/\lambda(t)\) all hold, using \(\mu t'=\lambda_0\).
- **Lemma 5.1.**
  - (a) This is the standard Bochner-integral argument; correct.
  - (b) We get \(X'(\Theta)=b_0e^{-\Theta}\tau_\omega(\mu\Psi'-\Psi)\) from \(\frac{d}{dc}\tau_cf=-\tau_cf'\) and \(\omega'=-\mu\). Then \(e^u\lambda^{-1}\tau_\omega f=\tau_\omega(e^vf)\), and \(e^v(\mu\Psi'-\Psi)+\Psi=\Gamma\). Correct.
  - (c) Correct.
- **Lemma 5.2 (isometry identity).** Both sides equal \((1+a^2)\|f\|^2-2a\langle f,Tf\rangle\). Correct.
- **Lemma 5.3 (reduction to the profiles).**
  - From \(\omega(\Theta_2)=\omega(\Theta_1)-\mu h\) we get \(F_X=b_0e^{-\Theta_1}\tau_{\omega_1}(\Psi-a\tau_{-\mu h}\Psi)\). Both bracket coefficients \((1-a)^2\) and \(a\) are positive, so (P1) and (P2) give the chord bound term by term.
  - The first term of the bracket gives the lower bound \((1-e^{\Theta_1-\Theta_2})\|X(\Theta_1)\|\). The case \(\Theta_2=\infty\) follows from (P1).
  - All functions involved are supported in \((-\infty,-1+\delta]\), so working in \(L^2(\mathbb R)\) is legitimate.

### 2.2 Multiplication by \(s\) on \(L^2(0,1)\) (§5.2)

- **Norms of \(\chi_2\).** SymPy confirms all five exact values: \(\|\chi\|^2=\frac34\), \(\|\chi'\|^2=\frac{\pi^2}4\), \(\|\chi''\|^2=\frac{\pi^4}4\), \(\|w\chi\|^2=\frac14-\frac{15}{8\pi^2}\) and \(\|w\chi'\|^2=\frac{\pi^2}{12}-\frac18\). It also confirms the auxiliary integrals \(-4/\pi^2\) and \(1/\pi^2\).
- **Formula for \(R(c)\).**
  - The product-to-sum identity has residual \(\le10^{-16}\) at random points.
  - The closed form agrees with direct quadrature on \(c\in[0,2]\), with maximum error \(10^{-31}\).
  - SymPy confirms \(R'(c)\) symbolically.
- **Lemma 5.4(a).** Each of the four cases is correct, including \(\frac12(1-\frac1\pi)=0.3408>\frac13\). Numerically, \(\min_c\|\chi_2-\tau_c\chi_2\|^2/\min\{c^2,1\}=1.25\), against the claimed \(\frac13\).
- **Lemma 5.4(b).**
  - SymPy confirms the formula for \(\tilde\Gamma'\). Also \(|p|\le|w|e^{\delta|w|}\), and \(e^{1/16}=1.064494<1.0645\).
  - The printed decimals are upward roundings of the exact norms 0.244995, 1.570796, 0.866025, 0.835145, 0.098175 and 4.934802.
  - First bound: \(1.0645\times1.8159=1.9330<1.94\). Second bound: \(1.0645\times6.7344=7.1688<7.17\). The second is tight but correct; with exact norms it is 7.1685.
- **Theorem 5.5.**
  - \(\mathcal U\) is unitary from \(L^2(0,1)\) onto \(L^2(-\infty,0)\), and \(\mathcal UA\mathcal U^{-1}=e^u\).
  - \(\mathcal Ux(t)=X(\Theta(t))\), because \(e^{u/2}s^{-1/2}=1\) and \(w=(u-\omega)/\delta\).
  - The solution is \(C^1\) at \(t'\) because \(1/\mu=256/\gamma^2>1\).
  - \(\|x(t)\|=\frac{\sqrt3}2\eps(1-t/t')^{1/\mu}\), and the formula for \(g\) follows from \(s/\lambda=e^{\delta w}\).
  - (P2): \(7.17\sqrt3\,\gamma/16=0.7762\gamma<0.78\gamma\). (P1): \(1.94\delta=0.121\gamma<0.13\gamma<\frac{\sqrt3}2\gamma\).
  - \(t'=256/(e\gamma^2)\), and the support lies in \((0,e^{-15/16}]\).
- **Numerical checks.**
  - **Transport identity.** I checked \(s\,\partial_tx+x=g\), with \(x\) and \(g\) exactly as printed, by central differences: 81 points in \(s\), \(t\in\{0.05,0.3,0.7\}t'\), \(\gamma\in\{1,\frac12\}\). The maximum relative residual is \(2\cdot10^{-8}\), which is finite-difference error. Also \(\|x(t)\|/(1-t/t')^{1/\mu}=0.8660254\).
  - **Exact chord ratio,** computed from the bracket identity over \(h\in(0,\infty)\): the supremum is \(0.132\gamma\) for \(\gamma=1\) and \(0.131\gamma\) for \(\gamma\in\{0.5,0.1,0.01\}\).
  - **Profile ratios:** the supremum of the (P2) ratio is \(0.227\gamma\) (proved bound: \(0.776\gamma\)), and the (P1) ratio is \(0.131\gamma\).

### 2.3 Other operators (§5.3)

- **Corollary 5.6.**
  - \(M_\eta D_\eta=\eta D_\eta M_1\), and the chain-rule factor \(1/\eta\) cancels \(\eta\).
  - \(\hat{\mathcal G}(\hat x(t))=VD_\eta\mathcal G(x(t/\eta))\) because \(V^*V=I\). Moreover \(\mathrm{Lip}(\hat{\mathcal G})\le\gamma\), and the extinction time becomes \(\eta t'\). Correct.
- **Example 5.7 (the kinetic multiplier).**
  - Finite differences confirm \(\partial_1\nu=(1+\xi_2^2+\xi_3^2)/(1+|\xi|^2)^{3/2}\). The map \(\xi_1\mapsto\nu\) is an increasing bijection of \((0,\infty)\) onto \((0,1)\).
  - In the isometry the weight \(m\) cancels. A numerical triple integral for \(\varphi(s)=\cos3s+s^2\) gives \(0.30989205\) on both sides.
  - \(\nu V\varphi=V(s\varphi)\). The operator is injective (\(\{\xi_1=0\}\) is a null set), not boundedly invertible, and indefinite.
  - The caveats are appropriate: the further reductions in [NZ, §4] are not checked, and \(\hat{\mathcal G}\) is unrelated to the collision operator. The description matches NZ §4.
- **Remark 5.8.** Correct. It uses the cyclic-subspace form of the spectral theorem, valid in real Hilbert spaces as well. Mutual absolute continuity makes \(d\mu_0/ds>0\) almost everywhere, so \(f\mapsto f(d\mu_0/ds)^{-1/2}\) is unitary.

### 2.4 Compact variant (§5.4)

- **The profile \(\chi_4\).**
  - The derivatives of orders 1–3 vanish at \(\pm1\), and the fourth derivative is bounded (it equals \(3\pi^4/2\) at \(1^-\)).
  - The four squared norms \(\frac{35}{64}\), \(\frac{5\pi^2}{16}\), \(\frac{\pi^4}2\) and \(\frac{5\pi^6}4\) are exact.
  - \(|\chi_4'|=\pi\cos^2(\pi w/2)\sin\pi w\), confirmed by SymPy. Its minimum on \([\frac16,\frac12]\) is \(1.4656\ge\frac\pi4\). Its supremum is \(2.0405\), so \(\mu|\Psi'|=\delta|\chi_4'|<1\).
- **Constants,** computed from the exact norms:

  | Constant | Value | Claimed |
  |---|---|---|
  | \(B_0\) | 2.0362 | — |
  | \(B_1\) | 9.0477 | — |
  | \(B_2\) | 44.3967 | — |
  | \(C_0=B_1\) | 9.0477 | 9.048 |
  | \(C_1=\|\chi_4''\|\) | 6.9789 | 6.979 |
  | \(C_2=B_2\) | 44.3967 | 44.40 |

  - \(K_4=\pi^2/1728=(1/3)^3(\pi/4)^2/4\).
  - \(\delta=\gamma\sqrt{K_4}/(2C_0)=4.1765\cdot10^{-3}\gamma\). This is below \(\frac1{16}\) for every \(\gamma\le1\), so the minimum in (5.6) is the second entry.
  - \(\kappa_*=K_4\gamma/(8C_0C_1)=1.1307\cdot10^{-5}\gamma>10^{-5}\gamma\). The first term of the minimum is the smallest; the second is \(4.26\cdot10^{-4}\gamma\).
- **Lemma 5.9.**
  - The layer-cake proof that \(\rho\) is monotone is correct, including the intersection-length formula.
  - The two intervals are disjoint, and the reflection by evenness is correct.
  - The constant is right: \((w_2-w_1)m_*^2c^2\ge Kc^2\).
  - Numerically, \(\min_c\|\chi_4-\tau_c\chi_4\|^2/\min\{c^2,1\}=0.547\), far above \(K_4\).
- **Lemma 5.10.** Correct.
- **Theorem 5.11.**
  - SymPy confirms the formula for \(\tilde\Gamma''\), and the bounds \(B_0,B_1,B_2\) match it term by term.
  - The four bracket bounds hold, using \(\|\chi_4\|^2\ge K_4\), \(C_1\ge2\|\chi_4'\|\ge\|\chi_4'\|\) and \(C_0\ge2B_0\).
  - The three ratio bounds hold.
  - \(\|\mathcal SF_X\|^2\ge\frac12\|F_X\|^2\) and \(\|\mathcal SF_Y\|^2\le(\frac{\gamma^2}4+\frac{\gamma^2}4)\|F_X\|^2\). Together these give \(\|\mathcal SF_Y\|\le\gamma\|\mathcal SF_X\|\).
  - Nonvanishing for \(t<t'\) holds. So does \(\sup\|x\|\le\eps\), from the factor \(1+\kappa C_1/(\delta\sqrt{K_4})\le\frac54\) and the choice of \(b_0\).
  - Regularity holds: only finitely many coordinates are active on \([0,t_1]\), at most \(2\delta/\kappa+1\) at a time, and \(\|x'\|\) is bounded as stated.
- **Numerical check of the sampled chord ratio.** I took 400 random pairs of \(h\in[10^{-3},10^3]\) and grid offsets, at \(\kappa=\kappa_*(\gamma)\). The maximum ratio \(\|\mathcal SF_Y\|/\|\mathcal SF_X\|\) is \(1.08\cdot10^{-2}\) for \(\gamma=1\) and \(2.70\cdot10^{-3}\) for \(\gamma=0.25\), in both cases at most \(\gamma\). Also \(\|\mathcal SF_X\|^2/\|F_X\|^2=1.0000\), against the claim \(\ge\frac12\).

## 3. Section 6 (Theorem 1.3): line-by-line check

- **Proposition 6.1.** Verbatim from v1, which I verified before.
- **Proposition 6.2 (\(A\le0\)).**
  - I checked [NZ, Lemma 2.3] (label `2.1lem` in the source). It assumes only that \(A\) is bounded and self-adjoint, \(x\in L^2_{\rm loc}\) and \(Ax\in H^1_{\rm loc}\). So the paper's description "uses only these properties" is accurate.
  - The steps are correct: \(Q'\le-2(1-\gamma)\|e\|^2\); \(Q=0\) on \([t',\infty)\); \(Q\) is nonincreasing, so \(Q\ge0\) on \((0,t']\); \(A\le0\) gives \(Q\le0\); hence \(Q\equiv0\) and \(e=0\).
- **Remark 6.3.** Correct: with \(A=0\) and \(\mathcal G=I\), every \(x\in L^2_{\rm loc}\) is a weak solution.
- **Proposition 6.4 (linear \(\mathcal G\), \(\|L\|<1\)).**
  - **Complexification** preserves \(\|A\|\), \(\|L\|\), positivity and injectivity.
  - **The space \(V\).** \(V=A^{1/2}\mathbb H\) is a Hilbert space, densely and continuously embedded in \(\mathbb H\).
  - **The form \(k\).** It is bounded by \(1+\gamma\), with \(\mathrm{Re}\,k\ge(1-\gamma)\|\cdot\|_V^2\) and \(|\mathrm{Im}\,k|\le\gamma\|\cdot\|_V^2\). So \(k\) is sectorial with vertex 0 and semi-angle \(\arctan\frac\gamma{1-\gamma}<\frac\pi2\). It is closed because the form norm is equivalent to \(\|\cdot\|_V\).
  - **Kato VI.2.1** is the first representation theorem. Its proof shows \(\Theta(T)\subset\Theta(t)\), so the vertex and semi-angle carry over to \(K\). I confirmed this in the full text of the 1980 corrected printing of the 2nd edition.
  - **Kato IX.1.24** states that an m-sectorial operator with vertex 0 generates a holomorphic semigroup in the sector \(|\arg\zeta|<\frac\pi2-\theta\). Arendt–ter Elst (arXiv:0812.3944) cite it with this number from the 1980 printing, and a quoted statement of IX.1.24 matches. §IX.1.6 is "Holomorphic semigroups".
  - **Lions–Magenes lemma.** Dautray–Lions Vol. 5, Ch. XVIII ("Evolution Problems: Variational Methods"), §1.2 "The Space W(a,b;V,V′)", contains it: \(W(a,b)\subset C([a,b];\mathbb H)\), and \(\|y\|^2\) is absolutely continuous with derivative \(2\,\mathrm{Re}\langle y',y\rangle\).
  - **Weak formulation.** For \(z=A^{1/2}w\), \(\frac{d}{dt}\langle y,z\rangle=\langle(Ae)',w\rangle=-k(y,z)\). Hence \(y'=-\widehat Ky\) and \(y\in W(a,b)\).
  - **Comparison with the semigroup orbit.**
    - \(y_a\) is continuous with values in \(V\) on \([a_1,b]\), by \(\|u\|_V^2\le(1-\gamma)^{-1}\|Ku\|\,\|u\|\).
    - The energy inequality for \(d=y-y_a\) holds. Since \(d\) is fixed, independent of \(a_1\), letting \(a_1\downarrow a\) is legitimate.
  - **Conclusion.** The orbit vanishes on \([t'-a,\infty)\subset S\), so the identity theorem applies and \(y(a)=0\).
- **Lemma 6.5 (frequency function).**
  - \(\mathcal E'=-2\mathcal D\) and \(\mathcal D'=-\langle P'e,e\rangle-2\langle Ae',e'\rangle\).
  - Cauchy–Schwarz gives \(\mathcal D^2\le\langle Ae',e'\rangle\,\mathcal E\). With \(\mathcal D\ge(1-\gamma_1)\|e\|^2\), this gives \(\mathfrak q'\le\frac{\|P'\|}{1-\gamma_1}\mathfrak q\).
  - Gronwall applies because \(\mathfrak q\ge0\). The continuation argument with the supremum \(T\) is correct, and \(\mathcal E(t')>0\) follows by continuity on \([t_0,t']\).
- **Proposition 6.6.**
  - \(P(t)=\int_0^1D\mathcal G(x_2+\theta e)\,d\theta\) is self-adjoint with \(\|P\|\le\gamma\).
  - \(P\) is \(C^1\): the \(t\)-derivative of the integrand is jointly continuous, and \(\mathcal G\in C^2\).
  - \(\int\|P'\|<\infty\) on \([t_0,t']\subset(0,\infty)\), so Lemma 6.5 applies.
  - The paragraph before the proof (upgrading weak \(C^1\) solutions to classical ones) is correct.
- **Corollary 6.7.** Correct. NZ's main theorem (`mainthm`) assumes only that \(A\) is bounded and self-adjoint and gives \(C^\infty\) representatives; then apply Proposition 6.6 with \(\gamma\le\frac14\).
- **Remark 6.8.**
  - Parts (i)–(iii) follow from Proposition 6.4, Proposition 6.6 (using \(\mathcal G(0)=g(t')=0\)) and Lemma 6.5 with \(t_0=0\).
  - The Householder construction gives \(Px=g\) with \(\|P\|=\|g\|/\|x\|\) and \(P\) self-adjoint.
  - \(\|g(t)\|\le\Lambda\|x(t)\|\) follows from the chord condition with the end point, and \(\Lambda=\frac38\gamma_0\).
- **Consistency with §1.** The abstract, the statement of Theorem 1.3, the paragraph after it, the remark that "some positive spectrum" is needed (§1.4), and the formal equation \(w'=-K^{1/2}(I-M)K^{1/2}w\) all agree with the proofs. So do the novelty disclaimer and the description of [AN1, AN2, BT].

## 4. Section 7 (new parts)

- **Remark 7.1(e).** Correct. The metric projection onto a closed ball is 1-Lipschitz and fixes every \(x(t)\). So \(\mathcal G\circ r\) is still \(\gamma\)-Lipschitz, vanishes at 0, and satisfies \(\|\mathcal G\circ r\|\le\gamma\eps\).
- **New sentence in Remark 7.2.** Correct. Lemma 6.5 is a frequency-function (logarithmic convexity) proof, and Remark 6.8(iii) records that no regular self-adjoint family \(P(t)\) can produce the example.
- **New sentence in Remark 7.5.** Correct. If \(A\) is not indefinite, then either \(A\le0\), covered by Theorem 1.3(b) since (1.2) gives Lipschitz constant at most \(\frac14\), or \(A\ge0\), and then a self-adjoint \(D\mathcal G\) is covered by Corollary 6.7.
- **§7.3 (open problems).** The reduction to the linear question is correct, using NZ's main theorem (Theorem 1.3) and the argument of Proposition 6.6.
  - For constant \(P\) it is answered by Proposition 6.4, after extending \(e\) by 0 beyond \(b\); this extension is \(C^1\) because \((Ae)'(b)=0\).
  - For self-adjoint \(P\) it is answered by Lemma 6.5.
  - The statement that \(D\mathcal G\) is in general not self-adjoint for \(\mathcal G(x)=B(x,x)\) is correct.
  - "Intermediate regularity": the added sentence agrees with §1.4, which says the regularity of the nonlinearities in Theorem 1.2 is not studied.
  - "Prescribed operators": the description agrees with Corollary 5.6, Example 5.7, Remark 5.8, Theorem 1.2(c) and Remark 7.5. For self-adjoint \(A\), "contains \(M_\eta\) as a part" is the same as hypothesis (b) of Theorem 1.2.

## 5. Citations

- All 23 bibitems are cited, every citation resolves, and there are no undefined references.
- **[DL]:** Dautray–Lions, *Mathematical Analysis and Numerical Methods for Science and Technology, Vol. 5: Evolution Problems I*, 1992. Ch. XVIII §1 is the right locator for the Lions–Magenes lemma.
- **[Ka]:** Kato, *Perturbation Theory for Linear Operators*, 2nd ed. (1976), Grundlehren 132. The locators VI.2.1, IX.1.24 and §IX.1.6 are correct for the 2nd edition (and its 1980 and 1995 printings).
- No publishers are given for [DL] and [Ka], consistent with the no-company-names rule. [BL] names the AMS, a learned society, as in v1.
- The quotation and the theorem, remark and section numbers from NZ (Theorem 1.3, Remark 1.2, Lemma 2.3, §4, §5) match the source. Note that NZ Remark 1.2 states the improvement to any \(\gamma<1\) "with essentially no change in the arguments", with a footnote sketch; see O2.

## 6. Writing rules and compilation

I compiled a temporary copy with `cp -r` to `/tmp/audit2/build_v2`, cleaning the auxiliary files first, then `latexmk -pdf`.

- `latexmk` exits with code 0 and produces 20 pages.
- The log has 0 warnings, 0 overfull or underfull boxes, and no undefined references. The PDF text contains no "??".
- The pdftotext output is identical to that of the shipped `main.pdf`, so the diff is empty.
- PDF metadata: Title is "Backward uniqueness and non-uniqueness for a degenerate evolution equation", and Author is "Paata Ivanisvili". Creator and Producer are empty.
- The author line is `\author{Paata Ivanisvili}` only; running heads read "PAATA IVANISVILI".
- A scan of the TeX source, the PDF text and the raw PDF strings for company and AI-product names finds them only in the acknowledgment. The acknowledgment is the single line "This work was done with Grok Bot and Cursor agents.", unchanged and immediately before the references.
- The build claims in `REVISIONS.md` (20 pages, no warnings, 23 references, constants \(C_0\), \(C_1\), \(C_2\) and \(\kappa_*\)) are all confirmed.

## 7. Optional suggestions (none required)

- **O1. §1.2, after Theorem 1.2.** The sentence "Case (c) is a compact version of (a), in which the solution of (a) is sampled" is loose. Case (c) samples a bump of the same type, but with the profile \(\chi_4\) and a smaller \(\delta\). Suggested wording: "...in which a bump of the same type is sampled...".
- **O2. After Corollary 6.7.** "This is not proved in [NZ]" could read "This is only sketched in [NZ] (in a footnote to Remark 1.2)". That is more accurate and fairer to the source.
- **O3. Theorem 1.3, last sentence.** "the assumption \(x_1,x_2\in C^1\) in (d) holds" means "holds after modification on a null set". The proof of Corollary 6.7 says this correctly.
- **O4. Optional notes left over from the v1 re-review** (N1–N3), still applicable:
  - In §1.4, insert "continuous" before "nonlinearity" in "no nonlinearity for which it is a solution is of class \(C^{1,\alpha}\)".
  - Remark 7.6, "(or at \(0\))": a piece of a segment that ends at 0 crosses infinitely many spheres. The bound \(\|\mathcal F(z)\|\le3k_0\|z\|\) handles it.
  - Remark 7.5: "factor 6" can be sharpened to \(24/11\), using \(\eta=k\) at \(\phi=\frac\pi4\).
- **O5. Lemma 5.4(b).** The margin in \(7.17\) is small: the printed decimals give \(7.1688\). It is correct. A reader might appreciate a note that the true constants are much smaller. For example, the sharp (P2) ratio is about \(0.23\gamma\), and the chord ratio for Theorem 5.5 is about \(0.13\gamma\).
- **O6. Remark 5.8.** One could add "(the spectral theorem holds verbatim for real Hilbert spaces)", because §5 works over \(\mathbb R\).

---

## Re-review of revised version 2

### Final verdict: **PASS**

The revisions are wording, notation and clarity edits only. No statement, hypothesis, constant or proof step changed in substance, and no error was introduced.

**Baseline.** I compared the current `main.tex` (sha256 prefix `f860fd2b3591e9cd`) with the version 2 I audited (sha256 prefix `59a2d6000c04c0ce`). The audited version is identical to the committed file and to my saved copy. The line diff has 28 changed lines; a word-level diff shows 73 edits. Each edit is one listed under "Version 2 — revisions after audit" in `REVISIONS.md`, and nothing else changed.

### The changed passages

- **Case (c).** In §1.2 the description now says "a bump of the same type, with a smoother profile and a smaller width, is sampled ... (Theorem 5.11)"; §1.3 says the same. This is accurate: \(\chi_4\in C^3\) while \(\chi_2\) is only \(C^{1,1}\), and \(\delta\approx4.18\cdot10^{-3}\gamma<\gamma/16\). It resolves my O1.
- **[NZ, Remark 1.2].** Both statements now agree with the source and with each other.
  - §1.1 says the authors state that the improvement works "with essentially no change in the arguments" and sketch it in a footnote. These are the remark's words, and the footnote exists.
  - The text after Corollary 6.7 says only a sketch is given, so the corollary is stated under (1.2).
  - Corollary 6.7 itself is unchanged. This resolves my O2.
- **Other optional suggestions applied.**
  - Theorem 1.3 now says the \(C^1\) assumption holds "after modification on a null set" (my O3).
  - §1.4 now says "no **continuous** nonlinearity" (O4, first note).
  - Remark 5.8 now notes that the spectral theorem holds in real Hilbert spaces (O6).
  - After the proof of Theorem 5.5, a new sentence says the constants of Lemma 5.4 are not optimized and the best chord constant is about \(0.13\gamma\) (O5). This agrees with my computation: \(0.1324\gamma\) for \(\gamma=1\) and \(0.131\gamma\) for smaller \(\gamma\).
- **Theorem 1.2, case (c).** It now gives \(t'=e^{-1}\delta^{-2}\), with \(\delta\) from (5.6). This is exactly the value \(t'=\lambda_0/\mu\) used in Theorem 5.11.
- **Notation-only renames.**
  - The unused macro `\cW` was deleted. Its removal is safe because it is not used anywhere, and the build succeeds.
  - \(Q\to\mathcal E\) in Proposition 6.2.
  - \(V\to\mathcal V\) for the form domain in Proposition 6.4, so it no longer clashes with the isometry \(V\) of Corollary 5.6.
  - \(K\to K_\varphi\) in Lemma 5.9.
  - In §6.3, \(B(t)\) is gone. The frequency is written directly as \(\langle(I-P)A^{-1/2}y,A^{-1/2}y\rangle/\|y\|^2\), which equals \(\mathcal D/\mathcal E\).
  - Lemma 6.5 no longer introduces \(Q:=I-P\). I recomputed its rewritten identity: \(\mathcal D'=-\langle P'e,e\rangle+2\langle(I-P)e,e'\rangle=-\langle P'e,e\rangle-2\langle Ae',e'\rangle\), which is correct.
  - A grep finds no leftover \(Q\) in Proposition 6.2 or Lemma 6.5, no bare \(V\) in Proposition 6.4, no bare \(K\) in Lemma 5.9, and no `\cW`.
- **Clarifications of existing steps.** All three are correct.
  - **Proposition 6.4.** \(d=y-y_a\) lives on \([a,\infty)\) and does not depend on \(a_1\), and \(\|d(t)\|\le\|d(a_1)\|\) for \(a<a_1\le t\le b\). Letting \(a_1\downarrow a\) through \((a,t]\) gives \(d=0\) on \((a,b]\).
  - **Remark 7.6.** A segment not containing \(0\) stays at positive distance from \(0\). It therefore meets only finitely many spheres, and the bound \(21k_{N-1}\le21k_0\) on each annulus holds for any two points of that annulus. For a segment through \(0\), \(\|z-z'\|=\|z\|+\|z'\|\), and \(\|\mathcal F(z)\|\le3k_0\|z\|\) holds everywhere because \(\mathcal F\) is \(\mathcal F_0\) or a convex combination of \(\mathcal F_{N-1}\) and \(\mathcal F_N\). Together these give \(\mathrm{Lip}(\mathcal F)\le21k_0\). This settles my v1 note N2.
  - **§7.3.** The note "(extend \(e\) by \(0\) beyond \(b\) and shift time)" is legitimate, because \(Ae\) stays in \(H^1\) since \(Ae(b)=0\).
- **Not applied:** my optional sharpening of "factor 6" to \(24/11\) in Remark 7.5. The author's reason, that the sharper bound would need its own proof, is acceptable, and "factor 6" remains correct as stated.

### Compilation and writing rules

I compiled a temporary copy with `cp -r` to `/tmp/audit2/build_v2r`, cleaning the auxiliary files first, then `latexmk -pdf`.

- `latexmk` exits with code 0 and produces 21 pages.
- The log has 0 warnings, 0 overfull or underfull boxes, and no undefined references. The PDF text contains no "??".
- The new cross-references render correctly: Theorem 5.11, (5.6), Lemmas 5.3 and 5.4, Corollary 6.7 and (1.2).
- The pdftotext output is identical to that of the shipped `main.pdf`.
- PDF metadata: Title and Author ("Paata Ivanisvili") only; Creator and Producer are empty. The author line is unchanged.
- Company names occur only in the acknowledgment line "This work was done with Grok Bot and Cursor agents.", which is unchanged and directly precedes the 23 references.
