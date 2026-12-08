STATUS (2026-12-08 06:55 UTC, hostile auditor): COMPLETE (second version; first version 06:42). No fatal error in any proof. Errors with consequences are all in novelty and frontier statements:
(1) Theorem L and Cor L$_d$ are not new. Both follow in a few lines from the constructor's own Cor A.3 (periodic gaps, via a nested-interval lemma; §2.2). Theorem L is also a special case of Nazarov 1993 §3.5 (§2.1).
(2) The "[open]" labels are false: Remark L.1's example $k_j=64^j$ is excluded by Cor A.3 itself.
(3) Remark B.3's heuristic is false for fast-growing skeletons, the "consequently" clause of Cor L.2 is vacuous, and §9 M1 as stated contains trivially settled cases.
Theorems B and H stand and appear new. The main question is not claimed and is not audited.

# Hostile audit of constructor_A.md (target density-zero-spectrum, N161 / P113-Q1)

Audited version: `constructor_A.md` with status line "2026-12-08 05:59 UTC", and `code_A/` as of 05:52 UTC.
Scope: every claim in §1–§7 and in the claim list §11, plus the Remarks where they assert something. §8 (failed routes) and
§9 (open questions) are checked only where they state facts. Independent numerics are in `code_audit/` (evidence only).

---------------------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| Claim | Verdict | Required fix (short; details in §6) |
|---|---|---|
| Lemma 1.1 (uniform density is a limit and an infimum) | VALID | none |
| Lemma 2.1, Lemma 2.2 (Zak fibres; "Lemma A0") | VALID | none |
| Prop A (A1), (A2) | VALID | none (already labelled "Benedicks' method") |
| Cor A.3 | VALID | none |
| Prop D (Amit–Olevskii's $Q$ has $D^*(Q)=0$; approximate Q) | VALID | none needed; optional remark on the constant in their Lemma 5 (fix 9) |
| Lemma S (a), (b) | VALID | none |
| Prop C (measure version) | VALID | none |
| Theorem B | VALID | none |
| Cor B.1 | VALID WITH FIXES | the clause "for every $W$" needs the dilation step written out (fix 5) |
| Cor B.2, Cor B.6, Cor B.7 | VALID | none |
| Remarks B.4, B.5; Remark B.3 bullets 1, 3, 4 | VALID | none |
| Remark B.3 bullet 2 ("Prop A does not cover Theorem B"; projections mod every $c$ "should have full measure") | **INVALID** as stated | false for fast growth: if $k_1\ge9W$ and $k_{j+1}\ge(2^{j+2}+1)A_jk_j$, then $\Lambda+[-W,W]\subset P^{-1}(\mathbb Z+[-\frac14,\frac14])$ for some $P>0$, also for $\mathbb Q$-independent $k_j$, and Cor A.3 excludes all $F$ (§2.2; fix 12) |
| Remark B.8 ($\mathbb R^d$) | VALID WITH FIXES | separation must be in the norm whose $W$-ball is the smear set, not "any norm" (fix 6) |
| Theorem L (all $F$, $\Lambda=\{0,\pm k_j\}$, (L1)+(L2)) | VALID as mathematics; **NOT NEW** | (ii) follows from Cor A.3 and the nested-interval lemma (§2.2), with no (L2) and for every $\lvert S\rvert$; it is also a special case of Nazarov 1993 §3.5. Relabel it as known, with a different proof (fix 1) |
| Remark L.1 and §9/§11 statements that Hadamard skeletons $\{0,\pm k_j\}$ are [open] | **INVALID** | the stated example $k_j=64^j$, $W\le1$ has $\Lambda\subset64\mathbb Z$, so the constructor's own Cor A.3 excludes it. Every Hadamard skeleton is excluded: by §2.2 for ratio $\ge5$, and by Nazarov §3.5 for every ratio $q>1$, every $W$ and every $\lvert S\rvert<\infty$ (fixes 2–4) |
| Cor L$_d$ (bounded total degree $d$) | VALID; **NOT NEW in substance** | its hypotheses give ratio $\ge32d\ge4d+1$ and $k_1\ge32dW$, so it follows from Cor A.3 and the nested-interval lemma, and the growth condition is superfluous (§2.2; fix 1). It lies outside Nazarov's (3.3)–(3.4) for $d\ge2$. The constant $16\cdot9^d$ can be $9^d$ (fix 10) |
| (C6) hypercontractivity, as quoted and as used | VALID | none |
| Cor L.2 | VALID WITH FIXES | the main (conditional) statement is correct. The "consequently" clause is vacuous: its growth hypothesis gives periodic gaps, so by Cor A.3 there are no examples at all (§2.2; fix 13) |
| Remark L.1: the $(35/18)^J$ computation | VALID | none |
| Prop E | VALID | none |
| Prop F | VALID WITH FIXES | "$2+$" should be "$3+$" when $R=1$ (immaterial; fix 7) |
| Lemma 7.2 | VALID | none |
| §7.3 norm identity | VALID WITH FIXES | write $\lvert F_0\rvert^2$, or require $F_0$ real (fix 8) |
| Lemma 7.4 (tail lemma) | VALID | label as folklore (fix 11) |
| Theorem H (no zero divisors) | VALID | none required. Optional strengthening: $\mathbb Q$-independence can be replaced by (S1), by lifting through box coordinates (§3.13; fix 15) |
| Cor H.1, Cor H.2 | VALID | none |
| §8.2 torus concentration, $\kappa$ | VALID | none |
| §9 M1 (Q$_{\rm sep}$) as formulated; §9 "integer $k_j$ are already excluded by Cor A.3" | VALID WITH FIXES | M1 includes fast-growing skeletons for which the answer "no" follows from Cor A.3 and §2.2. Add the hypothesis "$Q+c\mathbb Z$ has full measure for every $c$" (necessary by (A1)) or an upper growth bound. The integer clause needs $2W<\gcd$ (fixes 3, 14) |

**Fatal errors: none.** Every proof was checked line by line, every limiting argument closes, and every cited theorem is used
within its hypotheses. The serious problems are in what is claimed to be new or open:
- Theorem L and Cor L$_d$ are immediate from the constructor's own Cor A.3 (§2.2), and Theorem L is also in Nazarov 1993 (§2.1).
- The frontier stated in Remark L.1, Remark B.3 and §9 is wrong in the fast-growth regime.

Theorems B and H keep their content in the regime where $\Lambda+[-W,W]$ has no periodic gaps.

---------------------------------------------------------------------------------------------------------------------------------

## 2. The main findings

### 2.1 Nazarov 1993, §3.5 ("Zygmund's theorem on the line")

Source: F. L. Nazarov, *Local estimates for exponential polynomials and their applications to inequalities of the
uncertainty principle type*, Algebra i Analiz 5:4 (1993) 3–66, §3.5, pp. 53–57; English translation St. Petersburg Math. J. 5
(1994) 663–717. I read the Russian original. The zbMATH review states the result in item (2), and O. Kovrijkine (J. Math. Anal.
Appl., 2004, doi:10.1016/j.jmaa.2003.09.015, Introduction) says that Nazarov "generalized Zygmund's theorem to the real line
in the spirit of the Amrein–Berthier theorem [§§3.4, 3.5]".

**Statement.** Let $I_0=[-1,1)$, $I_k=[2^{k-1},2^k)$ and $I_{-k}=[-2^k,-2^{k-1})$ for $k\ge1$ (the dyadic partition of
$\mathbb R$). Nazarov's condition (3.3), which he calls the line equivalent of Hadamard lacunarity, is
$$D(\Sigma):=\sup_{k\in\mathbb Z}|\Sigma\cap I_k|<\infty .$$
He proves (3.3) $\Rightarrow$ (3.4): there is a partition $\Sigma=\bigcup_j\Sigma_j$ with $\sup_j|\Sigma_j|\le2D(\Sigma)$ and
$H(\Sigma):=\sup_{t}\big|\bigcup_{j'\ne j''}(\Sigma_{j'}\cap(\Sigma_{j''}+t))\big|\le20D(\Sigma)$. Then, for every $f\in L^2(\mathbb R)$ with
$\operatorname{spec}f\subset\Sigma$ and every measurable $E\subset\mathbb R$ of finite measure,
$$\|f\|^2_{L^2(\mathbb R)}\le\exp\exp\{B\,|E|\}\int_{\mathbb R\setminus E}|f|^2,$$
with $B$ depending only on the bounds in (3.4). His proof splits $\int_E|f|^2$ into a diagonal part, controlled by the
Amrein–Berthier inequality for the pieces, and a Hilbert–Schmidt off-diagonal part of norm $\le\sqrt{|E|H(\Sigma)}$; large
$|E|$ is handled with his propagation lemma (Cor. 3.5). This is a different method from constructor A's.

