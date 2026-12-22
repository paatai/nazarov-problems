Curated by Paata Ivanisvili

# Hostile audit A of `landis-split-potentials` (problems N097, N098)

- **Audited file:** `constructor_A.md`, md5 `4cdfb05edb171552b61a152ccf36f425` (checked at 16:17, 16:32 and at the end; it did not change).
- **Times (PT, Monday 21 December 2026).** Start 16:17; first version saved 16:29; last revision: see the last line.
- **Not opened:** `blind_statements_A.md` and everything of the blind reconstruction.
- **Written:** this file, `code_audit_A/check_split.py` (+ `.out`), `code_audit_A/n097_text.tex`, `code_audit_A/n098_text.tex`.

## 1. Verdicts

| claim | verdict | novelty |
|---|---|---|
| Theorem 1, uniqueness | **VALID** | NEW AS FAR AS I CAN TELL for complex $V_2$, and for real $V_2$ without decay in $x'$; for real $V_2$ and decay in all directions a ten-line application of the spectral theorem |
| Theorem 1, optimality of $\sqrt{2p}$ | **VALID** | elementary (square well); not found stated |
| Corollary 2 (a), (b) | **VALID** | (a) NEW AS FAR AS I CAN TELL for complex potentials; (b) PARTLY KNOWN: announced without proof for real continuous $V_j$ (Sitnik 2023, §3) |
| Theorem 3 (i) | **VALID** | PARTLY KNOWN: constant $V_1$ (Agmon–Nirenberg 1963); $n=2$ and $V_2$ periodic or constant (Elton 2020); for general real $V_2$ a five-line application of the spectral theorem |
| Theorem 3 (ii) | **VALID** | NEW AS FAR AS I CAN TELL for non-periodic $V_2$ (for $n=2$ and periodic $V_2$ Elton needs less decay) |
| Proposition 4 | **VALID** | KNOWN in substance: immediate from Meshkov's theorem |

**No mathematical fix is needed.** Four fixes concern credit and the N097 text (Section 6). **Recommendation: a remark only on both sheets, no change of the discs** (Section 8). Two supplements with complete proofs are in Section 7; they are optional.

## 2. Line-by-line check

**Lemma 1.** $S'=2\operatorname{Re}(\overline{\psi'}\psi'')+2\nu^2\operatorname{Re}(\overline{\psi'}\psi)=2\operatorname{Re}(\overline{\psi'}(\nu^2-E-V_1)\psi)$ and $2|\psi'|\,\nu|\psi|\le S$. Correct for complex $V_1$, $E$, $\psi$. It gives $|\psi|\lesssim e^{g|t|}$ with the exponent $g$, not $2g$.

**Lemma 2.** (a) $E=s+w$, $\nu^2=s+2p$: $|\nu^2-E-V_1|=|2p-w-V_1|\le4p$, so $g_\nu\le 4p/(2\sqrt{s+2p})\le\sqrt{2p}$. The case $p=0$ is treated separately and correctly. (b) is clear. The choice $\nu^2=2p$ is the best one at the critical energy $E=-p$: $\min_\nu(\nu^2+2p)/(2\nu)=\sqrt{2p}$. So the constant is not lost here.

**Numerical range and (2.1).** $\langle H\phi,\phi\rangle=\|\phi'\|^2-\langle V_1\phi,\phi\rangle\in\mathcal W$. $\mathcal W$ (ray plus closed disc) is closed and convex and its complement is connected; $H$ is closed (bounded perturbation of $-d^2/dt^2$); $H-E$ is semi-Fredholm off $\mathcal W$ and invertible for $E\to-\infty$. So $\mathbb C\setminus\mathcal W\subset\rho(H)$ and (2.1) holds. This is Kato's standard theorem.

