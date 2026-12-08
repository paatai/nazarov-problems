# Hostile audit — packing-cantor-sums (P058-Q4 / N191)

Auditor role: hostile auditor (see `targets/ROLES.md`). Audited versions: `NOTE.md` v1 (2026-12-08) and `constructor_A.md`
as of 2026-12-08 13:13 (code in `code_A/`). `blind_reconstruction.md` and `constructor_B.md` were not read.
Scratch code: `code_hostile/`.

Status: COMPLETE (2026-12-08). Overall verdict: **VALID WITH FIXES** (two one-line hypothesis fixes, in §6 only; no fatal error).
Intended for merging into the hostile-audit part of `AUDIT.md` by the coordinator (this role was told to write only this file).

## Verdict table

| item | verdict | short reason |
|---|---|---|
| Prop 2.1 | VALID | constants checked ($\eta(Q)>\frac14(r/4)^s$, disjoint balls) |
| Prop 3.1 | VALID | Eroğlu Thm 2.13 checked in the source: homogeneous, hull $[0,1]$, orientation preserving; no dimension or irrationality hypothesis; $P^1\le\mathcal L$ |
| Prop 3.2 | VALID | as conditional statement; a self-contained exact-overlap proof is given below and should replace the citation |
| Lemma 4.1 | VALID | Mattila Thm 6.11 (constant 1, Radon $\mu$, any $A$); Fatou, measurability fine |
| Lemma 4.2 | VALID | (4.1) and reverse Fatou checked |
| Theorem A | VALID | Lemmas 5.1–5.3, every constant in (5.1), Tonelli, Fatou, the subcopy inclusion checked; numerics consistent |
| Corollary A | VALID | countable cover; Borel envelope and Tonelli for the pair statement |
| Lemma 6.1 | VALID | exact identity checked; same-sign constant can even be improved |
| Lemma 6.2 | VALID | (a)–(c) checked |
| Prop 6.3 | VALID WITH FIXES | require $k\ge0$ in $N(r)$ ($j=0$, $k=-1$ can occur, e.g. $a=0.1$, $b=0.499$, $r\in[0.208,0.25]$) |
| Prop 6.4 | VALID WITH FIXES | the minimality step needs $\alpha$ irrational: add it (or treat rational $\alpha$ by Prop 3.2 and Lemma 4.1(b)); take $j_1\ge1$ |
| ML / ML-E reduction | VALID | layer cake, Tonelli, Lemma 4.1 both ways |

## Detailed checks

### Prop 2.1 ($P^s_0(C_a+C_b)\le4\cdot8^s$)
- Minimal $n\ge1$ with $a^n\le r/4$ gives $a^n>ar/4$ (for $n=1$ because $r/4<1$; for $n>1$ by minimality). Same for $k$.
- $\eta(Q)=2^{-n-k}=(a^n)^{d_a}(b^k)^{d_b}>a^{d_a}b^{d_b}(r/4)^s=\frac14(r/4)^s$. Checked.
- $\Pi(Q)$ is an interval of length $a^n+b^k\le r/2$ containing $x$, so $\Pi(Q)\subset B(x,r)$. Checked.
- Disjoint balls: $\sum(2r_i)^s=2^s\sum r_i^s\le2^s\cdot4\cdot4^s\sum\nu(B_i)\le4\cdot8^s$. Checked.
- The alternative remark ($P^s(f(A))\le\mathrm{Lip}(f)^sP^s(A)$) is also correct: if $B(f(x_i),r_i)$ are disjoint then
  $B(x_i,r_i/L)$ are disjoint, so $P^s_0(fA)\le L^sP^s_0(A)$, and the cover definition passes this to $P^s$.
- Verdict: VALID.

### Prop 3.1 ($s=1\Rightarrow P^1(C_a+C_b)=0$)
- (i) $P^1_0(F)\le\mathcal L(F)$ for compact $F$: correct (balls with $r_i<\mathrm{dist}(F,U^c)$ lie in $U$).
- (ii) $\mathcal L=\mathcal H^1$ on $\mathbb R$ with the normalisation $\sum\mathrm{diam}$: correct.
- (iii) Checked in the arXiv source of math/0610891 (v1, file `art1-4.tex`, downloaded to /tmp only). The preamble declares
  `\newtheorem{theorem}{Theorem}[section]` with lemma/proposition/corollary sharing the counter, so the numbering is: Thm 2.1
  (Main1), Lemmas 2.2–2.6, Cor 2.7, Lemma 2.8 (doubling), Lemma 2.9, Prop 2.10 (upper density $=\infty$ $\nu$-a.e.), Cor 2.11,
  Lemma 2.12 (converse), **Thm 2.13** (homogeneous sets), Thm 2.14, Thm 2.15. Thm 2.13 verbatim: "Let $C_\lambda$ and
  $C_\gamma$ be two homogeneous Cantor sets in the real line with closed convex hull $[0,1]$. Assume that the maps of the
  iterated function systems defining these sets are orientation preserving. If $d_\lambda$ and $d_\gamma$ are the similarity
  dimensions ..., then $\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$." No dimension hypothesis, no irrationality
  hypothesis. $C_a,C_b$ qualify (maps $ax$, $ax+1-a$; similarity dimension $=d_a$).