**Consequences for constructor_A.**
1. Let $\Lambda=\{0\}\cup\{\pm k_j\}$ with $k_{j+1}\ge qk_j$ for some $q>1$. A block $I_n$ of length $2^{n-1}\ge2W$ meets only intervals
   $k_j+[-W,W]$ with $k_j\in[2^{n-2},5\cdot2^{n-2}]$, at most $\log5/\log q+1$ of them. Shorter blocks have measure $<2W$, and
   $|I_0|=2$. So $\Sigma=\Lambda+[-W,W]$ has $D(\Sigma)\le2W(\log5/\log q+1)+2<\infty$. Hence no example of Q has spectrum in
   $\Sigma$, for every $W>0$ and every $|S|<\infty$. (L1) gives $q=32$, so Theorem L(ii) follows without (L2) and without any
   restriction on $|S|$.
2. Remark L.1 says "Whether examples exist for such Hadamard skeletons is [open]" (about $k_j=64^j$, $W\le1$). This is false.
3. Every $\Sigma$ with $D(\Sigma)<\infty$ has $D^*(\Sigma)=0$, since a window $(x-R,x+R)$ meets $O(\log R)$ dyadic blocks.
   So §3.5 is already a known partial negative answer to Q: spectra of bounded dyadic measure are excluded. NOTE.md cites the 1993
   paper only for the Amrein–Berthier inequality (K1) and the Turán lemma (K7). The Nazarov–Olevskii source note does not
   mention §3.5 either.
4. **What §3.5 does not cover.** For $\Lambda^{[d]}$ with $d\ge2$, the cluster near $k_J$ contains $\asymp J^{d-1}$ points inside one or
   two dyadic blocks, so $D(\Sigma)=\infty$. The numerics (§4, check 9) show the block measure growing like $2(2J-1)W$ for $d=2$.
   Condition (3.4) also fails, for every partition into pieces of measure $\le M$. Here is the proof.
   - Set $C_J=k_J+[-W,W]$ and $L_{J,i}=k_J+k_i+[-W,W]$ for $i<J$. Both lie in $\Lambda^{[2]}+[-W,W]$, and they are disjoint for distinct $(J,i)$.
   - For $t=k_i+\varepsilon$, the definition of $H$ counts the points $y\in L_{J,i}$ with $y-t\in C_J$ lying in a different piece from $y-t$.
     Integrating over $\varepsilon\in(-2W,2W)$ gives, for each $i$,
     $\sum_{J>i}\big(|C_J||L_{J,i}|-\sum_P|P\cap C_J||P\cap L_{J,i}|\big)\le4W\,H(\Sigma)$.
   - On the other hand, $\sum_{i\le m}\sum_P|P\cap C_J||P\cap L_{J,i}|\le\sum_P|P\cap C_J|\,M=2WM$ for every $J$.
   - Summing the first inequality over $i\le m$ with $m>M/(2W)$: every $J>m$ contributes at least $4W^2m-2WM>0$ to the left side.
     There are infinitely many such $J$, so $H(\Sigma)=\infty$.

   The same argument applies to Riesz skeletons, which contain the same stars. Hence Cor L$_d$ ($d\ge2$), Theorem B, Theorem H and
   Q$_{\rm sep}$ all lie outside §3.5. Cor L$_d$ and fast-growing Riesz skeletons are nevertheless excluded, by the periodic-gap
   route of §2.2.

**Related recent work (checked, not needed).** Kovrijkine's Conjecture 1 (JMAA 2004) is the Logvinenko–Sereda-type version:
relatively dense $E$ instead of complements of finite-measure sets. It is proved only for $\Lambda\subset\mathbb R_+$ in an unrefereed
2026 preprint (M. Saucedo, S. Tikhonov, arXiv:2603.21950, Thm 1.4: "under the additional condition that $\Lambda\subset\mathbb R_+$"); the
two-sided case is not covered there. For one-sided
spectra the qualitative uniqueness relevant to Q is trivial anyway: the Hardy-space / Privalov argument gives it. Neither
result goes beyond Nazarov §3.5 for Q.

### 2.2 Periodic gaps: Theorem L and Cor L$_d$ follow from the constructor's own Cor A.3

This point was raised in `blind_reconstruction.md` (claims D2–D3). I read that file only after §§1–6 of the first version were
complete, and I verified the argument independently; see §7. Write $\|x\|=\operatorname{dist}(x,\mathbb Z)$.

**Nested-interval lemma.** Let $0<k_1<k_2<\cdots$ be real, $W>0$, $\eta\in(0,\frac12)$ and $\varepsilon_j\in(0,\frac12)$, with
$k_1\ge(1+\varepsilon_1)W/\eta$ and $k_{j+1}\ge\frac{1+2\varepsilon_{j+1}}{2\varepsilon_j}k_j$ for all $j$. Then some $P\in(0,\eta/W]$ has
$\|Pk_j\|\le\varepsilon_j$ for every $j$.

*Proof.* Let $I_1=[(1-\varepsilon_1)/k_1,(1+\varepsilon_1)/k_1]$; it lies in $(0,\eta/W]$. The set $\{\theta:\|\theta k_{j+1}\|\le\varepsilon_{j+1}\}$ is a
union of closed intervals of length $2\varepsilon_{j+1}/k_{j+1}$ with period $1/k_{j+1}$. An interval $I_j$ of length $2\varepsilon_j/k_j\ge(1+2\varepsilon_{j+1})/k_{j+1}$
contains one of them; call it $I_{j+1}$. Take $P\in\bigcap_jI_j$. ∎

