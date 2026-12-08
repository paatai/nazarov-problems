STATUS (2026-12-08 05:23 UTC, constructor A): §0–§11 written (first full draft; Theorem B with full proof); self-audit and work on Q$_{\rm sep}$ in progress. Main question still [open].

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

## §4. Riesz skeletons; the measure version (L4)

**Riesz skeletons.** Let $W>0$, $A_j\in\mathbb N$ and $k_j>0$ ($j\ge1$). Put $r_J=\sum_{j<J}A_jk_j$ ($r_1=0$),
$C_J=\prod_{j<J}(2A_j+1)$ ($C_1=1$),
$$\Lambda=\Big\{\sum_jm_jk_j:\ m\in\mathbb Z^{(\mathbb N)},\ |m_j|\le A_j\Big\},\qquad
\Lambda^{(2)}=\Big\{\sum_jm_jk_j:\ |m_j|\le2A_j\Big\}\supset\Lambda\cup(\Lambda+\Lambda),$$
($\mathbb Z^{(\mathbb N)}$ = finitely supported sequences) and assume
- (S1) $k_J>4(r_J+W)$ for every $J\ge1$;
- (S2) $C_J/k_J\to0$.

(S1) implies $k_{J+1}>4A_Jk_J\ge4k_J$. Example: $A_j=A$, $k_j=b^j$ with $b\ge10(2A+1)(1+W)$ (then $4r_J<0.2\,b^J$ and
$4W<0.4\,b^J$, and $C_J/k_J=(2A+1)^{J-1}/b^J\to0$).

**Lemma S [proved].** Under (S1): (a) $\Lambda^{(2)}$, hence $\Lambda\cup(\Lambda+\Lambda)$, is $4W$-separated, and the
representation $\sum m_jk_j$ of each element of $\Lambda^{(2)}$ is unique. Under (S1)+(S2): (b) $D^*(\Lambda+[-W,W])=0$;
precisely, for every interval $I$ of length $\ell\ge k_1$, $|(\Lambda+[-W,W])\cap I|\le8W\,(C_J/k_J)\,\ell$ with
$J=\max\{j:k_j\le\ell\}$.

*Proof.*
1. (a) Let $m\ne m'$ with $|m_j|,|m'_j|\le2A_j$, $d=m-m'$, $j_0=\max\{j:d_j\ne0\}$. Since $|d_j|\le4A_j$,
   $|\sum_jd_jk_j|\ge k_{j_0}-\sum_{j<j_0}4A_jk_j=k_{j_0}-4r_{j_0}>4W$ by (S1).
2. (b) Fix $J$. Then $\Lambda=H_J+\Lambda_{<J}$ with $\Lambda_{<J}=\{\sum_{j<J}m_jk_j:|m_j|\le A_j\}\subset[-r_J,r_J]$,
   $\#\Lambda_{<J}\le C_J$, and $H_J=\{\sum_{j\ge J}m_jk_j:|m_j|\le A_j\}$.
3. $H_J$ is $(k_J/2)$-separated: for $h\ne h'$ in $H_J$, with $d$ and $j_0\ge J$ as in step 1 (now $|d_j|\le2A_j$),
   $|h-h'|\ge k_{j_0}-2r_{j_0}>k_{j_0}/2\ge k_J/2$.
4. Let $|I|=\ell\ge k_1$ and $J=\max\{j:k_j\le\ell\}$. Each point of $(\Lambda+[-W,W])\cap I$ lies in
   $h+\Lambda_{<J}+[-W,W]$ for some $h\in H_J\cap(I+[-r_J-W,r_J+W])$. That interval has length
   $\ell+2r_J+2W<\ell+k_J/2\le3\ell/2$, so it contains at most $3\ell/k_J+1\le4\ell/k_J$ points of $H_J$. Each $h$ contributes
   measure $\le2WC_J$. Hence $|(\Lambda+[-W,W])\cap I|\le8WC_J\ell/k_J$.
5. As $\ell\to\infty$, $J\to\infty$ and $C_J/k_J\to0$ by (S2). ∎

**Proposition C (measure version) [proved, citing (C5); folklore level].** Let $0<W<1/2$ and let $k_j\in\mathbb N$ satisfy
(S1)–(S2) with all $A_j=1$ (e.g. $k_j=45^j$). Let $\mu$ be the Riesz product $\prod_j(1+\cos2\pi k_jt)$ on $\mathbb T$,
$\mu_{\rm per}$ its $1$-periodic extension to $\mathbb R$, and $F_0=|\psi|^2$ with $\psi=\check\varphi$,
$\varphi\in C_c^\infty(-W/2,W/2)\setminus\{0\}$. Then $\nu=F_0\,\mu_{\rm per}$ is a nonzero finite positive measure,
concentrated on a Lebesgue-null Borel set, with $\widehat\nu(\xi)=\sum_{n\in\mathbb Z}\widehat\mu(n)\widehat F_0(\xi-n)$ and
$$\operatorname{supp}\widehat\nu\subset\Lambda+[-W,W],\qquad D^*(\operatorname{supp}\widehat\nu)=0,$$
where $\Lambda=\{\sum_j m_jk_j:m_j\in\{-1,0,1\}\}=\{n:\widehat\mu(n)\neq0\}$.

*Proof.*
1. $\widehat F_0=\varphi*\widetilde\varphi$ ($\widetilde\varphi(x)=\overline{\varphi(-x)}$) is supported in $[-W,W]$, and $F_0\ge0$ is
   Schwartz and $\not\equiv0$.