- Hidden hypotheses checked: (a) the proof needs, for every $\epsilon$, $n,m$ with $|1-\lambda^n/\gamma^m|<\epsilon$: true
  for irrational $\theta$ (density) and for rational $\theta$ (exact equality, distance $0$). (b) Lemma 2.5 (the Feller
  renewal-type lemma) treats both the non-arithmetic and the arithmetic case of $S=\{\log\lambda_i,-\log\gamma_j\}$, so
  rational $\theta$ is covered. (c) Distinct relatively close squares have disjoint cylinders for small $\epsilon$ (a proper
  prefix changes the ratio by a factor $\le\lambda_{\max}<1$). (d) Cor 2.11 includes the proof that
  $\mathcal H^{s}|_{C_\lambda+C_\gamma}\ll\nu$, so "upper density $=\infty$ $\nu$-a.e." gives $\mathcal H^s$ of the whole sum
  $=0$, not only of a $\nu$-full subset. (e) The Rogers–Taylor density theorem holds for every $s\ge0$, so $s=1$ is fine.
- Verdict: VALID (conditional only on the published Eroğlu theorem, whose hypotheses are met).

### Prop 3.2 (rational ratio $\Rightarrow P^s=0$)
- Self-similarity of $K$ with ratio $\rho=a^p=b^q$: checked ($f_{a,u}(x)=\rho x+x_u$ for $|u|=p$).
- Falconer, Proc. AMS 106 (1989) / Falconer, *Techniques*, Thm 3.2 (implicit theorem): any attractor of an IFS of
  similarities satisfies $\dim_H=\underline{\dim}_B=\overline{\dim}_B$ (the cylinder maps embed $F$ into small balls), with no
  separation hypothesis. So $\dim_PK=\dim_HK$. NPS (main.tex 310–313) quote $\dim_H(C_a+C_b)<d_a+d_b$ for rational $\theta$
  and $s\le1$, citing Peres–Shmerkin.
- Independent self-contained check (recommended as the written proof): the words $u=1^p,v=0^q$ and $u'=0^p,v'=1^q$ give
  $x_u+y_v=1-\rho=x_{u'}+y_{v'}$, an exact coincidence of two of the $2^{p+q}$ maps. Hence $K$ is the attractor of at most
  $2^{p+q}-1$ maps of ratio $\rho$, so $\overline{\dim}_BK\le\log(2^{p+q}-1)/\log(1/\rho)<(p+q)\log2/\log(1/\rho)=s$, and
  $P^s(K)\le P^s_0(K)=0$. This needs neither Peres–Shmerkin nor Falconer, nor $s\le1$.
- Verdict: VALID.

### Lemma 4.1 (correlation-integral criterion)
- Density theorem: Mattila, *Geometry of sets and measures*, Thm 6.11: for Radon $\mu$, any $A$, $0<\lambda<\infty$:
  $\Theta^s_*(\mu,\cdot)\le\lambda$ on $A\Rightarrow\mu(A)\le\lambda P^s(A)$; $\ge\lambda$ on $A\Rightarrow\mu(A)\ge\lambda P^s(A)$,
  with $\Theta^s_*(\mu,x)=\liminf(2r)^{-s}\mu(B(x,r))$. I re-derived both parts (Vitali covering for (1); an open set
  $U\supset A$ and an increasing exhaustion for (2)); constant $1$ in the normalisation of NOTE §2.2. The NOTE only uses
  "some $c>0$". Hypotheses: Radon (finite Borel on $\mathbb R$ suffices), arbitrary $A$. Fine.
- Fatou step, upper semicontinuity of $x\mapsto\nu(B(x,r))$ (closed balls), right-continuity in $r$ (so the liminf can be
  taken over rational $r$, hence $\Theta^s_*$ is Borel): all correct.
- (b): $P^s(\operatorname{supp}\nu)=0\Rightarrow\nu(A_L)=0$ for all $L\Rightarrow\Theta^s_*=\infty$ a.e. $\Rightarrow$ Fatou along
  any sequence. Correct.
- Remark (not needed, but confirms consistency): $P^s|_K\le c\,\nu$ (Lipschitz image of the Ahlfors-regular $E$), so
  $P^s(K)>0$ iff $\Theta^s_*(\nu,\cdot)<\infty$ on a set of positive $\nu$-measure; (a) and (b) are the two halves of this.
- Verdict: VALID.

### Lemma 4.2 (overlap counts)
- $b^{k(n)}\in(ba^n,a^n]$, masses in $(\frac12a^{ns},a^{ns}]$, $\operatorname{diam}\Pi Q\le2a^n$: checked.
- (4.1): upper bound counts rectangles whose (full) projection meets $B(\Pi p,a^n)$; lower bound uses that those rectangles
  project into $B(\Pi p,3a^n)$ and are disjoint on $E$ (strong separation). Checked.
- Reverse Fatou $\eta(\limsup\{M_n\le L\})\ge\limsup\eta(M_n\le L)$ (finite measure), then
  $\Theta^s_*\le2^{-s}L$ on the projection of that event, then density theorem. Checked. $M_n$ is Borel (finitely many
  rectangles, each condition is closed in $p$).
- Verdict: VALID.

