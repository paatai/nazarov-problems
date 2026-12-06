# Hostile audit (with literature duty): `nonsmooth-decay` (P134-Q1, Lipschitz version)

- **Role:** hostile auditor with literature duty, as defined in `targets/ROLES.md`. **Date:** 2026-12-06.
- **Audited version:** `constructor_A.md` and `NOTE.md` as committed in `48f879a`. Their sha256 prefixes are `e65410613a416744` and
  `0869660c67684e4c`. The outputs in `code_A/` were audited too.
- **Order of work:** I read `blind_reconstruction.md` only after finishing my own checks of Theorems 1–3, and used it only for its
  list of discrepancies (§3.11).
- **Sources:**
  - NZ: Nazarov–Zumbrun, Kinet. Relat. Models 15 (2022), arXiv:2203.14862 (`data/src/P134/main.tex`).
  - PZ1: Pogan–Zumbrun, *Stable manifolds for a class of degenerate evolution equations and exponential decay of kinetic shocks*,
    arXiv:1607.03028.
- **Scratch code:** `/tmp/audit_nsd/`. It is written independently of `code_A/` and is not in the repository. Every number in §4 is
  copied from its outputs.

## 0. Summary

**No fatal error.** Every claim survives.

- **Chord conditions.** These are the only delicate step in Theorems 1, 2, 3 and 9. All of them hold, both by the analytic arguments
  and in independent truncated numerics. The maximal ratios found are 0.9955 against the bound 1 (Theorem 1), 0.540 against 1
  (Theorem 2), 0.303 against 0.577 (Theorem 3) and 0.149 against 0.9996 (Theorem 9).
- **Sense of solution.** The equation holds at every $t$, which is stronger than NZ's weak $L^2_{loc}$ sense.
- **Regularity side.** Lemma 6.1, Theorem 7 and the lower bound of Corollary 10 are correct, modulo the Benedek–Calderón–Panzone (BCP)
  theorem. I checked its hypotheses (§3.6).
- **Fixes.** One minor gap in a proof (F1, Corollary 10), one presentation fix (F2), one sketch to be completed (F3, proof supplied in
  §3.9) and three cosmetic or citation fixes (F4–F6).

**Main literature finding.** The constructor's "Missing Lemma M" (a dimension-free $C^1$ Kirszbraun–Whitney extension) is a
published theorem: Johanis–Zajíček, *On $C^1$ Whitney extension theorem in Banach spaces*, J. Funct. Anal. 289 (2025), no. 9, 111061,
arXiv:2403.14317, Theorem 34. A flawed earlier version is due to Jiménez-Sevilla–Sánchez-González (2013).

- **Consequence:** with Lemma 9.1 and the Whitney-jet property (proof in §3.9), **Theorem 1 holds with $\mathcal G\in C^1(\mathbb H;\mathbb H)$,
  $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|\le\gamma$, for every $\gamma>0$** (§3.10).
- This closes (O1) for Theorem 1. It also shows that NZ's smoothing fails for $C^1$ nonlinearities with small derivative: the solution
  need not even be Lipschitz.
- (O3) is closed too, by the Baire argument in the blind reconstruction (D1). I re-checked that argument (§3.11).

## 1. Verdicts

