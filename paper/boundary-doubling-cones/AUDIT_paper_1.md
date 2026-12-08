# Paper audit 1 — paper/boundary-doubling-cones

- Paper: "The boundary doubling index at conical points of Lipschitz domains" (`main.tex` / `main.pdf`, 13 pp., commit 29dad358).
- md5 checked at the start: `main.tex` 306c8c68d86b2753c0f0ac86295a2d9d, `main.pdf` 876896eea68214efafd912d762515f38 (both match `STATUS.md`); re-checked at the end of the audit: unchanged.
- Independent of paper audit 2 (not read).
- Status: COMPLETE

## Verdict: PASS WITH FIXES

All four main results (Theorem A, Corollary B, Theorem C, Proposition D) and all auxiliary statements (Lemmas 2.1–2.6, Proposition 3.1, Corollary 3.2, Lemmas 4.1–4.2, Proposition 4.3, Corollary 4.5, Lemma 4.6, Corollaries 4.7–4.8, Proposition 5.1, Remark 5.3, Lemma 6.1, Proposition 6.2, Theorem 6.3, Lemma 8.1, Proposition 8.2) are correct. I re-derived every constant (\(\kappa(a)\le1+3.99a\), \(1+31.92\tau\), \(47>32/\log2\), \(63>47\cdot\frac43\), the \(\frac43\omega(25t)\) of Lemma 4.6, \(Cc_1<1/64\) in Lemma 8.1). The upstream fixes are all applied. The question is quoted verbatim, at the right place in LMNN. The credits, citation numbers and DOIs are correct. The paper builds cleanly and reproducibly, and the script in `code/` reproduces its committed output.

There are three required fixes; none affects a main result:

