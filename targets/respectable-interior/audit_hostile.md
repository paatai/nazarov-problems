# Hostile audit (with literature duty) — respectable-interior (N152 = P045-Q1)

Auditor: hostile auditor with literature duty. Curated by Paata Ivanisvili. Date: 2026-12-07.
Audited versions: `constructor_A.md` (first pass dated 2026-12-07, 34129 bytes), `NOTE.md` (9364 bytes),
`code_A/check_transport.py` with `check_transport.out`. BNP source: `data/src/P045/newestlpap.tex` (arXiv:0805.4366v1);
the closing Remark of BNP §5 was also compared with the CRM preprint version of BNP (identical text; the journal version
could not be downloaded). Audit code: `code_audit/` (`bnp_weird.py`, `run_numerics.py`, `focus_r090.py`, outputs `*.out`).

STATUS: complete (line-by-line checks, special cases, literature, numerics).

## 1. Summary

I tried to break the proof and found no fatal error. Every step of Theorem A (= Thm 4.1) and Corollary B (= Cor 4.3) was
checked against the exact hypotheses of the lemmas it uses and of the BNP results it cites (TeX line numbers below).
The answer to both questions of the BNP Remark is **NO** for every $2\le p<\infty$ and $m,n\ge2$: weird functions are open
and dense in $L^p(\mathbb M_{m,n})$, the respectable set is nowhere dense, and $\Phi_0=\operatorname{diag}(\bar z,\mathbf 0)$
is not an interior point ($\Phi_0+\epsilon V_r\widetilde U$ is weird for $r$ near 1 and lies at $L^p$-distance exactly $\epsilon$).

- The most delicate step, the two-profile upper bound for the Hankel norm (Props 3.6, 3.6′), is correct. A near-maximizing
  sequence is followed in both frames ($f_k$ and $g_k=V^{1/q}_{-r_k}f_k$); compactness of $H_\Phi$ and $H_W$ removes everything
  except the two weak limits; the two-frame lower bound (Lemma 3.4) gives $\|f\|_q^q+\|g\|_q^q\le1$; Hölder in $\mathbb R^2$ with
  exponents $(q/2,p/2)$ finishes. Mass that escapes to other points or scales is weakly null in both frames and contributes
  nothing. The case $p=2$ ($q=\infty$) is handled correctly by Montel's theorem and the variant (F3′).
- The existence of a weird function (BNP Thm 5.4) holds for every $p\in[2,\infty)$ in the operator-norm convention; I re-derived
  it from the TeX source. BNP's two small gaps (the case $c_{11}=0$ in Lemma 5.1; existence of a maximizing vector at $p=2$)
  are closed in the constructor's (F4). I add one implicit step BNP do not write ($F=ff^*A^{-1}\in H^\infty$), which holds.