2. Expanding $\prod_{j\le J}(1+\cos2\pi k_jt)$ gives $\sum_m2^{-\#\{j:m_j\ne0\}}e_{m\cdot k}$ over $m\in\{-1,0,1\}^J$. By
   Lemma S(a) the frequencies $m\cdot k$ are distinct, and $m\cdot k=0$ only for $m=0$. Hence the partial products are
   probability densities, their coefficients stabilise, and $\widehat\mu(n)=2^{-\#\{j:m_j\neq0\}}$ if $n=m\cdot k$ and $0$
   otherwise. (S1) gives $k_{j+1}\ge4k_j$, so (C5) applies with $a_j=1$: $\mu\perp$ Lebesgue, i.e. $\mu$ is concentrated on
   a Borel null set $Z\subset[0,1)$, and $\nu$ is concentrated on the null set $Z+\mathbb Z$.
3. Mass: $\nu(\mathbb R)=\int_0^1\Phi\,d\mu$ with $\Phi(t)=\sum_nF_0(t+n)=\sum_k\widehat F_0(k)e_k(t)=\widehat F_0(0)$ (Poisson
   summation; $\widehat F_0(k)=0$ for $k\ne0$ since $W<1$). So $\nu(\mathbb R)=\int F_0\in(0,\infty)$.
4. Transform: $\widehat\nu(\xi)=\int_0^1\Phi_\xi\,d\mu$ with $\Phi_\xi(t)=\sum_nF_0(t+n)e^{-2\pi i\xi(t+n)}=\sum_k\widehat F_0(\xi+k)e_k(t)$
   (Poisson summation; at most one nonzero term since $W<1/2$). So $\widehat\nu(\xi)=\sum_k\widehat F_0(\xi+k)\widehat\mu(-k)
   =\sum_n\widehat\mu(n)\widehat F_0(\xi-n)$, which vanishes off $\Lambda+[-W,W]$.
5. $D^*(\Lambda+[-W,W])=0$ by Lemma S(b). ∎

*Remarks.* (1) With $a_j\to0$, $\sum a_j^2=\infty$ one gets the same with $\widehat\nu(\xi)\to0$ (a Rajchman measure).
(2) The $L^2$ analogues $F_0\prod_j(1+a_j\cos2\pi k_jt)$ with $\sum a_j^2<\infty$ are nonzero a.e. (standard lacunary-series
argument; not needed). So Q$_{\rm meas}$ is easy, and the difficulty of Q is exactly absolute continuity. Theorem B makes this
precise for indicators: the skeleton of Prop C supports a singular measure with uniform-density-zero spectrum, but no indicator.

---------------------------------------------------------------------------------------------------------------------------------

## §5. Theorem B: indicators cannot live on separated skeletons (L5)

**Theorem B [proved; new as far as I know].** Let $W>0$ and let $\Lambda\subset\mathbb R$ be such that $\Lambda\cup(\Lambda+\Lambda)$
is $4W$-separated. If $S\subset\mathbb R$ is measurable, $|S|<\infty$, and $\operatorname{spec}1_S\subset\Lambda+[-W,W]$, then
$|S|=0$.

There are no density, arithmetic or growth hypotheses on $\Lambda$, and no multiplicity bounds. With Lemma S:

**Corollary B.1 [proved].** For every $W>0$ there are closed sets $Q_\Lambda=\Lambda+[-W,W]$ with $D^*(Q_\Lambda)=0$ (Riesz
skeletons under (S1)–(S2), with arbitrary multiplicity bounds $A_j$) that contain the spectrum of a nonzero singular measure
(Prop C, for $W<1/2$) but not the spectrum of any indicator of a set of finite positive measure.

*Proof of Theorem B.*

*Step 0 (setup).* $\Lambda$ is countable (it is separated). Put $F=1_S\in L^1\cap L^\infty$, so $\|F\|_2^2=|S|$ and
$\widehat F\in C_0\cap L^2$. The intervals $\lambda+[-W,W]$, $\lambda\in\Lambda$, are pairwise disjoint, and
$Q_\Lambda=\Lambda+[-W,W]$ is closed (locally finite union).

*Step 1 (pieces).* For $\lambda\in\Lambda$ let $\widehat a_\lambda(\xi)=\widehat F(\xi+\lambda)1_{[-W,W]}(\xi)$ and $a_\lambda\in PW_W$
its inverse transform (continuous, $|a_\lambda(t)|\le(2W)^{1/2}\|a_\lambda\|_2$). Since $\widehat F=0$ off $Q_\Lambda$,
$\widehat F=\sum_\lambda\widehat a_\lambda(\cdot-\lambda)$ a.e. with disjointly supported terms, so
$\sum_\lambda\|a_\lambda\|_2^2=\|F\|_2^2=|S|$.

*Step 2 (convolution identity).* For every $\delta\in\mathbb R$ and $t\in\mathbb R$:
$$b_\delta(t):=\sum_{\lambda\in\Lambda:\ \delta-\lambda\in\Lambda}a_\lambda(t)\,a_{\delta-\lambda}(t)=1_\Lambda(\delta)\,a_\delta(t),$$
the series converging absolutely and uniformly in $t$, and in $L^1(\mathbb R)$.
1. Convergence: $\sum_\lambda\|a_\lambda\|_\infty\|a_{\delta-\lambda}\|_\infty\le2W\sum_\lambda\|a_\lambda\|_2\|a_{\delta-\lambda}\|_2\le2W|S|$
   and $\sum_\lambda\|a_\lambda a_{\delta-\lambda}\|_1\le|S|$ (Cauchy–Schwarz; $\lambda\mapsto\delta-\lambda$ is injective).
   Hence $b_\delta\in L^1\cap C_b$ and $\widehat b_\delta=\sum_\lambda\widehat a_\lambda*\widehat a_{\delta-\lambda}$ (uniformly
   convergent, supported in $[-2W,2W]$).
2. Since $F^2=F\in L^2$: $\widehat F=\widehat{F^2}=\widehat F*\widehat F$ everywhere. Let $\Lambda_N\uparrow\Lambda$ be finite
   and $\widehat F_N=\sum_{\lambda\in\Lambda_N}\widehat a_\lambda(\cdot-\lambda)$. Then $\widehat F_N\to\widehat F$ in $L^2$
   (dominated convergence), so $\widehat F_N*\widehat F_N\to\widehat F*\widehat F=\widehat F$ uniformly. Now
   $\widehat F_N*\widehat F_N=\sum_{\lambda,\lambda'\in\Lambda_N}(\widehat a_\lambda*\widehat a_{\lambda'})(\cdot-\lambda-\lambda')$,
   and the $(\lambda,\lambda')$ term is supported in $J_{\lambda+\lambda'}$, where $J_\delta=\delta+[-2W,2W]$.
3. For distinct $\delta,\delta'\in\Lambda+\Lambda$ the intervals $J_\delta,J_{\delta'}$ are disjoint (centres $>4W$ apart). So on
   $J_\delta$, $\delta\in\Lambda+\Lambda$: $\widehat F_N*\widehat F_N(\xi)=\sum_{\lambda\in\Lambda_N,\,\delta-\lambda\in\Lambda_N}
   (\widehat a_\lambda*\widehat a_{\delta-\lambda})(\xi-\delta)\to\widehat b_\delta(\xi-\delta)$ uniformly (tails of an absolutely
   convergent series, $\|\widehat a_\lambda*\widehat a_{\lambda'}\|_\infty\le\|a_\lambda\|_2\|a_{\lambda'}\|_2$). Hence
   $\widehat F(\xi)=\widehat b_\delta(\xi-\delta)$ on $J_\delta$.
4. For $\lambda\in\Lambda\setminus\{\delta\}$ we have $|\lambda-\delta|>4W$ (both lie in $\Lambda\cup(\Lambda+\Lambda)$), so
   $(\lambda+[-W,W])\cap J_\delta=\emptyset$. Hence on $J_\delta$, $\widehat F=1_\Lambda(\delta)\widehat a_\delta(\cdot-\delta)$.
   With step 3: $\widehat b_\delta=1_\Lambda(\delta)\widehat a_\delta$ on $[-2W,2W]$, and both vanish outside. By uniqueness
   in $L^1$ and continuity, $b_\delta=1_\Lambda(\delta)a_\delta$ everywhere. This is the claim for $\delta\in\Lambda+\Lambda$.
5. For $\delta\in\Lambda\setminus(\Lambda+\Lambda)$: the left side is an empty sum. Each $\widehat F_N*\widehat F_N$ vanishes off
   the closed set $\bigcup_{\delta'\in\Lambda+\Lambda}J_{\delta'}$, hence so does the uniform limit $\widehat F$. Since
   $\delta+[-W,W]$ is disjoint from that set, $\widehat a_\delta=0$ and $a_\delta=0$. For $\delta\notin\Lambda\cup(\Lambda+\Lambda)$
   both sides are $0$.

*Step 3 (lift to the dual group).* Let $G\subset\mathbb R$ be the (countable) group generated by $\Lambda$ and $K=\widehat G$
with Haar probability $m$ (C4). For $t\in\mathbb R$, $(a_\lambda(t))_\lambda\in\ell^2(\Lambda)$ ($\sum_\lambda|a_\lambda(t)|^2\le2W|S|$), so
$\Phi_t=\sum_{\lambda\in\Lambda}a_\lambda(t)\chi_\lambda\in L^2(K)$. By (C4) and Step 2, for every $\gamma\in G$:
$\widehat{\Phi_t^2}(\gamma)=\sum_{\lambda\in\Lambda,\ \gamma-\lambda\in\Lambda}a_\lambda(t)a_{\gamma-\lambda}(t)=1_\Lambda(\gamma)a_\gamma(t)=\widehat{\Phi_t}(\gamma)$.
Hence $\Phi_t^2=\Phi_t$, i.e. $\Phi_t\in\{0,1\}$ $m$-a.e., for every $t$.

*Step 4 (joint function and slices).* Enumerate $\Lambda=\{\lambda_1,\lambda_2,\dots\}$ and let
$\Psi_N(t,\theta)=\sum_{n\le N}a_{\lambda_n}(t)\chi_{\lambda_n}(\theta)$ (continuous on $\mathbb R\times K$). By Tonelli and
orthonormality, $\|\Psi_N-\Psi_M\|^2_{L^2(dt\,dm)}=\sum_{M<n\le N}\|a_{\lambda_n}\|_2^2$, so $\Psi_N\to\Psi$ in $L^2(\mathbb R\times K)$
and $\|\Psi\|^2=|S|$.
1. For a.e. $t$, $\Psi(t,\cdot)=\Phi_t$ in $L^2(K)$: $\int\|\Psi_N(t,\cdot)-\Phi_t\|^2dt=\sum_{n>N}\|a_{\lambda_n}\|^2\to0$ and
   $\int\|\Psi_N(t,\cdot)-\Psi(t,\cdot)\|^2dt\to0$. With Step 3 and Tonelli: $\Psi\in\{0,1\}$ a.e. on $\mathbb R\times K$.
2. For a.e. $\theta$, $\Psi(\cdot,\theta)\in PW_W$: along a subsequence, $\Psi_{N_i}(\cdot,\theta)\to\Psi(\cdot,\theta)$ in
   $L^2(\mathbb R)$ for a.e. $\theta$; each $\Psi_N(\cdot,\theta)=\sum_{n\le N}\chi_{\lambda_n}(\theta)a_{\lambda_n}\in PW_W$, a closed
   subspace.
3. Fix $\theta$ as in 2 with $\Psi(t,\theta)\in\{0,1\}$ for a.e. $t$ (a.e. $\theta$ qualifies, by 1 and Tonelli). The continuous
   representative $\psi$ of $\Psi(\cdot,\theta)\in PW_W$ takes values in $\{0,1\}$ off a null set; that set is open, hence
   empty. So $\psi:\mathbb R\to\{0,1\}$ is continuous, hence constant, and $\psi\in L^2$ forces $\psi\equiv0$.
4. Therefore $\Psi=0$ a.e. and $|S|=\|\Psi\|^2_{L^2(\mathbb R\times K)}=0$. ∎

**Corollary B.2 (bounded perturbations) [proved].** If $\operatorname{spec}1_S\subset\Lambda'+[-W',W']$ with
$\Lambda'\subset\Lambda+[-W'',W'']$, and $\Lambda\cup(\Lambda+\Lambda)$ is $4(W'+W'')$-separated, then $|S|=0$. (Apply Theorem
B with $W=W'+W''$.)

**Remark B.3 (what the proof uses; scope).**
- $F^2=F$ is used only in Step 2. Separation of $\Lambda\cup(\Lambda+\Lambda)$ decouples the convolution identity frequency by
  frequency. The band-limited, square-integrable slices $t\mapsto\Psi(t,\theta)$ give the contradiction, so this is a
  genuinely "line" phenomenon: on $\mathbb T$ the slices are constants and nothing follows.
- Prop A does not cover Theorem B: for $\mathbb Q$-independent generators $k_j$ the projections of $\Lambda+[-W,W]$ modulo
  every $c$ should have full measure ($\Lambda$ is infinite and generically equidistributed modulo $c$) [heuristic].
  Theorem B also covers lattice skeletons $\Lambda\subset c\mathbb Z$ with $c>4W$, but only for indicators; Corollary A.3
  covers those for all $F$ when $c>2W$.
- Every closed $Q$ lies in $\Lambda+[-W,W]$ for a maximal $W$-separated $\Lambda\subset Q$, so the content of Theorem B is the
  additive condition. Contrapositive: if $1_S$ is an example, then for every $W>0$ and every $\Lambda$ with
  $\operatorname{spec}1_S\subset\Lambda+[-W,W]$, the set $\Lambda\cup(\Lambda+\Lambda)$ has two distinct points within $4W$.
  So near-coincidences $\lambda_1+\lambda_2\approx\lambda_3$ or $\lambda_1+\lambda_2\approx\lambda_3+\lambda_4$ are
  unavoidable at every scale $W$. The proof is global. A version that needs separation only outside a bounded set is not
  available: the defect $\Phi_t^2-\Phi_t$ is then a trigonometric polynomial on $K$ with finitely many frequencies, and the
  slice argument does not close.

**Remark B.4 (why general $F$ is not covered).** For general $F$ (spectrum in a separated skeleton) the lift $\Psi$ still exists,
with slices in $PW_W$ and $\int\|\Psi(t,\cdot)\|^2_{L^2(K)}dt=\|F\|^2$, and $F(t)=\sum_\lambda a_\lambda(t)\theta_t(\lambda)$ with
$\theta_t=(\lambda\mapsto e_\lambda(t))\in K$. But $F=0$ on $S^c$ is a condition on the curve $t\mapsto(t,\theta_t)$, which is
$dt\,dm$-null, and it does not transfer to $\Psi$. This is the open sub-question **Q$_{\rm sep}$** (§9).

**Corollary B.6 (finitely-valued functions) [proved].** Let $F\in L^2$ vanish off a set of finite measure and take a.e. values in
a finite set $V\ni0$, $|V|=d\ge2$. Let $\operatorname{spec}F\subset\Lambda+[-W,W]$, where the set
$\bigcup_{i=1}^{2d-2}i\Lambda$ ($i\Lambda$ = $i$-fold sumset) is $4(d-1)W$-separated. Then $F=0$.

*Proof.* For $v\in V\setminus\{0\}$ let $L_v$ be the Lagrange polynomial with $L_v(v)=1$ and $L_v(w)=0$ for $w\in V\setminus\{v\}$.
Since $0\in V$, $L_v$ has no constant term, so $1_{\{F=v\}}=L_v(F)=\sum_{i=1}^{d-1}c_iF^i$. Each $F^i$ is in $L^2$ (bounded,
finite-measure support) with spectrum in $i\Lambda+[-iW,iW]$. Hence $\operatorname{spec}1_{\{F=v\}}\subset\Lambda'+[-W',W']$ with
$\Lambda'=\bigcup_{i\le d-1}i\Lambda$ and $W'=(d-1)W$. Since $\Lambda'\cup(\Lambda'+\Lambda')\subset\bigcup_{i\le2d-2}i\Lambda$ is
$4W'$-separated, Theorem B gives $|\{F=v\}|=0$ for every $v\ne0$. ∎

**Corollary B.7 ($|F|$ finitely valued, e.g. unimodular on $S$) [proved].** Let $F\in L^2$ vanish off a set of finite measure
with $|F|^2$ taking finitely many values, $r+1$ of them including $0$ ($r\ge1$), and $\operatorname{spec}F\subset\Lambda+[-W,W]$.
If $\bigcup_{i=1}^{2r}i(\Lambda-\Lambda)$ is $8rW$-separated, then $F=0$.

*Proof.* $|F|^2=F\overline F$ has spectrum in $\overline{Q-Q}\subset(\Lambda-\Lambda)+[-2W,2W]$. Apply Corollary B.6 to $|F|^2$
($d=r+1$, skeleton $\Lambda-\Lambda$, smear $2W$). ∎

For Riesz skeletons, $\bigcup_{i\le n}i\Lambda$ and $\bigcup_{i\le n}i(\Lambda-\Lambda)$ lie in
$\Lambda^{(2n)}=\{\sum m_jk_j:|m_j|\le2nA_j\}$, whose distinct points differ by more than $k_{j_0}-4nr_{j_0}$
($j_0$ the top index of the difference). So the hypotheses hold when $k_J>4n\,r_J+\rho$ for all $J$, with $\rho$ the required
separation. This is compatible with (S2), so Corollaries B.6–B.7 also come with $D^*=0$ skeletons.

**Remark B.8 (dimension).** Theorem B and Corollaries B.6–B.7 hold verbatim in $\mathbb R^d$ (pieces band-limited to a cube of
side $2W$, separation in any norm, same proof; a continuous $\{0,1\}$-valued $L^2$ function on $\mathbb R^d$ is $0$).

**Remark B.5 (the support-level condition is weaker) [proved].** For any indicator example, $\widehat F=\widehat F*\widehat F$
gives $\{\widehat F\ne0\}\subset Q+Q$, so $Q\subset\overline{Q+Q}$ (and $Q\subset\overline{nQ}$ for all $n$). Riesz skeletons
with $0\in\Lambda$ satisfy this (as $\Lambda\subset\Lambda+\Lambda$). So Theorem B uses the *values* of $\widehat F$ (the
convolution identity of Step 2), not only supports.

---------------------------------------------------------------------------------------------------------------------------------

## §6. Periodic gaps: a Turán–Nazarov proof of Amit–Olevskii Theorem 1 with lower density (L6)

**Proposition E [proved; probably new but minor].** Let $F$ be an example. Suppose $S$ has a periodic gap: there are $p>0$ and
an interval $J$ with $(J+p\mathbb Z)\cap S=\emptyset$; put $\sigma=|J|/p$. If
$$d_*(Q)<\varepsilon_E(\sigma):=\frac{\pi^2\sigma^2}{18\log(3A/\sigma)}\qquad(A\ge1\text{ the constant of (C3)}),$$
then $F=0$. In particular Amit–Olevskii Theorem 1 (density zero, i.e. $\lim_R|Q\cap(-R,R)|/2R=0$) follows, without
Beurling–Malliavin or Olevskii–Ulanovskii, and only the *lower* centred density is needed.

*Proof.*
1. If $\sigma\ge1$ then $S$ is null. Let $\sigma<1$. Replacing $F$ by $F(p\,\cdot+x_0)$ (support $(S-x_0)/p$, spectrum $pQ$,
   $d_*$ unchanged; translation only multiplies $\widehat F$ by a unimodular factor) we may assume $p=1$ and $J=[0,\sigma]$.
2. By Lemma 2.1 (period $1$), each $g_\alpha$ vanishes on $J+\mathbb Z$ and has spectrum in $K(\alpha)=\{k:\alpha+k\in Q\}$.
3. Kernel: $\Phi_N(x)=c_N\cos^{2N}(\pi x)$ with $c_N=4^N/\binom{2N}N\le2\sqrt N$. It is $1$-periodic, $\Phi_N\ge0$,
   $\int_0^1\Phi_N=1$, its spectrum lies in $[-N,N]$, and $\Phi_N$ is an approximate identity. For $\|x\|\ge d$ ($\|\cdot\|$ =
   distance to $\mathbb Z$, $d\le1/2$): $\cos^{2N}(\pi x)\le\cos^{2N}(\pi d)\le e^{-\pi^2d^2N}$, using $\log\cos y\le-y^2/2$ on
   $[0,\pi/2)$.
4. Fix $\alpha$ with $g_\alpha\ne0$ and let $p_N=g_\alpha*\Phi_N$. It is a trigonometric polynomial with frequencies in
   $K(\alpha)\cap[-N,N]$; let $n_N\le\#(K(\alpha)\cap[-N,N])$ be the number of its terms.
5. Upper bound on $J'=[\sigma/3,2\sigma/3]$: for $x\in J'$ and $y\notin J+\mathbb Z$ we have $\|x-y\|\ge\sigma/3$, so
   $|p_N(x)|=|\int_{\mathbb T\setminus J}g_\alpha(y)\Phi_N(x-y)dy|\le2\sqrt N\,e^{-\pi^2\sigma^2N/9}\|g_\alpha\|_1$.
6. Turán–Nazarov (C3) with $I=[0,1]$, $E=J'$: $\sup|p_N|\le(3A/\sigma)^{n_N-1}\sup_{J'}|p_N|$.
7. Lower bound: $\|p_N-g_\alpha\|_1\to0$, so $\sup|p_N|\ge\|p_N\|_1\ge\|g_\alpha\|_1/2$ for $N\ge N_0(\alpha)$ (in particular
   $n_N\ge1$). Combining 5–7: $n_N\log(3A/\sigma)\ge\pi^2\sigma^2N/9-\log(4\sqrt N)$, hence
   $\liminf_N\#(K(\alpha)\cap[-N,N])/N\ge2\varepsilon_E(\sigma)$.