The novelty column records the result of the literature search in §5.

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma R (reduction to the chord condition, including $t=\infty$) | VALID | KNOWN (`paper/backward-uniqueness`, `lem:reduction`) |
| Lemma S, Lemma 2.1 (bookkeeping) | VALID | routine |
| Theorem 1 ($A=\mathrm{diag}(2^{-n})$, not Lipschitz at $t=1$) | VALID | NEW AS FAR AS WE CAN TELL (the linear mechanism is KNOWN: PZ1 Example 4.7) |
| Theorem 2 (every $A$ with non-closed range and $\sigma(A)\cap(0,\infty)\ne\emptyset$) | VALID | NEW AS FAR AS WE CAN TELL |
| Theorem 3 (non-differentiable on a dense set) | VALID WITH FIXES (F5, cosmetic) | NEW AS FAR AS WE CAN TELL |
| Prop 5 (closed range: Lipschitz; boundedly invertible: $C^{1,1}$) | VALID | KNOWN in substance (same decomposition as `prop:closed` of `paper/backward-uniqueness`) |
| Lemma 5.2 ($A\le0$ implies $x=0$) | VALID | KNOWN in substance (NZ Lemma 2.3 energy identity) |
| Examples 5.1 | VALID | folklore |
| Cor 6 (characterisation of $A$) | VALID WITH FIXES (F2) | NEW AS FAR AS WE CAN TELL, but immediate from Theorem 2 and Prop 5 |
| Lemma 6.1 ($L^p$ bound for $(i\omega A+I)^{-1}$, uniform in $A$) | VALID | KNOWN (PZ1 §4; Pogan–Zumbrun arXiv:1701.04443; Zumbrun arXiv:1612.06489, Lemma `l:linbd`) |
| Theorem 7 ($x'\in L^p_{loc}$ for $\gamma\le\gamma_p$) | VALID, modulo BCP (hypotheses checked) | NEW AS FAR AS WE CAN TELL; routine given Lemma 6.1 |
| Remark 8 (the spiral is $C^{1,1}$, not $C^2$) | VALID ($C^{1,1}$ part is a sketch, checked) | NEW AS FAR AS WE CAN TELL; minor |
| Theorem 9 (power blow-up, $\beta\ge c_*\gamma^2$) | VALID | NEW AS FAR AS WE CAN TELL |
| Cor 10 ($c/p\le\gamma_p^{\rm opt}\le C/\sqrt p$) | VALID WITH FIXES (F1) | NEW AS FAR AS WE CAN TELL |
| Lemma 9.1 and the Whitney-jet claim | VALID (jet property: proof in §3.9, F3) | NEW AS FAR AS WE CAN TELL |
| "Missing Lemma M" | not missing: KNOWN (Johanis–Zajíček 2025, Theorem 34) | n/a |
| $C^1$ version of Theorem 1 (this audit, §3.10) | VALID, modulo that cited theorem | NEW AS FAR AS WE CAN TELL |

**Scope (not an error).** These results answer the coordinator's Lipschitz reformulation of NOTE §2. They do not answer NZ l. 1782
literally, which asks for "$L^\infty$ decaying solutions of (1.1) that are not small in $H^1$".

- NZ's equation carries hypothesis (1.2), $\mathcal G\in C^\infty$. Under it, NZ Theorem 1.3 makes every bounded solution $C^\infty$.
- Theorem 1's solution lies in $H^1((0,\infty))$ with norm $O(\varepsilon)$. Indeed $\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$ is square integrable.
- In the Lipschitz class, "small" has no meaning: hypothesis (H$_\gamma$) is invariant under $x\mapsto\lambda x$,
  $\mathcal G\mapsto\lambda\mathcal G(\cdot/\lambda)$.
- NOTE §2 already lists the literal question as out of scope ((O4)). The results show that NZ's regularity mechanism needs smoothness of
  $\mathcal G$: Lipschitz is not enough, and by §3.10 neither is $C^1$.

## 2. Fixes (all minor and fully specified)

**F1 (Corollary 10, upper bound for small $p$).**

- **Gap.** As written, the proof of $\gamma_p^{\rm opt}\le C/\sqrt p$ only works when $1/(c_*p)\le1$, that is $p\ge1/c_*\approx1.5\cdot10^5$,
  because Theorem 9 is stated for $\gamma\le1$. The corollary claims the bound for all $p>2$.
- **Fix.** Add the bound $\gamma_p^{\rm opt}\le1$ for every $p$. Take $A=0$ and $\mathcal G=\mathrm{Id}$, so $\mathrm{Lip}\,\mathcal G=1$. Every
  bounded measurable $x$ is then a weak solution ($0=-x+x$), for example $x=v\mathbf 1_{(0,1)}$. This is Remark `rem:one` of
  `paper/backward-uniqueness`.
- **Conclusion.** $\gamma_p^{\rm opt}\le\min\{1,(c_*p)^{-1/2}\}\le c_*^{-1/2}p^{-1/2}$ for all $p>2$, so $C=c_*^{-1/2}\approx388$ works.
- **Tags.** Make the tags consistent: the summary says "proved modulo the same CZ theorem", while §8 says "[proved, from Theorems 7
  and 9]". The lower bound uses BCP, so use "[proved modulo BCP]" in both places.

**F2 (Corollary 6).** The statement is in §5, but its proof is at the very end of the file, after §9 (lines 559–562). Move the proof to
directly after the statement. The content is correct.

**F3 (Lemma 9.1, Whitney jet).** The claim that $(f,D)$ is a $C^1$ Whitney jet is tagged "[proved, sketch]". Replace the sketch by the
argument in §3.9. That argument is needed for the $C^1$ corollary in §3.10.

**F4 (constant).** In §8 and Remark 9.1, "$c_*\approx10^{-5}$" should read $c_*=(2C_*^2\ln2)^{-1}\approx6.6\cdot10^{-6}$. With the bump
profile, $C_*=2^{11/4}e^2m_1/J=329.55$. So for $\gamma\le1$ the admissible amplification is $\kappa-1\le4.6\cdot10^{-6}$ and the exponent
$\beta$ is tiny. This is cosmetic.

**F5 (Theorem 3, final chord display).** The proof shows that $g$ is $\Lambda m_1/\sqrt3$-Lipschitz in $t$, because at each time at most
one shell per family is active and $\sum_j4^{-j}=1/3$. The final display then drops the $1/\sqrt3$. It should read
$\|g(s)-g(t)\|\le\Lambda m_1e^2a^{-1}3^{-1/2}\|x(s)-x(t)\|=(\gamma_0/\sqrt3)\|x(s)-x(t)\|$. The stated bound $\gamma_0$ remains true, so
this is cosmetic. The blind reconstruction found the same slip (its D2).