**Consequences.** In each case below, $\|Pq\|\le\frac14$ for every $q\in Q=\Lambda+[-W,W]$, i.e.
$Q\subset c\mathbb Z+[-\frac c4,\frac c4]$ with $c=1/P$. Cor A.3 (from (A1), checked in §3.3) then shows that no nonzero
$F\in L^2$ vanishing off a set of finite measure has spectrum in $Q$. This holds for every $|S|<\infty$, with no growth
condition and no restriction on $W$ beyond the stated $k_1$ bound. The sequence $k_j$ need not be integer, and ℚ-independence
does not help.

| Skeleton | Choice | Requirement | Then |
|---|---|---|---|
| (a) $\{0,\pm k_j\}$ | $\varepsilon_j=\eta=\frac18$ | $k_1\ge9W$, $k_{j+1}\ge5k_j$ | Theorem L(ii) without (L2) ((L1) gives ratio $\ge32$ and $k_1\ge32W$) |
| (b) $\Lambda^{[d]}$ | $\varepsilon_j=\frac1{8d}$, $\eta=\frac18$ | $k_1\ge9W$, $k_{j+1}\ge(4d+1)k_j$; then $\|P\lambda\|\le d\cdot\frac1{8d}$ | Cor L$_d$ without its growth condition (its hypotheses give ratio $\ge32d$) |
| (c) box (Riesz) skeleton | $\varepsilon_j=2^{-j-3}/A_j$, $\eta=\frac18$ | $k_1\ge9W$, $k_{j+1}\ge(2^{j+2}+1)A_jk_j$; then $\|P\lambda\|\le\sum_jA_j\varepsilon_j\le\frac18$ | no examples at all on such skeletons, including $\mathbb Q$-independent ones |

It suffices that the ratio condition holds for $j\ge j_0$ and $k_{j_0}\ge9(r_{j_0}+W)$, where $r_{j_0}=\sum_{j<j_0}A_jk_j$. To see this,
start the nesting inside $(0,1/(8(r_{j_0}+W))]$. Then the terms with $j<j_0$ contribute at most $Pr_{j_0}$, and $P(r_{j_0}+W)\le\frac18$.

**Effect on constructor_A.**
1. Theorem L(ii) and Cor L$_d$ are immediate corollaries of Cor A.3. The fourth-moment proofs are correct but unnecessary for
   these statements.
2. Remark L.1's example ($k_j=64^j$, $W\le1$, "[open]") is excluded by Cor A.3 directly, because $\Lambda\subset64\mathbb Z$ and $1<32$.
   Cor A.3 itself states that "a spectrum organised on a lattice skeleton $\Lambda\subset c\mathbb Z$ with smear $<c/2$ is impossible".
   Remark L.1 therefore contradicts §2 of constructor_A.md itself.
3. Remark B.3, bullet 2, is false as stated. It says that for $\mathbb Q$-independent generators the projections modulo every $c$
   "should have full measure" and that Prop A does not cover Theorem B. Case (c) gives $\mathbb Q$-independent Riesz skeletons
   satisfying (S1)–(S2) whose projection modulo $1/P$ has measure at most half the period. On them Cor A.3 excludes every $F$,
   not only indicators.
4. Cor L.2, "consequently" clause: the hypotheses $k_J\ge32(r_J+W)$ and $(k_J/W_J)e^{-TC_J^2}\to\infty$ give
   $k_J/k_{J-1}\ge e^{TC_J^2}\ge(2^{J+1}+1)A_{J-1}$ for large $J$, so case (c), started at a late $j_0$, applies. Under these
   hypotheses there are no examples, and the clause is vacuously true.
5. §9 M1 (Q$_{\rm sep}$) is stated for all $\mathbb Q$-independent skeletons with (S1)–(S2). Case (c) settles the fast-growing part
   trivially, so the open core is the part where $\Lambda+[-W,W]+c\mathbb Z$ has full measure for every $c$. That condition is
   necessary for an example by (A1). (S1) forces only $k_J\gtrsim4r_J$, so bounded ratios such as $k_{j+1}\approx6k_j$ with
   $A_j=1$ are allowed. There, sums $\sum\varepsilon_jPk_j$ with many terms need not stay near $\mathbb Z$, and the
   constructor's heuristic may well hold, but this is not proved.
6. Not affected: Theorem B and Theorem H. Theorem B is new content exactly in the regime without periodic gaps. Theorem H does
   not involve finite-measure support. Prop E, Prop F and Lemma 7.4 are also unaffected.

The numerics (check 10) confirm the lemma in exact rational arithmetic for (a) with ratio 5 and $J=40$, for (b) with $d=2$, ratio 9
and $J=20$, and for (c) with $A_j=1$, $J=9$ and all $3^9$ points.

This also supersedes a remark in the first version of this audit: Zygmund's theorem applied fibrewise proves the Hadamard case
for $2W|S|<1$, but the periodic-gap route needs no restriction on $|S|$.

---------------------------------------------------------------------------------------------------------------------------------

## 3. Detailed checks

### 3.1 Cited facts (§0), hypotheses versus use
- (C1) A trigonometric polynomial in $\alpha$ with frequencies $mp$, $m$ in a finite set, has finitely many zeros per period. It
  is used in Lemma 2.2 with distinct frequencies $mp$. Correct.
- (C2) Privalov / F.&M. Riesz on $\mathbb R/p\mathbb Z$ for $L^1$ functions with spectrum in $\mathbb Z_{\ge0}$. It is used in Prop A(A2)
  after the conjugation and modulation $h=e^{2\pi iLt/p}\overline{g_\alpha}$, whose spectrum is in $\mathbb Z_{\ge0}$ (checked). Correct.
- (C3) Turán–Nazarov for purely imaginary exponents. Nazarov's Theorem I has the factor $e^{|I|\max|\operatorname{Re}\lambda_k|}=1$
  here, so the form quoted is right. It is used in Prop E with $I=[0,1]$ and $|E|=\sigma/3$. Correct.
- (C4) Duals of countable discrete groups; coefficients of $fg$ for $f,g\in L^2(K)$; uniqueness for $L^1(K)$. Correct and standard.
- (C5) Riesz products: Zygmund needs $k_{j+1}/k_j\ge q>3$ for singularity when $\sum a_j^2=\infty$. Prop C has
  $k_{j+1}\ge4k_j$. Correct.
- (C6) Weissler 1980: the Poisson semigroup on $\mathbb T$ is a contraction $L^2\to L^4$ iff $r\le1/\sqrt3$. Tensorisation by the
  Minkowski-inequality argument works for real functions under real-preserving operators. The degree bound follows from
  $f=P_rg$ with $g=\sum r^{-|n|_1}\widehat f(n)e_n$, which is real when $f$ is real, and $\|g\|_2\le r^{-d}\|f\|_2$. Correct as stated.
  $P_r$ is positivity preserving, so $|P_rg|\le P_r|g|$ and the bound holds for complex $f$ as well. This gives
  $\mathbb E|X|^4\le9^d(\mathbb E|X|^2)^2$ directly; the constructor's $16\cdot9^d$ is correct but wasteful.
- Nazarov's Amrein–Berthier inequality (NOTE K1, Nazarov's Theorem II): $\|f\|^2\le C_Ne^{C_N|E||\Sigma|}(\|f\|^2_{L^2(E^c)}+\|\widehat f\|^2_{L^2(\Sigma^c)})$
  for all $f\in L^2$ and all $E,\Sigma$ of finite measure. In Step 6 of Theorem L it is applied to $f=\sigma^2\in L^1\cap L^\infty\subset L^2$,
  with $E_0$ and $\Sigma_J$ of finite measure and $\widehat{\sigma^2}=0$ off $\Sigma_J$. Correct; $C_N$ is absolute.