8. Averaging: $\int_0^1\#(K(\alpha)\cap[-N,N])\,d\alpha=\sum_{|k|\le N}|Q\cap[k,k+1)|=|Q\cap[-N,N+1)|$. With
   $a(R)=|Q\cap(-R,R)|/2R$ we have $a(N+1)\le a(R)+1/(N+1)$ for $R\in[N,N+1]$, so
   $\liminf_N|Q\cap[-N,N+1)|/N\le2\liminf_Na(N+1)\le2d_*(Q)$.
9. Let $B=\{\alpha\in[0,1):g_\alpha\ne0\}$ (measurable by Tonelli). By Fatou and steps 7–8, $2\varepsilon_E(\sigma)|B|\le2d_*(Q)$.
   If $d_*(Q)<\varepsilon_E(\sigma)$ then $|B|<1$, so $g_\alpha=0$ on a set of positive measure, and $F=0$ by Lemma 2.2. ∎

*Remarks.* (1) Replacing step 6 by Beurling–Malliavin on dyadic blocks (as Amit–Olevskii do) should give a threshold linear in
$\sigma$; not written. (2) The proof breaks down exactly when $[0,p)\setminus\operatorname{proj}_pS$ has no interior: step 5
needs a whole interval on which $g_\alpha$ vanishes. This is the case for every example of Q (by Amit–Olevskii Theorem 1 or
Prop E), so the remaining difficulty is a circle uniqueness problem on sets without interior; §7.1 shows the per-fibre version of
that problem is false.

