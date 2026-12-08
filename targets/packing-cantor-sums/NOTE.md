STATUS (2026-12-08 05:50 PT): VERIFIED (hostile + blind): Theorem A (P^s(C_a+C_b) > 0 for a.e. pair, d_a + d_b < 1), critical line negative for every pair, finiteness, density criterion. §6 (fixed pair: exact reduction to a shrinking-target sum; Liouville obstruction) VERIFIED (06:06 PT, blind E level 2). N191 PARTIAL; fixed irrational pair open.

# packing-cantor-sums — locked note (catalogue P058-Q4 / problem N191)

Status: STILL OPEN (subcritical case s < 1, fixed pair (a, b)). Critical case s = 1 is settled negatively (see 2.4, 3, ledger L3).
Version: v1 (2026-12-08), written by note-writer / constructor A. Supporting proofs: `constructor_A.md`.

---

## 1. Source

F. Nazarov, Y. Peres, P. Shmerkin, "Convolutions of Cantor measures without resonance", Israel J. Math. 187 (2012), 93–116,
arXiv:0905.3850 (catalogue `catalog/papers/P058.md`, TeX `data/src/P058/main.tex`, arXiv v1, 21 pp.).

Verbatim question: Section 5 "Remarks and open questions", paragraph "Natural measures on C_a + C_b", p. 19 of arXiv v1
(`main.tex` lines 1110–1118):

> \textbf{Natural measures on $C_a + C_b$}. Besides $\mu_a * \mu_b$, other possible natural measures on $C_a+C_b$ are the
> restrictions of Hausdorff and packing measures in the appropriate dimension. However, Ero\v{g}lu \cite{Eroglu2007} proved that
> \[ \mh^{d_a+d_b}(C_a+C_b) = 0, \]
> for all $a,b$ such that $d_a+d_b\le 1$. We do not know whether $C_a+C_b$ has positive $d_a+d_b$-dimensional packing measure
> when $\log b/\log a$ is irrational (it is easy to see that it is finite).

Definitions used by the source (Section 1, p. 1, `main.tex` lines 117–137; abstract lines 84–91):

> Given $0<a<1/2$, let $C_a$ be the Cantor set obtained by starting with the closed unit interval, removing a central open
> interval of length $1-2a$, and continuing this process inductively on each of the remaining intervals. Formally,
> \[ C_a = \left\{ (1-a) \sum_{j=0}^\infty \omega_j a^j : \omega_j\in\{0,1\} \textrm{ for all } j \right\}. \]
> The set $C_a$ supports a natural probability measure $\mu_a$ which assigns mass $2^{-n}$ to each interval of length $a^n$ in
> the construction. [...] it is the normalized restriction of $\dim_H(C_a)$-dimensional Hausdorff measure to $C_a$. It is also
> the distribution of the random infinite sum $(1-a) \sum_{j=0}^\infty \omega_j a^j$ [with fair independent bits].

The notation $d_a$ is used throughout for $\dim_H C_a = \log 2/\log(1/a)$ (e.g. Section 1, "the subcritical case $d_a+d_b<1$",
line 165). Openness block: `catalog/openness/G_prob_comb.md`, entry "P058-Q4", status STILL OPEN (searches of 2026-12-06).

## 2. Precise statement

### 2.1 Objects
- $0<a,b<1/2$; $C_a=\{(1-a)\sum_{j\ge0}\omega_ja^j:\omega_j\in\{0,1\}\}\subset[0,1]$, convex hull $[0,1]$, attractor of
  $f_{a,0}(x)=ax$, $f_{a,1}(x)=ax+1-a$; strong separation holds since $a<1/2$.
- $d_a=\log2/\log(1/a)\in(0,1)$ (so $a^{d_a}=1/2$); $s:=d_a+d_b$; $\theta:=\log b/\log a$.
- $\mu_a$ = law of $(1-a)\sum_j\omega_ja^j$ with i.i.d. fair bits; $\mu_a(f_{a,u}[0,1])=2^{-|u|}$.
- $K:=C_a+C_b\subset[0,2]$; $E:=C_a\times C_b$; $\eta:=\mu_a\times\mu_b$ (Ahlfors $s$-regular on $E$);
  $\Pi(x,y)=x+y$; $\nu:=\mu_a*\mu_b=\Pi_\#\eta$, $\operatorname{supp}\nu=K$.
- More generally $\nu^\lambda:=\mu_a*(\mu_b\circ S_\lambda^{-1})$, $S_\lambda(x)=\lambda x$, supported on $C_a+\lambda C_b$.

