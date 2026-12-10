# Hostile audit B — `constructor_B.md` (heat-smoothing-real, N213), second pass

Curated by Paata Ivanisvili.

Auditor: hostile auditor, second pass. Version audited: `constructor_B.md` as of 2026-12-10 12:02 (356 lines, "version 2"),
code in `code_B/` (read, not rerun; replaced by my own independent code). Paper context: `paper/heat-smoothing-real/main.tex`
(Problems prob:L1, prob:sym, Lemma refl, (F1)–(F5), Lemma deriv, Corollary D). Not read: `blind_reconstruction_B.md`,
`code_blind_B/`. My code and outputs: `code_hostile_B/` (all runs at `nice -n 10`, at most 2 processes, BLAS threads = 1).

STATUS: complete (2026-12-10, 12:40 UTC).

## 0. Summary

**Overall verdict: VALID WITH FIXES.** I found no fatal and no serious error. Every proof marked [proved] is correct as written,
except for one quantifier slip in the summary statements of Corollary 3.1 (the body of the corollary is correct, F2), three
wording or label slips (F3, F4, F6) and one missing scope remark (F5).
The numerics found no counterexample to any proved statement, nor to Conjecture 4.1. There is one moderate finding. It concerns
literature and framing, not mathematics:
- the device of Theorem 2.3 has a 2026 continuous precedent (Kosov, arXiv:2606.13575);
- a November 2026 note claims that heat smoothing fails on the cube for 1<p<2 in the regime d/n→0.

Neither affects any claim of the constructor, but both change novelty labels and the description of what is open.