1. Remark 4.9 is a sketch, as `STATUS.md` says, but it is not labelled as one.
2. In the proof of Theorem C, the reason given for absolute continuity on vertical segments crossing \(\mathbb R\) is insufficient. The statement is true and is easily repaired by Fubini's theorem.
3. In §9, the heuristic that explains why Problem 2 should be hard is false. A Lipschitz graph cone \(\{y_d>g(y')\}\) is star-shaped with respect to every point \(\varepsilon e_d\), and for \(\Theta(T)\) a quantitative version holds with loss \(O(\beta)\). In my check, the proof of Proposition 4.3 then carries over, so Problem 2 very likely has a positive answer by the paper's own method. The framing "isolates what our methods lack" is therefore misleading.

## Required fixes

### R1. Remark 4.9 must be labelled as a sketch (main.tex l.358)

The step "the tangent planes at \(x_0\) and \(x_1\) lie in the double cone of aperture \(\arctan\tau'\) around \(e^\perp\)" is asserted without proof. `STATUS.md`, flagged item 3, calls the remark a sketch, but the text reads as a complete proof ("Indeed, …"). The remark is used only in credit statements (l.134, l.336), never in a proof, so labelling it is enough.

Old:
```latex
The hypothesis of Corollary~\ref{cor:dini} implies that $\partial\Omega$ is $C^{1,\mathrm{Dini}}$ near $x$. Indeed, with $\tau^*$ as in Corollary~\ref{cor:dini}, the hypothesis gives
```
New:
```latex
The hypothesis of Corollary~\ref{cor:dini} implies that $\partial\Omega$ is $C^{1,\mathrm{Dini}}$ near $x$. We only sketch the argument; no proof in this paper uses this remark. With $\tau^*$ as in Corollary~\ref{cor:dini}, the hypothesis gives
```
(Optional suggestion O1 below supplies the missing step, which would make the remark a proof.)

### R2. Proof of Theorem C, "Quasiconformality" (main.tex l.462)

The paper says \(\tilde F\) is absolutely continuous "on every vertical segment (it is absolutely continuous on each side of \(\mathbb R\) and continuous across)". This reasoning is insufficient. A continuous function that is absolutely continuous on every compact subinterval of \((0,b]\) need not be absolutely continuous on \([0,b]\) (consider \(y\sin(1/y)\)). Absolute continuity up to \(\mathbb R\) needs \(\int_0^b|\partial_y\tilde F(x+iy)|\,dy<\infty\), which "continuous across" does not give. The conclusion is true. The ACL characterization only needs almost every vertical line, and the area bound the paper already proves gives exactly that.

Old:
```latex
\emph{Quasiconformality.} The function $\tilde F$ is absolutely continuous on almost every horizontal line (these lie in one half-plane) and on every vertical segment (it is absolutely continuous on each side of $\R$ and continuous across). For a square $Q$, $\int_{Q\setminus\R}|D\tilde F|^2\le K_L\int_{Q\setminus\R}J_{\tilde F}=K_L|\tilde F(Q\setminus\R)|<\infty$, by conformality on $\Hp$ and since $\mathcal R$ preserves area. Hence $\tilde F\in W^{1,2}_{\rm loc}(\C)$
```
New:
```latex
\emph{Quasiconformality.} For a square $Q$, $\int_{Q\setminus\R}|D\tilde F|^2\le K_L\int_{Q\setminus\R}J_{\tilde F}=K_L|\tilde F(Q\setminus\R)|<\infty$, by conformality on $\Hp$ and since $\mathcal R$ preserves area. The function $\tilde F$ is locally Lipschitz off $\R$, hence absolutely continuous on compact segments of every horizontal line other than $\R$. By the bound above and Fubini's theorem, $\int|\partial_y\tilde F|\,dy<\infty$ along almost every vertical segment in $Q$; on such a segment $\tilde F$ is absolutely continuous on each closed half, since it is continuous up to $\R$, and hence on the whole segment. Hence $\tilde F\in W^{1,2}_{\rm loc}(\C)$
```
(The sentence continues unchanged: "is $K_L$-quasiconformal, and therefore …".)

### R3. Section 9: the heuristic for Problem 2 is false, and the framing is misleading (main.tex l.514 and l.520)

The paper claims (l.520) that "the proof of Proposition 4.3 uses star-shapedness with respect to a point slightly inside the domain, which fails near the vertex of a nonconvex cone". This is false.

- **Exact cones.** \(T=\{y_d>g(y')\}\) with \(g\) positively homogeneous satisfies \(tT=T\) and \(T+se_d\subset T\) for \(s>0\). Hence \((1-t)\varepsilon e_d+ty\in T\) for \(y\in T\) and \(t\in(0,1]\), so \(T\), and \(T\cap B(\varepsilon e_d,\sigma)\), is star-shaped with respect to \(\varepsilon e_d\) for every \(\varepsilon>0\). Nonconvexity plays no role; it is only Lemma 4.1, the small-slope criterion, that fails at the vertex.
- **Perturbed cones.** For \(\Theta(T)=\{y_d>F(y')\}\) and \(x_1=a\rho e_d\), the set \(\{y\in B(x_1,\sigma):y_d>F(y')\}\) is star-shaped with respect to \(x_1\) as soon as \(F(w')-w'\cdot\nabla F(w')<a\rho\) for almost every \(|w'|<\sigma\). Indeed, \(\chi(t)=(F(ty')-a\rho)/t\) is then nondecreasing on \((0,1]\), which gives \(F(ty')\le tF(y')+(1-t)a\rho\).
- **The bound for \(\Theta(T)\).** Write \(\Theta=\mathrm{id}+\phi\) with \(\operatorname{Lip}\phi\le\beta\), \(\phi(0)=0\) and \(\beta_1=\beta\sqrt{1+L^2}\le1/2\). Then \(\partial\Theta(T)\) is parametrized by \(A(y')=y'+a(y')\) and \(B(y')=g(y')+b(y')\), with \(\operatorname{Lip} a,\operatorname{Lip} b\le\beta_1\) and \(a(0)=b(0)=0\). Euler's identity \(y'\cdot\nabla g=g\) holds almost everywhere. From it, \(F-Y'\cdot\nabla F=b-y'\cdot\nabla b-e\cdot\nabla B\) with \(|e|\le4\beta_1|y'|\). Hence \(|F(Y')-Y'\cdot\nabla F(Y')|\le C_L\beta|Y'|\) almost everywhere, with \(C_L=2\sqrt{1+L^2}(4L+6)\).
- **The rest of the proof.** Smoothing (mollify \(F\) at scale \(\varepsilon_n\) and add \(\operatorname{Lip}(F)\varepsilon_n\)) preserves the criterion up to \(O(\varepsilon_n)\), because \(F-y'\cdot\nabla F\) is linear in \(F\). \(U_n\) is star-shaped about \(8\rho e_d\), and Lemma 4.2 and the three ball inclusions go through verbatim with \(a=4C_L\beta+o(1)\). This would give \(N_u(0,\rho)\le(1+16C_L\beta)N_u(0,2\rho)\) for \(\beta<1/(33C_L)\): a positive answer to Problem 2 with \(C,\beta_0\) depending only on \(L\).
- **Numerical evidence.** `code_audit1/audit1_checks.py` tests two nonconvex cones in \(\mathbb R^3\) under a multiscale perturbation. The smallest admissible height \(a\) scales linearly in \(\beta\), and \(\sup|F-w'\cdot\nabla F|/(\beta|w'|)\le1.0\) in every case.

Since this extension is not written in the paper, the minimal fix removes the false heuristic and the misleading framing, and records the facts above as an expectation.

(a) l.514. Old:
```latex
The following statement, whose two extreme cases are known, isolates what our methods lack.
```
New:
```latex
The following statement has two special cases treated above.
```
(b) l.520, the last two sentences. Old:
```latex
Heuristically, neither proof extends: the proof of Proposition~\ref{prop:onescale} uses star-shapedness with respect to a point slightly inside the domain, which fails near the vertex of a nonconvex cone, and the proof of Proposition~\ref{prop:vertex} uses exact separation of variables. This is a heuristic, not a proof that the problem is hard.
```
New:
```latex
The proof of Proposition~\ref{prop:onescale} may extend. If $\Theta(T)=\{y_d>F(y')\}$, then $\{y\in B(a\rho e_d,\sigma):y_d>F(y')\}$ is star-shaped with respect to $a\rho e_d$ as soon as $F(y')-y'\cdot\nabla F(y')<a\rho$ for almost every $y'$ with $|y'|<\sigma$; and since $y'\cdot\nabla g(y')=g(y')$ almost everywhere, $|F(y')-y'\cdot\nabla F(y')|\le C_L\beta|y'|$ almost everywhere when $\beta\sqrt{1+L^2}\le1/2$, where $L$ bounds the Lipschitz constants of the cones in $\mathcal T$ and $C_L$ depends only on $L$. We have not written out the details.
```

## Optional suggestions

- **O1 (Remark 4.9).** To turn the sketch into a proof, insert after "around \(e^\perp\)": "(at a point of differentiability of \(f\), the blow-ups \((\partial\Omega-x_i)/s\) converge locally, as \(s\to0\), to the tangent plane; they are graphs over \(e^\perp\) of \(\tau'\)-Lipschitz functions, so by the Arzelà–Ascoli theorem so is the limit)". I checked the rest of the remark: \(\tau^*\to0\); \(|\nu-e|\le\tau'\) from \(2-2/\sqrt{1+s^2}\le s^2\); \(\nu\mapsto-\nu'/\nu_d\) is \(2(1+L^2)\)-Lipschitz on the convex hull of the cap \(\nu_d\ge\mu\); and \(t=|y'-z'|/(16\mu)\) gives \(|x_0-x_1|\le16t<17t\). If O1 is adopted, R1's label can be dropped.
- **O2 (Problem 2).** Either write out the extension described in R3, turning Problem 2 into a proposition that would bound \(N_h(p,\cdot)\) at points that are "Dini-conical" in the sense of the paragraph after Problem 2, or delete Problem 2. In either case, l.144 "states a missing lemma" would better read "states open problems". Problem 3 (log-spiral vertices) is not affected: there \(g-y'\cdot\nabla g=\beta|y'|\psi'\), so the loss per scale does not tend to 0.
- **O3 (Corollary B, l.408).** For \(d=2\), \(S^0=\{\pm1\}\) and the hypothesis at \(|\theta-\theta'|=2\) requires \(\omega_0(2)\ge|\nabla g(1)-\nabla g(-1)|=2|a|\). Suggest "with \(\omega_0=0\) on \([0,2)\) and \(\omega_0(2)=2|a|\)". Only values on \([0,2)\) enter the proof, since \(4|y'-p'|/\mu<2\).
- **O4 (Lemma 2.6, l.215).** The bound \(|g|\le(e^{5A}/|B(0,8)|)^{1/2}\) on \(T\cap B(0,24)\) uses the subharmonicity statement of Lemma 2.4, via the mean value over \(B(z,8)\subset B(0,32)\). It does not follow from the displayed consequence with \(s=8\), which would need \(B(z,16)\subset B(0,32)\). Suggest "by the subharmonicity in Lemma 2.4". The constant plays no role.
- **O5 ([Po]).** Add the series volume: Grundlehren der mathematischen Wissenschaften 299. This is confirmed by several citing sources; the DOI record gives no volume.
- **O6 ([GT, (2.34)]).** Theorem 2.14 (solvability for continuous data when all boundary points are regular) is confirmed by independent sources. I could not verify the equation number (2.34) for the exterior-sphere barrier myself; `STATUS.md` reports a scan check. Consider re-checking it, or citing "[GT, Theorem 2.14 and §2.8]".
- **O7 ("Constraints on a counterexample", l.536).** Say explicitly that [CZ, Lemma 2.3] is applied to the convex, hence Lipschitz, domain \(\Omega\cap B(p,\rho)\).

## 1. Mathematics, line by line

**§1.2 Setting.**
- (H), \(S(h)\), (Q) and the flatness \(\tau_D\) follow [LMNN, Definition 1, Remarks 1–2]. \(\tau_D(p,\cdot)\) is nondecreasing and invariant under similarities.
- The spine \(V_T\) and Definition 1.1 are well posed (\(c_1\le1/32\), \(\bar\omega<1/64\), \(I_T<\infty\)). The reduction of (1.2) to \(p\in Z_T\), \(\rho\le c_1\), uses invariance under dilations and \(V_T\)-translations, and is correct.

**§2.**
- Lemma 2.1 (positivity, continuity, \(N\ge0\)) is correct.
- Lemma 2.2 (compactness of \(K\), finite subcover, \(r_*\)) is correct.
- Lemma 2.3: the inclusions \(B(y_2,r/2)\subset B(y_1,r)\) and \(B(y_1,2r)\subset B(y_2,4r)\) hold for \(r\ge2s\).
- Lemma 2.4 is cf. [LMNN, (2)].
- Lemma 2.5 (a)–(d) is correct. In particular \(V_T\ne\mathbb R^d\), \(V_T\subset\partial T\), \(\hat q\in Z_T\), and \(|p'|\ge\mu\) for \(p\in\partial T\cap S^{d-1}\).
- Lemma 2.6 is correct: uniform bound, interior compactness, dominated convergence, positivity on the connected set \(T\cap B(0,24)\). It uses no dilation invariance, as §8 needs. See O4.

**§3.**
- Proposition 3.1: Step 1 (the truncation \(v_\varepsilon\) gives \(\chi h\in H^1_0\)), Step 2 (\(\lambda_1>0\) from \(S^{d-1}\setminus\overline\Sigma\ne\varnothing\)), Step 3 (the ODE \((s^{d-1}a_k')'=\lambda_ks^{d-3}a_k\), \(\alpha_k>0\), \(B_k=0\) by boundedness; valid also for \(d=2\)) and Step 4 (log-sum-exp convexity) are correct. The upstream wording fix about the components \((0,R)\Sigma_i\) is applied.
- Corollary 3.2 is correct.

**§4.**
- Lemma 4.1: the convexity defect \(2\tau\theta(1-\theta)|x_1'-x_2'|\) is correct.
- Lemma 4.2 is [LMNN, Lemma 3] with (7), verbatim up to notation.
- Proposition 4.3, checked line by line:
  - \(a>a(\tau')\iff a>2\tau'(4-a)\); the interval for \(\sigma\) is nonempty; \(\overline{B(x_1,\sigma)}\subset B(0,5\rho)\).
  - \(f\le f_n\le f+2\tau'\varepsilon_n\); \(8\rho-f_n(0)>48\tau'\rho\) since \(50\tau'<8\).
  - \(U_n\) satisfies the exterior sphere condition at every boundary point, including the corners.
  - \(|u-u_n|\le\delta_n\); the error term is \(2M_0\delta_n|B|+M_0^2\cdot2\tau'\varepsilon_n|B^{d-1}(0,16\rho)|\).
  - \(x_{1,d}-f_n(0)>2\tau'\sigma\) for large \(n\); \(B(x_1,\sigma)\subset B(z_n,8\rho)\subset B(0,16\rho)\).
  - \(r_1<r_2<r_3<\sigma\); the three ball inclusions hold.
  - Constants: \(\log\frac{2+a}{1-a}\le\log2+\frac{95}{58}a\) and \(\log\frac{4-a}{2+a}\ge\log2-\frac{97}{128}a\ge0.601291\) on \([0,4/33]\); \((\frac{95}{58}+\frac{97}{128})/0.6012=3.98494<3.99\); \(a(1/64)=4/33\).
- Remark 4.4: my own numerics give \(\sup_\tau(\kappa(a(\tau))-1)/\tau=29.4441\) (as \(\tau\to1/64\)), the limit \(25.9685=18/\log2\), and \(51.9370=36/\log2\) for LMNN's centre.
- Corollary 4.5: \(\tau_j\log2\le\int_{2^jr}^{2^{j+1}r}\tau\,dt/t\), and \(32/\log2=46.166\).
- Lemma 4.6 (flagged item 2), checked in full:
  - \(\partial_\zeta\tilde F\ge1-\omega_1\ge3/4\) and \(|\nabla_\xi\tilde F|\le\omega_1\).
  - \(x_0+QZ\subset B(x_0,25t)\) since \(17\sqrt2<25\); \(|\tilde F(\xi,0)|\le\omega_1|\xi|<\frac34\varrho\).
  - \(G\) is unique, \(C^1\), with \(|\nabla G|\le\frac43\omega_1\le\frac13<1\); \(B(0,\varrho)\subset Z\).
  - Under (H): \(R/4+25\cdot3R/100=R\).
- Corollaries 4.7 and 4.8 are correct, including the measurability fix (\(\bar\tau\) measurable, \(\tau_\Omega(x_0,\cdot)\) monotone) and the three integrals in Corollary 4.8. The paragraph after Corollary 4.7 is correct (\(47\cdot\frac43=62.67<63\)).
- Remark 4.9 (flagged item 3) is mathematically correct but a sketch: see R1 and O1. It is used only at l.134 and l.336.

**§5.**
- Proposition 5.1:
  - (5.2) holds via Corollary 3.2 (\(\rho=31\)) and Lemma 2.3 (\(s=1\), \(r=4\)), using \(N_h(0,t)\le M\) for \(t\le8\) by Proposition 3.1.
  - Case B: \(v+\lambda(\overline T\cap B(0,32))\subset\overline T\cap B(0,9)\) and \(g\in\mathcal G_{3M}(T)\). Case B1 gives \(9M\). In Case B2a, \(B(z,2r')\subset B(0,20)\). In Case B2b, \(B(q,17\rho_0)\subset B(0,2)\), \(\tau_D(q,\rho_0)<1/64\), and \(2^kr\in(c_1s/4,c_1s/2]\) falls under B2a.
  - \(\Phi_T(M)=\max\{9M,e^{47I_T}\Psi_T(3M)\}\) is nondecreasing.
- Theorem A:
  - Case (i): \(B(p,R/2)\subset B\).
  - Case (ii): \(B(x_0,17\rho_0)\subset B\), \(\tau_\Omega(x_0,t)\le\bar\omega(2t/s_p)\), and \(A_p<\infty\) by Lemma 2.1.
  - \(\delta_p\) and \(r_p\) are now defined by cases, which is the upstream fix.
- Remark 5.3 (\(\delta_p=\rho_p/4\), \(r_p=\rho_p/16\)) is correct.
- Corollary B: (a) is correct (\(4/\mu\)-Lipschitz normalization, \(100c_1/\mu\le2\), so \(\int\bar\omega\,du/u=\frac43\int_0^{100c_1/\mu}\omega_0\,du/u\)). (b) is correct (\(\tau_{T_0\times\mathbb R^m}\le\tau_{T_0}\)). The circular-cone examples are correct; see O3 for \(d=2\).

**§6.**
- Lemma 6.1:
  - Chambers \(Q_j\cap B(0,\rho)\) lie in \(D\) or in \(\mathbb R^d\setminus\overline D\).
  - The closure and interior argument gives \(C\cap B(0,\rho)=E\), and \(\partial C\subset\bigcup\mathcal A'\).
  - \(\hat g(y')=g_0(\varepsilon y')/\varepsilon\) is well defined, homogeneous and \(L\)-Lipschitz, so \(C\) is a Lipschitz graph cone.
- The local cones \((T_\zeta,\mathcal A_\zeta)\): \(|\mathcal A_\zeta|<|\mathcal A|\) and \(\rho(\zeta)>0\).
- Proposition 6.2, by strong induction on \(|\mathcal A|\):
  - Step 1 gives \(3M\) at \(v\in V_\mathcal A\cap\overline{B(0,1/32)}\), via Corollary 3.2 with \(\rho=31/32\) and Lemma 2.3 with \(s=1/32\), \(r=1/8\).
  - Step 2a gives \(9M\). In Step 2b, \(\tilde h\in\mathcal G_{3M}(T)\) with \(16\delta<1/8\), and \(\hat z\in Z_\mathcal A\). With \(\mathcal K\) and \(s_0\), the rescaled \(h_l\) satisfies \(N_{h_l}(0,1/4)\le\Psi(3M)\), \(w\in\partial T_l\cap B(0,1/128)\) and \(r/(\delta\rho_l)<1/128\).
  - Monotonicity of \(\Phi_{T_l}\) and of \(\Psi\) is used and holds.
  - If \(|\mathcal A|=1\), Step 2 does not occur.
- Theorem 6.3: \(\rho(p)>0\), Lemma 6.1 applies with \(D=\Omega\), and \(\delta_p=r_p=\rho(p)/128\).

**§7, Theorem C.**
- The conformal map extends to the closures [Po, Theorem 2.6]. \(\mathcal R\) has \(|\det D\mathcal R|=1\) and \(\|D\mathcal R\|^2=(|f'|+\sqrt{1+f'^2})^2\le K_L\) (singular values of \(\begin{pmatrix}1&0\\2s&-1\end{pmatrix}\)). \(J_{\tilde F}>0\) on both half-planes, and \(|D\tilde F|^2\le K_LJ_{\tilde F}\) almost everywhere.
- The quasiconformality step has the gap of R2. The quasisymmetry citation is right.
- \(\eta_1(t)=1/\eta^{-1}(1/t)\) is correct; I re-derived the contradiction argument.
- Reflection: \(W\) is open, and \(\tilde u\not\equiv0\) near \(E\) even if \(\Omega\cap B\) is disconnected, by analyticity of \(h\) in the connected \(\Omega\). (7.1) holds via [LMNN, (4)] and Lemma 2.4.
- Transfer: \(D(t_0,a(\rho))\subset g(B(y,\rho))\subset D(t_0,b(\rho))\), \(b\) is nondecreasing, and \(b(2r)\le\eta_1(4)a(r/2)\le2^{j-1}a(r/2)\). \(2^jb(2r)<S\) keeps every disc in \(W\). The factor \(\log16=\log(|B(0,2r)|/|B(0,r/2)|)\) is right in \(d=2\), and oddness gives the lower bound for \(M_h(y,r/2)\). The writer's additions here (flagged item 4) are all correct.

**§8, Proposition D (flagged item 1), checked in full.**
- Lemma 8.1:
  - (a) \(\partial_rg=\psi-\beta\psi'\), \(r^{-1}\partial_\theta g=\psi'\), and \(\Lambda_s(T)=T\).
  - (b) The spiral orbit stays in \(T\cap B(0,\rho)\) and ends in \(B(0,s_0\rho)\). The vertical segment needs \(c'>L|y_1'|\), and the horizontal one needs \(s_0\rho+c'<\rho\). The target segment is nonempty since \(s_0<1/(L+3)\).
  - (c) With \(|p|=1\) and \(|p'|\ge\mu\), the disc \(B^2(p',25\rho)\) lies in \(\{\mu/2\le|y'|\le2\}\), and \(\omega(25\rho)=25C_2\rho<75/6400<1/4\). Lemma 4.6 gives \(\frac{100}3C_2\rho\), and \(Cc_1<1/64\).
- Proposition 8.2 never uses invariance under dilations; the hypothesis is on all \(t\le8\).
  - \(2s\le r\) gives \(3M\) by Lemma 2.3.
  - For \(r<2s\), \(G=h\circ\Lambda_{s/4}\in\mathcal G_M(T)\) and \(\hat q\in\partial T\cap\partial B(0,4)\).
  - For \(c_1s/4\le r<2s\), compactness applies with \(B(z,2r')\subset B(0,20)\) and Lemma 8.1(b).
  - For \(r<c_1s/4\), \(\tau_D(q,t)\le Ct/s\) and \(\tau_D(q,\rho_0)\le Cc_1/2<1/64\), giving \(e^{47I}\Psi(M)\).
- Proof of Proposition D:
  - At the vertex, \(\Lambda_{R/64}\) maps \(\overline T\cap B(0,32)\) onto \(\overline\Omega\cap B(0,R/2)\), and \(N_G(0,t)=N_h(0,\lambda t)\le M_0\) for \(t\le8\), with \(M_0\) finite by Lemma 2.1 and the limsup hypothesis.
  - Off the vertex, \(\tau_\Omega(x_0,t)\le2Ct/s_p\) and the factor is \(e^{47I/2}\le e^{47I}\).
  - The upstream rescaling fix is applied.

**§9.**
- Problem 1 matches (Q).
- Problem 2: see R3.
- Problem 3 and the gyroscopic paragraph are labelled "formal".
- Problem 4 is consistent with §1.5.
- "Constraints on a counterexample" is correct: \(H_h(x_0,2^{-k}r_0)\ge e^{-kS(h)}H_h(x_0,r_0)\); Lemma 2.2 gives the contrapositive; the convex case holds since \(B(x_0,3\rho/4)\subset B(p,\rho)\). See O7.

## 2. Upstream fixes, completeness and scope

- **Upstream fixes from `targets/…/AUDIT.md`.** All are applied:
  - The vertex-theorem wording (components \((0,R)\Sigma_i\)): Proposition 3.1, Step 1.
  - Measurability of \(\bar\tau\): Corollaries 4.7 and 4.8, and the proof of Corollary 4.7.
  - \(\delta_p>0\) at spine points: the proof of Theorem A, cases (i) and (ii).
  - Vertex rescaling by \(\Lambda_\lambda\) with \(M_0=\sup_{t\le R/8}N_h(0,t)\): the proof of Proposition D.
  - "Lemma G" proved in full: Lemma 4.6.
- **Writer's additions** (`STATUS.md` item 4), each checked: Remark 5.3; the convex constraint (O7); Problem 4 and the remark on uniformity in \(p\); the numerics of Remark 4.4; the Theorem C transfer; the \(3M\) form of (5.2); Lemma 2.6 for general open \(T\); Corollary B(a)/(b) in general form; the hypothesis \(S^{d-1}\setminus\overline\Sigma\ne\varnothing\) in Proposition 3.1; Lemma 2.5. All are correct.
- **Scope.** Nothing is claimed beyond what is proved, except:
  - Remark 4.9 is presented as a proof (R1).
  - The §9 heuristic understates what the methods give (R3).
  - §1.5 correctly says that (Q) is not answered for general Lipschitz domains with \(d\ge3\), nor for \(C^1\) domains, nor for small \(L\), and that all bounds are qualitative.
  - The abstract and §1.1 say the same. "Problem 4 … not even for \(d=2\)" is consistent with Theorem C being qualitative.

## 3. The question: quotation, location and scope

- The quotation (l.62–66) is verbatim from LMNN, arXiv:2104.09012v1, §3.2 "The doubling index on the boundary", p. 6. It is the paragraph immediately after the statement of Lemma 4 (inequality (8)) and before its proof; I checked it against the arXiv source and the PDF text.
  - "\cite{KN}" renders LMNN's "[10]", which is Kukavica–Nyström.
  - "(8)" renders `\eqref{eq:monLip}`.
  - The footnote after "see [10]" ("We refer the reader also to the preceding works [AEK] and [AE] for related results.") is described accurately at l.67.
  - The question is the fourth sentence, "We do not know if this is still true for Lipschitz domains.", as l.68 says.
- The paraphrase of [LMNN, Lemma 4] (l.58–60) is correct, with all quantifiers and the ranges \(x_0\in\overline\Omega\cap\frac14B\), \(r<R/16\).
- The formalization (Q), with the reading at l.87 ("any Lipschitz constant", centres and radii of Lemma 4, bound depending on \(h\)), is reasonable and explicitly labelled as a reading.
- LMNN citations, all checked in arXiv v1 (the bibliography says the numbers refer to v1):
  - Definition 1 (p. 3, \(Lip(L)\)); Remark 1 (coordinates); Remark 2 (monotonicity and similarity invariance of flatness).
  - (2) (subharmonic extension, p. 4); §3.1 with (3) (the definitions of \(H_h\) and \(N_h\), p. 5); (4) (interior monotonicity).
  - Lemma 3 with (7) (Kukavica–Nyström, p. 5); Lemma 4 with (8) (p. 6); §2.1 (boundary uniqueness).
  - The paper uses the printed numbering, not the target files' "Lemma 2", "(6)" and "Lemma 3" (`STATUS.md` item 6).
- Scope: (Q) is open for general Lipschitz domains in \(d\ge3\), even for \(C^1\) domains. This is consistent with everything I found.
  - The \(C^{1,\mathrm{Dini}}\) case is [AE, KN].
  - [KL] (journal version, Remark 1.7) obtains strong unique continuation only at almost every point of a \(C^1\) boundary.
  - No counterexample is known.
  - A recent expository survey on interior and boundary unique continuation (Kenig–Zhao, 2026) does not claim a solution.

## 4. Credits and novelty

- [CZ], arXiv v1 source checked:
  - Lemma 2.3 is monotonicity for star-shaped Lipschitz domains (log base 2; monotonicity is unaffected).
  - Lemma 4.1 is the quantitative bound for polytopes with any Lipschitz constant, so "Theorem 6.3 known in substance from [CZ, Lemma 4.1]" is fair.
  - The remark in §1 on piecewise smooth and convex domains is as stated.
- [LMNN, Lemma 4] is credited for Proposition 4.3; [KN] in the form [LMNN, Lemma 3] is credited for the log-convexity.
- [AE, KN] are credited for the \(C^{1,\mathrm{Dini}}\) case. "Only the factor \(e^{47I}\) is new" and "only the explicit constants are new" are accurate.
- [KL], arXiv v1 (I also checked the journal version; same numbers): Lemma 2.2 with Appendix B (monotonicity at the vertex of Lipschitz graph cones), Theorem 1.3 (expansion at conical points) and §1 (convex domains, [AEK]) are correct. Proposition 3.1 is correctly called classical.
- [FF]'s abstract matches the description (monotonicity methods at conical boundary points).
- [AEK]'s abstract and [KL, §1] support "monotone frequency on convex domains".
- [ZZ]'s abstract matches the description (the LMNN bound for quasiconvex Lipschitz domains, a class containing \(C^1\) and convex domains).
- Theorem C:
  - [KZ, §3] maps planar \(C^{1,\mathrm{Dini}}\) domains to the half-plane and reflects, with Theorem 1.6 as cited; checked in the v1 source.
  - [Vi] (arXiv v4 = Bull. LMS 58 (2026), e70356) develops the conformal method for planar boundary unique continuation.
  - "Folklore-level, not found in this form" is consistent with my search. Neither [Vi] nor [KZ] states the uniform boundary doubling bound for arbitrary planar Lipschitz graphs.
  - arXiv:2610.15465 (planar Lipschitz domains, sublinear Robin condition, finite vanishing order via conformal maps) concerns a different boundary condition and does not overlap.
- Own literature search, for: boundary doubling index at conical points; Dini-flat cones or cones with Dini lateral boundary; boundary frequency in complements of convex cones; planar Lipschitz boundary doubling; log-spiral cones. I found no statement of Theorem A, of Corollary B for nonconvex non-polyhedral cones, or of Proposition D. The novelty claims ("as far as we can tell", "elementary combinations of known tools") are appropriately hedged.

## 5. Bibliography

I checked all 13 entries against their DOI records (title, authors, journal, volume, issue, pages, year) and the arXiv identifiers against the arXiv API. All match.

- [AE] CPAM 50(10) 935–969, 1997.
- [AEK] Rev. Mat. Iberoam. 11(3) 513–525, 1995.
- [AIM] Princeton Math. Ser. 48. The DOI record date is 2008-12-31; the paper's print year is 2009.
- [FF] PRSE A 143(5) 957–1019, 2013; arXiv:1107.4518v1.
- [GT] Classics in Mathematics, 2001.
- [KL] RMI 41(3) 837–866. Online 2024; the issue year 2025 is correct. arXiv:2307.10517v1 is the only version.
- [KN] PAMS 126(2) 441–446, 1998.
- [KZ] TAMS 378(5) 3721–3754, 2025; arXiv:2402.08881v1 is the only version.
- [LMNN] GAFA 31(5) 1219–1244, 2021; arXiv:2104.09012v1 is the only version.
- [Po] Grundlehren, 1992; see O5.
- [Vi] BLMS 58(5) e70356, 2026; arXiv:2405.04388v4 is the latest version, and its journal reference matches.
- [ZZ] Adv. Math. 502 (2026) 111150; arXiv:2303.02046v1.
- [CZ] arXiv:2403.00279v1 is the only version. No journal version was found, so the entry correctly gives none.

Theorem numbers in the cited versions:

| Citation | Status |
|---|---|
| [AIM, Theorem 3.5.3] (\(K\)-quasiconformal maps of \(\mathbb C\) are \(\eta_K\)-quasisymmetric) | confirmed through several independent citing papers; the book was not accessed |
| [Po, Theorem 2.6] (Carathéodory) | confirmed through two independent citing sources |
| [GT, Theorem 2.14] | confirmed; (2.34) not independently verified (O6) |
| [KL], [KZ], [CZ], [LMNN] | checked in the sources (§§3–4) |

## 6. Author line, acknowledgment and writing rule

- The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l.41), and `pdfauthor={Curated by Paata Ivanisvili}` (l.5). The PDF metadata Author is "Curated by Paata Ivanisvili", and the even-page running heads show the same string. There is no `\address`, `\email`, `\thanks` or affiliation. Creator and Producer are empty.
- The acknowledgment is an unnumbered subsection "Acknowledgments" (l.538). Its single line (l.539) has the required wording and sits immediately before the bibliography. It is the only mention of software agents.
- I searched `main.tex`, the text of `main.pdf` and `code/` for names of technology companies, AI labs and AI products, and for e-mail addresses (regex). The only hits are in that acknowledgment line; there are no e-mail addresses. This report and `code_audit1/` contain no such names.

## 7. Compilation and code

- **Build.** I copied `main.tex` to a fresh /tmp directory and ran four `pdflatex -interaction=nonstopmode` passes at nice 10, each with exit status 0.
  - The final log has no warnings, no undefined references or citations, and no over- or underfull boxes.
  - The PDF has 13 pages, letter size, with Title the paper title and Author as above.
  - After masking /CreationDate, /ModDate and /ID, it is byte-identical to the committed `main.pdf` (442168 bytes each).
  - I also applied the four replacements of R1–R3 to a separate /tmp copy. It compiles cleanly (three passes, no warnings or bad boxes) and is still 13 pages.
- **Code.** `code/constants_check.py` (md5 35e6280ae780de647a356df71af5eafc, as in `STATUS.md`) was rerun at nice 10 with output in /tmp. The output is identical to `code/constants_check_output.txt` (md5 7f9aff7989f2554a7d965c3684b2569b).
- **Audit scratch files.**
  - `code_audit1/audit1_checks.py` (md5 0b63b8914d14527ad34acd74ec2b9cdd) and its output `code_audit1/audit1_checks_output.txt` (md5 3a174b91a35b3190a80bbfbbf3914f62); run at nice 10 with at most 2 threads.
  - Part A independently confirms every constant listed in §1.
  - Part B is the star-shapedness test supporting R3. For two nonconvex cones, \(\{y_3>-|y'|\}\) and \(\{y_3>\frac12|y'|\cos3\theta\}\), under \(\Theta=\mathrm{id}+\phi\) with \(\operatorname{Lip}\phi<\beta\) and \(\beta\in\{0,0.01,0.03,0.06\}\) at \(\rho\in\{1,10^{-2}\}\), the smallest admissible \(a\) is between about \(0.2\beta\) and \(0.85\beta\), and is 0 up to the resolution for \(\beta=0\). It always lies below \(\sup(F-w'\cdot\nabla F)/\rho\), and \(\sup|F-w'\cdot\nabla F|/(\beta|w'|)\) lies in \([0.57,1.00]\).
  - These are numerics only.

## Confirmation round (revision 1)

- **Revision checked:** commit 0982f6da. `main.tex` md5 9800061bec7e0d5c7fbe40650ff6d6fa and `main.pdf` md5 c0be8608f4726804882aa667bca79605 (both checked; they match `REVISIONS.md`), 13 pp.
  - Base: revision 0, commit 29dad358 (`main.tex` 306c8c68d86b2753c0f0ac86295a2d9d).
  - `code/` is unchanged (`constants_check.py` 35e6280ae780de647a356df71af5eafc, output 7f9aff7989f2554a7d965c3684b2569b).
- **What I read:** `REVISIONS.md` and `git diff 29dad358 0982f6da -- main.tex`. The diff edits 12 lines and adds one bibliography entry. I compared every edited line word by word: each change is listed in `REVISIONS.md`, and there are no other changes. I did not read the other audit beyond the passages quoted in `REVISIONS.md`.

### Verdict: PASS

All three required fixes are resolved correctly. The other changes, including the reviser's deviations, are correct and introduce no error or overclaim. The fresh build, the metadata, the author line, the acknowledgment and the `code/` rerun are all clean.

### Required fixes

**R1, Remark 4.9 (l.358).** The reviser resolved this with a complete argument instead of a sketch label. I checked it line by line, and it is airtight, so no label is needed.

- **Secants.** Write \(\Omega\cap B(x_0,17t)=\Theta(\{y_d>\varphi(y')\})\), with \(\varphi\) \(\tau'\)-Lipschitz and \(e\) the image of \(e_d\) under the linear part of \(\Theta\). For \(P,Q\in\partial\Omega\cap B(x_0,17t)\), \(|(P-Q)\cdot e|\le\tau'|(P-Q)-((P-Q)\cdot e)e|\). The double cone \(\Gamma\) is closed and invariant under all real scalings.
- **Tangent planes.** Let \(x_i=(z',f(z'))\) with \(f\) differentiable at \(z'\). Then \((w',\nabla f(z')\cdot w')=\lim_{s\downarrow0}s^{-1}[(z'+sw',f(z'+sw'))-x_i]\). For small \(s\) these points lie on \(\partial\Omega\cap B(x_0,17t)\), because \(x_1\in B(x_0,17t)\). Hence \(\nu(x_i)^\perp\subset\Gamma\).
- **Angle and sign.** Let \(\theta\) be the angle between \(\nu\) and \(e\). Testing \(v=e-(e\cdot\nu)\nu\in\nu^\perp\) gives \(|\tan\theta|\le\tau'\). If \(\theta>\pi/2\), then \(x_i+s\nu\) would lie below the graph over \(e^\perp\) for small \(s>0\), since points \(x_i+v\) with \(v\cdot e<-\tau'|v-(v\cdot e)e|\) are outside \(\Omega\). That contradicts \(\nu\) pointing into the epigraph of \(f\). So \(\theta\le\arctan\tau'\), and \(|\nu-e|=2\sin(\theta/2)\le\tan\theta\le\tau'\).
- **The new \(\tau'\) clause.** \(\tau_\Omega(x_0,t)\le\tau^*(t)<1\), and \(Lip(\tau)\subset Lip(\tau'')\) for \(\tau\le\tau''\). So \(\partial\Omega\cap B(x_0,17t)\in Lip(\tau')\) for every \(\tau'\in(\tau^*(t),1)\), and letting \(\tau'\downarrow\tau^*(t)\) gives \(|\nu(x_0)-\nu(x_1)|\le2\tau^*(t)\).
- **Remaining steps.** These are unchanged and were verified in the first round: the cap estimate \(2(1+L^2)\) on the convex hull, \(|x_0-x_1|\le16t<17t\) with \(t=|y'-z'|/(16\mu)\le\rho_0\), and the Dini modulus. The final step "so \(f\in C^1\)" uses a standard fact: a Lipschitz function whose a.e. gradient is uniformly continuous on a set of full measure is \(C^1\). The modulus may have to be replaced by \(\omega(2s)\), which is still Dini.
- **Use.** The remark is still used only in credit statements.

**R2, Theorem C, "Quasiconformality" (l.462).** The merged paragraph is correct.

- The area bound comes first and uses only a.e. differentiability off \(\mathbb R\) and the area formula, so the argument is not circular.
- \(\tilde F\) is continuous and locally Lipschitz off \(\mathbb R\), so it is absolutely continuous on compact segments of every horizontal line other than \(\mathbb R\).
- \(|\partial_2\tilde F|\le|D\tilde F|\in L^2(Q)\). By Tonelli's theorem, \(\partial_2\tilde F\) is integrable on almost every vertical segment, and there it is the a.e. derivative along the segment.
- On such a segment, \(\tilde F\) is locally absolutely continuous on each open half, has an integrable derivative, and is continuous up to \(\mathbb R\). It is therefore absolutely continuous on each closed half, and hence on the whole segment.
- The ACL property with \(L^2_{\rm loc}\) partial derivatives gives \(W^{1,2}_{\rm loc}\). Together with \(|D\tilde F|^2\le K_LJ_{\tilde F}\) a.e., this makes \(\tilde F\) \(K_L\)-quasiconformal.

**R3, §9 and §1.5.**
- l.514 and the end of l.520 are my texts verbatim, and l.144 now reads "states open problems".
- Problem 2 itself is unchanged and is now described neutrally. The star-shapedness criterion is stated correctly; the base point \(a\rho e_d\) lies in the domain since \(F(0)=0\). The Euler identity is stated correctly, and the sentence "We have not written out the details." is present.
- The abstract (l.46), l.132 and l.147 remain consistent with this.

### Other changes
- **l.132 (reviser's deviation).** The text now says \(T\) is invariant only under the dilations for which \(\beta\log s\) is a period of \(\psi\). This is correct: \(sT=\{y_3>|y'|\psi(\theta-\beta\log|y'|+\beta\log s)\}\), so \(sT=T\) exactly when \(\beta\log s\) is a period of \(\psi\). For nonconstant continuous \(\psi\) the periods form a discrete group \((2\pi/n)\mathbb Z\), so "not invariant under all dilations" holds. The correction of the \(2\pi\mathbb Z\) wording is right; \(\psi=\cos3\theta\) is a counterexample to the old wording. Proposition 3.1 is still unavailable at the vertex, as the text says.
- **l.139 and the new entry [KZ2].** l.139 adds a one-sentence pointer to the survey, which I checked against its DOI record: "Interior and Boundary Unique Continuation", C. E. Kenig and Z. Zhao, La Matematica 5 (2026), no. 2, article 34, online 2026-04-30. The entry matches. The old [KZ] entry is relabelled [KZ1] with its key unchanged. The PDF prints [KZ1, §3], [KZ1, Theorem 1.6] and [KZ2], and the bibliography stays in alphabetical order.
- **l.215 (my O4).** On \(B(z,8)\subset B(0,32)\) with \(|z|<24\), the sub-mean-value inequality gives \(g(z)^2\le H_g(0,32)/|B(0,8)|\le e^{5A}/|B(0,8)|\). Correct.
- **l.408 (my O3).** \(\omega_0=0\) on \([0,2)\) and \(\omega_0(2)=2|a|=|\nabla g(1)-\nabla g(-1)|\) is nondecreasing, with Dini integral 0. Correct.
- **l.536 (my O7).** [CZ, Lemma 2.3] is applied to the convex, hence Lipschitz, domain \(\Omega\cap B(p,\rho)\), with \(x=x_0\) and \(2R=3\rho/4\). Since \(B(x_0,3\rho/4)\subset B(p,\rho)\), the doubling indices for \(r<3\rho/8\) are the same as those computed in \(\Omega\). Correct.
- **[Po] (my O5).** "Grundlehren der mathematischen Wissenschaften \textbf{299}", formatted like the [AIM] entry. Correct.
- **[GT, (2.34)].** The text is unchanged. `REVISIONS.md` reports a scan check: (2.34) is the exterior-sphere barrier at the end of §2.8. This is consistent with my O6; I have not seen the book myself.
- No statement of a theorem, lemma, proposition, corollary or problem changed.

### Build, metadata, author line, acknowledgment and code
- **Build.** A fresh /tmp build of four passes (`timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error`) gave exit status 0 on each pass.
  - The log has no warnings, no undefined references and no over- or underfull boxes; the only matches are package information lines, and rerunfilecheck reports `main.out` unchanged.
  - The PDF has 13 pages, letter size. After masking /CreationDate, /ModDate and /ID, it is byte-identical to the committed `main.pdf` (443922 bytes).
- **Metadata.** `pdfinfo` shows the paper title as Title and "Curated by Paata Ivanisvili" as Author; Subject, Keywords, Creator and Producer are empty.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l.41) and `pdfauthor` (l.5) are unchanged. There is no address, e-mail or `\thanks`.
- **Acknowledgment.** Line l.539 is identical to revision 0 and is still the only mention of software agents. A search of `main.tex`, the PDF text and `code/` for company, lab and product names and for e-mail addresses finds nothing else.
- **Code.** `code/constants_check.py` was rerun at nice 10 with one thread and output in /tmp. The output is identical to `code/constants_check_output.txt` (md5 7f9aff7989f2554a7d965c3684b2569b).