- Amit–Olevskii Lemma 5 (checked in the arXiv source). As stated, the lemma has $|Q_n\cap I|\le|I|/n$ and
  $\int_{Q_n^c}|f|^2\le\frac1n\int|f|^2$. Their explicit $Q_n$ (intervals of length $2/(nN)$ centred at $(j+\frac12)/N$) satisfy only
  $|Q_n\cap I|\le6|I|/n$; the numerics give a supremum of about $4|I|/n$. Their proof gives $C/n$ in the energy bound. The
  constructor uses $C/n$ and remarks on $6|I|/n$, so the use is correct, and $N(n)$ may indeed be taken arbitrarily large.

### 3.2 Lemma 1.1
Subadditivity and the Fekete argument are correct, including the case $h^*\equiv\infty$. The consequences listed (invariance
under translations and dilations; components of length $\le2R$ when $D^*<1$) are immediate.

### 3.3 §2: Lemma 2.1, Lemma 2.2, Prop A, Cor A.3
- Lemma 2.1: termwise integration is justified by $\sum_m\int_0^p|F(t+mp)|dt=\|F\|_1$. The vanishing off $\operatorname{proj}_pS$ is
  pointwise for the chosen representative. Correct.
- Lemma 2.2: joint measurability, Tonelli, finiteness of $N_p(t)$ a.e., then (C1). A nonzero polynomial in $\alpha$ with frequencies
  $mp$ has countably many real zeros, so $B$ need not lie in one period. Correct.
- Prop A (A1): $\widehat F$ is continuous, so $\widehat F=0$ pointwise off the closed set $Q$, and Lemma 2.1 kills all coefficients of
  $g_\alpha$ for $\alpha\in B$. (A2): checked as above. Both are correct.
- Cor A.3: both parts follow from (A1) and (A2) respectively. Correct.

### 3.4 Prop D
- $Q$ is a locally finite union of closed intervals, because the blocks $B_n=[N_n,3N_n]$ are disjoint when $N_{n+1}>3N_n$.
- The window estimate: $\sum_n|I_n|\le|I|$. Short pieces are enlarged to length $2/N_n$, which is $>1/N_n$, so Lemma 5 applies.
  The series $\sum2/(nN_n)$ converges. This gives $D^*(Q)\le1/n_0$ for every $n_0$.
- Step 5: modulation keeps the support, and the transformed $Q$ under other Fourier normalisations is a dilate. Correct.
- The conclusion "no strong-annihilation inequality can give a negative answer" is correct for the class of all pairs
  ($|S|<\infty$, $D^*(Q)=0$). It does not contradict §2.1 of this audit: Nazarov's inequality holds only for the much smaller class
  $D(\Sigma)<\infty$, and AO's $Q$ has $D(Q)=\infty$.

### 3.5 Lemma S and Prop C
- Lemma S(a): the top-index estimate $k_{j_0}-4r_{j_0}>4W$ is correct, with $|d_j|\le4A_j$.
- Lemma S(b): $H_J$ is $(k_J/2)$-separated. The enlarged interval has length $<3\ell/2$ and so contains $\le4\ell/k_J$ points of
  $H_J$, each contributing $\le2WC_J$ (this uses $\ell\ge k_J$). Correct. The numerics with $A_j=2$ give a maximal ratio of
  measure to bound of $0.42$.
- Prop C: $\widehat F_0$ is supported in $[-W,W]$. Poisson summation for Schwartz $F_0$ is valid, and there is at most one nonzero
  term because $2W<1$. The sign convention gives $\widehat\nu(\xi)=\sum_n\widehat\mu(n)\widehat F_0(\xi-n)$. The mass is $\int F_0>0$, and the
  measure is singular by (C5). Correct.

