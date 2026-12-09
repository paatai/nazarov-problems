STATUS (2026-12-09, constructor B, second pass, v2 = final): Problem 2 (`prob:dioph`) of the paper is answered POSITIVELY,
with full proofs (§1–§4). Implications for Problems 1–3 and for constructor A's M1–M3 are in §5, with two new restrictions on
Problem 1 (Propositions 6 and 7). Numerics are in §6, failed attempts in §7, the openness re-check in §8 (the main question
remains OPEN), suggested paper edits in §9, and the ledger in §10.

# density-zero-spectrum — Constructor B (second pass): the Diophantine problem `prob:dioph`

Target: N161 / P113-Q1 (`NOTE.md`). Paper: `paper/density-zero-spectrum/main.tex` (FINAL, revision 1, 15 pp.). Numbering below
follows the paper: Lemma 3.5 = `lem:nested`, Corollary 3.4 = `cor:A3`, Proposition 3.3 = `prop:A`, Corollary 3.6 = `cor:fast`,
Remark 3.7 = `rem:fast`, Lemma 4.1 = `lem:S`, Theorem 1 = `thm:B`, Theorem 2 = `thm:H`, Problem 1 = `prob:M1`,
Problem 2 = `prob:dioph`, Problem 3 = `prob:M3`.

**Problem 2 (paper).** Is there a Riesz skeleton $\Lambda$ satisfying (S1) and (S2) such that $\Lambda+[-W,W]+c\mathbb Z$ has full
measure for every $c>0$?

Here $\Lambda=\{\sum_jm_jk_j:\ |m_j|\le A_j,\ m\text{ finitely supported}\}$, $r_J=\sum_{j<J}A_jk_j$, $C_J=\prod_{j<J}(2A_j+1)$,
(S1) $k_J>4(r_J+W)$ for all $J\ge1$, (S2) $C_J/k_J\to0$.

## Summary (v2)

- **Answer: YES** [proved]. Explicitly: $W>0$ arbitrary, $A_j=1$, $k_j=W(11/2)^j$. More generally $A_j=A$ and $k_j=W\theta^j$ with
  $\theta=p/q>4A+1$ rational in lowest terms, $q\ge2$ (Theorem 1). For these skeletons something much stronger than full measure
  holds: for every $c>0$, every $\varepsilon>0$ and every $N$, $\Lambda_{\ge N}+(-\varepsilon,\varepsilon)+c\mathbb Z=\mathbb R$, and the
  $(2A+1)^J$ points of the level-$\le J$ skeleton are equidistributed modulo $c$ as $J\to\infty$.
- **Criterion** [proved] (Theorem 2): for an arbitrary Riesz skeleton (no growth hypothesis), if no real $\beta\ne0$ has
  $\sum_j\|\beta k_j\|<\infty$, then $\alpha\Lambda_{\ge N}$ is dense modulo $1$ for every $\alpha\ne0$ and every $N$. The proof: the
  closure of the tail subset-sums is a closed subgroup of $\mathbb T$; a finite subgroup $\frac1q\mathbb Z/\mathbb Z$ forces
  $\|q\alpha k_j\|\to0$ with a summable rate.
- **Generic answer** [proved] (Theorem 3): with independent ratios $k_{j+1}/k_j$ uniform on $[a,a+1]$, $a>4A+1$, almost surely the
  skeleton satisfies (S1), (S2), has $\mathbb Q$-linearly independent $k_j$, and has the property of Theorem 1. This is exactly the
  expectation stated after Problem 2 in the paper ("bounded ratios, generic $k_j$").
- **Sharpness** [proved]: the arithmetic matters. For $\theta=(5+\sqrt{29})/2$ (a Pisot number, $\approx5.19$), $k_j=W\theta^j$, $A_j=1$
  satisfies (S1), (S2), but $\Lambda+[-W,W]+W\theta\mathbb Z$ misses a set of positive measure (Proposition 4). And the growth
  matters: every Riesz skeleton with (S1) and $\sum_jA_jk_j/k_{j+1}<\infty$ has a periodization gap, so it carries no example at
  all (Proposition 5; this strictly contains Corollary 3.6(b) of the paper).
