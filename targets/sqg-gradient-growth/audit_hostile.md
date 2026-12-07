STATUS (2026-12-07 22:39 UTC, v1.2, audit complete): hostile audit with literature check of `constructor_A.md` v1.0 and `code_A/`.
No fatal error found. 20 audited items: 17 VALID, 3 VALID WITH FIXES (F7, Theorem 1, Theorem 2), 0 INVALID. Theorem 1 ($G_{\mathbb T}\to\infty$) is
valid, but its one non-classical input is the 2 Dec 2026 correction (arXiv v3, unrefereed) of Drivas–Elgindi–Jeong, which (F7) must cite.
Literature: no lower bound $G>1$ found anywhere; T1, T3/T3$'$, P6.1/C6.3 new as far as we can tell (elementary given their inputs);
Lemma 2.3 known (Wu 1997); Theorem 2 known in substance (Constantin–Vicol 2012).

# Hostile audit — target sqg-gradient-growth (P039-Q2, problem N165)

Audited: `constructor_A.md` v1.0 (its STATUS line: 2026-12-07 21:22 UTC) and `code_A/` (files dated 19:15–21:12 UTC). Context: `NOTE.md` v1.3,
`targets/ROLES.md`. Notation as in `NOTE.md` §2: $u=\nabla^\perp\Lambda^{-1}\theta=(-R_2\theta,R_1\theta)$, (SQG$_1$) $\theta_t+u\cdot\nabla\theta+\Lambda\theta=0$.

Method. Every [claimed] statement and every fact of §1 was read line by line. All constants were recomputed by hand and by quadrature.
The $t=0^+$ formula of Theorem 3 was rederived and recomputed two independent ways, and five growth ratios of §7 were recomputed with code
written for this audit (`code_audit/`, numpy/mpmath, single thread). The constructor's two check scripts were rerun. Cited theorems were read in the
arXiv sources (downloaded to /tmp only): Kiselev–Nazarov–Volberg (via `NOTE.md`), Choi, Constantin–Vicol, Drivas–Elgindi–Jeong v3, Jeong–Kim,
Córdoba–Martínez-Zoroa, Guo–Luo, He–Kiselev, Kiselev–Nazarov 2012.

## 0. Short answers
1. **Fatal errors: none.** Every inequality, limit, quantifier and constant in §§2–6 checks. The only substantive issue is external: the
   citation (F7), on which Theorem 1 rests, is out of date (§2.1 below).
2. **Drivas–Elgindi–Jeong (DEJ), exact status.** The published Theorem 3.10 (arXiv v2) says: for $\alpha\ge\frac12$, if $\omega_0$ is odd in $y$ on
   $\mathbb T^2$, sufficiently $L^2$-close to $\sin y$, with two distinct level sets in $[-\pi,\pi]\times[0,\pi]$ of different values enclosing areas
   close to $2\pi^2$, then the solution "either becomes singular in finite time or ... $\|\nabla\omega(t)\|_{L^1}\ge ct$ as $t\to\infty$". Its proof
   uses the global twisting theorem. arXiv **v3 (2 Dec 2026, 19:24 UTC)** adds an appendix "Correction": Theorem 1.1 (and Theorem 2.5) are
   false as stated (explicit counterexample), and Theorem 2.2 is of unknown truth. Its opening paragraph says the applications in the paper "are
   unchanged". For Theorem 3.10 specifically it says that the original proof goes through near
   $\sin x\sin y$ for odd-odd perturbations centrally symmetric about $(\frac\pi2,\frac\pi2)$, and it gives a new proof, by winding around a fixed
   point, of an **existential** statement near $\sin x_2$: *there exist $\omega_0\in C^\infty(\mathbb T^2)$ arbitrarily close to $\sin x_2$ in $L^2$
   whose SQG solution either blows up in finite time, or satisfies $\|\nabla\omega(t)\|_{L^1(\mathbb T^2)}\ge c_0t$ for all $t\ge0$.*
   **In what sense this gives unbounded growth.** If the solution blows up at $T^*<\infty$, the CMT criterion (F5) gives
   $\sup_{t<T^*}\|\nabla\omega(t)\|_\infty=\infty$. If it is global, $\|\nabla\omega(t)\|_\infty\ge c_0t/(4\pi^2)\to\infty$. In both cases, for every
   $K$ there is a finite $S<T^*$ such that the solution is $C^\infty$ on $[0,S]$ and $\|\nabla\omega(S)\|_\infty\ge K\|\nabla\omega_0\|_\infty$. So the
   growth is a supremum over finite times of smooth solutions, which is exactly what Proposition 2.1 consumes. There is no rate, no explicit $S_K$,
   and no control of $\int_0^{S_K}\|\nabla\omega\|_\infty$ or of $\nabla^2\omega$.
3. **Literature.** No lower bound beyond $G\ge1$ is in the literature as far as we can tell. Both source papers state the sharpness question as
   open (Kiselev–Nazarov–Volberg after (1.2); Choi, at the end of his proof of Main Theorem 2: he does not know how to reach
   $C\exp(C\|\theta_0\|_\infty)$). Closest
   results: Guo–Luo (H$^1$ norm inflation for critical SQG from large data, no $L^\infty$-gradient statement), and inviscid small-scale creation
   (DEJ; He–Kiselev $C^2$; Kiselev–Nazarov $H^s$; Jeong–Kim $H^2$, with $W^{1,\infty}$ only sketched; Córdoba–Martínez-Zoroa $C^k$, $k\ge2$).

