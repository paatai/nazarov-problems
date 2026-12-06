# Target backward-uniqueness — can backward uniqueness fail for Lipschitz $\mathcal G$? (P134-Q3)

Status: literature verdict STILL OPEN (catalog/openness/F_operators_pde.md). Attack launched 2026-12-05 21:50 PT.
Locked note maintained by the coordinator. Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
F. Nazarov, K. Zumbrun, *Instantaneous smoothing and exponential decay of solutions for a degenerate evolution equation with
application to Boltzmann's equation*, arXiv:2203.14862 (2022), §5, third paragraph (TeX source `data/src/P134/`, lines ~1790–1796):

> We note that forward uniqueness of small $L^\infty(0,+\infty)$ solutions holds for $\mathcal{G}$ Lipschitz with small Lipschitz norm,
> by essentially the same argument as in step 1 of the proof of Theorem [main] applied to the error equation governing $e:=x_1-x_2$,
> where $x_1$ and $x_2$ are two solutions with $x_1(0)=x_2(0)$. [...] Thus, an interesting preliminary question is whether backward
> uniqueness of small $L^\infty(0,+\infty)$ solutions can fail for the same class of Lipschitz $\mathcal{G}$ with small Lipschitz norm.

Setting (§1): $\mathbb H$ separable Hilbert space, $A:\mathbb H\to\mathbb H$ bounded self-adjoint (the case of interest: one-to-one but not
boundedly invertible), equation $\frac{d}{dt}(Ax) = -x + \mathcal G(x)$ (1.1); a weak $L^2_{loc}$ solution is $x\in L^2_{loc}((0,\infty);\mathbb H)$
with $Ax\in H^1_{loc}((0,\infty);\mathbb H)$ and (1.1) in $L^2_{loc}$. Main theorem: $\mathcal G\in C^\infty$, $\mathcal G(0)=0$,
$\sup\|D\mathcal G\|\le 1/4$ (or $\le\gamma$ small), bounded higher derivatives; small $L^\infty$ solutions decay exponentially and are $C^\infty$.

## 2. Precise question
Do there exist $\mathbb H$, $A$ (bounded self-adjoint, injective, not boundedly invertible), a Lipschitz $\mathcal G:\mathbb H\to\mathbb H$ with
$\mathcal G(0)=0$ and $\mathrm{Lip}(\mathcal G)\le\gamma$ (any prescribed small $\gamma>0$, e.g. $1/4$), and two weak solutions $x_1,x_2$ with
$\sup_t\|x_i(t)\|\le\varepsilon$ (any prescribed $\varepsilon$), $x_1=x_2$ on $[t',\infty)$, $x_1\ne x_2$ on a set of positive measure in $(0,t')$?

## 3. Reduction [to be written as a proof]
Take $x_2\equiv 0$. Given a curve $x:[0,\infty)\to\mathbb H$ with $x=0$ on $[t',\infty)$, $x\in L^2_{loc}$, $Ax\in H^1_{loc}$, put
$g:=(Ax)'+x$. If $t\mapsto x(t)$ is injective on $[0,t')$ and $\|g(t)-g(s)\|\le\gamma\|x(t)-x(s)\|$ for all $s,t$ (with $g$ chosen as a
suitable representative, e.g. continuous), then $\mathcal G(x(t)):=g(t)$ is well defined and $\gamma$-Lipschitz on the image (which
contains $0=x(t')$, $g(t')=0$), and Kirszbraun's theorem (Lipschitz maps from subsets of a Hilbert space into a Hilbert space extend
with the same constant) gives $\mathcal G$ on all of $\mathbb H$.