### 2.2 Packing measure (normalisation as in Mattila, *Geometry of sets and measures*, §5.10)
$P^s_0(A)=\lim_{\delta\to0}\sup\{\sum_i(2r_i)^s:\ \{B(x_i,r_i)\}$ disjoint closed balls, $x_i\in A$, $r_i\le\delta\}$;
$P^s(A)=\inf\{\sum_iP^s_0(A_i): A\subset\bigcup_iA_i\}$. $P^s$ is a Borel regular measure; $P^s\le P^s_0$; $P^s(tA)=t^sP^s(A)$;
$P^s(f(A))\le \mathrm{Lip}(f)^sP^s(A)$. Positivity is insensitive to the normalisation.

### 2.3 Density theorem used (Taylor–Tricot 1985, Trans. AMS 288, Thm 5.4; Mattila Thm 6.11)
For a finite Borel measure $\nu$ on $\mathbb R^n$ let $\Theta^s_*(\nu,x)=\liminf_{r\to0}\nu(B(x,r))/(2r)^s$. There is
$c=c(s,n)>0$ such that for every $A\subset\mathbb R^n$ and $0<\lambda<\infty$:
(1) if $\Theta^s_*(\nu,x)\le\lambda$ for all $x\in A$, then $\nu(A)\le c^{-1}\lambda P^s(A)$;
(2) if $\Theta^s_*(\nu,x)\ge\lambda$ for all $x\in A$, then $\nu(A)\ge c\,\lambda P^s(A)$.
(Mattila states it with $c=1$; we only use that some $c>0$ works.) Consequence used throughout: if
$\Theta^s_*(\nu,\cdot)<\infty$ on a set of positive $\nu$-measure, then $P^s(\operatorname{supp}\nu)>0$.

### 2.4 Interpretation fixed
- **Critical case $s=1$.** On compact subsets of $\mathbb R$, $P^1\le$ Lebesgue measure $\mathcal L$, and $\mathcal L=\mathcal H^1$.
  Eroğlu's theorem (3.2 below) covers $s=1$, so $P^1(C_a+C_b)=\mathcal L(C_a+C_b)=0$ for **every** pair with $d_a+d_b=1$
  (rational or irrational $\theta$). The literal question has a **negative** answer at $s=1$ (ledger L3). The source writes
  "$\le1$" only when quoting Eroğlu; the packing question has content only for $s<1$.
- **Main question (Q).** For $0<a,b<1/2$ with $s=d_a+d_b<1$ and $\theta\notin\mathbb Q$: is $P^s(C_a+C_b)>0$? The intended
  reading is "for every such pair". Weaker versions: (Q-ae) for Lebesgue-a.e. pair; (Q-ex) for an explicit pair; (Q-dio) under
  a Diophantine condition on $\theta$.
- **Rational $\theta$ is genuinely excluded:** then $P^s(C_a+C_b)=0$ (ledger L4), so irrationality is necessary.
- Ambiguity noted: "positive packing measure" could mean $P^s|_{K}$ is not the zero measure (what we use), or that it is
  equivalent to $\nu$; the source means the former.

## 3. Known results (exact statements; verification level noted)

3.1 **Dimension.** Peres–Shmerkin, "Resonance between Cantor sets", ETDS 29 (2009) 201–221: for $\theta\notin\mathbb Q$ and all
$\lambda\neq0$, $\dim_H(C_a+\lambda C_b)=\min(s,1)$; if $\theta\in\mathbb Q$ and $s\le1$ then $\dim_H(C_a+C_b)<s$ (as quoted in
NPS, `main.tex` lines 183–188 and 310–313). NPS Theorem 1.1 (`main.tex` lines 229–235): for $\theta\notin\mathbb Q$ and
$\lambda\ne0$, $D(\nu^\lambda)=\min(s,1)$ for correlation, Hausdorff and packing dimension; also
$\dim_{loc}\nu=\min(s,1)$ $\nu$-a.e. (lines 296–303). Their method: submultiplicativity $\tau_{m+n}(s)\le A\tau_n(s)\tau_m(R^ns)$
with a constant $A>1$ (eq. (3.1), line 645) plus Furman's theorem. This only gives $\tau_n=a^{ns+o(n)}$.