---------------------------------------------------------------------------------------------------------------------------------

## §7. Obstructions

### 7.1 Single Zak fibres: averaged sparsity does not give uniqueness

In the Zak reduction (period $1$, $|S|<1$ after dilation), each $g_\alpha$ vanishes on $E=[0,1)\setminus\operatorname{proj}_1S$,
$|E|\ge1-|S|$, with spectrum in $K(\alpha)$. Uniform density zero of $Q$ gives, for every block $I=\{k_0,\dots,k_0+R-1\}$,
$\int_0^1\#(K(\alpha)\cap I)\,d\alpha=|Q\cap[k_0,k_0+R)|\le R\,D_Q(R/2)$, uniformly in $k_0$. So most blocks are sparse for most
$\alpha$, but a single $K(\alpha)$ can contain arbitrarily long intervals (thin lattice-aligned pieces of $Q$ that sweep all
$\alpha$ have $D^*=0$). The strongest per-fibre information of this kind is "the blocks meeting $K(\alpha)$ have density zero at
every scale". It is not enough:

**Proposition F [proved].** There is $A\subset\mathbb T=\mathbb R/\mathbb Z$ with $|A|=1/4$ whose spectrum $K\subset\mathbb Z$
satisfies, for every $R\in\mathbb N$: $\#\{j:|j|\le X,\ K\cap[jR,(j+1)R)\ne\emptyset\}=o(X)$ as $X\to\infty$.