## 4. Heuristic construction (coordinator + openness checker, unverified)
$A=\mathrm{diag}(\alpha_n)$ on $\ell^2$, $\alpha_{n+1}=(1-cL)\alpha_n$ (geometric, ratio close to 1), $x(t)=r(t)e(t)$ with $e(t)$ rotating
from $e_n$ to $e_{n+1}$ during an epoch of length $T_n\approx\alpha_n/L$, $r'\approx -r/\alpha_n$ (natural decay). Then
$g\approx\alpha r e'+(A-\alpha_n)x'$ has size $\lesssim Lr$, $\|g'\|\lesssim L\|x'\|$, the curve is nearly radial (chord-arc), and the total time
$\sum T_n\approx\sum\alpha_n/L<\infty$, so $x$ reaches $0$ at finite $t'$. Energy identity check: $\frac{d}{dt}\langle Ax,x\rangle=-2\|x\|^2+2\langle g,x\rangle$.

## 5. Claims ledger
- B1 [to prove] Theorem: for every $\gamma>0$, $\varepsilon>0$ there is a counterexample as in §2 (with $A$ positive, injective, compact).
- B2 [to check] Which extra hypotheses of the paper does the counterexample satisfy/violate (smoothness of $\mathcal G$ fails necessarily? —
  discuss Q2 = backward uniqueness for smooth $\mathcal G$, still open).
- B3 [optional] Can $\mathcal G$ be taken $C^{1}$ or $C^{1,\alpha}$? What obstruction appears (relation to P134-Q2)?

## 6. Forbidden / false routes
- Finite-dimensional examples are impossible for injective $A$ (cataloguer's remark, not stated in the paper); do not try them.
- The Lipschitz bound must hold for ALL pairs $s,t$ (global), not only infinitesimally; check far-apart pairs and the pair with $x=0$.

## 7. Ledger updates
- 2026-12-05 22:30 PT — B1 [claimed, audit pending]: constructor A (`constructor_A.md`) gives a complete construction: $A=\mathrm{diag}(q^n)$,
  $q=1-\gamma_0/8$, spiral in log-radius parameter, $\mathrm{Lip}(\mathcal G)\le\frac38\gamma_0$, extinction at $t'=(16\pi^2/\gamma_0^2)(1-\gamma_0/16)$;
  key estimate $\|g'\|\le 3k\,(-\tfrac{d}{dt}\|x\|)$ which yields the global Lipschitz bound because $\|x\|$ is strictly decreasing.
  Hostile audit and blind reconstruction (level 1) launched.
- B3 [partial]: spiral mechanisms cannot give $C^{1,\alpha}$ or bounded $D^2\mathcal G$; $C^1$ extension open (one lemma).
- 2026-12-05 23:10 PT — Literature (`literature.md`): B1 NEW AS FAR AS WE CAN TELL; closest prior work Miller (LNM 316, 1973; ARMA 54,
  1974): after $x=(-\Delta)^{1/2}u$ his parabolic example gives the linear time-dependent version $(Ax)'=-x-M(t)x$; B1 adds an autonomous
  globally Lipschitz $\mathcal G$. Also Pliś 1963, Del Santo–Prizzi. No works cite Nazarov–Zumbrun yet.
- B4 [suggested, unverified] P134-Q2 sub-case $A\ge0$, $D\mathcal G$ self-adjoint: backward uniqueness may follow from Lions–Malgrange +
  NZ smoothing (flagged by literature role; not pursued yet).
- 2026-12-05 23:20 PT — B1 **[proved — verified]**: hostile audit VALID + blind reconstruction (level 1) VALID (see AUDIT.md).
  Next: paper under `paper/backward-uniqueness/`.
- 2026-12-05 23:55 PT — constructor B (alt) [claimed, audit pending] (`constructor_B.md`): independent counterexample with A = multiplication
  by s on L²(0,1) (moving bump in log s; δ=γ/16, t′=256/(eγ²)); variants: compact diagonal A (Thm 4.3) and the indefinite kinetic
  operator ξ₁/⟨ξ⟩ (Cor 4.1); positive results: A ≤ 0 ⇒ backward uniqueness (Prop 4.2); A ≥ 0 with G linear or C² gradient ⇒ backward
  uniqueness (settles B4); Q2 for A ≥ 0 reduces to one lemma on a linear equation with C¹ non-self-adjoint coupling, which fails for
  Hölder couplings of exponent < 1 (Prop 5.5). Hostile audit (all claims) + blind reconstruction (C1 indefinite A, C2, C3) launched.
