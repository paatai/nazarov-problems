STATUS: PROVED (direction (ii); self-audit done, numerics consistent) — for every α ∈ (0,1], every bounded self-adjoint A and every γ < 1 (not only γ ≤ 1/4), a C^{1,α} nonlinearity with 𝒢(0) = 0, sup‖D𝒢‖ ≤ γ forces every bounded weak solution to be C^{1,θ}_loc for all θ < α, hence locally Lipschitz; a merely C¹ nonlinearity forces x′ ∈ L^p_loc for all p < ∞; γ = 1 fails. No commutation between A and D𝒢 is needed.

# Constructor B — nonsmooth-decay (N180), the C^{1,α} threshold

Curated by Paata Ivanisvili

Timestamps (Pacific): file created Mon Dec 21 01:03 PST 2026; full draft of §1–§10 saved Mon Dec 21 01:08 PST 2026;
numerics (§11), self-audit, Lemma M′ and Remarks R, B4′ added Mon Dec 21 01:17 PST 2026; Lemma H (all γ < 1) added
Mon Dec 21 01:22 PST 2026; final version Mon Dec 21 01:25 PST 2026.

## Claims ledger (kept current)

| # | Claim | Tag | Depends on |
|---|---|---|---|
| B0 | Decisive computation: the $C^{1,\alpha}$ Taylor remainder is $o(\text{forcing})$ at every scale, so the question reduces to the linear differentiated equation $(Ay)'=-y+P(t)y$, $P(t)=D\mathcal G(x(t))$, with $P$ continuous (Hölder) in time | [proved] as Lemma C plus the Taylor bound; the scale bookkeeping of §2 is motivation only | Taylor remainder of a $C^{1,\alpha}$ map, Lemma C |
| F | Frozen symbol: for every bounded self-adjoint $A$ and every $P_0$ with $\|P_0\|\le\gamma<1$ (no commutation, no normality), $m(\omega)=(i\omega A+I-P_0)^{-1}$ satisfies $\|m\|\le\frac1{1-\gamma}$, $\|\omega m'\|\le\frac2{(1-\gamma)^2}$, $\|\omega^2m''\|\le\frac8{(1-\gamma)^3}$ | [proved] (§4.1) | — |
| M′ | $L^p$ bound for the frozen multiplier: $\|T_m\|_{L^p\to L^p}\le C_0'(1-\gamma)^{-3}\max\{p,(p-1)^{-1}\}$, $C_0'$ absolute, uniformly in $A,P_0$ | [proved] (§4.2) from the Benedek–Calderón–Panzone theorem (paper Thm `thm:BCP`, imported there) | F |
| M | Operator-valued Mikhlin theorem in Hilbert space (second, independent route to M′) | imported (§4.2), hypotheses checked; not needed given M′ | Weis 2001, Thm 3.4 (Hilbert case; also J. T. Schwartz 1961) |
| N | Numerical checks of F and of the dimension-free kernel bound for non-normal $P_0$ not commuting with $A$ | [numerical] (§11) | `code_B/check_frozen_symbol.py` |
| H | $\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\gamma<1$ (no differentiability) ⇒ every bounded weak solution is continuous and in $H^1_{loc}((0,\infty);\mathbb H)$; with Remark H′, $x\in L^2(0,\infty)$ and $x'\in L^2(\delta,\infty)$ (full proof of NZ Remark 1.2 for steps 1–2 minus the exponential rate; NZ prove $\gamma\le\frac14$ and sketch $\gamma<1$) | [proved] (§5) | Lemma F ($P_0=0$), §4.3; H′ also paper Lemma `lem:energy` |
| B1 | $\mathcal G\in C^1$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma<1$ ⇒ every bounded weak solution has $x'\in L^p_{loc}((0,\infty);\mathbb H)$ for every $p<\infty$ | [proved] (§5) | H, F, M′, Lemma C |
| B2 | Same, plus $D\mathcal G$ α-Hölder on bounded sets ($0<\alpha\le1$) ⇒ every bounded weak solution is $C^1$ on $(0,\infty)$ with $x'$ locally θ-Hölder for every $\theta<\alpha$; in particular locally Lipschitz | [proved] (§6) | B1, F, M′, Lemma E |
| B3 | Answer to the sub-question: direction (ii) holds for all $\alpha\in(0,1]$ and all $\gamma<1$; the verified $C^1$ example (v) is sharp in the Hölder scale; direction (i) is impossible for $\gamma<1$ | [proved] (§7) | B2 and sheet item (v) |
| B4 | The range $\gamma<1$ in B1–B3 is sharp | [proved] (§7) | B5 |
| B5 | $\gamma=1$: no regularity at all, even for linear $\mathcal G$ | [proved] (§7; trivial example) | — |
| B4′ | For $C^1$ nonlinearities the $W^{1,p}$ threshold is $\gamma_p^{\mathrm{opt},C^1}=1$ for every $p<\infty$ (contrast: $\gamma_p^{\mathrm{opt}}\le C/\sqrt p$ for Lipschitz $\mathcal G$); for Lipschitz $\mathcal G$ and $p=2$ the threshold is $1$ | [proved] (§7) | H, B1, B5 |
| B6 | Square-Dini conjecture: a modulus ω of $D\mathcal G$ with $\int_0\omega(r)^2\,dr/r<\infty$ suffices for local Lipschitz regularity; example (v) has $\int_0\omega^2dr/r=\infty$ (borderline) | conjecture, not claimed: [conditional on the unproved scale-orthogonality heuristic of §8] | — |
| R | NZ's $L^2$ energy method (step 3 with $\|\Delta_\tau D\mathcal G(x)\|\le H\|\Delta_\tau x\|^\alpha$), bootstrapped, reaches Lipschitz only for $\alpha>\frac12$; for $\alpha\le\frac12$ and for B1 the $L^p$ argument is needed | [conditional on a routine localisation of NZ step 3 with Hölder $D\mathcal G$, not written out] (§3) | NZ step 3 |

## 0. Readings (00:54–01:03 PST)

- `targets/ROLES.md`: constructor role; tags [proved]/[conditional]/[numerical]/[failed].
- `targets/SIXTH_PASS_CANDIDATES.md` §5: the sub-question, the two routes, the suggested computation.
- Sheet N180: Lipschitz version; (v) $C^1$ example (Johanis–Zajíček extension); (vi) $W^{1,p}$ scale: $x'\in L^p_{loc}$ for
  $\gamma\le\gamma_p\sim1/p$ (paper Theorem `thm:sobolev`) and the power blow-up (paper Theorem `thm:power`) for Lipschitz
  $\mathcal G$. "Also open: non-Lipschitz examples with $\mathcal G\in C^{1,\alpha}$."
- `NOTE.md` O1′, `constructor_A.md` §9 (l. 619–621), `audit_hostile.md` §3.10 (l. 276): the jet of Theorem 1 has only a
  logarithmic modulus along the curve, so the verified construction cannot give $C^{1,\alpha}$.
- `paper/nonsmooth-decay/main.tex`: Lemma `lem:NZH1` (NZ steps 1–2 under Lip $\le\frac14$), Theorem `thm:BCP`, Lemma
  `lem:multiplier`, Theorem `thm:sobolev`. The remark after `thm:sobolev` says: "The same proof with $\mathcal G\in C^1$ and
  $\sup\|D\mathcal G\|\le\gamma_p$ gives nothing more, since $B(t)$ is then $D\mathcal G(x(t))$, still only a bounded measurable
  family." The point of this file: $B(t)=D\mathcal G(x(t))$ is a *continuous* family, and continuity allows freezing.
- Sheet N181: the linear backward-uniqueness problem with non-self-adjoint coupling $P(t)$ is open. Regularity does not need it (§3).

## 1. Literature (01:03–01:06 PST; checked again while writing)

- **Source** (NZ, arXiv:2203.14862, TeX downloaded to /tmp only). Theorem 1.3: $\mathcal G\in C^\infty$ with (1.2) ⇒ bounded
  weak solutions are $C^\infty$. Remark 1.2: $\frac14$ may be replaced by any $\gamma<1$ "with essentially no change" (footnote
  sketch only). Remark 1.4: "For $\mathcal G\in C^r$, we obtain instantaneous $H^r_{loc}/C^{r-1}_{loc}$ smoothing by the same
  argument" (integer $r$, no proof). Steps 1–5 of the proof are $L^2$ energy estimates for difference quotients; step 3 uses
  $\|\Delta_\tau D\mathcal G(x)\|\le C\|\Delta_\tau x\|$, i.e. bounded $D^2\mathcal G$. Nothing on Hölder $D\mathcal G$. §5 notes
  that $(i\omega A+I)^{-1}$ is bounded on $L^p$, $1<p<\infty$, not on $L^\infty$; $L^p$ theory is not used for regularity.
- **Citing works of NZ**: an open bibliographic citation index (work id W4293193617, queried 2026-12-21) lists 0 citing works.
  A general literature search for follow-ups on Hölder or $C^{1,\alpha}$ nonlinearities for this equation found nothing
  beyond NZ itself.