*Proof (the Nazarov–Olevskii construction on $\mathbb T$ with integer frequencies).*
1. $F_0(x)=(1+\cos2\pi x)/4\in[0,\tfrac12]$, $q_0=1$. Recursively $k_n=4nq_{n-1}+1$, $q_n=k_n+2q_{n-1}$,
   $G_n=F_{n-1}(1-F_{n-1})\cos2\pi k_nx$, $F_n=F_{n-1}+G_n$.
2. Induction: $0\le F_n\le1$ (as $x+x(1-x)c\in[0,1]$ for $x\in[0,1]$, $|c|\le1$) and $\operatorname{spec}F_n\subset[-q_n,q_n]$.
3. Since $k_n>4q_{n-1}$: $\int G_n=0$ (spectrum of $F_{n-1}(1-F_{n-1})$ in $[-2q_{n-1},2q_{n-1}]$), $\int F_{n-1}G_n=0$ (degree
   $3$, $[-3q_{n-1},3q_{n-1}]$), $\int G_n^2=\frac12\int F_{n-1}^2(1-F_{n-1})^2$ (degree $4$, $2k_n>4q_{n-1}$). The pieces
   $\operatorname{spec}G_n\subset\pm k_n+[-2q_{n-1},2q_{n-1}]$ are disjoint from $[-q_{n-1},q_{n-1}]\supset\operatorname{spec}F_{n-1}$,
   so $F_0,G_1,G_2,\dots$ are orthogonal.