## 1. Verdict table

| # | claim (constructor's numbering) | verdict | fix (numbers refer to §5) |
|---|---|---|---|
| F1 | global smooth solutions: KNV ($\mathbb T^2$), Choi Main Thm 2 ($\mathbb R^2$); viscosity $\varepsilon$ by rescaling | VALID | optional precision (fix 5a) |
| F2 | maximum principle, one-sided, every $\varepsilon\ge0$ | VALID | optional precision (fix 5b) |
| F3 | real-space formulas for $\Lambda$, $R_j$; Fejér-mean justification (§3) | VALID | — |
| F4 | Kato–Ponce commutator and product estimates on $\mathbb T^d$; Sobolev | VALID | optional precision (fix 5c) |
| F5 | inviscid $H^r$ well-posedness; CMT blow-up criterion | VALID | — |
| F6 | Danskin-type lemma | VALID | — |
| F7 | DEJ Thm 3.10 (published version) provides the inviscid input | VALID WITH FIXES | fix 1: cite the v3 correction, its data class and its existential statement |
| P2.1 | vanishing-viscosity transfer, $\mathbb T^2$ and $\mathbb R^2$ | VALID | — |
| L2.2 | $H^s$ vanishing viscosity, rate $\varepsilon ASe^{C_sAS}$ | VALID | — |
| L2.3 | $L^2$ vanishing viscosity, rate $\varepsilon SPe^L$ | VALID (KNOWN: Wu 1997, Thm 2.3) | fix 3 (credit) |
| L2.4 | $L^2$-closeness gives a Lipschitz lower bound, $\kappa_0=\sqrt{6/\pi}$ | VALID | — |
| T1 | $\lim_{M\to\infty}G_{\mathbb T}(M)=\infty$ | VALID WITH FIXES | fix 1; record the dependence on the unrefereed correction |
| T2 | $\|\nabla\theta(t)\|_\infty$ non-increasing if $\frac12\mathrm{osc}\,\theta_0\le m_0$; constants $c_D,\alpha_1,\alpha_2,m_0$ | VALID WITH FIXES | fix 2 ($m_0\approx0.06084$ in §8), fix 4 (credit) |
| L4.1 | first-order criterion: $\frac{d}{dt}\log\lvert\nabla\theta(x_0,t)\rvert=\lambda Q-B$ at $t=0$ | VALID | — |
| T3 | exact right derivative $\frac M8-\frac43$; threshold $\frac{32}3$ | VALID | — |
| T3$'$ | $G_{\mathbb R}(M)>1$ for $M>\frac{32}3$ (cut-off datum) | VALID | — |
| P5.1 | $\mathbb R^2$ versions; $G_{\mathbb R}\to\infty$ conditional on (E$_{\mathbb R}$) | VALID (correctly conditional) | — |
| P6.1 | explicit conditional threshold $M_K$ | VALID | — |
| C6.3 | two-sided Type-I inviscid blow-up $\Rightarrow G_{\mathbb T}\ge cM^{1/(C_*+2q-2)}$ | VALID | optional precision (fix 5d) |
| L6.2 | separatrix identity; passive-scalar bound; "Mechanism A fails" | VALID (identity and bound); the failure paragraph is heuristic and tagged so | — |
| §7 | numerics | evidence only; reproduced (§3) | — |

## 2. Detailed checks

### 2.1 Standard facts (§1)
- **(F1).** KNV Theorem as quoted in `NOTE.md` §1 (checked there). Choi, Main Theorem 2 (arXiv:2112.06416, read in the source): for
  $\theta_0\in\mathcal S(\mathbb R^2)$ a unique global smooth solution with $\|\nabla\theta\|_{L^\infty_{t,x}}\le C\|\nabla\theta_0\|_\infty\exp(C\|\theta_0\|_\infty^\gamma)$
  for any $\gamma>1$. The class $C([0,T];H^r)\cap C^1([0,T];H^{r-1})$ is not written in Choi's statement; it follows from $H^r$ local
  well-posedness plus the BKM/CMT-type continuation criterion, given the uniform bound on $\|\nabla\theta\|_\infty$. The rescaling to viscosity
  $\varepsilon$ is correct: $\theta^{(c)}(x,t)=c\,\Theta^{1/c}(x,ct)$ gives $\partial_t\theta^{(c)}=c^2\partial_s\Theta$, $u^{(c)}\cdot\nabla\theta^{(c)}=c^2U\cdot\nabla\Theta$,
  $\Lambda\theta^{(c)}=c^2\cdot c^{-1}\Lambda\Theta$.
- **(F2).** Correct. The one-sided statement used ($\max\theta\downarrow$, $\min\theta\uparrow$ for $\varepsilon\ge0$) is a one-line consequence of
  (F6) and (F3): at a maximum point $\bar x$ of $\theta(\cdot,t)$, $u\cdot\nabla\theta=0$ and $\Lambda\theta(\bar x)\ge0$. (The cited paper of
  Córdoba–Córdoba was not re-read for this audit.)