**F6 (citations and framing).**

- **(a) Linear mechanism.** Cite PZ1 Example 4.7 (`e4.7` in the TeX source, l. 1570) as the linear prototype of the shell mechanism.
  There, with $\Gamma=\mathrm{diag}(-e^{-n})$ on $\ell^2$, a bounded forcing produces responses of size
  $\ge\sqrt m\,(e^{-1}-e^{-e})$ for every $m$. Theorem 1 applies the same multiplier to $g'$ instead of $g$.
- **(b) Lemma 6.1.** Present Lemma 6.1 as known: PZ1 §4; Pogan–Zumbrun arXiv:1701.04443 (l. 490); Zumbrun arXiv:1612.06489,
  Lemma `l:linbd`; NZ §5. The uniformity in $A$ is immediate from the Mikhlin bounds $\|m(\omega)\|\le1$ and
  $\|\omega m'(\omega)\|\le\frac12$, which hold for every self-adjoint $A$.
- **(c) Scope.** Any write-up must keep the scope caveat of §1.
- **(d) Lemma M.** Replace "Missing Lemma M" in §9 by the citation in §3.10.
- **(e) O3.** Remove (O3) or refine it as in §3.11.

## 3. Checks performed

### 3.1 Lemma R, Kirszbraun, sense of solution

- **Lemma R.** A continuous injective curve $x$ with $Ax\in C^1$ and $x(t)\to0$, together with $g:=(Ax)'+x$, defines
  $f:S:=x([0,\infty))\cup\{0\}\to\mathbb H$ by $f(x(t))=g(t)$ and $f(0)=0$.
  - $f$ is well defined because the clock coordinate $ae^{-t}$ is strictly decreasing and nonzero.
  - The chord condition $\|g(s)-g(t)\|\le\gamma\|x(s)-x(t)\|$ is required for all $s,t\in[0,\infty]$, including $t=\infty$ (the point
    $0$). The constructor checks the case $t=\infty$ explicitly, and so does my code (ratios 0.008–0.07).
- **Extension.** The Kirszbraun–Valentine theorem holds in real Hilbert spaces of any dimension and gives $\mathcal G$ with the same
  constant and $\mathcal G(0)=0$. Correct.
- **Sense of solution.** Each coordinate solves $\alpha_nx_n'=-x_n+g_n$. The series for $x$ and for
  $(Ax)'=\sum\alpha_nx_n'e_n=-x+g$ converge uniformly. Hence $x\in C([0,\infty);\mathbb H)$, $Ax\in C^1$, and the equation holds at every
  $t$. That is stronger than NZ's weak $L^2_{loc}$ sense.

### 3.2 Theorem 1

- **Chord condition.**
  - **Time-Lipschitz bound (2.2).** Only one shell is active at any time, so $\|g'(t)\|\le\Lambda m_1$ on $[0,1)$. Also
    $\|g(t)\|\le\Lambda\alpha_nM_0\to0$, so $g$ is continuous at $1$. Hence (2.2) holds on $[0,1]$.
  - **Clock lower bound.** $\|x(s)-x(t)\|\ge a|e^{-s}-e^{-t}|\ge ae^{-1}|s-t|$ on $[0,1]$.
  - **Remaining pairs.** For $s<1<t$: $g(t)=g(1)=0$ and $e^{-s}-e^{-t}\ge e^{-s}-e^{-1}$. For $s,t\ge1$: $g=0$.
  - **Result.** $\mathrm{Lip}\le\Lambda m_1e/a=\gamma_0$.
- **Size.** $\|x(t)\|\le\varepsilon e^{-t}$ holds; the clock dominates. Numerically, $\max\|x\|e^t/\varepsilon=0.500$.
- **Lower bound $h\sqrt{\log}$ (item 5).** For $h\le\alpha_n$ the modes $n$ are in their free-decay phase on both sides of $t=1$. Each
  contributes at least $(1-e^{-1})e^{-2}\Lambda Jh$. On the right side the difference is monotone in $t$.
  - Numerically, the shell part alone gives $\|x(1\pm h)-x(1)\|/(c\,h\sqrt{\lfloor\log_2(1/h)\rfloor})$ between $1.27$ and $1.57$ for
    $h=2^{-k}$, $k\in\{1,2,4,8,16,24,32,40,48\}$, with $c=(1-e^{-1})e^{-2}\Lambda J$.
  - The ratio stabilises near 1.56. So the growth is exactly $\sqrt{\log}$: never below the claimed bound, and no faster.
