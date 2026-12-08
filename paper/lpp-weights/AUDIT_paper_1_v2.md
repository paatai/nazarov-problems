# Paper audit 1 (version 2) — paper/lpp-weights

- Paper: "Exponentially many maximal paths in directed last-passage percolation with countable or unbounded weights",
  `paper/lpp-weights/main.tex` / `main.pdf`, **version 2** (29 pp.), commit 195c487c.
- md5 checked at the start and again at the end: `main.tex` 3161a08918954b1e80164f5a5629a9fb (matches), `main.pdf`
  d6f6046ef005c941335ff42a36d96f8c (matches).
- Independent of paper audit 2 v2 (not read).
- Version 1 for comparison: commit 724d6d11, extracted with `git show` into a private directory in /tmp (md5
  a5e1db004bfacedaca184ed9fbf4efac).
- Status: **COMPLETE**

## Verdict: PASS

The mathematics new or changed in version 2 is correct, and I found no error, gap, wrong citation or misleading wording that
needs a fix. I checked every line of the following, re-deriving every constant: Theorem 1.1 (both directions), Theorem C,
all of Section 9, Remark 7.2 (a) (including the version without a moment assumption) and (b), Sections 5–6 restated under (M), and the
hostile-audit fixes F1–F5. The paper labels Remark 9.14 an outline ("along the following lines", "We do not give the details"), and
nothing depends on it. The abstract, introduction, credits, novelty sentence and open questions match what is proved. The credits to
DKNPS and to Nakajima are precise, the description of version 1 is accurate, and the open problems are stated. My own literature search
found no extension of DKNPS to countable or unbounded weights. It found two recent preprints on the probability that a corner path is
a geodesic (2025, 2026). Both assume an exponential moment, so they do not affect the novelty of Proposition B, but citing them is
suggested below. The bibliography is correct. The author line is exactly "Curated by Paata Ivanisvili", the final acknowledgment line
is the only mention of software tools, and the paper contains no e-mail address and no URL. A fresh build (four passes) has a clean log
and 29 pages, and it is identical to the committed PDF up to dates and /ID. All commands of `code/RUNS.txt` were rerun, and the six
stored output files were reproduced byte for byte, and all 60 entries of Table 4 match. An independent brute-force check of `code/lower_tail.py`
(510 boxes with sides up to 8, including planted very negative weights) found 0 mismatches.

Required fixes: **0**. Optional suggestions: 4.

## Required fixes

None.

## Optional suggestions

1. **Remark 9.14 (l. 856–857): say "sketch" in the title, and restrict to chords of one type.** The remark is already presented as an
   outline, but its title "a variant" does not say so. The last step of the outline uses a laminar family, which needs chords of a
   single type: a lower and an upper chord whose heights are distinct elements of $4\mathbb Z$ can cross. For the profile
   $g=0,1,2,3,4,3,2,1,0,1,2,3,4$, the lower chord $(0,8)$ of height $0$ and the upper chord $(4,12)$ of height $4$ have inner index
   sets $\{1,\dots,7\}$ and $\{5,\dots,11\}$. Their families are still disjoint, by the mixed case of Lemma 9.5(c).
   - Old: `\begin{remark}[a variant]\label{rem:variant}`
   - New: `\begin{remark}[a variant, sketched]\label{rem:variant}`
   - Old: `using only chords whose heights are multiples of $4$, along the following lines.`
   - New: `using only chords of one type whose heights are multiples of $4$, along the following lines.`

2. **§1.3, paragraph "The lower tail" (l. 129), flagged item 8.** The one-family estimate also uses the finiteness of $\E\omega_0$ and
   $\Delta$ (dominated convergence for $\tilde\Delta_K\to\Delta$, and the threshold $\E\omega_0+\tau$), as Remark 9.10 says. Aligning
   the introduction with it:
   - Old: `and this uses the lower tail only through Markov's inequality for the deficits $(-K-\omega_z)^+$ below a level $-K$; portions that are not typical are rare.`
   - New: `and, beyond the finiteness of $\E\omega_0$ and $\Delta$, this uses the lower tail only through Markov's inequality for the deficits $(-K-\omega_z)^+$ below a level $-K$; portions that are not typical are rare.`

   The abstract ("uses the lower tail only through its integrability") is accurate as it stands.