| # (ledger) | Claim | Verdict |
|---|---|---|
| 1 | Lemma 2.1, $\lvert\phi_q(a)-\phi_q(b)\rvert\ge2^{1-q}\lvert a-b\rvert^q$, $q\ge1$ | VALID WITH FIXES (minor: equality wording, F3) |
| 2 | Lemma 2.2 and (2.1) | VALID |
| 3 | Theorem 2.3 (power trick), real and complex | VALID |
| 4 | Corollary 2.4 (prob:L1, hence prob:sym, at $p\in4\mathbb N+2$) | VALID |
| 5 | Corollary 3.1 (top tails: (W), (C1), (C2)) | VALID WITH FIXES (minor: class quantifier in STATUS, §3, §8, ledger, F2) |
| 5a | Proposition 3.2 (transfer $q\to mq$) and Remarks (i)–(iv) | VALID WITH FIXES (minor: step label in Remark (iv), F4) |
| 6 | Conjecture 4.1 | tag [numerical] correct; no counterexample found (exhaustive and adversarial searches, §2) |
| 7 | Proposition 4.2 | VALID |
| 8 | Characters are strict local maxima (second variation) | VALID (formula confirmed numerically to 6 digits) |
| 9, 10 | Symmetric $n=200$, $400$ numerics | reproduced to 3–4 digits by an independent search (§2.6); item 10 needs "$\le0.802$" instead of "$\le0.80$" (minor, F6) |
| 11 | §6.1: (a)–(c) force $\Phi=cx^{p/2}$, $p/2$ odd | VALID (a statement about that scheme only, as written) |
| 12, 12a | §6.2–6.4 computations; constant-1 inequality; equivalences | VALID |
| 13 | §6.5 | heuristic; tag correct; not audited in depth |
| 13a | Lemma 7.1 (localization) | VALID (clarification F5: nonvacuous only for $\varepsilon<b_p/(2a_p)$) |
| 14 | (L2)$_p\Rightarrow$ prob:sym; (L2$'$)$_p\Rightarrow$ prob:sym | VALID |
| 15 | (L2)$_p$, (L2$'$)$_p$ open | tag correct |
| 16 | Novelty | needs update (moderate, F1); labels in §3 |

## 1. Line-by-line check of the proofs

**Lemma 2.1.** I checked the reduction to $a>b$, $a\ge|b|$. The two maps used preserve both sides, and if $|b|>a$ then $(-b,-a)$
satisfies the normalization. Case $b\ge0$: superadditivity of $t^q$ gives $\phi_q(a)-\phi_q(b)\ge(a-b)^q\ge2^{1-q}(a-b)^q$. Case
$b<0$: convexity gives $a^q+|b|^q\ge2^{1-q}(a+|b|)^q$, and $a+|b|=a-b$. Both cases are correct. The constant is sharp for every $q\ge1$,
with equality at $b=-a$ (the grid search attains ratio exactly 1 there). The $m=3$ identity is correct. Its equality clause
"iff $b=-a$" omits the trivial case $a=b$ (F3). For $q<1$ the lemma fails: on a grid the minimum ratio is 0.0009 at $q=0.5$ and 0.25 at $q=0.9$, so the hypothesis $q\ge1$ is needed.
Novelty: this is the standard monotonicity inequality for $\phi_q$ (in the form
$(\phi_q(a)-\phi_q(b))(a-b)\ge2^{1-q}|a-b|^{q+1}$ it is the classical $p$-Laplacian inequality for $p=q+1\ge2$). KNOWN.

**Lemma 2.2 and (2.1).** This is correct for every real $q\ge1$, since $\phi_q(g)\circ\sigma_i=\phi_q(g\circ\sigma_i)$. (2.1) needs $p\ge2$, which is stated.
I checked it numerically at non-integer $p/2$ as well (§2.1).

**Theorem 2.3.** I checked each step.
- Degree: $\deg g^m\le\min\{mk,n\}$, because $w_{S_1}\cdots w_{S_m}=w_{S_1\triangle\cdots\triangle S_m}$.
- Spectral bound: $\mathcal E(h)=\sum_S|S|\hat h(S)^2\le\deg(h)\|h\|_2^2$, and $\|g^m\|_2^2=\|g\|_{2m}^{2m}$.
- Lemma 2.2 with $q=m$: for odd $m$, $\phi_m(g)=g^m$ is a polynomial, which is the only point where oddness enters.
- Triangle inequality and Hölder for $n$ numbers.
- Complex case: $\int_0^{2\pi}|\mathrm{Re}(e^{-i\xi}w)|^p\frac{d\xi}{2\pi}=\gamma_p|w|^p$ with $\gamma_p=\Gamma(\frac{p+1}2)/(\sqrt\pi\,\Gamma(\frac p2+1))$
  (0.3125 at $p=6$, 0.24609375 at $p=10$, confirmed numerically). $T\in\{D_i,\Delta\}$ commutes with $\mathrm{Re}(e^{-i\xi}\cdot)$. The averaged
  real bounds give the complex bounds with the same constants.

The bound $\min\{mk,n\}$ is attained at $k=n$, $g=w_{[n]}$ (both sides equal $n\|g\|_p^p$). In the informative regime $mk<n$, every search
gives a maximum of exactly $1/m$ of the bound, attained at characters (§2.2). No gap.

**Corollary 2.4.** $\|\Delta g\|_p\le n^{1-1/p}(mk)^{1/p}\|g\|_p\le(m\varepsilon)^{1/p}n\|g\|_p$ for $k\le\varepsilon n$, and $c>0$ iff $\varepsilon<1/m$.
The numbers $c=0.1818$ ($\varepsilon=0.1$) and $0.4426$ ($\varepsilon=0.01$) at $p=6$ are correct. Real and complex $g$ are both covered. VALID.

**Corollary 3.1.**
- Lemma refl gives $g=w_{[n]}f\in\mathcal P^n_k$, $\|\Delta f\|_p=\|(n-\Delta)g\|_p\ge n\|g\|_p-\|\Delta g\|_p$, and
  $\|e^{-t\Delta}f\|_p=e^{-nt}\|e^{t\Delta}g\|_p$.
- (F5) on the real space $\mathcal P^n_k$ with $\|\Delta\|\le B$ gives $\|e^{t\Delta}g\|_p\le e^{Bt}\|g\|_p$.
- Lemma deriv at $t=0$ gives the Poincaré form.
- The paper's (F5) and Lemma deriv state exactly what is used: real $f$, $1<p<\infty$, finite-dimensional invariant space.
- On $d\ge(1-\varepsilon)n$ the constant is $1-(m\varepsilon)^{1/p}$, uniform in $n$. This is exactly (W), (C1) and (C2) with $C=1$ on that class.

The body of the corollary is correct. The summary statements are not: STATUS lines 9–10, the last sentence of the corollary, §8 and ledger
item 5 say that (W) and (C1) hold "for all real tail functions of level $d>(1-\frac2p)n$". That is not what is proved. The
constant $1-(m(1-d/n))^{1/p}$ tends to $0$ as $d/n\downarrow1-\frac2p$, and (W) and (C1) assert a constant uniform over the class (F2).
The consistency number $\frac nd(1-0.75^{1/6})=0.0624$ is correct.

**Proposition 3.2.**
- (a) Both of Clarkson's inequalities are quoted in their correct form. For $1<q\le2$ the exponent $q'/q=q'-1$ is the classical one.
  With $\|u\|_q=\|v\|_q=\|h\|_q$ both give $\|E_ih\|_q^r+\|D_ih\|_q^r\le\|h\|_q^r$, $r=\max\{q,q'\}$.
- (b) The identity is $\Delta h=nh-\sum_iE_ih$. Then use $\|E_ih\|_q\le(1-t_i^r)^{1/r}\|h\|_q$, Jensen for the concave $x\mapsto x^{1/r}$, and the
  power mean $\frac1n\sum t_i^r\ge\bar\eta^{r/q}$ (since $r\ge q$). Each step is correct. Combined with the hypothesis,
  $1-(1-\bar\eta^{r/q})^{1/r}\le1-c$, so $\bar\eta\le(1-c^r)^{q/r}$.
- (c) Lemma 2.1 with $q=m$ gives $|D_ig|^m\le|D_ig^m|$. Also $\|g^m\|_q^q=\|g\|_{mq}^{mq}$ and $\deg g^m\le mk\le K_0$. Symmetry is preserved.
- Final bound: $\|\Delta g\|_{mq}\le n^{1-\frac1{mq}}(n(1-c^r)^{q/r})^{\frac1{mq}}\|g\|_{mq}=(1-c^r)^{\frac1{mr}}n\|g\|_{mq}$. Correct.
- Closure: from $k\le\varepsilon n/m$, the integer $mk$ is $\le\lfloor\varepsilon n\rfloor=K_0$. Correct.

Remarks:
- (ii) The interval $(p/3,p)$ has length $>2$ iff $p>3$, so it contains an odd $m$. "(1,2) gives $(1,2]\cup(3,\infty)$" is correct, using
  $p=2$ (trivial) and the overlap of $(m,2m)$ for odd $m\ge3$. "$(a,b)$ gives $(m_0a,\infty)$" is correct, since consecutive odd
  multiples overlap iff $m>2a/(b-a)$. I checked all three numerically (§2.3).
- (iii) Correct via Corollary D.
- (iv) Correct, but the label is wrong: it is step (c) alone, not step (b) (F4).

**Proposition 4.2.** Correct. $1-(1-x)^{1/p}\ge x/p$ by concavity. The consistency values 0.195 at $(1600,512)$ and 0.179 at $(800,128)$ are
correct. If $C_pk>n$ the stated rate is negative and the statement is vacuous, which is harmless.

**Second variation (ledger 8).**
- For $i\in S$, $D_i(w_Sv)=w_SE_iv$. For $i\notin S$, $D_i(w_Sv)=w_SD_iv$.
- Since $1+tu$ is bounded away from $0$ for small $t$, the expansion to second order is legitimate for every $p>2$. The terms $i\notin S$
  are $O(t^p)=o(t^2)$ uniformly over normalized $u$.
- With $\mathbb Eu^2=\mathbb E(E_iu)^2+\mathbb E(D_iu)^2$ the formula follows; the first-order terms cancel in the ratio.
- Vanishing of the bracket forces $u$ to be independent of the coordinates in $S$. Then $\deg(w_Su)=k+\deg u\le k$ forces $u$ to be constant.

VALID. Numerically, $(1-R)/t^2$ converges to the predicted coefficient to 6 digits as $t\to0$ (§2.4).

**§6.1.**
- (b) is necessary for the scheme (test on constants).
- $|\Phi(x)|\le C|x|^{p/2}$ at $\infty$ and at $0$ forces $\Phi=cx^{p/2}$ with $p/2\in\mathbb N$.
- For even $p/2$, (a) fails at $b=-a$. The extension to several $\Phi_l$ is correct.

As written, this is a statement about that scheme only. Its force as a general obstruction is heuristic, and the text does not claim more.

**§6.2–6.4.**
- 6.2: both "wrong direction" claims are correct (Cauchy–Schwarz; log-convexity).
- 6.3, Stroock–Varopoulos step: the constant $p^2/(4(p-1))$ is the standard one, and $\sum_i\mathbb E[D_iu\,D_iv]=\mathbb E[u\,\Delta v]$.
- 6.3, constant-1 inequality: Lemma 2.1 with $q=p-1\ge1$ plus equal signs gives $|D_ig|^p\le D_ig\,D_i\phi_{p-1}(g)$. Correct.
- 6.3, equivalence with prob:L1 at $p\ge2$: Hölder for $n$ numbers one way, Hölder with $\|\phi_{p-1}(g)\|_{p'}=\|g\|_p^{p-1}$ the other way. Correct.
- 6.3, reflection identity: $n\|g\|_p^p-\mathcal E_p(g)=\mathcal E_p(w_{[n]}g)$, because $\phi_{p-1}(w_{[n]}g)=w_{[n]}\phi_{p-1}(g)$. Correct.
- 6.3, quantitative (C1)$\Rightarrow$(B): (C1) with constant $c_1$ on $d\ge\theta n$ gives $\eta=1-c_1\theta$, hence $c_B=1-(1-c_1\theta)^{1/p}$. This is
  better than the constant $1-(1-(c_1\theta)^r)^{1/r}$ that Corollary D of the paper gives via (W), and it is correct.
- 6.4: $D_i(g^2)=2E_ig\,D_ig$, and the odd terms vanish in $\mathbb E(E_ig+D_ig)^4$. Both identities are correct.

**Lemma 7.1.** Correct.
- $p\ge2$: $q=2p$, so $1-p/q=\frac12$, and $\|f\|_{2p}^p\le(2p-1)^{pk/2}\|f\|_2^p\le e^{a_pk}\|f\|_p^p$.
- $1<p<2$: $q=4$. Log-convexity with $\theta=p/(4-p)$ gives $\|f\|_4\le3^{k/(2\theta)}\|f\|_p$, hence $\|f\|_4^p\le3^{k(4-p)/2}\|f\|_p^p$.
- Hoeffding, with $2^{b_p}\le2$.

Clarification (F5): the event is nonempty only if $s<n$. For $k=\varepsilon n$ this means $\varepsilon<(b_p-2\lambda/n)/(2a_p)$: about $0.035$ at
$p=6$, $0.104$ at $p=3$, $0.144$ at $p=2.5$, $0.23$ at $p=1.5$. So the "half-width $\asymp\sqrt\varepsilon\,n$" statement holds only in that
range. This is harmless for prob:sym, which needs only some $\varepsilon>0$. The reduction after the lemma is correct for $\lambda>\log2$
($D_1g$ has degree $\le k$; symmetry gives $\|\Delta g\|_p\le n\|D_1g\|_p$). The window ratios $\sqrt{a_p/(pb_p)}=1.5486$ ($p=6$) and $1.2103$
($p=1.5$) are correct.

**(L2)$_p\Rightarrow$ prob:sym.** Correct: for symmetric $g$, $|D_1g(x)|=\frac12|G(j'+1)-G(j')|$ with $j'\sim\mathrm{Bin}(n-1,\frac12)$ for both values of
$x_1$. (L2$'$)$_p$ follows from (L2)$_p$ because $(k/n)^{p/2-1}\le1$ for $p\ge2$.

## 2. Numerical checks (all in `code_hostile_B/`, independent of `code_B/`)

**2.1 Lemmas 2.1, 2.2 and (2.1)** (`hb_check_power.py A,B`, output `hb_check_power_A.txt`, `hb_check_power_BC.txt`).
- Lemma 2.1 on $2\cdot10^6$ points of the unit circle for $q\in\{1,1.01,1.1,1.5,2,2.5,3,3.5,4,5,7,9,13,25\}$: minimum ratio exactly 1, at $b=-a$.
- The $m=3$ identity holds to $3\cdot10^{-14}$.
- (2.1) for $p\in\{2,2.3,3,4,4.7,8,11\}$ on 480 random $g$ each: maximum ratio 1 (at $p=2$, an identity), otherwise $\le0.97$.

**2.2 Theorem 2.3.**
- Random families (`hb_check_power.py B,C`): Gaussian, top-level, sparse, Cauchy, near-character, product, symmetric, Chebyshev-edge
  and kernel; $n\le10$, all $k$, $p\in\{6,10,14\}$; 69,507 real pairs plus 3,520 complex pairs. No violation of any link
  (pointwise domination, spectral bound, degree count, $\Delta$ bound). Maximum of $\sum_i\|D_ig\|_p^p/(\min\{mk,n\}\|g\|_p^p)$: 1 at $k=n$,
  $g=w_{[n]}$ (equality checked at $n=3,5,8$).
- Exact integer enumeration (`hb_check_power.py D`, output `hb_check_power_D.txt`, int64 arithmetic with an overflow guard). All
  coefficient vectors in a box, e.g. $n=5$, $k\le2$, coefficients in $\{-1,0,1\}$: 43,046,721 vectors. Also $n\le10$, $k=1$, and $n=3$
  with $k\le3$. No violation at $p=6,10$. Maximum ratio to $\min\{mk,n\}$ equals $k/\min\{mk,n\}$, attained at characters.
- Adversarial L-BFGS (`hb_adversarial.py`, outputs `hb_adv_n5.txt`–`hb_adv_n8.txt`): analytic gradients, checked against finite
  differences to relative error $\le3\cdot10^{-6}$. Starts: random, characters plus noise, kernels, projected Boolean functions,
  $w_{[n]}\cdot$(low degree), Chebyshev-edge, products; $n=5,\dots,8$, all $k$, $p\in\{6,10\}$.
  - Maximum of $\sum_i\|D_ig\|_p^p/(k\|g\|_p^p)$ is exactly 1.
  - The largest $\|\Delta g\|_p/\|g\|_p$ stays below $n^{1-1/p}\min\{mk,n\}^{1/p}$, with equality only at $k=n$. Example: $n=8$, $p=6$, $k=4$: $5.81$
    against $8$.

**2.3 Proposition 3.2 and Remark (ii)** (`hb_check_misc.py P32 R2`, output `hb_check_misc_1.txt`).
- (a) $q\in\{1.05,1.25,\frac43,1.5,1.75,2,2.5,3,4,6\}$: random $h$ ($n\le7$) and Nelder–Mead maximization ($n=3$) give maximum exactly 1.
- (b) The inequality $\|\Delta h\|_q\ge n(1-(1-\bar\eta^{r/q})^{1/r})\|h\|_q$ is never violated (minimum slack 0).
- (c) $|D_ig|^m\le|D_ig^m|$ for $m=3,5,7$ (maximum ratio 1).
- Remark (ii) on 200,000 grid points $p\in(3,400]$ and 3,000 random intervals $(a,b)$: no failure.

**2.4 Corollary 3.1, second variation, §6** (`hb_check_misc.py C31 S6 SV`).
- Corollary 3.1 at $p=6$, $n\in\{6,8,10\}$, $d\in\{n-2,n-1,n\}$:
  - local-search minima of $\|\Delta f\|_6/\|f\|_6$ and of $\mathbb E[(\Delta f)f^5]/\mathbb Ef^6$ on real tails are all $\ge\lambda$;
  - for random tails, $\max\|e^{-t\Delta}f\|_6/(e^{-\lambda t}\|f\|_6)\le0.961$ for $t\in\{0.01,0.05,0.2,1\}$, and 1 at $d=n$.
  - $\lambda$ is very weak at small $n$ (e.g. $n=10$, $d=9$: $\lambda=1.82$ against an observed $9$).
- Second variation, $(n,k,p)\in\{(6,2,3),(6,3,4),(8,3,6),(7,4,10)\}$, normalized $u$: $(1-R)/t^2$ at $t=10^{-4}$ matches the predicted
  coefficient to 6 digits (e.g. $1.039604$ against $1.039607$). A first run with unnormalized $u$ ($\|u\|_\infty\approx30$) showed visible
  third- and fourth-order terms at $t=10^{-3}$; that was my test design, not a defect of the claim.
- 6.3: $\sum_i\|D_ig\|_p^p/\mathcal E_p(g)\le1$ for $p\in\{2,2.5,3,4,5.5,6,9\}$.
- The reflection identity and the 6.4 identity hold to relative error $4\cdot10^{-16}$.

**2.5 Lemma 7.1** (`hb_check_misc.py L71`, output `hb_check_misc_2.txt`).
- Symmetric $f$ at $n=200,400$; $p\in\{1.25,1.5,2,3,4,6\}$; $k\in\{1,2,4,8,16\}$; $\lambda\in\{1,3\}$.
- The maximum outside fraction is exact for $p=2$ (generalized eigenvalue) and a local search otherwise.
- It is always far below $2e^{-\lambda}$. The largest is $4.3\cdot10^{-2}$ against $0.736$ ($p=2$, $k=1$, $\lambda=1$, $n=400$).
- For $p=6$ and $k\ge8$ at $n=200$ the window covers the cube (see F5).

**2.6 Symmetric numerics of the constructor's §4–§5** (`hb_sym200.py`, Krawtchouk basis; `hb_sym200b.py`, $\ell^2$-orthonormal basis of
$w^{1/p}\mathcal P_k$ by Lanczos with reorthogonalization, closer to the constructor's method).
- $k=2$ and $k=8$ reproduce the constructor exactly: $r_1=0.0614$, $0.1226$; $r_\Delta/n=0.0117$, $0.0572$.
- With the Krawtchouk basis, larger $k$ gives smaller local maxima than the constructor's: $r_\Delta/n=0.7149$ against $0.8020$ at $k=100$.
  This is consistent (both are lower bounds) and confirms nothing on the upper side.
- With the Lanczos basis (`hb_sym200b_p6.txt`; 16 random, 8 kernel and 1 top-level start per $k$; orthogonality error
  $\le1.1\cdot10^{-15}$), the constructor's whole $p=6$ table is reproduced to 4 digits, for $r_1$ and $r_\Delta/n$ at
  $k=2,4,8,16,24,32,48,64,80,100$. For example $k=48$: $0.6873$, $0.6117$; $k=100$: $0.8739$ (theirs $0.8738$), $0.8020$. No start
  exceeds their values.
- Other $p$ at $n=200$ (`hb_sym200b_otherp.txt`), $r_1/\sqrt{k/n}$ at $k=8,16,32,64,100$:
  - $p=4$: $.730,.746,.804,1.173,1.151$; $p=3$: $.831,.838,.861,.958,1.075$; identical to theirs.
  - $p=1.5$: $1.142,1.142,1.132,1.115,1.135$ (theirs $1.134$ at $k=100$).
  - $p=1.25$: $1.243,1.243,1.238,1.239,1.251$ (theirs $1.237$ at $k=32$ and $1.230$ at $k=64$). My search found a slightly higher local
    maximum at $k=64$, which still respects their bound $\le1.26$.
- $n=400$, $p=6$ (`hb_sym400b_p6.txt`): $0.612,0.658,0.869$ at $k=16,32,64$; identical.
- The derived numbers of §4, item 4 ($2.73,1.90,1.44$ and $4.39,2.59,1.72$) and of item 3 ($5\cdot10^{-6}$, $0.44$, $0.69$, $0.89$) recompute
  correctly from these ratios.
- Only issue: the ledger and §5(c) say "$r_\Delta/n\le0.80$", but the table's own value at $k=100$ is $0.8020$ (F6).

**2.7 Conjecture 4.1 at other $p$** (`hb_adversarial.py`, outputs `hb_adv_conj_n7.txt`, `hb_adv_conj_n10.txt`; also all runs of §2.2).
The maximum is exactly 1.000 in each of these runs:
- $n=7$, all $k$, $p\in\{3,4,8,20\}$;
- $n=10$, all $k\le10$, $p\in\{4,6\}$;
- $p=6,10$ at $n=5,\dots,8$.

It never exceeds 1, and it is attained at characters. This is evidence only; it agrees with the constructor's §4.

My own harness had two bugs, both fixed and rerun: the $\Delta$ ratio was printed as a $p$-th power, and the BLAS thread limits were set after
numpy was imported. I also adjusted the second-variation test after the first run (normalized $u$). None of this affected a conclusion.

## 3. Literature and novelty

Searches done (2026-12-10):
- full text of Filmus–Hatami–Keller–Lifshitz (FHKL), arXiv:1404.3396 (Israel J. Math. 214 (2016));
- the TeX source of Eskenazis–Ivanisvili, "Polynomial inequalities on the Hamming cube" (PTRF 2020, arXiv:1902.02406);
- the mixed-norm results of Domelevo et al. (Studia Math. 2025), as summarized in `NOTE.md` and checked against web sources;
- Kosov, "Dimension-free Markov–Bernstein inequalities for product measures", arXiv:2606.13575 (2026), full text;
- P. Ivanisvili's public online collection of notes (two relevant 2026 notes, below);
- web searches for $L^p$-normalized influence bounds of low-degree functions, odd-power/"power trick" arguments on the cube,
  Bernstein inequalities at $k\asymp n$, and heat smoothing for $1<p<2$.

I also ran an OpenAlex citing-works pass on FHKL (W2490501045, 16 citing works) and EI20 (W2912226723, 24 citing works), through
2026. Nothing in it overlaps Theorem 2.3, Proposition 3.2 or Conjecture 4.1:
- the FHKL citers work in the $\|f\|_\infty$ setting (Aaronson–Ambainis, query complexity; a 2026 preprint showing that FHKL's $L^1$
  constant is $\Theta(d\log d)$);
- two 2026 preprints prove the sharp fractional Riesz estimate $\|\nabla f\|_{L^p(\ell^2)}\lesssim\|\Delta^{1/p}f\|_p$, $1<p\le2$ (arXiv:2609.09040,
  arXiv:2609.03993). Their Bernstein–Markov corollary is Volberg's superlinear bound $\|\nabla f\|_p\lesssim d^{2/p-\theta_p/(p\pi)}\|f\|_p$,
  which does not reach $k\asymp n$;
- Domelevo et al. (Studia Math. 2025) is the known mixed-norm result.

Findings:

1. **FHKL / EI20.** The known $p\ge2$ bound is $\sum_i\|D_if\|_p^p\le d\|f\|_\infty^p$. It is elementary: FHKL write "for $p\ge2$ we obviously have
   $\mathrm{Inf}^{(p)}[f]\le\mathrm{Inf}^{(2)}[f]\le d$" for $f$ with values in $[-1,1]$. For $1\le p\le2$ it is $d^{3-p}\|f\|_\infty^p$. EI20 restates this
   as (32). Neither has an $\|f\|_p$-normalized version. The constructor's description is accurate.
2. **Kosov 2026 (arXiv:2606.13575): continuous precedent for the power device.** For even $p=2k$ and product measures, Kosov writes
   $|g|^{p-2}|g'|^2=k^{-2}|(g^k)'|^2$ and controls it by the $L^2$ Markov–Bernstein inequality, "since $g^k$ is again a polynomial" (his
   Lemma 2.3, then Hölder). This gives the sharp $\sqrt d$ Gaussian bound at even $p$. His Remark 1.3 explains that interpolation is blocked
   because the degree projection is unbounded on $L^{2k}$. That is the constructor's "Interpretation" paragraph (§4) in Gaussian form. The
   paper has no Hamming-cube or discrete statement; its "unit cube" is $[-1,1]^n$.
   The discrete argument of Theorem 2.3 differs. It is a pointwise inequality (Lemma 2.1) instead of a chain rule plus integration by
   parts, it needs $m=p/2$ odd, and it gives a dimension-free $\ell^p$-influence bound. The idea of reducing $L^p$ with $p=2m$ to $L^2$
   through $g^m$ is the same.
3. **November 2026 note on $1<p<2$.** Heilman–Ivanisvili, "Markov–Bernstein inequalities and heat smoothing below $L^2$", Nov 18, 2026,
   note 28 in P. Ivanisvili's public online collection. It is marked "refereed" there, which means an independent automated referee rated it
   valid; it is not journal-refereed. I read only the statements and have not verified the proofs. Its claims for $1<p<2$:
   - the dimension-free Gaussian Markov–Bernstein inequalities for $\nabla$ and $N$ fail, and so do their reverse forms on tails;
   - for every $u>0$, $\sup\|T_{u/d}Q\|_p/\|Q\|_p=1$ over tails $Q$ of level $d$ (all $n$, $d$);
   - "Both theorems hold on $\{-1,1\}^n$". The note states that this answers Mendel–Naor's Remark 5.5(3) negatively, even for real functions.

   If correct, then for $1<p<2$:
   - (W), (C1) and (C2) fail on the class of all tails;
   - the dimension-free linear Bernstein–Markov inequality $\|\Delta g\|_p\le C_pk\|g\|_p$ fails on the cube.

   The examples come from a block lift with block size $\to\infty$, so $d/n\to0$. They do not touch prob:L1, prob:sym or the classes
   $d\ge\theta n$ of Corollary D. They do not contradict (L2)$_p$ either: the counterexamples need many Gaussian dimensions, while
   symmetric cube functions have a one-dimensional Gaussian limit, where Freud's inequality holds. No claim of `constructor_B.md` is
   affected. However:
   - the framing should say that for $1<p<2$ only the $d\asymp n$ forms remain open;
   - the description of the linear Bernstein–Markov inequality as "open" is correct only for $p\ge2$.

   The same applies, outside this audit, to `NOTE.md` ("STILL OPEN"; Mendel–Naor Remark 5.5(1) is listed as part of the target) and to
   the paper ("remain open for every $p\ne2$", main.tex line 170). The coordinator should check this note.
4. **September 2026 note** in the same collection, "A covariance proof of Gaussian Markov–Bernstein inequalities for $p\ge2$" (proofs not
   checked here): it claims $\|NP\|_{L^p(\gamma_n)}\le4ed\|P\|_{L^p(\gamma_n)}$ for $2\le p<\infty$. This is the Gaussian analogue of the cube inequality that would
   give prob:L1 for every $p\ge2$. Gaussian bounds are limits of cube bounds, not conversely, so the cube question stays open. It is
   relevant context for §6.3 and §8.

Novelty labels:
- Lemma 2.1: KNOWN (classical monotonicity inequality for $\phi_q$).
- Lemma 2.2, (2.1): KNOWN IN SUBSTANCE; immediate from Lemma 2.1.
- Theorem 2.3: NEW AS FAR AS WE CAN TELL as a statement on the Hamming cube ($\ell^p$-influence bound normalized by $\|g\|_p$,
  $p\in4\mathbb N+2$). The device is KNOWN IN SUBSTANCE: $\|g\|_{2m}^{2m}=\|g^m\|_2^2$ in Bonami-type arguments, and the continuous
  even-$p$ version in Kosov 2026. The contribution is modest.
- Corollary 2.4 (prob:L1 and prob:sym at $p\in\{6,10,14,\dots\}$): NEW AS FAR AS WE CAN TELL; prob:L1 is the project's own formulation. Immediate from Theorem 2.3.
- Corollary 3.1: NEW AS FAR AS WE CAN TELL; immediate from Theorem 2.3 with the paper's Lemma refl and (F5).
- Proposition 3.2: NEW AS FAR AS WE CAN TELL. Its ingredients are standard (Clarkson splitting as in the paper's Lemma B, and Lemma 2.1). Modest.
- Proposition 4.2, Conjecture 4.1: NEW AS FAR AS WE CAN TELL (conditional statement and conjecture). Conjecture 4.1 is the
  $\|g\|_p$-normalized form of the elementary FHKL bound; I found it nowhere.
- §6.3 constant-1 inequality: KNOWN IN SUBSTANCE (a discrete Stroock–Varopoulos-type inequality via the monotonicity inequality).
- Lemma 7.1: KNOWN IN SUBSTANCE (Hölder, hypercontractivity and Hoeffding; routine).

## 4. Findings (graded) and exact fixes

No fatal, no serious finding.

**F1 (moderate; literature and framing, no mathematical claim affected).** The novelty paragraph (lines 117–124) and ledger item 16 miss the
continuous precedent of the power device. STATUS, §7 and §8 do not record that heat smoothing is claimed false for $1<p<2$ at $d/n\to0$.
Fixes:
- (a) Replace the paragraph "**Novelty** [...] the paper's §1.2)." by:
  "**Novelty.** Lemma 2.1 is a classical monotonicity inequality. The reduction of $L^{2m}$ to $L^2$ through $g^m$ is the device of
  Bonami-type arguments. For continuous product measures at even $p$ it appears in Kosov, *Dimension-free Markov–Bernstein inequalities
  for product measures*, arXiv:2606.13575 (2026), Lemma 2.3 and Remark 1.3; that paper has no discrete statement. On the Hamming cube
  the closest known statement is the elementary bound $\sum_i\|D_if\|_p^p\le d\|f\|_\infty^p$, $p\ge2$ (Filmus–Hatami–Keller–Lifshitz, Israel
  J. Math. 214 (2016); (32) in Eskenazis–Ivanisvili, PTRF 2020). Theorem 2.3, Corollaries 2.4 and 3.1 and Proposition 3.2 are new as far
  as we can tell (searches of 2026-12-10, listed in `audit_hostile_B.md` §3); they are modest."
- (b) Add to STATUS (after the [open] item), to the end of §7 and to §8:
  "For $1<p<2$, a November 2026 note (Heilman–Ivanisvili, *Markov–Bernstein inequalities and heat smoothing below $L^2$*; not
  journal-refereed, proofs not checked here) claims that (W), (C1), (C2) and the dimension-free linear Bernstein–Markov inequality fail on
  the cube, with examples at $d/n\to0$. prob:L1, prob:sym and the classes $d\ge\theta n$ are not affected. Proposition 3.2 and the reduction
  to $(1,3]$ stand, but for $1<p<2$ only the $d\asymp n$ forms of the conjecture can still be true."
- (c) In §6.3, line 251, replace "(open for general real $g$: `NOTE.md` line 62, and the paper's remark after Problem prob:L1)" by
  "(open on the cube for general real $g$ and $p\ge2$, where a September 2026 note claims its Gaussian analogue; for $1<p<2$ it is
  claimed false in the November 2026 note cited in §8)".
- (d) Ledger item 16: change the tag to "searched (audit_hostile_B §3): NEW AS FAR AS WE CAN TELL on the cube; device known in substance
  (Kosov 2026)".

**F2 (minor; quantifier).** (W), (C1) and (C2) are statements about a class with one constant. The proved statement is: for each
$\theta>1-\frac2p$, on the class $d\ge\theta n$, with constant $1-(m(1-\theta))^{1/p}$. On the union of levels $d>(1-\frac2p)n$ the proof gives no
uniform constant. Fixes:
- (a) STATUS lines 9–10: replace "at these $p$, (W) and (C1) hold for all real tail functions of level $d>(1-\frac2p)n$ (at $p=6$: $d>\frac23n$),
  with rate $\lambda=\dots$" by "at these $p$, for every $\theta>1-\frac2p$, (W), (C1) and (C2) (with $C=1$) hold on the class of real tail
  functions of level $d\ge\theta n$, with constant $1-(m(1-\theta))^{1/p}$; each $f\in\mathcal T^n_d$ has rate $\lambda=n-n^{1-1/p}(m(n-d))^{1/p}$
  (at $p=6$: every class $d\ge\theta n$ with $\theta>\frac23$)".
- (b) Line 80: replace "At $p=6$ this covers every level $d>\frac23n$." by "At $p=6$ this covers every class $d\ge\theta n$ with $\theta>\frac23$ (the
  constant tends to $0$ as $\theta\downarrow\frac23$)."
- (c) Line 320 (§8) and ledger item 5: replace "for tails of level $d>(1-2/p)n$" by "on each class $d\ge\theta n$ with $\theta>1-2/p$".

**F3 (minor; equality case).**
- Line 33: replace "with equality iff $b=-a$" by "with equality iff $b=-a$ or $a=b$".
- Remark (ii) after Theorem 2.3, line 63: replace "(tight only where $\sigma_ig=-g$)" by "(tight only where $\sigma_ig=-g$ or $\sigma_ig=g$)".
- Optionally, after "Lemma 2.1 (elementary)", add "(classical)".

**F4 (minor; internal reference).** Remark (iv) after Proposition 3.2, line 113: replace "The step (b) also transfers $\ell^q$-influence bounds
directly:" by "Step (c) alone transfers $\ell^q$-influence bounds directly:", and delete "(step (c) alone)" at the end of the remark.

**F5 (minor; scope clarification).** After the display in Lemma 7.1, line 279, add: "The event is nonempty only if $s<n$, i.e.
$a_pk+\lambda<b_pn/2$. For $k=\varepsilon n$ this needs $\varepsilon<b_p/(2a_p)$ (about $0.035$ at $p=6$, $0.104$ at $p=3$, $0.23$ at $p=1.5$),
which is the range where the half-width statement below is meaningful."

**F6 (minor; numerical wording).** Ledger item 10 and §5, Reading (c), line 199, say "$r_\Delta/n\le0.80$". The same table gives
$r_\Delta/n=0.8020$ at $k=100$, which I reproduced. Replace "$\le0.80$" by "$\le0.802$" in both places. Optionally, in §5, "Other $p$", record that
at $p=1.25$, $k=64$ a local search finds $r_1/\sqrt{k/n}=1.239$, not $1.230$; the bound "$\le1.26$" used in §7 and §8 is unaffected.

## 5. Overall verdict

**VALID WITH FIXES.** The mathematics of `constructor_B.md` is correct.
- Proved: the power trick (Theorem 2.3), Problem prob:L1 and prob:sym at $p\in\{6,10,14,\dots\}$ (Corollary 2.4), the top-tail consequences
  (Corollary 3.1, with the class quantifier of F2), the transfer $q\to mq$ (Proposition 3.2), Proposition 4.2, the second variation,
  Lemma 7.1 and the §6 computations.
- Mathematical and numerical fixes: F2–F6, all minor and fully specified above.
- Literature fix: F1, moderate. It concerns novelty labels and the description of what remains open, not the validity of any proof.
- Numerics: no counterexample to any proved claim, nor to Conjecture 4.1 (exact enumerations up to $4.3\cdot10^7$ vectors; adversarial
  searches on $n\le10$; symmetric checks at $n=200,400$). The constructor's symmetric tables are independently reproduced.