4. $I_n=\int F_n(1-F_n)=I_{n-1}-\int G_n^2\ge0$, so $\sum_n\int F_{n-1}^2(1-F_{n-1})^2\le2I_0$. Hence $F_n\to F$ in $L^2$,
   $\int F^2(1-F)^2=0$ (Fatou along an a.e. subsequence), $F\in\{0,1\}$ a.e., and $\int F=\int F_0=1/4$. So $F=1_A$, $|A|=1/4$.
5. $K\subset[-1,1]\cup\bigcup_n\pm(k_n+[-2q_{n-1},2q_{n-1}])$. Blocks of length $R$ meeting $K$ inside $[-XR,(X+1)R)$ number
   at most $2+\sum_{n\le n(X)}2(4q_{n-1}/R+2)$, where $n(X)=\max\{n:k_n-2q_{n-1}<(X+1)R\}$, so $X+1>k_{n(X)}/(2R)$ and
   $n(X)=O(\log X)$. As $q_n\ge4q_{n-1}$, $\sum_{n\le N}q_{n-1}\le\frac43q_{N-1}$. Hence the count over $2X+1$ is
   $\le O(\log X/X)+\frac{64}3\,q_{n(X)-1}/k_{n(X)}=O(\log X/X)+O(1/n(X))\to0$. ∎

So a negative answer cannot come from a circle uniqueness theorem applied to one fibre at a time with block statistics. It must
use the coherence of the family $(g_\alpha)$ (as Lemma 2.2 does) or finer properties of $Q$.

### 7.2 Doubling (NO-type iterations) [heuristic, with a trivial rigorous core]

**Lemma 7.2 [proved].** If $x_0,x_1\in X$ and $x_i+[-W,W]\subset X$, then the $m$-fold sumset $mX$ contains
$\{(m-i)x_0+ix_1:0\le i\le m\}+[-mW,mW]$, which contains an interval of length $\ge2mW$. In particular any set that contains
$mX$ for infinitely many $m$ has $D^*=1$.

For $F_n=F_{n-1}+F_{n-1}(1-F_{n-1})c_n$ (any multipliers $c_n$), the natural bound for $\operatorname{spec}F_n$ contains
$2^{n-j}$-fold sumsets of $\operatorname{spec}F_j\supset[-W,W]$, so by Lemma 7.2 it contains intervals of length
$\ge2^{n-j+1}W$. This bounds the true spectrum only from above, so it is an obstruction to the *bookkeeping*, not a theorem.
Every polynomial $P$ with $P(0)=P(1)=0$ has degree $\ge2$, so the smear at least doubles at every step in any scheme of this kind.

### 7.3 Feedback and products [heuristic, with a rigorous norm identity]

- *Feedback principle.* In the martingale reading of NO (NOTE K3) the step $x_{n-1}(1-x_{n-1})\cos k_nt$ must see the exact
  current value $x_{n-1}=F_{n-1}(t)$ for the walk to be absorbed at $\{0,1\}$. Replacing $F_{n-1}(1-F_{n-1})$ by a band-limited
  approximation (fixed smear) amounts to conditioning on slow variables only; the increments then no longer vanish at $0$
  and $1$, and the walk is not absorbed. So exactness seems to need multiplication by functions of the full current state,
  i.e. sumsets of the full previous spectrum (§7.2). Theorem B is a rigorous instance for indicators.