### Theorem A (§5): (5.1) and the passage to a.e. $b$
Setting: $a\in(0,1/2)$, $I=[b_1,b_2]$, $\sigma_+=d_a+d_{b_2}<1$, $c_1=1-2b_2$, integer $m\ge4/c_1$, $\nu_b=\mu_a*(\mu_b\circ S_{b^m}^{-1})$.
- (F1)–(F3) re-derived. $h_b=(1-b)S(b)$ with $S=\varepsilon'_K+\sum_{i\ge1}\varepsilon'_{K+i}b^i$, $|S|\le1/(1-b)$, $|S'|\le1/(1-b)^2$, so
  $1-2b\le|h_b|\le1$ and $|\partial_bh_b|=|-S+(1-b)S'|\le2/(1-b)$. Termwise differentiation: uniform convergence on $[0,\beta]$, $\beta<1$.
- Lemma 5.1. $\varphi'=b^{m+K-1}[(m+K)h_b+b\,\partial_bh_b]$. Since $(m+K)|h_b|\ge(m+K)c_1\ge4>2\ge b|\partial_bh_b|$, the bracket has the
  sign of $h_b$ (constant on $I$: continuous, never $0$) and modulus $\ge(m+K)c_1/2$. Also $b^{m+K-1}\ge|b^mB_b|/b\ge2|b^mB_b|$. Checked.
  This is the only place where $m\ge4/c_1$ is used. Remark 5.4(1) (failure at $m=0$, $\varepsilon'\equiv1$) confirmed.
  Numerics (`code_hostile/lemma51_check.py`, `out_lemma51.txt`): the scale-free ratio
  $|\varphi'|/(c_1(m+K)|b^mB_b|)=|(m+K)h_b+b\,\partial_bh_b|/(b\,c_1(m+K)|h_b|)$ over random and adversarial digit strings (alternating,
  long runs, constant tails) on five intervals, including $I=[0.001,0.499]$ ($c_1=0.002$, $m=2000$): minimum $7.0$ (claim $\ge1$),
  no sign change of $\varphi'$.
- Lemma 5.2. $S$ is a closed interval (continuity and monotonicity). On $S$: $|A|/2\le|b^mB_b|\le3|A|/2$. The mean value theorem with a
  point of $S$ gives $|S|\le4r/(c_1(m+K)|A|)$, and $c_1b^{m+K}\le|b^mB_b|\le b^{m+K}$ gives $S\subseteq T_K(A)$. Checked.
  Numerics (`transv_check.py`, `out_transv.txt`, about 34,000 cases on three intervals): $\max|S|/\text{bound}=0.071$, no
  $T_K$ violation, $S$ always contiguous. (The "nonmonotone" flags on $[0.02,0.25]$ are float rounding of $A+b^{m+K}h_b$ when
  $b^{m+K}\approx10^{-14}$ and $|A|=O(1)$; the scale-free check above has no such issue.)
- Lemma 5.3. $T_k(A)\ne\emptyset$ forces $N=m+k\in[N_0,N_1]$; at most $N_1-N_0+1$ integers, each term $\le1/N_0$. Case 1 uses
  $\log C_3>0$ ($C_3=3/(2c_1)>1$); case 2 is direct. Checked. Numerics: maxima over $|A|\in[10^{-300},1]$ of the sum are
  $0.57,0.40,0.15,1.71$ against $C_4=1.72,1.50,1.16,5.27$.