- **Pogan–Zumbrun** (PZ1 §4, PZ2): $L^p$ boundedness of $(i\omega A+I)^{-1}$ by the Mikhlin–Hörmander theorem, failure at
  $p=\infty$ (PZ1 Example 4.7). No frozen-coefficient perturbation and no $C^{1,\alpha}$ statement (as recorded in
  `audit_hostile.md` §5, and nothing new found).
- **Tools.** Operator-valued Mikhlin theorem: L. Weis, *Operator-valued Fourier multiplier theorems and maximal
  $L_p$-regularity*, Math. Ann. 319 (2001) 735–758, Theorem 3.4 (for Hilbert spaces the bounded-symbol version is due to
  J. T. Schwartz, Comm. Pure Appl. Math. 14 (1961) 785–799, as recorded in the standard review of Weis's paper).
  Freezing coefficients that are continuous in time is the classical technique of non-autonomous maximal regularity
  (e.g. Prüss–Schnaubelt, J. Math. Anal. Appl. 256 (2001) 405–430). The $C^{1,\alpha}$ Whitney extension theorems (Wells,
  Le Gruyer) and Johanis–Zajíček are not needed, since direction (i) turns out to be impossible.
- **Verdict**: the statements B1, B2 are NEW AS FAR AS WE CAN TELL (no work cites NZ; NZ state only integer $C^r$). Lemma H
  is KNOWN for $\gamma\le\frac14$ (NZ steps 1–2) and ASSERTED WITH A SKETCH for $\gamma<1$ (NZ Remark 1.2 and its footnote);
  our proof of it is complete and different (Plancherel applied to cut-off differences, using that $(Ax)'$ is bounded). The method
  (freeze a continuous coefficient, perturb in $L^p$, convert Besov to Hölder) is standard; what is specific here is that the
  frozen symbol is uniformly Mikhlin without any commutation between $A$ and $D\mathcal G$, so the degenerate operator $A$ and
  the non-normal coupling cost nothing. This is the "new idea" relative to the route sketched in the planning note.

## 2. The decisive computation (B0) [proved, elementary]

Let $x$ be a bounded solution with $\mathcal G\in C^{1,\alpha}$ on a ball containing its values, $P(t):=D\mathcal G(x(t))$ and
$g(t):=\mathcal G(x(t))$. Then
$$g(s)-g(t)=P(t)\bigl(x(s)-x(t)\bigr)+R(s,t),\qquad\|R(s,t)\|\le\tfrac{H}{1+\alpha}\|x(s)-x(t)\|^{1+\alpha}.$$
In a construction of type (i) for $A=\mathrm{diag}(2^{-n})$, mode $n$ (equation $2^{-n}x_n'+x_n=g_n$) must be forced on a time
interval of length $\asymp2^{-n}$ near the singular time, with forcing amplitude $\asymp2^{-n}$ (its velocity response is
$\asymp2^n\times$amplitude, and the velocities must fail to be square-summable). On that interval the curve moves by
$\|x(s)-x(t)\|\lesssim2^{-n}V_n$, where $V_n$ is the speed there: $V_n\asymp\sqrt n$ in Theorem 1, and $V_n\lesssim2^{n/p}$ for
every $p$ once $x'\in L^p_{loc}$ (B1). Hence $\|R\|\lesssim(2^{-n}V_n)^{1+\alpha}=o(2^{-n})$: at small scales the forcing must
come from the linear part, $g'(t)=P(t)x'(t)$. Differentiating the equation, $y=x'$ solves the **linear** equation
$$(Ay)'=-y+P(t)y,\qquad \|P(t)\|\le\gamma,$$
with a coefficient that is continuous in $t$ (for $\mathcal G\in C^1$) and Hölder in $t$ (for $\mathcal G\in C^{1,\alpha}$, since
$x\in C^{0,1-1/p}$). On a short window $P(t)\approx P(t_1)=:P_0$, and the frozen equation $(Ay)'+(I-P_0)y=f$ has the Fourier
symbol $(i\omega A+I-P_0)^{-1}$. The computation that decides the direction is Lemma F below: this symbol satisfies the
Mikhlin bounds with constants depending only on $\gamma$, **whether or not $P_0$ commutes with $A$ and whether or not it is
normal**, because $\|(i\omega A+I)^{-1}\|\le1$ and $\|P_0\|\le\gamma<1$. So the frozen problem is $L^p$-bounded for every
$p<\infty$; the time-variation of $P$ is a small perturbation on short windows; and the Hölder modulus of $P$ gives Besov
regularity $B^\beta_{p,\infty}$ of $y$ with $\beta$ close to $\alpha$ and $p$ as large as we like, hence $y\in L^\infty$. This
points to (ii), with no smallness of $\gamma$ beyond $\gamma<1$, and with no structural hypothesis.

## 3. Why the non-commuting case is not an obstacle here (comment)

The planning note expected the coupling of $A$ with a non-commuting $P(t_1)$ to block (ii), as it blocks N181. The two
problems are of different type. Backward uniqueness (N181) is a unique-continuation (lower-bound) statement; the classical
log-convexity proofs need control of commutators $[A^{-1},P(t)]$, and no such control is available. Regularity is an upper
bound in $L^p$; it needs only that the frozen symbol is bounded with bounded logarithmic derivative, and that follows from
accretivity alone: $\mathrm{Re}\langle(i\omega A+I-P_0)u,u\rangle\ge(1-\gamma)\|u\|^2$. The commutation hypothesis suggested in
the task (A commutes with $D\mathcal G$ along the solution) is therefore not needed.

**Remark R (why NZ's $L^2$ method is not enough)** [conditional on a routine localisation of NZ step 3 with Hölder
$D\mathcal G$; sketch only]. NZ step 3 (arXiv TeX source, lines 760–790) gives, for $\mathcal G\in C^2$,
$\frac d{dt}\langle A\Delta_\tau x',\Delta_\tau x'\rangle\le-|\Delta_\tau x'|^2+C|\Delta_\tau x|^2|x'(\cdot+\tau)|^2$. With
$\|\Delta_\tau D\mathcal G(x)\|\le H\|\Delta_\tau x\|^\alpha$ instead, the last term becomes $2H^2|\Delta_\tau x|^{2\alpha}|x'(\cdot+\tau)|^2$.
If $x'\in L^q_{loc}$, then $\sup|\Delta_\tau x|\lesssim\tau^{1-1/q}$, so $\|\Delta_\tau x'\|_{L^2_{loc}}\lesssim\tau^{s'}$ with
$s'=\min\{1,\alpha(1-\frac1q)\}$, i.e. $x'\in B^{s'}_{2,\infty}$, hence $x'\in L^{q'}_{loc}$ for $\frac1{q'}>\frac12-s'$. The bootstrap
$s\mapsto\alpha(\frac12+s)$ has fixed point $s_*=\frac{\alpha}{2(1-\alpha)}$, which exceeds $\frac12$ (the threshold for
$B^s_{2,\infty}\subset L^\infty$) iff $\alpha>\frac12$. So the $L^2$ method plausibly gives local Lipschitz regularity for
$\alpha>\frac12$, but stalls at $x'\in L^q_{loc}$, $q<\infty$ bounded, for $\alpha<\frac12$, and gives nothing beyond $H^1_{loc}$ for
$\mathcal G\in C^1$. The $L^p$ theory of §4 is what removes the restriction: in §6 we use $B^\beta_{p,\infty}$ with $\beta\to\alpha$
and $p\to\infty$, so $\beta>\frac1p$ for every $\alpha>0$. We do not use Remark R anywhere.

## 4. The frozen symbol and its multiplier

Throughout, $\mathbb H$ is a real separable Hilbert space, $\mathbb H_{\mathbb C}=\mathbb H\oplus i\mathbb H$ its
complexification, and every real bounded operator $T$ is extended complex-linearly; this does not change its norm
($\|T(u+iv)\|^2=\|Tu\|^2+\|Tv\|^2$). Fourier transform: $\hat u(\omega)=\int u(t)e^{-i\omega t}dt$ on $L^2(\mathbb R;\mathbb H_{\mathbb C})$
(Plancherel holds for Hilbert-valued $L^2$). For a bounded measurable $m:\mathbb R\to\mathcal L(\mathbb H_{\mathbb C})$ put
$T_mu:=\mathcal F^{-1}(m\hat u)$, a bounded operator on $L^2$ with norm $\le\sup\|m\|$.

### 4.1 Lemma F (frozen symbol) [proved]

*Let $A$ be bounded self-adjoint, $P_0\in\mathcal L(\mathbb H)$, $\|P_0\|\le\gamma<1$. For every $\omega\in\mathbb R$ the operator
$i\omega A+I-P_0$ is invertible on $\mathbb H_{\mathbb C}$, $m(\omega):=(i\omega A+I-P_0)^{-1}$ is real-analytic in $\omega$
(operator norm), and*
$$\|m(\omega)\|\le\frac1{1-\gamma},\qquad\|\omega m'(\omega)\|\le\frac2{(1-\gamma)^2},\qquad\|\omega^2m''(\omega)\|\le\frac8{(1-\gamma)^3}.$$
*Moreover $m(-\omega)=\overline{m(\omega)}$ (complex conjugation of $\mathbb H_{\mathbb C}$), so $T_m$ maps real functions to real functions.*

*Proof.* For $u\in\mathbb H_{\mathbb C}$, $\langle u,i\omega Au\rangle=-i\omega\langle u,Au\rangle$ is purely imaginary ($A$ self-adjoint), so
$\|(I+i\omega A)u\|^2=\|u\|^2+\omega^2\|Au\|^2\ge\|u\|^2$; $I+i\omega A$ is normal, hence invertible with
$\|(I+i\omega A)^{-1}\|\le1$. Write $i\omega A+I-P_0=(I+i\omega A)\bigl(I-(I+i\omega A)^{-1}P_0\bigr)$; the second factor is
invertible by the Neumann series since $\|(I+i\omega A)^{-1}P_0\|\le\gamma<1$, and
$\|m(\omega)\|\le\|(I-(I+i\omega A)^{-1}P_0)^{-1}\|\,\|(I+i\omega A)^{-1}\|\le\frac1{1-\gamma}$. The map $\omega\mapsto i\omega A+I-P_0$ is affine,
so its inverse is real-analytic with $m'=-m(iA)m$ and $m''=2m(iA)m(iA)m$. Now
$i\omega A\,m=(i\omega A+I-P_0)m-(I-P_0)m=I-(I-P_0)m$ and likewise $m\,i\omega A=I-m(I-P_0)$, so both have norm
$\le1+\frac{1+\gamma}{1-\gamma}=\frac2{1-\gamma}$. Hence $\|\omega m'\|=\|m\,(i\omega Am)\|\le\frac2{(1-\gamma)^2}$ and
$\|\omega^2m''\|=2\|(m\,i\omega A)(m\,i\omega A)m\|\le\frac8{(1-\gamma)^3}$. Finally $A,P_0$ commute with the conjugation, so
$\overline{m(\omega)}=(-i\omega A+I-P_0)^{-1}=m(-\omega)$, and since $\hat u(-\omega)=\overline{\hat u(\omega)}$ for real $u$,
$T_mu$ is real. $\square$

No commutation between $A$ and $P_0$ and no normality of $P_0$ is used.

### 4.2 The $L^p$ bound for the frozen multiplier

**Lemma M′** [proved, from paper Theorem `thm:BCP`]. *Let $A$, $P_0$, $\gamma$, $m$ be as in Lemma F. For $1<p<\infty$ and
$u\in L^2\cap L^p(\mathbb R;\mathbb H_{\mathbb C})$,*
$$\|T_mu\|_{L^p}\le C_0'(1-\gamma)^{-3}\max\{p,(p-1)^{-1}\}\,\|u\|_{L^p},$$
*with an absolute constant $C_0'$; in particular the bound does not depend on $A$, $P_0$ or $\mathbb H$.*

The paper proves the case $P_0=0$ (Lemma `lem:multiplier`) by computing the kernel through the spectral theorem; for
$P_0\ne0$ not commuting with $A$ there is no such formula, and we estimate the kernel from the symbol instead, using the
second-order bound of Lemma F. Theorem `thm:BCP` of the paper (Benedek–Calderón–Panzone) is applied with
$\mathbb E=\mathbb H_{\mathbb C}$.

*Proof.* Put $\kappa_0=\frac1{1-\gamma}$, $\kappa_1=\frac2{(1-\gamma)^2}$, $\kappa_2=\frac8{(1-\gamma)^3}$ and $\kappa:=\kappa_2=\max_k\kappa_k$.
$C$ denotes constants depending only on the auxiliary function ψ below.

*Littlewood–Paley pieces.* Fix an even $\psi\in C^\infty(\mathbb R)$, $0\le\psi\le1$, $\psi=1$ on $[-1,1]$, $\psi=0$ off $[-2,2]$, nonincreasing
on $[0,\infty)$, and put $\varphi(\omega):=\psi(\omega)-\psi(2\omega)$, supported in $\frac12\le|\omega|\le2$. For $J\ge1$,
$\Psi_J(\omega):=\sum_{|j|\le J}\varphi(2^{-j}\omega)=\psi(2^{-J}\omega)-\psi(2^{J+1}\omega)\in[0,1]$, and $\Psi_J\to1$ on $\mathbb R\setminus\{0\}$. Let
$m_j(\omega):=m(\omega)\varphi(2^{-j}\omega)$, a $C^\infty$ (operator-norm) function supported in $S_j:=\{2^{j-1}\le|\omega|\le2^{j+1}\}$,
$|S_j|=3\cdot2^j$. On $S_j$, Lemma F gives $\|m^{(k)}(\omega)\|\le\kappa_k|\omega|^{-k}\le2^k\kappa\,2^{-jk}$, and the $k$-th derivative of
$\varphi(2^{-j}\cdot)$ is $2^{-jk}\varphi^{(k)}(2^{-j}\cdot)$; by the Leibniz rule
$$\|m_j^{(k)}\|_\infty\le C\kappa2^{-jk}\ (k=0,1,2),\qquad \|\omega m_j\|_\infty\le C\kappa2^j,\qquad \|(\omega m_j)''\|_\infty=\|2m_j'+\omega m_j''\|_\infty\le C\kappa2^{-j}.$$
Let $K_j(t):=\frac1{2\pi}\int m_j(\omega)e^{i\omega t}d\omega$ (an $\mathcal L(\mathbb H_{\mathbb C})$-valued integral of a continuous compactly supported
function). Then $K_j$ is $C^\infty$, $K_j'(t)=\frac1{2\pi}\int i\omega m_j(\omega)e^{i\omega t}d\omega$, and two integrations by parts
($\int fe^{i\omega t}d\omega=-t^{-2}\int f''e^{i\omega t}d\omega$ for $f\in C_c^2$) give, for $t\ne0$,
$$\|K_j(t)\|\le C\kappa\min\{2^j,\,2^{-j}t^{-2}\},\qquad \|K_j'(t)\|\le C\kappa\min\{2^{2j},\,t^{-2}\}. \tag{K}$$
Hence $\sum_{j\in\mathbb Z}\|K_j(t)\|\le C\kappa|t|^{-1}$, the series $K(t):=\sum_jK_j(t)$ converges in operator norm uniformly on
$\{|t|\ge\delta\}$ for every $\delta>0$, and $K$ is continuous on $\mathbb R\setminus\{0\}$. Also $\int\|K_j\|\le C\kappa$, so
$K_j\in L^1(\mathbb R;\mathcal L(\mathbb H_{\mathbb C}))$, and by Fourier inversion for the $C_c^\infty$ function $m_j$, $\int K_j(t)e^{-i\omega t}dt=m_j(\omega)$.

*Hypothesis (b) of `thm:BCP`.* Let $s\ne0$ and $|t|>2|s|$. The segment from $t-s$ to $t$ lies in $\{|r|\ge|t|/2\}$, so by (K)
$$\|K_j(t-s)-K_j(t)\|\le\min\bigl\{|s|\sup_{|r|\ge|t|/2}\|K_j'(r)\|,\ \|K_j(t-s)\|+\|K_j(t)\|\bigr\}\le C\kappa\min\{|s|2^{2j},\ |s|t^{-2},\ 2^{-j}t^{-2}\}.$$
Summing over $2^j\le|t|^{-1}$ (first entry), $|t|^{-1}<2^j\le|s|^{-1}$ (second entry, at most $1+\log_2\frac{|t|}{|s|}$ terms) and
$2^j>|s|^{-1}$ (third entry) gives $\|K(t-s)-K(t)\|\le C\kappa|s|t^{-2}\bigl(1+\log_2\frac{|t|}{|s|}\bigr)$, and
$$\int_{|t|>2|s|}\|K(t-s)-K(t)\|\,dt\le C\kappa\int_{|v|>2}v^{-2}(1+\log_2|v|)\,dv=:B\le C\kappa .$$

*Hypothesis (a).* Let $u\in L^2$ be bounded with compact support, so $u\in L^1\cap L^2$. Then $T_{m_j}u=K_j*u$ (both have Fourier
transform $m_j\hat u$, by Fubini), so $T_{m\Psi_J}u(t)=\int\sum_{|j|\le J}K_j(t-s)u(s)\,ds$. If $d:=\mathrm{dist}(t,\operatorname{supp}u)>0$,
then $\sum_j\|K_j(t-s)\|\le C\kappa/d$ for $s\in\operatorname{supp}u$, and dominated convergence gives
$T_{m\Psi_J}u(t)\to\int K(t-s)u(s)\,ds$. On the other hand $T_{m\Psi_J}u\to T_mu$ in $L^2$ (Plancherel and dominated convergence,
$\|m(1-\Psi_J)\hat u\|\le\kappa_0\|\hat u\|$), hence a.e. along a subsequence. So $T_mu(t)=\int K(t-s)u(s)\,ds$ for a.e.
$t\notin\operatorname{supp}u$.

*Conclusion.* Theorem `thm:BCP` with $N_0=\kappa_0$ and $B\le C\kappa$ gives $\|T_mu\|_p\le C\kappa(p-1)^{-1}\|u\|_p$ for $1<p\le2$. For
$p>2$ use duality: the $L^2$-adjoint of $T_m$ is $T_{m^*}$ with $m(\omega)^*=(-i\omega A+I-P_0^*)^{-1}=(i\omega(-A)+I-P_0^*)^{-1}$, a symbol
of the same type ($-A$ self-adjoint, $\|P_0^*\|\le\gamma$). For $u\in L^2\cap L^p$ and $g\in L^2\cap L^{p'}$,
$|\langle T_mu,g\rangle|=|\langle u,T_{m^*}g\rangle|\le\|u\|_p\,C\kappa(p'-1)^{-1}\|g\|_{p'}$, and $(p'-1)^{-1}=p-1$; since $T_mu\in L^2_{loc}$, taking the
supremum over such $g$ with $\|g\|_{p'}\le1$ (simple functions with compact support suffice) gives $\|T_mu\|_p\le C\kappa(p-1)\|u\|_p$.
With $\kappa=8(1-\gamma)^{-3}$ this is the claim. $\square$

The numerics of §11 are consistent with (K): for $A=\mathrm{diag}(2^{-n})$ and the explicit kernel
$K(t)=A^{-1/2}e^{-tC}A^{-1/2}\mathbf 1_{t>0}$, $C=A^{-1/2}(I-P_0)A^{-1/2}$, the quantities $\sup_tt\|K(t)\|$ and $\sup_tt^2\|K'(t)\|$ do not grow
with the number of modes.

### Lemma M (operator-valued Mikhlin theorem in Hilbert space) [imported; hypotheses checked; second route, not needed]

*Let $E$ be a complex Hilbert space and $m:\mathbb R\setminus\{0\}\to\mathcal L(E)$ continuously differentiable in operator norm
with $\sup_{\omega\ne0}\|m(\omega)\|\le\kappa$ and $\sup_{\omega\ne0}\|\omega m'(\omega)\|\le\kappa$. For $1<p<\infty$ there is
$c_p$, depending only on $p$, such that $\|T_mu\|_{L^p(\mathbb R;E)}\le c_p\kappa\|u\|_{L^p(\mathbb R;E)}$ for
$u\in L^2\cap L^p(\mathbb R;E)$.*

Source and hypothesis check. Weis (Math. Ann. 319 (2001)), Theorem 3.4: if $X,Y$ are UMD spaces and
$m\in C^1(\mathbb R\setminus\{0\};\mathcal L(X,Y))$ with $\{m(\omega)\}$ and $\{\omega m'(\omega)\}$ R-bounded, then $T_m$ is
bounded $L^p(\mathbb R;X)\to L^p(\mathbb R;Y)$ for $1<p<\infty$, with norm $\le C(p,X,Y)$ times the sum of the two R-bounds.
Here $X=Y=E$. (1) Hilbert spaces are UMD. (2) In a Hilbert space every bounded set $\mathcal T\subset\mathcal L(E)$ is R-bounded
with $R_2(\mathcal T)=\sup_{T\in\mathcal T}\|T\|$: for Rademacher $r_j$, $\mathbb E\|\sum_jr_jT_jx_j\|^2=\sum_j\|T_jx_j\|^2
\le\sup\|T\|^2\sum_j\|x_j\|^2=\sup\|T\|^2\,\mathbb E\|\sum_jr_jx_j\|^2$ (other $L^q$ versions of R-boundedness differ by
Kahane–Khintchine constants). (3) For a fixed $E$ the constant depends only on $p$, $E$ and the two bounds, not on the
symbol; in particular it is uniform in $A$ and $P_0$, which is all that is used. (It is also uniform in $E$: a separable
complex Hilbert space is isometric to $\ell^2$ or to $\mathbb C^n$, and a symbol on $\mathbb C^n$ extended by $0$ to $\ell^2=\mathbb C^n\oplus\ell^2$
keeps its bounds.) (4) Weis defines $T_m$ on the functions whose Fourier transform is smooth with compact support in
$\mathbb R\setminus\{0\}$ and extends by continuity. This class is dense in $L^2\cap L^p$ for the norm $\max\{\|\cdot\|_2,\|\cdot\|_p\}$
(mollify and truncate; then remove the low frequencies $\mathcal F^{-1}[\psi(\omega/\varepsilon)\hat f]$, whose $L^q$ norm is
$\le\|f\|_1\,\varepsilon^{1-1/q}\|\check\psi\|_q\to0$ for $q>1$), the two operators agree on it, and $L^2$- and $L^p$-limits coincide a.e.
along a subsequence; so the extension agrees with $\mathcal F^{-1}(m\hat u)$ on $L^2\cap L^p$.

**Corollary F** (used below). For $A$, $P_0$, $\gamma$ as in Lemma F and $1<p<\infty$,
$$\|T_mu\|_{L^p}\le K_p(\gamma)\|u\|_{L^p},\quad K_p(\gamma):=C_0'(1-\gamma)^{-3}\max\{p,(p-1)^{-1}\},\qquad \|T_mu\|_{L^2}\le\frac{\|u\|_{L^2}}{1-\gamma}\qquad(u\in L^2\cap L^p),$$
uniformly in $A$ and $P_0$ (Lemma M′ and Plancherel; Lemma M gives the same with $K_p(\gamma)=2c_p(1-\gamma)^{-2}$).

### 4.3 The frozen identity [proved]

*Let $v\in L^2(\mathbb R;\mathbb H)$ with $Av\in H^1(\mathbb R;\mathbb H)$, and suppose $(Av)'+v-P_0v=F$ a.e. with
$F\in L^2(\mathbb R;\mathbb H)$. Then $v=T_mF$.*

*Proof.* $\widehat{(Av)'}(\omega)=i\omega A\hat v(\omega)$, so $(i\omega A+I-P_0)\hat v=\hat F$ a.e., i.e. $\hat v=m\hat F$. $\square$

## 5. Proposition B1: $C^1$ nonlinearities give $x'\in L^p_{loc}$ for every $p<\infty$ [proved]

**Hypothesis (C$^1_\gamma$).** $\mathcal G\in C^1(\mathbb H;\mathbb H)$ (Fréchet differentiable, $D\mathcal G:\mathbb H\to\mathcal L(\mathbb H)$
continuous in operator norm), $\mathcal G(0)=0$, $\sup_{z}\|D\mathcal G(z)\|\le\gamma$. By the mean value inequality
$\mathrm{Lip}(\mathcal G)\le\gamma$.

**Lemma H ($H^1_{loc}$ for every $\gamma<1$)** [proved]. *Let $A$ be bounded self-adjoint, and let $\mathcal G:\mathbb H\to\mathbb H$
satisfy $\mathcal G(0)=0$ and $\|\mathcal G(u)-\mathcal G(v)\|\le\gamma\|u-v\|$ with $\gamma<1$ (no differentiability). Let
$x\in L^\infty((0,\infty);\mathbb H)$ be a weak $L^2_{loc}$ solution. Then $x$ coincides a.e. with a continuous function in
$H^1_{loc}((0,\infty);\mathbb H)$, and for $t_0>0$, $0<h\le t_0/2$,*
$$\|x'\|_{L^2(t_0-h/2,\,t_0+h/2)}\le\frac{4\sqrt2\,(1+\gamma)}{(1-\gamma)\sqrt h}\,\|x\|_{L^\infty}.$$

For $\gamma\le\frac14$ this is part of paper Lemma `lem:NZH1` (NZ steps 1–2); for $\frac14<\gamma<1$ it is the local part
of NZ Remark 1.2, for which NZ give only a sketch. The proof below is not NZ's energy argument; it is the $L^2$ case of the
frozen-coefficient argument, applied to differences of $x$ rather than to $x'$.

*Proof.* Fix $t_0$, $h$ and $\chi\in C_c^\infty((t_0-h,t_0+h))$ with $0\le\chi\le1$, $\chi=1$ on $[t_0-\frac h2,t_0+\frac h2]$ and
$\|\chi'\|_\infty\le4/h$, so $\|\chi'\|_{L^2}\le4\sqrt2\,h^{-1/2}$. For $0<\tau\le h/2$ let $w:=x(\cdot+\tau)-x$ on $(0,\infty)$ and $v:=\chi w$,
extended by $0$. Then $v\in L^2(\mathbb R;\mathbb H)$ ($x$ is bounded and $t_0+h+\tau<\infty$, $t_0-h>0$), $Av=\chi\,(Ax(\cdot+\tau)-Ax)\in H^1(\mathbb R;\mathbb H)$,
and by the equation
$$(Av)'+v=F:=\chi\bigl(\mathcal G(x(\cdot+\tau))-\mathcal G(x)\bigr)+\chi'Aw\in L^2(\mathbb R;\mathbb H).$$
By §4.3 with $P_0=0$, $v=T_{m_0}F$ with $m_0(\omega)=(i\omega A+I)^{-1}$, $\|m_0\|\le1$ (Lemma F), so $\|v\|_2\le\|F\|_2$. Pointwise,
$\|\chi(\mathcal G(x(\cdot+\tau))-\mathcal G(x))\|\le\gamma\chi\|w\|=\gamma\|v\|$, hence $\|v\|_2\le\gamma\|v\|_2+\|\chi'Aw\|_2$ and, since
$\|v\|_2<\infty$, $\|v\|_2\le(1-\gamma)^{-1}\|\chi'Aw\|_2$. Since $Ax\in H^1_{loc}$ with $(Ax)'=-x+\mathcal G(x)$ and
$\|-x+\mathcal G(x)\|\le(1+\gamma)\|x\|_{L^\infty}$ a.e., we have $\|Aw(t)\|=\|\int_t^{t+\tau}(Ax)'\|\le(1+\gamma)\|x\|_{L^\infty}\tau$ for a.e. $t$
(this is the point: $(Ax)'$ is bounded although nothing is known about $x'$). Therefore
$$\|x(\cdot+\tau)-x\|_{L^2(t_0-h/2,\,t_0+h/2)}\le\|v\|_2\le M\tau\quad(0<\tau\le h/2),\qquad M:=\frac{4\sqrt2\,(1+\gamma)}{(1-\gamma)\sqrt h}\|x\|_{L^\infty}.$$
Let $I:=(t_0-\frac h2,t_0+\frac h2)$ and let $\Phi=\sum_k\varphi_ke_k$ be a finite sum with $\varphi_k\in C_c^\infty(I)$, $e_k\in\mathbb H$.
For small $\tau>0$, $\int\bigl\langle x,\frac{\Phi(\cdot-\tau)-\Phi}\tau\bigr\rangle=\int\bigl\langle\frac{x(\cdot+\tau)-x}\tau,\Phi\bigr\rangle$, which has modulus
$\le M\|\Phi\|_{L^2}$, and the left side tends to $-\int\langle x,\Phi'\rangle$. Such $\Phi$ are dense in $L^2(I;\mathbb H)$, so
$\Phi\mapsto-\int\langle x,\Phi'\rangle$ extends to a bounded functional of norm $\le M$ on the Hilbert space $L^2(I;\mathbb H)$, and by
the Riesz representation theorem there is $g\in L^2(I;\mathbb H)$, $\|g\|_2\le M$, with $-\int\langle x,\Phi'\rangle=\int\langle g,\Phi\rangle$ for all
$\Phi$: $g$ is the weak derivative of $x$ on $I$. Thus $x\in H^1(I;\mathbb H)$, and $x$ coincides a.e. on $I$ with the absolutely
continuous function $t\mapsto c+\int_{t_0}^tg$ for a suitable $c\in\mathbb H$. Covering $(0,\infty)$ by such intervals gives the claim. $\square$

**Remark H′ (global form)** [proved]. Under the hypotheses of Lemma H, $\int_0^\infty\|x\|^2\le\|A\|\,\|x\|_{L^\infty}^2/(1-\gamma)$ and
$x'\in L^2((\delta,\infty);\mathbb H)$ for every $\delta>0$; so all of paper Lemma `lem:NZH1` except the exponential rate holds for
every $\gamma<1$. *Proof.* By paper Lemma `lem:energy` (NZ Lemma 2.3), $\langle Ax,x\rangle$ is a.e. equal to an absolutely
continuous function with derivative $2\langle-x+\mathcal G(x),x\rangle\le-2(1-\gamma)\|x\|^2$; integrating over $(s,t)$ and using
$|\langle Ax,x\rangle|\le\|A\|\|x\|_\infty^2$ gives the first claim. In the proof of Lemma H, Minkowski's inequality gives the
sharper bound $\|\chi'Aw\|_2\le\frac4h(1+\gamma)\tau\|x\|_{L^2(t_0-h,\,t_0+2h)}$, hence
$\|x'\|_{L^2(t_0-h/2,\,t_0+h/2)}\le\frac{4(1+\gamma)}{(1-\gamma)h}\|x\|_{L^2(t_0-h,\,t_0+2h)}$. Take $h=\delta/2$ and $t_0\in\delta+\frac\delta2\mathbb N_0$: the
intervals $(t_0-\frac h2,t_0+\frac h2)$ cover $(\frac{3\delta}4,\infty)\supset(\delta,\infty)$ up to endpoints, the windows $(t_0-h,t_0+2h)$ lie in
$(\frac\delta2,\infty)$ and overlap at most $4$ times; summing the squares gives $\|x'\|_{L^2((\delta,\infty))}\le\frac{32(1+\gamma)}{(1-\gamma)\delta}\|x\|_{L^2((0,\infty))}$. $\square$

**Proposition B1.** *Assume (C$^1_\gamma$) with $\gamma<1$. Let $A$ be any bounded self-adjoint operator and
$x\in L^\infty((0,\infty);\mathbb H)$ a weak $L^2_{loc}$ solution of $(Ax)'=-x+\mathcal G(x)$. Then the continuous representative
of $x$ satisfies $x'\in L^p_{loc}((0,\infty);\mathbb H)$ for every $p<\infty$; in particular $x\in C^{0,\theta}_{loc}((0,\infty);\mathbb H)$
for every $\theta<1$.*

**Lemma C (the differentiated equation)** [proved]. *Under the hypotheses of B1, after passing to the continuous
representative, $x\in H^1_{loc}((0,\infty);\mathbb H)$; with $y:=x'$ and $P(t):=D\mathcal G(x(t))$, the map $t\mapsto P(t)$ is
continuous in operator norm on $(0,\infty)$, $\|P(t)\|\le\gamma$, $Ay$ agrees a.e. with the absolutely continuous function
$-x+\mathcal G(x)$, so $Ay\in H^1_{loc}$, and*
$$(Ay)'=-y+P(t)y\quad\text{a.e. on }(0,\infty),\qquad \|Ay(t)\|\le(1+\gamma)\|x\|_{L^\infty}\ \text{a.e.}$$

*Proof.* Lemma H (hypotheses $\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\gamma<1$, satisfied; for $\gamma\le\frac14$ paper
Lemma `lem:NZH1` gives the same) provides a continuous representative $x\in H^1_{loc}((0,\infty);\mathbb H)$; we use it.
$P$ is continuous as the composition of the continuous maps $x$ and $D\mathcal G$. Since $x$ is
absolutely continuous with $x(t)-x(s)=\int_s^tx'$ (Bochner), at every Lebesgue point $t$ of $x'$ (a.e. $t$) the curve $x$ is
differentiable with derivative $x'(t)$, and the chain rule for the Fréchet differentiable $\mathcal G$ gives that $\mathcal G\circ x$
is differentiable at $t$ with derivative $P(t)x'(t)$ (note $\|x(t+h)-x(t)\|=O(|h|)$ there). Also $\mathcal G\circ x$ is absolutely
continuous ($\mathcal G$ is Lipschitz), and $\mathbb H$ has the Radon–Nikodým property, so $\mathcal G\circ x$ is the integral of its
a.e. derivative: $\mathcal G\circ x\in W^{1,1}_{loc}$ with $(\mathcal G\circ x)'=Py$, and $\|Py\|\le\gamma\|y\|\in L^2_{loc}$. Since
$Ax\in H^1_{loc}$ and $A$ is bounded, $(Ax)'=Ax'=Ay$ a.e.; the equation gives $Ay=-x+\mathcal G(x)$ a.e. The right side is
absolutely continuous with derivative $-y+Py\in L^2_{loc}$. The bound on $Ay$ follows from $\|\mathcal G(x)\|\le\gamma\|x\|$. $\square$

*Proof of Proposition B1.* Fix $p\in(2,\infty)$ and put
$$\varepsilon:=\tfrac12\min\{1-\gamma,\ K_p(\gamma)^{-1}\},$$
with $K_p(\gamma)$ from Corollary F. Fix $t_0>0$. Since $P$ is continuous at $t_0$, choose $h\in(0,t_0/4)$ with
$\|P(t)-P(t_0)\|\le\varepsilon$ for $|t-t_0|\le2h$; put $P_0:=P(t_0)$, so $\|P_0\|\le\gamma$. Let $\chi\in C_c^\infty((t_0-h,t_0+h))$,
$0\le\chi\le1$, $\chi=1$ on $[t_0-\frac h2,t_0+\frac h2]$, and $\chi_1:=\mathbf 1_{(t_0-h,t_0+h)}$. Let $v:=\chi y$, extended by $0$.
By Lemma C, $v\in L^2(\mathbb R;\mathbb H)$, $Av=\chi Ay\in H^1(\mathbb R;\mathbb H)$, and
$$(Av)'=\chi'Ay+\chi(-y+Py)=\chi'Ay-v+Pv,\qquad\text{so}\qquad (Av)'+v-P_0v=\chi_1(P-P_0)v+\chi'Ay .$$
By §4.3, $v=\Phi(v)$ for the affine map $\Phi(u):=T_m\bigl[\chi_1(P-P_0)u+\chi'Ay\bigr]$ on
$X:=L^2\cap L^p(\mathbb R;\mathbb H)$, normed by $\|u\|_X:=\max\{\|u\|_2,\|u\|_p\}$. Here $\chi'Ay\in L^2\cap L^\infty\subset X$
(Lemma C), and $\|\chi_1(t)(P(t)-P_0)\|\le\varepsilon$ for all $t$. By Corollary F, $\Phi$ maps $X$ into $X$ and is a contraction
on $X$ (constant $\varepsilon\max\{(1-\gamma)^{-1},K_p(\gamma)\}\le\frac12$) and on $L^2$ (constant $\le\frac12$). Let $\tilde v\in X$
be its fixed point in $X$. Both $v$ and $\tilde v$ are fixed points of the $L^2$-contraction $\Phi$, so $v=\tilde v\in L^p$, and
$$\|y\|_{L^p(t_0-h/2,\,t_0+h/2)}\le\|v\|_{L^p}\le2K_p(\gamma)\,\|\chi'\|_\infty(1+\gamma)\|x\|_{L^\infty}(2h)^{1/p}.$$
A compact interval $[a,b]\subset(0,\infty)$ is covered by finitely many intervals $(t_0-\frac h2,t_0+\frac h2)$, so
$y\in L^p((a,b);\mathbb H)$. As $p\in(2,\infty)$ was arbitrary and $L^p_{loc}\subset L^q_{loc}$ for $q<p$, the first claim follows;
the Hölder claim is $\|x(t)-x(s)\|\le|t-s|^{1-1/p}\|x'\|_{L^p(s,t)}$. $\square$

*Remarks.* (a) Only the continuity of $t\mapsto D\mathcal G(x(t))$ was used, not continuity of $D\mathcal G$ on all of
$\mathbb H$. (b) For $\gamma\le\frac14$, since $x(t)\to0$ (Lemma `lem:NZH1`), $x$ extends continuously to $[\delta,\infty]$ and $P$ is uniformly
continuous on $[\delta,\infty)$, so $h$ can be chosen uniformly; summing over a uniformly locally finite cover and using
$\|\chi'Ay\|_{L^p}\le C\|x\|_{L^p(\mathrm{window})}$ and $x\in L^p((\delta/2,\infty))$ (exponential decay) gives
$x'\in L^p((\delta,\infty))$ as well; we do not need this. (c) Consistency: the verified $C^1$ example (v) has
$\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$, in every $L^p_{loc}$. The power blow-up of paper Theorem `thm:power` ($x'\notin L^p_{loc}$
for $p\ge1/\beta$) uses a Lipschitz $\mathcal G$; by B1 it cannot be realised with $\mathcal G\in C^1$ and $\gamma<1$, in
agreement with Remark `rem:C1`(c) of the paper (Lemma `lem:local` fails for that curve).

## 6. Theorem B2: $C^{1,\alpha}$ nonlinearities give $C^{1,\theta}$ solutions [proved]

**Theorem B2.** *Assume (C$^1_\gamma$) with $\gamma<1$, and that $D\mathcal G$ is α-Hölder on bounded sets for some
$\alpha\in(0,1]$: for every $R$ there is $H_R$ with $\|D\mathcal G(u)-D\mathcal G(v)\|\le H_R\|u-v\|^\alpha$ for
$\|u\|,\|v\|\le R$. Let $A$ be any bounded self-adjoint operator and $x\in L^\infty((0,\infty);\mathbb H)$ a weak $L^2_{loc}$
solution. Then the continuous representative of $x$ belongs to $C^1((0,\infty);\mathbb H)$, and $x'$ is θ-Hölder on every
compact subinterval of $(0,\infty)$, for every $\theta\in(0,\alpha)$. In particular $x$ is locally Lipschitz on $(0,\infty)$.*

(Only the Hölder bound on the closed ball of radius $\|x\|_{L^\infty}$ is used.)

**Lemma E (Besov-type differences give Hölder continuity)** [proved]. *Let $E$ be a Banach space, $a<b$, $\tau_0>0$,
$1\le p<\infty$, $\beta>1/p$, $u\in L^p((a,b+2\tau_0);E)$, and suppose*
$$\|u(\cdot+\tau)-u(\cdot)\|_{L^p((a,b+\tau_0);E)}\le M\tau^\beta\qquad(0<\tau\le\tau_0).$$
*Then $u$ agrees a.e. on $(a,b)$ with a function $\tilde u$ such that $\|\tilde u(t)-\tilde u(s)\|\le C_1M|t-s|^{\beta-1/p}$ for
$s,t\in[a,b]$, $|t-s|\le\tau_0$, where $C_1=1+2(1-2^{-(\beta-1/p)})^{-1}$; and
$\sup_{[a,b]}\|\tilde u\|\le\tau_0^{-1/p}\|u\|_{L^p}+C_1M\tau_0^{\beta-1/p}$.*

*Proof.* For $t\in[a,b]$ and $0<h\le\tau_0$ put $u_h(t):=h^{-1}\int_t^{t+h}u$, continuous in $t$. Then
$u_h(t)-u_{h/2}(t)=h^{-1}\int_t^{t+h/2}\bigl(u(s+\frac h2)-u(s)\bigr)ds$, with $s\in(a,b+\tau_0)$, so by Hölder's inequality
$\|u_h(t)-u_{h/2}(t)\|\le h^{-1}(\frac h2)^{1-1/p}M(\frac h2)^\beta\le Mh^{\beta-1/p}$. With $h_k:=2^{-k}h$ the series
$\sum_k\|u_{h_k}-u_{h_{k+1}}\|_\infty$ is at most $(C_1-1)Mh^{\beta-1/p}/2$, so $u_{h_k}$ converges uniformly on $[a,b]$ to a continuous
$\tilde u$ with $\|\tilde u-u_h\|_\infty\le\frac{C_1-1}2Mh^{\beta-1/p}$. By the Lebesgue differentiation theorem for Bochner
integrable functions, $u_{h_k}(t)\to u(t)$ at a.e. $t$, so $\tilde u=u$ a.e. For $s<t$ in $[a,b]$ with $\delta:=t-s\le\tau_0$:
$u_\delta(t)-u_\delta(s)=\delta^{-1}\int_s^{s+\delta}(u(r+\delta)-u(r))dr$ has norm $\le M\delta^{\beta-1/p}$, hence
$\|\tilde u(t)-\tilde u(s)\|\le(C_1-1)M\delta^{\beta-1/p}+M\delta^{\beta-1/p}$. The sup bound follows from
$\|u_{\tau_0}(t)\|\le\tau_0^{-1/p}\|u\|_{L^p}$. $\square$

*Proof of Theorem B2.* Let $R:=\|x\|_{L^\infty}$ and $H:=H_R$; the continuous representative takes values in the closed ball
of radius $R$. By Proposition B1, $y=x'\in L^p_{loc}$ for every $p<\infty$. Fix $p>\frac{1+\alpha}\alpha$ (so $p>2$) and set
$\beta:=\alpha(1-\frac1p)\in(0,1)$; then $\beta-\frac1p=\alpha-\frac{1+\alpha}p>0$. Let $\varepsilon$ be as in the proof of B1.
Fix $t_0>0$ and choose $h\in(0,\min\{t_0/4,1\})$ with $\|P(t)-P(t_0)\|\le\varepsilon$ for $|t-t_0|\le2h$; let $P_0$, $\chi$,
$\chi_1$ be as there. For $0<\tau\le h$ put $w_\tau(t):=y(t+\tau)-y(t)$ ($t>0$). By Lemma C, $Aw_\tau=Ay(\cdot+\tau)-Ay\in H^1_{loc}$
and, using $P(t+\tau)y(t+\tau)-P(t)y(t)=P(t+\tau)w_\tau(t)+(P(t+\tau)-P(t))y(t)$,
$$(Aw_\tau)'=-w_\tau+P(\cdot+\tau)w_\tau+\Delta_\tau P\;y,\qquad\Delta_\tau P(t):=P(t+\tau)-P(t).$$
Let $v:=\chi w_\tau$ (extended by $0$). Then $v\in L^2\cap L^p(\mathbb R;\mathbb H)$ (B1), $Av\in H^1(\mathbb R;\mathbb H)$, and
$$(Av)'+v-P_0v=\chi_1\bigl(P(\cdot+\tau)-P_0\bigr)v+F_2,\qquad F_2:=\chi'Aw_\tau+\chi\,\Delta_\tau P\,y .$$
For $|t-t_0|<h$ and $\tau\le h$ we have $|t+\tau-t_0|<2h$, so $\|\chi_1(P(\cdot+\tau)-P_0)\|\le\varepsilon$. By §4.3 and
Corollary F, $\|v\|_p\le\varepsilon K_p(\gamma)\|v\|_p+K_p(\gamma)\|F_2\|_p$, and since $\|v\|_p<\infty$ (B1),
$\|v\|_p\le2K_p(\gamma)\|F_2\|_p$. We estimate $F_2$ on $I:=(t_0-h,t_0+h)$, with $I':=(t_0-h,t_0+2h)$:
- $Aw_\tau(t)=\int_t^{t+\tau}(Ay)'$ and $\|(Ay)'\|\le(1+\gamma)\|y\|$ a.e., so by Minkowski's integral inequality
  $\|\chi'Aw_\tau\|_{L^p}\le\|\chi'\|_\infty(1+\gamma)\,\tau\,\|y\|_{L^p(I')}$.
- For $t\in I$: $\|\Delta_\tau P(t)\|\le H\|x(t+\tau)-x(t)\|^\alpha\le H\bigl(\tau^{1-1/p}\|y\|_{L^p(I')}\bigr)^\alpha$, so
  $\|\chi\Delta_\tau P\,y\|_{L^p}\le H\|y\|_{L^p(I')}^{1+\alpha}\,\tau^{\beta}$.

Since $\tau\le h\le1$ and $\beta\le1$, $\tau\le\tau^\beta$, and therefore
$$\|y(\cdot+\tau)-y\|_{L^p(t_0-h/2,\,t_0+h/2)}\le\|v\|_p\le M\tau^\beta\quad(0<\tau\le h),\qquad
M:=2K_p(\gamma)\bigl(\|\chi'\|_\infty(1+\gamma)\|y\|_{L^p(I')}+H\|y\|^{1+\alpha}_{L^p(I')}\bigr)<\infty .$$
Apply Lemma E with $E=\mathbb H$, $a:=t_0-\frac h2$, $\tau_0:=\frac h4$, $b:=t_0+\frac h4$ (so $(a,b+\tau_0)=(t_0-\frac h2,t_0+\frac h2)$
and $u=y\in L^p((a,b+2\tau_0))$): $y$ agrees a.e. on $(t_0-\frac h2,t_0+\frac h4)$ with a function $\tilde y$ that is
$(\beta-\frac1p)$-Hölder there. Continuous representatives on overlapping windows agree on the overlaps (two continuous
functions equal a.e. are equal), so finitely many windows give a continuous $\tilde y$ on any compact $[a',b']\subset(0,\infty)$,
$(\alpha-\frac{1+\alpha}p)$-Hölder there (on pairs closer than the Lebesgue number of the cover directly, on farther pairs
trivially from boundedness). Since $x$ is absolutely continuous with $x'=y=\tilde y$ a.e.,
$x(t)-x(s)=\int_s^t\tilde y$, so $x\in C^1$ with $x'=\tilde y$. Letting $p\to\infty$, every $\theta<\alpha$ is reached. $\square$

## 7. Consequences for the sub-question

**Corollary B3 (answer)** [proved, from B2]. In the sheet's Lipschitz version, let $\gamma<1$ and let $\mathcal G\in C^1$
with $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$ and $D\mathcal G$ α-Hölder on bounded sets for some $\alpha\in(0,1]$ (in
particular $\mathcal G\in C^{1,1}$, or $\mathcal G\in C^2$ with $D^2\mathcal G$ bounded on bounded sets). Then for every bounded
self-adjoint $A$, every bounded (decaying or not) weak solution is locally Lipschitz on $(0,\infty)$, indeed $C^{1,\theta}_{loc}$
for every $\theta<\alpha$. So:
- direction (ii) holds, in the strongest form asked, without the commutation hypothesis and without any smallness of $\gamma$
  depending on $\alpha$;
- direction (i) is impossible for every $\gamma<1$ (for any $A$, in particular $A=\mathrm{diag}(2^{-n})$), and at $\gamma=1$ even
  $C^\infty$ nonlinearities give no regularity (B5);
- the verified example (v) ($\mathcal G\in C^1$, $\sup\|D\mathcal G\|\le\gamma$ for every $\gamma>0$, non-Lipschitz solution) is
  sharp in the Hölder scale of $D\mathcal G$: $C^1$ is not enough, $C^{1,\alpha}$ for any $\alpha>0$ is enough;
- the integer case $r=2$ of NZ Remark 1.4 (stated there without proof) is now covered, in the weaker form "$C^1$ solutions",
  by B2 with $\alpha=1$; the paper's open-problems paragraph no longer needs to "grant" that remark.

**Remark B4 (the range of γ)** [proved]. Lemma F, Corollary F and Lemma H need only $\gamma<1$, and the paper's
Lemma `lem:NZH1` (which needs $\gamma\le\frac14$) is not used; so B1–B3 hold for every $\gamma<1$, and by B5 the range cannot
be enlarged. (An earlier version of this file made the range $\frac14<\gamma<1$ conditional on NZ Remark 1.2; Lemma H
removes that condition.)

**Remark B5 ($\gamma=1$)** [proved]. For $A=0$ and the linear (hence $C^\infty$) map $\mathcal G=\mathrm{Id}$, every bounded
measurable $x$ is a weak solution ($0=-x+x$), e.g. $x=v\mathbf 1_{(0,1)}$, $v\ne0$; so no regularity holds at $\gamma=1$, and the
range $\gamma<1$ in B1–B3 cannot be enlarged. (The same example appears in `paper/backward-uniqueness` Remark `rem:one` and in
the proof of Corollary `cor:threshold` of `paper/nonsmooth-decay`.)

**Remark B4′ (the $W^{1,p}$ thresholds)** [proved, from H, B1 and B5]. The paper defines $\gamma_p^{\mathrm{opt}}$ for
Lipschitz nonlinearities (H$_\gamma$) and $2<p<\infty$, and proves $c_0/p\le\gamma_p^{\mathrm{opt}}\le C/\sqrt p$ (Corollary
`cor:threshold`). Define $\gamma_p^{\mathrm{opt},C^1}$ in the same way, with (H$_\gamma$) replaced by (C$^1_\gamma$). Then
$\gamma_p^{\mathrm{opt},C^1}=1$ for every $p<\infty$ (B1 for every $\gamma<1$; B5 at $\gamma=1$, since $\mathcal G=\mathrm{Id}$ is $C^1$), and for
Lipschitz nonlinearities the same definition with $p=2$ gives threshold $1$ (Lemma H; B5). So the decay
$\gamma_p^{\mathrm{opt}}\le C/\sqrt p$ is a feature of merely Lipschitz nonlinearities and of $p>2$: the power blow-up of
Theorem `thm:power` has no $C^1$ analogue for any $\gamma<1$.

## 8. The modulus of continuity: a conjecture (B6) [heuristic only, not proved]

B2 needs a power modulus: its proof converts $L^p$ bounds into $L^\infty$ through $\beta>1/p$, and a logarithmic modulus gives
nothing. Example (v) has, along the curve near the singular point, $\|D\mathcal G(x(t))\|\asymp N(t)^{-1/2}$ with
$N(t)\asymp\log_2\frac1{|t-1|}$ and $\|x(t)-x(1)\|\asymp|t-1|\sqrt{N(t)}$, i.e. a modulus $\omega(r)\asymp(\log\frac1r)^{-1/2}$,
for which $\int_0\omega(r)^2\frac{dr}r=\infty$, barely. Heuristic: at time scale $2^{-k}$ the variation of $P$ is
$\omega_k:=\omega(2^{-k})$ and drives the modes of $A$ of that scale; responses at different scales are orthogonal, so the speed
squared is multiplied by about $1+c\,\omega_k^2$ per scale and stays bounded iff $\sum_k\omega_k^2<\infty$. In example (v) the
speed squared indeed grows like $\prod_{k\le N}(1+c/k)\asymp N$. **Conjecture:** if the modulus ω of $D\mathcal G$ on bounded
sets satisfies $\int_0\omega(r)^2\,dr/r<\infty$ and $\gamma<1$, every bounded weak solution is locally Lipschitz.
Variants of the Theorem 1 construction with amplitudes $\Lambda_n=n^{-1/2}$ give $\omega_k\asymp(k\log k)^{-1/2}$, still with
$\sum_k\omega_k^2=\infty$, consistent with the conjecture.

## 9. What would change on the N180 sheet

- Replace "Also open: non-Lipschitz examples with $\mathcal G\in C^{1,\alpha}$" by a new verified item, once audited:
  "(vii) ($C^{1,\alpha}$ threshold) Let $\gamma<1$ and $A$ bounded self-adjoint. If $\mathcal G(0)=0$ and
  $\mathrm{Lip}(\mathcal G)\le\gamma$, every bounded weak solution is continuous and $H^1_{loc}$. If $\mathcal G\in C^1$,
  $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$, then every bounded weak solution has $x'\in L^p_{loc}$ for all $p<\infty$; if
  moreover $D\mathcal G$ is α-Hölder on bounded sets for some $\alpha\in(0,1]$, every bounded weak solution is
  $C^{1,\theta}_{loc}$ for every $\theta<\alpha$. At $\gamma=1$ none of this holds ($A=0$, $\mathcal G=\mathrm{Id}$). Hence (v) is
  sharp in the Hölder scale, and there are no non-Lipschitz examples with $\mathcal G\in C^{1,\alpha}$."
- New "Also open": the sharp modulus of continuity for $D\mathcal G$ (square-Dini conjecture B6; the proof of B2 needs a power
  modulus, since it passes through $L^p$ with $p<\infty$); the endpoint $\theta=\alpha$ in B2 (not attempted); the gap $c/p$ vs
  $C/\sqrt p$ for Lipschitz $\mathcal G$ (unchanged); $C^1$ versions of (ii)–(iii) (O1″, unchanged; B1 is consistent with them).
- Paper (`paper/nonsmooth-decay/main.tex`):
  - the sentence after Theorem `thm:sobolev` (l. 619, "The same proof with $\mathcal G\in C^1$ … gives nothing more") should be
    corrected: for $\mathcal G\in C^1$ the family $D\mathcal G(x(t))$ is continuous, and freezing it gives $x'\in L^p_{loc}$ for all
    $p$ (B1);
  - the open-problems paragraph "Intermediate regularity" (l. 776) is answered negatively by B2 (no such $\mathcal G$, for any
    $\alpha\in(0,1)$, and even with $D\mathcal G$ only Hölder on bounded sets); its last sentence no longer needs to grant NZ
    Remark 1.4;
  - introduction, l. 154 ("a $C^1$ nonlinearity … gives $H^1_{loc}$ solutions, but not necessarily $C^1$ or Lipschitz ones"):
    can be sharpened to "gives $W^{1,p}_{loc}$ solutions for every $p<\infty$ (B1), but not necessarily Lipschitz ones";
    Corollary `cor:C1` then shows that B1 is sharp ($x'\notin L^\infty_{loc}$);
  - Remark `rem:C1`(b) and Corollary `cor:threshold`: add B3 (every $C^{1,\alpha}$ nonlinearity gives $C^{1,\theta}$ solutions, so
    a sub-power modulus of $D\mathcal G$ along the curve, like the logarithmic one there, is forced in any non-Lipschitz example)
    and B4′ (no $p$-dependence for $C^1$ nonlinearities);
  - l. 289 ("We use Lemma `lem:NZH1` only as stated, for $\gamma\le\frac14$"), l. 101 ("for $\gamma\le\frac14$ no bounded
    solution is less regular than $H^1$ on $(\delta,\infty)$"), l. 127 ("Theorem C is optimal in this respect; for
    $\frac14<\gamma<1$ see the comment after Lemma `lem:NZH1`") and the remark after `thm:sobolev` ("For $p=2$ the conclusion
    holds with $\gamma=\frac14$"): Lemma H and Remark H′ give all of Lemma `lem:NZH1` except the exponential rate for every
    $\gamma<1$; so these statements hold for every $\gamma<1$, and Theorem C is optimal (null singular set) for every $\gamma<1$.
- Lemma M′ also gives a second proof of Lemma `lem:multiplier` (case $P_0=0$), without the spectral theorem.

## 10. Status of the work plan

- Literature: done (§1). Decisive computation: done (§2). Direction (ii): proved (§4–§7). Direction (i): impossible (B3).
- Numerics: done (§11), consistent with Lemma F and (K).
- Self-audit (01:10–01:17 PST): every step of §4–§6 re-derived. Checked in particular: the identities
  $i\omega Am=I-(I-P_0)m$, $m\,i\omega A=I-m(I-P_0)$ and $m''=2m(iA)m(iA)m$; the conjugation symmetry; that §4.3 needs only
  $v\in L^2$, $Av\in H^1$ (no invertibility of $A$); that $\chi'Ay\in L^\infty$ because $Ay=-x+\mathcal G(x)$ is bounded even
  when $y$ is not (this is the key point of B1); that the contraction is applied in $X=L^2\cap L^p$ and identified with $v$
  through uniqueness in $L^2$, so no a priori $L^p$ bound is used; the window bookkeeping ($|t-t_0|<h$, $\tau\le h$ ⇒
  $|t+\tau-t_0|<2h$; $(a,b+\tau_0)=(t_0-\frac h2,t_0+\frac h2)$; $u\in L^p(a,b+2\tau_0)$); the telescoping identity and constants in
  Lemma E; that only the Hölder bound of $D\mathcal G$ on the ball of radius $\|x\|_\infty$ is used; all citations to the paper
  (`lem:NZH1` with (H$_{1/4}$), `thm:BCP`, `lem:multiplier`, `thm:sobolev` l. 619, `thm:power`, `cor:threshold`,
  `rem:C1`(c), `rem:one` of `paper/backward-uniqueness`) and to the NZ source (Remarks 1.2, 1.4, Theorem 1.3, step 3).
  The multiplier step now has a self-contained proof (Lemma M′) from the paper's `thm:BCP`; Weis's theorem is a second route.
- Lemma H (added after the audit, 01:18–01:22 PST) replaces the paper's Lemma `lem:NZH1` in Lemma C, which extends B1–B3 from
  $\gamma\le\frac14$ to $\gamma<1$. Checked: $v=\chi(x(\cdot+\tau)-x)\in L^2$ and $Av\in H^1$ need only $x\in L^\infty$ and
  $Ax\in H^1_{loc}$; the pointwise bound $\|\chi\,\Delta_\tau\mathcal G(x)\|\le\gamma\|v\|$ uses $\chi\ge0$; the bound
  $\|Aw\|\le(1+\gamma)\|x\|_\infty\tau$ uses only the equation; the passage from difference quotients to a weak derivative is
  done with vector test functions and Riesz representation in $L^2(I;\mathbb H)$. Consistency: for $A=0$ the lemma says
  $x=\mathcal G(x)$ forces $x=0$, and at $\gamma=1$ the absorption step fails, as it must (B5).

## 11. Numerical checks [numerical — evidence only]

Script `code_B/check_frozen_symbol.py`, output `code_B/check_frozen_symbol_output.txt` (run with `nice -n 10`, two threads,
34 s). Couplings $P_0$ with $\|P_0\|=\gamma$, none commuting with $A$: a Gaussian matrix, the down-shift $e_n\mapsto e_{n+1}$ and
the up-shift, rank-one maps (mode $0$ → all modes, all modes → mode $0$), and a strictly upper triangular (nilpotent,
strongly non-normal) matrix; $A=\mathrm{diag}(2^{-n})$ and the indefinite $A=\mathrm{diag}((-1)^n2^{-n})$, $n<N$.

(a) Lemma F: on 800 frequencies $|\omega|\in[10^{-3},2^{N+4}]$, the largest ratios of $\sup_\omega\|m\|$, $\sup\|\omega m'\|$,
$\sup\|\omega^2m''\|$ to the bounds $\frac1{1-\gamma}$, $\frac2{(1-\gamma)^2}$, $\frac8{(1-\gamma)^3}$ were

| $N$ | γ=0.25 | γ=0.5 | γ=0.9 |
|---|---|---|---|
| 12 | 0.988 / 0.169 / 0.050 | 0.953 / 0.108 / 0.022 | 0.528 / 0.013 / 0.001 |
| 24 | 0.997 / 0.169 / 0.050 | 0.986 / 0.108 / 0.022 | 0.734 / 0.015 / 0.001 |
| 40 | 0.999 / 0.169 / 0.050 | 0.994 / 0.108 / 0.022 | 0.855 / 0.015 / 0.001 |

and a random search over 300 sparse random $P_0$ ($N=10$, $\gamma=0.9$) gave $\max\|\omega m'\|/\text{bound}=0.025$. All ratios are
$\le1$; the bound on $\|m\|$ is nearly attained for small γ, the derivative bounds are far from sharp.

(b) Kernel for $A=\mathrm{diag}(2^{-n})>0$: $K(t)=A^{-1/2}e^{-tC}A^{-1/2}\mathbf 1_{t>0}$ with the accretive
$C=A^{-1/2}(I-P_0)A^{-1/2}$ (360 values of $t\in[2^{-N-4},50]$). Maximum over the six couplings:

| γ | $N$=10 | 20 | 30 | 40 |
|---|---|---|---|---|
| 0.25: $\sup t\|K\|$ / $\sup t^2\|K'\|$ | 0.416 / 0.609 | 0.416 / 0.604 | 0.416 / 0.598 | 0.416 / 0.597 |
| 0.9: $\sup t\|K\|$ / $\sup t^2\|K'\|$ | 1.480 / 2.291 | 1.638 / 2.532 | 1.659 / 2.570 | 1.661 / 2.576 |

($P_0=0$ gives $1/e=0.368$ and $4/e^2=0.541$.) The values saturate as $N$ grows, so the kernel bounds behind
Lemma M′ are dimension-free for these non-normal couplings, as (K) predicts; the growth from $\gamma=0.25$ to $0.9$ is
consistent with the factor $(1-\gamma)^{-3}$ being far from sharp.