- *Products.* **Norm identity [proved].** Let $k_j$ satisfy (S1) with $A_j=1$ and with $W$ replaced by
  $W'=W_0+\sum_jW_j<\infty$. Let $F_0\in PW_{W_0}$ and $a_j\in PW_{W_j}$ be real, with $\|a_j\|_\infty\le1$, and
  $F_J=F_0\prod_{j\le J}(1+a_j\cos2\pi k_jt)$. Then
  $\|F_J\|_2^2=\int F_0(t)^2\prod_{j\le J}(1+a_j(t)^2/2)\,dt$.
  *Proof:* expand $\prod(1+a_j\cos\theta_j)^2=\prod(1+\frac{a_j^2}2+2a_j\cos\theta_j+\frac{a_j^2}2\cos2\theta_j)$. Every
  non-constant term is $e_{\pm m\cdot k}$ with $m\in\{-2,\dots,2\}^J\setminus\{0\}$ times a function with spectrum in
  $[-2W',2W']$, and $|m\cdot k|\ge k_{j_0}-2r_{j_0}>4W'$ ($j_0$ the top index), so it integrates to $0$. ∎
  Hence $\sup_J\|F_J\|<\infty$ forces $\sum_ja_j(t)^2<\infty$ for a.e. $t$ (as $F_0\ne0$ a.e.). Where $\sum a_j^2<\infty$
  the product should converge to a nonzero limit [heuristic: needs a.e. convergence of lacunary products with variable
  coefficients]. So multiplicative constructions over separated skeletons should not vanish on sets of positive measure, the
  $L^2$ face of the Kakutani dichotomy behind Prop C.

### 7.4 The lifted picture: exact zeros are impossible in the lift, small values are not

**Lemma 7.4 (tail lemma) [proved].** Let $\Psi\in L^2(\mathbb T^{\mathbb N})$ (product Haar measure) have Fourier support in
$\{m\in\mathbb Z^{(\mathbb N)}:|m_j|\le A_j\ \forall j\}$ (bounded degree in each coordinate). If $\Psi=0$ on a set of positive
measure, then $\Psi=0$ a.e.

*Proof.*
1. Fix $J$ and write $\theta=(\theta_{\le J},\theta_{>J})$. For a.e. $\theta_{>J}$, the section
   $\theta_{\le J}\mapsto\Psi(\theta_{\le J},\theta_{>J})$ is a trigonometric polynomial in $J$ variables (its coefficients
   are the $L^2(\mathbb T^{>J})$-functions $\sum_{m_{>J}}\widehat\Psi(m)e^{2\pi im_{>J}\cdot\theta_{>J}}$, evaluated at a
   point, a.e. finite).
2. A trigonometric polynomial in finitely many variables that vanishes on a set of positive measure is $0$ (it is real-analytic).
3. Let $Z=\{\Psi=0\}$. By 1–2 and Fubini, for a.e. $\theta_{>J}$ the section of $Z$ is either null or everything. So $Z$
   coincides up to a null set with $\mathbb T^J\times B_J$ for some $B_J$. This holds for every $J$, so $Z$ is a tail event mod
   null sets, and $m(Z)\in\{0,1\}$ by Kolmogorov's 0–1 law. ∎

For Riesz skeletons with $\mathbb Q$-independent $k_j$ we have $K=\mathbb T^{\mathbb N}$, and every slice $\Psi(t,\cdot)$ of the
lift of any $F$ (spectrum in $\Lambda+[-W,W]$) satisfies Lemma 7.4. So in the lift nothing vanishes on positive measure. (For
indicators this reproves Theorem B for such skeletons without Step 4: $\Phi_t\in\{0,1\}$ a.e. is then a.e. constant, so
$\Phi_t=a_0(t)\in\{0,1\}$ for every $t$, and $a_0\in PW_W$ forces $a_0=0$.) But
$F(t)=\Psi(t,\theta_t)$ is evaluated along the curve $\theta_t=(k_jt)_j$, which is equidistributed in the fast coordinates.
Equidistribution only compares $|\{t\in I:|F(t)|<\varepsilon\}|$ with $m\{|\Psi(t_0,\cdot)|<\varepsilon\}$. By §8.2 the latter
can be close to $1$ for bounded-degree functions. So the passage "no exact zeros in the lift $\Rightarrow$ no exact zeros on
the curve" is exactly the missing step in Q$_{\rm sep}$ [open].

---------------------------------------------------------------------------------------------------------------------------------

## §8. Failed routes (recorded so they are not retried)

- **8.1 Level-by-level quantitative uncertainty [failed].** For spectra in a skeleton, split $F=F_{\le J}+F_{>J}$ by levels.
  $F_{\le J}$ has spectrum in $[-r_{J+1}-W,r_{J+1}+W]$ and $\|F_{\le J}\|_{L^2(S^c)}\le\tau_J:=\|F_{>J}\|_2$. Nazarov's
  inequality (NOTE K1) gives only $\|F_{\le J}\|^2\le Ce^{C|S|(r_{J+1}+W)}\tau_J^2$, i.e. the known lower bound
  $\|\widehat F\|^2_{L^2(|\xi|>\rho)}\ge C^{-1}e^{-2C|S|\rho}\|F\|^2$. That is a rate condition on the tails, not a contradiction.
  The variant "freeze slow variables on windows, Turán in the fast phases, Kovrijkine in $t$" loses the same factor
  $e^{C|S|r_J}$ against $\tau_J$.