- **(F3).** Correct: for bounded $C^2$ functions the $\Lambda$ integral converges as a principal value (absolutely after symmetrisation in
  $\pm y$); the $\lim_L$ in the Riesz formula is needed and present for periodic $f$. The Fejér-mean justification in §3 is correct. The Fejér kernel is positive, so $\frac12\mathrm{osc}\,\theta_N\le m$.
  $D[\cdot](x_0)$ passes to the limit by dominated convergence (integrand $\le\|\nabla^2\theta\|_\infty^2|y|^{-1}$ near $0$, $\le4\|\nabla\theta\|_\infty^2|y|^{-3}$ at infinity).
  The two pointwise bounds of §3 do not use maximality of $x_0$, so they may be applied to $\theta_N$ at the fixed $x_0$.
- **(F4), (F5).** Correct and standard. The CMT local theory and blow-up criterion are also quoted as Proposition 2.1 in J. Wu, Indiana Univ.
  Math. J. 46 (1997).
- **(F6).** Proof checked. The subsequence argument uses uniform continuity of $\partial_tF$ on $K\times[0,T]$. The monotonicity of a continuous
  function with $D^+N\le0$ is the standard Dini lemma.
- **(F7). Out of date.** See §0 item 2 for the statements. Quoted facts from v3 (appendix "Correction", subsection "Winding around a fixed point and
  gradient growth for SQG"):
  - Equation $\partial_t\omega+u\cdot\nabla\omega=0$, $u=\nabla^\perp\psi$, $\psi=-(-\Delta)^{-1/2}\omega$, so $u=-\nabla^\perp\Lambda^{-1}\omega$. Hence
    $\theta:=-\omega$ solves the `NOTE.md` convention; if the two papers' $\nabla^\perp$ differ, compose with $x_2\mapsto-x_2$ (`NOTE.md` §2).
    $|\nabla\theta|=|\nabla\omega|$, so nothing changes.
  - Data class used in the proof: odd in $x_2$; $\|\omega_0\|_\infty\le2$; $\|\omega_0-\sin x_2\|_{L^2(D)}<\varepsilon$ with $D=\mathbb T\times[0,\pi]$;
    $\omega_0\in C^\infty$, vanishing near $(\{0\}\cup\{\pm\pi\})\times[0,\pi]$; "even symmetric (in the sense of $\mathbb T^2$)" around
    $(0,\frac\pi2),(\pm\frac\pi2,\frac\pi2)$, which is preserved and makes these points fixed by the flow;
    a simple closed curve $\gamma\subset[-\pi,0]\times[0,\pi]$ with $\omega_0|_\gamma=1$ enclosing area $>\pi^2-\delta$. The source says that such data
    exist ("not difficult to see"). We agree: take $\sin x_2$ plus a smooth odd, symmetric "wall" of width $\ll\varepsilon^2$ raising $\omega_0$ to $1$
    along a curve near the boundary of $[-\pi,0]\times[0,\pi]$. This is small in $L^2$ and keeps $|\omega_0|\le2$.
  - "Singular" means: no global smooth solution. The proof starts "We assume that there is a global in time smooth solution". By (F5) this is
    $T^*<\infty$ for the $H^r$ solution, for every $r>2$.
  - Conclusion "for all $t\ge0$" (not "for all large $t$").
  - Soundness: we checked the Eulerian winding identity $W[\psi](T)-W(0)=\int_0^T\bigl(-\psi(t,x^*)+\frac1{2\pi}\int_{\partial\mathbb A}\psi\frac{(x-x^*)\cdot n}{|x-x^*|^2}d\sigma\bigr)dt$
    (Green's identity with $\Delta\log|x|=2\pi\delta$). We also checked the $L^2$-stability, $L^4$-interpolation and Morrey steps giving
    $W[\psi](T)\ge T/2$. The final topological counting step (linear growth of alternating intersections) is only sketched in the source, and we did
    not verify it in full. This is the only non-classical, non-elementary input of Theorem 1.

### 2.2 §2: Proposition 2.1, Lemmas 2.2–2.4, Theorem 1
- **Rescaling and monotonicity of $G$.** The ratio of $\theta^{(c)}$ at $t=S/c$ equals $\|\nabla\Theta^{1/c}(S)\|_\infty/\|\nabla\Theta_0\|_\infty$ and
  $\|\theta^{(c)}(0)\|_\infty=c\|\Theta_0\|_\infty$. Since $G$ is non-decreasing, the limit exists in $[1,\infty]$, and passing to the limit along
  $M=c\|\Theta_0\|_\infty$ is legitimate.
- **Lemma 2.2.** The equation for $w$ is correct:
  $U^\varepsilon\cdot\nabla\Theta^\varepsilon-U\cdot\nabla\Theta=U^\varepsilon\cdot\nabla w+W\cdot\nabla\Theta$ and $\varepsilon\Lambda\Theta^\varepsilon=\varepsilon\Lambda w+\varepsilon\Lambda\Theta$.
  (i) uses $\langle U^\varepsilon\cdot\nabla J^sw,J^sw\rangle=0$ and the commutator estimate with $f=U^\varepsilon_j$, $g=\partial_jw$. (ii) is the product
  estimate with $f=W_j$, $g=\partial_j\Theta$. (iii) is correct. The $\delta$-regularisation, the continuity argument and the renaming of $C_s$ are
  correct. The time regularity needed for $y^2\in C^1$ holds by (F1) and (F5).
- **Lemma 2.3.** Correct: $\|W\|_{L^2}\le\|w\|_{L^2}$, $|\langle\Lambda\Theta,w\rangle|\le\|\nabla\Theta\|_{L^2}\|w\|_{L^2}$, Gronwall, then $\delta\to0$; also
  $P\le|\mathbb T^2|^{1/2}\max\|\nabla\Theta\|_\infty=2\pi\max\|\nabla\Theta\|_\infty$. KNOWN: J. Wu, Indiana Univ. Math. J. 46 (1997), 1113–1124,
  Theorem 2.3 ($H^k$ data, $k\ge3$; $\|\vartheta_{QG}(t)-\vartheta_{DQG}(t)\|_{L^2}\le C\kappa$ for $t<T^*$, on $\mathbb R^2$ or $\mathbb T^2$, for
  dissipation $\kappa\Lambda^{2\alpha}$ with $0\le\alpha\le1$). Wu's proof is the same energy estimate with $\|\nabla\vartheta_{QG}\|_\infty$; the constructor's
  version only makes the constant explicit. Wu's Proposition 2.1 also quotes the CMT local theory and blow-up criterion.
- **Lemma 2.4.** Constants recomputed: $\int\chi_0=1$, $\|\nabla\chi_0\|_{L^2}^2=\frac{288}\pi\int_0^1\rho^3(1-\rho^2)^2d\rho=\frac{12}\pi$,
  $\|\partial_e\chi_0\|^2=\frac6\pi$, and $\|\partial_e\chi\|_{L^2}=\kappa_0r^{-2}$ by scaling. Further, $\partial_eh\ge F-rH$ on $B_r(x^*)$ because $H$
  bounds the operator norm of $\nabla^2h$, and $r\le\pi$ makes $B_r(x^*)$ embed in $\mathbb T^2$. Optimising $F-rH-\kappa_0\delta r^{-2}$ gives
  $r=(2\kappa_0\delta/H)^{1/3}$ and loss $\frac32rH=(\frac{27}4\kappa_0\delta H^2)^{1/3}$. Correct.
- **Both proofs of Proposition 2.1** are correct (first proof: $H^3\subset W^{1,\infty}$ in dimension 2). The $\mathbb R^2$ versions hold
  verbatim: $\Theta^{1/c}\in C([0,S];H^r)$ by Choi plus rescaling, and the pairing identities hold in $H^r(\mathbb R^2)$.
  **Norms and uniformity.**
  - Passing $\|\nabla\cdot\|_\infty$ to the limit needs only a lower bound, $\liminf_{\varepsilon\to0}\|\nabla\Theta^\varepsilon(S)\|_\infty\ge\|\nabla\Theta(S)\|_\infty$.
    Route 1 gives it from $H^3$ convergence. Route 2 gives it from $L^2$ convergence, using the $C^2$ norm of the inviscid limit only, with no
    bound on $\Theta^\varepsilon$ beyond (F1).
  - All constants ($A$, $S$, $L$, $P$, $\|\nabla^2\Theta(S)\|_\infty$) depend only on the inviscid solution on $[0,S]$, not on $\varepsilon$.
  - The viscous solutions exist globally by (F1), so no lifespan issue arises.
- **Theorem 1.** The quantifiers are right: for each $K$ an $S=S(K)<T^*$, then Proposition 2.1. $\|\nabla\Theta\|_\infty\ge|\mathbb T^2|^{-1}\|\nabla\Theta\|_{L^1}$
  is right. The proof is valid given (F7) in its v3 form; the published statement alone is not a safe citation any more. Remark (1)
  ($\lim G\ge\mathcal G_{\rm inv}$) and Remark (3) are correct. **Robustness.** Theorem 1 needs only *finite but arbitrarily large* inviscid ratios
  for smooth data, so two further inputs would also suffice: the original twisting route near $\sin x\sin y$ that v3 says survives, and
  Jeong–Kim's $W^{1,\infty}$ norm inflation (their Remark after Main Theorems A–B and the remark after the nonexistence proof, sketched only).

### 2.3 Theorem 2 (§3)
- **Step 0.** $\partial_k(u\cdot\nabla\theta)=u\cdot\nabla g_k+\sum_j\partial_ku_jg_j$. At a maximum of $|g|^2$ this gives
  $\partial_t\frac12|g|^2=-F^2\,e\cdot\partial_eu-\sum_kg_k\Lambda g_k$, with $e\cdot\partial_eu=\sum_{jk}e_je_k\partial_ku_j$. The identity
  $h\Lambda h-\frac12\Lambda h^2=\frac12D[h]$, $\Lambda|g|^2(x_0)\ge0$ and $D[g]\ge D[f]$ are correct, so (3.1) holds.
- **Step 1.** We recomputed $\int\psi_R=2\pi\ln2/R$ and $\|\nabla\psi_R\|_{L^1}=2\pi(\frac16+\frac1{24}+\frac38)R^{-2}=\frac{7\pi}{6R^2}$ (sign change of $\psi_R'$ at
  $\frac32R$). The integration by parts is legitimate ($\int\partial_e\psi_R=0$; boundary terms $O(mL^{-2})$). The maximiser is $R=\frac{7m}{3F\ln2}$,
  with value $D\ge\frac{3(\ln2)^2}{14}F^3/m$. So $c_D=0.1029542173$; quadrature agrees to 12 digits.
- **Step 2.** We checked $e\cdot\partial_eu=-e^\perp\cdot(R_1f,R_2f)=\frac1{2\pi}\int\kappa f(x_0-y)dy$ with $\kappa=e^\perp\cdot y/|y|^3$. Near part:
  $\int\kappa^2\chi^2|y|^3=\frac43\pi\rho$, which gives $\alpha_1=\sqrt{2/3}$. Far part: $|\partial_e\kappa|=\frac32|\sin2\phi||y|^{-3}$ with angular integral $6$;
  the cut-off term contributes $4\ln2/\rho$; total $10\ln2/\rho$, which gives $\alpha_2=5\ln2/\pi$. The insertion of $c_0$ is legitimate:
  $\int_{|y|=L}\kappa\,(e\cdot n)\,d\sigma=0$ by symmetry.
- **Step 3.** AM–GM, then the choice $\rho=(\alpha_2m)^{1/2}/(\alpha_1F)$, gives $2\alpha_1\sqrt{\alpha_2m}F^3-\frac{c_D}{4m}F^3$. The bracket is $\le0$ iff
  $m^{3/2}\le c_D/(8\alpha_1\sqrt{\alpha_2})$, i.e. $m\le m_0=0.0608393630$ (exact arithmetic and quadrature). **§8 prints $0.06085$; the value is $0.06084$.**
- **Monotonicity.** Correct on $\mathbb T^2$ via (F6). On $\mathbb R^2$ the compactness in $H^r$ ($r>1$) gives uniformly small tails, so the maxima
  stay in a fixed ball while $N\ge N_*>0$.
- **Known in substance.** Constantin–Vicol (GAFA 22 (2012)), Theorem 3.2 ("From only small shocks to regularity") and its proof give
  $|\nabla\theta(t)|\le\max\{\|\nabla\theta_0\|_\infty,C_*\}$ with $C_*=4c_4\|\theta_0\|_\infty^2/(c_1L)$, under the uniform OSS$_{\delta_0}$ property at
  length $L$, with $\delta_0=c_1/(2c_5\|\theta_0\|_\infty^2)$. If $\mathrm{osc}\,\theta_0\le\delta_0$, the maximum principle gives OSS$_{\delta_0}$ for
  every $L$; letting $L\to\infty$ gives $\|\nabla\theta(t)\|_\infty\le\|\nabla\theta_0\|_\infty$ for small $\|\theta_0\|_\infty$ (non-explicit constants).
  Their introduction also says that at the critical exponent the nonlinear maximum principle "readily proves the global regularity of solutions with
  small $L^\infty$ norms". The constructor's version adds explicit constants and the one-sided normalisation by $\frac12\mathrm{osc}$. That is new as
  far as we can tell, but immaterial.

### 2.4 Lemma 4.1, Theorem 3, Theorem 3$'$ (§4)
- **Lemma 4.1** follows from Step 0 at $t=0$ with $g_0=\lambda\nabla\varphi$, $u(0)=\lambda u[\varphi]$. Remark (2) is correct: (F6) bounds the upper
  right Dini derivative by the maximum over maximisers, and the trivial converse bounds the lower one, so the right derivative exists.
- **Separable formulas** were checked: $u[\varphi]=(\mathcal F'(x_2),\mathcal F'(x_1))$, $\mathcal F''=-|\partial|f$, $e\cdot\partial_eu=e_1e_2(\partial_2u_1+\partial_1u_2)$,
  and $\nabla\varphi\cdot\Lambda\nabla\varphi=f'(a)|\partial|f'(a)+f'(b)|\partial|f'(b)$.
- **Theorem 3, every number rechecked.**
  - $f=\frac14+s-\frac{s^2}2$ with $s=\sin x$, so $\max\varphi=-\min\varphi=2$ and $\|\theta_0\|_\infty=M$.
  - $f'^2=(1+s)(1-s)^3$ is uniquely maximal at $s=-\frac12$, with $F_1^2=\frac{27}{16}$. The maximum points of $|\nabla\varphi|$ are exactly the four
    points $\{-\frac\pi6,\frac{7\pi}6\}^2$, and $F_\varphi^2=\frac{27}8$.
  - At the diagonal points, $\nabla u[\varphi]=\frac14\begin{pmatrix}0&1\\1&0\end{pmatrix}$, a pure strain whose compressing axis $(1,-1)$ is
    parallel to $e$. So $Q=\frac14$. At the mixed points $Q=-\frac14$.
  - $\Lambda\nabla\varphi=(\sqrt3,-\sqrt3)$ at $(-\frac\pi6,-\frac\pi6)$, $\nabla\varphi\cdot\Lambda\nabla\varphi=\frac92$, and $B=\frac43$ at all four points.
  - With $\lambda=\frac M2$ the rates are $\frac M8-\frac43$ (diagonal) and $-\frac M8-\frac43$ (mixed), so the right derivative is $\frac M8-\frac43$ and
    the threshold is $\frac{32}3$.
  - The constructor's $M_1(c)$ formula reproduces $M_1(\frac14)=\frac{32}3$ and a minimum $10.5824$ at $c\approx0.289$ (our code). The "$M_c\le4.4$"
    is tagged [numerical] and is not used.
- **Theorem 3$'$.**
  - (a) Glaeser for $\zeta_R$ gives $|\nabla\zeta_R|^2\le2ZR^{-2}\zeta_R$. The maxima are nondegenerate: $(f'^2)''(\xi)=2f'f'''=-\frac{27}4$. Also
    $\varphi(z)=0$ at all four maximum points, since $f(\xi)=f(\xi'')=-\frac38$. The three cases ($\eta\le\frac12$; far; near, maximised over $r$)
    are correct for $R\ge R_0$.
  - (b) $\delta_R=-\zeta_R\varphi$ vanishes on $\bar B_R$. The integration by parts has no boundary term at $|y|=R'$ and an $O(L^{-1})$ term at $|y|=L$.
    The bounds $O(1/R)$ for both $Q_R$ and $B_R$ are correct; the $\Lambda$ part follows from $\partial_k\delta_R(x_0)=0$.
  - (c) Lemma 4.1 on $\mathbb R^2$ needs only that $x_0$ is *a* maximum point. This holds.

### 2.5 §5
Proposition 5.1 is correctly stated as conditional on (E$_{\mathbb R}$), and the three routes are tagged [open]. We checked that no published
result supplies (E$_{\mathbb R}$):
- Córdoba–Martínez-Zoroa (arXiv:2107.07463) prove $C^k$ strong ill-posedness only for $k\ge2$.
- Jeong–Kim treat the $W^{1,\infty}$ endpoint only by sketch. Their remark says "Later, we shall sketch the proof in the endpoint case $p=\infty$.
  Moreover, the domain $\mathbb T^2$ can be replaced with $\mathbb R^2$". The remark after their nonexistence proof treats $W^{1,\infty}$ in a few lines.
- A Nov 2026 preprint (arXiv:2611.34893) proves $W^{k,1}(\mathbb R^2)$ ill-posedness, $k\ge3$, which is not Lipschitz.
- Elgindi–Masmoudi's $W^{1,\infty}$ ill-posedness, as quoted by Jeong–Kim, is near steady states and gives no large ratio.

The constructor's description of route (i) is accurate.

### 2.6 §6
- **Proposition 6.1.** Correct:
  - $\delta=\varepsilon S_KP_Ke^{L_K}$ from Lemma 2.3.
  - $(\frac{27}4\kappa_0\delta H_K^2)^{1/3}\le Ka_K$ iff $c\ge M_K$.
  - $r\le\frac23Ka_K/H_K\le\frac{2\pi}3$, using a zero of each mean-zero $\partial_j\Theta_K(S_K)$ within torus distance $\pi\sqrt2$, so that
    $|\nabla\Theta(x)|\le2\pi H_K$.
  - Lemma 2.4 then gives a ratio $\ge K$ at $t=S_K/c$ for every $c\ge M_K$.
- **Corollary 6.3.** Correct. For $K$ large, the first hitting time $S_K$ of the level $2Ka$ exists and lies in the Type-I window, because
  $\sup_{[0,T^*-\eta]}\|\nabla\Theta\|_\infty<\infty$; the source leaves this implicit. Then:
  - $\tau\ge c_*/(2Ka)$, $L_K\le C_0'+C_*\log K$, $H_K\le C_*(2Ka/c_*)^q$;
  - $P_K\le2\pi\cdot2Ka$, because $\|\nabla\Theta\|_\infty<2Ka$ before $S_K$;
  - $M_K\le C(Ka)^{1+C_*+2q-3}$.
  The positivity remark (an exponent $\le0$ would force $G(M)=\infty$ at a fixed $M$, contradicting KNV) is correct.
- **Lemma 6.2.** Correct:
  - Oddness in $x_1$ is preserved, and $u_1$ is odd and $u_2$ even in $x_1$.
  - On the axis, $\frac{d}{ds}\partial_1\theta=-\partial_1u_1\partial_1\theta=\partial_2u_2\partial_1\theta$.
  - The ratio $\partial_1\theta/u_2$ solves the linear ODE $(\cdot)'=-(\cdot)\,\partial_su_2/u_2$, which gives the identity.
  - In the passive steady case the axis flow maps $(0,\pi)$ onto itself, so the sup bound follows.
  The "Consequence for Mechanism A" paragraph is heuristic (frozen background) and is correctly tagged [failed as stated], not claimed. The
  heuristic rate discussion is untagged prose, not claims. Lemma Q is precisely stated.

### 2.7 Attempts to break (all failed)
- Mixed versus diagonal maximum points: the mixed points have the *opposite* sign of $Q$, and Remark (2) correctly takes the maximum.
- $M=\frac{32}3$ exactly: the rate is $0$ (also numerically, $-0.000000$).
- Sign and $\nabla^\perp$ conventions in (F7), KNV and `NOTE.md` change neither $\|\theta\|_\infty$ nor $\|\nabla\theta\|_\infty$.
- Radius restriction $r\le\pi$ in Lemma 2.4: verified wherever Lemma 2.4 is used (P6.1).
- Torus mean-zero assumptions (Lemma 2.3 and F3) are used only where valid.
- Theorem 2 with $m=\frac12\mathrm{osc}$ rather than $\|\theta\|_\infty$: both bounds use only $|\theta(x)-\theta(y)|\le2m$, so the stronger form is valid.

## 3. Independent numerics (evidence only)
Code: `code_audit/audit_checks.py` (constants, exact spectral $t=0^+$ rates, $M_1(c)$, Theorem 2 inequalities) and `code_audit/sqg_audit_sim.py`
(pseudo-spectral critical SQG, $2/3$ dealiasing, Lawson IF-RK4 with exact $e^{-|k|h}$, CFL $0.3$; written independently of `code_A/sqg_sim.py`).
Outputs are in `code_audit/*.txt`. Everything runs single-threaded; the largest run took 26 minutes.

| check | result | constructor |
|---|---|---|
| $c_D$, $\int\psi_1$, $\|\nabla\psi_1\|_1$, $\alpha_1$, $\alpha_2$ (quadrature vs closed form) | agree to 12 digits; $m_0=0.0608393630$ | $0.0608\ldots$ (§3), $0.06085$ (§8) |
| exact $t=0^+$ rate at all grid maximisers, $N=384$ (spectral, no time stepping), $M=8,\frac{32}3,12,16,32$ | diagonal points: $\frac M8-\frac43$ to $10^{-10}$; mixed points: $-\frac M8-\frac43$ | $\frac M8-\frac43$ |
| time-stepped $d^+_t\log\|\nabla\theta\|_\infty(0)$, $N=192$, quotients at $t=10^{-4},2\cdot10^{-4}$ (20 IF-RK4 substeps each), linear extrapolation in $t$ | $-0.333333,-0.083334,-0.000000,+0.166666,+0.666666,+2.666663$ for $M=8,10,\frac{32}3,12,16,32$ | same to 5 digits |
| Theorem 2 pointwise inequalities, 40 random trigonometric polynomials (degree $\le6$), at the grid maximiser of $\lvert\nabla\theta\rvert$; strain bound at the $\rho$ of Step 3 | $\min D[f]m/(c_DF^3)=8.65\ge1$; $\max$ strain/bound $=0.025\le1$ | $6.98$, $0.44$ (400 points each) |
| growth ratio, Theorem 3 datum, $M=16$, $N=256$ | $\mathcal R_{\max}=1.02302$ at $s=1.203$ | $1.02302$ at $1.20$ |
| growth ratio, Theorem 3 datum, $M=32$, $N=512$ | $\mathcal R_{\max}=1.17187$ at $s=4.958$ (tail $3\cdot10^{-12}$) | $1.1719$ at $4.96$ |
| growth ratio, Theorem 3 datum, $M=64$, $N=768$ | $\mathcal R_{\max}=1.43452$ at $s=7.103$ (tail $8\cdot10^{-11}$) | $1.4345$ at $7.10$ |
| growth ratio, CMT datum, $M=32$, $N=512$ | $\mathcal R_{\max}=1.34831$ at $s=8.813$ (tail $4\cdot10^{-9}$) | $1.3483$ at $8.81$ |
| growth ratio, CMT datum, $M=64$, $N=768$, $s\le20$ | $\mathcal R_{\max}=2.73856$ at $s=18.492$ (tail $9\cdot10^{-8}$); sampled first local maximum $2.598$ at $s=10.63$ | $2.7386$ at $18.5$; first local max $2.60$ at $s\approx10.8$ |
| rerun of `code_A/check_rate.py`, `code_A/check_thm2.py` | outputs identical to the numbers quoted in §4 and §7(ii) | — |

Reading: the $t=0^+$ formula and the five growth ratios are confirmed by independent code. As the constructor says, the numerics prove nothing
about $G$: they cover two fixed data, and the linear law $\mathcal R_{\max}\approx M/24$ (CMT datum) rests on a factor 3 in $M$ ($32\le M\le96$).
We rechecked it at $M=32$ and $M=64$ only ($\mathcal R_{\max}/M=0.042$, $0.043$).

## 4. Literature (searches done and verdicts)
Searches:
- OpenAlex citing works, with keyword filters (gradient growth, lower bound, Lipschitz, double exponential, norm inflation, vanishing viscosity,
  small scale, sharp; log in `code_audit/lit_search_out.txt`):
  - Kiselev–Nazarov–Volberg (W2018766993): 529 citing works;
  - Choi 2023 (W4328119030): 2;
  - Drivas–Elgindi–Jeong (W4401947552): 38;
  - Constantin–Vicol 2012 (W2002399926): 298.
- arXiv API abstract searches (`code_audit/lit_search_arxiv_out.txt`).
- Abstracts were read for every plausibly relevant hit. Sources were read in full where cited above.

Results:
- **Is $G(M)\to\infty$, or any lower bound $>1$, known?** Not as far as we can tell. No citing work of KNV, Choi, DEJ or Constantin–Vicol gives a
  lower bound for $\sup_t\|\nabla\theta(t)\|_\infty/\|\nabla\theta_0\|_\infty$ in critical SQG. KNV write "we do not know how sharp the upper bound
  (1.2) is", and Choi writes that he does not know how to improve his bound to $C\exp(C\|\theta_0\|_\infty)$. A recent short proof of global
  regularity (arXiv:2608.24375, 2026) gives no quantitative lower bound. The numerical studies found (inviscid frontogenesis, CMT 1994; inviscid
  gSQG gradient growth rates, PRE 2011; a 2023 numerical study) do not address $G$. Constantin–Lai–Sharma–Tseng–Wu (J. Sci. Comput. 50 (2012),
  1–28) simulate the critical equation from the CMT saddle datum with dissipation coefficient $\kappa=10^{-3}$, which is the large-$M$
  regime. They report smooth solutions approaching steady states, as contour plots; they give no gradient-growth ratios.
- **Closest known results.**
  - Guo–Luo, *Norm inflation for the critical SQG equation*, IMRN 2026 (arXiv:2512.08816), Theorem 1.1: on $\mathbb R^2$ or $\mathbb T^2$, data
    with $\|\theta_0\|_{H^{1-\varepsilon}}\le\varepsilon$ and $\|\theta(T)\|_{H^1}/\|\theta_0\|_{H^1}\ge\varepsilon^{-1}$ at some $T\le\varepsilon$. This is
    the $H^1$ analogue of "$G\to\infty$". It says nothing about $\|\nabla\theta\|_\infty$, and the data have large $H^1$ norm.
  - Inviscid: DEJ (corrected, §2.1); He–Kiselev ($C^2$ growth); Kiselev–Nazarov 2012 (arbitrarily large finite $H^s$ growth); Jeong–Kim
    ($H^2$ inflation on $\mathbb T^2$, $W^{1,\infty}$ sketched); Córdoba–Martínez-Zoroa ($C^k$, $k\ge2$).
  - Vanishing viscosity: Wu 1997, Theorem 2.3. Later vanishing-viscosity work for SQG concerns convergence or weak limits (for example
    De Rosa–Latocca–Park, ARMA 2026, global weak solutions with conserved Hamiltonian as vanishing-viscosity limits), never gradient growth.
- **Checked and not relevant to lower bounds.** Caffarelli–Vasseur (De Giorgi regularity, qualitative), Dabkowski (eventual regularity,
  supercritical), Constantin–Vicol (upper bounds and small-data rigidity, see T2), Kiselev–Šverák (double-exponential gradient growth for 2D Euler
  in a disk, not SQG), and the nonlocal-maximum-principle and modulus-of-continuity literature citing KNV (upper bounds only).

Per-claim novelty verdicts:

| claim | literature verdict |
|---|---|
| T1 ($G_{\mathbb T}\to\infty$) | NEW AS FAR AS WE CAN TELL. It is an elementary combination of classical vanishing viscosity (Wu 1997), the large-data/small-viscosity scaling, and the inviscid growth of DEJ (v3). |
| P2.1 (transfer $\lim G\ge\mathcal G_{\rm inv}$) | ingredients KNOWN (Wu 1997, scaling). The transfer statement for $G$ is new as far as we can tell. |
| L2.2, L2.3 | KNOWN (L2.3 = Wu 1997, Thm 2.3; L2.2 is the standard $H^s$ energy-method analogue) |
| L2.4 | elementary test-function interpolation (standard technique) |
| T2 | KNOWN IN SUBSTANCE (Constantin–Vicol 2012, Thm 3.2 and its proof with $L\to\infty$). The explicit $m_0$ is new but immaterial. |
| T3, T3$'$ (explicit threshold $\frac{32}3$, exact rate) | NEW AS FAR AS WE CAN TELL (no explicit example of Lipschitz-norm growth for critical SQG was found); elementary |
| P6.1, C6.3 | NEW AS FAR AS WE CAN TELL; elementary |
| L6.2 | elementary identity; not searched further (not a main claim) |

## 5. Required fixes
1. **(F7) and every place that cites it** (§0 T1 bullet, proof of Theorem 1, §6 "What is missing", §8 T1 row). Replace "DEJ, Invent. Math. 2024,
   Thm 3.10" by the following:
   - Cite DEJ, arXiv:2305.09582v3 (2 Dec 2026), appendix "Correction", subsection "Winding around a fixed point and gradient growth for SQG",
     theorem in the subsection on $\mathbb T^2$ near $\sin x_2$: there exist $\omega_0\in C^\infty(\mathbb T^2)$, arbitrarily $L^2$-close to $\sin x_2$,
     whose solution blows up in finite time or has $\|\nabla\omega(t)\|_{L^1}\ge c_0t$ for all $t\ge0$.
   - State its data class (§2.1) and the convention $\theta=-\omega$.
   - Note that the original proof of the published Theorem 3.10 relied on the twisting theorems that v3 declares false as stated, and that v3
     says the original proof survives near $\sin x_1\sin x_2$ for odd-odd, centrally symmetric perturbations.
   - In the claim ledger, record that T1 depends on this correction, posted 5 days before this audit and unrefereed. Its final topological step
     is a sketch. Mention the backup routes listed in §2.2.
2. **§8, T2 row:** $m_0\approx0.06084$ (precisely $0.0608394$), not $0.06085$.
3. **Credit Lemma 2.3** to J. Wu, Indiana Univ. Math. J. 46 (1997), Theorem 2.3, and call Lemma 2.2 its standard $H^s$ analogue.
4. **Credit Theorem 2:** Constantin–Vicol, GAFA 22 (2012), Theorem 3.2 and its proof with $L\to\infty$ (uniform OSS holds at every length when
   $\mathrm{osc}\,\theta_0\le\delta_0(\|\theta_0\|_\infty)$), plus the remark in their introduction. Keep the explicit constants as the
   constructor's contribution. Replace "probably known in substance" by this citation.
5. **Optional precision (no effect on validity):**
   - (a) F1: the $H^r$ solution class on $\mathbb R^2$ comes from local well-posedness plus the continuation criterion, not from Choi's statement
     itself.
   - (b) F2: add the one-line proof (at a maximum point, $u\cdot\nabla\theta=0$ and $\Lambda\theta\ge0$, then (F6)).
   - (c) F4: give a periodic reference or say that the proof is identical on $\mathbb T^d$.
   - (d) C6.3: say that $S_K$ exists and lies in the Type-I window for large $K$.
