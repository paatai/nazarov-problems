STATUS (2026-12-09 19:37 UTC, constructor D, fourth pass): COMPLETE (final draft; all proofs written; numerics in `code_D/`;
added Proposition D9, Remark D10, Theorems D11, D13, Proposition D12 (sharpened: few arcs ⇒ product with one side ≥ μ/2)
and the arbitrary-set searches (F), (F″) and checks (G)).

# Constructor D (fourth pass) — rademacher-exponent (N080): beyond product sets

Curated by Paata Ivanisvili

Tags: **[proved]** (complete proof in this file), **[numerical]** (evidence only, from `code_D/`), **[failed]**,
**[heuristic]**, **[sketch]** (argument indicated, details not written).

"The paper" = `paper/rademacher-exponent/main.tex` (version 3). Numbering is that of the compiled `main.pdf`:
Theorem 1.3 = dimension lemma (constant $c_0$ of Lemma 3.1), Theorem 1.4 = $\exp(CL^3\log L)$, Theorem 1.6 = product sets,
Lemma 2.1 = basic facts, Definition 2.3 = admissible triple, Theorem 2.6 = $L^2$ Turán lemma (constant $A\ge2$), Proposition 6.1
= few frequencies, Heuristics 7.7 and 8.8 = Cantor-type sets, Theorem 9.1 / Corollary 9.2 = polynomial progression scale /
coarse arcs, Lemma 10.1 = curve-Turán, Lemma 10.2 = dimension lemma for events, Lemma 10.3 = atoms, Corollaries 10.4–10.6 =
unions / few signs / stability, Proposition 11.3 = shape of a counterexample, Problem 11.4 = twisted products, Proposition
11.6 and Problem 11.7 = reduction of the doubling lemma and the missing step.

Notation. $L=\log\frac2{\mu(E)}$. $C_{11}=2c_0^{-1}+4$. "Admissible" as in Definition 2.3; whenever Theorem 1.6 is used, the
random constant satisfies $\|b\|_\infty\le\frac1{20}\|f\|$. For an event $X$, $S_X$ is the operator of §10 of the paper,
$\langle S_Xc,c\rangle=\int_X|\sum_kc_k\xi_k|^2dP$.

---

## 0. Summary

The target $(\mathrm{DI}_3)$ for all sets was **not** reached. What was obtained:

1. **[proved] One-polynomial-side product criterion (Theorem D2).** Theorem 1.6 is bilinear, and the following classes contain
   product sets with one side $\ge\mu/2$: sets whose **θ-sections** take $\le K$ values, sets whose ω-sections take $\le K$
   values, **threshold sets** $\{F(\omega)<H(\theta)\}$ (and piecewise threshold sets). Consequences: the power 2 for all
   threshold sets (sections may depend on infinitely many signs); $\exp(C\,L(L+\log K))$ in the other cases, hence
   **$(\mathrm{DI}_3)$ whenever either family of sections takes at most $\exp(CL^2)$ values**, and the power 2 when it takes
   polynomially many. Corollary D2′ sharpens Proposition 11.3: a counterexample has $>\exp(cC_jL_j^{\kappa-1})$ distinct
   sections in *each* variable. Proposition D9 (conditional on the (†) proof of Proposition 11.6) sharpens the reduction: for
   $(\mathrm{DI}_3)$ the missing step (Problem 11.7) is needed only on sets with no product subset having one side $\ge\mu^{a}$
   and the other $\ge e^{-aL^2}$, with more than $e^{cL^2}$ distinct sections in each variable, and whose ω-sections are not
   all unions of at most $e^{cL^2}$ arcs.