3.2 **Hausdorff measure zero.** K. I. Eroğlu, "On the arithmetic sums of Cantor sets", Nonlinearity 20 (2007) 1145–1161,
arXiv:math/0610891 (checked in the arXiv v1 text). Theorem 2.1: $\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$ iff for
every $\varepsilon>0$ there exist two distinct $\varepsilon$-relatively close $\varepsilon$-squares. There is no dimension
hypothesis; the "if" direction is Prop. 2.10 (upper $s$-density of $\nu$ is $\infty$ at $\nu$-a.e. point) plus Cor. 2.11
(Rogers–Taylor). Theorem 2.13: for homogeneous Cantor sets with hull $[0,1]$ and orientation-preserving maps (this includes
$C_a$, $C_b$), $\mathcal H^{d_\lambda+d_\gamma}(C_\lambda+C_\gamma)=0$. The near-coincidences used are the corner pieces
$i_R^n\times j_L^m$ and $i_L^n\times j_R^m$ with $a^n/b^m\to1$. This holds for all $a,b\in(0,1/2)$.

3.3 **Finiteness.** $P^s(C_a+C_b)<\infty$; in fact $P^s_0(C_a+C_b)\le 4\cdot8^s$ (proof in `constructor_A.md` §2).

3.4 **Almost every projection (PSS).** Y. Peres, K. Simon, B. Solomyak, "Self-similar sets of zero Hausdorff measure and positive
packing measure", Israel J. Math. 117 (2000) 353–379. They give a general complement to Marstrand's theorem: if
$A\subset\mathbb R^2$ is Borel with $\mathcal H^s(A)>0$, $0<s<1$, then $P^s(\mathrm{proj}_\theta A)>0$ for Lebesgue-a.e. $\theta$.
A transversal one-parameter version also bounds the exceptional set: $\dim_H\{\lambda:P^{\sigma(\lambda)}(\Pi_\lambda A)=0\}\le\sigma_{\max}$.
Verified second-hand only: Mattila's survey (Publ. Mat. 48 (2004), Corollary after Thm 2.2) and the exposition in a 2013 Oulu
master's thesis (Thms 4.1, 4.5, 4.7). For $A=E$ this gives $P^s(C_a+\lambda C_b)>0$ for a.e. $\lambda>0$, for all $a,b$ (even
rational $\theta$). A published review of PSS notes that exhibiting explicit parameters for their self-similar examples was then
unsolved. The present question is the analogous "explicit parameter" problem ($\lambda=1$).

3.5 **Related, not directly applicable.** Schief: a self-similar set in $\mathbb R$ has $\mathcal H^s>0$ iff OSC holds;
$C_a+C_b$ is not self-similar when $\theta\notin\mathbb Q$. Exact packing measure of single central Cantor sets (Feng 2003; a
2012 JMAA paper on central Cantor sets) concerns $C_a$, not sums. Eroğlu Thm 2.15: $\mathcal H^s(\mathrm{proj}_\theta E)>0$ for
a.e. $\theta$ if $s<1/2$. The openness check (2026-12-06) found no paper on packing measure of $C_a+C_b$.

## 4. Case split / sub-questions
- S0: $s=1$. Settled: $P^1=0$ (L3).
- S1: $s<1$, $\theta\notin\mathbb Q$, every pair. **Open target.**
- S2: $s<1$, Lebesgue-a.e. pair, or a.e. $b$ for fixed $a$. Proved in `constructor_A.md` §5 (L6, pending audit).
- S3: explicit pairs or Diophantine $\theta$. Open. Reduced exactly to a weighted shrinking-target sum along the rotation orbit
  (L8), with missing lemma ML / ML-E (L11).
- S4: reformulations. Sufficient: $\liminf_{r\to0}r^{-s}C_\nu(r)<\infty$, where $C_\nu(r)=\int\nu(B(x,r))\,d\nu(x)$ (L5).
  Weaker sufficient: $\limsup_n\eta\{M_n\le L\}>0$ for the overlap count $M_n$. Necessary for $P^s(K)=0$:
  $r^{-s}C_\nu(r)\to\infty$.
- S5: small $s$ ($s<1/2$): random-overlap heuristics are most favourable; still open for fixed pairs.

## 5. Forbidden / false routes
- F1. Frostman or upper-density bounds for $\nu$ at dimension $s$: false; $\Theta^{*s}(\nu,x)=\infty$ $\nu$-a.e. (Eroğlu Prop. 2.10).
- F2. NPS cocycle plus Furman as is: submultiplicativity has a constant $A>1$, so it controls $\frac1n\log\tau_n$ only. It
  cannot give $\tau_n\le Ca^{ns}$.
- F3. "a.e. $\lambda$ ⟹ $\lambda=1$": the bad set $\{\lambda:P^s(C_a+\lambda C_b)=0\}$ is null and invariant under
  $\lambda\mapsto\lambda a^nb^m$ ($n,m\in\mathbb Z$; by $C_a+\lambda a^nb^{-m}C_b\supseteq a^n(C_a+\lambda C_b)$). A null
  invariant set may contain the orbit of 1, and Baire arguments give only residual good sets. New input is needed.
