STATUS (2026-12-08 05:25 UTC, constructor A): §0–§3 written; §4–§9 in progress. Main question still [open].

# density-zero-spectrum — Constructor A

Target: N161 / P113-Q1, see `NOTE.md` §1–§2. Question **Q**: is there $F\in L^2(\mathbb R)$, $F\not\equiv0$, vanishing a.e.
outside a set $S$ of finite measure, whose spectrum $Q=\operatorname{supp}\widehat F$ has uniform density zero,
$D^*(Q)=\lim_{R\to\infty}\sup_x|Q\cap(x-R,x+R)|/(2R)=0$? **Q$_{\rm ind}$**: the same with $F=1_S$.

**Summary.**
- The main question stays **[open]**. What is proved here (constructor A; audit and blind reconstruction pending per ROLES.md):
  - **Theorem B (§5, new):** an indicator $1_S$, $0<|S|<\infty$, can never have its spectrum inside $\Lambda+[-W,W]$ when
    $\Lambda\cup(\Lambda+\Lambda)$ is $4W$-separated. Such skeletons can have $D^*(\Lambda+[-W,W])=0$ (Lemma S), and for the
    same skeletons the *measure* version holds (Prop C). So Riesz-product-type constructions cannot give Q$_{\rm ind}$, and
    any construction of Q$_{\rm ind}$ with bounded smear needs additively unstructured skeletons.
  - **Prop A (§2):** Benedicks-type necessary conditions on $Q$ for every example (full projections modulo every $c>0$;
    infinitely many points on both sides in almost every coset $\alpha+c\mathbb Z$ when $c|S|<1$). Standard method.
  - **Prop D (§3):** the set $Q$ of Amit–Olevskii's Theorem 2 has uniform density zero. Hence the *approximate* version of Q
    holds, and no strong-annihilation inequality can give a negative answer.
  - **Prop C (§4):** the measure version holds (singular Riesz product times a band-limited bump). Folklore level.
  - **Prop E (§6):** a Turán–Nazarov proof of Amit–Olevskii Theorem 1 that needs only *lower* density
    $<\pi^2\sigma^2/(18\log(3A/\sigma))$ ($\sigma$ = relative length of the periodic gap). Minor strengthening.
  - **Prop F (§7):** "averaged" sparsity of a single Zak fibre cannot imply uniqueness (the circle form of the
    Nazarov–Olevskii construction is a counterexample), so a negative answer must use the coherence of the whole Zak family.
- Main remaining gap (§9): the general (non-indicator) $F$ with spectrum in a separated skeleton (**Q$_{\rm sep}$**, open), and
  an exact-zero mechanism for additively unstructured skeletons.

---------------------------------------------------------------------------------------------------------------------------------

## §0. Conventions and cited facts

- $\widehat F(\xi)=\int F(x)e^{-2\pi ix\xi}dx$; $|A|$ = Lebesgue measure; $e_\lambda(t)=e^{2\pi i\lambda t}$.
- "Example" = a nonzero $F\in L^2$ vanishing a.e. off $S$, $|S|<\infty$. Then $F\in L^1$, $\widehat F\in C_0\cap L^2$,
  $Q=\operatorname{spec}F=\operatorname{supp}\widehat F$ is closed and $\widehat F=0$ on $\mathbb R\setminus Q$.
- $PW_W=\{f\in L^2(\mathbb R):\widehat f=0\text{ a.e. off }[-W,W]\}$, a closed subspace of $L^2$. Every $f\in PW_W$ has the
  continuous representative $f(t)=\int_{-W}^W\widehat f(\xi)e_\xi(t)d\xi$, with $\|f\|_\infty\le\|\widehat f\|_1\le(2W)^{1/2}\|f\|_2$.
- $D_Q(R)=\sup_x|Q\cap(x-R,x+R)|/(2R)$, $D^*(Q)=\lim_RD_Q(R)$ (exists, §1);
  $d_*(Q)=\liminf_{R\to\infty}|Q\cap(-R,R)|/(2R)$ (centred lower density).