**Lemma 3 (gluing, Liouville).** I recomputed everything.
- $\partial_tk_E(\tau,\tau)=\psi_1'\psi_2-\psi_2'\psi_1=-1$, hence $g_E''=-f-(V_1+E)g_E$, that is $(H-E)g_E=f$. With $S(\tau)=1$, Lemma 1 gives $|k_E|\le\nu^{-1}e^{g|t-\tau|}$.
- For $t\le0$ the integral is $\frac{C_f}{\nu(\kappa-g)}e^{\kappa t}$; the orthogonality $\int f\psi_{j,E}=0$ turns $\int_{-\infty}^t$ into $-\int_t^\infty$, which gives the bound for $t\ge0$. So (2.2) holds for *every* $\nu$ with $g_\nu(E)<\kappa$; this is used with $\nu=\sqrt{s+1}$ later.
- Analyticity in $L^2$: near $E_0$ one fixed $\nu$ works; pointwise analytic plus locally bounded in $L^2$ gives weakly, hence strongly, analytic.
- Gluing: on $\mathcal O'\setminus\mathcal W$ both definitions solve $(H-E)y=f$ in $H^2$ and $E\in\rho(H)$, so they agree. The two open sets $\mathcal O'$ and $\mathbb C\setminus\mathcal W$ cover $\mathbb C$ because $\mathcal W\subset\mathcal O'$. So $\mathcal F$ is well defined and entire.
- Boundedness: $\operatorname{dist}(E,\mathcal W)<1$ gives $E=s+w$ with $|w|\le p+1$. The part $s<s_1$ is relatively compact; the part $s\ge s_1$ is connected, lies in $\mathcal O_\kappa$ and meets $\mathcal W$, so it lies in $\mathcal O'$, and (2.2) gives the uniform bound $2C_f/\kappa$ (here $\nu\ge1$, $\kappa-g\ge\kappa/2$).
- $\mathcal F\to0$ along $E\to-\infty$, so $\mathcal F=0$ and $f=0$. **No gap.**

**Section 3.** *Step 1.* $u\in W^{2,q}_{\rm loc}$; for a.e. $x'$ the function $\partial_1u(\cdot,x')$ is absolutely continuous, so the integration by parts is legitimate; boundary terms are $O(e^{(g-\kappa)R})$ by the gradient estimate. *Step 2 (complex $V_2$).* $w=\hat u_j(E,\cdot)$ is bounded and continuous and $\Delta'w=(E-V_2)w\in L^\infty$ in $\mathcal D'$, so $w\in W^{2,q}_{\rm loc}\subset C^1$ for all $q<\infty$ and the product rule for $|w|^2$ holds a.e. $\Delta'|w|^2=2|\nabla'w|^2+2\operatorname{Re}(E-V_2)|w|^2\ge2\delta|w|^2$: only $\operatorname{Re}V_2$ enters. The comparison function $\Phi$ tends to infinity also for $n-1=1$; on the bounded open set $\{v>\eta\Phi\}$ the function $v-\eta\Phi$ is subharmonic (weakly), continuous up to the boundary and zero there. So the set is empty. **Correct; no decay in $x'$ is used.** *Step 3.* $\mathcal O'\cap\{\operatorname{Re}E>b\}$ is open and not empty, and $\hat u_j(\cdot,x')$ is analytic on the connected set $\mathcal O'$. *Step 4* is Lemma 3 for each fixed $x'$.

**Remarks of §3.** Cylinder: $\int|\nabla w|^2+\int\operatorname{Re}(E-V_2)|w|^2=0$ gives $w=0$. Spectral proof: correct; a.e. component is in the weighted space by Fubini, $E=-a(y)$ is an eigenvalue of $H$, and Lemma 1 bounds the decay from below.

**Optimality.** The potential energy of $H$ is $-V_1$, equal to $-p$ on $(-L,L)$ and $p$ outside: $\sigma_{ess}=[p,\infty)$, $E_L\le-p+(\pi/2L)^2$, decay rate $\sqrt{p-E_L}\to\sqrt{2p}$. $\Delta'\phi_2/\phi_2=|\nabla'h|^2-\Delta'h$ with $h=\sqrt{1+|x'|^2}$ is bounded. $\Delta u=(-V_1-E_L)u+(E_L-V_2)u$. Correct, all functions are real, for all $n\ge2$. **The constant is sharp for decay in one direction, as claimed.** (It is not claimed to be sharp for decay in all directions.)