- Proof of (5.1).
  - Tonelli: $(b,\varepsilon,\varepsilon')\mapsto A+b^mB_b$ is continuous in $b$ and measurable in the digits, hence jointly Borel; the
    integrand is nonnegative. Checked.
  - $\Phi_1$: the event lies in $\{|A|<2r\}\cap\{c_1b^{m+K}<3r\}$, which are independent for fixed $b$; (F2); both bases $\ge1$ and
    both exponents $\le1$; $b^m\ge b_1^m$. So $\Phi_1\le6|I|/((1-2a)c_1b_1^m)$. Checked.
  - $\Phi_2$: condition on $\varepsilon$ and on $K=k$ (independent of $\varepsilon$, probability $2^{-k-1}$); Lemma 5.2 holds for
    every continuation of $\varepsilon'$. On $T_k(A)$: $2^{-k}r^{-s(b)}=r^{-d_a}(b^k/r)^{d_b}$ and $b^k\le C_2|A|$, and
    $(b^k/r)^{d_b}\le(C_2|A|/r)^{d_+}$ in both cases $b^k\le r$ and $b^k>r$, because $C_2|A|/r\ge2C_2\ge1$. With Lemma 5.3 this gives
    $\le\frac{2C_2^{d_+}C_4}{c_1}(r/|A|)^{1-d_+}r^{-d_a}$. Checked.
  - Average over $\varepsilon$: on $\{J=j,|A|\ge2r\}$, $j\le j_r$ and $|A|\ge(1-2a)a^j$; $(1-2a)^{-(1-d_+)}\le(1-2a)^{-1}$;
    $2^{-j}(r/a^j)^{1-d_+}=r^{1-d_+}q^j$ with $q=a^{-(1-\sigma_+)}>1$; $\sum_{j\le j_r}q^j\le q^{j_r}/(1-a^{1-\sigma_+})$;
    $q^{j_r}\le(2r)^{-(1-\sigma_+)}$; $r^{1-d_+}(2r)^{-(1-\sigma_+)}=2^{-(1-\sigma_+)}r^{d_a}\le r^{d_a}$. $j_r\ge0$ exists because
    $r\le1/2$. Checked; $C_A$ as stated is correct (not optimised). $\sigma_+<1$ is used only here. For $\sigma_+\ge1$ the factor $q\le1$,
    and the bound becomes $r^{1-\sigma_+}$ (times $\log(1/r)$ when $\sigma_+=1$), which is unbounded. This is consistent with
    $P^s\equiv0$ on $\mathbb R$ for $s>1$ and with Prop 3.1 at $s=1$.
- §5.4. $F_i$ Borel (Tonelli). Fatou gives $\int_I\liminf_iF_i\le C_A$, so $\liminf_iF_i(b)<\infty$ a.e.; along a subsequence the
  values are bounded, which is exactly the hypothesis of Lemma 4.1(a) as stated ($\sup$ along a sequence $r_i\downarrow0$).
  $\operatorname{supp}\nu_b=C_a+b^mC_b$ (support of a convolution of compactly supported measures); $b^mC_b=f_{b,0}^{\circ m}(C_b)\subseteq C_b$;
  $P^s$ is monotone. Checked.
- Quantifiers: the null set depends on $a$, $I$, $m$; only countably many $I$ are needed; no uniformity in $a$ is claimed.
  Irrationality is not used, which is consistent: rational $\theta$ gives a countable set of $b$.
- Numerical sanity check of (5.1) (`phi_check.py`, `phi_deep.py`; independent code). Exact pruned enumeration of
  $P(|A+\lambda B|\le r)$ with rigorous sandwich bounds from the tail $a^j+\lambda b^k$. Cross-check against `code_A/out_bb_irr1.txt`
  ($a=0.1$, $b=0.13$, $\lambda=1$, $r=10^{-n}$, $n=1..11$): agreement within the sandwich (`out_crosscheck.txt`). Then $a=0.1$,
  $I=[0.1,0.2]$, $m=7$ (so $C_A=1.25\cdot10^7$), $b$-average of $E_b(r)=r^{-s(b)}C_{\nu_b}(r)$ over 200 and 400 random $b$:
  $5.5$ ($r=10^{-2}$), $30$ ($10^{-4}$), $92$ ($10^{-6}$), $103$ ($10^{-8}$), $106$ ($10^{-10}$), $107.3$ ($10^{-11}$, $10^{-12}$,
  $10^{-13}$). So $\Phi(r)\approx|I|\cdot107\approx11$, flat over the last three decades and far below $C_A$. The growth phase ends at
  $r\approx b^m$, as the proof predicts. The largest single values (up to $190$) occur at $b\approx0.101$, next to the resonant endpoint
  $b=a$ ($\theta=1$). Float64; relative error of the enumeration $\lesssim10^{-3}$ at $r=10^{-13}$ (`out_theoremA.txt`,
  `out_theoremA_deep.txt`). Evidence only.
- Verdict: VALID.

### Corollary A
- (i) Countable cover of $(0,b^*(a))$ by intervals $[b_1,b_2]$ with $b_1>0$ and $d_a+d_{b_2}<1$ ($b\mapsto d_b$ is increasing).
  $b^*(a)=2^{-1/(1-d_a)}<1/2$ is correct. Checked.
- (ii) $(a,b)\mapsto\liminf_iC_{\nu^{(m)}_{a,b}}(r_i)r_i^{-s(a,b)}$ is Borel (Tonelli; the integrand is continuous in $(a,b)$). The bad
  set is contained in the Borel set $Z'$ where this is $\infty$ for every $m$, because a finite value for one $m$ gives
  $P^s(C_a+b^mC_b)>0$. Every $a$-section of $Z'$ is null by (i), so $Z'$ is null by Tonelli. Completeness of Lebesgue measure handles
  the possibly non-Borel bad set. Checked.
- (iii) All of §5 is symmetric in $(a,b)$, using $a^mC_a\subseteq C_a$. Checked.
- Verdict: VALID.

### Lemma 6.1 (exact decomposition)
- Partition by $J=j$, $K=k$, $\varepsilon_J=\sigma$, $\varepsilon'_K=\sigma'$: probability $2^{-j-1}\cdot\frac12\cdot2^{-k-1}\cdot\frac12=2^{-j-k}/16$;
  $A_1,B_1$ are independent of the event and of each other, distributed as $A,B$. Checked.
- Same sign: $|A+B|=|A|+|B|$ forces $(1-2a)a^J\le r$ and $(1-2b)b^K\le r$. (F2) also holds with "$\le$", since
  $P(a^J\le t)=2^{-\lceil x\rceil}$. The bound is $\frac12(r/(1-2a))^{d_a}(r/(1-2b))^{d_b}\le r^s/(2(1-2a)(1-2b))$, which is better
  than the stated $2r^s/((1-2a)(1-2b))$; the stated $C_R$ stays valid.
- Opposite sign: for $\sigma=+1$, $A+B=a^j(\tilde X-\lambda_{jk}\tilde Y)$; for $\sigma=-1$ the mirrored expression has the same law
  under $(A_1,B_1)\mapsto(-A_1,-B_1)$. Two sign choices give $2^{-j-k-3}$. Terms with $a^j<2r$: $(1-2b)b^k\le|B|\le|A|+r<3r$, total
  $\le\frac12(2r)^{d_a}(3r/(1-2b))^{d_b}\le3r^s/(1-2b)$. Checked.
- $2^{-j-k}=(a^j)^s\lambda_{jk}^{d_b}$, the support of $\Gamma(\lambda,\cdot)$, and the count of contributing $k$: checked.
- Index set: for $r=a^n$, $\{j:a^j\ge2a^n\}=\{j\le n-1\}$ because $1/a>2$. So ML is literally the sum in Lemma 6.1.
- Verdict: VALID.

### Lemma 6.2
- (a) Tonelli and $\operatorname{Leb}\{\lambda>0:|\tilde X-\lambda\tilde Y|\le\rho\}\le2\rho/\tilde Y\le2\rho/(1-2b)$. Checked.
- (b) $\tilde X-\lambda\tilde Y=(1-b)(\lambda_*-\lambda)+aA_1+\lambda bB_1$; $\lambda_*\in(1/2,2)$; $\lambda\in[1/4,9/4]$;
  $P(|A_1|\le t)\ge P(a^J\le t)\ge t^{d_a}/2$ for $t\le1$; $\rho/(4a)\le1$ and $\rho/(4\lambda b)\le1$; $a^{-d_a}=2$,
  $4^{-d_a}\ge1/4$, $(4\lambda)^{-d_b}\ge1/9$. So $g\ge1/36$. Checked.
- (c) Rescaling by $a$. Checked.
- Verdict: VALID.

### Proposition 6.3
- The proof uses Lemma 6.1, whose inner sum runs over $k\ge0$, but $N(r)$ allows any integer $k$. For $j\ge1$ this is harmless:
  $k\le-1$ gives $\lambda_{jk}\ge1/(ab)>4$, outside $[1/4,9/4]$. For $j=0$ it is not. Example: $a=0.1$, $b=0.499$. Then
  $\lambda_*=1.7964$, $\lambda_{0,-1}=1/b=2.0040$, difference $0.2076$, while $r/(2(1-b))=r/1.002$ and $\rho_*=1/4$. So for
  $r\in[0.208,0.25]$ the index $j=0$ is counted through $k=-1$, a term absent from Lemma 6.1.
- Fix: require $k\ge0$ in the definition of $N(r)$ (equivalently, for the stated range, $j\ge1$ or $k\ge0$). With the fix the proof is
  complete: each counted $j$ contributes at least $\frac18\cdot\frac14\cdot\frac1{36}$.
- Verdict: VALID WITH FIXES (the one-condition fix above).

### Proposition 6.4
- Approximation: for the nearest integer $k$, $|\log\lambda_{jk}-\log\lambda_*|=\ell_b\|j\alpha-x_*\|$. For $t\le1/2$,
  $\lambda_*(e^t-1)\le2\cdot1.65\,t\le4t$, and $4\cdot\rho/8\le\rho/(2(1-b))$. Checked.
- Choice of $q$: $\beta(\alpha)=\infty$ gives infinitely many $q$ with $\|q\alpha\|\le e^{-2I\ell_aq}$, and the second condition holds
  for all large $q$. Checked.
- Choice of $j_1$ "by minimality of the rotation" needs $\alpha$ irrational. The hypothesis $\beta(\alpha)=\infty$ also holds for
  rational $\alpha$ (then $\|q\alpha\|=0$ for some $q$), where the orbit is finite and this step fails as written. The conclusion is
  still true for rational $\alpha$: $P^s=0$ by Prop 3.2, so $E(r)\to\infty$ by Lemma 4.1(b). The proof does not say so.
- Fix: state "$\alpha$ irrational with $\beta(\alpha)=\infty$" (or add the one-line rational case), and take $j_1\ge1$ (possible,
  since infinitely many $j$ satisfy the approximation). Then $k\ge0$ holds automatically and the Prop 6.3 issue does not arise.
- Rest of the proof: $\|j^{(i)}\alpha-x_*\|\le(I+1)e^{-2I\ell_aq}$; $\rho_i\ge a^{n_0}e^{-I\ell_aq}$; $\rho_i\le a^{n_0}\le\rho_*$;
  $a^{j^{(i)}}\ge a^{-n_0}a^n\ge2a^n$; the $I+1$ indices are distinct. Checked.
- The remarks after 6.4 are correct. The "dense $G_\delta$, Lebesgue-null" claim is standard for $\alpha$ and transfers to $\theta=1/\alpha$.
  An exact corner coincidence is unique for irrational $\theta$.
- Verdict: VALID WITH FIXES.

### ML / ML-E reduction (§6.4)
- ML $\iff\liminf_nE(a^n)<\infty$, by Lemma 6.1 ($0\le R\le C_R$) and the index-set identity above. ML $\Rightarrow P^s(K)>0$ by
  Lemma 4.1(a) along a subsequence of $a^n$. Checked.
- Layer cake: $\int_\delta^\infty st^{-s-1}\mathbf 1\{d\le t\}dt=\max(d,\delta)^{-s}$; Tonelli gives $I_s^{(\delta)}=s\int_\delta^\infty E(t)\,dt/t$.
  Checked.
- ML-E $\Rightarrow$ ML: if $E\ge M$ on $(0,t_0]$ then $I_s^{(\delta)}\ge sM\log(t_0/\delta)$, so $O(\log1/\delta)$ forces
  $\liminf_{t\to0}E(t)<\infty$. The transfer to the sequence $a^n$ uses $E(a^{n+1})\le a^{-s}E(t)$ for $t\in[a^{n+1},a^n]$; the write-up
  skips this line, which is harmless.
- Converse ($P^s(K)=0\Rightarrow$ ML-E fails): Lemma 4.1(b). Checked.
- Averaged form for Theorem A: $\int_II^{(\delta)}_{s(b)}(\nu_b)\,db\le2|I|+C_A\log\frac1{2\delta}$ for $\delta\le1/2$. Split at
  $t=1/2$: there $E_b(t)\le t^{-s}$ and $s\int_{1/2}^\infty t^{-s-1}dt=2^s\le2$; below, $s(b)\le1$ and (5.1). Checked.
- Badly approximable remark ($N(a^n)=O(1+\log^*n)$): $|\log x-\log y|\le4|x-y|$ for $x,y\ge1/4$, $C_7=2/(\ell_b(1-b))$, and the
  recursion $d_{i+1}\ge d_i+(c_\alpha/2C_7)a^{-d_i}$ all check. As the constructor says, this does not prove ML.
- ML and ML-E themselves are open and correctly tagged as open.
- Verdict: VALID (the reduction and the stated implications).

### Other remarks (not on the verdict list; all minor)
1. NOTE F3 and constructor_A Remark 5.4(3) say the bad set $\{\lambda:P^s(C_a+\lambda C_b)=0\}$ is invariant under $\lambda\mapsto\lambda a^nb^m$
   for all $n,m\in\mathbb Z$, citing $C_a+\lambda a^nb^{-m}C_b\supseteq a^n(C_a+\lambda C_b)$ ($n,m\ge0$). The claim is true, but that inclusion only
   shows that the good set is closed under $\lambda\mapsto\lambda a^nb^{-m}$ with $n,m\ge0$, a semigroup. The reverse directions need one more
   sentence. $C_a=aC_a\cup(aC_a+1-a)$, so $P^s(C_a+\lambda C_b)>0$ forces $P^s(aC_a+\lambda C_b)>0$, i.e. $\lambda/a$ is good. Likewise
   $C_b=bC_b\cup(bC_b+1-b)$ shows $\lambda b$ is good. Add this.
2. constructor_A §3.1 Remark: "the packing question as printed ('$d_a+d_b\le1$')". In `main.tex` lines 1110–1118 the "$\le1$" belongs to
   the sentence quoting Eroğlu; the packing sentence has no dimension restriction ("...when $\log b/\log a$ is irrational (it is easy
   to see that it is finite)"). The substance is right: for $s=1$ the answer is negative by Prop 3.1, and for $s>1$ it is trivially
   negative. Cosmetic.
3. NOTE §3.4 and L7: the PSS details (thesis theorem numbers, the transversal one-parameter version with $\sigma(\lambda)$) remain
   second-hand. PSS 2000 is closed access and the thesis is behind a bot challenge. Theorem A does not depend on them: its proof is
   self-contained apart from the density theorem.
4. Attribution: the mechanism of Theorem A (restriction to a cylinder to get transversality for every digit pair, then Fatou on lower
   densities) is Peres–Solomyak, Trans. AMS 350 (1998), Lemmas 2.2–2.3 and the proof of Thm 2.1. Cite it in Remark 5.4(4) next to PSS 2000.
5. Add Orponen, Nonlinearity 26 (2013) 2929–2934 to NOTE §3. It gives a self-similar $K\subset\mathbb R$ with $\dim_HK=s<1$ and $P^s(K)=0$,
   caused by super-Liouville near-overlaps. With Prop 6.4 this is evidence that S1 ("every irrational $\theta$") may fail for suitably
   Liouville $\theta$. The NOTE should present S1 as open with evidence on both sides and name the Diophantine case (S3) as the
   realistic target.
6. Prop 3.2: replace the conditional citation by the two-line exact-overlap proof in the Prop 3.2 section above. It is valid for all $s$,
   and L4 can then be tagged [proved].
7. Constructor numerics (L9): spot-checked only. My independent enumeration reproduces `code_A/out_bb_irr1.txt`; the rest was not re-run.

### Overall verdict
VALID WITH FIXES. No fatal error found. Ten items are VALID: Props 2.1, 3.1, 3.2, Lemmas 4.1, 4.2, Theorem A, Corollary A,
Lemmas 6.1, 6.2, and the ML/ML-E reduction. Two are VALID WITH FIXES, each needing one added hypothesis: Prop 6.3 (require $k\ge0$ in
$N(r)$) and Prop 6.4 (state $\alpha$ irrational, or add the rational case via Prop 3.2 and Lemma 4.1(b); take $j_1\ge1$).
The headline new result, Theorem A / Corollary A (for every $a$ and a.e. $b$ with $d_a+d_b<1$, $P^{d_a+d_b}(C_a+C_b)>0$; hence for
a.e. pair), survived a line-by-line check of every constant, measurability step and quantifier, plus numerics. The target question
for a fixed irrational pair (S1) remains open, and neither file claims otherwise.

### Novelty verdict per headline claim
| claim | novelty verdict |
|---|---|
| Prop 2.1 (finiteness) | KNOWN / easy: the source itself says "it is easy to see that it is finite"; standard Lipschitz-image argument |
| Prop 3.1 ($s=1\Rightarrow P^1=0$) | immediate from Eroğlu 2007 Thm 2.13 and $P^1\le\mathcal L$ on compact sets; not stated explicitly in the literature found, but folklore-level |
| Prop 3.2 (rational $\theta\Rightarrow P^s=0$) | KNOWN / standard (exact overlaps give a dimension drop) |
| Lemmas 4.1, 4.2 | KNOWN / standard (density theorem plus Fatou, as in Peres–Solomyak 1998 and PSS 2000) |
| Theorem A, Corollary A | NEW AS FAR AS WE CAN TELL: no prior statement for packing measure of $C_a+C_b$ (or of $\mu_a*\mu_b$) for a.e. parameter at $\lambda=1$. The method is a routine combination of Peres–Solomyak 1998 and PSS 2000; the only step not literally there is the sharp handling of the exponent $s(b)$ (localisation to $T_k(A)$, $2^{-k}=b^{kd_b}$, Lemma 5.3) |
| Lemmas 6.1, 6.2, Props 6.3, 6.4 | NEW AS FAR AS WE CAN TELL, elementary. Prop 6.4 is the analogue, for $C_a+C_b$, of the Liouville obstruction in Orponen 2013 (weaker: only $\sup_nE(a^n)=\infty$, not $\liminf$) |
| ML / ML-E reduction | NEW AS FAR AS WE CAN TELL, elementary reformulation; ML and ML-E are open |

## Literature / novelty searches (recorded 2026-12-08)

Searches done:
1. OpenAlex `filter=cites:W2140035157` (NPS 2012, DOI 10.1007/s11856-011-0164-8): 31 citing works, titles all read. None
   concerns packing measure of $C_a+C_b$ or of $\mu_a*\mu_b$-type sums. Closest: dimension/absolute-continuity papers
   (Hochman–Shmerkin 2012, Shmerkin–Solomyak 2016, Shmerkin 2019, Takahashi 2019 "Sums of two homogeneous Cantor sets",
   2026 preprints on absolutely continuous convolutions/projections) — none about packing measure.
2. OpenAlex `filter=cites:W2593801860` (Eroğlu 2007): 21 citing works. Relevant ones opened:
   - Pourbarat, arXiv:1306.5880 ("Measure theoretic structure of the sum of two affine Cantor sets"): Hausdorff measure only
     ($\mathcal H^s(K+K')<\infty$; $\mathcal H^s=0$ for a.e. pair in a thickness region). `grep packing` on the source: no hits.
   - Liang, arXiv:2609.04684 (2026, Hausdorff measure of projections of the four-corner set): Hausdorff measure only;
     packing appears only in the bibliography (PSS).
3. OpenAlex `filter=cites:W2048678421` (Peres–Simon–Solomyak 2000): 40 citing works, titles read. Relevant:
   - Orponen, Nonlinearity 26 (2013), arXiv:1212.4813, "On the packing measure of self-similar sets": a self-similar set
     $K\subset\mathbb R$ (three maps of ratio $1/4$, translation $u=\sum_j4^{-\lambda_j}$, $\lambda_j\approx3^{3^j}$) with
     $\dim_HK=s\in(0,1)$ and $P^s(K)=0$, via $\Theta^s_*(\mu,x)=\infty$ $\mu$-a.e. caused by tower-type (super-Liouville)
     near-overlaps; answers Peres–Solomyak's Question 2.3 (whether all self-similar sets with $\dim_H=s<1$ have $P^s>0$)
     negatively. **Not cited in NOTE/constructor_A; it is the closest known analogue of Prop 6.4 and is evidence that the
     "every irrational $\theta$" reading (S1) may be false for suitably Liouville $\theta$.**
   - Solomyak, "Notes on the transversality method for IFS — a survey", Math. Comput. Appl. 28 (2023) 65 (open access, read):
     describes PSS 2000 as proving, for transversal families of *homogeneous self-similar IFS* in the subcritical region,
     that the attractor has positive finite packing measure for a.e. parameter. Nothing on sums $K+\Lambda_\lambda$.
   - Orponen, arXiv:1204.2121 (packing dimension of exceptional projections) and Shmerkin's projections survey
     arXiv:1501.00875 (`grep packing`: only packing *dimension*): not about packing measure of sums.
4. Peres–Solomyak, Trans. AMS 350 (1998) "Self-similar measures and intersections of Cantor sets" (full text read via the
   DOI page): Thm 1.1 ($\dim_H(K+C_\lambda)=\dim K+\dim C_\lambda$ / positive Lebesgue measure for a.e. $\lambda$) and
   Thm 2.1. Their proof restricts $\mu$ to a cylinder $W$ of order $N_I$ (support $K+\Pi_\lambda(W)\subset K+C_\lambda$),
   proves $|\phi'_{\omega,\tau}|\ge\frac12k\delta_I\lambda^{k-1}$ for $|\omega\wedge\tau|=k\ge N_I$ (Lemma 2.2) and
   $\mathcal L\{\lambda:|y-z+\phi_{\omega,\tau}(\lambda)|\le r\}\le C\min(1,r\lambda_0^{-k})$ (Lemma 2.3), and for $s=1$
   uses Fatou on the lower density exactly as in Lemma 4.1/§5.4. **The constructor's subcopy trick $C_a+b^mC_b$ and
   Lemmas 5.1–5.2 are this device (cylinder $[0^m]$ of $C_b$).** No packing-measure statement there.
5. arXiv API searches: `ti:"positive packing measure"`; `abs:"packing measure" AND abs:Cantor` (7 hits: exact packing
   measure of single Cantor sets — Qiu 2012, Zuberman, Llorente–Mera–Morán, etc.); `abs:"packing measure" AND
   abs:projections` (0); `abs:"packing measure" AND abs:transversality` (1, solenoids); `abs:"packing measure" AND
   abs:"arithmetic sum"` (0).
6. Web searches: PSS 2000 abstract/review (zbMATH-type review on the MaRDI portal: "general complement to Marstrand's
   projection theorem, relating the Hausdorff measure of an arbitrary Borel set to the packing measure of its projections";
   explicit parameters were then unsolved); "packing measure" + "arithmetic sum" + Cantor; NPS question + packing.
   No paper answering or partially answering the NPS packing question was found. The 2013 Oulu thesis exposition of PSS
   is behind a bot challenge and could not be read (the NOTE's second-hand claims from it remain second-hand).
7. PSS 2000 full text: closed access (the publisher PDF link returns an HTML page; OpenAlex `oa_status: closed`). Orponen 2013's
   introduction (read) describes the PSS theorem as: almost every set in certain natural families of self-similar sets has zero
   Hausdorff and positive finite packing measure in its dimension. Together with the projection theorem in the review, this is
   consistent with the NOTE's reading. Nothing indicates a statement for $\lambda=1$ with varying contraction ratio. Peres–Solomyak's
   problem list ("Problems on self-similar sets and self-affine sets: an update", 2000; preview only): Question 2.3 asks whether every
   self-similar set with $\dim_H=s<1$ has $P^s>0$; Orponen 2013 answered it negatively.
8. OpenAlex title searches ("packing measure self-similar overlaps", "packing measure self-similar sets density", "packing measure
   arithmetic sum Cantor", "packing measure projections self-similar"; top 25 each read). Checked the works named in the task:
   Olsen 2008 (density theorems for Hausdorff and packing measures of self-similar sets, single sets), Feng 2003 (exact packing
   measure of linear Cantor sets), García–Zuberman 2011 (central Cantor sets), Qiu 2014 (exact measures of Cantor sets with overlaps
   under the generalized finite type condition), Morán, Llorente–Mera–Morán (computability). All concern a single self-similar set.
   Abstracts opened for the nearest topics:
   - Orponen 2015 (J. Fractal Geom.): packing measure of slices of planar self-similar sets with $s>1$.
   - Rapaport 2016 (J. Fractal Geom.): Hausdorff and packing measures of slices $K\cap V$ for $s>m$, including $K=C_a\times C_b$ with
     $d_a+d_b>1$. This is the supercritical slice problem, not projections or sums with $s<1$.
   - Farkas (2015 thesis; Israel J. Math. 2016): Hausdorff measure only.
   - Zindulka 2013: packing measures of Cartesian products.
   None concerns the packing measure of $C_a+C_b$ or of projections at dimension $s<1$ beyond PSS 2000. For the "Wu" item in the task,
   OpenAlex queries "Wu packing measure self-similar set", "Wu exact packing measure Cantor" and "packing measure Moran set Wu" (top 15
   each) gave only single-set or Moran-set results (e.g. Wei–Wen 2015 on Cantor sets and packing measures, Li–Wu 2011 on Moran
   measures, Ma–Wen–Wu 2002 on Besicovitch subsets); nothing on sums.

Novelty assessment (details per claim in the verdict table):
- Theorem A / Corollary A: no prior statement found ⇒ NEW AS FAR AS WE CAN TELL. But the method is a direct combination of
  Peres–Solomyak 1998 (deep-cylinder transversality, Fatou on lower densities) and PSS 2000 (packing density theorem
  instead of $L^2$ density). The one step not literally in those papers is handling the parameter-dependent exponent
  $s(b)$ at the sharp level: localising $b$ to $T_k(A)$, the identity $2^{-k}=b^{kd_b}$, and the $\sum_k1/(m+k)$ count
  (Lemma 5.3). A referee would regard Theorem A as a correct but routine adaptation; the write-up should say so and cite
  PS 1998 Lemmas 2.2–2.3 explicitly (constructor_A Remark (4) cites only PSS).
- Props 2.1, 3.1, 3.2 and Lemmas 4.1, 4.2: standard or immediate consequences of cited results (not novelty claims).
- §6 (6.1–6.4): new as far as we can tell, elementary; Prop 6.4 is the analogue for $C_a+C_b$ of the Liouville-type
  obstruction in Orponen 2013 (which goes further: there even $\Theta^s_*=\infty$ a.e., i.e. the liminf fails).