- **Item 6.** $\|x'(t)\|\asymp\sqrt{\log(1/|t-1|)}$, and $x\in C^\infty([0,\infty)\setminus\{1\})$. The latter holds because on
  $[0,1-\delta]$ only finitely many shells are active, and for $t>1$ the free modes have super-exponentially small derivatives.
- **Verdict.** VALID.

### 3.3 Theorem 2 (reduction to spectral pieces)

- **Spectrum.** Non-closed range means that $0$ is an accumulation point of $\sigma(A)$. Case P: the accumulation comes from positive
  spectrum. Case N: it comes only from negative spectrum. A positive spectral value $\lambda_*$ supplies the clock.
- **Pieces.** Each piece $z_k(t)=F_k(t,A)u_k$ is defined by the functional calculus on $H_k=\mathrm{ran}\,E(J_k)$.
  - Smoothness and differentiation under $\int\,d\mu_k$ hold by dominated convergence. The bounds on $\partial_t^mF_k$ are uniform in
    $\alpha\in J_k$.
  - Lemma S with orthogonal summands needs $\sum_k\sup\|z_k\|^2<\infty$ and $\sum_k\sup\|Az_k'\|^2<\infty$. Both hold, since the terms
    are $O(b_k^2)$.
- **Lower bound.** The lower bound on $\|z_k(s)-z_k(t)\|$ uses (3.1), $\min_\rho\rho J_\rho e^{-2\rho}\ge q_*$. Numerically the left side
  is $11.3\,q_*$, against the claimed $q_*$.
- **Negative spectrum.** The shells are anti-causal: for $\alpha<0$ the bounded solution is
  $\frac1{|\alpha|}\int_t^\infty e^{-(s-t)/|\alpha|}g$. The response therefore precedes the forcing and vanishes after it. The clock
  normalisation uses $T=t_0+2b_1$. Correct.
- **Decay.** For $t\ge t_0$ each positive piece decays like $e^{-(t-t_0)/b_k}$, and the clock decays at rate $1/\lambda_*$.
- **Verdict.** VALID.

### 3.4 Theorem 3

- **Structure.** The families $N_j$ are disjoint, and $\Lambda_j=\Lambda2^{-j}$. At most one shell per family is active at a time, which
  gives the bound $\Lambda m_1/\sqrt3$ (see F5).
- **Lower bound.** At each $\tau_j$, the modes in $N_j$ give the lower bound exactly as in Theorem 1.
- **Verdict.** VALID WITH FIXES (F5).

### 3.5 Prop 5, Lemma 5.2, Examples 5.1, Cor 6

- **Prop 5.** Write $\mathbb H=\ker A\oplus\mathrm{ran}\,A$ and $x=u+v$.
  - The constraint $v=\phi(u)$ comes from a $\gamma$-contraction, so $\mathrm{Lip}\,\phi\le\gamma/(1-\gamma)$.
  - $u'=A^{-1}(\ldots)$ is a Lipschitz ODE on $\mathrm{ran}\,A$. Since $Au\in H^1_{loc}$, we get $u\in H^1_{loc}$ with a continuous right-hand
    side, so $u\in C^1$ with bounded derivative.
  - If $A$ is boundedly invertible, $x'=A^{-1}(-x+\mathcal G(x))$ is Lipschitz in $t$, so $x\in C^{1,1}$.
  - The condition $\gamma<1$ is sharp by `rem:one`. VALID.
- **Lemma 5.2.** Set $\varphi=-\langle Ax,x\rangle\ge0$. It is absolutely continuous by NZ Lemma 2.3, and
  $\varphi'\ge2(1-\gamma)\|x\|^2\ge2(1-\gamma)\varphi/\|A\|$. So a bounded $\varphi$ must vanish, which forces $x=0$. VALID.
- **Examples 5.1.** VALID; folklore.
- **Cor 6.** The equivalences are correct. The step (iii)⇒(i) correctly passes to continuous representatives. VALID WITH FIXES (F2).

### 3.6 Lemma 6.1 and Theorem 7: the exact BCP hypotheses

I used Grafakos, *Classical Fourier Analysis*, Theorem 5.6.1, for the operator $T_A=\mathcal F^{-1}(i\omega A+I)^{-1}\mathcal F$ on
$L^p(\mathbb R;\mathbb H)$.

- **(B1) $L^2$ bound.** $\|(i\omega A+I)^{-1}\|=\sup_{\alpha\in\sigma(A)}|1+i\omega\alpha|^{-1}\le1$, by Plancherel for $\mathbb H$-valued
  functions.
- **(B2) Kernel.** $K(t)=\int|\alpha|^{-1}e^{-t/\alpha}\mathbf 1_{\{t/\alpha>0\}}\,dE(\alpha)$ is norm-continuous on $\mathbb R\setminus\{0\}$
  and satisfies $\|K(t)\|\le(e|t|)^{-1}$. Also $T_Af(t)=\int K(t-s)f(s)\,ds$ for $f\in L^\infty_c$ and $t\notin\mathrm{supp}\,f$.