- **8.2 Uniform Logvinenko–Sereda for skeleton classes [failed].** A bound $\|F\|_2\le C(W,M)\|F\|_{L^2(E^c)}$ for all $F$ with
  spectrum in a fixed separated skeleton and all $|E|\le M$ would settle Q$_{\rm sep}$ negatively, but it is false because
  Riesz products concentrate. *Torus model [proved]:* with $\rho(\theta)=\frac23(1+\cos2\pi\theta)^2$ (a probability density on
  $\mathbb T$) and $\kappa=\int\rho\log\rho>0$, the function $\prod_{j\le J}(1+\cos2\pi\theta_j)$ on $\mathbb T^J$ carries a
  fraction $1-o(1)$ of its $L^2$ mass on a set of Haar measure $\le e^{-\kappa J/2}$. (The log-density $\sum_j\log\rho(\theta_j)$
  is an i.i.d. sum with mean $\kappa$ under $\prod\rho(\theta_j)d\theta_j$; apply the weak law of large numbers, and
  $\operatorname{Haar}(\{\sum\log\rho\ge\kappa J/2\})\le e^{-\kappa J/2}$.) Numerically $\kappa\approx0.5416$ (code_A).
  *Transfer to the line [heuristic]:* $F_J(t)=\varphi(t/L)\prod_{j\le J}(1+\cos2\pi k_jt)$ with $L=Me^{\kappa J/2}$ and
  equidistribution of $(k_1t,\dots,k_Jt)$ on windows gives mass fraction $\to1$ on sets of measure $\approx M$. This is the
  skeleton analogue of Prop D.
- **8.3 Bohr lift for general $F$ [failed].** See Remark B.4: the support condition lives on a null curve of $\mathbb R\times K$.
  Also tried: products $F\overline{F(\cdot+s)}$ and $|F|^2$ (their spectra lie in the separated set $\Lambda^{(2)}+[-2W,2W]$),
  but nonnegativity and support conditions for these lift to nothing usable.
- **8.4 One fibre at a time [failed].** Prop F.
- **8.5 Positive direction: multi-frequency NO multipliers, smoothed feedback, products [failed].** §7.2–§7.3; and Riesz-type
  indicators are excluded by Theorem B.

---------------------------------------------------------------------------------------------------------------------------------

## §9. Smallest missing lemmas and open sub-questions

- **M1 = Q$_{\rm sep}$ [open].** Let $\Lambda=\{\sum_jm_jk_j:m_j\in\{-1,0,1\}\}$ with $k_j$ linearly independent over
  $\mathbb Q$ and (S1)–(S2) for some $W>0$. Is there $F\in L^2\setminus\{0\}$, vanishing off a set of finite measure, with
  $\operatorname{spec}F\subset\Lambda+[-W,W]$?
  - "Yes" answers Q positively (Lemma S gives $D^*=0$).
  - "No" for all $4W$-separated $\Lambda\cup(\Lambda+\Lambda)$ would extend Theorem B to all $F$ and exclude every Riesz-type
    construction.
  - Evidence for "no": Theorem B; the norm identity and the Kakutani picture (§7.3); the feedback principle.
  - Why it is hard: no quantitative route (§8.2), and the lift loses the support condition (Remark B.4).
  - Integer $k_j$ (lattice skeletons) are already excluded by Corollary A.3. The $\mathbb Q$-independent case is the first
    genuinely open one.
- **M2 (negative direction, general $Q$) [open].** A uniqueness theorem for the coherent Zak family $(g_\alpha)$: for a.e. $t$,
  $\alpha\mapsto g_\alpha(t)$ is a short trigonometric polynomial (Lemma 2.2); each $g_\alpha$ vanishes on the fixed set
  $E=[0,1)\setminus\operatorname{proj}_1S$, which has positive measure and, by Prop E, no periodic structure that Turán could
  use. Prop F rules out per-fibre statements. No one-variable reduction is known. I could not isolate a smaller lemma that
  is both plausible and sufficient.
- **M3 (positive direction for indicators) [open].** An exact $\{0,1\}$ mechanism whose spectral cost does not compound. By
  Theorem B and Corollary A.3 its skeleton must be non-lattice and must have near-coincidences
  $\lambda_1+\lambda_2\approx\lambda_3$ at every scale. The weakest open case is **Q$_{<1}$ for indicators**: is there $S$ with
  $0<|S|<\infty$ and $D^*(\operatorname{spec}1_S)<1$? All known examples have $D^*=1$.

---------------------------------------------------------------------------------------------------------------------------------

## §10. Numerics (evidence only; code in `code_A/`)

See `code_A/checks.py` and its output `code_A/checks_out.txt`: (i) a brute-force check of the bound of Lemma S(b) for a finite
Riesz skeleton; (ii) the value of $\kappa$ in §8.2. These are sanity checks only and support no claim beyond them.

---------------------------------------------------------------------------------------------------------------------------------

## §11. Claim list

| id | claim | tag |
|----|-------|-----|
| 1.1 | Fekete: $D^*=\lim=\inf$ | [proved] |
| 2.2 | Lemma A0 (trigonometric polynomials in $\alpha$) | [proved] |
| A | (A1) full projections mod every $c$; (A2) two-sided infinite fibres for $c|S|<1$; Cor A.3 | [proved] (method known) |
| D | Amit–Olevskii's $Q$ has $D^*=0$; approximate Q holds | [proved, given their Lemma 5] |
| S | Riesz skeleton separation and $D^*(\Lambda+[-W,W])=0$ | [proved] |
| C | measure version Q$_{\rm meas}$ | [proved, citing (C5)] |
| B | Theorem B and Cor B.1, B.2; Remark B.5 | [proved] (new as far as I know) |
| E | Prop E (lower density $<\varepsilon_E(\sigma)$ + periodic gap $\Rightarrow F=0$) | [proved] |
| F | Prop F (block-sparse spectrum, indicator on $\mathbb T$) | [proved] |
| 7.2 | doubling of NO-type bookkeeping | [proved] (Lemma 7.2) / [heuristic] (application) |
| 7.3 | norm identity for products | [proved]; nonvanishing of limits [heuristic] |
| 8.2 | torus-model concentration | [proved]; line transfer [heuristic]; $\kappa\approx0.5416$ [numerical] |
| 8.1, 8.3–8.5 | routes | [failed] |
| M1 | Q$_{\rm sep}$ | [open] |
| M2, M3 | negative-direction lemma; Q$_{<1}$ for indicators | [open] |
| Q | main question | [open] |