1′. **[proved] Three further classes ($b=0$, the paper's $(\mathrm{DI}_\kappa)$).** (Theorem D11) If every θ-section depends on at most
   $s$ signs — *different signs for different θ allowed* — then $\|f\|^2\le10(A/\mu)^{2s+2}\int_E|f|^2$: the power 2 for $s=O(L)$, $(\mathrm{DI}_3)$
   for $s=O(L^2)$ (Corollary 10.5(a) is the case of one fixed set of signs). (Proposition D12, with random constants) If every
   ω-section is a union of $\le s$ arcs of any lengths, $E$ contains a product with sides $\ge\mu/2$ and $\ge\mu/(5s)$, so
   $\|f\|^2\le\exp(C_{11}\log\frac{12}\mu\log\frac{10As}\mu)\int_E|f-b|^2$; this contains Corollary 9.2 (coarse arcs) by an elementary argument.
   (Theorem D13) If the spectrum of $f$ lies in a window of $N$ consecutive integers (or in an arithmetic progression of length
   $N$), then for **every** $E$: $\|f\|^2\le\exp(C_{11}\log\frac{12}\mu\log\frac{20AN}\mu)\int_E|f|^2$ (bathtub: sublevel sets of band-limited $f$ have
   $\le2N$ arcs per section) — the power 2 for $N\le\mu^{-O(1)}$ and $(\mathrm{DI}_3)$ for $\log N=O(L^2)$, versus $(A/\mu)^{2N+1}$ from
   Proposition 6.1. So a counterexample to $(\mathrm{DI}_\kappa)$, $\kappa>2$, needs spectral spread $\ge\exp(cCL^{\kappa-1})$.
2. **[proved] Twisted products, band-limited functions (Lemma D3, Theorem D4).** For twisted products
   $E=\{\omega\in X,\ \theta-\phi(\omega)\in G\}$ with an *arbitrary* measurable twist and $f$ with spectrum in a window of $N$
   consecutive integers, the twisted bad subspace has dimension $<c_0^{-1}(\log\frac6p+2\log N+4.2)$ and
   $\|f\|^2\le\exp(C(\log\frac6p+\log(N+1))\log\frac{2A}g)\int_E|f-b|^2$. This is the first bound for twists depending on
   arbitrarily many signs over an arbitrary measurable $G$ (for $G$ containing a long arc, twisted products contain large
   products by pigeonhole, Remark D10); it gives the power 2 for windows of length $\le\mu^{-C}$ and $(\mathrm{DI}_3)$ for
   windows of length $\le e^{CL^2}$.
3. **[proved] Obstruction for the method of Theorem 1.6 on twisted products (Proposition D5).** An explicit digit-alignment
   twist makes the twisted signs $\xi_ke(k\phi)$ almost deterministic on lacunary frequencies: with $p=1$ the twisted bad
   subspace has dimension $\ge d-1$ (any $d$; infinite for one twist with growing digit bases), the twisted operator is
   unbounded, and the uniform lower tail needed after Problem 11.4 fails *for every* $\omega$. The $\log N$ in Lemma D3 is
   necessary up to $\log\log N$.
4. **[proved] An explicit obstruction set (Proposition D6).** Twisted fat Cantor sets (uniform twist, closed nowhere dense $G$)
   contain **no product set of positive measure** (Steinhaus). So Theorem 1.6, Corollaries 10.4, 10.5 and Theorem D2 give
   nothing on them, while the statistics used by the spreading scheme coincide with those of the product $X\times G$. These
   sets are where any proof of $(\mathrm{DI}_3)$ must do something new.
5. **[proved] Bounded VC dimension does not give product sets (Proposition D8).** From the non-incidence graph of a projective
   plane: both section families have VC dimension 2, yet every product subset has measure $\le\mu(E)/q$, with $q$
   arbitrary. The "bounded VC" route via products fails.
6. **[numerical] Twisting gains exactly one free zero.** For $p=1$, windows $N\le12$, arcs $G$ of length $g\in\{\frac1{16},\frac1{64}\}$, the best
   adversarial twist found gives ratio $6/(\pi^2g^3)$ (one first-order zero placed in $G$), independent of $N$; for atoms $X$
   ($s\le4$ fixed signs) twisting gains nothing over the product $X\times G$. Meanwhile the twisted bad subspace on a window of
   length $N\le10$ reaches dimension $\approx N/2$. So the dimension of the bad subspace badly overestimates the loss for
   twisted sets. (Twisted arcs satisfy the power 2 by pigeonhole, Remark D10; the numerics concern the bilinear form.)
7. **[heuristic] / [numerical] Lower bound search.** A branch-counting argument (each sign pattern gives a branch; a twist gives
   each branch one free location; $2^r$ branches sharing $n$ coefficients can vanish to order $\le\frac12+\frac{n-1}{2^r}$
   generically) explains item 6 and is consistent with $\kappa^*=2$. All constructions tried (lacunary alignment, multi-block,
   PTE-type events, Thue–Morse) give exponent $\le2$ [failed as lower bounds]. A search over **arbitrary** sets in a finite
   model (10 signs, 512 cells, $\mu\ge2^{-10}$, 50-digit checks) finds only few-section sets ("$k$-fold zero twisted sets",
   covered by Theorem D2(a)) with $\log$ ratio $0.77$–$0.94\,\log^2\frac2\mu$ [numerical]; by Theorem D13 such fixed-window models
   can never exhibit $\kappa^*>2$ [proved], so lower-bound searches need windows of length $\exp(cL^{\kappa-1})$.

**Smallest missing lemma** (§7): the *worst-rotation Turán lemma* — for every event $X$ ($P(X)=p$), every measurable $G$
($m(G)=g$) and every $f\in L^2_{\tt RF}$,
$$\int_X\inf_{t\in\mathbb T}\int_{G+t}|f(\omega,\theta)|^2\,d\theta\,dP(\omega)\ \ge\ \exp\Bigl(-C\log\frac2p\,\log\frac2g\Bigr)\|f\|^2 ,$$
whose power-2 form (right side $\exp(-C\log^2\frac2{pg})\|f\|^2$) is equivalent to Problem 11.4 with $b=0$. Already the case $p=1$ is
open: Theorem D4 gives it with an extra factor $\log(N+1)$ in the exponent for spectra in windows of length $N$, Remark D10
gives $\exp(-C\log^2\frac2g)$ instead of a power of $g$ when $G$ is an arc, and numerically the left side is $\approx\frac{\pi^2}6g^3\|f\|^2$ for arcs.
For nowhere dense $G$ even the power-2 form is open.

---

## 1. The bathtub reformulation (case $b=0$)

**Lemma D1 [proved; standard].** For $f\in L^2_{\tt RF}$, $f\ne0$, and $\nu\in(0,1]$,
$\inf\{\int_E|f|^2:\mu(E)\ge\nu\}=\int_0^\nu q_f(s)\,ds$, where $q_f$ is the non-decreasing rearrangement of $|f|^2$ on $([0,1],ds)$.
Consequently, for $\kappa>0$, $(\mathrm{DI}_\kappa)$ with $b=0$ holds iff for some $c>0$
$$(\mathrm{SB}_\kappa)\qquad \mu\{|f|<t\|f\|\}\le2\exp\bigl(-c\log^{1/\kappa}\tfrac1t\bigr)\qquad(f\in L^2_{\tt RF}\setminus0,\ 0<t<1).$$
*Proof.* The identity is the bathtub principle on the non-atomic probability space $Q$. $(\mathrm{DI}_\kappa)\Rightarrow(\mathrm{SB}_\kappa)$:
apply $(\mathrm{DI}_\kappa)$ to $E=\{|f|<t\|f\|\}$, for which $\int_E|f|^2\le t^2\mu(E)\|f\|^2$ (this is the argument of Corollary 1.2(b)).
Conversely, let $\|f\|=1$, $\mu(E)\ge\nu$, $t_0=\exp(-(c^{-1}\log\frac4\nu)^\kappa)$. Then $\mu\{|f|<t_0\}\le\frac\nu2$, so
$\mu(E\cap\{|f|\ge t_0\})\ge\frac\nu2$ and $\int_E|f|^2\ge\frac\nu2t_0^2=\frac\nu2\exp(-2c^{-\kappa}\log^\kappa\frac4\nu)$. $\square$

So for $b=0$ the set plays no independent role: a counterexample is a function with large sublevel sets, and a class of sets
matters only through the sublevel sets it contains. (With a random constant, replace $|f|$ by $|f-b|$.) This settles the
remark in NOTE §2 that the small-ball form "does not obviously imply" $(\mathrm{DI}_\kappa)$: for $b=0$ it does, with other constants.

## 2. Product content with one polynomial side

Theorem 1.6 is *bilinear*: if $E\supset X\times G$ up to a null set, $P(X)=p$, $m(G)=g$, then for every admissible $(E,f,b)$
$$\|f\|^2\le\exp\Bigl(C_{11}\log\frac6p\,\log\frac{2A}g\Bigr)\int_E|f-b|^2\,d\mu \tag{2.1}$$
(monotonicity of $E\mapsto\int_E|f-b|^2$). It gives the power 2 if one side is $\ge\mu^C$ and the other is $\ge\mu^C$, and the
power 3 if one side is $\ge\mu^C$ and the other $\ge e^{-CL^2}$. Corollary 10.4 does not keep one side polynomial: for $K$ product
sets it gives $\exp(C\log^2\frac{2K}\mu)$, the power 4 for $K=e^{L^2}$.

**Theorem D2 [proved].** Let $E\subset Q$ be measurable, $\mu=\mu(E)>0$, and let $(E,f,b)$ be admissible with
$\|b\|_\infty\le\frac1{20}\|f\|$.

(a) *θ-sections taking at most $K$ values.* If $\mathbb T=G_1\sqcup\dots\sqcup G_K$ (measurable) and $X_1,\dots,X_K$ are events with
$E=\bigcup_iX_i\times G_i$ up to a null set, then $\|f\|^2\le\exp\bigl(C_{11}\log\frac{12}\mu\,\log\frac{4AK}\mu\bigr)\int_E|f-b|^2$.

(b) *ω-sections taking at most $K$ values.* If $\Omega=Y_1\sqcup\dots\sqcup Y_K$ (events) and $H_1,\dots,H_K\subset\mathbb T$ are measurable
with $E=\bigcup_jY_j\times H_j$ up to a null set, then $\|f\|^2\le\exp\bigl(C_{11}\log\frac{12K}\mu\,\log\frac{4A}\mu\bigr)\int_E|f-b|^2$.

(c) *Threshold sets.* If $E=\{(\omega,\theta):F(\omega)<H(\theta)\}$ or $E=\{(\omega,\theta):F(\omega)\le H(\theta)\}$, with $F:\Omega\to[-\infty,\infty]$ and
$H:\mathbb T\to[-\infty,\infty]$ measurable, then $\|f\|^2\le\exp\bigl(C_{11}\log\frac{12}\mu\,\log\frac{16A}\mu\bigr)\int_E|f-b|^2$: **the power 2**,
whatever the number of signs $F$ depends on.

(d) *Piecewise threshold sets.* If $\mathbb T=G_1\sqcup\dots\sqcup G_K$ and each $E\cap(\Omega\times G_i)$ is a threshold set in
$\Omega\times G_i$ (as in (c), with $H_i:G_i\to[-\infty,\infty]$), then $\|f\|^2\le\exp\bigl(C_{11}\log\frac{24}\mu\,\log\frac{32AK}\mu\bigr)\int_E|f-b|^2$.

In (a), (b), (d) the exponent is $\le C\,L(L+\log K)$: the power 2 for $K\le(2/\mu)^C$, and $(\mathrm{DI}_3)$ for $K\le e^{CL^2}$.

*Proof.* (a) Let $p(\theta)=P(E^\theta)$, $E^\theta=\{\omega:(\omega,\theta)\in E\}$; then $p=P(X_i)$ a.e. on $G_i$ and $\int p\,dm=\mu$. Let
$\Theta=\{p\ge\frac\mu2\}$. Since $\int_{\mathbb T\setminus\Theta}p<\frac\mu2$, we get $\sum_iP(X_i)m(G_i\cap\Theta)=\int_\Theta p\ge\frac\mu2$, so some $i$ has
$P(X_i)m(G_i\cap\Theta)\ge\frac\mu{2K}>0$. As $G_i\cap\Theta$ is not null, $P(X_i)\ge\frac\mu2$; as $P(X_i)\le1$, $m(G_i\cap\Theta)\ge\frac\mu{2K}$.
Apply (2.1) to $X_i\times(G_i\cap\Theta)\subset E$, with $\log\frac6p\le\log\frac{12}\mu$ and $\log\frac{2A}g\le\log\frac{4AK}\mu$.

(b) Let $s(\omega)=m(E_\omega)$ ($=m(H_j)$ on $Y_j$) and $\Omega'=\{s\ge\frac\mu2\}$. As in (a), $\sum_jP(Y_j\cap\Omega')m(H_j)\ge\frac\mu2$, so some $j$ has
$P(Y_j\cap\Omega')m(H_j)\ge\frac\mu{2K}$; then $m(H_j)\ge\frac\mu2$ and $P(Y_j\cap\Omega')\ge\frac\mu{2K}$. Apply (2.1) to $(Y_j\cap\Omega')\times H_j$.

(c) *Case $\{F\le H\}$.* $\Psi(c)=P(F\le c)$ is non-decreasing and right-continuous on $[-\infty,\infty]$, and $p(\theta)=\Psi(H(\theta))$.
Let $\Theta=\{\theta:\Psi(H(\theta))\ge\frac\mu2\}$; then $m(\Theta)\ge\int_\Theta p\ge\frac\mu2$. The set $S=\{c:\Psi(c)\ge\frac\mu2\}$ is non-empty, an
up-ray, and closed under decreasing limits by right-continuity, so $S=[c_0,\infty]$ with $c_0\in S$. Let $X=\{F\le c_0\}$, so
$P(X)=\Psi(c_0)\ge\frac\mu2$. For $\omega\in X$, $\theta\in\Theta$: $F(\omega)\le c_0\le H(\theta)$. So $X\times\Theta\subset E$, and (2.1) applies with
$p,g\ge\frac\mu2$.
*Case $\{F<H\}$.* Now $\Psi(c)=P(F<c)$ is non-decreasing and left-continuous, $p(\theta)=\Psi(H(\theta))$, $\Theta$ as before, and
$S=\{c:\Psi(c)\ge\frac\mu2\}$ is an up-ray with infimum $c_0$; $H\ge c_0$ on $\Theta$. If $m(\Theta\cap\{H=c_0\})\ge\frac12m(\Theta)$, then
$c_0\in S$, and $X=\{F<c_0\}$ satisfies $P(X)\ge\frac\mu2$ and $X\times(\Theta\cap\{H=c_0\})\subset E$, with $m(\Theta\cap\{H=c_0\})\ge\frac\mu4$. Otherwise
$m(\Theta\cap\{H>c_0\})\ge\frac\mu4$; as $\{H>c_0\}$ is the increasing union of the sets $\{H\ge c\}$, $c\downarrow c_0$, there is
$c_1>c_0$ with $m(\Theta\cap\{H\ge c_1\})\ge\frac\mu8$; $c_1\in S$ because $c_1>\inf S$; and $X=\{F<c_1\}$ has $P(X)\ge\frac\mu2$ and
$X\times(\Theta\cap\{H\ge c_1\})\subset E$. (If $c_0=+\infty$ only the first alternative occurs; if $c_0=-\infty$ the first alternative has
measure 0, since $\Psi(-\infty)=0$.) In all cases $p\ge\frac\mu2$ and $g\ge\frac\mu8$.

(d) Let $\rho_i=\mu(E\cap(\Omega\times G_i))/m(G_i)$ for $m(G_i)>0$. Since $\sum_im(G_i)\rho_i=\mu$, the indices with $\rho_i\ge\frac\mu2$ carry
$\ge\frac\mu2$, so one of them has $m(G_i)\rho_i\ge\frac\mu{2K}$. The proof of (c) inside $\Omega\times G_i$ (it uses only that $m$ is a finite
measure; normalize by $m(G_i)$) gives $X\times G'\subset E$ with $P(X)\ge\frac{\rho_i}2\ge\frac\mu4$ and $m(G')\ge\frac{\rho_i}8m(G_i)\ge\frac\mu{16K}$. $\square$

