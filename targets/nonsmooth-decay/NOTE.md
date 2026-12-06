# Target nonsmooth-decay — bounded decaying solutions that are not smooth, for Lipschitz $\mathcal G$ (P134-Q1, Lipschitz version)

Status: literature verdict STILL OPEN (catalog/openness/F_operators_pde.md, block P134-Q1). Note written 2026-12-06 by the
note-writer (= constructor A). Claim tags: [proved], [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
F. Nazarov, K. Zumbrun, *Instantaneous smoothing and exponential decay of solutions for a degenerate evolution equation with
application to Boltzmann's equation*, Kinet. Relat. Models 15 (2022) 729–752, arXiv:2203.14862, §5 "Discussion and open problems",
2nd paragraph, p. 18 (TeX `data/src/P134/main.tex`, l. 1782–1784):

> An interesting remaining open problem is to construct $L^\infty$ decaying solutions of (1.1) that are not small in $H^1$, i.e.,
> backward extensions of the manifold of $H^1$ solutions constructed in [PZ1]. (Here, we showed that solutions that are eventually
> small in $L^\infty$ in fact decay to this manifold, but did not produce any such.)

Context, same section (l. 1776–1780): "due to allowed degeneracy of $A$, there is in general no gain in regularity in solutions of the
linear inhomogeneous problem $(d/dt)Ax+x=f$ [...] the Fourier multiplier $(i\omega A+\mathrm{Id})^{-1}$ is bounded on $L^p$ for
$1<p<\infty$, but not $p=1$ or $\infty$". Remark 1.4 (l. 497): "For $\mathcal G\in C^r$, we obtain instantaneous
$H^r_{loc}/C^{r-1}_{loc}$ smoothing by the same argument."

Setting. $\mathbb H$ real separable Hilbert space, $A$ bounded self-adjoint, equation (1.1) $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$.
Weak $L^2_{loc}$ solution: $x\in L^2_{loc}((0,\infty);\mathbb H)$, $Ax\in H^1_{loc}$, (1.1) in $L^2_{loc}$. NZ Theorem 1.3: if
$\mathcal G\in C^\infty$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\frac14$, all $D^k\mathcal G$ bounded (1.2), every bounded weak
solution is $C^\infty$ on $(0,\infty)$ and decays exponentially with all derivatives.

## 2. Precise statements attacked (interpretation fixed by the coordinator)
The coordinator's version of P134-Q1: *bounded decaying solutions that are not smooth, for globally Lipschitz $\mathcal G$ with small
constant.* Hypotheses (H$_\gamma$): $\mathcal G:\mathbb H\to\mathbb H$, $\mathcal G(0)=0$, $\mathrm{Lip}(\mathcal G)\le\gamma$, $\gamma$ small
(e.g. $\le\frac14$), no differentiability. "Decaying": $\|x(t)\|\to0$ (we aim at exponential decay). Hierarchy of "not smooth":
(S1) not $C^\infty$ / not $C^2$; (S2) not $C^1$ on $(0,\infty)$; (S3) not locally Lipschitz near some $t_0>0$ / not differentiable at
some $t_0$; (S4) nowhere locally Lipschitz (non-differentiable on a dense set). Positive-measure non-differentiability is impossible
(see §3, N0).

- **Q-A (main).** For $A$ injective and not boundedly invertible (NZ's case of interest), and every $\gamma>0$: is there $\mathcal G$
  satisfying (H$_\gamma$) and a bounded, decaying weak solution with property (S3)? (S4)?
- **Q-B (characterisation).** For which bounded self-adjoint $A$ are all bounded solutions (for all $\mathcal G$ with
  $\mathrm{Lip}<1$) locally Lipschitz / $C^1$?
- **Q-C (positive regularity).** Which regularity *does* hold under (H$_\gamma$): $H^1_{loc}$ (NZ), $W^{1,p}_{loc}$ for $\gamma\le\gamma_p$?
- Out of scope: NZ's literal question for a *given* nonlinearity (bilinear $B(x,x)$): existence of bounded solutions outside the
  small-$H^1$ manifold of Pogan–Zumbrun. For $\mathcal G=0$ it is trivial: $e^{-tA^{-1}}h$, $h\in\Sigma_s\setminus\mathrm{Ran}|A|^{1/2}$
  (cataloguer); the obstruction in general is $L^\infty$ control.

## 3. Known results (verified in the sources)
- N0 [proved in NZ, steps 1–2 of the proof of Thm 1.3, TeX l. 662–725; they use only $|\mathcal G(x)|\le\frac14|x|$ and
  $|\Delta_\tau\mathcal G(x)|\le\frac14|\Delta_\tau x|$, i.e. (H$_{1/4}$), not smoothness]: every bounded weak solution satisfies (after
  normalising $\|A\|=1$, $\|x\|_\infty\le1$) $\int_t^\infty\|x\|^2\le e^{-t}$, $\int_t^\infty\|x'\|^2\le 4/t$ $(0<t<1)$, $\le4e\,e^{-t}$ $(t\ge1)$,
  $\|x(t)\|^2\le Ce^{-t}$. So $x\in H^1_{loc}((0,\infty);\mathbb H)$, continuous, differentiable a.e., exponentially decaying.
- NZ Remark 1.4: $\mathcal G\in C^r$ gives $H^r_{loc}/C^{r-1}_{loc}$. Hence any example of (S2) needs $\mathcal G\notin C^2$ (bounded
  derivatives), and $\mathcal G\in C^\infty$ with (1.2) gives $C^\infty$.
- `paper/backward-uniqueness` (FINAL; labels refer to its main.tex): reduction (Lemma `lem:reduction`): a continuous curve $x$ with $Ax\in C^1$ is a solution for some
  $\Lambda$-Lipschitz $\mathcal G$ iff $g:=(Ax)'+x$ satisfies the chord condition $\|g(s)-g(t)\|\le\Lambda\|x(s)-x(t)\|$ (Kirszbraun–Valentine).
  Its spiral (Thm `thm:main`) and transport (Thm `thm:further`) solutions are $C^1$ in time. Closed-range $A$: reduction to a
  Lipschitz ODE plus a Lipschitz constraint (Prop. `prop:closed` there).
- `paper/smooth-backward-uniqueness` (FINAL): analytic $\mathcal G$ gives real-analytic solutions (not used here).

## 4. Case split / sub-questions
1. (S1) trivial already for $A=I$ on $\mathbb R^3$ (solutions are $C^{1,1}$, not $C^2$); (S2) trivial if $\ker A\ne0$
   ($A=\mathrm{diag}(1,1,0)$). Both embed into injective-not-invertible $A$ only for (S1).
2. Main case: $A$ injective, not boundedly invertible. Mechanism A (this file): **clock + dyadic forcing shells** — a free
   slow mode makes the curve bi-Lipschitz in time, so every time-Lipschitz forcing $g$ is admissible; forcing bumps of duration
   $\alpha_n$ on the modes $\alpha_n=2^{-n}$, all ending at $t_0$, give $x_n'(t_0)\approx$ const for all $n$ (the unboundedness of
   $(i\omega A+I)^{-1}$ on $L^\infty$).
3. General $A$ via spectral pieces; negative spectrum via time-reversed shells; dense set of singular times via disjoint mode families.
4. Positive side: closed range $\Rightarrow$ Lipschitz; $W^{1,p}_{loc}$ for small $\gamma$ via the operator-valued Mikhlin theorem.

## 5. Forbidden / false routes
- No example of (S2)–(S4) with $\mathcal G\in C^2$ with bounded derivatives [conditional on NZ Remark 1.4, stated there without
  proof], nor with closed-range $A$ (then $x$ is Lipschitz, N4), nor with $A\le0$ (then the only bounded solution is $0$;
  constructor_A Lemma 5.2, via NZ Lemma 2.3).
- Non-differentiability on a set of positive measure is impossible ($H^1_{loc}$, Radon–Nikodým property of $\mathbb H$).
- Spirals/transport bumps of the backward-uniqueness paper are $C^1$; they give only (S1).
- The chord condition must hold for all pairs, including $t=\infty$ (the point $0$).

## 6. Claims ledger
(All "[proved]" below = complete proof written in `constructor_A.md`. Audited by `audit_hostile.md` (no fatal error; its fixes F1–F6
are applied in `constructor_A.md`) and, for N1–N4, by `blind_reconstruction.md`. Verification status per claim: §7.)
- N0 [proved, NZ] $H^1_{loc}$ + exponential decay under (H$_{1/4}$).
- N1 [proved, constructor_A §2, Theorem 1; numerics `code_A/check_shells.py`] Main theorem: $A=\mathrm{diag}(2^{-n})_{n\ge0}$; for all
  $\gamma,\varepsilon>0$ an explicit $x$ and $\mathcal G$ with (H$_\gamma$), $\|x(t)\|\le\varepsilon e^{-t}$, equation at every $t$,
  $C^\infty$ on $[0,\infty)\setminus\{1\}$, $\|x(1\pm h)-x(1)\|\ge c\,h\sqrt{\lfloor\log_2(1/h)\rfloor}$: not differentiable at $1$, not
  Lipschitz near $1$, not $C^1$; $\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$. Linear prototype: PZ1 Example 4.7 (for $\Gamma=\mathrm{diag}(-e^{-n})$
  a bounded forcing gives unbounded responses); Theorem 1 applies the same multiplier to $g'$ instead of $g$.
- N2 [proved, constructor_A §3, Theorem 2] Same for every bounded self-adjoint $A$ with non-closed range and
  $\sigma(A)\cap(0,\infty)\neq\emptyset$, with decay $\|x(t)\|\le Ce^{-ct}$ (spectral pieces; negative spectrum via time-reversed shells).
- N3 [proved, constructor_A §4, Theorem 3 and Remark 4.1] Dense version (S4): non-differentiable on a dense subset of $(1,2)$; by Baire
  the non-Lipschitz set is a dense $G_\delta$ in $(1,2)$, hence residual and uncountable, and null (argument of `blind_reconstruction.md`, D1).
- N4 [proved, constructor_A §5, Prop. 5, Lemma 5.2, Examples 5.1, Cor. 6] Closed range $\Rightarrow$ Lipschitz; boundedly invertible
  $\Rightarrow C^{1,1}$; $A\le0\Rightarrow x=0$; (S1)/(S2) toy examples; characterisation of $A$ (Q-B).
- N5 [proved modulo BCP (the Benedek–Calderón–Panzone vector-valued CZ theorem), constructor_A §6, Theorem 7] $x'\in L^p_{loc}$ for
  $\gamma\le\gamma_p$, $\gamma_p\gtrsim1/p$ independent of $A$. Its input, Lemma 6.1 (uniform $L^p$ bound for $(i\omega A+I)^{-1}$,
  $1<p<\infty$), is KNOWN: PZ1 §4; Pogan–Zumbrun arXiv:1701.04443; Zumbrun arXiv:1612.06489; NZ §5.
- N6 [proved, constructor_A §7, Remark 8; $C^{1,1}$ part sketched] the backward-uniqueness spiral is $C^{1,1}$ but not $C^2$.
- N7 [proved, constructor_A §8, Theorem 9; numerics `code_A/check_power.py`] power-law blow-up $\|x'(t)\|\ge c|t-1|^{-\beta}$,
  $\beta\ge c_*\gamma^2$, $c_*=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$ ($C_*=329.55$ for the bump profile). Corollary 10 [proved modulo
  BCP]: $c/p\le\gamma_p^{\rm opt}\le\min\{1,(c_*p)^{-1/2}\}\le c_*^{-1/2}p^{-1/2}$ for all $p>2$, $c_*^{-1/2}\approx388$ (the bound $1$ from
  $A=0$, $\mathcal G=\mathrm{Id}$).
- N8 [proved, constructor_A §9, Lemmas 9.1–9.2] along the Theorem 1 trajectory the forcing is $o(1)$-Lipschitz near $x(1)$ (Lemma 9.1);
  the data $(f,D)$ form a $C^1$ Whitney jet, i.e. satisfy condition (W) of Johanis–Zajíček, with $\sup\|D\|\le\gamma_0$ and $D\to0$ at
  $x(1)$ (Lemma 9.2 [proved; argument of `audit_hostile.md` §3.9]).
- N9 [audit claim (`audit_hostile.md` §3.10), under independent blind check; constructor_A Corollary 9.3; not tagged proved] Theorem 1
  with $\mathcal G\in C^1(\mathbb H;\mathbb H)$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$: N8 plus the $C^1$ Whitney extension
  theorem of Johanis–Zajíček (J. Funct. Anal. 289 (2025), no. 9, 111061, arXiv:2403.14317, Thm 34; constant absolute for $\ell^2$),
  applied with $\gamma_0=\min\{1,\gamma/(16C^3)\}$. This replaces the former "missing Lemma M".
- Open: (O1′) a non-Lipschitz example with $\mathcal G\in C^{1,\alpha}$ (not from Theorem 1: its jet has only a logarithmic modulus);
  (O1″) $C^1$ versions of Theorems 2–3 (need analogues of Lemma 9.1: plausible, unchecked; for Theorem 9 the analogue fails);
  (O2) exponent gap $p^{-1}$ vs $p^{-1/2}$; (O3) uncountable singular sets — settled by N3 (dense $G_\delta$); refined: prescribe the
  singular set (a given closed null set, or positive Hausdorff dimension); (O4) NZ's literal bilinear question.
- Scope (hostile audit §1): all of this answers the Lipschitz reformulation of §2, not NZ l. 1782 literally. Under (1.2) every
  bounded solution is $C^\infty$ (NZ Thm 1.3); Theorem 1's solution is $O(\varepsilon)$ in $H^1$; and "small" has no meaning in the
  Lipschitz class, since (H$_\gamma$) is invariant under $x\mapsto\lambda x$, $\mathcal G\mapsto\lambda\mathcal G(\cdot/\lambda)$.

## 7. Verification status (2026-12-06; coordinator verdict in `AUDIT.md`)
- **VERIFIED (hostile + blind):** N1–N3 = Theorems 1–3 (Theorem 2 in the precise form above; Theorem 3 with the dense-$G_\delta$
  strengthening), together with Proposition 5, Lemma 5.2 and Corollary 6 (ledger N4). Corollary 6 is assembled from Proposition 5,
  Lemma 5.2 and Theorem 2: the blind reconstruction verified these ingredients, and the hostile audit verified the assembly.
- **Hostile VALID; second blind check running:** Theorem 7, Remark 8, Theorem 9, Corollary 10 (N5–N7), and the $C^1$ corollary
  (N9, still tagged only as an audit claim).
- Hostile VALID, outside both lists above: Lemma R, Examples 5.1, Lemma 6.1 (KNOWN); Lemmas 9.1–9.2 (N8), which feed N9.
- Fixes F1–F6 of `audit_hostile.md` §2 are applied in `constructor_A.md`. Blind D2 (= F5) is applied; blind D3 and D4 concern only
  the summary wording given to the blind checker ($\gamma<1$ is needed for closed range; Theorem 2 decays like $Ce^{-ct}$).