- A set $X\subset\mathbb R$ is *$\rho$-separated* if $|x-y|>\rho$ for all distinct $x,y\in X$.

Cited facts (with hypotheses):
- **(C1) Trigonometric polynomials.** A trigonometric polynomial $P(\alpha)=\sum_{m\in M}c_me^{-2\pi i\alpha mp}$
  ($M\subset\mathbb Z$ finite, $p>0$) that vanishes on a set of positive measure has all $c_m=0$ (a nonzero one has finitely
  many zeros per period, being a nonzero polynomial in $e^{-2\pi i\alpha p}$ times a power of it).
- **(C2) Privalov / F.&M. Riesz / Jensen.** If $h\in L^1(\mathbb R/p\mathbb Z)$ has $\widehat h(k)=0$ for all $k<0$ and $h=0$ on
  a set of positive measure, then $h=0$ ($h$ is the boundary function of an $H^1$ function, and $\log|h|\in L^1$ unless $h=0$).
- **(C3) Turán–Nazarov lemma** (NOTE K7). For $p(x)=\sum_{j=1}^nc_je^{2\pi i\lambda_jx}$, an interval $I$ and measurable
  $E\subset I$ with $|E|>0$: $\sup_I|p|\le(A|I|/|E|)^{n-1}\sup_E|p|$, with $A\ge1$ an absolute constant.
- **(C4) Compact dual groups.** If $G$ is a countable abelian group with the discrete topology, its dual $K=\widehat G$ is a
  compact metrizable abelian group; with normalized Haar measure $m$, the characters $\chi_\gamma(\theta)=\theta(\gamma)$,
  $\gamma\in G$, form an orthonormal basis of $L^2(K,m)$, $\chi_\gamma\chi_{\gamma'}=\chi_{\gamma+\gamma'}$, and for
  $f,g\in L^2(K)$ the coefficients of $fg\in L^1(K)$ are $\widehat{fg}(\gamma)=\sum_{\eta\in G}\widehat f(\eta)\widehat g(\gamma-\eta)$
  (absolutely convergent). An $L^1(K)$ function with all coefficients zero vanishes $m$-a.e.
- **(C5) Riesz products** (Zygmund, *Trigonometric Series*, Vol. I, Ch. V, §7; J. Peyrière, Ann. Inst. Fourier 25:2 (1975)
  127–169). If $k_j\in\mathbb N$, $k_{j+1}\ge3k_j$ and $-1\le a_j\le1$, the products $\prod_{j\le J}(1+a_j\cos2\pi k_jt)$
  converge weak-$*$ to a probability measure $\mu$ on $\mathbb T=\mathbb R/\mathbb Z$, and $\mu$ is singular with respect to
  Lebesgue measure when $\sum a_j^2=\infty$ (the singularity criterion is stated there for $k_{j+1}/k_j\ge q>3$).

---------------------------------------------------------------------------------------------------------------------------------

## §1. Uniform density is a limit and an infimum (L1) [proved]

**Lemma 1.1 [proved].** For measurable $Q\subset\mathbb R$, $h^*(R):=\sup_x|Q\cap(x-R,x+R)|$ is nondecreasing and subadditive,
and $\lim_{R\to\infty}h^*(R)/(2R)$ exists and equals $\inf_{R>0}h^*(R)/(2R)$ (possibly with $h^*\equiv\infty$).

*Proof.*
1. Monotonicity is clear. For $R_1,R_2>0$ and $a=x-R_1-R_2$:
   $(a,a+2R_1+2R_2)\subset(a,a+2R_1)\cup\{a+2R_1\}\cup(a+2R_1,a+2R_1+2R_2)$, so
   $|Q\cap(x-R_1-R_2,x+R_1+R_2)|\le h^*(R_1)+h^*(R_2)$. Take the sup over $x$.