*Remarks.* (i) (b) with $K=2^s$ contains Corollary 10.5(a); it also covers sections determined by a decision tree of depth
$\log_2K$ or by any $K$-valued function of $\omega$, and twisted products whose twist takes $\le K-1$ values (Corollary 10.5(b)
is the case of a twist depending on $s$ signs). (ii) (a) constrains only the θ-sections; these may depend on all signs. (iii)
(c) covers for instance $\{(\omega,\theta):\sum_k2^{-k}\xi_k(\omega)<h(\theta)\}$ (no verified result applies: the sections depend on
infinitely many signs and need not be unions of long arcs) and $\{|\sum_{k\le N}\xi_k|\le h(\theta)\}$ for every $N$ (Corollary 10.5
gives $\exp(CNL)$). (iv) [sketch] Splitting one coordinate dyadically shows that *dominance sets*
$\bigcap_{i\le r}\{F_i<H_i\}$ contain product sets with both sides $\ge c_r\mu^{e_r}$, hence satisfy the power 2 with constants
depending on $r$; atoms of the laws of $F_1,H_1$ need care and the details are not written.

**Corollary D2′ [proved].** In Proposition 11.3 ($\kappa>2$, $\log\varrho_j\ge C_jL_j^\kappa$, $C_j\to\infty$), for all large $j$: the
θ-sections of $E_j$ do not take $\le\exp(cC_jL_j^{\kappa-1})$ values in the sense of D2(a); the same for the ω-sections; and
$E_j$ is not a piecewise threshold set with $\le\exp(cC_jL_j^{\kappa-1})$ pieces. Here $c>0$ is absolute.
*Proof.* Otherwise D2(a), (b) or (d) gives $C_jL_j^\kappa\le\log\varrho_j\le C'L_j(L_j+\log K)$, i.e. $\log K\ge cC_jL_j^{\kappa-1}$ for large $j$. $\square$
(Proposition 11.3(b) only excludes sections depending on at most $L_j^{\kappa-1}$ *signs*.)