- **(B3) Hörmander condition.** For $|t|\ge2|s|$ the mean value theorem gives
  $\|K(t-s)-K(t)\|\le|s|\sup_\alpha|\alpha|^{-2}e^{-|t|/(2|\alpha|)}=16e^{-2}|s|/t^2$. Hence
  $\int_{|t|\ge2|s|}\|K(t-s)-K(t)\|\,dt\le16e^{-2}$, uniformly in $A$.
- **(B4) Duality for $p>2$.** The adjoint kernel $K(-t)^*$ satisfies the same bounds. Hence $\|T_A\|_{p\to p}\le C_p$ with
  $C_p\lesssim\max(p,p')$, independent of $A$.
- **Theorem 7.** Apply NZ steps 1–2, which use only (H$_{1/4}$), to the difference-quotient equation. Combine this with a contraction in
  $L^p$ when $\gamma C_p<1$, and identify the result with the $L^2$ fixed point. Correct; the blind reconstruction agrees.
- **Verdict.** Lemma 6.1 is VALID and KNOWN. Theorem 7 is VALID modulo BCP.

### 3.7 Remark 8

The spiral of `thm:main` in `paper/backward-uniqueness` satisfies $x''=\Theta'\,\frac{d}{d\Theta}[\ldots]$.

- Differentiating $1/\langle AE,E\rangle$ costs a factor $q^{-n}$, and $\Theta'=1/(q^na)$ costs another. So
  $\|x''\|\lesssim\varepsilon e^{-\Theta}q^{-2n}$ on the $n$-th turn. This is better than the constructor's $q^{-3n}$, and either bound
  suffices.
- Summability then gives $x'$ Lipschitz. $x''$ is discontinuous at the junctions, so $x$ is not $C^2$.
- **Verdict.** VALID; the $C^{1,1}$ part is a sketch but correct.

### 3.8 Theorem 9 and Corollary 10

- **Chord condition.** It follows from (8.1) and (8.2). For $\kappa>1$ the clock no longer dominates near $t=1$; the accumulated speed
  of the earlier shells, $\asymp(\sum_{m<n}\Lambda_m^2)^{1/2}$, controls the forcing in shell $n$. I re-derived both inequalities.
- **Exponent.** $\beta=\log_2\kappa=-\frac12\log_2(1-\gamma^2/C_*^2)\ge c_*\gamma^2$. Numerically, $\|x'(1-h)\|h^\beta$ is constant to 3
  digits for $h=2^{-16},\dots,2^{-52}$.
- **Verdict.** Theorem 9 is VALID. Corollary 10 is VALID WITH FIXES (F1).

### 3.9 Lemma 9.1 and the Whitney jet (proof for F3)

**Setup.** As in the constructor's §9: $f(x(t))=g(t)$, $D(x(t))=\|x'(t)\|^{-2}g'(t)\otimes x'(t)$ for $t<1$, and $D=0$ on
$x([1,\infty))\cup\{0\}$.

**Claim.** $D$ is continuous on $S$, and $R(p,q):=\|f(p)-f(q)-D(q)(p-q)\|=o(\|p-q\|)$ uniformly on $S$. Since $D$ is continuous, this is
equivalent to condition (W) of Johanis–Zajíček: $D(z)$ is a strict derivative of $f$ relative to $S$ at every $z\in S$.

*Proof.* The map $t\mapsto x(t)$ is a homeomorphism of $[0,\infty]$ onto the compact set $S$. Hence continuity in $t$ is continuity on
$S$, and $\|p-q\|\to0$ forces $|s-t|\to0$ uniformly, in the topology of $[0,\infty]$.

- **Continuity of $D$.** On $x([0,1))$, $D$ is continuous because $x,g\in C^1$ and $\|x'\|\ge a/e$. At $x(1)$,
  $\|D(x(t))\|\le\Lambda m_1/\|x'(t)\|\to0$ as $t\uparrow1$ by Theorem 1(6), and $D=0$ for $t\ge1$.
- **Near $x(1)$** ($s,t\in[1-\rho,1+\rho]$). By Lemma 9.1, $\|f(p)-f(q)\|\le C(\log_2(1/\rho)-3)^{-1/2}\|p-q\|$, and
  $\|D(q)\|\le\sup_{|t-1|\le\rho}\|D(x(t))\|=o(1)$ as $\rho\to0$. Lemma 9.1 covers $s<1<t$: for $t>1$ every free mode's difference is
  monotone in $t$, so the lower bound with $\tilde t=\min(t,1)$ holds.
- **For $s,t\ge1+\rho/2$, or near $0$.** $f=0$ and $D=0$, so $R=0$.
- **For $s,t\le1-\rho/2$.** $x$ and $g$ are $C^1$ with uniformly continuous derivatives on this compact interval, and $\|D\|\le\gamma_0$.
  Taylor expansion gives $g(s)-g(t)=g'(t)(s-t)+o(|s-t|)$ and $D(x(t))(x(s)-x(t))=g'(t)(s-t)+o(|s-t|)$, since $D(x(t))x'(t)=g'(t)$.
  So $R=o(|s-t|)=o(\|p-q\|)$, by the clock bound $|s-t|\le e\|p-q\|/a$.
- **Combining.** Given $\epsilon>0$, fix $\rho$ for the case near $x(1)$. Pairs with $\|p-q\|$ small enough have $|s-t|<\rho/2$, so they
  fall into one of the three cases. $\square$

Also, $\mathrm{Lip}(f)\le\gamma_0$ (Theorem 1) and $\sup\|D\|\le\Lambda m_1e/a=\gamma_0$.

Numerically, the maximal chord ratio over pairs within $\rho$ of $1$ is $0.9955$ for $\rho=2^{-4}$ and $0.9883$ for $\rho=2^{-48}$
($\gamma_0=1$). The bound of Lemma 9.1 there is $49.0$ and $7.3$ respectively, so it is still above 1. The decay to $0$ is only
logarithmic: each shell adds about $4\cdot10^{-4}$ of the clock's squared speed. The numerics therefore confirm consistency only. The
proof does not rely on them.

### 3.10 Lemma M is in the literature: Theorem 1 with a $C^1$ nonlinearity

**Theorem** (Johanis–Zajíček, J. Funct. Anal. 289 (2025) 111061; arXiv:2403.14317 v2, Theorem 34; the journal numbering may
differ).

- **Hypotheses.** $X$ is a normed space and $Y$ a Banach space. The pair $(X,Y)$ has properties (LE) and (LA1), both with the same
  constant $C\ge1$. $\Omega\subseteq X$ is open and connected, and $A\subseteq\Omega$ is relatively closed. $f:A\to Y$ is $L$-Lipschitz
  and satisfies (W) with $G$, where $\sup_A\|G\|\le L$.
- **Conclusion.** $f$ extends to a $16C^3L$-Lipschitz map $F\in C^1(\Omega;Y)$ with $DF=G$ on $A$.

**Hypothesis check for $X=Y=\mathbb H\cong\ell^2$.**

- **(LE)** (every $L$-Lipschitz map from a subset extends with constant $CL$) holds with $C=1$, by Kirszbraun–Valentine.
- **(LA1)** (uniform approximation of Lipschitz maps on balls by $C^1$ maps with constant $CL$) holds for this pair: see their
  Example 20(b) and Example 41(f). $\ell^2$ has an unconditional basis, smoothness of power type 2 and a $C^\infty$ Lipschitz bump,
  and $\ell^2$ has convexity of power type 2.
- The constant $C=C(\ell^2)$ is therefore absolute. Take $\Omega=\mathbb H$, $A=S$ and $L=\gamma_0$. Condition (W) holds by §3.9.

**Corollary** (new, this audit; to be re-verified by the coordinator). For every $\gamma,\varepsilon>0$, let $x$ be the curve of
Theorem 1 with $\gamma_0=\min\{1,\gamma/(16C^3)\}$. Then $\mathcal G:=F$ satisfies:

- $\mathcal G\in C^1(\mathbb H;\mathbb H)$, $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|\le\gamma$.
- $x$ solves $(Ax)'=-x+\mathcal G(x)$ at every $t$, $\|x(t)\|\le\varepsilon e^{-t}$, and $x$ is not Lipschitz near $t=1$.

**Consequences.**

- This answers (O1) for Theorem 1, exactly as the constructor anticipated ("Lemma M plus Lemma 9.1").
- If NZ Remark 1.4 is correct ($\mathcal G\in C^2$ gives $C^1$ solutions), the threshold lies between $C^1$ and $C^2$.
- A refined open question: can $D\mathcal G$ be Hölder, i.e. is there a non-Lipschitz example with $\mathcal G\in C^{1,\alpha}$? The jet
  of Theorem 1 has only a logarithmic modulus along $S$: $\|D(x(t))\|\asymp(\log1/|t-1|)^{-1/2}$, while
  $\|x(t)-x(1)\|\asymp|t-1|\sqrt{\log}$. So this construction cannot give $C^{1,\alpha}$.
- Theorems 2 and 3 need analogues of Lemma 9.1. They are plausible, since in both the speed blows up while $\|g'\|$ stays bounded, but
  unchecked. For Theorem 9 the analogue fails, as the constructor notes.

**History.**

- Jiménez-Sevilla and Sánchez-González, Math. Ann. 355 (2013) 1201–1219, arXiv:1112.5888, stated the vector-valued theorem (their
  Theorems 3.1–3.2 and Corollary 3.4, which covers Hilbert pairs). Johanis–Zajíček found the proof flawed.
- A corrected key lemma appeared as arXiv:2407.21036. According to the zbMATH review of Johanis–Zajíček, it is published in
  Math. Ann. 392 (2025) 2969–2979.
- Johanis–Zajíček give an independent proof under (LE) and (LA1) and remark that the result is "essentially due to" the earlier
  authors. Their Theorem 34 is the cleanest citation.

### 3.11 Cross-check with the blind reconstruction

- **D1 (Baire).** For continuous $x$, $\mathcal L_\infty=\{t:\limsup_{h\to0}\|x(t+h)-x(t)\|/|h|=\infty\}$ equals
  $\bigcap_M\bigcup_{0<|h|<1/M}\{t:\|x(t+h)-x(t)\|>M|h|\}$. Each union is open, so $\mathcal L_\infty$ is a $G_\delta$.
  - In Theorem 3 it contains the dense set $\{\tau_j\}$. Hence it is a dense $G_\delta$ in $(1,2)$, residual and uncountable, and it is
    null because $x\in H^1_{loc}$.
  - Correct. (O3) as stated is settled. A genuinely open refinement would be to prescribe the singular set, for instance a given closed
    null set, or Hausdorff dimension $>0$.
- **D2.** Same as F5.
- **Agreement.** The blind reconstruction's (N1)–(N3) verdicts agree with mine.

## 4. Numerics (`/tmp/audit_nsd/`, independent of `code_A/`)

**Setup.**

- Python with NumPy, SciPy and mpmath, single-threaded.
- Shell profiles: the constructor's bump ($M_0=1.8316\cdot10^{-2}$, $m_1=7.7578\cdot10^{-2}$, $J=1.17015\cdot10^{-2}$) and a polynomial
  profile `poly3` ($m_1=5.3666\cdot10^{-2}$, $J=1.19411\cdot10^{-2}$), to rule out profile-specific luck.
- Truncations:
  - Theorems 1 and 9: modes $n=1..60$ plus the clock.
  - Theorem 2: 25 spectral pieces with 5 atoms each, plus a 7-atom clock piece, in both cases P and N.
  - Theorem 3: 48 modes in 6 families with $\tau_j\in\{1.5,1.25,1.75,1.125,1.375,1.625\}$.
- Pair search for the chord ratio $\|g(s)-g(t)\|/\|x(s)-x(t)\|$:
  - $10^5$ random pairs, log-uniform in $|t-1|$;
  - about 3600 structured pairs (shell endpoints and extremal points of $\psi'$);
  - Nelder–Mead started from the 25 worst pairs;
  - pairs with $t=\infty$;
  - the infinitesimal ratio $\|g'\|/\|x'\|$ on a fine grid.

| Check | Result | Claimed bound |
|---|---|---|
| Thm 1 chord, bump, $\gamma_0=0.25$ / $1$ | 0.249915 / 0.995462 | 0.25 / 1 |
| Thm 1 chord, poly3, $\gamma_0=0.25$ / $1$ | 0.249838 / 0.991575 | 0.25 / 1 |
| Thm 1 item 5, full difference / shell part only | min ratio 7.45 / 1.27 (stable near 1.56) | $\ge1$ |
| Thm 1 item 3, $\max\|x\|e^t/\varepsilon$ | 0.500 | $\le1$ |
| Thm 2 chord, case P, $\gamma_0=1$ / $0.3$ | 0.540 / 0.162 | 1 / 0.3 |
| Thm 2 chord, case N, $\gamma_0=1$ / $0.3$ | 0.305 / 0.092 | 1 / 0.3 |
| Thm 2 ODE residual, analytic / finite-difference (relative) | $2.8\cdot10^{-17}$ / $\le9\cdot10^{-12}$ | 0 |
| Thm 2 lower bound at $t_0$, shell part over $\sqrt{K(h)}$ | constant in $h$; min ratio to claim $\ge360$ | $\ge1$ |
| Thm 2 check of (3.1) | $11.3\,q_*$ | $\ge q_*$ |
| Thm 3 chord, $\gamma_0=1$ / $0.3$ | 0.303 / 0.091 | $\gamma_0/\sqrt3$ = 0.577 / 0.173 |
| Thm 3 lower bound at $\tau_1..\tau_6$, $h=2^{-1}..2^{-46}$ | min ratio to claim 53.3 | $\ge1$ |
| Thm 9 chord, bump, $\kappa=1+4.6\cdot10^{-6}$ ($\gamma_0=0.9996$) | 0.1486 | 0.9996 |
| Thm 9 mechanism, $\kappa=1.02,1.05,1.1,1.19$ ($\gamma_0>1$, outside the theorem) | 8.77, 12.67, 16.36, 20.67 | 64.9, 100.5, 137.3, 178.6 |
| Thm 9 exponent, $\|x'(1-h)\|h^\beta$ for $h=2^{-16}..2^{-52}$ | constant to 3 digits | constant |

The chord ratios of Theorem 1 come within $5\cdot10^{-3}$ of $\gamma_0$. This is expected: the bound is approached by infinitesimal pairs
close to $t=1$, where $|\psi'|\approx m_1$ and $\|x'\|$ is close to the clock speed. So the constant $\gamma_0$ is essentially sharp for
this construction. My results agree with `code_A/` (constructor: 0.24985, and 10.0, 12.8, 16.4, 20.6 without a clock).

**Artifacts in my own code, found and fixed.** None of them reflects an error in the claims.

1. NaN values came from $0\cdot\infty$ in a naive `expm1` expression. I replaced it with an overflow-free form.
2. A ratio of $0.250136>0.25$ appeared at relative pair separation $10^{-13}$ (Theorem 1, $\gamma_0=0.25$). It was cancellation: a
   50-digit mpmath re-evaluation gives $0.24991$. I now exclude pairs closer than $10^{-8}$ from the pair search; they are covered by
   the infinitesimal ratio.
3. Theorem 2 ratios near 10, independent of $\gamma_0$, came from computing clock differences as $(t_0-u_s)-(t_0-u_t)$. They disappear
   when the difference is computed from $u_t-u_s$ directly.

## 5. Literature and novelty

**Searches (2026-12-06).**

- **Citation indexes.** NZ has **0** citing works in OpenAlex, in Crossref and in a third citation index. PZ1 has 10 citing works in
  OpenAlex, none of which addresses regularity or non-smooth solutions.
- **arXiv queries.** "degenerate evolution equation"; "Kirszbraun" AND "evolution equation"; "Pogan" AND "Zumbrun"; all 142 papers with
  author Zumbrun, screened by title; "backward uniqueness" AND "Lipschitz" AND "degenerate"; "operator-valued Fourier multiplier";
  "kinetic shock"; and "$C^1$ Whitney extension" vector-valued Banach. The last query found the extension papers of §3.10.
- **Web search.** The NZ open problem combined with non-smooth solutions gave nothing beyond NZ itself.
- **Read in full or in the relevant parts:**
  - PZ1 (introduction discussion, §4, Example 4.7);
  - Zumbrun arXiv:1612.06489 (Lemma `l:linbd`);
  - Zumbrun arXiv:1612.06916 ($L^\infty$ resolvent bounds);
  - Pogan–Zumbrun arXiv:1701.04443 ($L^p$ boundedness and failure at $p=1,\infty$, l. 490);
  - the three extension papers of §3.10.

**Findings.**

1. **The linear mechanism is KNOWN.** $(i\omega A+I)^{-1}$ is bounded on $L^p$ for $1<p<\infty$ and unbounded on $L^\infty$. A dyadic or
   geometric-spectrum forcing gives $\sqrt m$ growth (PZ1 Example 4.7; NZ §5 quotes the failure at $p=1,\infty$). Lemma 6.1 is KNOWN,
   up to the trivial uniformity in $A$.
2. **Nobody has built non-smooth bounded solutions of the nonlinear autonomous equation**, as far as we can tell. That is the
   coordinator's Lipschitz version of NZ's problem, or (by §3.10) the $C^1$ version. The clock-plus-Kirszbraun realisation (Theorems 1,
   2, 3), the power blow-up (Theorem 9) and the exponent window (Corollary 10) are NEW AS FAR AS WE CAN TELL. So is the $W^{1,p}$
   regularity, though it is routine.
3. **Comparison with `paper/backward-uniqueness`.** The only shared ingredients are `lem:reduction` (= Lemma R), the decomposition of
   `prop:closed` (= Prop 5's method), the energy argument behind `prop:neg` (≈ Lemma 5.2) and `rem:one` (used in F1).
   - Its solutions (the spiral of `thm:main`, the transport solutions of `thm:further`) are $C^1$ in time, with
     $C^{1,1}$ by Remark 8. They give only (S1).
   - It contains no forcing shells, no clock, and no regularity threshold. Theorems 1–3, 7 and 9 are therefore not contained in it.
   - Within the repository, the dyadic-shell and clock construction appears only in this target.
4. **"Missing Lemma M" is KNOWN** (§3.10). This upgrades Theorem 1 to $C^1$ nonlinearities. The upgrade is NEW AS FAR AS WE CAN TELL.

## 6. Not checked by this audit

- The BCP / Calderón–Zygmund theorem itself (cited; I checked only its hypotheses).
- Johanis–Zajíček Theorem 34 itself (a refereed theorem; I checked only that its hypotheses hold here).
- NZ Remark 1.4, which NZ state without proof.
- The full details of the $C^{1,1}$ sketch in Remark 8, beyond the bound on $x''$.
- The $C^1$ analogues for Theorems 2 and 3.