- Side results Lemma 4.2, Lemma 5.0, Prop 5.1 (BNP's relative-interior claim, radius $\frac12$), Prop 6.1, Prop 7.1: VALID.
- **Verdict on the main result: VALID WITH FIXES.** The three fixes (§5) are presentational: no statement changes and no
  new argument is needed.
- **Literature: NEW AS FAR AS WE CAN TELL.** None of the six works citing BNP addresses density of weird functions or the
  interior of the respectable set; the phrases "weird/respectable matrix function(s)" occur only in BNP and (as a citation)
  in Chiotis–Lykova–Young. The question was open in the literature before this work.
- Numerics (evidence only, §3.11): an explicit BNP weird $U$ was built by matrix spectral factorization; at $p=4$,
  $d_U=1$ and $h_U\approx0.98254$. For $\Phi_0+V_sU$ the computed $d$ and $h$ decrease toward the limits predicted by Prop 3.7;
  the family is respectable ($d=h$ within $10^{-5}$) up to $s\approx0.976$ and then becomes weird numerically: the certified
  lower bound for $d$ exceeds the best Hankel ascent by $1.9\cdot10^{-4}$ at $s=0.9945$ and by $3.0\cdot10^{-3}$ at $s=0.9987$
  (predicted limit gap $0.0102$). No counterexample to any step was found.

## 2. FINAL VERDICT per claim

| claim (constructor_A numbering / NOTE id) | verdict |
|---|---|
| (2.1), (2.2), branch of $\phi_r'^{\,s}$, Lemma 2.1 (i)–(iv), Lemma 2.2 | VALID |
| Prop 2.3 (a)–(d), including $q=\infty$ ($p=2$) | VALID |
| NOTE C1 (covariance stated for every disc automorphism) | VALID WITH FIXES (fix 1) |
| (F1) duality and attainment; (F2); (F3) compactness; (F3′) | VALID |
| (F4) = BNP Thm 5.4: $h_U<1=d_U=\|U\|_{L^p}$ for every $p\in[2,\infty)$ | VALID (BNP's proof with the two patches written in (F4)) |
| Lemmas 3.1, 3.2, 3.3, 3.4 | VALID |
| Prop 3.5: $\liminf d_{X_k}^p\ge d_\Phi^p+\epsilon^pd_W^p$ ($2\le p<\infty$) | VALID |
| Prop 3.6: $\limsup h_{X_k}^p\le h_\Phi^p+\epsilon^ph_W^p$ ($2<p<\infty$) | VALID |
| Prop 3.6′: same with exponent 2 at $p=2$ | VALID |
| Prop 3.7 (exact decoupling, $2<p<\infty$) and the gap formula | VALID |
| weird open, respectable closed in $L^p\setminus H^p$ | VALID |
| **Theorem 4.1 = Theorem A** (NOTE C2) | **VALID** |
| Lemma 4.2 (embedding $U\oplus\mathbf 0$) | VALID |
| **Corollary 4.3 = Corollary B** (NOTE C2: answers NO to (Q) and (Q0)) | **VALID WITH FIXES** (fix 2) |
| end of §4: best approximant of a weird $X$ near $\Phi_0$ has $\|Q\|_p\ge\delta$ | VALID WITH FIXES (fix 3) |
| Lemma 5.0; Prop 5.1 (NOTE C4) | VALID |
| Prop 6.1 (NOTE C5); order remarks on $U\oplus\mathbf 0$, $U\oplus U$ | VALID |
| reduction (S2) ⇔ (S2-L); Prop 7.1 (NOTE C7) | VALID |
| NOTE C3 (asymptotics) | VALID |
| (S2), (S2-M), C8 | open; correctly tagged, nothing claimed |
| NOTE C9 (transport identities, rates) | reproduced (rerun of `code_A/check_transport.py` identical to the saved output; all exact identities hold) and consistent with my own code |
| novelty of C2 (and of C3, C4, C5, C7) | NEW AS FAR AS WE CAN TELL |

## 3. Detailed checks

### 3.1 Statement, conventions, BNP references
- The question is quoted correctly (TeX l.1390–1402; the last sentence of the Remark is garbled in the source, and NOTE's
  reading "is $\Phi$ of (5.5) an interior point" is the only sensible one). Operator norm pointwise (l.141, l.248);
  $H_\Phi:H^q(\mathbb C^n)\to H^2_-(\mathbb C^m)$ with $\frac1p+\frac1q=\frac12$; respectable and weird are defined only for
  $\Phi\notin H^p$ (l.929–934). "Interior" in the $L^p$ norm topology is the natural reading; $m,n\ge2$ is necessary.
- BNP numbering: lemmas, corollaries and propositions share the theorem counter per section (`classstart.tex` l.151–157).
  Lemma 4.1 = compactness (l.852), Cor 4.2 = maximizing vector (l.858), Lemma 4.3 = $h\le d$ (l.865), Thm 4.4 = characterization
  of respectable functions (l.891), Lemma 4.6 = rank-one lemma (l.1102); Lemma 5.1 (l.1176), Lemma 5.2 (l.1247), Lemma 5.3
  (l.1316), Thm 5.4 (l.1350); Thm 6.1 (l.1421), Thm 6.2 (l.1466), Thm 6.4 (l.1600), Cor 6.5 (l.1651). Every citation in
  constructor_A points to the right statement with the right hypotheses (Cor 6.5 is stated for $2\times2$ weird functions and
  is used only there).
- BNP write their proofs for $p>2$ and leave $p=2$ "as an elementary exercise" (l.124–125). The constructor treats $p=2$
  separately wherever compactness or a maximizing vector is used (Prop 3.6′, (F3′), (F4), Prop 7.1). Correct.

### 3.2 Facts (F1)–(F3)
- (F1). $(L^p(\mathbb M_{m,n}))^*=L^{p'}(\mathbf S_1^{n,m})$ under the trace pairing (finite-dimensional range; the dual of
  $(\mathbb M_{m,n},\text{operator norm})$ is $(\mathbb M_{n,m},\text{trace norm})$ under $\operatorname{tr}(AB)$). The annihilator
  of $H^p(\mathbb M_{m,n})$ is $H^{p'}_0(\mathbb M_{n,m})$: testing with $Q=z^kE_{ij}$, $k\ge0$, kills the Fourier coefficients of
  $\Theta_{ji}$ of index $\le0$. Hahn–Banach gives the formula; the sup is attained (reflexivity of $L^{p'}$, $p'\in(1,2]$, or
  Hahn–Banach applied in the quotient $L^p/H^p$). Rotating $\Theta$ by a unimodular constant makes the pairing positive. VALID.
- (F2). Hölder with $\frac12=\frac1p+\frac1q$, pointwise $|(\Phi-Q)f|\le\|\Phi-Q\|\,|f|$, and $H_{\Phi-Q}=H_\Phi$ because
  $Qf\in H^1\cap L^2=H^2$. Valid also for $q=\infty$. VALID.
- (F3). If $\Phi_j$ is a trigonometric polynomial of degree $\le N$, then $H_{\Phi_j}f$ depends only on
  $\hat f(0),\dots,\hat f(N-1)$ and lies in $\operatorname{span}\{\bar z^ke_i:1\le k\le N\}$: finite rank;
  $\|H_\Phi-H_{\Phi_j}\|\le\|\Phi-\Phi_j\|_p$; trigonometric polynomials are dense for $p<\infty$. VALID (also for $q=\infty$).
  (F3′): the first $N$ Taylor coefficients converge under locally uniform convergence (Cauchy's formula), and the tail is
  $\le2\|\Phi-\Phi_j\|_2$ uniformly on the $H^\infty$ unit ball. VALID.

### 3.3 §2: Möbius covariance (Lemma 2.1, Lemma 2.2, Prop 2.3)
- Branch. $\operatorname{Re}(1-rz)\ge1-|r|>0$ on the closed disc, so $\phi_r'(z)^s:=(1-r^2)^s\exp(-2s\operatorname{Log}(1-rz))$ is
  analytic and zero-free near $\overline{\mathbb D}$, $|\phi_r'^{\,s}|=|\phi_r'|^s$, and $\phi_r'^{\,s}\phi_r'^{\,u}=\phi_r'^{\,s+u}$
  exactly (same logarithm). The only place where two different branches meet is Lemma 2.1(ii), and there the identity is
  checked explicitly: $1-r\phi_{-r}(w)=\frac{1-r^2}{1+rw}$ and $\operatorname{Log}(cu)=\log c+\operatorname{Log}u$ for $c>0$, so
  $\phi_r'(\phi_{-r}(w))^s\,\phi_{-r}'(w)^s=1$ exactly (no stray root of unity). Checked.
- (2.1): $\zeta-r=\zeta(1-r\bar\zeta)$ gives $(1-r\zeta)(\zeta-r)=\zeta|1-r\zeta|^2$, hence
  $\zeta\phi_r'(\zeta)/\phi_r(\zeta)=P_r(\zeta)>0$. (2.2): change of variables for the orientation-preserving diffeomorphism
  $\phi_r$ of $\mathbb T$ with Jacobian $P_r$. Checked.
- Lemma 2.1: (i) from (2.2); (ii) as above; (iii) polynomials go to functions analytic near $\overline{\mathbb D}$, then density,
  isometry and closedness of $H^t$; for $t=\infty$ composition with an automorphism preserves $H^\infty$ and boundary values;
  ontoness from (ii); (iv) from the branch rule. VALID.
- Lemma 2.2: $V^{1/2}_r$ is a unitary bijection of $L^2$ with $V(H^2)=H^2$, hence $V((H^2)^\perp)=(H^2)^\perp$ and
  $V\mathbb P_-V^{-1}=\mathbb P_-$. VALID.
- Prop 2.3(a): for $g\in H^q$, $\Phi g\in L^2$ and $V^{1/p}\Phi\cdot V^{1/q}g=V^{1/2}(\Phi g)$ (Lemma 2.1(iv); $V^0$ if $q=\infty$),
  then $\mathbb P_-$ commutes with $V^{1/2}$. So $H_{V_r\Phi}=V^{1/2}_rH_\Phi(V^{1/q}_r)^{-1}$ is an exact conjugation by an
  isometric bijection of $H^q$ and a unitary of $L^2$, and $h_{V_r\Phi}=h_\Phi$. For $q=\infty$, $V^0_r$ is an isometric bijection
  of $H^\infty$. VALID, including $q=\infty$.
- (b), (c), (d): $V_r$ is an isometric bijection of $L^p$ preserving $H^p$. $W_r\Theta=zV^{1/p'}_r(\bar z\Theta)$ maps $H^{p'}_0$
  onto itself isometrically for the pointwise trace norm, and
  $\operatorname{tr}(V_r\Phi\cdot W_r\Theta)=\operatorname{tr}(\Phi\Theta)\circ\phi_r\cdot\zeta\,\overline{\phi_r}\,\phi_r'
  =\operatorname{tr}(\Phi\Theta)\circ\phi_r\cdot P_r$ (using $|\phi_r|=1$ on $\mathbb T$ and (2.1)); integrate with (2.2). VALID.
- NOTE C1 says "for a disc automorphism $\phi$", but the proof covers only $\phi_r$, $r\in(-1,1)$. General automorphisms
  reduce to this case by rotations (fix 1). Nothing in the proof of Theorem A uses general automorphisms.

### 3.4 §3: decoupling (Lemmas 3.1–3.4, Props 3.5–3.7)
- Lemma 3.1: $|1-r\zeta|\ge|1-\zeta|-(1-r)$ gives both bounds. VALID.
- Lemma 3.2 ($1<t<\infty$, $|a_k|\to1$): the substitution gives $I_k=\int|G|\,P_{-a_k}^{1/t'}dm$ (re-derived:
  $P_a(\phi_{-a}(w))=1/P_{-a}(w)$ by the chain rule); $\|P^{1/t'}\|_{L^{t'}}=1$; truncation of $G$, Hölder on a shrinking arc,
  uniform decay off the arc (Lemma 3.1, reflected by $\zeta\mapsto-\zeta$ when $-a_k\to-1$, as the text says), and the
  subsequence principle. For a bounded sequence it suffices to test against $L^\infty$, which is dense in $L^{t'}$ because
  $t'<\infty$. All uses have $t\in\{p,p',q,2\}\subset(1,\infty)$. VALID.
- Lemma 3.3 ($1\le t<\infty$, any finite-dimensional normed space): the sets $S_k=\phi_k^{-1}(\mathbb T\setminus N)$ have
  $m(S_k)\to0$ and carry all but $\eta$ of $\|V_kB\|_t^t$; Minkowski on $S_k$ and on its complement; absolute continuity of
  $\int|A|^t$. VALID. Uses: $t=p'$ with the trace norm (Prop 3.5), $t=p$ with the operator norm and $t=q$ with the
  Euclidean norm (Prop 3.7).
- Lemma 3.4 ($1<t<\infty$): $K\cap\phi_k^{-1}(L)=\varnothing$ for large $k$; $\int_{\phi_k^{-1}(L)}|f_k|^t=\int_L|g_k|^t$ from
  $|f_k|^t=|g_k\circ\phi_k|^tP_k$ and (2.2), where $f_k=V^{1/t}_kg_k$ follows from $g_k:=V^{1/t}_{-r_k}f_k$ and Lemma 2.1(ii) with
  $-r_k$; weak lower semicontinuity of the restricted norms; monotone convergence. VALID. This is exactly what replaces the
  (false, without a.e. convergence) Brezis–Lieb splitting; the constructor's example $1+z^k\rightharpoonup1$ is right.
- Prop 3.5: $\Xi_k=\alpha\Theta_1+\beta W_{r_k}\Theta_2\in H^{p'}_0$; $\langle V_kW,W_{r_k}\Theta_2\rangle=d_W$ by Prop 2.3(c);
  the cross terms tend to 0 because $V_kW\rightharpoonup0$ in $L^p$ and $W_{r_k}\Theta_2\rightharpoonup0$ in $L^{p'}$ (Lemma 3.2 with
  $t=p$ and $t=p'\in(1,2]$; multiplication by $z$ is a weakly continuous isometry); after removing the unimodular factor $z$,
  Lemma 3.3 ($t=p'$, trace norm) gives $\|\Xi_k\|^{p'}\to\alpha^{p'}\|\Theta_1\|^{p'}+\beta^{p'}\|\Theta_2\|^{p'}$. With
  $(\alpha,\beta)=(d_\Phi^{p-1},(\epsilon d_W)^{p-1})$ one has $\alpha^{p'}=d_\Phi^p$, $\beta^{p'}=\epsilon^pd_W^p$ and the bound
  $S/S^{1/p'}=S^{1/p}$, $S=d_\Phi^p+\epsilon^pd_W^p$. VALID for all $2\le p<\infty$ (if $d_\Phi=0$ take $\alpha=0$).
- Prop 3.6 ($2<p<\infty$, so $2<q<\infty$). Checked step by step: $g_k=V^{1/q}_{-r_k}f_k$ has $\|g_k\|_q=1$ and
  $f_k=V^{1/q}_kg_k$; $H^q$ is reflexive and weakly closed in $L^q$, so a subsequence has $f_k\rightharpoonup f$,
  $g_k\rightharpoonup g$ (weak convergence in $H^q$ is weak convergence in $L^q$, as Lemma 3.4 needs);
  $H_{X_k}f_k=H_\Phi f_k+\epsilon V^{1/2}_kH_Wg_k$ by linearity in the symbol and Prop 2.3(a); compactness (F3) of $H_\Phi$ and
  $H_W$ gives norm convergence of $H_\Phi f_k$ and $H_Wg_k$, and $V^{1/2}_k$ is unitary; the cross term
  $\langle H_\Phi f,V^{1/2}_kH_Wg\rangle\to0$ by Lemma 3.2 with $t=2$; Hölder in $\mathbb R^2$ with conjugate exponents $q/2$,
  $p/2$; Lemma 3.4 with $t=q$. I looked specifically for the failure modes the task lists. (i) A near-maximizing sequence that
  splits between the two profiles is exactly what the proof handles: $f$ is the part seen by $H_\Phi$, $g$ the part seen by
  $H_W$, and $\|f\|_q^q+\|g\|_q^q\le1$. (ii) A third profile (concentration at another point, at another rate, or vanishing)
  is weakly null in both frames, so $H_\Phi$ and $H_W$ do not see it; it only costs norm. (iii) Interaction between the
  $H_\Phi$ part and the transported $H_W$ part tends to 0 (Lemma 3.2, $t=2$). No gap. VALID.
- Prop 3.6′ ($p=2$, $q=\infty$): $g_k=f_k\circ\phi_{-r_k}$, $\|g_k\|_\infty=1$; Montel gives locally uniform limits $f,g$ in the
  closed unit ball of $H^\infty$; (F3′) gives $H_\Phi f_k\to H_\Phi f$ and $H_Wg_k\to H_Wg$ in $L^2$; Prop 2.3(a) with $V^0$; the cross
  term vanishes; $\lim h^2\le h_\Phi^2\|f\|_\infty^2+\epsilon^2h_W^2\|g\|_\infty^2\le h_\Phi^2+\epsilon^2h_W^2$. VALID. (At $p=2$ the
  matching lower bound for $h$ is not claimed, rightly: $V^0_kf_2=f_2\circ\phi_k$ does not concentrate, so
  $\|\alpha f_1+\beta f_2\circ\phi_k\|_\infty$ need not tend to $\max(\alpha,\beta)$. Theorem 4.1 needs only the upper bound.)
- Prop 3.7 ($2<p<\infty$): best approximants exist (reflexivity of $L^p$, weak closedness of $H^p$); Lemma 3.3 with $t=p$ for
  the upper bound on $d$; for the lower bound on $h$, $H_\Phi V^{1/q}_kf_2\to0$ and
  $H_{V_kW}f_1=V^{1/2}_kH_W(V^{1/q}_{-r_k}f_1)\to0$ by Lemma 3.2 ($a_k=r_k$ and $a_k=-r_k$) and compactness, and
  $\|F_k\|_q^q\to\alpha^q+\beta^q$ by Lemma 3.3 with $t=q$; equality in Hölder for the optimal $(\alpha,\beta)$. VALID.

### 3.5 BNP Theorem 5.4 for every $p\in[2,\infty)$ (input (F4))
Re-derived from the TeX source (l.1176–1380), in the operator-norm convention:
- $B=\begin{pmatrix}\alpha&\beta\\\bar\beta&1-\alpha\end{pmatrix}$, $\alpha$ real, $\alpha(1-\alpha)-|\beta|^2\ge c>0$, and
  $\alpha,\beta,\bar\beta,\mathbf 1$ linearly independent; $\operatorname{tr}B=1$ and the eigenvalues lie in $[c',1-c']$.
- Lemma 5.1 (no constant self-adjoint rank-one $C$ with $\operatorname{tr}(BC)\equiv1$). BNP write
  $C=\begin{pmatrix}a&b\\\bar b&|b|^2/a\end{pmatrix}$, which assumes $a\ne0$. If $a=0$, rank one and self-adjointness force
  $C=\operatorname{diag}(0,d)$, $d\ne0$, and $d(1-\alpha)\equiv1$ makes $\alpha$ constant, contradicting the independence of
  $\alpha$ and $\mathbf 1$. Harmless gap, closed in (F4).
- $B=\Psi^*\Psi$ (Wiener–Masani; $\Psi^{\pm1}\in H^\infty$ because $B,B^{-1}$ are bounded), $A=\Psi\Psi^*$ (same eigenvalues as
  $B$, $\operatorname{tr}A=1$), $A^2=QQ^*$ ($Q^{\pm1}\in H^\infty$), $U=\bar zQ^{-1}A$: $U^*U=A(QQ^*)^{-1}A=I$ and
  $AU^*=zA^2Q^{-*}=zQ\in H^\infty_0$.
- Lemma 5.2 (p.b.a.): $|\operatorname{tr}((U-F)AU^*)|\le\|U-F\|\,\|AU^*\|_{\mathbf S_1}=\|U-F\|\operatorname{tr}A=\|U-F\|$ with
  the operator norm, and $\int\operatorname{tr}(FAU^*)=0$ for $F\in H^p$; Hölder ($L^1\le L^p$) gives $\|U-F\|_p\ge1=\|U\|_p$ for
  every $p\ge1$. So $d_U=1$, and $\Theta_U=AU^*=zQ$ is a dual extremal function, of rank 2 everywhere.
- Weirdness. If $h_U=1$, a unit maximizing vector $f$ exists (BNP Cor 4.2 for $q<\infty$; at $p=2$ by Montel and (F3′), as
  written in (F4)). Then $1=\|\mathbb P_-(Uf)\|_2\le\|Uf\|_2=\|f\|_2\le\|f\|_q=1$ forces $|f|\equiv1$ (also for $q=\infty$) and
  $Uf\in H^2_-$. Hence $Uff^*\in H^\infty_-$, i.e. $ff^*U^*\in H^\infty_0$. Implicit step not written by BNP:
  $F:=ff^*A^{-1}=(ff^*U^*)\,U A^{-1}=\bar z\,(ff^*U^*)\,Q^{-1}\in H^\infty$, which Lemma 5.3 requires. Then $AF^*=FA=ff^*$,
  Lemma 5.3 gives $F=\Psi C\Psi^{-1}$ with $C=\Psi^{-1}F\Psi\in H^\infty$ self-adjoint, hence constant; $\operatorname{rank}C=1$; and
  $\operatorname{tr}(BC)=\operatorname{tr}(\Psi C\Psi^*)=\operatorname{tr}(ff^*)=1$, contradicting Lemma 5.1. No step depends on
  $p$. So $h_U<1=d_U=\|U\|_{L^p}$ for every $p\in[2,\infty)$. VALID.

### 3.6 §4: Theorem 4.1, openness, Lemma 4.2, Corollary 4.3
- Theorem 4.1. "Not weird" means $X_k\in H^p$ or $h_{X_k}=d_{X_k}$; in both cases $h\ge d$. Then
  $d_\Phi^p+\epsilon^pd_W^p\le\liminf d^p\le\limsup h^p\le h_\Phi^p+\epsilon^ph_W^p$, contradicting $h_\Phi\le d_\Phi$,
  $h_W<d_W$, $\epsilon>0$. The quantifiers are right: $r_0$ depends on $(\Phi,W,\epsilon)$, which is all that density needs.
  At $p=2$ the same with squares. (Also $X_k\notin H^p$ for large $k$, since $\liminf d_{X_k}\ge\epsilon d_W>0$.) VALID.
- Weird open, respectable closed: $\Phi\mapsto h_\Phi$ and $\Phi\mapsto d_\Phi$ are 1-Lipschitz on $L^p$
  ($|h_\Phi-h_\Psi|\le\|H_{\Phi-\Psi}\|\le\|\Phi-\Psi\|_p$ by (F2); a distance function is 1-Lipschitz). So
  $\{h<d\}$ is open, it lies in $L^p\setminus H^p$ automatically, and its complement $\{h=d\}=\mathcal R_p\cup H^p$ is closed.
  VALID.
- Lemma 4.2: $H_{\widetilde U}f=(H_Uf',0)$ and $|f'|\le|f|$ pointwise give $h_{\widetilde U}=h_U$; $Q\oplus\mathbf 0$ gives
  $d_{\widetilde U}\le d_U$; compressing $\widetilde U-\widetilde Q$ to the upper-left $2\times2$ block gives $d_{\widetilde U}\ge d_U$.
  Valid for all $m,n\ge2$ (rectangular blocks included). VALID.
- Corollary 4.3: (i) open by the previous item, dense by Thm 4.1 with $W=\widetilde U$. (ii) $\mathcal R_p\subset\{h=d\}$, a
  closed set with empty interior (the complement of an open dense set), so $\mathcal R_p$ is nowhere dense. The text's
  parenthetical ("closed in $L^p\setminus H^p$ and $H^p$ is nowhere dense") reaches the right conclusion but skips the step
  "$\mathcal R_p\cup H^p=\{h=d\}$" (fix 2). (iii) $\|\epsilon V_r\widetilde U\|_p=\epsilon$ exactly, since $\|\widetilde U(\zeta)\|=1$
  a.e. and Lemma 2.1(i); the pointwise sizes $\epsilon P_r^{1/p}$ are right. VALID WITH FIXES.
- Gap formula (Prop 3.7 with $d_{\Phi_0}=h_{\Phi_0}=d_{\widetilde U}=1$, $h_{\widetilde U}=a_*$; $h_{\Phi_0}=1$ via $f=e_1$). VALID.
- End-of-§4 remark: $X-Q$ is p.b.a. and weird, Prop 5.1 gives $\|X-Q-\Phi_0\|_p\ge\frac12$, so $\|Q\|_p>\delta$. VALID.
  Uniqueness (BNP Cor 6.5, $2\times2$) is not needed, the argument works for every best approximant and every $m,n\ge2$,
  and the invariance of respectability under $X\mapsto X-Q$ holds for all $Q\in H^p$, not only $Q\in H^\infty$ as in BNP's
  Remark (fix 3).

### 3.7 §5: Lemma 5.0 and Proposition 5.1
- Lemma 5.0: with the SVD $B=\sum_j\lambda_jx_jy_j^*$, the chain
  $|\sum\lambda_jy_j^*Ax_j|\le\sum\lambda_j\|Ax_j\|\le\|A\|\sum\lambda_j$ is an equality only if $\|Ax_j\|=\|A\|$ for every $j$
  with $\lambda_j>0$; the maximizing vectors of $A$ together with 0 form the top eigenspace of $A^*A$, which then contains the
  orthonormal $x_1,x_2$. VALID (also for $A=0$).
- Prop 5.1: $Q=0$ is a best approximant; equality in the Hölder chain gives
  $|\operatorname{tr}(\Phi\Psi)|=\|\Phi\|\,\|\Psi\|_{\mathbf S_1}$ a.e.; the $k\times k$ minors of $\Psi$ are in $H^{p'/k}$, so
  $\operatorname{rank}\Psi$ is a.e. constant; it is not 1 (BNP Thm 4.4(iii), needs $\Phi\notin H^p$, true for weird $\Phi$);
  Lemma 5.0 gives $s_0(\Phi)=s_1(\Phi)$ a.e.; Weyl's inequality $|s_j(A)-s_j(B)|\le\|A-B\|$ with $s_0(\Phi_0)=1$, $s_1(\Phi_0)=0$
  gives $\|\Phi-\Phi_0\|\ge\max(|\rho-1|,\rho)\ge\frac12$ a.e. The final sentence is right: a p.b.a. function in $H^p$ is $0$,
  and $\|0-\Phi_0\|_p=1$. VALID; this proves BNP's "easy" relative-interior claim (BNP give no proof) with radius $\frac12$.

### 3.8 §6: Proposition 6.1
- Openness: both maps are 1-Lipschitz ($\|AF\|_{\mathbf S_2}\le\|A\|\,\|F\|_{\mathbf S_2}$). Density: $\|F\|_{\mathbf S_2}$ is the
  Euclidean norm of $\operatorname{vec}F$ and $\Phi F=(I_k\otimes\Phi)\operatorname{vec}F$, so $H^{\{k\}}_\Phi$ is the vector Hankel
  operator $H_{I_k\otimes\Phi}:H^q(\mathbb C^{nk})\to H^2_-(\mathbb C^{nk})$; $V_r(I_k\otimes\Phi)=I_k\otimes V_r\Phi$, so Props 2.3(a),
  3.6, 3.6′ apply verbatim, Prop 3.5 is unchanged, and $\|H^{\{k\}}_\Phi\|\le d_\Phi$ because $\|I_k\otimes A\|=\|A\|$. VALID.
- Order remarks: restricting to $F=\binom{F'}{\mathbf 0}$ gives $\|H^{\{2\}}_{U\oplus\mathbf 0}\|\ge\|\mathbf H_U\|=d_U=1=d_{U\oplus\mathbf 0}$
  (BNP Thm 6.1), and the same for $U\oplus U$ ($d_{U\oplus U}=1$ by $Q=0$ and compression). VALID.

### 3.9 §7: reduction and Proposition 7.1
- Reduction (S2) ⇔ (S2-L): direct. VALID.
- Prop 7.1: $G^*G=\rho^2I$ (Lemma 5.0 and the proof of Prop 5.1); $\rho>0$ a.e. from the equality case of Hölder
  ($\|G\|^p\propto\|\Psi\|_{\mathbf S_1}^{p'}$ with a positive constant, and $\|\Psi\|_{\mathbf S_1}>0$ a.e.); a maximizing vector $F$ of
  $\mathbf H_G$ exists (compactness, or Montel and (F3′) at $p=2$); BNP Thm 6.2(i) with the best approximant 0 gives
  $GF\in H^2_-$, and I checked that Thm 6.2(i) holds at $p=2$ (the same Hölder chain with $\|F\|_\infty$); if
  $\dim\mathcal K_G\le1$ then $\operatorname{rank}F=1$ a.e. and $G$ is respectable by BNP Thm 6.4. Then $x\in\mathcal K_G$,
  $x\ne0$, $x_1(0)=0$ exists; $\mathbb P_-(\Phi_0x)=x_1(0)\bar z\,e_1=0$; $Qx\in H^2$; so $Yx=\mathbb P_+((Y-G)x)$ and
  $(c-\delta)\|x\|_2\le\|Yx\|_2\le\delta\|x\|_2$. VALID. (S2) and the missing lemma (S2-M) are open and correctly tagged.

### 3.10 Special cases and attacks that failed
1. Scalar case, or $\min(m,n)=1$: every $\Phi\notin H^p$ is respectable, so no weird $W$ exists and Theorem A is vacuous;
   Props 3.5–3.7 are consistent there ($d^p$ and $h^p$ decouple with equal values). Corollary B rightly needs $m,n\ge2$.
2. $\Phi\in H^p$ in Theorem A: then $d_{X}=\epsilon d_W$ and $h_X=\epsilon h_W$ exactly (invariance under $H^p$ and Prop 2.3), in
   agreement with Props 3.5–3.6 ($d_\Phi=h_\Phi=0$).
3. $p=2$: $d$ is the $L^2$ distance with the operator norm pointwise (not Hilbert–Schmidt), so the problem is still
   non-Hilbertian. The constructor's $p=2$ branch is complete (3.4, 3.5, 3.9 above).
4. Block-diagonal symbols: the pointwise norm of $\Phi_1\oplus\Phi_2$ is a maximum, not a sum, so block sums do not decouple
   like Möbius-separated profiles. The proof uses only the exact embedding $U\oplus\mathbf 0$ (Lemma 4.2).
5. $\Phi_0$ itself: its best approximants are exactly $Q=\operatorname{diag}(0,Q_{22})$ with $\|Q_{22}(\zeta)\|\le1$ a.e. (equality in
   $1\le\|\Phi_0-Q\|_p$ against $\Theta=\operatorname{diag}(z,\mathbf 0)$ forces $q_{11}=0$, $\|\Phi_0-Q\|\equiv1$, and a norm-one matrix
   with a unimodular $(1,1)$ entry has zero off-diagonal entries in its first row and column). For $2\times2$ the residual
   $\operatorname{diag}(\bar z,-f)$ has equal singular values iff $f$ is inner; these residuals are p.b.a. and unitary-valued but
   respectable (the rank-one dual extremal $\operatorname{diag}(z,0)$ still works) and at pointwise distance 1 from $\Phi_0$.
   So equal singular values do not imply weirdness, consistent with Lemma 5.0 being a one-way implication and with Prop 5.1.
6. Weak versus strong convergence, the order of limits and subsequences in Props 3.6–3.6′, and membership $\Phi g\in L^2$ in
   Prop 2.3(a): all checked above; no hidden uniformity is needed (everything is sequential).

### 3.11 Audit numerics (evidence only; `code_audit/`)
Independent of `code_A/`. All runs at $p=4$ ($q=4$, $p'=\frac43$); single core; total about 25 minutes.
- **Construction of $U$** (`bnp_weird.py`). BNP's $B$ with $\alpha=\frac12+0.3\cos2\theta$, $\beta=0.38z$
  ($\alpha(1-\alpha)-|\beta|^2\ge0.0156$); $B=\Psi^*\Psi$ and $A^2=QQ^*$ by matrix spectral factorization (Cholesky factor of
  the block Toeplitz matrix, Bauer's method); $U=\bar zQ^{-1}A$. Checks: $\|U^*U-I\|_\infty=5\cdot10^{-13}$,
  $\|AU^*-zQ\|_\infty=5\cdot10^{-14}$, $\operatorname{tr}A\equiv1$, $\det\Psi$ and $\det Q$ zero-free in $\overline{\mathbb D}$
  (all roots of modulus $\ge1.2245$).
- **Three optimizers** on a uniform grid of $M$ points with polynomial truncation at degree $K$ (analytic gradients, checked
  against finite differences to relative error $\le6\cdot10^{-10}$):
  `h_asc` = multi-start L-BFGS ascent of $\|\mathbb P_-(Xf)\|_2/\|f\|_q$ over vector polynomials (a lower bound for $h$);
  `d_dual` = ascent of $|\langle X,\Theta\rangle|/\|\Theta\|_{L^{p'}(\mathbf S_1)}$ over $\Theta=\sum_{k=1}^K\Theta_kz^k$ (a lower bound for
  $d$ by (F1)); `d_primal` = $\|X-Q\|_{L^p}$ (operator norm) at a $Q$ obtained by minimizing smoothed Schatten-$k$ objectives,
  $k=8,32,128$ (an upper bound for $d$, not tight to better than a few $10^{-4}$).
- **Sanity.** $d_{\Phi_0}=h_{\Phi_0}=1$; $d_U=1$ (dual, attained at the exact dual extremal $\Theta_U=zQ$); $h_U\approx0.98254$
  (8 starts). Scanning other BNP-type choices of $(\alpha,\beta)$ gave $h_U\in[0.980,0.999]$: these weird functions are only
  mildly weird, so all gaps below are small.
- **Two-profile family** (`run_numerics.py`, `focus_r090.py`): $X_r=V_{-r}\Phi_0+\epsilon V_rU$. Since $V_rV_r=V_s$ up to a
  unimodular constant, with $s=\frac{2r}{1+r^2}$, Möbius invariance gives $d(X_r)=d(\Phi_0+\epsilon V_sU)$ and
  $h(X_r)=h(\Phi_0+\epsilon V_sU)$; so this is Theorem A's family with concentration parameter $s$, sampled at degree
  $K\approx60/(1-r)$ instead of $\sim1/(1-s)$. Predicted limits (Prop 3.7): $d\to(1+\epsilon^4)^{1/4}$,
  $h\to(1+\epsilon^4h_U^4)^{1/4}$.

| $\epsilon$ | $r$ | $s$ | $K$ | $M$ | `d_dual` | `d_primal` | `h_asc` | `d_dual`−`h_asc` |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.50 | 0.80000 | 120 | 1024 | 1.687965 | 1.687976 | 1.687976 | −0.000011 |
| 1 | 0.70 | 0.93960 | 200 | 2048 | 1.512164 | 1.512165 | 1.512165 | −0.000002 |
| 1 | 0.80 | 0.97561 | 300 | 4096 | 1.398167 | 1.398173 | 1.398173 | −0.000005 |
| 1 | 0.90 | 0.99448 | 600 | 8192 | 1.283742 | 1.284113 | 1.283547 | **+0.000194** |
| 1 | 0.95 | 0.99869 | 1200 | 16384 | 1.232425 | 1.233125 | 1.229388 | **+0.003037** |
| 1 | limit | 1 | | | 1.189207 | | 1.178960 | 0.010247 |
| 2 | 0.90 | 0.99448 | 600 | 8192 | 2.107357 | 2.109664 | 2.092226 | **+0.015131** |
| 2 | limit | 1 | | | 2.030543 | | 1.997220 | 0.033323 |

- **Reading.** $d$ and $h$ decrease toward the predicted limits, slowly, as expected from the overlap of the two profiles
  (heuristically of order $(1-s)^{1/4}$ for $p=4$). Up to $s\approx0.976$ the family is respectable within the solver tolerance ($d=h$
  to $10^{-5}$; the dual sits $\sim10^{-5}$ below the ascent, which sets the tolerance scale). From $s\approx0.995$ on, the
  certified lower bound `d_dual` exceeds the best ascent value of $h$, and the gap grows toward the predicted limit gap:
  $1.9\cdot10^{-4}$ at $s=0.9945$, $3.0\cdot10^{-3}$ at $s=0.9987$ (limit $0.0102$); for $\epsilon=2$, $0.015$ (limit $0.033$).
  At $s=0.9945$, `focus_r090.py` ran 16 starts (pure profiles, mixtures with relative phases $0,\frac\pi2,\pi,\frac{3\pi}2$,
  random), up to 10000 iterations each, at degrees $K=600$ and $K=900$: every start returned $h=1.283547$, while
  `d_dual`$=1.283742$ at both degrees. This is the respectable-to-weird transition that Theorem A predicts, with the limits
  of Prop 3.7.
- **What the numerics do not show.** `h_asc` is a lower bound from a non-convex ascent, so $h<d$ is supported by multi-start
  agreement and stability in $K$, not certified; quadrature and truncation errors are not rigorously bounded; and nothing
  at finite $s$ proves the asymptotic statements. The numerics are consistent with Theorem A and Props 3.5–3.7 and found no
  counterexample to Prop 3.6 (no `h_asc` above `d_primal`, no sign that the ascent can beat the two-profile bound).

## 4. Literature
Searches done on 2026-12-07 (raw outputs kept outside the repository):
1. OpenAlex, works citing BNP (`W2082204263`, `filter=cites:`): 7 records = 6 distinct works.
   - Condori 2009, "On the sum of superoptimal singular values" (JFA; arXiv:0810.3425).
   - Bessonov 2013, "Analytic approximation in $L^p$ and coinvariant subspaces of the Hardy space" (JAT; arXiv:1301.7209).
   - Tan–Qian–Chen 2015, "New aspects of Beurling–Lax shift invariant subspaces" (Appl. Math. Comput.).
   - Abakumov–Fedorovskiy 2018, "Analytic balayage of measures, Carathéodory domains, and badly approximable functions in
     $L^p$" (C. R. Math.); Fedorovskiy 2018, "Carathéodory sets and analytic balayage of measures" (Sb. Math., Russian and
     English records).
   - Chiotis–Lykova–Young 2021, "Exterior products of operators and superoptimal analytic approximation" (Trans. LMS;
     arXiv:2004.06415).
2. A second, independent citation database (citations of arXiv:0805.4366): 6, the same works.
3. Full texts of the citing works on arXiv (0810.3425, 1301.7209, 2004.06415) searched for "respectable", "weird",
   "interior", "dense": none addresses density of weird functions or the interior of the respectable set; Chiotis–Lykova–Young
   only recall BNP's dichotomy. The other citing works treat scalar problems or unrelated topics.
4. OpenAlex full-text phrase search: "weird matrix function(s)": only BNP; "respectable matrix function(s)": BNP and
   Chiotis–Lykova–Young.
5. OpenAlex relevance search: "badly approximable matrix functions Lp", "analytic approximation matrix functions Lp Hankel",
   "superoptimal approximation Lp matrix functions", "p-badly approximable", "Hankel operator Hq H2 matrix symbol distance
   Lp": nothing relevant beyond the works above.
6. arXiv API: `all:"respectable matrix"`, `all:"weird matrix"` (only BNP), `respectable AND Hankel`, `"badly approximable"
   AND matrix AND Hankel` (Peller–Treil 2003, BNP, Condori 2008), `au:Baratchart AND Hankel`, `au:Nazarov AND au:Peller` (BNP and
   six papers on functions of perturbed operators), `au:Peller AND approximation AND matrix` (BNP and earlier work on $L^\infty$
   and superoptimal approximation, all before 2008), `au:Condori` (superoptimal singular values, thematic factorizations,
   an index formula, maximum principles 2019), `au:Bessonov AND Hankel`, `au:Lykova AND superoptimal`,
   `superoptimal AND approximation`, `Hankel AND "concentration compactness"` (0 hits), `Hankel AND Mobius AND compactness`
   (0 hits), `"analytic approximation" AND "L^p" AND matrix` (only BNP).
7. General web search (two phrasings): only BNP and unrelated items (e.g. a 2026 thesis on Hankel operators on Hardy and
   Paley–Wiener spaces and Möbius distortion, which does not mention weird or respectable functions).

Verdict: **NEW AS FAR AS WE CAN TELL** for the density of weird functions and the empty interior of the respectable set (C2),
and for C3 (decoupling asymptotics), C4 (radius $\frac12$), C5 and C7. **The question of the BNP Remark was open in the
literature** before this work. The ingredients are classical (the weighted composition operators $V^{1/t}_r$ are the standard
isometries of $H^t$; compactness of $H_\Phi:H^q\to H^2_-$ is BNP Lemma 4.1), but their combination into a two-profile
decoupling for this problem was not found in the literature.

## 5. Required fixes (all minor, fully specified)

**Fix 1 (NOTE C1; constructor_A §2).** Either replace "for a disc automorphism $\phi$" by "for
$\phi_r(z)=\frac{z-r}{1-rz}$, $r\in(-1,1)$", or add after Prop 2.3: "Every disc automorphism is
$\psi(z)=\lambda\phi_a(z)=\lambda\mu\,\phi_r(\bar\mu z)$ with $a=r\mu$, $r=|a|$, $|\lambda|=|\mu|=1$. Rotations
$F\mapsto F(\bar\mu\,\cdot)$ and multiplication by unimodular constants preserve $L^t$, $H^t$, $H^{t}_0$, $\mathbb P_-$ and the
pairing, so (a)–(d) hold for $V^s_\psi F:=(F\circ\psi)(\psi')^s$ with any analytic branch of $(\psi')^s$ (two branches differ by
a unimodular constant)." Nothing else in the proofs uses general automorphisms.

**Fix 2 (Corollary 4.3(ii) and Corollary B in §0).** Replace "(it is nowhere dense, since it is closed in $L^p\setminus H^p$ and
$H^p$ is nowhere dense)" by "(it is nowhere dense: $\mathcal R_p\cup H^p=\{\Phi:\|H_\Phi\|=d_\Phi\}$ is the complement of the
open dense set of weird functions, hence closed with empty interior)".

**Fix 3 (end of §4, "What the weird perturbation does to the best approximant").** Replace "and $Q$ its best approximant
(unique, BNP Cor. 6.5)" by "and $Q$ any best approximant", and "(BNP §5 Remark)" by "($H_{X-Q}=H_X$ and $d_{X-Q}=d_X$ for every
$Q\in H^p$)". Optionally note that the statement holds for $m\times n$ as well, since Prop 5.1 does.

Optional (no change required): in NOTE §3, Thm 5.4 bullet, add "at $p=2$ the maximizing vector comes from Montel's theorem and
(F3′), see constructor_A (F4)". Per ROLES.md, the [proved, unaudited] tags may become [proved] only after the blind
reconstruction is also recorded in `AUDIT.md`.