**Corollary 2.** (a) Fubini gives $x_0'$ with $|V_1+V_2(x_0')|\le k^2$ a.e.; apply Theorem 1 with $c=-V_2(x_0')$, $p=k^2$. (b) For functions of different variables $\operatorname{ess\,sup}\sum V_j=\sum\operatorname{ess\,sup}V_j$ (product of sets of positive measure), the same for the infimum; so $\sum\operatorname{osc}V_j=\operatorname{osc}V\le2k^2$. Correct.

**Proposition 4.** $a^{2/3}+b^{2/3}\ge(a+b)^{2/3}$ with $a=|y|^2$, $b=|z|^2$. Correct.

**Theorem 3.**
- *Traces.* $u\in C^1(\{x_1>R_0\})$, so $U(t_0)$, $\partial_tU(t_0)$ are classical traces; the local estimate $|u|^2+|\nabla u|^2\le C\int_{B(x,1)}|u|^2$ with $C=C(n,\|V\|_\infty)$, integrated in $x'$, puts them in $L^2(\mathbb R^{n-1})$ with the decay of the hypothesis (shift by 1). No trace at the boundary $x_1=R_0$ is needed.
- *Growth of $\psi$.* $\nu^2=|E|+\|V_1\|_\infty+1$ gives $g_\nu\le(\nu^2+\nu^2)/(2\nu)=\nu$. Correct. $F_j$ is entire with values in $L^2$, in case (i) because $\kappa$ is arbitrary.
- *(5.1).* $\int_{t_0}^\infty(U''+V_1U+EU)\psi\,dt=[U'\psi-U\psi']_{t_0}^\infty=-U'(t_0)\psi(t_0)+U(t_0)\psi'(t_0)$. So the right-hand sides are $-U'(t_0)$ for the data $(1,0)$ and $U(t_0)$ for $(0,1)$. **Signs correct** (also checked numerically, error $4\cdot10^{-15}$).
- *Case (i).* On $|E-x_0|=r$: $|(E-x_0)^2-r^2|=r^2|e^{2i\vartheta}-1|=2r|\operatorname{Im}E|$. So $r^2\|F_j(x_0)\|\le2r\|a_j\|$. Correct; only $A=A^*$ is used. **Complex $V_1$ is allowed**: nothing about $V_1$ is used except boundedness.
- *Case (ii).* $\operatorname{Re}\langle(A+E)F,F\rangle\ge(\operatorname{Re}E-q)\|F\|^2$ and $|\operatorname{Im}\langle(A+E)F,F\rangle|\ge(|\operatorname{Im}E|-q)\|F\|^2$. On the boundary of the half-strip $\Sigma$ (width $2(q+1)$) and outside it $\|F_j\|\le\|a_j\|$. Inside, $\max_\tau(\nu\tau-c'\tau^{1+\epsilon})\asymp\nu^{(1+\epsilon)/\epsilon}$, so $\log\|F_j\|$ grows polynomially in $|E|$, while the Phragmén–Lindelöf principle in a half-strip of width $2(q+1)$ allows $\exp(o(1)\cdot e^{\pi|E|/(2(q+1))})$. So $F_j$ is bounded and entire, and it tends to $0$ as $E\to+\infty$. Correct.
- *Unique continuation.* $u=0$ on an open set, $|\Delta u|\le C|u|$, $\Omega$ connected: the classical theorem (Carleman, Müller, Aronszajn) applies to complex bounded $V$.

**Numerics (evidence only), `check_split.py`:** $\max g_\nu=1.41356<\sqrt2$ over 200000 samples of $(E,V_1)$, $p=1$; square well rates $1.099,\,1.292,\,1.374,\,1.403,\,1.411\to\sqrt2$ for $L=1,2,4,8,16$; (5.1) and (2.2) with random complex step potentials to $4\cdot10^{-15}$ and $8\cdot10^{-12}$; 53 localized eigenfunctions for random complex $|V_1|\le1$, largest decay rate $1.30<\sqrt2$.

## 3. The five special questions

1. **Maximum principle for complex $V_2$, regularity in $x'$:** correct, see §3 Step 2 above.
2. **Optimality example:** correct.
3. **Theorem 3:** unique continuation, traces and complex $V_1$ are all right. The statement needs the decay only for $x_1>R_0$.
4. **Special case of abstract theorems?** *Not for non-constant $V_1$.* I opened the 1961 report version of Agmon–Nirenberg (1963), Elton (arXiv v2), Hile–Protter (1982), Filonov–Krymskii.
   - Lax (1956), as quoted in Agmon–Nirenberg: needs a sequence of lines, going to infinity, on which the resolvent is bounded by $M$, and a perturbation smaller than $1/M$; so gaps in the spectrum. On $\mathbb R^{n-1}$ the operator $-\Delta'-V_2$ has in general no gaps.
   - Agmon–Nirenberg 1963: if $u'=\gamma Bu$ with $B$ symmetric, $\log\|u\|$ is convex (Theorem 1.6; Theorem 3.6 of the report). Applied to $U'=-\sqrt A\,U$ on the positive spectral subspace (the rest has no decaying solutions) it **contains Theorem 3(i) for constant $V_1$**. With perturbations $\|u'-Bu\|\le\phi(t)\|u\|$ the exponential lower bound needs $\phi\in L^p$, $p\le2$ (Theorem 3.8 of the report); a bounded non-decaying $V_1$ is not allowed, and for operator-valued bounded perturbations such a bound is false.
   - Elton, Theorem 1.3: for $\|\phi''-A\phi\|\le\beta\|\phi\|$ the decay $e^{-\lambda t^{4/3}}$ for all $\lambda$ is needed, and this is sharp; Theorem 1.4: "for all $\lambda$, $e^{-\lambda t}$" suffices if $\sigma(A)$ has arbitrarily large gaps. So no theorem about general bounded perturbations can contain Theorem 3; what is used here is that $V_1(x_1)$ is a scalar and commutes with $A$.
   - Hile–Protter, Theorems 5 and 6 (second order): decay $e^{-t^\beta}$ for every $\beta$. Agmon–Nirenberg 1967 was not accessible; according to Hile–Protter it treats first-order operators. Bardos–Tartar and Ghidaglia (not opened) concern backward uniqueness for parabolic equations. Escauriaza–Kenig–Ponce–Vega treat Schrödinger evolutions; there too a bounded real time-independent potential is allowed without any decay (survey arXiv:1110.4873, Theorem 3), which is the analogue of a potential $V_2(x')$ here.
   - **Spectral remark:** yes, for real $V_2$ and decay in all directions (that is all the two sheets ask) Theorem 1, Corollary 2 and Theorem 3(i) are a direct application of the spectral theorem. I wrote this proof out in both sheet texts. It does not cover complex $V_2$, nor solutions that are only bounded in $x'$.
5. **Discs:** remark only for both sheets, see Section 8.

## 4. Does it answer what it says?

The source (arXiv:2007.07034v1, pp. 1–2, opened): "The question whether the Landis conjecture is true for real-valued V is open. The main result of this article confirms the weak version of the Landis conjecture in dimension two." and "the Landis conjecture in higher dimensions is still open." The sheets ask for *all* real bounded $V$ on $\mathbb R^n$, decay in all directions. The constructor claims only the class $V_1(x_1)+V_2(x')$ and says so. Two points for the sheets:
- In the plane, for real $V$, the half-space statement with decay $\exp(-|x|^{1+\varepsilon})$ gives nothing new for solutions in $\mathbb R^2$: Theorem 1.1 of the source covers all real bounded $V$. New relative to it is only the version "faster than every exponential" (Theorem 3(i)). The proposed sheet text ("for N097 the same with $n=2$") hides this. Fixed in `n097_text.tex`.
- The constant $k$ for $n=2$ is that of the question of Kondrat'ev and Landis ($|q|\le k^2$, decay $e^{-(k+\varepsilon)|x|}$; checked in the survey arXiv:2412.00788, §1), but they ask it for $|x|>\rho$. The constructor says this.

The consequence for the unrefereed claims (their potentials cannot split in any half-space) is correct, because both claimed decays are faster than every exponential. It does not depend on whether the claims are right.

## 5. Novelty: searches and sources

*Opened and read:* Sitnik 2023 (full Russian text: Theorem 1, Theorem 2, §3; the constructor quotes it correctly; the sentence on sums reads in translation: "The results of this paper carry over also to the class of multidimensional special potentials that are represented as sums of one-dimensional potentials of the considered types in each variable"; no proof, no constants); Katrakhov–Sitnik arXiv:2210.02246 §7.2 (located); Elton arXiv:1703.06194v2 (Theorems 1.1–1.4); Agmon–Nirenberg (report of December 1961, Chapters 2–3); Hile–Protter, Pacific J. Math. 99 (1982) (§§1–3); Filonov–Krymskii arXiv:2311.14491 (introduction); the source; the survey (word search: no occurrence of separable, one variable, sum of, Sitnik).
*Searched:* arXiv API, all records with "Landis conjecture" and variants (43 titles; abstracts filtered for separable, one variable, sum, half-space, product, cylinder, one direction); zbMATH "Landis conjecture" (41 titles); Crossref (3 queries); five web searches. Nothing on potentials $V_1(x_1)+V_2(x')$ except Sitnik. Neighbours, not overlapping: arXiv:2611.34695 (no eigenvalues if $V$ is independent of $x_1$ on each side of a hyperplane, real $V$), arXiv:2608.07276 (radial potentials). For $p=0$ and $L^2$ solutions Theorem 1 is the classical fact that potentials independent of one variable have no eigenfunctions (Fourier transform in $x_1$). Not searched: MathSciNet.

Credits that the sheets must give: Sitnik (Theorem 1, and the announcement in §3), Elton (Theorem 1.1), Agmon–Nirenberg (Theorem 1.6), Meshkov, and the statement that the proof for real potentials is the spectral theorem. All are in the texts.

## 6. Fixes (all concern wording or credit)

- **F1 (§7, Elton).** Replace "no superexponential decay for certain periodic potentials in exterior domains of $\mathbb R^2,\mathbb R^3$" by: "Theorem 1.1: if $V$ is bounded (complex allowed) on a half-space and periodic in the transverse variables, then a solution with $e^{\lambda t}u\in L^2$ for all $\lambda$ vanishes if $d=2$; for $d=3$ this holds for rational lattices and with an extra weight $\langle x'\rangle^{\kappa}$, $\kappa>1$. So for $n=2$ Theorem 3 is known when $V_2$ is periodic or constant, for complex $V_1$ and $V_2$, and with the weaker decay hypothesis of case (i)."
- **F2 (§7, Agmon–Nirenberg).** Replace "for constant $V_1$ Theorem 3 is a statement of this type (we have not compared the hypotheses in detail)" by: "their Theorem 1.6 ($\log\|u\|$ is convex if $u'=\gamma Bu$ with $B$ symmetric), applied to $U'=-\sqrt A\,U$, contains Theorem 3(i) for constant $V_1$. Their results with perturbations need coefficients in $L^p$, $p\le2$, and do not contain the case of a bounded non-constant $V_1$."
- **F3 (§7, comparison with Sitnik).** After "his constant … is better than Corollary 2(a)" add: "in exterior domains. In the whole space a potential $V=V_1(x_1)$ does not depend on $x_2$, so Theorem 1 with $x_2$ in the role of $x_1$ and $p=0$ gives $u\equiv0$ for every $\kappa>0$."
- **F4 (§9, sheet text).** Use `n098_text.tex` and `n097_text.tex` instead of the proposed text; "for N097 the same with $n=2$" must not be used (Section 4).

## 7. Supplements (optional; complete proofs; not checked by anybody else)

**S1 (Theorem 3(ii) with the decay rate of the source).** *In Theorem 3 let $V_2$ be complex, $q_I=\|\operatorname{Im}V_2\|_\infty$. If $\|u(x_1,\cdot)\|_{L^2}\le C\exp(-\Lambda x_1\sqrt{\log x_1})$ for large $x_1$ with some $\Lambda>\sqrt{2q_I/\pi}$, then $u\equiv0$.*
*Proof.* As in §5, with $t_0$ large and $\Lambda'<\Lambda$ after the interior estimates, $\Lambda'^2>2q_I/\pi$. Put $\nu=\sqrt{|E|+\|V_1\|_\infty+1}$, $t_*=\exp((\nu+1)^2/\Lambda'^2)$. In $\int e^{\nu t-\Lambda't\sqrt{\log t}}dt$ the exponent is $\le-t$ for $t\ge t_*$ and $\le\nu t_*$ for $t\le t_*$. So $\log\|F_j(E)\|\le C+2\nu t_*\le C_\delta\exp((1+\delta)|E|/\Lambda'^2)$ for every $\delta>0$. Choose $h>q_I$ and $\delta$ with $(1+\delta)/\Lambda'^2<\pi/(2h)$. Since $\operatorname{Im}\langle(A+E)F,F\rangle=\operatorname{Im}E\,\|F\|^2-\int\operatorname{Im}V_2|F|^2$, $F_j$ is bounded for $|\operatorname{Im}E|\ge h$ and for $\operatorname{Re}E\ge\operatorname{ess\,sup}\operatorname{Re}V_2+1$; the Phragmén–Lindelöf principle in the half-strip of width $2h$ gives the bound inside. Conclude as before. $\square$
So for potentials that split in a half-space, also complex ones and in every dimension, decay $e^{-C|x|\sqrt{\log|x|}}$ with $C=C(\|\operatorname{Im}V_2\|_\infty)$ is enough: the rate of Theorem 1.1 of the source.

**S2 (the original question of Kondrat'ev and Landis in the plane, exterior of a ball).** *Let $V_1,V_2\in L^\infty(\mathbb R)$ be real, $|V_1(x_1)+V_2(x_2)|\le k^2$ for a.e. $|x|>\rho$, let $\Delta u+(V_1+V_2)u=0$ for $|x|>\rho$ in $\mathbb R^2$ and $|u|\le Ce^{-\kappa|x|}$ there with $\kappa>k$. Then $u\equiv0$.* (This proves, for $n=2$, the statement announced by Sitnik, with the constant $k$ and without continuity.)

*Step 0.* Let $c_j$ be the midpoint and $2p_j$ the oscillation of $V_j$ on $\{|t|>\rho\}$. The product $\{|x_1|>\rho\}\times\{|x_2|>\rho\}$ lies in the domain, so $|c_1+c_2|+p_1+p_2\le k^2$. By symmetry $p_2\le k^2/2$; move $c_1$ into $V_2$, so $c_1=0$. Let $A=-\partial_2^2-V_2$ in $L^2(\mathbb R)$ and $\mu=\kappa^2-p_1$. We work for $x_1=t>\rho$.
*Step 1: $u(t,\cdot)\in\operatorname{Ran}1_{[\mu,\infty)}(A)$.* A component $\theta\not\equiv0$ satisfies $\theta''=(a-V_1)\theta$ on $(\rho,\infty)$ and decays in the mean at every rate $\kappa'<\kappa$, so by Lemma 1 $\kappa\le\frac1{2\nu}\operatorname{ess\,sup}_{t>\rho}|\nu^2+a-V_1|$ for every $\nu>0$. If $a<-p_1/2$, $\nu^2=-a$ gives $\kappa\le p_1/(2\sqrt{-a})\le\sqrt{p_1/2}<k$, a contradiction. If $a\ge-p_1/2$ and $a+p_1>0$, $\nu^2=a+p_1$ gives $|\nu^2+a-V_1|\le2(a+p_1)$, so $\kappa^2\le a+p_1$. If $a+p_1=0$, then $a=p_1=0$ and $\theta$ is linear, a contradiction.
*Step 2: $\mu>\inf\sigma_{ess}(A)$.* Test functions far away on $\{x_2>\rho\}$, where $V_2\ge c_2-p_2$, give $\inf\sigma_{ess}(A)\le p_2-c_2$, and $\mu>k^2-p_1\ge p_2+|c_2|$.
*Step 3: a function $f$ with $|f|\le Ce^{-\kappa|x|}$, $\kappa>\sqrt{2p_2}$, $f\in\operatorname{Ran}1_{[\mu,\infty)}(A)$, $\mu>\inf\sigma_{ess}(A)$ is $0$.* By Lemmas 1 and 2(a) (the interval $|x|\le\rho$ changes only constants) the solutions of $-\varphi''-V_2\varphi=\lambda\varphi$ are $O(e^{g|x|})$, $g<\kappa$, for $\lambda$ in a connected neighbourhood $\mathcal N$ of $[-c_2-p_2,\infty)\supset\sigma_{ess}(A)$, chosen such that $\mathcal N\setminus[\mu,\infty)$ is connected. With $k_\lambda$ as in Lemma 3 let $g_\lambda(x)=\int_{-\infty}^xk_\lambda f$ and $h_\lambda(x)=-\int_x^\infty k_\lambda f$: two solutions of $(A-\lambda)y=f$, analytic in $\lambda\in\mathcal N$, in $L^2$ near $-\infty$, respectively $+\infty$. The function $y_\lambda=(A-\lambda)^{-1}f$ is analytic in $\mathbb C\setminus[\mu,\infty)$ with values in $H^2$. Take $\lambda_0\in\sigma_{ess}(A)$, $\lambda_0<\mu$, and a small disc $D\ni\lambda_0$. For $\lambda\in D$ the functions $\alpha_\lambda=y_\lambda-g_\lambda$ and $\beta_\lambda=y_\lambda-h_\lambda$ solve the homogeneous equation and are in $L^2$ near $-\infty$, respectively $+\infty$. If neither family vanished identically, then (after division by powers of $\lambda-\lambda_0$) both half-line Weyl functions would be meromorphic in $D$, so the half-line operators would have only isolated eigenvalues in $D$, and $\lambda_0\notin\sigma_{ess}(A)$, a contradiction. So, say, $y_\lambda=g_\lambda$ in $D$, hence in $\mathcal N\setminus[\mu,\infty)$ (the other case is the same with $h_\lambda$). Then for $\phi\in C_c$ the function $\langle y_\lambda,\phi\rangle=\int_{[\mu,\infty)}(a-\lambda)^{-1}d\langle1_a(A)f,\phi\rangle$ continues analytically across $[\mu,\infty)$, so by Stieltjes inversion the measure vanishes and $\langle f,\phi\rangle=0$. $\square$
Apply Step 3 to $f=u(t,\cdot)$, $t>\rho$ ($\kappa>k\ge\sqrt{2p_2}$): $u=0$ for $x_1>\rho$, and $u\equiv0$ by unique continuation.

Both supplements would need an independent check before they are used on a sheet; the sheet texts do not depend on them. They are marked OPTIONAL there (S1 in `n098_text.tex`, S2 in `n097_text.tex`). S2 would make the N097 remark more natural (the original question, original domain, original constant), but it does not change my recommendation: the class is the same, and the statement was announced.

## 8. Recommendation for the sheets

- **N097: remark only; header "No progress yet." and disc unchanged.** The sheet asks about real potentials in the plane. For the class treated here the statement was announced by Sitnik, in larger generality (exterior of a ball), and for real potentials the proof is ten lines with the spectral theorem. The weak form is known for all real potentials in the plane.
- **N098: remark only; header and disc unchanged.** Here the statement for general $V_2(x')$ was not announced and seems to be new, and it is a natural special case. But for real potentials, which is what the sheet asks, it is again a direct application of the spectral theorem and touches none of the difficulties of the problem; the real content of the target (complex $V_2$, one-directional decay) answers a different question. If the claimed counterexample is right, the remark is a complement to it, not progress on the question. If the coordinator nevertheless applies the more generous standard used for some other sheets (short theorem in a natural special class), the only header line I would accept is in the comment block (A) of `n098_text.tex`: "partial result (modest; for real potentials a direct application of the spectral theorem)".
- In both cases the sections "Statement" and "Previous results", with the credits of the unrefereed claims, stay as they are. My texts refer to these claims only as "the unrefereed claim recorded above".

## 9. Sheet texts and what was not done

`n098_text.tex` and `n097_text.tex` contain the section "Our progress" (statement, complete proof for real potentials, outline in general for N098, credit, what remains) and the new bibliography entries. Both were compiled in copies of the sheets in /tmp (three runs, pdflatex): 0 overfull boxes, 0 undefined references, 4 pages each; the pages were inspected. Only macros of the sheets are used.
Not done: MathSciNet; Agmon–Nirenberg 1967, Bardos–Tartar and Ghidaglia were not opened; the numbering "Theorem 1.6" of the published Agmon–Nirenberg paper is taken from a citing paper (Zaidman, Canad. J. Math. 1965), which quotes the statement; the report version has it as Theorem 3.6. Kondrat'ev–Landis §3.5 is quoted from the survey.

Last revision: 16:43 PT, 21 December 2026.