3. **§1.5 (l. 149): related work on corner paths.** Two recent preprints study the probability that a corner path is the geodesic:
   - T. Alberts, R. Basu, S. Groathouse and X. Shen, arXiv:2502.00942 (2025): $d=2$, non-negative continuous weights with an exponential
     moment. For exponential weights this probability is $(4/e^2)^{n+o(n)}$.
   - S. McKeown and S. Nakajima, arXiv:2608.11378 (2026): $d\ge2$, assuming an exponential moment, a lower-tail condition and
     "tiltability". They show $\Prob(\text{corner path is a geodesic})\ge e^{-dn(I(\mu)+\delta)}$, with $I$ Cramér's rate function and
     $\mu$ the time constant, and that paths with linearly many corners are exponentially less likely.

   Under their assumptions this probability decays exponentially, which agrees with Remark 9.12(2) and with Theorem 1.1. Proposition B
   covers the complementary regime, where $\omega_0^+$ has no exponential moment, so the claim "no statement of the type of
   Proposition B" remains accurate. The mechanism is close enough that a pointer would help readers. Suggested insertion in l. 149, after
   `In last passage, large weights attract maximal paths, which is the mechanism of Proposition~\ref{prop:B}.`:
   - New: `Under an exponential moment and further assumptions, the probability that a corner path is a maximal path decays exponentially, at a rate given by the large deviations of sums of i.i.d.\ weights at the time constant \cite{ABGS,MN}; Proposition~\ref{prop:B} concerns laws without an exponential moment of $\omega_0^+$.`
   - New bibliography items (before `[CPV]` and after `[Mar06]`, respectively):
     `\bibitem[ABGS]{ABGS} T.~Alberts, R.~Basu, S.~Groathouse and X.~Shen, \emph{Large deviations of geodesic midpoint fluctuations in last-passage percolation with general i.i.d.\ weights}, preprint, arXiv:2502.00942 (2025).`
     and
     `\bibitem[MN]{MN} S.~McKeown and S.~Nakajima, \emph{On the most likely geodesic in last passage percolation}, preprint, arXiv:2608.11378 (2026).`

4. **PDF metadata (after l. 9).** Creator and Producer are empty, but the PDF information dictionary still contains the typesetting
   engine's standard banner key, which names the engine and the distribution (no company name). The committed PDF has the same key. 24
   of the 83 papers in `paper/` remove it with one preamble line, and the same line could be added here:
   - Insert after l. 9 (`\hypersetup{...}`): `\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi`

## 1. Mathematics: new and changed statements, line by line

### 1.1 Theorem 1.1 (l. 88–90; proof l. 123–125)
- *Sufficiency.* If $\E e^{t\omega_0^+}<\infty$ for some $t>0$, then (H) holds, since $\E\omega_0^-\le\E|\omega_0|<\infty$ and
  non-degeneracy is assumed. Theorem C then gives (T1) and (T2). Correct.
- *Necessity.* If $\E e^{t\omega_0^+}=\infty$ for every $t>0$, Proposition B applies. It needs only $\E|\omega_0|<\infty$, and the law
  need not be atomic. Part (i) contradicts (T1) for every $\delta$, and part (ii) contradicts the conclusion of (T2) for every
  $\beta\in(0,1-1/d)$, so the statement (T2) ("for every $\beta>0$ …") fails. Hence each of (T1) and (T2) separately is equivalent to the
  exponential moment, as stated.
- Proposition B and its proof (§8, l. 609–650) are unchanged from version 1 apart from cross-references. I re-read both mechanisms: the
  straight path closed by a large weight at its end for (i), and the staircase with large weights at its $d-1$ corners for (ii). I also
  re-read the two cases ($\int_0^\infty\Prob(\omega_0^+>s)^{1/d}ds$ finite or infinite) and found no problem.