- **Implications** (§5).
  - The class of Problem 1 is non-empty. The paper's scope statement ("no such Riesz skeleton is known") can be replaced:
    Theorem 1 of the paper does give information beyond all known exclusions, on explicit skeletons such as
    $k_j=W(11/2)^j$. On these skeletons periodization, (3.4) and the fourth-moment criterion are silent.
  - Two new restrictions on examples there [proved]. Proposition 6: every Zak fibre is two-sided and polynomial, with
    counting function $\asymp N^{\log3/\log5.5}$. Proposition 7: limits of product-type functions
    $f_0\prod(1+a_j\cos(2\pi k_jt+\varphi_j))$ are nonzero a.e., on every (S1)-skeleton; this was constructor A's open
    heuristic.
  - The main question, Problem 1 (now concretely: Problem 1$'$ for $\theta=11/2$), Problem 3 and M2 remain **open**. No work
    after 2026-12-06 was found (§8).

---------------------------------------------------------------------------------------------------------------------------------

## §0. Notation

$\mathbb T=\mathbb R/\mathbb Z$; $\|x\|$ = distance from $x\in\mathbb R$ to $\mathbb Z$ (also for $x\in\mathbb T$). For $q\in\mathbb N$,
$Z_q=\frac1q\mathbb Z/\mathbb Z\subset\mathbb T$; $\operatorname{dist}(x,Z_q)=\|qx\|/q$. For a Riesz skeleton with data $(k_j)$, $(A_j)$:
$\mathrm{Box}_A$ = finitely supported $m\in\mathbb Z^{\mathbb N}$ with $|m_j|\le A_j$; $\iota(m)=\sum_jm_jk_j$; $\Lambda=\iota(\mathrm{Box}_A)$;
for $N\ge1$, $\Lambda_{\ge N}=\iota\{m\in\mathrm{Box}_A:m_j=0\ (j<N)\}$, $\Lambda_{[N,M]}$ likewise with support in $[N,M]$,
$\Lambda_{\le J}=\Lambda_{[1,J]}$. $\lfloor x\rceil$ = nearest integer.

---------------------------------------------------------------------------------------------------------------------------------

## §1. The criterion: tail subset-sums generate a closed subgroup

**Theorem 2 (criterion) [proved].** Let $k_j>0$ and $A_j\in\mathbb N$ ($j\ge1$) be arbitrary and let $\Lambda$ be the Riesz skeleton.
Assume

> (H) there is no real $\beta\neq0$ with $\sum_{j\ge1}\|\beta k_j\|<\infty$.

Then for every real $\alpha\ne0$ and every $N\ge1$ the set $\alpha\Lambda_{\ge N}+\mathbb Z$ is dense in $\mathbb R$. Consequently, for
every $c>0$, $\varepsilon>0$ and $N\ge1$,
$$\Lambda_{\ge N}+(-\varepsilon,\varepsilon)+c\mathbb Z=\mathbb R,$$
in particular $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$ for every $W>0$.

No growth, separation or independence hypothesis is used.

*Proof.* Fix $\alpha\ne0$ and put $x_j=\alpha k_j+\mathbb Z\in\mathbb T$. For $N\ge1$ let
$$\Sigma_N=\Big\{\sum_{j\in F}m_jx_j:\ F\subset[N,\infty)\text{ finite},\ |m_j|\le A_j\Big\}=\alpha\Lambda_{\ge N}+\mathbb Z\subset\mathbb T,$$
$T_N=\overline{\Sigma_N}$ and $T=\bigcap_NT_N$. Since $\Sigma_{N+1}\subset\Sigma_N$, the $T_N$ decrease.

*Step 1 ($T$ is a closed subgroup).* $T$ is closed. $0\in\Sigma_N$ (empty sum) for all $N$, so $0\in T$. $\Sigma_N=-\Sigma_N$ (replace
$m$ by $-m$), so $T=-T$. Let $a,b\in T$, $N\ge1$, $\delta>0$. As $a\in T_N$ there is $s\in\Sigma_N$ with $\|s-a\|<\delta$; $s$
uses finitely many indices, all in $[N,N']$ for some $N'$. As $b\in T_{N'+1}$ there is $s'\in\Sigma_{N'+1}$ with $\|s'-b\|<\delta$.
The index sets of $s$ and $s'$ are disjoint, so $s+s'\in\Sigma_N$ (each coefficient still satisfies $|m_j|\le A_j$), and
$\|(s+s')-(a+b)\|<2\delta$. Hence $a+b\in T_N$ for every $N$, i.e. $a+b\in T$.

*Step 2 (limit points).* If $x^*$ is a limit point of the sequence $(x_j)$ in $\mathbb T$, then $x^*\in T$: for each $N$, the
terms $x_j=1\cdot x_j$ with $j\ge N$ lie in $\Sigma_N$, so $x^*\in T_N$.

*Step 3 (closed subgroups of $\mathbb T$).* A closed subgroup $H\subset\mathbb T$ is either $\mathbb T$ or $Z_q$ for some $q\ge1$.
(If $H$ is infinite it has an accumulation point, hence contains nonzero elements of arbitrarily small norm; the multiples of
such an element $h$ form a $\|h\|$-net, so $H$ is dense and closed, $H=\mathbb T$. A finite subgroup of order $q$ consists of
elements $x$ with $qx=0$, i.e. $H\subset Z_q$, and $|Z_q|=q$.)

*Step 4 ($T=\mathbb T$).* Suppose $T=Z_q$. By Step 2 every limit point of $(x_j)$ lies in $Z_q$, so
$\operatorname{dist}(x_j,Z_q)\to0$, i.e. $\|q\alpha k_j\|\to0$. For each $j$ choose $a_j\in\{0,\dots,q-1\}$ with $a_j/q$ a nearest
point of $Z_q$ to $x_j$, and $y_j\in[-\frac1{2q},\frac1{2q}]$ with $x_j=a_j/q+y_j$ in $\mathbb T$. Then
$|y_j|=\|q\alpha k_j\|/q\to0$, and by (H) applied to $\beta=q\alpha\ne0$, $\sum_j|y_j|=\frac1q\sum_j\|\beta k_j\|=\infty$.
Split $\mathbb N$ into the $2q$ disjoint classes $R_{a,+}=\{j:a_j=a,\ y_j\ge0\}$ and $R_{a,-}=\{j:a_j=a,\ y_j<0\}$
($0\le a<q$). Some class $R=R_{a,\sigma}$ ($\sigma=\pm1$) has $\sum_{j\in R}|y_j|=\infty$; on it $\sigma y_j=|y_j|$. List $R=\{j_1<j_2<\cdots\}$ and cut it into consecutive
blocks $B_b=\{j_{(b-1)q+1},\dots,j_{bq}\}$, $b\ge1$. With $m_j=\sigma$ on $B_b$,
$$\sum_{j\in B_b}\sigma x_j=\sigma\Big(q\cdot\frac aq+\sum_{j\in B_b}y_j\Big)=\sum_{j\in B_b}|y_j|=:z_b\pmod 1 .$$
So $z_b\ge0$, $z_b\to0$ and $\sum_bz_b=\infty$. Fix $N$, $\delta\in(0,\frac12)$ and a target $u\in[0,1)$. Choose $b_0$ such that
the blocks $B_b$, $b\ge b_0$, lie in $[N,\infty)$ and $z_b<\delta$ for $b\ge b_0$. The partial sums $Z_B=\sum_{b_0\le b\le B}z_b$ are
nondecreasing, $Z_{b_0}<\delta<1\le u+1$, they increase by steps $<\delta$, and $Z_B\to\infty$. Let $B$ be the least index with
$Z_B\ge u+1$; then $Z_B\in[u+1,u+1+\delta)$. The element $\sum_{b_0\le b\le B}\sum_{j\in B_b}\sigma x_j$ of $\Sigma_N$ (distinct
indices $\ge N$, coefficients $\pm1$, and $A_j\ge1$) equals $Z_B\equiv u+[0,\delta)\pmod1$. So $\Sigma_N$ is $\delta$-dense for
every $\delta$ and every $N$: $T_N=\mathbb T$ for all $N$, $T=\mathbb T\ne Z_q$. Contradiction. By Step 3, $T=\mathbb T$.

*Step 5 (conclusion).* $\mathbb T=T\subset T_N=\overline{\alpha\Lambda_{\ge N}+\mathbb Z}$. Given $c,\varepsilon>0$ and $\xi\in\mathbb R$, apply
this with $\alpha=1/c$: there are $\lambda\in\Lambda_{\ge N}$ and $n\in\mathbb Z$ with $|\xi/c-\lambda/c-n|<\varepsilon/c$, i.e.
$\xi\in\lambda+(-\varepsilon,\varepsilon)+nc$. ∎

**Corollary 2.1 (positive and negative parts; Proposition 3.3(A2) gives nothing) [proved].** Assume (H) and (S1). For every
$\alpha\ne0$, $N\ge1$, $\delta>0$ and $u\in\mathbb T$ there are infinitely many $\lambda\in\Lambda_{\ge N}$ with $\lambda>0$ and
$\|\alpha\lambda-u\|<\delta$, and likewise with $\lambda<0$. Hence for every $c>0$, $\varepsilon>0$ and every $\xi\in\mathbb R$ the coset
$\xi+c\mathbb Z$ meets $\Lambda+(-\varepsilon,\varepsilon)$ in infinitely many points on each side, so the two-sided condition
(A2) of Proposition 3.3 holds for every $\xi$, not only almost every $\xi$.

*Proof.* By Theorem 2, $\Sigma_N$ is dense. Cover $\mathbb T$ by finitely many arcs of length $\delta$; each contains a point of
$\Sigma_N$, and these finitely many points use indices in some $[N,M]$, so $\alpha\Lambda_{[N,M]}+\mathbb Z$ is $\delta$-dense. For
any $J>M$ pick $\lambda'\in\Lambda_{[N,M]}$ with $\|\alpha\lambda'-(u-\alpha k_J)\|<\delta$ and put $\lambda=k_J+\lambda'\in\Lambda_{\ge N}$
($m_J=1\le A_J$, disjoint indices). Then $\|\alpha\lambda-u\|<\delta$ and $\lambda\ge k_J-r_J>\frac34k_J$ by (S1) (all indices of
$\lambda'$ are $<J$, so $|\lambda'|\le r_J$). Letting $J\to\infty$ gives infinitely many. For $\lambda<0$ use $\Lambda=-\Lambda$
with target $-u$. ∎

*Remark 2.2 (what (H) really excludes).* $\{\beta:\|\beta k_j\|\to0\}$ is an additive subgroup of $\mathbb R$; (H) only concerns
the smaller set $\{\beta:\sum_j\|\beta k_j\|<\infty\}$ (also a group). Under (S1) the ratios satisfy $k_{j+1}/k_j>4A_j\ge4$, and if
moreover $k_{j+1}/k_j\le M$ for all $j$, then $\{\beta:\|\beta k_j\|\to0\}$ is countable (the classical argument: $n_j=\lfloor\beta
k_j\rceil$ eventually satisfies $n_{j+1}=\lfloor(k_{j+1}/k_j)n_j\rceil$, so $\beta=\lim n_j/k_j$ is determined by one pair
$(j_0,n_{j_0})$; this is the real-sequence form of Eggleston's theorem: H. G. Eggleston, Proc. London Math. Soc. (2) 54 (1952),
42–93, Theorem 16, for integer sequences; the remark that the same proof works for real sequences is in H. Weber, "On
characterized subgroups of $\mathbb R$ and $\mathbb R/\mathbb Z$", Remark 2.7). So for bounded ratios (H) asks to avoid countably
many values, which is why generic choices work (Theorem 3). Theorem 2 needs only (H), so it does not use this remark.

*Remark 2.5 ((H) is also necessary for the tail statement) [proved].* If $\sup_jA_j=A<\infty$ and some $\beta\ne0$ has
$\sum_j\|\beta k_j\|<\infty$, then $\|\beta\lambda\|\le A\sum_{j\ge N}\|\beta k_j\|\to0$ for $\lambda\in\Lambda_{\ge N}$, so
$\beta\Lambda_{\ge N}+\mathbb Z$ is not dense for large $N$. Hence for bounded $A_j$, (H) is equivalent to "$\alpha\Lambda_{\ge N}$ is
dense mod $1$ for all $\alpha\ne0$ and $N$". Problem 2 itself asks for less (full measure of $\Lambda+[-W,W]+c\mathbb Z$).

---------------------------------------------------------------------------------------------------------------------------------

## §2. An explicit answer: rational ratio

**Lemma 2.3 (rational ratio) [proved].** Let $\theta=p/q>1$ with $p,q\in\mathbb N$ coprime and $q\ge2$. If $\gamma\in\mathbb R$ and
$\|\gamma\theta^j\|\to0$ as $j\to\infty$, then $\gamma=0$.

*Proof.* Write $\gamma\theta^j=a_j+e_j$ with $a_j=\lfloor\gamma\theta^j\rceil\in\mathbb Z$, $e_j\to0$. From
$q\gamma\theta^{j+1}=p\gamma\theta^j$: $qa_{j+1}-pa_j=pe_j-qe_{j+1}$. The left side is an integer and the right side tends to $0$, so
$qa_{j+1}=pa_j$ for all $j\ge j_0$. Then $q^na_{j_0+n}=p^na_{j_0}$, so $q^n\mid p^na_{j_0}$ and, as $\gcd(p,q)=1$, $q^n\mid a_{j_0}$
for every $n$. Since $q\ge2$, $a_{j_0}=0$, hence $a_j=0$ for all $j\ge j_0$ and $|\gamma|\theta^j=|e_j|\le\frac12$ for $j\ge j_0$.
As $\theta^j\to\infty$, $\gamma=0$. ∎

**Theorem 1 (positive answer to Problem 2) [proved].** Let $W>0$, $A\in\mathbb N$, and let $\theta=p/q>4A+1$ be rational in lowest
terms with $q\ge2$ (for $A=1$: e.g. $\theta=11/2$). Put $k_j=W\theta^j$ and $A_j=A$ ($j\ge1$). Then:
1. $\Lambda$ satisfies (S1) and (S2); hence $\Lambda\cup(\Lambda+\Lambda)$ is $4W$-separated and $D^*(\Lambda+[-W,W])=0$ (Lemma 4.1).
2. For every $c>0$, $\varepsilon>0$, $N\ge1$: $\Lambda_{\ge N}+(-\varepsilon,\varepsilon)+c\mathbb Z=\mathbb R$. In particular
   $\Lambda+[-W,W]+c\mathbb Z=\mathbb R$ for every $c>0$ (full measure, indeed everything).
3. For every $c>0$ the probability measures $\mu_J=(2A+1)^{-J}\sum_{m\in\{-A,\dots,A\}^J}\delta_{\iota(m)/c\bmod1}$ converge weakly to
   Haar measure on $\mathbb T$ as $J\to\infty$; consequently
   $\#\{\lambda\in\Lambda_{\le J}:\lambda\in I+c\mathbb Z\}=(2A+1)^J(|I|/c+o(1))$ uniformly over intervals $I$ of length $\le c$.

*Proof.* (1) $r_J=AW\sum_{j=1}^{J-1}\theta^j=AW(\theta^J-\theta)/(\theta-1)$ (also for $J=1$, $r_1=0$). Since $\theta-1>4A$,
$4r_J\le W(\theta^J-\theta)$ (equality only for $J=1$), so $4(r_J+W)\le W(\theta^J-\theta+4)<W\theta^J=k_J$ because $\theta>4$.
This is (S1).
$C_J/k_J=(2A+1)^{J-1}/(W\theta^J)\to0$ because $\theta>2A+1$. This is (S2).

(2) If $\beta\ne0$ had $\sum_j\|\beta k_j\|<\infty$, then $\|\beta W\theta^j\|\to0$ with $\beta W\neq0$, contradicting Lemma 2.3. So
(H) holds, and Theorem 2 applies.

(3) For $h\in\mathbb Z\setminus\{0\}$, $\widehat{\mu_J}(h)=\prod_{j\le J}D_A(hk_j/c)/(2A+1)$ with $D_A(x)=\sum_{|n|\le A}e^{-2\pi inx}
=1+2\sum_{n=1}^A\cos2\pi nx$. There is $\kappa_A>0$ with $|D_A(x)|\le(2A+1)(1-\kappa_A\|x\|^2)$ for all $x$ ($|D_A(x)|<2A+1$ for
$x\notin\mathbb Z$ by the equality case of the triangle inequality, and $D_A(x)=2A+1-\frac{4\pi^2}{6}A(A+1)(2A+1)x^2+O(x^4)$ near
$0$; compactness). So $|\widehat{\mu_J}(h)|\le\exp(-\kappa_A\sum_{j\le J}\|hk_j/c\|^2)$. By Lemma 2.3 (with $\gamma=hW/c$),
$\|hk_j/c\|\not\to0$, so the sum diverges and $\widehat{\mu_J}(h)\to0$. Weyl's criterion gives $\mu_J\to$ Haar weakly, and weak
convergence to a continuous measure is uniform over intervals. (By (S1) the points $\iota(m)$ are distinct.) ∎

So the answer to Problem 2 is positive with an explicit skeleton, and the condition "$\Lambda+[-W,W]+c\mathbb Z$ has full measure"
holds in the strongest possible form (every point of $\mathbb R$, any smear, any tail).

*Remark 2.4 (the rank-one structure).* For $\theta=11/2$ the group generated by $\Lambda$ is $11W\cdot\mathbb Z[\frac12]$ (it contains
$11W\cdot2^{-j}$ for all $j$, since $11^j/2^j-m\cdot11/2^{j-1}=11/2^j$ with $2m=11^{j-1}-1$, and it is contained in
$11W\mathbb Z[\frac12]$). So the dual group $K$ used in the proof of Theorem 1 of the paper is the dyadic solenoid, not
$\mathbb T^{\mathbb N}$. Theorem 2 of the paper is unaffected (it lifts through box coordinates). For $\mathbb Q$-independent examples
see Theorem 3 and Corollary 4.2.

---------------------------------------------------------------------------------------------------------------------------------

## §3. The generic answer (bounded random ratios)

**Theorem 3 [proved].** Let $W>0$, $A\in\mathbb N$, $a>4A+1$ and $\kappa>4W(a-1)/(a-1-4A)$. Let $\rho_1,\rho_2,\dots$ be independent
random variables, each uniform on $[a,a+1]$, and put $k_1=\kappa$, $k_{j+1}=\rho_jk_j$, $A_j=A$. Then:
1. (deterministically) $\Lambda$ satisfies (S1) and (S2);
2. almost surely the $k_j$ are linearly independent over $\mathbb Q$;
3. almost surely there is no $\beta\ne0$ with $\|\beta k_j\|\to0$; hence (H) holds and the conclusions of Theorem 1(2),(3) hold
   (for (3) the same proof applies, since $\|hk_j/c\|\not\to0$ makes $\sum_j\|hk_j/c\|^2$ diverge).

*Proof.* (1) $k_{j}\le k_J a^{-(J-j)}$ for $j<J$, so $r_J\le Ak_J\sum_{i\ge1}a^{-i}=Ak_J/(a-1)$ and
$4(r_J+W)\le\frac{4A}{a-1}k_J+4W<k_J$ because $k_J\ge\kappa>4W(a-1)/(a-1-4A)$. And
$C_J/k_J\le(2A+1)^{J-1}/(\kappa a^{J-1})\to0$ since $a>2A+1$.

(2) Given $\rho_1,\dots,\rho_{j-1}$ (hence $k_1,\dots,k_j$), the set $\operatorname{span}_{\mathbb Q}(k_1,\dots,k_j)/k_j$ is countable and
$\rho_j$ has a density, so $\mathbb P(k_{j+1}\in\operatorname{span}_{\mathbb Q}(k_1,\dots,k_j))=0$. Induct on $j$ ($k_1\ne0$).

(3) Let $M=a+1$. Suppose $\beta\neq0$ and $\|\beta k_j\|\to0$. Let $n_j=\lfloor\beta k_j\rceil$ and $\varepsilon_j=\beta k_j-n_j\to0$.
Then $n_{j+1}-\rho_jn_j=\rho_j\varepsilon_j-\varepsilon_{j+1}$, so there is $j_0$ with $|n_{j+1}-\rho_jn_j|<\frac12$ and hence
$n_{j+1}=\lfloor\rho_jn_j\rceil$ for $j\ge j_0$, while $\|\rho_jn_j\|=|n_{j+1}-\rho_jn_j|\to0$; enlarging $j_0$ we may assume
$n_{j_0}\ne0$ (as $|\beta k_j|\to\infty$). For $j_0\ge1$ and $n\in\mathbb Z\setminus\{0\}$ let $(\nu_j)_{j\ge j_0}$ be the random
sequence $\nu_{j_0}=n$, $\nu_{j+1}=\lfloor\rho_j\nu_j\rceil$ (ties have probability $0$), and $E_{j_0,n}$ the event
$\|\rho_j\nu_j\|\to0$. We showed $\{\exists\beta\ne0:\|\beta k_j\|\to0\}\subset\bigcup_{j_0,n}E_{j_0,n}$ (countable union). By
induction $|\nu_j|\ge1$ ($|\rho_j\nu_j|\ge a>5$), and $\nu_j$ is a function of $\rho_{j_0},\dots,\rho_{j-1}$. Conditionally on these,
$\rho_j\nu_j$ is uniform on an interval of integer length $|\nu_j|$, so $\rho_j\nu_j\bmod1$ is uniform on $[0,1)$ and
$\mathbb P(\|\rho_j\nu_j\|<\frac14\mid\rho_{<j})=\frac12$. By successive conditioning,
$\mathbb P(\|\rho_j\nu_j\|<\frac14\text{ for }j_1\le j<j_1+L)=2^{-L}$, so $\mathbb P(\|\rho_j\nu_j\|<\frac14\ \forall j\ge j_1)=0$ for every
$j_1$, and $\mathbb P(E_{j_0,n})=0$. ∎

So almost every bounded-ratio skeleton of this kind is a positive instance of Problem 2, and it is $\mathbb Q$-independent, so its
dual group is $\mathbb T^{\mathbb N}$: these are exactly the skeletons of constructor A's sub-question Q$_{\rm sep}$ (M1).

---------------------------------------------------------------------------------------------------------------------------------

## §4. Pisot numbers, sharpness, and the growth threshold

**Cited fact (Pisot–Hardy theorem).** If $\theta>1$ and $\lambda\ne0$ are real and $\sum_{n\ge0}\|\lambda\theta^n\|^2<\infty$, then $\theta$
is a Pisot number (a real algebraic integer $>1$ all of whose other conjugates have modulus $<1$) and $\lambda\in\mathbb Q(\theta)$.
(Ch. Pisot 1938; see J. W. S. Cassels, *An Introduction to Diophantine Approximation*, Cambridge 1957, Ch. VIII "The
Pisot–Vijayaraghavan numbers", and R. Salem, *Algebraic Numbers and Fourier Analysis*, Heath 1963, Ch. I. The statement was
re-checked against secondary sources on 2026-12-09; the theorem numbering inside Cassels' Ch. VIII was not checked.)

**Corollary 4.2 [proved, citing the Pisot–Hardy theorem].** Let $A\in\mathbb N$, $W>0$ and let $\theta>4A+1$ be any real number that
is not a Pisot number (e.g. any rational non-integer, $\sqrt{30}$, or any transcendental number such as $\pi+2$). Then
$k_j=W\theta^j$, $A_j=A$ satisfy (S1), (S2) and all conclusions of Theorem 1. If $\theta$ is transcendental, the $k_j$ are
$\mathbb Q$-linearly independent.

*Proof.* (S1), (S2): as in Theorem 1(1) (only $\theta>4A+1$ was used). If $\beta\ne0$ had $\sum_j\|\beta k_j\|<\infty$, then
$\sum_j\|\beta W\theta^j\|^2<\infty$ (terms $\le\frac12$), so $\theta$ would be Pisot. So (H) holds. For Theorem 1(3) we need
$\sum_j\|hk_j/c\|^2=\infty$ for $h\ne0$, which is again the Pisot–Hardy theorem. For transcendental $\theta$ the powers $\theta^j$ are
$\mathbb Q$-independent. ∎

The Pisot numbers form a countable (closed) set, so in the one-parameter family $k_j=W\theta^j$ the answer is positive for all
$\theta>4A+1$ outside a countable set.

**Proposition 4 (a Pisot counterexample) [proved].** Let $\theta=(5+\sqrt{29})/2\approx5.1926$, $A_j=1$, $k_j=W\theta^j$. Then (S1)
and (S2) hold, but with $c=W\theta=k_1$ the set $\Lambda+[-W,W]+c\mathbb Z$ misses $(0.432c,0.568c)+c\mathbb Z$; so (Proposition 3.3(A1))
no nonzero $F$ vanishing off a set of finite measure has its spectrum in $\Lambda+[-W,W]$.

*Proof.* (S1), (S2): $\theta>5=4A+1$ and the proof of Theorem 1(1). $\theta$ is a root of $x^2-5x-1$; the other root is
$\theta'=-1/\theta\approx-0.1926$, and $L_n=\theta^n+\theta'^n\in\mathbb Z$ for $n\ge0$ ($L_0=2$, $L_1=5$, $L_{n+1}=5L_n+L_{n-1}$). For
$\lambda=\sum_j\varepsilon_jk_j$ ($\varepsilon_j\in\{-1,0,1\}$), $\lambda/c=\sum_j\varepsilon_j\theta^{j-1}\equiv-\sum_{j\ge1}\varepsilon_j\theta'^{j-1}
\equiv-\sum_{j\ge2}\varepsilon_j\theta'^{j-1}\pmod1$, so $\|\lambda/c\|\le\sum_{n\ge1}|\theta'|^n=|\theta'|/(1-|\theta'|)<0.2386$. As
$W/c=1/\theta<0.1926$, every $\xi\in\Lambda+[-W,W]$ has $\|\xi/c\|<0.4312$. ∎

Also integer $\theta\ge6$ fails trivially ($\Lambda\subset W\theta\mathbb Z$, Corollary 3.4(a) with $c=W\theta>2W$). So among the
skeletons $k_j=W\theta^j$, $A_j=1$, $\theta>5$: full periodizations for every non-Pisot $\theta$; a periodization gap for some
Pisot $\theta$ (we have not checked every Pisot $\theta$).

**Proposition 5 (growth threshold for periodization gaps) [proved].** Let $\Lambda$ be a Riesz skeleton satisfying (S1) with
$\sum_jA_jk_j/k_{j+1}<\infty$. Then there is $c>0$ such that $\Lambda+[-W,W]\subset\{\xi:\|\xi/c\|\le\frac38\}$; hence no nonzero
$F\in L^2(\mathbb R)$ vanishing off a set of finite measure has $\operatorname{spec}F\subset\Lambda+[-W,W]$.

*Proof.* Choose $j_0$ with $\tau=\sum_{j\ge j_0}A_jk_j/k_{j+1}<\frac1{16}$ and put $\eta_j=k_j/k_{j+1}$ for $j\ge j_0$; (S1) gives
$k_{j+1}>4A_jk_j\ge4k_j$, so $\eta_j<\frac14$. For $j\ge j_0$ let $V_j=\{P>0:\|Pk_j\|\le\eta_j\}$, a union of intervals
$[(n-\eta_j)/k_j,(n+\eta_j)/k_j]$ of length $2\eta_j/k_j=2/k_{j+1}$. Every closed interval of length $\ge(1+2\eta_{j+1})/k_{j+1}$
contains one component of $V_{j+1}$ (take the least $n\ge ak_{j+1}+\eta_{j+1}$ for the left endpoint $a$; Lemma 3.5), and
$2/k_{j+1}\ge(1+2\eta_{j+1})/k_{j+1}$. So starting from $I_{j_0}=[(1-\eta_{j_0})/k_{j_0},(1+\eta_{j_0})/k_{j_0}]$ we get nested
components $I_{j_0}\supset I_{j_0+1}\supset\cdots$, $I_j\subset V_j$, and a point $P\in\bigcap_jI_j$: $\|Pk_j\|\le\eta_j$ for all
$j\ge j_0$, and $0<P\le(1+\eta_{j_0})/k_{j_0}<\frac5{4k_{j_0}}$. Write $\xi\in\Lambda+[-W,W]$ as $\xi=\lambda'+\lambda''+w$ with
$\lambda'\in\Lambda_{<j_0}$ ($|\lambda'|\le r_{j_0}$), $\lambda''=\sum_{j\ge j_0}m_jk_j$, $|w|\le W$. Then
$\|P\xi\|\le P(r_{j_0}+W)+\sum_{j\ge j_0}A_j\|Pk_j\|<\frac54\cdot\frac{r_{j_0}+W}{k_{j_0}}+\tau<\frac5{16}+\frac1{16}=\frac38$, using
$r_{j_0}+W<k_{j_0}/4$ (S1). Take $c=1/P$: the $c\mathbb Z$-invariant set $\{\xi:\|\xi/c\|>\frac38\}$ has positive measure and misses
$\Lambda+[-W,W]$, so Proposition 3.3(A1) applies. ∎

Corollary 3.6(b) of the paper ($k_1\ge9W$, $k_{j+1}\ge9j^2A_jk_j$) is the special case with $\sum_jA_jk_j/k_{j+1}\le\sum_j\frac1{9j^2}$.
Proposition 5 also covers e.g. $A_j=1$, $k_1=21W$, $k_{j+1}=6j^{1.01}k_j$: ratios $\ge6$ give $r_J\le k_J\sum_{i\ge1}6^{-i}=k_J/5$,
so $4(r_J+W)\le\frac45k_J+4W<k_J$ as $k_J\ge21W$, which is (S1); and $\sum_j1/(6j^{1.01})<\infty$. Here the ratios grow only like
$j^{1.01}$, while Corollary 3.6(b) needs $9j^2$. (In this example the tail sum drops below $\frac1{16}$ only for astronomically
large $j_0$, so the gap period $1/P\approx k_{j_0}$ is astronomically large; the proof is unaffected, but numerics cannot
show this gap.)

**Consequence for Problem 1 of the paper [proved].** Every skeleton in Problem 1 (Riesz, (S1), (S2), full periodizations) has
$\sum_jA_jk_j/k_{j+1}=\infty$ (Proposition 5), and the class is non-empty (Theorems 1, 3). The bounded-ratio case is the core.

---------------------------------------------------------------------------------------------------------------------------------

## §5. What the answer implies for Problems 1–3 of the paper and for constructor A's M1–M3

Labels. Paper: Problem 1 = `prob:M1` (examples on full-periodization Riesz skeletons?), Problem 2 = `prob:dioph` (answered
above), Problem 3 = `prob:M3` (indicator with $D^*(\operatorname{spec}1_S)<1$?). Constructor A, §9: M1 = Q$_{\rm sep}$
($\mathbb Q$-independent Riesz skeleton, $A_j=1$, (S1), (S2)), M2 = uniqueness for the coherent Zak family, M3 = Q$_{<1}$ for
indicators (= paper's Problem 3). Nothing below answers the main question Q, Problem 1 or Problem 3.

### 5.1 The scope of the paper's main theorems changes [proved]

The paper (abstract, §1.4, the paragraph after Corollary 5.3, the first item of §8, the text after Problem 2) says that
Theorem 1 (`thm:B`) adds information beyond the known exclusions only on skeletons with full periodizations that violate (3.4),
and that no such Riesz skeleton is known. Theorems 1 and 3 above give such skeletons; (3.4) fails for every Riesz skeleton
with (S1) (Remark 3.7(2)). So:

**Corollary 5.1 [proved].** For $\Lambda_\theta=\{W\sum_j\varepsilon_j\theta^j:\varepsilon_j\in\{-1,0,1\}\}$, $\theta>5$ not Pisot (e.g.
$\theta=11/2$), and for almost every skeleton of Theorem 3:
1. none of the exclusions of §3 of the paper applies: (A1) and (A2) of Proposition 3.3 hold for every $c$ and every point
   (Theorem 2, Corollary 2.1), Corollary 3.4 and Corollary 3.6 do not apply, and (3.4) fails;
2. the fourth-moment criterion Proposition 7.5 gives nothing uniform. Its standing assumption $k_J\ge32(r_J+W)$ fails for
   $k_j=W\theta^j$ with $\theta<33$ (so for $\Lambda_{11/2}$ it does not apply at all). When it applies ($A=1$, $C_J=3^{J-1}$,
   $W_J=r_J+W=W(\theta^J-1)/(\theta-1)$, so $k_J/W_J\le\theta$), (7.6) forces
   $\theta>8CC_0C_N\,3^{J-1}W|S|\exp(8CC_N\,9^{J-1}W|S|)$. So for given $\theta$ and $C$ it holds only for small $J$ and small
   $W|S|$: it excludes only examples with $W|S|$ below a threshold;
3. still, Theorem 1 of the paper (no indicator functions) and Theorem 2 of the paper with Corollaries 6.2 and 6.3 (no zero
   divisors, recurrent supports, generic modulations nonzero a.e.) apply, since they need only (S1).

So Theorem 1 of the paper does carry information beyond all exclusions known to the paper, on explicit skeletons.

Larger $\theta$ also brings in Corollaries 5.5 and 5.6 of the paper. By Remark 5.7 they need $k_J>4(d-1)(r_J+W)$ and
$k_J>8r(r_J+W)$. With $k_j=W\theta^j$, $A_j=1$ one has $r_J+W=W(\theta^J-1)/(\theta-1)$, so the conditions hold when
$\theta\ge4d-3$ and when $\theta\ge8r+1$, respectively. Hence [proved]:
- for every $d\ge2$, on $\Lambda_{(8d-5)/2}$ (non-integer rational, so full periodizations by Theorem 1) no $F$ taking at most
  $d$ values (with $0$ among them) is an example;
- on $\Lambda_{19/2}$ no $F$ with $|F|$ taking a single nonzero value (e.g. unimodular on its support) is an example.

### 5.2 Problem 1 (`prob:M1`): the class is non-empty, and two new restrictions

By Theorems 1 and 3, Corollary 4.2 and Proposition 5:

**Corollary 5.2 [proved].** The class of Problem 1 contains $\Lambda_\theta$ for every non-Pisot $\theta>4A+1$ (with $A_j=A$),
including rational non-integer $\theta$ (rank one, dual group a solenoid) and transcendental $\theta$ ($\mathbb Q$-independent
$k_j$, dual group $\mathbb T^{\mathbb N}$), and almost every random skeleton of Theorem 3. Every skeleton in the class has
$\sum_jA_jk_j/k_{j+1}=\infty$.

So Problem 1 becomes a concrete sub-question of Q. A positive answer for one skeleton answers Q positively (Lemma 4.1(b)).
The simplest instance is:

> **Problem 1$'$.** Is there a nonzero $F\in L^2(\mathbb R)$ vanishing off a set of finite measure with
> $\operatorname{spec}F\subset\{W\sum_j\varepsilon_j(11/2)^j:\varepsilon_j\in\{-1,0,1\}\text{ finitely supported}\}+[-W,W]$?

The next two propositions restrict possible examples on such skeletons.

**Proposition 6 (Zak fibres are polynomial, not lacunary) [proved].** Let $A\in\mathbb N$ and $\theta>4A+1$ not Pisot, $k_j=W\theta^j$,
$A_j=A$, $Q=\Lambda+[-W,W]$, $c>2W$, $s=\log(2A+1)/\log\theta\in(0,1)$. For $\alpha\in\mathbb R$ let $K(\alpha)=\{n\in\mathbb Z:\alpha+nc\in Q\}$
(the fibres of Lemma 3.1 and constructor A's M2). Then:
1. for every $\alpha$, $K(\alpha)$ contains infinitely many positive and infinitely many negative integers;
2. there are $0<c_1<c_2$ and $N_0$ (depending on $\theta,A,W,c$) such that for all $\alpha\in[0,c)$ and $N\ge N_0$:
   $c_1N^s\le\#(K(\alpha)\cap[-N,N])$, and for all $\alpha,M\in\mathbb R$: $\#(K(\alpha)\cap[M-N,M+N])\le c_2N^s$.

*Proof.* Since $c>2W$ and $\Lambda$ is $4W$-separated, each $n\in K(\alpha)$ determines a unique $\lambda\in\Lambda$ with
$|\alpha+nc-\lambda|\le W$, and $n\mapsto\lambda$ is injective; its image is $\{\lambda\in\Lambda:\lambda\in\alpha+[-W,W]+c\mathbb Z\}$, and
$|nc-\lambda|\le W+|\alpha|$. Part (1) is Corollary 2.1. For the upper bound: $\Lambda$ is the disjoint union of the translates
$\mu+\Lambda_{\le J}$, $\mu\in\Lambda_{>J}=\Lambda_{\ge J+1}$, with $\Lambda_{\le J}\subset[-r_{J+1},r_{J+1}]$. Distinct $\mu,\mu'$
have a top index $j_0>J$ of $m-m'$, so $|\mu-\mu'|\ge k_{j_0}-2r_{j_0}>k_{j_0}/2\ge k_{J+1}/2$ by (S1). If an interval $I$ met
three translates with $\mu_1<\mu_2<\mu_3$, then $k_{J+1}<\mu_3-\mu_1\le|I|+2r_{J+1}<|I|+k_{J+1}/2$. So an interval of length
$\le k_{J+1}/2$ meets at most two translates and contains at most $2(2A+1)^J$ points of $\Lambda$. The points $\lambda$ coming
from $n\in K(\alpha)\cap[M-N,M+N]$ lie in an interval of length $2Nc+2W$. Take $J\ge0$ minimal with $k_{J+1}\ge4(Nc+W)$.
Then $W\theta^J<4(Nc+W)$ (or $J=0$), and $2(2A+1)^J=2\theta^{Js}\le c_2N^s$. For the lower bound, let $\alpha\in[0,c)$. By Corollary 4.2 (Theorem 1(3)), the number of
$\lambda\in\Lambda_{\le J}$ with $\lambda\in\alpha+[-W,W]+c\mathbb Z$ is $(2A+1)^J(2W/c+o(1))$, uniformly in $\alpha$. Each has
$|\lambda|\le r_{J+1}$, so its $n$ satisfies $|n|\le(r_{J+1}+W+c)/c$. Choose $J$ maximal with $r_{J+1}+W+c\le Nc$; then
$\theta^J\gtrsim N$ and $(2A+1)^J\ge c_1'N^s$. ∎

For $\theta=11/2$, $A=1$: $s=\log3/\log5.5\approx0.644$. Every fibre has zero density but grows like a power, so neither
Zygmund's theorem for Hadamard-lacunary spectra nor Privalov-type one-sided theorems apply to any single fibre. This sharpens,
for these skeletons, the paper's remark after Proposition 7.3 that a negative answer must use more than single-fibre
properties. It does not settle M2.

**Proposition 7 (product-type candidates are nonzero a.e.) [proved].** Let $W_j\ge0$ ($j\ge0$), $W_0>0$,
$W'=\sum_{j\ge0}W_j<\infty$, and $k_j>0$ with $k_J>4(\sum_{j<J}k_j+W')$ for all $J\ge1$ ((S1) with $A_j=1$ and smear $W'$). Let
$f_0\in PW_{W_0}\setminus\{0\}$, let $a_j\in PW_{W_j}$ be real-valued and $\varphi_j\in\mathbb R$ ($j\ge1$), and
$$F_J(t)=f_0(t)\prod_{j=1}^J\bigl(1+a_j(t)\cos(2\pi k_jt+\varphi_j)\bigr).$$
Each $F_J$ lies in $L^2$, with spectrum in $\Lambda+[-W',W']$, $\Lambda=\{\sum\varepsilon_jk_j:\varepsilon_j\in\{-1,0,1\}\}$. If
$\sup_J\|F_J\|_2<\infty$, then $F_J(t)$ converges for a.e. $t$ to a limit $F(t)$ with $F(t)\ne0$ for a.e. $t$, and $F_J\to F$ weakly
in $L^2$. In particular no weak or strong $L^2$ limit of such products vanishes on a set of positive measure, so none is an
example.

*Proof.* *Step 1 (norm identity).* As in Proposition 7.4 of the paper, now with phases: expanding
$|F_J|^2=|f_0|^2\prod_j(1+\frac{a_j^2}2+2a_j\cos(2\pi k_jt+\varphi_j)+\frac{a_j^2}2\cos(4\pi k_jt+2\varphi_j))$, every term except
$|f_0|^2\prod_j(1+a_j^2/2)$ is a finite sum of $g\,e^{2\pi i\nu t}$ with $g\in L^1$, $\operatorname{spec}g\subset[-2W',2W']$ and
$|\nu|\ge k_{j_0}-2\sum_{j<j_0}k_j>4W'$, so it integrates to $0$. Hence $\|F_J\|_2^2=\int|f_0|^2\prod_{j\le J}(1+a_j^2/2)$.

*Step 2.* By monotone convergence and $\prod(1+x_j)\ge1+\sum x_j$ ($x_j\ge0$),
$\int|f_0|^2(1+\frac12\sum_ja_j^2)\le M^2:=\sup_J\|F_J\|_2^2$. As $f_0$ is entire and $\not\equiv0$, its real zeros are isolated, so
$\sum_ja_j(t)^2<\infty$ for a.e. $t$, and $\sum_j\|f_0a_j\|_2^2\le2M^2$.

*Step 3 (a.e. convergence of the lacunary series).* Put $h_j=f_0a_j\cos(2\pi k_jt+\varphi_j)$. Then
$\operatorname{spec}h_j\subset B_j=\pm k_j+[-W',W']$, the $B_j$ are pairwise disjoint, and $\|h_j\|_2\le\|f_0a_j\|_2$. So the $h_j$ are
orthogonal and $h=\sum_jh_j$ converges in $L^2$. Fix $m\in C_c^\infty(\mathbb R)$ with $m=1$ on $[-1,1]$ and $m=0$ off $[-2,2]$, and
let $R_J=k_J+W'$. Then $m(\xi/R_J)=1$ on $B_1\cup\dots\cup B_J$. Also $m(\xi/R_J)=0$ on $B_j$ for $j>J$, since there
$|\xi|\ge k_{J+1}-W'>4k_J+3W'>2R_J$. Hence $H_J:=\sum_{j\le J}h_j=h*\psi_{R_J}$ with $\psi_R(t)=R\check m(Rt)$. As $\check m$ is a
Schwartz function with integrable radially decreasing majorant and $\int\check m=m(0)=1$, $h*\psi_R\to h$ a.e. as
$R\to\infty$ (approximate identities, e.g. Stein, *Singular Integrals*, Ch. III §2). So $H_J\to h$ a.e. Dividing by $f_0$ (a.e.
nonzero), $s_J(t)=\sum_{j\le J}a_j(t)\cos(2\pi k_jt+\varphi_j)$ converges for a.e. $t$.

*Step 4 (the product).* Each $u_j(t)=1+a_j(t)\cos(2\pi k_jt+\varphi_j)$ extends to an entire function. It is $\not\equiv0$, because
$a_j(t)\to0$ as $|t|\to\infty$ (Riemann–Lebesgue). So its real zeros are isolated. Fix $t$ outside the null set where one of
the following fails: $f_0(t)\ne0$, all $u_j(t)\ne0$, $\sum_ja_j(t)^2<\infty$, and $s_J(t)$ converges. Put
$x_j=a_j(t)\cos(2\pi k_jt+\varphi_j)$. Then $\sum x_j$ converges and $\sum x_j^2<\infty$, so $|x_j|\le\frac12$ for $j\ge j_1$.
There $|\log(1+x_j)-x_j+x_j^2/2|\le|x_j|^3$, so $\sum_{j\ge j_1}\log(1+x_j)$ converges and $\prod_{j\ge j_1}(1+x_j)\in(0,\infty)$.
Multiplying by the nonzero numbers $f_0(t)$ and $u_j(t)$, $j<j_1$, gives $F_J(t)\to F(t)\ne0$.

*Step 5.* By Fatou, $F\in L^2$. For $g\in L^2$ supported in a bounded set $B$, $\int_B(F_J-F)\bar g\to0$ by Vitali's theorem:
$\int_E|F_J-F||g|\le(M+\|F\|_2)\|g1_E\|_2$ is uniformly small for $|E|$ small, and $|B|<\infty$. Such $g$ are dense, and
$\|F_J-F\|_2$ is bounded, so $F_J\rightharpoonup F$. Weak limits are unique, and strong limits are weak limits. ∎

*Remarks.*
- Proposition 7 makes constructor A's §7.3 heuristic rigorous ("where $\sum a_j^2<\infty$ the product should converge to a
  nonzero limit"; listed there as [open]).
- For product-type $F$ it strengthens Corollary 6.3(ii) of the paper (nonzero a.e. for almost every modulation) to every
  modulation: $F_\theta$ is again of product type, with phases $\varphi_j+2\pi\theta_j$.
- The same proof works for bounded $A_j$, with factors $1+\sum_{n\le A_j}a_{j,n}\cos(2\pi nk_jt+\varphi_{j,n})$, under
  $k_J>4(r_J+W')$. The shells $\{k_j-W'\le|\xi|\le A_jk_j+W'\}$ are disjoint and lacunary because $k_{j+1}>4(A_jk_j+W')$.
- Full periodizations are not used. Examples on Riesz skeletons, if any, are neither idempotent (Theorem 1 of the paper) nor
  products of independent factors (Proposition 7). This is the feedback principle of constructor A, §7.3, now partly
  rigorous.

### 5.3 Problem 3 (`prob:M3`) and constructor A's M3 (Q$_{<1}$ for indicators)

**No implication** [proved trivially]: Problem 2 concerns skeletons that, by Theorem 1 of the paper, carry no indicator
functions at all. The constraint from Remark 5.8(2) (every indicator example has near-coincidences at every scale) is
unchanged. It is not affected by Problem 2.

### 5.4 Constructor A's M1 = Q$_{\rm sep}$ and M2

- **M1 = Q$_{\rm sep}$.**
  - By Theorem 3 and Corollary 4.2 with transcendental $\theta$, the $\mathbb Q$-independent skeletons of Q$_{\rm sep}$
    include ones with full periodizations in the strongest sense (every point, every tail). So periodization cannot settle
    Q$_{\rm sep}$.
  - By Proposition 5, Q$_{\rm sep}$ has answer **no** whenever $\sum_jk_j/k_{j+1}<\infty$. This covers the fast regime and
    contains the paper's Corollary 3.6(b).
  - Theorem 1 shows that $\mathbb Q$-dependent, non-lattice skeletons ($\theta=p/q$) are just as open. So the natural open core
    of M1 is "(S1), (S2), (H)", not "$\mathbb Q$-independent".
  - Proposition 7 excludes all product-type candidates; general $F$ remains open.
- **M2.** Proposition 6 gives the fibre structure on the explicit skeletons: two-sided, polynomial growth $N^s$ with the
  same exponent in every fibre. This rules out lacunary per-fibre tools. It gives no coherent uniqueness theorem. [open]

### 5.5 The main question Q

Still **open**. The answer to Problem 2 converts the remaining gap into the concrete Problem 1$'$. On $\Lambda_{11/2}$ the known
restrictions on an example $F$ are:
- $F$ is not an indicator (Theorem 1 of the paper);
- $F$ is not of product type (Proposition 7);
- its support is recurrent, and almost every modulation of $F$ is nonzero a.e. (Corollaries 6.2 and 6.3 of the paper).

On $\Lambda_{(8d-5)/2}$, in addition, $F$ takes more than $d$ values. On all of these skeletons the periodization method is
provably silent. General $F$ is the remaining gap.

---------------------------------------------------------------------------------------------------------------------------------

## §6. Numerics [numerical] (evidence only; `code_B/dioph_numerics.py`, output `code_B/dioph_numerics_out.txt`)

$W=1$, $A=1$, skeletons truncated at level $J\le14$ ($3^{14}\approx4.8\cdot10^6$ points).
- R: $k_j=(11/2)^j$, exact rationals.
- P: Pisot $\theta=(5+\sqrt{29})/2$, 60-digit arithmetic.
- I6: $k_j=6^j$.
- RND: $k_1=21$, ratios uniform on $[6,7]$, seed 20261209.

Runtime about 4 s.
- (S1) holds for all four up to $J=14$, with $\max_J4(r_J+W)/k_J=0.889,0.954,0.800,0.788$. $C_J/k_J$ decreases
  geometrically.
- *Coverage.* We tested whether $\Lambda_{\le J}+[-W,W]+c\mathbb Z=\mathbb R$ by checking that the maximal gap of
  $\Lambda_{\le J}/c$ mod $1$ is $\le2W/c$. The periods were $160$ log-spaced $c\in[2.05,10^5]$ plus special values.
  - R: all $171$ periods covered, including $c=11/2,11,11/4,22,121/4,1331/8,176$. The level needed never exceeded
    $\log_3c+4.4$.
  - RND: all $160$ covered.
  - P: covered except $c=\theta$ (max gap $0.523>0.385$) and $c=\theta+\frac15=\theta^2/5$ (max gap $0.392>0.371$). The
    second exception is a second "Pisot period": $\beta=5/\theta^2$ has $\|\beta\theta^j\|=\|5\theta^{j-2}\|\to0$.
  - I6: covered except $c=6,36$ (lattice).
- *Pisot bound.* For P at $c=\theta$: $\max_{\lambda\in\Lambda_{\le14}}\|\lambda/c\|=0.238516$, matching the bound $0.2386$ of
  Proposition 4. The uncovered arc has length $\ge0.1378c$.
- *Tails.* $\Lambda_{[4,15]}$ and $\Lambda_{[7,15]}$ for R and RND at $c=3,11,1000$. Max gaps were $1.6$–$6.1\cdot10^{-5}$ with
  $3^{12}$ points, and $3.0$–$5.1\cdot10^{-4}$ with $3^{9}$ points. This is close to the equidistributed value $1/(\#\text{points})$
  times a log factor, consistent with Theorem 1(2) for tails.
- *Equidistribution.* The star discrepancy of $\Lambda_{\le J}/c$ mod $1$ for R and RND decreases from $\approx0.1$ ($J=4$) to
  $\approx10^{-4}$ ($J=14$) at $c=3,5.5,11,1000$. For P at $c=\theta$ it stalls at $0.2615$. For I6 at $c=6$ it is $1$ (all
  points at $0$).

What this does and does not show: it illustrates Theorems 1–3 and Proposition 4 on finite truncations and parameter grids. It
proves nothing beyond them, and it says nothing about Problem 1.

---------------------------------------------------------------------------------------------------------------------------------

## §7. Failed attempts, heuristics, and what remains open

- **Intermediate growth [open; heuristic].** Between Theorem 3 (bounded ratios) and Proposition 5 ($\sum A_jk_j/k_{j+1}<\infty$)
  lies the regime of unbounded ratios with $\sum A_jk_j/k_{j+1}=\infty$, e.g. $k_{j+1}/k_j\approx6j$. There the countability
  argument of Remark 2.2 fails (by Eggleston's theorem the group $\{\beta:\|\beta k_j\|\to0\}$ is uncountable when
  $k_{j+1}/k_j\to\infty$ for integer sequences). (H) then needs a different proof.
  - Heuristic: for random ratios, a fixed summable error profile $(\varepsilon_j)$ supports on average
    $\prod_{j\le J}2\varepsilon_jk_{j+1}/k_j$ admissible integer paths. If $k_{j+1}/k_j=O(j)$, the geometric mean of
    $j\varepsilon_j$ tends to $0$ (since $\frac1J\sum_{j\le J}j\varepsilon_j\to0$), so this tends to $0$.
  - A union bound over profiles diverges, so this is not a proof. Deterministic integer ratios fail (lattice). Growing
    rational ratios $p_j/2$ break the 2-adic argument of Lemma 2.3, since $p_j\varepsilon_j$ need not tend to $0$.
  - Conjecture [conjecture]: for random ratios in $[a_j,a_j+1]$ with $a_j\uparrow\infty$ and $\sum1/a_j=\infty$, (H) holds a.s.
- **Solenoid periodization [failed].**
  - For $\theta=11/2$ the group $11W\mathbb Z[\frac12]$ suggests periodizing over its "2-adic" structure. But the level-$\le J$
    exponentials have period $P_J=2^J/(11W)$, whose dual spacing $11W/2^J$ is $<2W$ for $J\ge3$. The smear then defeats
    Benedicks' argument at every scale beyond the first few.
  - Writing $F(t)=\Phi_t(t,0)$ on $(\mathbb R\times\mathbb Q_2)/\mathbb Z[\frac12]$ turns integer translations into 2-adic
    translations, but only on time scales $\ll1/W$, where the amplitudes are almost constant. No exclusion came out.
- **Extending Corollary 5.5 to all finitely-valued $F$ on one skeleton [not achieved].** This needs ratios $\to\infty$ (for the
  growing separation) together with full periodizations, i.e. the intermediate regime above.
- **Q, Problem 1, Problem 3, M2 [open].** No progress beyond §5.

---------------------------------------------------------------------------------------------------------------------------------

## §8. Openness re-check (2026-12-09)

Searches covered:
- general web search: "Nazarov Olevskii spectrum uniform density zero ... 2026"; "uniform density spectrum finite measure
  support ... December 2026"; "... Nazarov Olevskii question answered";
- an open bibliographic citation index: works citing the Nazarov–Olevskii paper (DOI 10.1007/978-3-319-59078-3_19).

The index lists 6 citing works, the latest from 2024-11 (a generalization of the Beurling–Malliavin majorant theorem). None
answers the uniform-density question. The searches found no work after 2026-12-06 on Q, on Riesz skeletons, or on
Problem 2. One related 2026 preprint (arXiv 2609.20805, on universal completeness of exponentials in $L^p(S)$ for $|S|<1$)
concerns uniqueness sets of positive density. It does not bear on Q. **Status of Q: open.**

The Diophantine ingredients are classical:
- the Pisot–Hardy theorem (statement re-checked);
- Eggleston's theorem (Proc. London Math. Soc. 1952, Theorem 16; real-sequence form noted by H. Weber);
- Weyl's criterion;
- the closed-subgroup structure of $\mathbb T$;
- a Kakeya/Riemann-type greedy subsum argument.

The answer to Problem 2 should be presented as an application of classical facts. As far as the searches show, it is not in
the literature in this form (it concerns a question posed in this project's paper).

---------------------------------------------------------------------------------------------------------------------------------

## §9. Suggested changes to the paper (for the coordinator; not applied)

1. Replace Problem 2 by a theorem. The material is §1–§2 above: Lemma 2.3, the criterion Theorem 2, and Theorem 1(1),(2). In
   compact form it is about one page. Optionally add Theorem 3 (generic) and Proposition 4 (Pisot counterexample) as remarks.
   Draft statement:

```latex
\begin{theorem}\label{thm:dioph}
Let $W>0$, $A\in\N$, and let $\theta=p/q>4A+1$ be rational in lowest terms with $q\ge2$. Let $\Lambda$ be the Riesz
skeleton with $A_j=A$ and $k_j=W\theta^j$. Then $\Lambda$ satisfies \textup{(S1)} and \textup{(S2)}, and for every $c>0$,
every $\eps>0$ and every $N\ge1$,
\[
\Lambda_{\ge N}+(-\eps,\eps)+c\Z=\R,\qquad \Lambda_{\ge N}=\Bigl\{\sum_{j\ge N}m_jk_j:\ |m_j|\le A,\ m\text{ finitely supported}\Bigr\}.
\]
In particular $\Lambda+[-W,W]+c\Z=\R$ for every $c>0$. The same holds for $k_j=W\theta^j$ with any $\theta>4A+1$ that
is not a Pisot number, and, almost surely, for $k_{j+1}=\rho_jk_j$ with independent $\rho_j$ uniform on $[a,a+1]$, $a>4A+1$.
\end{theorem}
```

2. Scope sentences to revise.
   - Abstract: "we do not know whether any of them has the first property". Replace with "such skeletons exist, e.g.
     $k_j=W(11/2)^j$".
   - §1.4: replace "no such Riesz skeleton is known: we do not prove that such Riesz skeletons ... exist, although we expect
     that they do; see Problem 2" with a pointer to the new theorem.
   - The paragraph after Corollary 5.3: "no such Riesz skeleton is known".
   - The first item of §8: "no such Riesz skeleton is known (Problem 2)".
   - The paragraph after Problem 2: "We expect a positive answer ... but we have not proved this".
3. Optionally state Problem 1 for the explicit skeleton (Problem 1$'$ above). Add Propositions 5 and 7 as remarks, with the
   growth threshold and product-type exclusion. Proposition 5 contains Corollary 3.6(b).

---------------------------------------------------------------------------------------------------------------------------------

## §10. Claims ledger

| # | Claim | Label |
|---|---|---|
| 1 | Theorem 2: (H) ⟹ $\alpha\Lambda_{\ge N}$ dense mod 1 for all $\alpha\ne0$, $N$; any Riesz skeleton | [proved] |
| 2 | Corollary 2.1: two-sided density; (A2) holds for every point | [proved] |
| 3 | Remark 2.2: bounded ratios ⟹ $\{\beta:\|\beta k_j\|\to0\}$ countable (Eggleston) | [proved] sketch + cited |
| 4 | Remark 2.5: (H) necessary for the tail statement (bounded $A_j$) | [proved] |
| 5 | Lemma 2.3: $\|\gamma(p/q)^j\|\to0$, $q\ge2$ ⟹ $\gamma=0$ | [proved] |
| 6 | **Theorem 1: Problem 2 has a positive answer**, $k_j=W(p/q)^j$, $p/q>4A+1$, $q\ge2$; tails, every point, equidistribution | [proved] |
| 7 | Remark 2.4: for $\theta=11/2$ the group is $11W\mathbb Z[\frac12]$ (solenoid dual) | [proved] |
| 8 | Theorem 3: random bounded ratios: (S1), (S2), $\mathbb Q$-independence, (H) a.s. | [proved] |
| 9 | Corollary 4.2: every non-Pisot $\theta>4A+1$ works | [proved], citing Pisot–Hardy |
| 10 | Proposition 4: Pisot $\theta=(5+\sqrt{29})/2$ fails at $c=W\theta$ | [proved] |
| 11 | Integer $\theta$ fails (lattice) | [proved] (trivial) |
| 12 | Proposition 5: $\sum A_jk_j/k_{j+1}<\infty$ ⟹ periodization gap ⟹ no example; contains Cor 3.6(b) | [proved] |
| 13 | Corollary 5.1: on the new skeletons all exclusions of §3 are silent, Prop 7.5 is non-uniform (inapplicable for $\theta<33$); Theorems 1, 2 of the paper apply | [proved] |
| 14 | Cor 5.5/5.6 of the paper on $\Lambda_{(8d-5)/2}$, $\Lambda_{19/2}$ | [proved] (from the paper) |
| 15 | Corollary 5.2: the class of Problem 1 is non-empty; necessary growth $\sum A_jk_j/k_{j+1}=\infty$ | [proved] |
| 16 | Proposition 6: Zak fibres two-sided; counting function $\gtrsim N^s$ on centred windows and $\lesssim N^s$ on all windows, $s=\log(2A+1)/\log\theta$ | [proved] |
| 17 | Proposition 7: product-type $F_J$ with $\sup\|F_J\|<\infty$ converge a.e. to a.e. nonzero limit | [proved] |
| 18 | Numerics §6 | [numerical] |
| 19 | Intermediate regime: (H) a.s. for random ratios $a_j\uparrow\infty$, $\sum1/a_j=\infty$ | [conjecture] (first-moment heuristic) |
| 20 | Solenoid periodization for $\theta=p/q$ | [failed] |
| 21 | Q (main question), Problem 1 (incl. Problem 1$'$), Problem 3, constructor A's M2 | [open] |
| 22 | Openness re-check (no work after 2026-12-06) | checked 2026-12-09 |