2. If $h^*(R_0)=\infty$ for some $R_0$ then $h^*=\infty$ on $[R_0,\infty)$ and on $(0,R_0)$ too by subadditivity; nothing to
   prove. Otherwise fix $R_0>0$. For $R\ge R_0$ write $R=nR_0+r$ with $n\ge1$ and $0\le r<R_0$. Then
   $h^*(R)\le h^*((n+1)R_0)\le(n+1)h^*(R_0)$, so $h^*(R)/(2R)\le\frac{(n+1)}{n}\cdot h^*(R_0)/(2R_0)$.
3. Letting $R\to\infty$ ($n\to\infty$): $\limsup_R h^*(R)/(2R)\le h^*(R_0)/(2R_0)$ for every $R_0$. Hence
   $\limsup\le\inf\le\liminf$. ∎

Consequences used later: $D^*(Q)=0$ iff for each $\varepsilon>0$ there is one $R$ with $D_Q(R)\le\varepsilon$; $D^*$ is
invariant under translations and dilations; if $D^*(Q)<1$ then every component of $Q$ has length $\le2R$ for some $R$.

---------------------------------------------------------------------------------------------------------------------------------

## §2. Zak fibres and Benedicks-type necessary conditions (L2)

**Setup.** Let $F$ be an example, $Q=\operatorname{spec}F$, and fix a period $p>0$. Fix a representative of $F$ that vanishes
identically off $S$. For $t\in\mathbb R$ let $M_p(t)=\{m\in\mathbb Z:t+mp\in S\}$ and $N_p(t)=\#M_p(t)$. Then
$\int_0^pN_p(t)dt=|S|<\infty$, so $N_p(t)<\infty$ for a.e. $t$. Also $\sum_m\int_0^p|F(t+mp)|dt=\|F\|_1<\infty$. Define
$$g_\alpha(t)=\sum_{m\in\mathbb Z}F(t+mp)e^{-2\pi i\alpha(t+mp)}\qquad(\alpha\in\mathbb R).$$
For a.e. $t$ (those with $N_p(t)<\infty$) the sum is finite for every $\alpha$; $(t,\alpha)\mapsto g_\alpha(t)$ is measurable
(pointwise limit of partial sums), and $g_\alpha\in L^1(\mathbb R/p\mathbb Z)$ with $\|g_\alpha\|_1\le\|F\|_1$.

**Lemma 2.1 (Fourier coefficients) [proved].** For $k\in\mathbb Z$:
$\frac1p\int_0^pg_\alpha(t)e^{-2\pi ikt/p}dt=\frac1p\widehat F(\alpha+k/p)$. Hence the spectrum of the $p$-periodic function
$g_\alpha$ lies in $K_p(\alpha):=\{k\in\mathbb Z:\alpha+k/p\in Q\}$, and $g_\alpha=0$ a.e. on $[0,p)\setminus\operatorname{proj}_pS$,
where $\operatorname{proj}_pS=(S+p\mathbb Z)\cap[0,p)$ has measure $\le|S|$.

*Proof.* Termwise integration (justified by $\|F\|_1<\infty$) and $e^{-2\pi ikm}=1$:
$\frac1p\sum_m\int_0^pF(t+mp)e^{-2\pi i(\alpha+k/p)(t+mp)}dt=\frac1p\int_{\mathbb R}F(x)e^{-2\pi i(\alpha+k/p)x}dx$.
If $t\notin\operatorname{proj}_pS$ then every term of the sum is $0$. ∎

**Lemma 2.2 (trigonometric polynomials in $\alpha$; "Lemma A0") [proved].** If $B\subset\mathbb R$ has positive measure and
$g_\alpha=0$ a.e. on $[0,p)$ for every $\alpha\in B$, then $F=0$ a.e.

*Proof.*
1. The set $\{(t,\alpha)\in[0,p)\times B:g_\alpha(t)\ne0\}$ is measurable and each $\alpha$-section is null, so by Tonelli it
   is null, and for a.e. $t\in[0,p)$ the set $\{\alpha\in B:g_\alpha(t)\neq0\}$ is null.