**Proposition D9 (the missing step is needed on fewer sets) [proved, conditional on the proof of Proposition 11.6, which
is marked (†) in the paper].** For a measurable $E$ let
$$\pi(E)=\inf\Bigl\{\log\frac6{P(\Omega_1)}\,\log\frac{2A}{m(G)}:\ \Omega_1\times G\subset E\text{ up to a null set},\ P(\Omega_1)m(G)>0\Bigr\}\in[\log6\log4,\infty].$$
Let $A'\ge1$, $c\in(0,1]$, $C>0$, $A''\ge1$. Suppose the alternatives (i)/(ii) of Proposition 11.6 (with these $c,C$) hold for every
admissible triple $(E,f,b)$ with $y=\mu(E)\le x_*$, $(\mathrm C_E)$ and $E$ in case (C), such that $E$ contains no product set $R$
with $\mu(R)\ge y^{A'}$ **and** $\pi(E)>A''L(y)^3$. Then $\log D(\nu)\le C'\log^3\frac2\nu$ for $\nu\in(0,1]$, i.e. $(\mathrm{DI}_3)$ holds, with
random constants; $C'$ depends only on $A',A'',c,C$.
*Proof.* Follow the proof of (11.2) in Proposition 11.6 for an admissible $(E,f,b)$ with $y=\mu(E)\ge x$, $y\le x_*$, $(\mathrm C_E)$, case
(C). If $E$ contains a product set $R$ with $\mu(R)\ge y^{A'}$, the paper's argument gives $\|f\|^2\le e^{C_{A'}L(x)^2}\int_E|f-b|^2$. If not,
but $\pi(E)\le A''L(y)^3$, then (2.1), applied to product sets $\Omega_1\times G\subset E$ with $\log\frac6{P(\Omega_1)}\log\frac{2A}{m(G)}<\pi(E)+\epsilon$, gives
$\|f\|^2\le e^{C_{11}(\pi(E)+\epsilon)}\int_E|f-b|^2$ for every $\epsilon>0$, hence $\|f\|^2\le e^{C_{11}A''L(y)^3}\int_E|f-b|^2\le e^{C_{11}A''L(x)^3}\int_E|f-b|^2$, as
$L(y)\le L(x)$. Otherwise the hypothesis applies and the paper's argument continues unchanged. So (11.2) holds with the additional
term $e^{C_{11}A''L(x)^3}$ inside the maximum. In the "$(\mathrm{DI}_3)$" part of the proof of Proposition 11.6 one has to show that the
logarithm of each term of (11.2) is at most $F(x)=\Lambda_*+C_6'L(x)^3$; for the new term this holds once $C_6'\ge C_{11}A''$, so take
$C_6'=\max\{C_{A'},C_{11}A'',C_5,\frac{4BC''}{2.9c}\}$. Nothing else in that part changes. (The doubling inequality, the second
conclusion of Proposition 11.6, is not claimed: its argument needs every terminal term to be $e^{O(L^2)}$.) $\square$

By Theorem D2 and its proof, $\pi(E)\le C\,L(L+\log K)$ if the sections in either variable take $\le K$ values, and $\pi(E)\le CL^2$
for threshold sets; also $\pi(E)\le C(aL)(aL^2)$ if $E$ contains a product set with one side $\ge y^{a}$ and the other $\ge e^{-aL^2}$. So, for
$(\mathrm{DI}_3)$, with $A''$ large in terms of $a$ and $c$, Problem 11.7 is needed only on sets in case (C) which contain no such product set,
no product set of measure $\ge y^{A'}$, whose sections take more than $e^{cL^2}$ values in each variable, and (by the proof of
Proposition D12(b) below, which gives $\pi(E)\le\log\frac{12}y\log\frac{10As}y$) whose ω-sections are not all unions of at most $e^{cL^2}$ arcs
(Proposition 11.6 needs it on all sets in case (C) without product sets of measure $\ge y^{A'}$).

**Theorem D11 (θ-sections depending on few, varying signs; $b=0$) [proved].** Let $E\subset Q$ be measurable with $\nu=\mu(E)>0$,
let $s\ge0$, and suppose that for almost every $\theta$ the section $E^\theta=\{\omega:(\omega,\theta)\in E\}$ is measurable with respect to
$\sigma(\xi_j:j\in J_\theta)$ for some set $J_\theta\subset\mathbb Z$ with $|J_\theta|\le s$; no regularity of $\theta\mapsto J_\theta$ is assumed. Then for every
$f\in L^2_{\tt RF}$
$$\int_E|f|^2\,d\mu\ \ge\ \frac1{10}\Bigl(\frac\nu A\Bigr)^{2s+2}\|f\|^2,\qquad\text{i.e.}\qquad\|f\|^2\le\exp\Bigl((2s+2)\log\frac A\nu+\log10\Bigr)\int_E|f|^2 .$$
So these sets satisfy the inequality with the power 2 if $s=O(L)$ and $(\mathrm{DI}_3)$ if $s=O(L^2)$. Corollary 10.5(a) is the case of
one fixed set $J_\theta=J$ (with random constants); here $J_\theta$ is arbitrary, so the θ-sections can take infinitely many values
and depend on infinitely many signs in total, and $E$ need not contain any large product set.
*Proof.* Let $f=\sum_ka_k\varphi_k\ne0$ and let $S$ be a set of at most $s$ indices carrying the largest coefficients (it exists since
$|a_k|\to0$); put $f_S=\sum_{k\in S}a_k\varphi_k$, $r=f-f_S$, $\eta=\|r\|^2/\|f\|^2$.
*Step 1.* Fix $\theta$ with $E^\theta\in\sigma(\xi_j:j\in J_\theta)$. In $L^2(\Omega)$, $f(\cdot,\theta)=A_\theta+B_\theta$ with $A_\theta=\sum_{k\in J_\theta}a_ke(k\theta)\xi_k$
and $B_\theta=\sum_{k\notin J_\theta}a_ke(k\theta)\xi_k$; $B_\theta$ is independent of $\sigma(\xi_j:j\in J_\theta)$ and has mean $0$, so
$\int_{E^\theta}|f(\cdot,\theta)|^2dP=\int_{E^\theta}|A_\theta|^2dP+P(E^\theta)\sum_{k\notin J_\theta}|a_k|^2\ge P(E^\theta)\,\|r\|^2$, because $\sum_{k\in J_\theta}|a_k|^2\le\sum_{k\in S}|a_k|^2$
($|J_\theta|\le s$). Integrating in $\theta$ (Tonelli): $\int_E|f|^2\ge\nu\eta\|f\|^2$.
*Step 2.* $f_S$ has at most $s$ terms, so Proposition 6.1 with $b=0$ gives $\int_E|f_S|^2\ge(\frac{19}{20})^2(\frac\nu A)^{2s+1}\|f_S\|^2$ (if $f_S\ne0$); with
$|u+v|^2\ge\frac12|u|^2-|v|^2$ and $\int_E|r|^2\le\|r\|^2$, $\int_E|f|^2\ge(\tau(1-\eta)-\eta)\|f\|^2$, where $\tau=\frac12(\frac{19}{20})^2(\frac\nu A)^{2s+1}\le\frac12$.
*Conclusion.* If $\eta\le\tau/4$, Step 2 gives $\int_E|f|^2\ge(\tau(1-\eta)-\eta)\|f\|^2\ge(\tau-\frac{\tau^2}4-\frac\tau4)\|f\|^2\ge\frac\tau2\|f\|^2$ (as $\tau\le1$). If $\eta>\tau/4$
(this includes $f_S=0$), Step 1 gives $\int_E|f|^2\ge\frac{\nu\tau}4\|f\|^2$. In both cases
$\int_E|f|^2\ge\frac{\nu\tau}4\|f\|^2=\frac18(\frac{19}{20})^2\nu(\frac\nu A)^{2s+1}\|f\|^2\ge\frac1{10}(\frac\nu A)^{2s+2}\|f\|^2$, using $A\ge2\ge1$ and $\frac18(\frac{19}{20})^2>\frac1{10}$. $\square$

*Robust form.* If the hypothesis holds only for $\theta\in\Theta_0$ with $\int_{\Theta_0}P(E^\theta)\,d\theta\ge\nu/2$, apply the theorem to $E\cap(\Omega\times\Theta_0)$
(empty sections depend on no signs): $\int_E|f|^2\ge\frac1{10}(\frac\nu{2A})^{2s+2}\|f\|^2$. Hence, in the notation of Proposition 11.3 and
Corollary D2′, for $\kappa>2$ a counterexample $E_j$ has the property that θ-sections depending on at most $cC_jL_j^{\kappa-1}$ signs (any
signs) carry less than half of $\mu(E_j)$ [proved]. With random constants $b\ne0$ Step 1 fails (a random constant can follow
$B_\theta$ on part of $E$), and the extension is open.

**Proposition D12 (long arcs and few arcs) [proved; elementary].** Let $E\subset Q$ be measurable, $\nu=\mu(E)>0$, and let $(E,f,b)$ be
admissible. For $K\ge1$ let $I_j=[\frac jK,\frac{j+1}K)$, $0\le j<K$, and $X_j=\{\omega:m(I_j\setminus E_\omega)=0\}$ (measurable by Fubini);
$X_j\times I_j\subset E$ up to a null set.
(a) *One long arc.* Let $h\in(0,1]$, let $\Omega_h$ be the set of $\omega$ for which $E_\omega$ contains, up to a null set, an arc of length $h$,
and let $q=P^*(\Omega_h)>0$ (outer measure). Then $\|f\|^2\le\exp(C_{11}\log\frac{18}{qh}\log\frac{6A}h)\int_E|f-b|^2$.
(b) *Few arcs.* If a.e. $\omega$-section is, up to a null set, a union of at most $s\ge1$ arcs (of any lengths), then $E$ contains a product
set $X\times I$ with $P(X)\ge\frac\nu2$ and $m(I)\ge\frac\nu{5s}$, and
$$\|f\|^2\le\exp\Bigl(C_{11}\log\frac{12}\nu\,\log\frac{10As}\nu\Bigr)\int_E|f-b|^2\,d\mu .$$
*Proof.* (a) Take $K=\lceil2/h\rceil\le3/h$: every arc of length $h$ contains some $I_j$, so the $X_j$ cover $\Omega_h$ and $P(X_j)\ge q/K\ge qh/3$ for
some $j$; $m(I_j)\ge h/3$. Apply (2.1). (b) Take $K=\lceil4s/\nu\rceil\le5s/\nu$ (as $4s/\nu\ge4$). An arc of length $\ell$ contains at least $\ell K-2$
of the $I_j$, so for a.e. $\omega$ the number $n(\omega)$ of $j$ with $\omega\in X_j$ is $\ge Km(E_\omega)-2s$. Hence $\sum_jP(X_j)=\int n\,dP\ge K\nu-2s\ge\frac{K\nu}2$,
and some $j$ has $P(X_j)\ge\frac\nu2$, while $m(I_j)=\frac1K\ge\frac\nu{5s}$. Apply (2.1). $\square$
*Consequences.* (i) By (b): the power 2 for $s\le\nu^{-O(1)}$ and $(\mathrm{DI}_3)$ for $\log s=O(L^2)$, with random constants; the arcs may be
arbitrarily short, and the sections can take infinitely many values. (ii) If the sections are finite unions of closed arcs of
length $\ge\ell$ (the setting of Corollary 9.2), their components are disjoint arcs of length $\ge\ell$, so $s\le1/\ell$ and (b) gives
$\exp(C_{11}\log\frac{12}\nu\log\frac{10A}{\ell\nu})$: **the bound of Corollary 9.2, up to the constant, by an elementary argument** (no spreading
scheme, no progression scale). (iii) *Robust form.* If $\Omega'$ is an event such that $E_\omega$ is a union of at most $s$ arcs for a.e.
$\omega\in\Omega'$ and $\mu(E\cap(\Omega'\times\mathbb T))\ge\nu/2$, apply (b) to $E\cap(\Omega'\times\mathbb T)$ (empty sections are unions of $0\le s$ arcs):
$\|f\|^2\le\exp(C_{11}\log\frac{24}\nu\log\frac{20As}\nu)\int_E|f-b|^2$. Hence, in the notation of Proposition 11.3 ($\kappa>2$), for large $j$ the
ω-sections of $E_j$ that are unions of at most $\exp(cC_jL_j^{\kappa-1})$ arcs carry less than half of $\mu(E_j)$ [proved; with random constants].

**Theorem D13 (band-limited functions; $b=0$) [proved].** If the spectrum of $f\in L^2_{\tt RF}$ lies in a set of $N\ge1$ consecutive
integers, then for every measurable $E$ with $\nu=\mu(E)>0$
$$\|f\|^2\le\exp\Bigl(C_{11}\log\frac{12}\nu\,\log\frac{20AN}\nu\Bigr)\int_E|f|^2\,d\mu .$$
So band-limited functions satisfy the inequality with the power 2 as long as $N\le\nu^{-O(1)}$, and $(\mathrm{DI}_3)$ as long as
$\log N=O(L^2)$; Proposition 6.1 gives $(A/\nu)^{2N+1}$, exponential in $N$.
*Proof.* Let $W=\{k_0,\dots,k_0+N-1\}$ contain the spectrum. By Lemma D1 (bathtub) it suffices to treat one set $E^*$ of measure
$\nu$ with $\{|f|<t\}\subset E^*\subset\{|f|\le t\}$. For each $\omega$, $|f(\omega,\theta)|^2=|\sum_{j<N}a_{k_0+j}\xi_{k_0+j}e(j\theta)|^2$, so $Q_\omega=|f(\omega,\cdot)|^2-t^2$
is a real trigonometric polynomial of degree $\le N-1$. If $Q_\omega\not\equiv0$, it has at most $2N-2$ zeros, the tie set $\{|f(\omega,\cdot)|=t\}$ is
finite, and $\{\theta:|f(\omega,\theta)|<t\}$ is an open set with at most $2N-2$ boundary points, hence a union of at most $\max\{1,2N-2\}\le2N$ arcs.
The $\omega$ with $Q_\omega\equiv0$ form a measurable set $Z$; choose $E^*=\{|f|<t\}\cup(Z\times[0,\lambda))$ with $\lambda\in[0,1]$ such that $\mu(E^*)=\nu$
(here $t$ is a $\nu$-quantile of $|f|$, so $\mu\{|f|<t\}\le\nu\le\mu\{|f|\le t\}=\mu\{|f|<t\}+P(Z)$, the tie sets off $Z$ being null by Fubini).
Every $\omega$-section of $E^*$ is then a union of at most $2N$ arcs, and Proposition D12(b) with $s=2N$ and $b=0$ gives the bound
for $E^*$, hence for $E$. $\square$
*Arithmetic progressions [proved].* The bound holds whenever the spectrum lies in an arithmetic progression $\{k_0+jd:0\le j<N\}$:
then $|f(\omega,\theta)|=|P(\omega,d\theta)|$ with $P=\sum_ja_{k_0+jd}\varphi_j$ (relabelling the signs), and $\theta\mapsto d\theta$ preserves $m$, so $|f|$ and $|P|$
have the same distribution on $Q$; by Lemma D1 the two functions have the same extremal ratio for every $\nu$, and $\|f\|=\|P\|$.
*Random constants [proved].* If the spectrum lies in $[-N,N]$ and $b$ is admissible, the same proof with $|f-b|$ in place of $|f|$
(bathtub for $\int_E|f-b|^2$; $|f(\omega,\cdot)-b(\omega)|^2-t^2$ has degree $\le2N$, so at most $4N$ arcs) gives
$\|f\|^2\le\exp(C_{11}\log\frac{12}\nu\log\frac{40AN}\nu)\int_E|f-b|^2$.
*Remark.* Thus a counterexample $(f_j,E_j)$ to $(\mathrm{DI}_\kappa)$, $\kappa>2$, must have spectral spread $\ge\exp(cC_jL_j^{\kappa-1})$ (Theorem D13),
at least $cC_jL_j^{\kappa-1}$ terms (Proposition 6.1), and θ-sections not depending on few signs (Theorem D11). For lacunary $f$ the
deterministic lacunary Turán bound applied to each $f(\omega,\cdot)$ gives the power 2 directly, so $f$ must also be far from lacunary
[sketch: this uses a lacunary Turán lemma with the bound $\exp(-C\log^2\frac2{m(G)})$, not checked here].

## 3. Twisted products

For an event $X$ ($p=P(X)>0$), a measurable twist $\phi:\Omega\to\mathbb T$ and a measurable $G\subset\mathbb T$ ($g=m(G)>0$) let
$$E(X,\phi,G)=\{(\omega,\theta):\omega\in X,\ \theta-\phi(\omega)\in G\},\qquad\mu(E)=pg.$$
$\Lambda(\omega,\theta)=(\omega,\theta+\phi(\omega))$ is a measure-preserving bijection of $Q$ with $E=\Lambda(X\times G)$, so
$\int_Eh\,d\mu=\int_{X\times G}h\circ\Lambda\,d\mu$. For $f=\sum_{k\in W}a_k\varphi_k$, $W$ finite,
$f\circ\Lambda(\omega,\theta)=\sum_ka_ke(k\theta)\eta_k(\omega)$ with the **twisted signs** $\eta_k=\xi_ke(k\phi)$. The twisted operator on $\mathbb C^W$ is
$\langle S^\phi_Wc,c\rangle=\int_X|\sum_{k\in W}c_k\eta_k|^2dP$; its diagonal is $p$. Let $d^\phi_W=\dim\mathbf 1_{[0,p/2)}(S^\phi_W)$.

**Lemma D3 (twisted dimension lemma on a window) [proved].** If $W$ consists of $N\ge1$ consecutive integers, then for every
event $X$ and every measurable twist $\phi$,
$$d^\phi_W<c_0^{-1}\Bigl(\log\frac6p+2\log N+4.2\Bigr).$$
*Proof.* Let $1\le d\le d^\phi_W$ and let $u_1,\dots,u_d$ be orthonormal in $\mathbf 1_{[0,p/2)}(S^\phi_W)\mathbb C^W$, so that
$\langle S^\phi_Wu_j,u_j\rangle<\frac p2$. Put $Q(\theta,\omega)=\sum_j|\sum_{k\in W}u_{jk}e(k\theta)\xi_k(\omega)|^2$ and
$K(\omega)=Q(\phi(\omega),\omega)=\sum_j|\sum_ku_{jk}\eta_k(\omega)|^2$. Then $\int_XK\,dP=\sum_j\langle S^\phi_Wu_j,u_j\rangle<\frac{pd}2$.
*Fixed θ.* The vectors $(u_{jk}e(k\theta))_k$ are orthonormal in $\ell^2(\mathbb Z)$, so Lemma 10.2(a) gives
$P\{Q(\theta,\cdot)<\frac34d\}\le2e^{-c_0d}$ for every $\theta$.
*All θ.* For fixed $\omega$, $Q(\cdot,\omega)=\sum_j\sum_{k,l\in W}u_{jk}\overline{u_{jl}}\xi_k\xi_le((k-l)\theta)$ is a trigonometric polynomial of degree
$\le N-1$ with $0\le Q\le\sum_j(\sum_k|u_{jk}|)^2\le dN$, so $|\partial_\theta Q|\le2\pi(N-1)dN$ (Bernstein). With $R=\lceil16\pi N^2\rceil\le52N^2$ and
$\theta_i=i/R$, each $\theta$ is within $\frac1{2R}$ of some $\theta_i$, whence $Q(\theta,\omega)\ge Q(\theta_i,\omega)-\frac d{16}$. Therefore
$P\{\inf_\theta Q(\theta,\cdot)<\frac{11}{16}d\}\le2Re^{-c_0d}$ (the infimum is measurable by continuity in $\theta$).
*Trace.* $K\ge\inf_\theta Q(\theta,\cdot)\ge0$ gives $\int_XK\ge\frac{11}{16}d(p-2Re^{-c_0d})$. With the upper bound, $\frac{11}{16}(p-2Re^{-c_0d})<\frac p2$, i.e.
$e^{c_0d}<\frac{22R}{3p}\le\frac{382N^2}p\le\frac6pe^{4.2}N^2$. Since $d\le d^\phi_W$ was arbitrary, the claim follows. $\square$

**Theorem D4 (twisted products, band-limited functions) [proved].** Let $E=E(X,\phi,G)$, let $f=\sum_{k\in W}a_k\varphi_k\ne0$ with $W$ a
set of $N$ consecutive integers, and let $b$ be a random constant with $\|b\|_\infty\le\frac1{20}\|f\|$. Then
$$\int_E|f-b|^2\,d\mu\ \ge\ \frac p{5(N+1)}\Bigl(\frac gA\Bigr)^{2d^\phi_W+3}\|f\|^2,\qquad
\|f\|^2\le\exp\Bigl(C\Bigl(\log\frac6p+\log(N+1)\Bigr)\log\frac{2A}g\Bigr)\int_E|f-b|^2 ,$$
with $C=8c_0^{-1}+3$. No condition on $X$, $\phi$, $G$.

*Proof.* Normalize $\|f\|=1$; let $\kappa=\frac1{20}$, $b'=b/\kappa$, $H=\mathbb C^W\oplus\mathbb C$, $\Psi(c,\beta)=\sum_kc_k\eta_k-\beta b'\in L^2(X)$,
$\widetilde S=\Psi^*\Psi$. Since $|\eta_k|=1$ and $|b'|\le1$, $\|\Psi(c,\beta)\|_{L^2(X)}\le\sqrt p(\sum_k|c_k|+|\beta|)\le\sqrt{p(N+1)}\,|(c,\beta)|$, so
$0\le\widetilde S\le p(N+1)I$ (this replaces $\widetilde S\le2I$, which fails for twisted signs, Proposition D5). The compression of $\widetilde S$
to $\mathbb C^W\oplus0$ is $S^\phi_W$; exactly as in the proof of Theorem 1.6 ("the bad subspace"),
$\widetilde V=\mathbf 1_{[0,p/2)}(\widetilde S)H$ has $\dim\widetilde V\le d^\phi_W+1$. Let $x(\theta)=((a_ke(k\theta))_{k\in W},\kappa)$. Then
$\langle\widetilde Sx(\theta),x(\theta)\rangle=\int_X|f\circ\Lambda(\cdot,\theta)-b|^2dP$, and by the change of variables and Tonelli,
$\int_E|f-b|^2=\int_G\langle\widetilde Sx(\theta),x(\theta)\rangle\,d\theta$.
*Averaging.* $\int_0^1\langle\widetilde Sx,x\rangle\,d\theta=\int_X\int_0^1|f(\omega,\theta+\phi(\omega))-b(\omega)|^2d\theta\,dP=\int_X\int_0^1|f(\omega,\theta)-b(\omega)|^2d\theta\,dP\ge p(1-\kappa)^2$
(rotation invariance of $d\theta$, Lemma 2.1(a), triangle inequality). With $F=\mathrm{dist}(x,\widetilde V)^2$ and the spectral sandwich
$\frac p2F\le\langle\widetilde Sx,x\rangle\le\frac p2(1+\kappa^2)+p(N+1)F$, integration gives $\int_0^1F\ge\frac{(1-\kappa)^2-(1+\kappa^2)/2}{N+1}\ge\frac{0.4}{N+1}$.
*Restriction to $G$.* Lemma 10.1 with $\dim\widetilde V\le d^\phi_W+1$ gives $\int_GF\ge(\frac gA)^{2d^\phi_W+3}\frac{0.4}{N+1}$, and
$\int_E|f-b|^2\ge\frac p2\int_GF$. *Constants.* Let $\ell_p=\log\frac6p\ge\log6$, $\ell_N=\log(N+1)\ge\log2$, $\ell_g=\log\frac{2A}g\ge\log4$, so
$\ell_p+\ell_N\ge\log12>2.48$. By Lemma D3, $2d^\phi_W+3\le2c_0^{-1}(\ell_p+2\ell_N+4.2)+3\le(7.4c_0^{-1}+1.21)(\ell_p+\ell_N)$ (using
$4.2\le1.7(\ell_p+\ell_N)$ and $3\le1.21(\ell_p+\ell_N)$), and $\log\frac{5(N+1)}p\le\log5+\ell_N+\ell_p\le1.65(\ell_p+\ell_N)\le1.2(\ell_p+\ell_N)\ell_g$. Hence
$\log\frac{\|f\|^2}{\int_E|f-b|^2}\le\log\frac{5(N+1)}p+(2d^\phi_W+3)\log\frac Ag\le(7.4c_0^{-1}+2.41)(\ell_p+\ell_N)\ell_g$. $\square$

**Proposition D5 (the twisted dimension lemma fails off windows; the $\log N$ is necessary) [proved].** Let $M\ge4$ be even,
$d\ge2$, $k_j=M^j$ ($1\le j\le d$), $\beta_j=\frac14(1-\xi_{k_j})\in\{0,\frac12\}$, $\phi=\sum_{i=1}^d\beta_iM^{-i}$ (a twist depending on $d$ signs),
$X=\Omega$. Then for every $\omega$ and $j$,
$$\eta_{k_j}(\omega)=\xi_{k_j}e(k_j\phi(\omega))=e(r_j(\omega)),\qquad0\le r_j\le\frac1{2(M-1)} .$$
Consequently: (a) on $\{c\in\mathrm{span}\{e_{k_j}\}:\sum_jc_j=0\}$ (dimension $d-1$), $\langle S^\phi c,c\rangle\le\frac{\pi^2d}{(M-1)^2}|c|^2$, so for
$M-1>\pi\sqrt{2d}$ the window $W=[M,M^d]$ has $d^\phi_W\ge d-1$ although $d_\Omega=0$ (Lemma 10.3); with $M\asymp\sqrt d$ this is
$d^\phi_W\ge c\log N/\log\log N$, $N=|W|$, so the term $\log N$ in Lemma D3 cannot be replaced by $o(\log N/\log\log N)$;
(b) for $U=\{\sum c_j=0\}$ and every $\omega$, $\inf_\theta K_U(\theta,\omega)\le\frac{\pi^2d}{(M-1)^2}$: the lower tail of Lemma 10.2(a), uniformly in
$\theta=\phi(\omega)$, fails with probability one; (c) $\langle S^\phi c,c\rangle\ge(d-1)^2/d$ for $c=d^{-1/2}(1,\dots,1)$ if $\sum_j\pi/(M-1)\le1$: the twisted
operator is not uniformly bounded. (d) For digit bases $M_j=2^{j+4}$, frequencies $k_j=M_1\cdots M_j$ and
$\phi=\sum_i\beta_i/(M_1\cdots M_i)$, a *single* twist has, for every $d$, compression to $\mathrm{span}\{e_{k_1},\dots,e_{k_d}\}$ with at least
$d-1$ eigenvalues below $\frac12$ and one eigenvalue $\ge(d-1)^2/d$.

*Proof.* $M^j\phi=\sum_{i<j}\beta_iM^{j-i}+\beta_j+\sum_{i>j}\beta_iM^{j-i}$; for $i<j$, $\beta_iM^{j-i}\in\mathbb Z$ ($M$ even, $\beta_i\in\{0,\frac12\}$), so
$M^j\phi\equiv\beta_j+r_j$ with $0\le r_j\le\frac12\sum_{m\ge1}M^{-m}=\frac1{2(M-1)}$; and $e(\beta_j)=\xi_{k_j}$, so $\eta_{k_j}=e(r_j)$ and
$|\eta_{k_j}-1|\le2\pi r_j\le\frac\pi{M-1}$. If $\sum c_j=0$, then $|\sum_jc_j\eta_{k_j}|=|\sum_jc_j(\eta_{k_j}-1)|\le|c|\,(\sum_j|\eta_{k_j}-1|^2)^{1/2}\le\frac{\pi\sqrt d}{M-1}|c|$;
this gives (a) by min-max. For (b), take a real orthonormal basis of $U$; then $K_U(\phi(\omega),\omega)=\|P_U\eta\|^2$ with
$\eta=(\eta_{k_j})_j$, and $\|P_U\eta\|^2=\sum_j|\eta_{k_j}-\bar\eta|^2\le\sum_j|\eta_{k_j}-1|^2\le\frac{\pi^2d}{(M-1)^2}$, where $\bar\eta$ is the mean of the
$\eta_{k_j}$; this is $<\frac34(d-1)$ as soon as $M-1>\pi\sqrt{8/3}\,$ and $d\ge2$. For (c), $|\sum_j\eta_{k_j}|\ge d-\sum_j|\eta_{k_j}-1|\ge d-1$. For (d),
$k_j\phi\equiv\beta_j+r_j$ with $0\le r_j\le\sum_{i>j}\frac12(M_{j+1}\cdots M_i)^{-1}\le\frac1{M_{j+1}}$, so $|\eta_{k_j}-1|\le2\pi/M_{j+1}$; then on $\{\sum c_j=0\}$,
$|\sum_jc_j\eta_{k_j}|^2\le|c|^2\sum_j4\pi^2M_{j+1}^{-2}=|c|^2\cdot4\pi^2/3072<\frac12|c|^2$, and $\sum_j2\pi/M_{j+1}=2\pi/32<1$ gives the large
eigenvalue. $\square$

[numerical] `code_D/twist_search.py`, experiment (A): for $M\in\{4,8,16,32\}$, $d\le10$, the number of eigenvalues below $\frac12$ is
exactly $d-1$ (also for $M=4$, where the proven sufficient condition fails), and $\lambda_{\max}\approx d$.

*Remarks.* (i) These sets are not counterexamples: for $f=\sum_ja_j\varphi_{k_j}$, $|f\circ\Lambda-P|\le\frac\pi{M-1}\sum_j|a_j|$ with the deterministic
lacunary polynomial $P=\sum_ja_je(M^j\theta)$, and Proposition 6.1 gives $\exp(Cd\log\frac Ag)$ in any case [proved]. The twist
converts random signs into a deterministic lacunary series. Exact alignment of two digits is impossible ($e(M\phi)=\pm1$ forces
$e(M^2\phi)$), so errors $r_j\asymp\frac1M$ remain; heuristically the depth then stays $\gtrsim M^{-2}$, while the frequencies that
could make a deep zero on an arc of length $g$ must be $\lesssim g^{-1}$ [heuristic; experiment (C) agrees]. (ii) Lemma D3 and Proposition D5 together: *a twist can absorb about $\log N$ signs from a
window of length $N$, not more* (up to $\log\log N$).

[numerical] `code_D/twist_dim.py`: on windows of $N\le10$ consecutive frequencies with $p=1$, adversarial twists reach
$d^\phi_W\approx N/2$ ($2,2,3,3,4,4,5,6$ for $N=3,\dots,10$; table in §6). For such small $N$ this is consistent with Lemma D3 (whose bound exceeds $N$ for small
$N$ because $c_0$ is small), but it shows that the dimension of the bad subspace is large long before the loss is.

**Remark D10 (twisted products over long arcs contain large products) [proved; elementary].** Suppose there are measurable
$I_1,\dots,I_K\subset\mathbb T$ with $m(I_j)\ge h$ such that every translate $G+t$ contains some $I_j$ up to a null set. Let
$X_j=\{\omega\in X:m(I_j\setminus(G+\phi(\omega)))=0\}$ (measurable, as $t\mapsto m(I_j\setminus(G+t))$ is continuous). Then $X=\bigcup_jX_j$, so
$P(X_j)\ge p/K$ for some $j$, and $X_j\times I_j\subset E(X,\phi,G)$ up to a null set; Theorem 1.6 gives, for every admissible $b$,
$$\|f\|^2\le\exp\Bigl(C_{11}\log\frac{6K}p\,\log\frac{2A}h\Bigr)\int_{E(X,\phi,G)}|f-b|^2 .$$
If $G$ contains an arc of length $g_1$, take $K=\lceil2/g_1\rceil$ and $I_j=[\frac jK,\frac{j+1}K)$: an arc $[s,s+g_1)$ contains $I_j$ for $j=\lceil sK\rceil$,
and $\frac1K\ge\frac{g_1}3$; the bound is $\exp(C_{11}\log\frac{18}{pg_1}\log\frac{6A}{g_1})$, the power 2 if $g_1\ge(pg)^{O(1)}$. So Problem 11.4 is open only for
$G$ without long arcs, Cantor-like at the scale $(pg)^{O(1)}$; for nowhere dense $G$ no product subset exists at all
(Proposition D6). The twisted arcs of the numerics (B), (D) are covered by this remark; there the numerics test only the
*bilinear* form (Lemma W at $p=1$ asks for a bound polynomial in $g$, and the remark gives $\exp(-C\log^2\frac2g)$).

## 4. An explicit obstruction set for the product method

**Proposition D6 (twisted fat Cantor sets contain no product set) [proved].** Let $X$ be an event with $P(X)>0$, let
$\phi:\Omega\to\mathbb T$ be measurable with $\phi_*(P|_X)\ll m$, and let $G\subset\mathbb T$ be closed with empty interior and $m(G)>0$. Then
$E=E(X,\phi,G)$ contains no product set $Y\times H$ with $P(Y)m(H)>0$, even up to a null set. Example: $\phi=\sum_{j\ge1}2^{-j}\frac{1-\xi_{2j+1}}2$
(uniform, so $\phi_*(P|_X)\le m$ for every $X$) and $G$ a fat Cantor set.

*Proof.* Suppose $\mu((Y\times H)\setminus E)=0$. Since $E\subset X\times\mathbb T$, $P(Y\setminus X)m(H)=0$, so $P(Y\setminus X)=0$. By Fubini there is
$Y'\subset Y\cap X$ with $P(Y')=P(Y)$ and $m(H\setminus(G+\phi(\omega)))=0$ for $\omega\in Y'$. Let $H^*$ be the set of Lebesgue density points of
$H$; $m(H^*)=m(H)>0$. For $\omega\in Y'$ and $h\in H^*$, every neighbourhood of $h$ meets $H\cap(G+\phi(\omega))$ in positive measure, so $h$ lies
in the closed set $G+\phi(\omega)$. Hence $\phi(Y')\subset Z:=\bigcap_{h\in H^*}(h-G)$, a closed set with $\phi_*(P|_X)(Z)\ge P(Y')>0$, so $m(Z)>0$. But
$H^*-Z\subset G$, and by Steinhaus's theorem ($\mathbf 1_{H^*}*\mathbf 1_{-Z}$ is continuous, non-negative, with integral $m(H^*)m(Z)>0$), $H^*-Z$
contains an open interval, contradicting $\mathrm{int}\,G=\emptyset$. $\square$

**What it shows [proved by inspection of hypotheses, except where marked].** Let $E_\mu=E(X_\mu,\phi,G_\mu)$ with $\phi$ uniform as
above, $P(X_\mu)=m(G_\mu)=\sqrt\mu$, and $G_\mu$ closed nowhere dense; for instance $G_\mu$ = the union of fat Cantor sets of relative
measure $\frac12$ placed in the component intervals of a Cantor-type set of Heuristic 7.7.
(1) Theorem 1.6, Corollary 10.4, Corollary 10.5(a), Theorem D2 and Proposition D12 give nothing for $E_\mu$ (no product subsets
of positive measure; by the proofs of D2(a),(b), neither family of sections takes finitely many values). Corollary 10.5(b) and
Theorem D11 do not apply (the θ-sections $\{\omega\in X:\theta-\phi(\omega)\in G\}$ depend on all the signs of $\phi$), nor does Corollary 9.2
(sections are nowhere dense); Theorems D4 and D13 cover only band-limited $f$ (window length $\le\mu^{-O(1)}$ for the power 2).
(2) As already noted after Proposition 11.3 in the paper, $\mu(E)$, $\Delta_s(E)=P(X)\Delta_s(G)$ and
$\mu(\bigcap_k(E-kt))=P(X)m(\bigcap_k(G-kt))$ are those of the product $X_\mu\times G_\mu$, on which (Heuristics 7.7, 8.8) the
spreading scheme is slow [heuristic]. For products this slowness is harmless because Theorem 1.6 applies; for $E_\mu$ it is not.
(3) Whether Corollary 10.6 (stability) applies depends on the gap structure of $G_\mu$ (it needs a product $R$ with
$\mu(R)\ge\mu^{A'}$ and $\mu(R\setminus E_\mu)\le e^{-CL^2}\mu(R)$-type defects) [heuristic, not written].
So $E_\mu$ is an explicit family on which no verified argument gives better than Theorem 1.4, and on which the product method
cannot work even in principle. It is the natural test case for Problem 11.7.

## 5. Bounded VC dimension does not give product sets

**Proposition D8 [proved].** For every prime power $q$ and every $\mu_0\in(0,1]$ there is a set $E\subset Q$ with
$\mu(E)=\mu_0(1-\frac{q+1}{n})$, $n=q^2+q+1$, such that the families $\{E^\theta\}_\theta$ (subsets of $\Omega$) and $\{E_\omega\}_\omega$ (subsets of
$\mathbb T$) both have VC dimension 2, and every product $Y\times H\subset E$ (up to a null set) has $P(Y)m(H)\le\mu_0\frac q{(q+1)^2}\le\frac{2\mu(E)}q$.

*Proof.* Let $U=\sum_{j\ge1}2^{-j}\frac{1-\xi_{2j}}2$ (uniform on $[0,1)$), $\Omega_i=\{U\in[\frac{i-1}n,\frac in)\}$, $I_j=[\frac{j-1}n,\frac jn)$, and $Z$ an event of
probability $\mu_0$ depending only on odd-indexed signs (so $P(Z\cap\Omega_i)=\mu_0/n$). Identify $\{1,\dots,n\}$ with the points and with
the lines of $PG(2,q)$, and let $E=\bigcup\{(Z\cap\Omega_i)\times I_j:\ i\notin j\}$. Each line has $q+1$ points, so
$\mu(E)=\mu_0(1-\frac{q+1}n)$. *VC dimension.* $E^\theta=Z\cap\bigcup_{i\notin j}\Omega_i$ for $\theta\in I_j$. Points of $\Omega$ in one cell cannot be
separated, so a shattered set has its points in distinct cells, and it is shattered iff the corresponding points of the
plane are shattered by complements of lines, iff they are shattered by lines. Two points are (a line avoiding both exists
for $q\ge2$; the joining line; lines through one but not the other), three are not (all three on a line forces collinearity,
then no line contains exactly two). The ω-sections are handled by duality. *Products.* If $Y\times H\subset E$ a.e., let
$X'=\{i:P(Y\cap\Omega_i)>0\}$, $Y''=\{j:m(H\cap I_j)>0\}$; every $(i,j)\in X'\times Y''$ is non-incident (else $(Y\cap\Omega_i)\times(H\cap I_j)$ is
a non-null subset of $Q\setminus E$), and $P(Y)m(H)\le\frac{\mu_0|X'|}n\frac{|Y''|}n$. For the incidence matrix $N$ of $PG(2,q)$,
$NN^{\mathsf T}=qI+J$, so its singular values are $q+1$ (on $\mathbf 1$) and $\sqrt q$; writing $\mathbf 1_{X'}=\frac{|X'|}n\mathbf 1+x$,
$\mathbf 1_{Y''}=\frac{|Y''|}n\mathbf 1+y$ with $x,y\perp\mathbf 1$, we get
$0=\mathbf 1_{X'}^{\mathsf T}N\mathbf 1_{Y''}\ge\frac{(q+1)|X'||Y''|}n-\sqrt q\sqrt{|X'||Y''|}$, i.e. $|X'||Y''|\le\frac{qn^2}{(q+1)^2}$. $\square$

So a bound for bounded-VC sets cannot come from product subsets alone. These sets are not hard for the inequality: their
θ-sections take $n$ values, and D2(a) gives $\exp(CL(L+\log n))$; what fails is uniformity in $n$ from VC dimension alone.
(Approximate bicliques would not help either: Corollary 10.6 needs defects $\le e^{-CL^2}$, and the regularity-type lemmas for
bounded VC dimension give polynomial defects only.) **[failed: VC route]**

## 6. Lower-bound search and numerics

**[numerical] Experiments** (`code_D/`, all with exact enumeration of $2^N$ sign patterns, exact arc integrals, double
precision; ratios are $1/\lambda_{\min}$ of the exact quadratic form, so each reported ratio is attained by an explicit $(E,f)$):

* (B), (D) `twist_search.py`, `twist_search2.py`: $X=\Omega$ ($p=1$), $S=\{0,\dots,N-1\}$, $G$ an arc of length $g$. Untwisted ratio $=1/g$.
  Best adversarial twist (alternating minimization over $f$ and the rotation of each branch, 10 starts):
  $\log$ ratio $=7.82$ for $g=\frac1{16}$ and $11.97$–$11.98$ for $g=\frac1{64}$, for **every** $N\in\{2,3,4,6,8,10,12\}$; the prediction of the one-free-zero
  mechanism, $f=\frac1{\sqrt2}(\varphi_0-\varphi_1)$ rotated so that the zero of $1-e(\theta)$ sits at the centre of $G$, is
  $\log\frac6{\pi^2g^3}=7.82$, $11.98$.
* (B), (D′): atoms $X=\{\xi_0=\dots=\xi_{s-1}=1\}$, $s\in\{2,3,4\}$, $N\le12$: the best twisted ratio found **equals** the untwisted
  product ratio in all 60 cases (e.g. $\log$ ratio $22.08$ for $s=4$, $g=\frac1{16}$).
* (C): lacunary $S=\{0\}\cup\{M^j\}$: best twisted $\log$ ratio $5.08$ ($M=4$, $g=\frac1{16}$), below the one-free-zero value; the
  digit-alignment twist of D5 gives only $3.09$.
* (E) `twist_dim.py`: largest twisted bad dimension found on windows ($p=1$): $N=3,\dots,10\ \mapsto\ 2,2,3,3,4,4,5,6$.
* (F) `general_search.py`, `general_search2.py`: **arbitrary sets** in a finite model ($b=0$): $N=10$ signs, frequencies
  $0,\dots,9$, $E$ any union of (sign pattern, cell) pairs with $512$ cells $[\frac j{512},\frac{j+1}{512})$, $\mu=2^{-2},\dots,2^{-10}$;
  alternating minimization ($f\leftarrow$ bottom eigenvector, $E\leftarrow$ the cells of least energy; monotone), about 25 starts
  per $\mu$ (atoms × arcs, multi-zero twisted sets, random $f$, continuation from the previous $\mu$, basin hopping). When
  $\lambda_{\min}<10^{-11}$ the final eigenvalue is recomputed in 50-digit arithmetic. Results ($\log$ ratio, quotient by
  $\log^2\frac2\mu$): $3.69\,(0.85)$, $7.21\,(0.94)$, $11.10\,(0.92)$, $15.85\,(0.92)$, $21.01\,(0.89)$, $27.27\,(0.89)$, $33.87\,(0.87)$,
  $40.89\,(0.85)$, $44.67\,(0.77)$ for $\mu=2^{-2},\dots,2^{-10}$; best atom × arc: $1.39,\dots,35.26$. Every winner is a
  **$k$-fold zero twisted set**: with $k=3,3,4,4,5,5,6$ for $\mu=2^{-4},\dots,2^{-10}$, $X_\pm=\{\xi_j=\xi_0(\pm1)^j,\ 1\le j\le k\}$, $f\approx\xi_0$-multiple of
  $(1\pm e(\theta))^k$ on $X_\pm$ (so $|a_j|\propto\binom kj$, as printed), $E=X_+\times(\frac12+I)\cup X_-\times I$ with $I$ a centred arc
  (at $\mu=2^{-4}$ plus two arcs of 5 cells on which the larger event $\{\xi_3=\pm\xi_0\}$ is included); its sections take
  3 (at $\mu=2^{-4}$: 5) values in each variable, so Theorem D2(a) applies. Its value is $\approx\frac{1}{2\log2}\log^2\frac1\mu$ to leading
  order (the NNS rate; the measured quotients decrease towards $\frac1{2\log2}\log^2\frac1\mu/\log^2\frac2\mu$). So in this model the local
  optima found are few-section sets and the growth is $\log^2$; this says nothing about $N\to\infty$ at fixed $\mu$, where a
  counterexample would have to live (Corollary D2′), and a local search can miss isolated optima.
  **[proved] No finite model of this kind can show $\kappa^*>2$:** its functions have spectrum in a window of length $N$, so by
  Theorem D13 the ratio is $\le\exp(C_{11}\log\frac{12}{\mu}\log\frac{20AN}\mu)=\exp(O_N(\log^2\frac2\mu))$ for *all* sets. A numerical search for
  $\kappa^*>\kappa$ needs windows of length $N\ge\exp(cCL^{\kappa-1})$, i.e. $2^N$ sign patterns for exhaustive enumeration
  (the constants $c$, $C$ are not explicit, so we do not quantify this).
* (F″) `general_search3.py`: the same search for $N=4,6,8,10,12$ signs at $\mu=2^{-4},2^{-6},2^{-8}$. The best $\log$ ratio found does
  not grow with $N$: $11.10$, $21.01$, $33.87$ for every $N\ge6$ (for $N=4$: $11.09$, $20.70$, $30.40$), always attained by a 3- or
  5-section set whose function has $4$, $5$, $6$ non-zero coefficients (a $k$-fold zero with $k=3,4,5$). So in this range extra
  signs and frequencies are not used by the optimizer; Theorem D13 allows growth at most polynomial in $N$ at fixed $\mu$.
* (G) `check_D12.py`: checks of two proved steps. Counting step of Proposition D12(b) on 300 random sets (40 equally likely
  atoms, at most $s\le8$ random arcs per section, three length distributions): $\max_jP(X_j)/(\nu/2)\ge2.71$ in every trial (the
  proof gives $\ge1$). Arc count in Theorem D13 for 400 random $f$ with spectrum in a window of $N=2,\dots,12$ integers and five
  quantile thresholds: $\{|f(\omega,\cdot)|<t\}$ never has more than $2N-3$ arcs (the proof gives $\le2N$; $N=1$ is the tie case $Z$).

**[heuristic] Branch counting.** Condition on the event, so that $r$ signs of $f$ remain free: $f(\omega,\cdot)$ runs through $2^r$
branches with shared coefficients ($n$ complex numbers). A twist gives each branch one free location $t_\varepsilon$. Vanishing to
order $m$ at $t_\varepsilon$ for every branch is $2^rm$ linear conditions; the locations add $2^r$ real parameters; rank deficiency
of a $2^rm\times n$ matrix has complex codimension $2^rm-n+1$. So generically $2(2^rm-n+1)\le2^r$, i.e. $m\le\frac12+\frac{n-1}{2^r}$: with many
branches the twist buys a zero of order about one per branch — exactly what (D) shows — while fixing signs (reducing $r$) costs
a factor 2 per sign, as for products. The exceptions are non-generic configurations in which the branches are rotations of
each other; that forces lacunary spectra (D5), where the alignment errors $\asymp\frac1M$ prevent depth. This is consistent with
$\kappa^*=2$ and with a positive answer to Problem 11.4.

**[failed] Constructions tried for $\kappa^*>2$** (all give exponent $\le2$ by the accounting "depth $\approx$ (number of exact
linear conditions) $\times$ (log of inverse arc length), cost $\approx$ (number of conditions) + (log inverse arc length)"):
twisted lacunary alignment (D5; errors $\asymp\frac1M$); multi-block NNS sets (cost adds over blocks, depth does not multiply);
Prouhet–Tarry–Escott-type events (probability $\approx N^{-m^2/2}$ for $m$ moment conditions, depth $(Nr)^{2m}$); Thue–Morse sign
patterns (depth $(Nr)^{2\log_2N}$ at cost $2^{-N}$); Gaussian-type approximate vanishing (cost $\log\frac1\delta$ per condition). In each
case $\log$ ratio $\lesssim\log^2\frac1\mu$.

## 7. The smallest missing lemma

**Lemma W (worst-rotation Turán lemma; open).** There is $C$ such that for every event $X$ with $P(X)=p$, every measurable
$G\subset\mathbb T$ with $m(G)=g$ and every $f\in L^2_{\tt RF}$,
$$\int_X\inf_{t\in\mathbb T}\int_{G+t}|f(\omega,\theta)|^2\,d\theta\,dP(\omega)\ \ge\ \exp\Bigl(-C\log\frac2p\log\frac2g\Bigr)\|f\|^2 .$$
*Equivalence with Problem 11.4 for $b=0$ [proved].* For any function $B(p,g)>0$, Lemma W with the right side $B(p,g)\|f\|^2$ holds iff
$\int_{E(X,\phi,G)}|f|^2\ge B(p,g)\|f\|^2$ for all twisted products and all $f$; with $B=\exp(-C\log^2\frac2{pg})$ this is Problem 11.4 for
$b=0$, and the bilinear $B$ above is the twisted form of Theorem 1.6. Indeed, for every twist, $\int_{E(X,\phi,G)}|f|^2\ge$ the left side (pointwise in $\omega$);
conversely, for $f$ with finitely many terms the function $(\omega,t)\mapsto\int_{G+t}|f(\omega,\cdot)|^2$ is continuous in $t$ and depends on
finitely many signs, so a measurable $\epsilon$-minimizer $\phi(\omega)$ exists and $\int_{E(X,\phi,G)}|f|^2\le$ left side $+\epsilon$; general $f$ by
truncation (both sides are continuous in $f$ in $L^2(Q)$, the left side because $|\inf_t a_t-\inf_tb_t|\le\sup_t|a_t-b_t|$ and
$\sup_t\int_{G+t}||f|^2-|f_N|^2|\le\int_{\mathbb T}||f|^2-|f_N|^2|$).
*Status.* Theorem D4 proves Lemma W for $f$ with spectrum in a window of length $N$, with $\exp(-C(\log\frac6p+\log N)\log\frac{2A}g)$;
Proposition D5 shows that the route through the dimension of the bad subspace cannot remove $\log N$; for $G$ containing an
arc of length $g_1$, Remark D10 gives the left side $\ge\exp(-C_{11}\log\frac{18}{pg_1}\log\frac{6A}{g_1})\|f\|^2$ (the power 2, not the bilinear
form); numerically (§6) the left side is $\approx\frac{\pi^2}6g^3\|f\|^2$ for $p=1$ and arcs. The bilinear form is open already for
$p=1$, arcs and general $f$, and for nowhere dense $G$ even the power 2 is open.
*Why it is the smallest missing piece on this line.* By Corollary D2′, Theorems D11, D13 and Proposition D6, a counterexample
$(f,E)$ to $(\mathrm{DI}_\kappa)$, $\kappa>2$, must have many distinct sections in both variables, θ-sections depending on many signs,
spectral spread $\ge\exp(cL^{\kappa-1})$, and $E$ may contain no product set; twisted products over Cantor-like $G$ are the simplest
such sets (Remark D10), and for them the spreading statistics are those of products. A proof of Lemma W must
use more than $\dim V$ in Lemma 10.1: a curve-Turán lemma for curves near infinite-dimensional, *rotation-structured* bad
subspaces (the multi-scale version of Lemma 10.1 suggested in the task). For $(\mathrm{DI}_3)$ in general the missing step is
still Problem 11.7, now needed only on sets as in Corollary D2′ and Proposition D9.

## 8. Novelty

As far as we can tell the following are new: the observation that Theorem 1.6 needs only *one* polynomial side, and the
resulting classes (θ-sections with few values, threshold and piecewise threshold sets) with the power 2 or $(\mathrm{DI}_3)$;
Theorem D11 (θ-sections depending on few signs that may vary with θ); Proposition D12(b) (sections with few arcs of any
lengths contain a product with one side $\ge\mu/2$; this re-proves Corollary 9.2 from Theorem 1.6 by counting); Theorem D13
(band-limited functions, bound $\exp(C\log\frac2\mu\log\frac{N}\mu)$, by the bathtub principle and D12(b));
the twisted dimension lemma on windows (Lemma D3) and Theorem D4, the first bound for twisted products over arbitrary
measurable $G$ whose twist depends on arbitrarily many signs (over long arcs the elementary Remark D10 suffices); the digit-alignment construction (Proposition D5) showing that the twisted dimension lemma, the
uniform lower tail and the boundedness of the twisted operator all fail, with $\log N$ sharp up to $\log\log N$; the
Steinhaus argument that twisted fat Cantor sets contain no product sets (Proposition D6); the reformulation of Problem 11.4 as
the worst-rotation Turán lemma; the observation that the reduction of Proposition 11.6 tolerates terminal terms $e^{O(L^3)}$ for
$(\mathrm{DI}_3)$ (Proposition D9); and the numerics: the "one free zero" law for twisted products, and the identification of the
best sets found in a finite model as $k$-fold zero twisted sets. The tools are standard: the
bathtub principle, Bernstein's inequality with a net, Steinhaus's theorem, the expander-mixing bound for projective planes
(the biclique bound $|X||Y|\le qn^2/(q+1)^2$ in Proposition D8 is classical in substance), and the paper's Lemmas 10.1, 10.2.

## 9. Claims ledger

| Claim | Statement | Tag |
|---|---|---|
| D1 | bathtub; $(\mathrm{DI}_\kappa)\Leftrightarrow(\mathrm{SB}_\kappa)$ for $b=0$ | [proved; standard] |
| D2(a) | θ-sections with $\le K$ values: $\exp(C_{11}\log\frac{12}\mu\log\frac{4AK}\mu)$ | [proved] |
| D2(b) | ω-sections with $\le K$ values: $\exp(C_{11}\log\frac{12K}\mu\log\frac{4A}\mu)$ | [proved] |
| D2(c) | threshold sets: power 2, $\exp(C_{11}\log\frac{12}\mu\log\frac{16A}\mu)$ | [proved] |
| D2(d) | piecewise threshold, $K$ pieces: $\exp(C_{11}\log\frac{24}\mu\log\frac{32AK}\mu)$ | [proved] |
| D2(iv) | dominance sets of rank $r$: power 2 | [sketch] |
| D2′ | counterexamples have $>\exp(cC_jL_j^{\kappa-1})$ distinct sections in each variable | [proved] |
| D9 | Problem 11.7 needed only on sets with $\pi(E)>A'L^3$ (for $(\mathrm{DI}_3)$) | [proved, conditional on Prop. 11.6 (†)] |
| D11 | θ-sections depending on $\le s$ (varying) signs, $b=0$: $10(A/\mu)^{2s+2}$; robust form | [proved]; $b\ne0$ open |
| D12 | (a) one arc of length $h$ in sections of outer probability $q$: $\exp(C_{11}\log\frac{18}{qh}\log\frac{6A}h)$; (b) $\le s$ arcs per section: $\exp(C_{11}\log\frac{12}\mu\log\frac{10As}\mu)$, contains Corollary 9.2; robust form: in a counterexample, sections with $\le\exp(cC_jL_j^{\kappa-1})$ arcs carry $<\frac12\mu(E_j)$ | [proved; elementary] |
| D13 | spectrum in a window (or arithmetic progression) of length $N$, $b=0$, every $E$: $\exp(C_{11}\log\frac{12}{\mu}\log\frac{20AN}\mu)$; spectrum in $[-N,N]$ with random constants: $\exp(C_{11}\log\frac{12}{\mu}\log\frac{40AN}\mu)$ | [proved] |
| D13 rem. | lacunary $f$ give the power 2 | [sketch] |
| D3 | twisted dimension on a window: $<c_0^{-1}(\log\frac6p+2\log N+4.2)$ | [proved] |
| D4 | twisted products, window $N$: $\exp(C(\log\frac6p+\log(N+1))\log\frac{2A}g)$ | [proved] |
| D5 | digit alignment: $d^\phi\ge d-1$ at $p=1$, uniform lower tail fails, $S^\phi$ unbounded, $\log N$ sharp up to $\log\log$ | [proved]; (A) [numerical] |
| D10 | twisted products over $G$ containing an arc of length $g_1$: $\exp(C_{11}\log\frac{18}{pg_1}\log\frac{6A}{g_1})$ | [proved; elementary] |
| D6 | twisted fat Cantor sets contain no product set of positive measure | [proved] |
| D6(2) | spreading scheme slow on $E_\mu$ | [heuristic] |
| D8 | VC dimension 2, product content $\le2\mu(E)/q$ | [proved] |
| W ⇔ 11.4 | worst-rotation Turán lemma is equivalent to Problem 11.4 ($b=0$) | [proved] |
| W | Lemma W itself | open; [numerical] support for $p=1$ |
| §6 | one free zero; no twisting gain on atoms; $d^\phi_W\approx N/2$ for $N\le10$ | [numerical] |
| §6 (F) | arbitrary sets, $N=10$, $\mu\ge2^{-10}$: best found are $k$-fold zero twisted sets (3–5 sections), $\log$ ratio $0.77$–$0.94\log^2\frac2\mu$ | [numerical] |
| §6 (F′) | no fixed-window finite model can exhibit $\kappa^*>2$ (by D13) | [proved] |
| §6 (F″) | at fixed $\mu\in\{2^{-4},2^{-6},2^{-8}\}$ the best ratio found is the same for $N=6,\dots,12$ ($k+1$ active terms) | [numerical] |
| §6 (G) | checks of the counting step of D12(b) and of the arc count in D13 | [numerical] |
| §6 | branch counting; $\kappa^*=2$ expected | [heuristic] |
| §6 | five constructions for $\kappa^*>2$ | [failed] |
| (DI$_3$) for all sets | target | **not reached** |

## 10. Files

`code_D/twist_search.py` → `twist_search_out.txt` (experiments A, B, C); `code_D/twist_search2.py` → `twist_search2_out.txt`
(D, D′, E); `code_D/twist_dim.py` → `twist_dim_out.txt`; `code_D/general_search.py` → `general_search_out.txt` and
`code_D/general_search2.py` → `general_search2_out.txt` (F; the second imports the first and needs `mpmath`);
`code_D/general_search3.py` → `general_search3_out.txt` (F″; imports `general_search.py`); `code_D/check_D12.py` →
`check_D12_out.txt` (G). Run with `OMP_NUM_THREADS=2 nice -n 10 python3 <script>`; each takes under
two minutes on an idle machine.