- Abstract wording "with probability $e^{-o(n)}$ along a subsequence": this is equivalent to Proposition B(i) ("for every $\delta>0$,
  $\ge e^{-\delta n}$ for infinitely many $n$") by a diagonal choice $n_j$ with $\delta=1/j$. Correct.

### 1.2 Theorem C (l. 119–121) and its proof (l. 852–854)
- (H) holds, so Theorems 9.11 and 9.13 give (M) and (M′). Every purely atomic, non-degenerate law is in exactly one of Case I or
  Case II, so Remark 7.2(a) (Theorems 5.2 and 6.4) gives (T2), and Remark 7.2(b) then gives (T1). Correct.
- Theorem C uses Remark 7.2(a) only under (H), that is, with $\E e^{t_0\omega_0^+}<\infty$. That form was already verified in
  version 1 (Remark 10.2 there), so Theorem C does not depend on flagged item 1. I verified item 1 independently in §1.7 below.
- "Theorem A is the special case of Theorem C in which, in addition, $\E e^{t\omega_0^-}<\infty$" (l. 127): correct, since
  $\E e^{t_0|\omega_0|}<\infty$ holds exactly when both one-sided exponential moments are finite (with $t=\min$ of the two exponents).

### 1.3 Section 9.1: profiles, chords, zigzag and final families (l. 662–744)
- *Definition 9.1 and the remarks after it.* Chord lengths are even and at least 2. For a lower chord, $u_{s+1}$ is an $i$-step and
  $u_t$ is transverse. Correct.
- *Lemma 9.2.*
  - (a): the type is read from $u_t$, the height is $g(t)$, and $s=\max\{h<t:g(h)=w\}$. Correct.
  - (b): correct.
  - (c): a transverse $t$ is the right end of a lower chord unless $g(t)$ is a new running minimum. There are exactly $-\min g$ such
    record times, so there are $b+\min g$ lower chords and, symmetrically, $a-\max g$ upper chords. The bound
    $\max g-\min g\le\max(a,b)$ follows from counting the steps between the argmin and the argmax. Correct.
- *Lemma 9.3.* Take the smallest argmax $h$ on $\{s,\dots,t\}$. Then $g(h-1)<g(h)>g(h+1)$, so $\pi_h$ is a turn. The lower chords
  assigned to it have distinct heights (by Lemma 9.2(b), since $h$ is a common inner index), with $1\le g(h)-w\le L/2\le(m-1)/2$.
  Upper chords are assigned to strict local minima, and no turn is of both kinds. Correct.
- *Definition 9.4 and Lemma 9.5.*
  - (a): replaced indices are even, so their neighbours are never replaced. Correct.
  - (b): $\phi$ takes the values $w-1,w$ (alternately) and $w-2$, respectively $w+1,w$ and $w+2$. There are
    $(L-1)+(L/2-1)=3L/2-2$ distinct sites, all on levels in $I(s,t)$, where $\phi(\pi_h)>w$, respectively $<w$. Correct.
  - (c), same type: Lemma 9.2(b) gives $w\neq w'$, so $|w-w'|\ge3$ and the value sets $V,V'$ (three consecutive integers each) are
    disjoint.
  - (c), mixed case (flagged item 3): $w+1\le g(h)\le w'-1$, so $\max V=w<w'=\min V'$. This case needs no congruence.
  - Lemma 9.5(c) is correct.
- *Definition 9.6 and Lemma 9.7.*
  - (a): if $g(h)\le w$ for some $h>s_w$, then $g$ would revisit $w$. Moreover $L_w\ge g(N)-w$, and $w\mapsto s_w$ is injective
    since $g(s_w)=w$.
  - (b): $\sigma^*_k-\sigma_{k-1}=e_j$ and $\sigma_{k+1}-\sigma^*_k=e_i$.
  - (c): $\phi$ takes the values $w-1,w,w-2$, on levels where $g\ge w+1$. There are $|J_w|=\lfloor(L_w-1)/2\rfloor\le L_w/2$ starred
    sites, and families with $w\equiv w'\pmod 3$, $w\ne w'$ are disjoint.
  - Lemma 9.7 is correct.

### 1.4 Section 9.2: Lemma 9.8, Lemma 9.9, Remark 9.10 (l. 746–782)
- *Lemma 9.8* (flagged item 3, the union bound). The steps are:
  - Take a minimal cover of $U$; no interval of it contains another.
  - Order it by endpoints. $I_k\cap I_{k+2}\ne\emptyset$ would contradict minimality, so the odd- and even-indexed subfamilies are each
    pairwise disjoint, and one of them has total length at least $|U|/2$.
  - A family of disjoint intervals is encoded injectively by its $2q$ marked endpoints in $\{1,\dots,M\}\times\{\mathrm{left},\mathrm{right}\}$,
    with $q\le M/m$.
  - The count is $\sum_{k\le 2M/m}\binom{2M}{k}\le e^{2MH(1/m)}$ (valid since $1/m\le\frac12$), which is at most $e^{c_+\varepsilon M/4}$.
  - The per-family bound $e^{-c_+\ell}$ with $\ell\ge\varepsilon M/2$ comes from the last statement of Lemma 2.3: an upper deviation
    bound for i.i.d. copies, assuming only $\E e^{t_0\omega_0^+}<\infty$ and $\E|\omega_0|<\infty$.

  The total is $e^{-c_+\varepsilon M/4}$. Correct.
- *Lemma 9.9.* The steps are:
  - $\varepsilon_K=\int_K^\infty\Prob(\omega_0<-u)\,du\to0$.
  - $\tilde\Delta_K\to\Delta$ by dominated convergence, using the 1-Lipschitz map.
  - $\tilde\omega_0$ has two-sided exponential moments, so the main statement of Lemma 2.3 (mixed laws $\omega_0$ /
    $\max(\omega_0,\omega_0')$, lower deviations) applies to $\tilde Y$.
  - $Y\ge\tilde Y-\sum_{Z}D_z$, by $\max(p-q,r-v)\ge\max(p,r)-q-v$ for $q,v\ge0$.
  - $\E\tilde Y\ge(L-1)\E\omega_0+(L-2)\Delta/4\ge(L-1)(\E\omega_0+3\tau)$, which holds exactly when $L\ge3$ (and $L\ge m_2\ge4$).
  - Markov's inequality with $|Z|=3L/2-2\le\frac32(L-1)$ gives at most $3\varepsilon_K/(2\tau)\le\eta/2$.
  - Outside both events, $Y>(\E\omega_0+\tau)(L-1)$.
  - Part (b): $|J_w|\ge(L_w-2)/2$, $L_w\ge4$, $|Z_w|\le\frac32L_w$ and $e^{-\tilde cL_w}\le e^{-\tilde c(m_2-1)}\le\eta/2$.

  Correct.
- *Remark 9.10 (F1).* Accurate. The exhaustive list of uses of integrability (Lemma 9.8 through Lemma 2.3; the finiteness of
  $\E\omega_0$ and $\Delta$) is right. The reason "a single very negative weight at a site common to all members" is right: these are the
  sites $\sigma_k$ with $k\notin J$.

### 1.5 Theorem 9.11 (l. 786–820): constants re-derived
- *Constants.* $\beta'=\min(\beta,1/d)$; $\varepsilon=\beta'/4\le\frac18$; $m_1$ with $H(1/m_1)\le c_+\varepsilon/8$; $m_2$ for
  $\eta=e^{-1}$; $m=\max(m_1+1,m_2)$; $c_*=\min(c_+\varepsilon/4,\beta'/6)$; and $\kappa\le\min(\frac12,\beta'/(2m),c_*/4)$ with
  $H(\kappa)+\kappa\ln(d-1)\le c_*/2$. None depends on $x$, and $c_*$ does not depend on $\kappa$. Correct.
- *Step 1(i).* $a=x_i\ge n/d\ge\beta'n$ and $b\ge\beta n\ge\beta'n$. Lemma 9.3 gives
  $\lfloor(m-1)/2\rfloor|\mathrm{turn}_\pi|<\frac m2\kappa n\le\beta'n/4$ short chords, so $|\mathcal C|>3\beta'n/4$. Correct.
- *Step 1(ii).*
  - Apply Lemma 9.8 with $M=n-1$; $\{|U|\ge\varepsilon n\}\subset\{|U|\ge\varepsilon(n-1)\}$.
  - A non-typical chord in $\mathcal C$ has an atypical interval $I(s,t)$ of length $L-1\ge m-1\ge m_1$, and $t-1\in U$. The map
    $(s,t)\mapsto t-1$ is injective.
  - There are more than $\beta'n/2$ typical chords, and the pigeonhole principle gives $|\mathcal C^*|\ge\beta'n/6$.
  - $\mathcal C$ is deterministic, so $\mathcal R$ and $\mathcal C^*$ are functions of the weights on $\pi$.

  Correct.
- *Step 1(iii).* Correct, by Lemma 9.5(a).
- *Step 1(iv)* (flagged item 3, the conditioning).
  - The event $\{\pi\in\Pimax{x}\}\cap\mathcal R\cap\{\mathcal C^*=Q\}$ is contained in
    $\mathcal R\cap\{\mathcal C^*=Q\}\cap\bigcap_{Q}\{Y(s,t)\le(\E\omega_0+\tau)(t-s-1)\}$.
  - The first two events depend only on the weights on $\pi$. The $Y(s,t)$, $(s,t)\in Q$, depend on the pairwise disjoint sets
    $Z(s,t)$ off $\pi$ (Lemma 9.5(b),(c)). So the probability factorizes and is at most $\Prob(\mathcal R\cap\{\mathcal C^*=Q\})e^{-|Q|}$.
  - On $\mathcal R$, only $Q$ with $|Q|\ge\beta'n/6$ occur. Summing over them gives $e^{-\beta'n/6}$.

  Correct.
- *(5).* The bound is at most $2e^{-c_*(n-1)}$. Correct.
- *Step 2 (F2).* There are at most $d(d-1)^j\binom{n-1}{j}$ paths with $j$ turns, and
  $\sum_{j<\kappa n}\binom{n-1}j\le\sum_{j\le\kappa n}\binom nj\le e^{nH(\kappa)}$ for $\kappa\le\frac12$. The total is at most
  $2de^{c_*}e^{-c_*n/2}\le e^{-\kappa n}$ for $n\ge(4/c_*)\ln(2de^{c_*})$, since $\kappa\le c_*/4$. Correct.
- *Remark 9.12 (F4, F5).*
  - (1) is correct: no atoms are used, and $\kappa$ depends only on $\beta$, $d$ and the law.
  - (2): $(a,a)\in C_{1/2}$, and $\beta'=\frac12$. One turn is fewer than $2\kappa a$ once $a>1/(2\kappa)$, hence "for $a$ large".
    This agrees with the 2025 preprint of suggestion 3, which gives $(4/e^2)^{a+o(a)}$ for exponential weights.
  - The last sentence (F5) is accurate.

### 1.6 Theorem 9.13 (l. 830–848): constants re-derived (flagged item 3, Step 1)
- *Constants.* $m_1$ with $H(1/m_1)\le c_+/64$ (this is $c_+\varepsilon/8$ with $\varepsilon=\frac18$); $m=\max(m_1,m_2)$. Here no
  "$+1$" is needed, because $|I_w|=L_w$. Further, $c_\sharp=\min(c_+/32,1/6)$, and $\beta\le\min(\frac18,c_\sharp/4)$ with
  $H(\beta)+\beta\ln(d-1)\le c_\sharp/2$. Correct.
- *Step 1.*
  - $g(N)=2x_i-N>(1-2\beta)N\ge3N/4$.
  - There are $g(N)-m+1>3N/4-m$ values $w\in[0,g(N)-m]$, each with $L_w\ge m$.
  - $\Prob(\mathcal R^c)\le e^{-c_+N/32}$.
  - A non-typical $w$ has $s_w+1\in U$, and the map is injective. More than $3N/4-m-N/8$ values are typical, which is at least
    $N/2$ exactly when $N\ge8m$. Then $|\mathcal W|\ge N/6$.
  - The competitors have $N+1=n$ sites (Lemma 9.7(b)) and are disjoint (Lemma 9.7(c)). Lemma 9.9(b) applies since
    $L_w\ge m\ge m_2$.
  - The factorization is as in Theorem 9.11. (6) follows.

  Correct.
- *Step 2.* A path ending outside $C_\beta$ has fewer than $\beta N$ steps other than $e_i$. There are at most
  $d(d-1)^{\beta N}e^{NH(\beta)}$ such paths, and the total is at most $2de^{-c_\sharp N/2}\le e^{-\beta n}$ for $n$ large, since
  $\beta\le c_\sharp/4$. Correct.

### 1.7 Remark 7.2 (l. 601–607)
- *(a) without a moment assumption (flagged item 1).*
  - I re-checked Sections 4–6 under (M) alone. Lemma 5.1, Lemmas 6.1 and 6.3, and Theorems 5.2 and 6.4 take $\kappa$ from (M).
  - The remaining probabilistic inputs are exactly those listed in the remark, all valid for every law: $\Prob(\omega_0<-K)\to0$;
    $\Prob(\omega_0>s)\to0$ as $s\uparrow s^*$ in Case I; and $\Prob(1-\eta<\omega_0<1)\to0$ and $\Prob(\omega_0>1-\eta)\to p_1<1$ in
    Case II, where $p_1<1$ by non-degeneracy.
  - The results that Sections 4–6 cite from Sections 2–3 need no moments: the chain bound (Lemma 2.1, for indicator variables), the
    multi-valued map principle, the cost of monotone operations, and the geometric and local lemmas. The greedy bound (Corollary 2.2),
    Lemma 2.3 and Proposition 3.1 are not cited there, and $\E$ occurs only in the parenthetical at l. 439.

  The general statement is true. As STATUS notes, restricting it would change no theorem.
- *(b)* (flagged item 2).
  - $\delta\le\delta'/2$ and $n\ge2$ give $2^{\delta n}\le2^{\delta'(n-1)}$.
  - $\Pimax{x}\subset\Pimax{n}$ for the endpoint $x$ of a maximal path, since $\Wmax{x}=\Wmax{n}$.
  - There are $\binom{n+d-2}{d-1}\le n^{d-1}$ sites at level $n-1$ in $\mathbb Z_+^d$.
  - For $n$ large, $e^{-\beta n}+n^{d-1}e^{-\delta'(n-1)}\le e^{-\delta n}$ with $\delta=\frac12\min(\beta,\delta')$.

  Correct.

### 1.8 Sections 5–6 under (M), and F1–F5
- *F3.* The standing hypotheses (l. 439, 481) are "purely atomic, non-degenerate, (M)" plus the case hypothesis. $\kappa$ comes from (M)
  in Lemma 5.1 and Lemmas 6.1 and 6.3, and Theorems 5.2 and 6.4 state (M). All former references to Corollary 3.3 now point to (M).
  The constants of version 1 are unchanged, and no new constraint appears. The parentheticals "no moment assumption is used in this
  section" are true (see §1.7).
- F1 (Remark 9.10), F2 (Theorem 9.11, Step 2), F4 and F5 (Remark 9.12(2)) are present, worded as recorded in STATUS, and correct.
- Remark 3.4 (last sentence) and the definitions of (M) and (M′) (l. 339–351) are correct. "By Theorems 9.11 and 9.13, every
  non-degenerate law with $\E e^{t_0\omega_0^+}<\infty$ and $\E\omega_0^-<\infty$ satisfies (M) and (M′)" is exactly (H).

### 1.9 Remark 9.14 (l. 856–858), flagged item 4
- It is an outline, labelled as such by "along the following lines" and "We do not give the details", and nothing depends on it.
- Its explicit claims are true:
  - Two chords of the same type with distinct heights have nested or disjoint inner index sets.
  - Distinct heights in $4\mathbb Z$ differ by at least 4.
  - With Lemma 9.2(b) and the argument of Lemma 9.5(c), the families are pairwise disjoint.
- See suggestion 1 for the word "sketch" and the restriction to one type.

### 1.10 Section 10: "Heavy lower tails" (l. 948), Table 4 (l. 950–977), `code/lower_tail.py` (flagged item 10)
- *The laws.* $\E\omega_0^-=0.1\,\zeta(\alpha)<\infty$ for $\alpha>1$, while $\E(\omega_0^-)^2=0.1\sum_j(2j-1)j^{-\alpha}=\infty$ for
  $\alpha\le2$. Also $\omega_0^+\le1$. So Theorem A does not apply and Theorem C does. Correct.
- *Code review.* The dynamic program processes anti-diagonals, with exact `int64` weights, and the following hold:
  - $k<2^{49}$, so path weights have absolute value below $401\cdot2^{49}<2^{58}$ and cannot reach the sentinel $-2^{62}$ or
    overflow.
  - Ties are exact. Counts are stored in floating point, which is used only for $\log_2C$.
  - The turn recursion is $T_1(z)=\min(T_1(z-e_1),T_2(z-e_1)+1)$, restricted to predecessors attaining the maximum. This is valid
    because prefixes of maximal paths are maximal, and the origin is not a turn.
  - The sampling gives $\Prob(k\ge j)=j^{-\alpha}$, and the per-$(n,\text{law})$ seeding is reproducible.

  Correct.
- *Independent check.* `code_audit1_v2/check_mt_independent.py` enumerates all monotone paths with exact integer sums. On 360
  random boxes with sides up to 8 for the three laws, plus 150 boxes with very negative weights planted off one column (which forces
  maximal paths with few turns), it found 0 mismatches in $C$ or $MT$. The output is in `check_mt_independent.txt`.
- *The text.*
  - "agrees with brute-force enumeration on 900 random boxes with sides at most 6" is confirmed by the rerun of `validate`.
  - The minimum and the 1% quantile of $MT/n$ increase with $n$ for all three laws. Confirmed.
  - "The proof of Theorem 9.11 gives a much smaller $\kappa$" is accurate, and the caption says "numerical evidence only".

## 2. Consistency with version 1, numbering map, abstract, introduction, open questions

- *Word diff.* The word diff of version 1 (724d6d11) against version 2 shows only the changes listed in STATUS.md ("Version 2:
  changes").
- *Numbering map.* I built version 1 in /tmp and compared the `.aux` labels (`code_audit1_v2/numbering_map_check.txt`):
  - 46 labels are common to both versions. 43 keep their numbers. The other three are `rem:reduction` 10.2 → 7.2, §numerics 9 → 10
    and §open 10 → 11.
  - Removed: Corollary 1.1 (now Theorem 1.1) and Question 10.1 (answered).
  - New: Definitions/Lemmas/Remarks/Theorems 9.1–9.14, equations (5) and (6), Theorem C, Table 4 and Question 11.1. Their numbers
    are exactly those of the map.
  - Questions 10.3 and 10.4 became 11.2 and 11.3, checked in the text.

  The map in STATUS.md is correct.
- *§11, first sentence.* Theorem C answers version 1's Question 10.1, whose hypotheses were identical (purely atomic, non-degenerate,
  $\E e^{t_0\omega_0^+}<\infty$, $\E\omega_0^-<\infty$).
- *§1.5, description of version 1* (flagged item 6).
  - Version 1 contained Theorem A, Proposition B, and the equivalence (Corollary 1.1 there) under the extra assumption
    $\E e^{t\omega_0^-}<\infty$.
  - Its reduction (Remark 10.2 there) assumed $\E e^{t_0\omega_0^+}<\infty$, which matches "in a slightly weaker form".
  - It left the lower-tail question open and identified (M) as the missing step.

  All accurate.
- *Abstract.* Each sentence is supported:
  - the iff for integrable, purely atomic, non-degenerate laws (Theorem 1.1);
  - the Case I/II description (version 1);
  - "linearly many turns … outside an event of exponentially small probability" (Theorem 9.11, for non-degenerate laws that need not
    be atomic);
  - "uses the lower tail only through its integrability" (Remark 9.10);
  - the converse via a few large weights (Proposition B; see §1.1).
- *Introduction.*
  - §1.3, including "The lower tail", is correct (but see suggestion 2).
  - The sentence "Hence a fixed path with fewer than $\kappa\|x\|$ turns is maximal with probability at most $2e^{-c(\|x\|-1)}$, with
    $c$ independent of $\kappa$" is (5).
  - §1.6 (organization) matches the sections.
- *Open questions* (flagged item 9).
  - Question 11.1 is stated correctly. The reduction to (M) and (M′) is valid for every purely atomic, non-degenerate law, since
    Remark 7.2(a) holds without moments.
  - The uses of $\E\omega_0^-<\infty$ are listed correctly, with a pointer to Remark 9.10.
  - Removing $\E|\omega_0|<\infty$ from Theorem 1.1 would indeed also need Proposition B for non-integrable laws (Remark 8.1(2)).
  - Question 11.2 is unchanged.
  - The paragraph after Question 11.3 is accurate: Theorems 9.11 and 9.13 use no atoms (Remark 9.12(1)), so (M) and (M′) hold for
    $\frac12\delta_0+\frac12\mathrm{Unif}[1,2]$, and the missing piece is a substitute for the surgery.
- *Overclaiming.* None. What remains open is stated explicitly: a non-integrable lower tail, polynomial moments without a rate, and
  laws with a continuous part.

## 3. Credits and novelty

- *DKNPS.*
  - The quoted remark (§1.2) is correct.
  - "Lemmas 9, 10 and 12" are adapted in Case II and not needed in Case I.
  - "[DKNPS, Proposition 3]" is the absolute lower bound $\Prob(\Wmax{x}<\mu\|x\|)\le e^{-c\|x\|}$ with $\mu>\E\omega_0$. I checked it
    in the arXiv text (v1 numbering, as in the footnote). DKNPS derive their Corollary 5 (many turns) and their (T2)⇒(T1) step from it,
    so the novelty sentence "no proof … which avoids an absolute lower bound for $\Wmax{x}$ such as Proposition 3.1 or
    [DKNPS, Proposition 3]" is accurately targeted.
- *Nakajima* (flagged item 7). [Nak, Theorem 1] (arXiv:1709.03647v3 numbering; the journal data match) covers useful laws with an
  atom, where "useful" includes the finite mean. The conclusion is exponential growth of the number of self-avoiding optimal paths from
  $0$ to $Ne_1$, almost surely, with no rate. The proof is by resampling. The paraphrase is precise, and so is the comparison: "only
  assumed to be integrable" for the repelling tail, and "no bound on the probability of the exceptional event".
- *Credits to the first version and to the second pass* (§1.5) are accurate (see §2).
- *Own literature search* (December 2026).
  - *Citing works of DKNPS.* One index lists 6 and another 9. They are: Nakajima (FPP optimal paths, i.e. [Nak]; divergence of shape
    fluctuations), Fukushima–Junk (number of paths in oriented percolation as a zero-temperature limit), Berger–Torri (directed
    polymers in a heavy-tailed environment), Benjamini–Tzalik (number of shortest paths in graphs), Fukushima (a continuum directed
    FPP), a survey of Kesten's work, a list of his publications, and a thesis. None extends DKNPS to countable or unbounded weights, proves exponentially many
    maximal paths for heavy-tailed weights, or proves (M) or (M′) under an integrable lower tail.
  - *arXiv searches.* I searched for "number of maximal paths", "number of geodesics" with percolation, "number of optimal paths"
    (which returns [Zha], already cited and correctly described), "exponentially many" with geodesics, and Nakajima's recent preprints.
    These found the two corner-path preprints of suggestion 3:
    - Alberts–Basu–Groathouse–Shen (2025) assume an exponential moment, which they call essential, and continuous non-negative weights.
    - McKeown–Nakajima (2026) assume an exponential moment, a super-exponential lower tail and tiltability.

    Under these assumptions the corner path is a geodesic with exponentially small probability, consistent with Theorem 1.1.
    Proposition B treats exactly the regime they exclude, so the claim "no statement of the type of Proposition B" stands.
  - *Conclusion.* "As far as we can tell, Theorems 1.1, A and C, Proposition B, and Theorems 9.11 and 9.13 are new" is justified,
    and it is suitably hedged.

## 4. Bibliography

- *Items.* There are eleven, unchanged from version 1 except that [Nak] now also gives arXiv:1709.03647. I re-checked all of them
  against Crossref or arXiv metadata (authors, title, journal, volume, issue, pages, year): [CPV], [CGGK], [DKNPS] (Ann. Probab. 48
  (2020), no. 5, 2176–2188), [GK], [GGM], [KS], [Lac], [Mar02], [Mar06], [Nak] (J. Stat. Phys. 174 (2019), no. 2, 259–275,
  doi:10.1007/s10955-018-2179-6) and [Zha] (arXiv:1905.12819, 2019, still a preprint). All match. For [Lac] the issue number was taken
  from the version-1 audit record.
- *Theorem numbers.* [Nak, Theorem 1] and [DKNPS, Lemmas 9, 10, 12; Proposition 3] are correct for the cited versions.
- *No wrong citations.* Suggestion 3 would add two preprints.

## 5. Author line, acknowledgment, writing rule

- *Author line.* The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (the wrapper is the repository convention), and
  the PDF renders exactly "Curated by Paata Ivanisvili". The PDF Author metadata is exactly "Curated by Paata Ivanisvili", and the
  title metadata matches the title.
- *Acknowledgment.* There is one line, l. 1005, and it is the only mention of software tools in `main.tex` (I searched the whole
  source). `main.tex` contains no e-mail address and no URL.
- *Metadata.* Creator and Producer are empty. The engine banner key is discussed in suggestion 4.
- *Writing rule.* The prose is plain and precise. Claims that are not proved in the paper are labelled ("We do not give the
  details"; "numerical evidence only"). This report and the scratch files contain no company names and no e-mail addresses.

## 6. Compilation and code

- *Build.* A fresh copy of `main.tex` was built in /tmp with four passes. The log is clean: no warnings, no undefined references, no
  overfull or underfull boxes, and no rerun requests. The PDF has **29 pages**, and after normalizing the creation and modification
  dates and the trailer /ID it is identical to the committed `main.pdf`.
- *Rerun of `code/`.* I ran a copy in /tmp, pinned to 2 cores at nice 10, with `timeout 600` per command, using the commands of
  `code/RUNS.txt`. Every stored output was reproduced **byte for byte**:
  - `validate_output.txt` (2100 boxes): 0.7 s
  - `counts_output.txt` (Table 1): 1 min 30 s
  - `surgery_output.txt` (Table 2, four runs): 3 min 27 s
  - `propB_output.txt` (Table 3): 4.9 s
  - `lower_tail_validate.txt` (900 boxes, 0 mismatches): 2.0 s
  - `lower_tail_output.txt` (Table 4): 45 s

  Details are in `code_audit1_v2/rerun_all_code.txt`, `rerun_lower_tail_validate.txt` and `rerun_lower_tail_output.txt`.
- *Table 4.* All **60** entries agree with the rerun (`code_audit1_v2/table4_check.txt`).
- *Independent check of `lower_tail.py`.* 510 boxes, 0 mismatches (see §1.10).
- *Housekeeping.* An earlier import of `lower_tail` for the independent check created a byte-code cache in `code/`, which is
  git-ignored. I deleted it, and the check script now disables byte-code writing. `code/` is in its committed state, and `git status`
  shows only this report and `code_audit1_v2/` as new files from this audit.

## Confirmation round (version 2, revision 1)

- Revised paper: **version 2, revision 1**, commit 16c542bf, 29 pp.
- md5 checked at the start and again at the end: `main.tex` 39ba4b9f73f7f3e5a964c354cc27fd31 (matches), `main.pdf`
  8fff42deae9971d8d78b3a49327c06d4 (matches).
- Read: `REVISIONS.md`, section "Version 2, revision 1", and the diff of `main.tex` between 195c487c and 16c542bf (seven places, 7
  lines inserted and 6 deleted). The PDF was not diffed, and the other auditor's report was not read beyond what `REVISIONS.md` quotes.
- Status: **COMPLETE**

### Verdict: PASS

Every change is correct and introduces no error or overclaim. My suggestions 1, 2 and 4 are applied as proposed. A fresh build is
clean, has 29 pages and correct metadata, and is identical to the committed PDF up to dates and /ID. Every command of `code/RUNS.txt`,
including both runs of `lower_tail.py`, reproduces its stored output byte for byte. No problem remains.

### C1. The changes in `main.tex`

Line numbers are those of revision 1; every line after the old l. 9 moved down by one.

1. *Preamble, l. 10 (my suggestion 4).* The line proposed in suggestion 4 is inserted verbatim. The engine banner key is gone from the
   PDF, and nothing else in the PDF information dictionary changed.
2. *Abstract, l. 59 (other auditor, required fix R1).* "Conversely, if $\E|\omega_0|<\infty$ and $\E e^{t\omega_0^+}=\infty$ for every
   $t>0$, …". These are exactly the hypotheses of Proposition B, which does not need an atomic law, so the abstract no longer states
   the converse more generally than it is proved. Correct.
3. *§1.2, l. 93 (other auditor, O3 reworded).* "Theorem 1.1 follows from the second and the third of the three results below,
   Proposition B and Theorem C. The first one assumes two-sided exponential moments." Correct. The proof of Theorem 1.1 (l. 124–126)
   uses only Theorem C (sufficiency) and Proposition B (necessity). The three results appear in the order Theorem A (l. 95),
   Proposition B (l. 107), Theorem C (l. 120), and the later sentences "The second result …" (l. 105) and "The third result …"
   (l. 118) still refer to the right statements.
4. *§1.3, "The lower tail", l. 130 (my suggestion 2).* Inserted verbatim: "and, beyond the finiteness of $\E\omega_0$ and $\Delta$,
   this uses the lower tail only through Markov's inequality …". Correct, and now consistent with Remark 9.10.
5. *Remark 9.14, title, l. 857 (other auditor, R2).* `[a variant; sketch]`. This is the title change of my suggestion 1 in slightly
   different words (I proposed "a variant, sketched"); both say that the remark is a sketch.
6. *Remark 9.14, text, l. 858 (my suggestion 1, and R2).* "using only chords of one type whose heights are multiples of $4$" is
   verbatim from suggestion 1, and the remark now ends "This is only a sketch; we do not give the details, and nothing else in the
   paper depends on this remark." Correct. Chords of one type are what the next sentence ("Two chords of the same type …") and the
   laminar-family step need. The label `rem:variant` is referenced nowhere, and no proof uses the remark.
7. *§11, after Question 11.1, l. 992 (other auditor, O4).* "Our proofs of them use $\E\omega_0^-<\infty$ in Lemma 9.9, in Lemma 9.8
   (through the last statement of Lemma 2.3), and through the finiteness of $\E\omega_0$ and $\Delta$ (Remark 9.10)." Correct. The
   last statement of Lemma 2.3 assumes $\E e^{t_0\omega_0^+}<\infty$ and $\E|\omega_0|<\infty$, the proof of Lemma 9.8 uses it, and
   the list now coincides with Remark 9.10.

No other line changed, so no statement, proof, constant, rate, reference or table is affected. Changes 2, 3, 4 and 7 make claims more
precise and changes 5 and 6 make a claim weaker, so none of them overclaims. All 74 labels keep the numbers and pages they had in my
build of version 2.

### C2. My suggestions

- *Adopted:* 1 (with the title wording of R2; see C1, item 5), 2 and 4. All three are correctly applied.
- *Not adopted:* 3 (a pointer to two recent preprints on corner paths, with two new references). It was optional, and the reason given
  in `REVISIONS.md` is acceptable: it is new related-work content rather than a correction, and the novelty claim stands without it.
  This does not affect the verdict.

### C3. Build, metadata, author line, acknowledgment

- *Build.* `main.tex` of commit 16c542bf was built in a fresh directory in /tmp with four passes. Every pass exited normally, and the
  auxiliary file was identical after passes 2, 3 and 4. The log has no warnings, no undefined references, no overfull or underfull
  boxes and no rerun requests.
- *PDF.* It has **29 pages**. After normalizing the creation and modification dates and the trailer /ID, it is byte-identical to the
  committed `main.pdf` (525980 bytes each). The title metadata is the paper's title and the Author metadata is exactly "Curated by
  Paata Ivanisvili". Creator and Producer are empty, there is no custom metadata and no metadata stream, and the engine banner key is
  absent.
- *Text.* The new passages appear in the text of the PDF on pp. 1, 2, 3, 25 and 28.
- *Author line.* Unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 52), rendered exactly "Curated by Paata
  Ivanisvili".
- *Acknowledgment.* Unchanged (l. 1006, p. 28). It is still the only mention of software tools in `main.tex` and in the text of the
  PDF, and neither contains an e-mail address or a URL.

### C4. Code

`code/` did not change between 195c487c and 16c542bf. I reran every command of `code/RUNS.txt` on a copy in /tmp, pinned to 2 cores
at nice 10, with `timeout 600` per command and byte-code writing disabled. All nine commands exited with status 0, and all six stored
output files were reproduced **byte for byte**:

- `lower_tail_validate.txt` (900 boxes, 0 mismatches): 0.5 s
- `lower_tail_output.txt` (Table 4): 46 s
- `validate_output.txt` (2100 boxes, 0 mismatches): 0.7 s
- `propB_output.txt` (Table 3): 4.9 s
- `counts_output.txt` (Table 1): 1 min 24 s
- `surgery_output.txt` (Table 2, four runs): 3 min 19 s

`code/` is still in its committed state, with no byte-code cache. Apart from this section, `git status` shows no change under
`paper/lpp-weights/`; no other file was edited in this round.