2. Fix such a $t$ with $N_p(t)<\infty$. Then
   $P_t(\alpha):=e^{2\pi i\alpha t}g_\alpha(t)=\sum_{m\in M_p(t)}F(t+mp)e^{-2\pi i\alpha mp}$ is a trigonometric polynomial
   vanishing on a positive-measure subset of $B$. By (C1), $F(t+mp)=0$ for all $m\in M_p(t)$, hence for all $m\in\mathbb Z$.
3. So $F(t+mp)=0$ for all $m$ and a.e. $t\in[0,p)$, i.e. $F=0$ a.e. ∎

**Proposition A [proved; method = Benedicks' argument, likely known in this form].** Let $F$ be an example with spectrum $Q$.
- (A1) For every $c>0$ the set $Q+c\mathbb Z$ has full measure in $\mathbb R$.
- (A2) For every $c>0$ with $c|S|<1$ and a.e. $\alpha\in\mathbb R$, both $Q\cap(\alpha+c\mathbb Z_{\ge0})$ and
  $Q\cap(\alpha-c\mathbb Z_{\ge0})$ are infinite.

*Proof.* Put $p=1/c$, so $K_p(\alpha)=\{k:\alpha+kc\in Q\}$.
1. (A1) Let $B=\{\alpha\in[0,c):(\alpha+c\mathbb Z)\cap Q=\emptyset\}$ (Borel, as $Q$ is closed). For $\alpha\in B$ all Fourier
   coefficients of $g_\alpha$ vanish (Lemma 2.1, $\widehat F=0$ off $Q$), so $g_\alpha=0$ a.e. If $|B|>0$, Lemma 2.2 gives
   $F=0$, a contradiction. So $|B|=0$, which is (A1) on $[0,c)$, hence on $\mathbb R$ by periodicity.
2. (A2) Since $p>|S|$, the set $E=[0,p)\setminus\operatorname{proj}_pS$ has measure $\ge p-|S|>0$ and every $g_\alpha$ vanishes
   on $E$. Let $B_+=\{\alpha\in[0,c):K_p(\alpha)\cap\mathbb Z_{\ge0}\text{ is finite}\}$ (Borel). For $\alpha\in B_+$ choose
   $L$ with $K_p(\alpha)\subset(-\infty,L]$. Then $h(t)=e^{2\pi iLt/p}\,\overline{g_\alpha(t)}$ has spectrum in $\mathbb Z_{\ge0}$
   and vanishes on $E$, so $h=0$ by (C2) and $g_\alpha=0$. If $|B_+|>0$, Lemma 2.2 gives $F=0$. Hence $|B_+|=0$. The
   negative side is the same with $e^{-2\pi iLt/p}g_\alpha$. ∎

**Corollary A.3 [proved].** No example has $Q\subset c\mathbb Z+[-b,b]$ with $0<2b<c$ (by (A1)); no example has
$Q\subset[-L,L]\cup(c\mathbb Z+[-b,b])$ with $2b<c$ and $c|S|<1$ (for $\alpha\notin c\mathbb Z+[-b,b]$ the fibre
$K_p(\alpha)$ is finite, contradicting (A2)). In particular a spectrum organised on a lattice skeleton $\Lambda\subset c\mathbb Z$
with smear $<c/2$ is impossible, whatever its density.

*Remark A.4.* (A1) is the qualitative core of Benedicks' theorem (NOTE K1). (A2) adds Privalov's theorem. Neither uses any
density hypothesis. They show that an example must "see" every residue modulo every $c$, which rules out lattice-type
skeletons but not $\mathbb Q$-independent ones (§4–§5).

---------------------------------------------------------------------------------------------------------------------------------

## §3. The Amit–Olevskii set has uniform density zero (L3)

**Cited (Amit–Olevskii, arXiv:1711.04131, Lemma 5 and proof of Theorem 2; checked in the arXiv text).** For every $n\ge1$
there are $N=N(n)$ (any sufficiently large number), sets $S_n,Q_n$ and a function $F_n$ such that:
$S_n\cap[k+0.4,k+0.6]=\emptyset$ for all $k\in\mathbb Z$; $|S_n|\le2^{-n}$; $Q_n\subset[-N,N]$ and $|Q_n\cap I|\le|I|/n$ for
every interval $I$ with $|I|>1/N$; $F_n$ is supported in $S_n$ and $\int_{Q_n^c}|\widehat F_n|^2\le\frac Cn\int|\widehat F_n|^2$.
(In their notation $F=\mu*\varphi$ is supported on $S_n$ and $f=\widehat F$; $Q_n$ is a finite union of closed intervals.)
Their $Q=\bigcup_n(Q_n+2N_n)$ and $S=\bigcup_nS_n$. We take $N_{n+1}>3N_n$ (allowed, since $N(n)$ is any large number; this
is also needed for their "disjoint union" remark), so the blocks $B_n=[N_n,3N_n]\supset Q_n+2N_n$ are pairwise disjoint.

**Proposition D [proved, given the cited Lemma 5].** $Q$ is closed and $D^*(Q)=0$. Consequently there are $S$ with $|S|\le1$
and periodic gaps, and closed $Q$ with $D^*(Q)=0$, such that for every $\varepsilon>0$ some $G\in L^2$ supported in $S$ has
$\|\widehat G\|_{L^2(Q^c)}\le\varepsilon\|G\|_2$; yet no nonzero $G$ supported in $S$ has spectrum in $Q$ (their Theorem 1,
or Prop E below).

*Proof.*
1. $Q$ is a locally finite union of closed intervals, hence closed.
2. Let $I$ be an interval with $|I|>1$ and $I_n=I\cap B_n$. Then $(Q_n+2N_n)\cap I=(Q_n+2N_n)\cap I_n$ and $\sum_n|I_n|\le|I|$.
   - If $|I_n|>1/N_n$: $|(Q_n+2N_n)\cap I_n|\le|I_n|/n$ (Lemma 5 applied to $I_n-2N_n$).
   - If $I_n\ne\emptyset$ and $|I_n|\le1/N_n$: enlarge $I_n$ to an interval of length $2/N_n$; the measure is $\le2/(nN_n)$.
3. Fix $n_0$. Then
   $|Q\cap I|\le\sum_{n\le n_0}|Q_n|+\frac1{n_0}\sum_{n>n_0}|I_n|+\sum_n\frac2{nN_n}\le C(n_0)+\frac{|I|}{n_0}+C_1$,
   where $C(n_0)=\sum_{n\le n_0}|Q_n|<\infty$ and $C_1=\sum_n2/(nN_n)<\infty$ (as $N_n\ge3^{n-1}N_1$).
4. Dividing by $|I|$ and letting $|I|\to\infty$: $D^*(Q)\le1/n_0$. As $n_0$ is arbitrary, $D^*(Q)=0$.
5. Translating $\widehat F_n$ by $2N_n$ means modulating $F_n$ by a unimodular factor, which keeps the support in $S_n\subset S$
   and the norms. So $G_n=e_{2N_n}F_n$ has $\|\widehat G_n\|^2_{L^2(Q^c)}\le\|\widehat G_n\|^2_{L^2((Q_n+2N_n)^c)}\le\frac Cn\|G_n\|^2$.
   (A different Fourier normalisation changes $Q$ by a dilation, which preserves $D^*=0$.) ∎

*Remarks.* (1) From the explicit $Q_n$ (intervals of length $2/(nN)$ centred at $(j+\frac12)/N$) one gets $6|I|/n$ instead of
$|I|/n$; this is immaterial. (2) So the *approximate* form of Q is true, even with periodic gaps, and no inequality of the form
$\|F\|_2\le C(S,Q)\|\widehat F\|_{L^2(Q^c)}$ can hold for all pairs $|S|<\infty$, $D^*(Q)=0$. A negative answer to Q must be a
qualitative (exact-zero) uniqueness theorem, like Lemma 2.2, Theorem B, or Amit–Olevskii Theorem 1.

---------------------------------------------------------------------------------------------------------------------------------