- F4. Uniform cross-correlation bounds $\Gamma(\lambda,\rho)\le C\rho^{s+\delta}$ uniformly in the relative-scale parameter
  $\lambda$: false. At the corner alignment $\lambda_*=(1-a)/(1-b)$ one has $\Gamma(\lambda_*,\rho)\ge\rho^s/36$
  (constructor_A Lemma 6.2(b)), and the spike heights are correlation ratios of the same problem (Lemma 6.2(c)). For very
  Liouville $\theta$ even $\sup_nE(a^n)=\infty$ (Prop. 6.4), so only $\liminf$ arguments can work for all irrational $\theta$.
- F5. Treating $C_a+C_b$ as self-similar (Schief/Bandt–Graf for packing): false for $\theta\notin\mathbb Q$.
- F6. Fourier decay: $\nu$ is singular for $s<1$, and Fourier information does not see lower densities at dimension $s$.

## 6. Claims ledger (pointers to `constructor_A.md`; nothing below has been audited yet)
| id | claim | tag | where |
|----|-------|-----|-------|
| L1 | $P^s_0(C_a+C_b)\le4\cdot8^s$, so $P^s(C_a+C_b)<\infty$, all $a,b$ | [proved] | A §2 |
| L2 | $\mathcal H^s(C_a+C_b)=0$, all $a,b\in(0,1/2)$ | [conditional on Eroğlu Thm 2.13, checked statement] | NOTE 3.2 |
| L3 | $d_a+d_b=1$ ⟹ $P^1(C_a+C_b)=\mathcal L(C_a+C_b)=0$ | [proved, conditional on L2] | A §3 |
| L4 | $\theta\in\mathbb Q$, $s\le1$ ⟹ $P^s(C_a+C_b)=0$ | [conditional on Peres–Shmerkin dimension drop + $\dim_P=\dim_H$ for self-similar sets] | A §3.2 |
| L5 | Reduction: $\liminf_r r^{-s}C_{\nu}(r)<\infty$ ⟹ $P^s(\operatorname{supp}\nu)>0$; $P^s(\operatorname{supp}\nu)=0$ ⟹ $r^{-s}C_\nu(r)\to\infty$; overlap-count version | [proved] | A §4 |
| L6 | **Thm A**: for every $a\in(0,1/2)$ and Lebesgue-a.e. $b$ with $d_a+d_b<1$: $P^s(C_a+C_b)>0$; hence for a.e. pair | [proved] (pending audit) | A §5 |
| L7 | For a.e. $\lambda$, $P^s(C_a+\lambda C_b)>0$ (all $a,b$, $s<1$) | [known: PSS 2000]; A §5.4 Remark (3) sketches the same argument (not written in full) | A §5.4 |
| L8 | Fixed pair: exact identity $r^{-s}C_\nu(r)=R(r)+\frac18\sum_{j,k}\lambda_{jk}^{d_b}g(\lambda_{jk},r/a^j)$, $0\le R\le C_R$, $\lambda_{jk}=b^k/a^j$ (rotation orbit); mean transversality $\int g(\cdot,\rho)\lesssim\rho^{1-s}$; corner spike $g\ge1/36$ near $\lambda_*$; spike heights $=a^{-s}E_{\lambda'}$ | [proved] | A §6.1–6.3 |
| L9 | Numerics: $E(r)=r^{-s}C_\nu(r)$ stays in $[0.56,1.25]$ over 14–27 levels for five irrational pairs with $s\le0.8$ (quasi-periodic, period set by the rotation); grows for rational pairs, at $s=1$, and transiently for a near-rational pair; inconclusive at $s\approx0.9$; local densities agree | [numerical] | A §7 |
| L10 | If $\limsup_q q^{-1}\log(1/\|q\alpha\|)=\infty$ ($\alpha=1/\theta$), then $\sup_n a^{-ns}C_\nu(a^n)=\infty$; for badly approximable $\alpha$ the corner-window visit count is $O(1+\log^*n)$ | [proved] | A §6.3–6.4 |
| L11 | Missing lemma ML: $\liminf_na^{-ns}C_\nu(a^n)<\infty$; stronger ML-E: $\iint\max(|x-y|,\delta)^{-s}d\nu\,d\nu=O(\log1/\delta)$ (sharp, scale-averaged form of NPS correlation dimension $=s$). ML-E ⟹ ML ⟹ $P^s>0$; $P^s=0$ ⟹ ML-E fails | implications [proved]; ML, ML-E [open] | A §6.4 |