### 3.6 Theorem B and its corollaries
- Step 1: the pieces are disjointly supported and Plancherel gives $\sum\|a_\lambda\|^2=|S|$.
- Step 2: $\widehat{F^2}=\widehat F*\widehat F$ holds pointwise for $F\in L^2$. $\widehat F_N\to\widehat F$ in $L^2$ by dominated convergence, so the
  convolutions converge uniformly, with $\|f*f-g*g\|_\infty\le\|f-g\|_2(\|f\|_2+\|g\|_2)$. The $J_\delta$ have length $4W$ and centres
  $>4W$ apart, so they are disjoint. The series $b_\delta$ converges absolutely and uniformly, with
  $\sum\|a_\lambda\|_\infty\|a_{\delta-\lambda}\|_\infty\le2W|S|$. In 2.4, the separation of $\Lambda\cup(\Lambda+\Lambda)$ gives
  $|\lambda-\delta|>4W>3W$, which is exactly what is needed. 2.5 (the case $\delta\in\Lambda\setminus(\Lambda+\Lambda)$) uses the closedness of
  $\bigcup J_{\delta'}$, which holds by local finiteness. All correct.
- Step 3: $\chi_\lambda$ are distinct characters, and $\sum_\lambda|a_\lambda(t)|^2\le2W|S|$. $\widehat{\Phi_t^2}=\widehat{\Phi_t}$ holds for every $t$,
  hence $\Phi_t\in\{0,1\}$ $m$-a.e. Correct.
- Step 4: the $L^2(\mathbb R\times K)$ convergence, the a.e. identification of the slices in $t$, and the a.e. identification of the slices
  in $\theta$ (via an $L^1(K)$-convergent subsequence of $\theta\mapsto\|\Psi_N(\cdot,\theta)-\Psi(\cdot,\theta)\|^2$) are all correct. The
  continuous $\{0,1\}$-valued $L^2$ representative must vanish, because the exceptional set is open and null, hence empty. Correct.
- Cor B.2: immediate. Cor B.6: $L_v$ has no constant term because $0\in V$; $F^i\in L^2$ with spectrum in $i\Lambda+[-iW,iW]$ (by
  induction, using $\widehat{FG}=\widehat F*\widehat G$); and the separation bookkeeping $\Lambda'\cup(\Lambda'+\Lambda')\subset\bigcup_{i\le2d-2}i\Lambda$ is right.
  Cor B.7: $|F|^2$ is bounded with spectrum in $(\Lambda-\Lambda)+[-2W,2W]$; then B.6 applies with $d=r+1$ and
  $4(d-1)\cdot2W=8rW$. Correct.
- The Riesz-skeleton sufficient condition $k_J>4nr_J+\rho$: correct.
- Remark B.3, bullet 2: false in the fast-growth regime (§2.2, item 3). The other bullets are correct.
- Cor B.1: the indicator clause holds for every $W$ by Lemma S and Theorem B. The singular-measure clause is proved (Prop C)
  only for $W<1/2$, integer $k_j$ and the sub-skeleton with $A_j=1$, which is contained in any skeleton with $A_j\ge1$. For
  $W\ge1/2$ one must dilate: replace $k_j$ by $k_j/s$ and $W_{\rm Prop\,C}$ by $W_{\rm Prop\,C}/s$; (S1) and (S2) are dilation-invariant up to
  constants. This should be written out (fix 5).
- Remark B.8: in $\mathbb R^d$ the disjointness in Step 2 needs $|\delta-\delta'|>4W$ in the norm whose $W$-ball is the smear set. With
  cubes ($\ell^\infty$ balls) and Euclidean separation $4W$, two $J_\delta$ cubes can overlap. So "any norm" is wrong as stated; the
  result is fine with the matching norm (fix 6).

### 3.7 Theorem L (the proof is correct; the result is known, §2.1, and follows from Cor A.3, §2.2)
- Step 0: the pieces are disjoint by (L1). Each piece satisfies $\|b_x\|_\infty^2\le2W\|b_x\|_2^2$, and Cauchy–Schwarz gives $V_J=2W(2J-1)$.
  $\Sigma_J$ is a union of $(2J-1)^2$ intervals of length $4W$. Correct.
- Step 1: for $|n|_1\le4$, $|n\cdot k|\ge k_{j_0}-4\sum_{j<j_0}k_j\ge\frac78k_{j_0}$ by (L1). Correct.
- Step 2: $\mathbb E|Y_j|^4=(|b|^2+|c|^2)^2+2|b|^2|c|^2\le\frac32(\mathbb E|Y_j|^2)^2$, so the claimed bound with 4 holds. The pairing
  count ($\le\sum\mathbb E|Y_j|^4+3(\sum\mathbb E|Y_j|^2)^2$, using $|\mathbb EY_j^2|\le\mathbb E|Y_j|^2$) and $(a+b)^4\le8(a^4+b^4)$ give 56. Correct. The sharp
  constant is 3, the supremum attained in the real-Gaussian limit; see numerics check 2. With a constant term $B$ it is still $\le3$,
  also for complex coefficients: writing $X=B+Z$ and $s=\mathbb E|Z|^2$, one has $\mathbb E[Z|Z|^2]=0$ (odd net index),
  $\mathbb E(\operatorname{Re}\bar BZ)^2\le|B|^2s$ and $\mathbb E|Z|^4\le3s^2$, so $\mathbb E|X|^4\le|B|^4+6|B|^2s+3s^2\le3(|B|^2+s)^2$.
- Step 3: (a) uses the pairwise separations $|x-y|-2W_J>w$ for distinct pieces, including the pair ($B$, $b_xe_x$). On $[-w,w]$,
  $\widehat F*\widetilde{\widehat F}$ equals $\widehat{\sigma^2}$, and Parseval $\int\psi g=\int\widehat\psi(-\xi)\widehat g(\xi)d\xi$ holds for $g\in L^1$.
  (b) The net-index bookkeeping is exact: products with net index $0$ are precisely the terms that survive in $\mathbb E|X^{(N)}|^4$.
  For net index $\ne0$, $|n\cdot k|-4W_J\ge\frac34k_J>w$. Truncation, an a.e. subsequence and Fatou complete it. Correct. The
  numerics (check 8) confirm both identities to $10^{-13}$ with $J=2$ (three levels), independently of code_A's $J=1$ test.
- Step 4: weighted Cauchy–Schwarz. Correct.
- Step 5: the second-order Taylor estimate for an even kernel and Bernstein for $\sigma^2$ ($\Omega=2W_J$) and $\sigma^4$ ($\Omega=4W_J$).
  The quadratic inequality gives $\sigma^2\le2\delta_1+\sqrt{2\delta_1^2+\delta_2}\le4\delta_1+\sqrt{\delta_2}$. With $W_J/w\le\frac18$:
  $4\delta_1\le4\pi^2c_2W_JV_J\|F\|^2/w$ and $\sqrt{\delta_2}=4\pi\sqrt{2c_2}\,W_JV_J\|F\|^2/w$. So $C_0=4\pi^2c_2+4\pi\sqrt{2c_2}$ is right.
  $K_1=|\check\chi|^2/\|\chi\|^2$ has $\widehat K_1=\chi*\chi/\|\chi\|^2$ supported in $[-1,1]$, and $c_2<\infty$.
- Step 6: Chebyshev gives $|E_0|\le112|S|$; $112\cdot4=448$. Correct.
- Step 7: $56\cdot8=448$, so the threshold is right. The choice $T=1792C_NW|S|+1$ with $(2J-1)^2\le4J^2$ and (L2) yields arbitrarily
  large admissible $J$. Correct.
- Part (i): correct.

### 3.8 Cor L$_d$ and (C6)
- The conclusion follows from Cor A.3 by §2.2(b), with no growth condition. The proof below is nevertheless correct.
- The density claim: Lemma S(b) with $A_j=d$ applies; (S1) and (S2) hold with $C_J/k_J\le((2d+1)/(32d))^{J-1}/k_1$. Correct.
- Step 1 extends to $|n|_1\le4d$ with growth $32d$. $W_J=d\sum_{i<J}k_i+W\le k_J/32$. Correct.
- $X_t$ has Fourier support in $\{|n|_1\le d\}$, a symmetric set, so $\operatorname{Re}X_t$ and $\operatorname{Im}X_t$ do too. (C6) gives
  $\mathbb E|X|^4\le8(\mathbb E(\operatorname{Re}X)^4+\mathbb E(\operatorname{Im}X)^4)\le8\cdot9^d(\mathbb E|X|^2)^2$, which is within the claimed $16\cdot9^d$.
- $N_J\le(2J-1)^d$ (each point of the $\ell^1$ ball is a sum of $\le d$ elements of $\{0,\pm e_i\}$). $V_J=2WN_J$ and $|\Sigma_J|\le4WN_J^2$. The
  general threshold $(\star)$ reproduces Theorem L when $C=56$ and $N_J=2J-1$. The growth condition $e^{TJ^{2d}}$ absorbs
  $8CC_NWN_J^2|S|\le8CC_NW4^dJ^{2d}|S|$. Correct.

### 3.9 Cor L.2 and Remark L.1
- Cor L.2: Step 1 with $|n_j|\le4A_j$. The truncation is a conditional expectation, so conditional Jensen gives
  $\mathbb E|X^{(J,N)}|^4\le M_J$ (trivially when $M_J=\infty$). The "consequently" clause uses that the limit is $\to\infty$ for all large $J$,
  not just along a subsequence; as stated, with "$\to\infty$ for every $T$", it is logically correct. It is vacuous, however:
  under its hypotheses the skeleton has periodic gaps (§2.2, item 4), so there are no examples. The conditional main statement,
  with (⋆) at a single $J$, is not vacuous. Minor: the ratio $M_J/\sigma_J^4$ is $0/0$ where $\sigma_J=0$; use the convention $0$.
- Remark L.1: $\mathbb E(1+\cos)^2=\frac32$ and $\mathbb E(1+\cos)^4=\frac{35}8$, so the ratio is $35/18$ per level (exact, check 1). Correct.
  The frontier bullets and the final sentence are wrong; see §2.1–2.2 and fixes 2–3.

### 3.10 Prop E
- $c_N=4^N/\binom{2N}N\le2\sqrt N$; the spectrum of $\cos^{2N}(\pi x)$ lies in $[-N,N]$; and $\log\cos y\le-y^2/2$. Correct.
- For $x\in[\sigma/3,2\sigma/3]$ and $y\notin J+\mathbb Z$, $\|x-y\|\ge\sigma/3$. Correct.
- Turán–Nazarov with $|E|/|I|=\sigma/3$ gives $(3A/\sigma)^{n_N-1}$. The inequality with $n_N-1$ implies the one written with $n_N$.
  Hence $\liminf\#(K(\alpha)\cap[-N,N])/N\ge2\varepsilon_E$. Correct.
- The averaging identity, the comparison of integer and real $\liminf$ ($a(N+1)\le a(R)+1/(N+1)$), and Fatou are correct. The
  conclusion via Lemma 2.2 is correct. AO Theorem 1 follows because $d_*\le$ density $=0$.

### 3.11 Prop F
All of the following were recomputed exactly on a $2^{16}$ grid for $n\le4$ (check 4); every grid mean is exact because the degrees
are below the grid size:
- $0\le F_n\le1$;
- $\int G_n=\int F_{n-1}G_n=0$;
- $\int G_n^2=\frac12\int F_{n-1}^2(1-F_{n-1})^2$;
- $I_n=I_{n-1}-\int G_n^2$;
- the spectrum lies inside the predicted pieces;
- $\int F=1/4$.

The block count in step 5 is correct except that for $R=1$ the piece $[-1,1]$ meets 3 blocks, not 2; this is immaterial. The decay
is only $O(1/n(X))=O(\log\log X/\log X)$ and is not monotone in $X$: the local maxima are about $1/n$ (check 4). This is
consistent with the proof, which only claims $o(X)$.

### 3.12 Lemma 7.2 and the §7.3 norm identity
- Lemma 7.2 is trivial and correct; one point $x_0$ already suffices for the interval of length $2mW$.
- Norm identity: correct for real $F_0$. For complex $F_0\in PW_{W_0}$ the left side is $\int|F_0|^2\prod(\cdots)^2$, so $F_0^2$ must be
  replaced by $|F_0|^2$ (fix 8). The separation $|m\cdot k|\ge k_{j_0}-2r_{j_0}>4W'$ for $m\in\{-2,\dots,2\}^J$ and the vanishing of the
  integrals (Fourier transforms of $L^1$ functions at $0$) are correct. The consequence $\sum a_j(t)^2<\infty$ a.e. is correct, because
  $F_0\ne0$ a.e. (an entire function).

### 3.13 Lemma 7.4, Theorem H, Cor H.1, Cor H.2
- Lemma 7.4: the sections are trigonometric polynomials for a.e. $\theta_{>J}$ (finite sums with $L^2$ coefficient functions). Real
  analyticity gives the "null or full" dichotomy. The set $Z$ agrees mod null sets with a $\sigma(\theta_{>J})$-measurable set for
  every $J$, so $Z$ is independent of every $\sigma(\theta_{\le J})$, hence of itself, and $m(Z)\in\{0,1\}$. Correct.
- Theorem H, step 1: only $\Lambda+\Lambda$ being $4W$-separated is needed, and it implies $\Lambda$ is $2W$-separated, so the pieces exist.
  $\widehat{FG}=\widehat F*\widehat G$ for $F,G\in L^2$. The $c_\delta$ are uniformly convergent and continuous, so $c_\delta\equiv0$ everywhere.
  Step 2 holds for every $t$. Step 3 uses $\mathbb Q$-independence through $K=\mathbb T^{\mathbb N}$ and the box Fourier support. Step 4: the real zeros
  of nonzero $PW_W$ functions are discrete. Correct.
- Theorem H does not need $\mathbb Q$-independence if (S1) holds. This was raised by the blind reconstruction (D4) and verified
  here.
  - Lift through box coordinates instead of the dual of $\langle\Lambda\rangle$: put $\tilde\Phi_t=\sum_{m\in\mathrm{Box}_A}a_{m\cdot k}(t)e_m$ on
    $\mathbb T^{\mathbb N}$, and define $\tilde\Gamma_t$ in the same way.
  - By Lemma S(a), (S1) gives $|d\cdot k|>4W$ for every nonzero $d$ with $|d_j|\le4A_j$. So $n\mapsto n\cdot k$ is injective on
    $\mathrm{Box}_{2A}$.
  - Hence the coefficient $\sum_{m+m'=n}a_{m\cdot k}b_{m'\cdot k}$ of $\tilde\Phi_t\tilde\Gamma_t$ equals $c_{n\cdot k}(t)=0$.
  - Steps 3–4 then run unchanged on $\mathbb T^{\mathbb N}$, for integer skeletons too.

  Under the bare hypothesis "$\Lambda+\Lambda$ is $4W$-separated", without (S1), the box lift can fail (e.g. if $k_3=k_1+k_2$), and
  then the $\mathbb Q$-independence is used. I withdraw the claim in the first version of this audit that the hypothesis is
  essential.
- Cor H.1: translation preserves the spectrum; reflection needs $\Lambda=-\Lambda$, which holds for box skeletons. Correct.
- Cor H.2: $(t,\theta)\mapsto(t,\theta\theta_t)$ preserves $dt\,dm$. The identity $F_\theta(t)=\Psi(t,\theta\theta_t)$ a.e. follows from the
  truncations, since $\|(F_\theta)_N-F_\theta\|^2=\sum_{n>N}\|a_{\lambda_n}\|^2$ uniformly in $\theta$. Continuity in $\theta$ follows by dominated
  convergence. The exceptional set is closed and null. Correct.

### 3.14 Attempts to break intermediate steps
1. **Theorem B with weaker separation.** If only $\Lambda+\Lambda$ is separated (Theorem H's hypothesis), Step 2.4 fails when some
   $\delta\in\Lambda+\Lambda$ lies within $3W$ of some $\lambda\in\Lambda$. The hypothesis of Theorem B is therefore used, and no
   counterexample to the statement arises.
2. **Fourth moments.** I searched for configurations with ratio above 3. The best found was $2.55$ ($n\le4$), against a supremum of 3.
   For Riesz skeletons the ratio $(35/18)^J$ is exact, so Theorem L's method cannot extend to them, as the constructor says.
3. **Prop F constants.** The $R=1$ off-by-one above.
4. **Amit–Olevskii Lemma 5 constant.** Their stated $|I|/n$ is not attained by the explicit sets (about $4|I|/n$). This is
   immaterial.
5. **"Hadamard skeletons are open."** Trying to refute this led to Nazarov's theorem (§2.1). The stated example $k_j=64^j$ is
   already excluded by Cor A.3 (§2.2), which I missed in the first version.
6. **Theorem H for integer skeletons.** Not claimed. It holds under (S1) by the box lift (see 3.13).
7. **Cor L$_d$ through Nazarov's §3.5.** It cannot be derived that way, because (3.3) and (3.4) both fail for $d\ge2$ (§2.1,
   item 4; check 9). It follows instead from Cor A.3 (§2.2(b); check 10).
8. **Remark B.3, bullet 2, and §9 M1.** A counterexample to the full-projection heuristic is §2.2(c), checked in exact
   arithmetic (check 10).

---------------------------------------------------------------------------------------------------------------------------------

## 4. Independent numerics (evidence only)

Code: `code_audit/audit_checks.py`; output: `code_audit/audit_checks_out.txt`. Single-threaded, about 11 s, output 8 KB.

| # | Check | Result |
|---|---|---|
| 1 | $\kappa=\int\rho\log\rho$ (mpmath); $35/18$ | $\kappa=0.541573864105$ (agrees with code_A); ratio $=35/18$ exactly |
| 2 | sharp constant in Theorem L Step 2 | max found $2.55$ for $\le4$ levels; equal real cosines give $3-1.5/n\to3$; bound 56 valid |
| 3 | degree-$d$ $L^4/L^2$ ratio on small tori versus $9^d$ | $d=1,2,3$: max found 2.6, 5.5, 5.3; Gaussian-chaos values 3, 11.7, 46.2; all $<9^d$ |
| 4 | Prop F, exact grid computation for $n\le4$ | all identities to $10^{-17}$; spectrum inside the predicted pieces; block fraction at the local maxima $\approx1/n$ (0.50, 0.32, …, 0.066 for $n=2,\dots,15$) |
| 5 | AO explicit $Q_n$: $\sup n|Q_n\cap I|/|I|$ over $|I|>1/N$ | 2.39 ($n=3$) up to 3.79 ($n=40$): below 6, above the lemma's 1 |
| 6 | Lemma S with $A_j=2$, $W=0.25$, $k_j=63^j$ | $\Lambda^{(2)}$ separated (min gap 63); measure/bound $\le0.42$ |
| 7 | torus concentration §8.2 (Monte Carlo) | mass fraction 0.979, 0.998, 1.000 for $J=25,50,100$ on sets of Haar measure $\le e^{-\kappa J/2}$ |
| 8 | Theorem L Step 3 identities, $J=2$, $k=(32,1056,34848)$, $W=1$ | (a) and (b) agree to relative $10^{-13}$ at 4 centres (trapezoid rule is exact for these band-limited integrands) |
| 9 | Nazarov's $D(\Sigma)$ | $\{0,\pm64^j\}+[-1,1]$: $D=1$; $\Lambda^{[2]}+[-1,1]$: block measure near $k_J$ is $2,6,10,\dots,30$ (grows, so (3.3) fails) |
| 10 | nested-interval lemma (§2.2), exact rationals, $W=1$, non-integer $k_j$ | (a) ratio 5, $J=40$: $\sup_Q\|Pq\|\le0.231$; (b) $d=2$, ratio 9, $J=20$: $\le0.234$; (c) $A_j=1$, $k_{j+1}=(2^{j+2}+1)k_j+r_j$, all $3^9$ points: $\le0.119$. All $<\frac12$, so Cor A.3 applies |

None of these supports any claim beyond the specific finite computations.

---------------------------------------------------------------------------------------------------------------------------------

## 5. Literature (per claim: known / partly known / new as far as we can tell)

| Claim | Status | Notes |
|---|---|---|
| Lemma 1.1 | known | Fekete's lemma |
| Lemmas 2.1–2.2, Prop A, Cor A.3 | known method | Benedicks' periodization (J. Math. Anal. Appl. 106 (1985)) in dual form, plus Privalov; the statements (A1)–(A2) are routine. The nested-interval lemma of §2.2 is a standard argument for lacunary sequences |
| Prop D | new but trivial | an observation on Amit–Olevskii's own set (arXiv:1711.04131), who state only centred density zero; already recorded in NOTE K4 |
| Lemma S | known method | standard counting for dissociate (Riesz) skeletons |
| Prop C | folklore | Riesz product singularity (Zygmund; Peyrière, Ann. Inst. Fourier 25 (1975)) times a band-limited bump |
| Theorem B, Cor B.1, B.2, B.6, B.7 | new as far as we can tell | nothing found in the indicator-spectrum literature (Kargaev 1982; Kargaev–Volberg 1992; Nazarov–Olevskii 2018; Kislyakov 2018; Kislyakov–Perstneva 2021; Amit–Olevskii 2017). Cohen's idempotent theorem does not apply: $\widehat{1_S}$ is idempotent under convolution but is not a measure. The new content is confined to skeletons without periodic gaps (§2.2): for fast growth, Cor A.3 already excludes all $F$ |
| Theorem L | **known** | follows from Benedicks' periodization (Cor A.3, folklore) plus the nested-interval lemma (§2.2), and is a special case of Nazarov 1993 §3.5 (§2.1). Constructor A's proof (local fourth moments plus the Amrein–Berthier inequality for $\sigma^2$) is different, and is new only as a proof |
| Cor L$_d$, all $d$ | **known method; not new in substance** | Cor A.3 plus the nested-interval lemma (§2.2(b)). For comparison, on the circle $\Lambda^{[d]}$ is a $\Lambda(p)$ set for all $p$ (Bonami's inequality, Ann. Inst. Fourier 20 (1970)), hence a Zygmund-uniqueness spectrum by Mikheev's theorem (1975, quoted in Nazarov 1993 §3.4). For $d\ge2$ it is outside Nazarov's (3.3)–(3.4), but that is irrelevant given §2.2 |
| (C6) | known | Weissler, J. Funct. Anal. 37 (1980); the degree-$d$ form is Bonami's inequality |
| Cor L.2 | new, minor | a reformulation of the method; its "consequently" clause is vacuous (§2.2) |
| Remark L.1, $(35/18)^J$; §8.2 | classical | $L^p$ concentration of Riesz products; Kakutani dichotomy |
| Prop E | partly known | Amit–Olevskii Theorem 1 with a different proof (Turán–Nazarov instead of Beurling–Malliavin) and lower centred density; minor strengthening |
| Prop F | known construction | the circle version of the Nazarov–Olevskii iteration (arXiv:1701.09114) |
| Lemma 7.2, §7.3 identity | trivial / classical | |
| Lemma 7.4 | folklore | Kolmogorov 0–1 argument |
| Theorem H, Cor H.1, Cor H.2 | new as far as we can tell | not found; the line transfer (entire pieces, null curve) is the new part. Valid without $\mathbb Q$-independence under (S1) (§3.13) |

Other sources checked, with nothing relevant to Theorems B, H or Cor L$_d$:
- Logvinenko–Sereda and Kovrijkine (Proc. AMS 2001; JMAA 2004; his 2000 thesis);
- Saucedo–Tikhonov (unrefereed 2026 preprint);
- Shubin–Vakilian–Wolff (GAFA 8 (1998), Thm 2.1) and Kovrijkine's extension: their $\varepsilon$-thinness is measured in balls of
  radius $\min(1,1/|x|)$, and every $\Lambda+[-W,W]$ has full density in such balls near each point of $\Lambda$, so they never apply here;
- Olevskii–Ulanovskii (C. R. 2011; the book *Functions with Disconnected Spectrum*, 2016; arXiv:1609.04571);
- Nazarov 1993 §4.2 ($L^p$, $p>2$, concentration for spectra of finite measure);
- the Nazarov–Olevskii source note, which poses the uniform-density question and does not mention §3.5.

---------------------------------------------------------------------------------------------------------------------------------

## 6. Required fixes

Major (novelty and frontier; they change what is claimed):
1. **Theorem L and Cor L$_d$ novelty.**
   - In the Summary, the §5A heading line, §11 row L and the Cor L$_d$ line, replace "new as far as I know" by "known".
   - Give both derivations. First, the result follows from Cor A.3 by the nested-interval lemma (§2.2): ratio $\ge4d+1$ and
     $k_1\ge9W$ suffice, with no growth condition and for every $|S|$. Second, for $d=1$ it is a special case of Nazarov 1993
     §3.5 (Algebra i Analiz 5:4, pp. 53–57; St. Petersburg Math. J. 5 (1994) 663–717), which needs only
     $\sup_k|\Sigma\cap I_k|<\infty$ over dyadic blocks.
   - Drop (L2) and the growth condition of Cor L$_d$ from the statements of the conclusions.
   - The fourth-moment proof may be kept as an alternative proof. Its only remaining use is the conditional statement of Cor L.2.
2. **Remark L.1.**
   - Delete "Whether examples exist for such Hadamard skeletons is [open]". The example given there ($k_j=64^j$, $W\le1$) is
     excluded by Cor A.3 itself, because $\Lambda\subset64\mathbb Z$. Every Hadamard skeleton is excluded: by §2.2 for ratio $\ge5$ and
     $k_1\ge9W$, and by Nazarov §3.5 for every ratio $q>1$, every $W$ and every $|S|$.
   - Rewrite the frontier bullets as follows:
     - bounded dyadic measure, in particular $d=1$ for any Hadamard ratio: no examples (Nazarov);
     - bounded total degree $d$ with ratio $\ge4d+1$: no examples (Cor A.3 and §2.2);
     - box skeletons with $k_{j+1}\ge(2^{j+2}+1)A_jk_j$ eventually: no examples (Cor A.3 and §2.2(c));
     - other Riesz skeletons: no indicators (Theorem B) and no zero divisors (Theorem H);
     - general $F$ on Riesz skeletons without periodic gaps: open.
3. **§9 M1 and §11 row M1.**
   - Restrict Q$_{\rm sep}$ to skeletons with $\Lambda+[-W,W]+c\mathbb Z$ of full measure for every $c>0$. This is necessary for an
     example by (A1), and it fails under fast growth (§2.2, item 5).
   - Replace "bounded total degree with fast growth is settled by Theorem L" by "bounded total degree is settled by Cor A.3 and
     the nested-interval lemma (and, for $d=1$ and any ratio, by Nazarov 1993 §3.5)".
   - Add §2.2 and Nazarov §3.5 to the evidence for "no". Nazarov's (3.4) fails for Riesz skeletons and for $\Lambda^{[d]}$ with $d\ge2$
     (§2.1, item 4).
   - The open core is skeletons of moderate growth, which have no periodic gap. Whether every (S1)–(S2) skeleton with bounded
     ratios has full projections modulo every $c$ is itself an open Diophantine question worth recording.
4. **For the note-keeper (not written by the auditor).**
   - NOTE.md §3 should gain an entry for Nazarov 1993 §3.5, stated as in §2.1, with the remark that $D(\Sigma)<\infty$ implies
     $D^*(\Sigma)=0$. That makes it a known partial negative result on Q.
   - NOTE §5 already records the periodic-gap exclusion; it should add the nested-interval lemma, which shows that lacunary
     skeletons with fast growth have periodic gaps.
   - Ledger rows that call Theorem L or Cor L$_d$ new should be updated.

Minor:

5. Cor B.1: write out the dilation for $W\ge1/2$, or restrict the singular-measure clause to $W<1/2$. State that Prop C uses
   integer $k_j$ and the sub-skeleton with $A_j=1$, which is contained in every skeleton with $A_j\ge1$.
6. Remark B.8: replace "separation in any norm" by "separation in the norm whose closed $W$-ball is the smear set (e.g. $\ell^\infty$
   for cubes)", or inflate the separation constant by the norm-equivalence factor.
7. Prop F, step 5: "$2+$" should be "$3+$" (the piece $[-1,1]$ meets 3 blocks when $R=1$). Optionally state the decay rate
   $O(1/n(X))$.
8. §7.3 norm identity: write $|F_0|^2$ in place of $F_0^2$, or require $F_0$ real.
9. Prop D (optional): add that Amit–Olevskii's Lemma 5, as stated with $|I|/n$, is not literally satisfied by their explicit sets
   (the supremum is about $4|I|/n$; the proof gives $\le6|I|/n$). Already harmless as written.
10. Constants (optional): Step 2's $56$ can be $3$ (sharp). Cor L$_d$'s $16\cdot9^d$ can be $9^d$, because $P_r$ is positivity
    preserving. Both only improve the thresholds.
11. Lemma 7.4: label as folklore (standard 0–1 argument).
12. Remark B.3, bullet 2.
    - Delete "Prop A does not cover Theorem B", together with the heuristic that projections modulo every $c$ "should have full
      measure" for $\mathbb Q$-independent generators. Both are false for fast growth (§2.2(c)).
    - Replace them with: Prop A covers all $F$ when $k_{j+1}\ge(2^{j+2}+1)A_jk_j$ eventually; Theorem B is new only for skeletons
      without periodic gaps.
13. Cor L.2: remove the "consequently" clause, or replace it by a growth range that does not force periodic gaps. As written, its
    hypothesis implies that no examples exist (§2.2, item 4).
14. §9, "Integer $k_j$ (lattice skeletons) are already excluded by Corollary A.3": this needs $2W<\gcd(k_j)$, or more generally
    $\Lambda\subset c\mathbb Z$ with $2W<c$. Integer skeletons with $\gcd=1$ and $W\ge\frac12$ are not covered by Cor A.3 with $c=1$. They
    are covered by §2.2 under fast growth.
15. Theorem H (optional strengthening): replace "$k_j$ linearly independent over $\mathbb Q$" by (S1), using the box-coordinate lift of
    §3.13. Cor H.1 and Cor H.2 carry over, with $\theta\in\mathbb T^{\mathbb N}$ and $\theta_t=(k_jt)_j$.

---------------------------------------------------------------------------------------------------------------------------------

## 7. Cross-check with `blind_reconstruction.md`

Order of work: I read this file only after the first complete version of §§1–6 (06:42 UTC). Sections 1–6 of the first version
were therefore independent of it. The points below were then verified independently and merged into §§1–6.
- **D2–D3 (Theorem L, Cor L$_d$).**
  - The blind reconstruction proves uniqueness from periodic gaps: a nested-interval lemma with $\eta=\frac1{8d}$, $k_1\ge9W$ and
    ratio $\ge4d+1$, plus Benedicks' argument. This is §2.2(a)–(b) here. I agree, and it makes (L2) and the growth condition of
    Cor L$_d$ superfluous.
  - The blind reconstruction does not mention Nazarov §3.5 (§2.1).
  - It also does not draw the consequences for Riesz skeletons, Remark B.3, Cor L.2 and §9 M1 (§2.2(c) and items 3–5). Those
    are this audit's.
- **D4 (Theorem H).** The blind reconstruction drops $\mathbb Q$-independence by lifting through box coordinates under (S1). I agree
  (§3.13), and I withdraw my first-version remark that the hypothesis is essential.
- **D1 (Theorem B).** The blind reconstruction gives a different proof (a Lipschitz map into indicators of $L^2(K)$, plus
  $\|\Phi_x-\Phi_y\|_{L^1}=\|\Phi_x-\Phi_y\|_{L^2}^2$). It does not affect the verdict here.
- No point of the blind reconstruction contradicts a VALID verdict above.
