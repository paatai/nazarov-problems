Curated by Paata Ivanisvili

# Hostile audit A of `targets/energy-chain-2/constructor_A.md` (problem N235)

22 December 2026. Start 04:03 PT. FINAL VERSION 04:45 PT.
**Audited file:** `constructor_A.md`, md5 `38b65aa95ec11266d085a15616fd5f90`. No blind reconstruction was opened.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| **Theorem 1** (\(\sup_{j,t}u_j(t)\le C\), \(C\) absolute) | **VALID** |
| **Proposition 5.1** (one scale), with Lemmas 6.1, 8.1, 9.1 and Proposition 7.1 | **VALID** |
| Corollary 2 (scaling; two-sided chain) | **VALID** |
| Proposition 3 (ring) | **VALID**; the remark on integrable lattices is correct for rings with at least 3 sites |
| Facts (F1), (F2) from the first pass | **VALID** (proofs checked again) |
| Answer to the question of the sheet | **Yes**, in the form of the precise restatement (an absolute constant). The value 100 is **not** proved |
| Novelty | new as far as I can tell |

**Required fixes: none.** Optional remarks: Section 6. **Addition of the auditor (Section 8, needs a second check before use):** the 2 in Proposition 5.1 can be replaced by 1, so that every window of \(n\) sites has energy at most \(n+Cn^{99/100}\) at all times. This settles the open point (b) in Section 14 of the constructor.

I tried to break the proof at every step. Every inequality of Sections 4–12 was derived again by hand, all identities were checked by exact algebra, and the two central lemmas were tested numerically with independent code. I found no gap.

## 2. The points to attack

**(1) Parameters, constants, suprema.**
* *No circular choice.* The exponents are fixed numbers. The constants are chosen in the order \(C_3\) (Lemma 6.1), \(C_4\) (7.1), \(\kappa_0,\Lambda_0,C_5\) (8.1), \(C_6\), \(C_7\) (10.4), \(C_8\) (10.9), \(C_1\), and \(\ell_0\) at the end. Each depends only on earlier ones. I listed all requirements "\(\ell\) large": \(\ell^{1/25}\ge2048\), \(\ell^{49/50}\ge\kappa_0\), \(\ell^{1/50}\ge3\), \(\ell^{1/10}\ge11\), and polynomial inequalities such as \(182\Lambda(2\ell)^{1/2}+C_6\Lambda\le\ell^2\). They hold for all large \(\ell\) at the same time.
* *All constants are absolute.* The finite bound \(R=\sup_{t\le t_*}\sup_ju_j\) is used only for \(\limsup_{\ell\to\infty}\mathcal A(\ell)\le1\). Inside Proposition 5.1 the only size bound is \(v_k\le(2\ell)^{1/2}\), which follows from (H2).
* *Exponents.* Recomputed exactly (`algebra.txt`): cone estimate \(\frac45,\frac{41}{50},\frac{31}{50}\); start \(\ell^2/T\): \(\frac{49}{50}\); slack \(T/\Lambda\): \(\frac{49}{50}\); large values \(\Lambda B^{-3}\ell T\): \(0.737\); weights \(\kappa\log\ell\): \(\frac{49}{50}\); last stage \(\Lambda h_1\): \(\frac{47}{50}\). All are below \(\frac{99}{100}\).
* *Suprema.* \(\mathcal A(\ell)\) is a supremum over \(n\ge\ell\), all positions and \(0\le t\le t_*\). Proposition 5.1 is applied to every \(t_0\) and every window, so nothing has to be attained. \(t_*\) is arbitrary, and the final constant does not depend on it. Infinitely many sites cause no problem, because all sums in the proof are finite.

**(2) From averages to points, the site \(j=0\), measurable \(f\).** \(u_k^2\le\ell_0\mathcal A(\ell_0)\) is trivial. The forced end enters through \(v_{-1}^2v_0\) only: in (G2), where (F2) and \(A\ge2\) give \(2v_{-1}^2v_0\le\frac32\le2\); in (6.4) and in \(I_2\), where \(\chi_0\mu_{-1}\ge0\) is dropped on the right side; in \(I_1\), where \(v_0\le\frac32\); and as the site \(k_1-1=-1\) in Section 9, where only \(Q_0-Q_{-1}=v_0^2\) and the equation for \(v_0\) are used. Everything is differentiated only almost everywhere, and all functions involved (\(v_k\), \(Q_k\), \(\varphi_k\), \(J\) between the jumps) are Lipschitz in time. Measurability of \(f\) is enough.

**(3) Energy identity and fluxes at the ends.** (4.1) is exact, \(Q_k'=-2\Pi_k\le0\) is exact, and no flux is estimated by its mean value. At the ends of the moving window the boundary terms are \(\ell^5\varphi\) at \(k_1-1\), \(k_1\), \(k_2+1\), and there \(G\ge-E_1-1\): on the right by the cone estimate, on the left by (H2) if \(k_1=k_2-2\ell\), and by (G2), (10.4) if \(k_1=0\).

**(4) Integer sites, windows between \(\ell\) and \(2\ell\).** Checked with all rounding: \(X-y_R(s)=3\tau+\vartheta\), \(0\le\vartheta<1\); \(k'-k=2\ell\) in (G1); \(i=X-n\) satisfies \(k_1\le i\le Y\) if \(i\ge0\); the case \(i=-1\) is separate and correct.

**(5) Start of the iteration.** For fixed \(t_*\), \(\mathcal A(\ell)\le1+2t_*R^3/\ell\). This is not uniform in \(t_*\), and it need not be: \(\mathcal A(\ell_0)\le\prod_{i<I}(1+C_1\ell_i^{-1/100})\max(\mathcal A(\ell_I),2)\) for every \(I\), and \(I\to\infty\).

**(6) Known growth for similar chains.** Three modifications really have unbounded solutions or larger maxima, and in each of them a step of this proof fails (`related_chains.txt`):
* \(u_k'=u_{k-1}^2-au_ku_{k+1}\), \(a<1\) (dyadic models with ratio \(\lambda>1\) after renormalization): constant data blow up at the time \(1/((1-a)c)\). Here (4.1) fails, there is no height function.
* The mirror image with reversed time, \(u_k'=u_{k-1}u_k-u_{k+1}^2\) (Obukhov type): energy is conserved, but the production in (4.2) has the opposite sign, so 8.2 and (6.2) fail, and positivity is lost. On rings the maximum grows slowly with the number of sites.
* Data of both signs: \(\Pi_k\ge0\) fails, \(Q_k\) is not monotone in time.
So the proof uses exactly the structure that distinguishes this chain: exact energy conservation, positivity, and the sign of the entropy production.

**(7) The source.** I read the archived page (capture of 28 August 2008). Problem 7: "Can one conclude that \(u_j(t)\le100\), say, for all \(j\) and for all \(t\)." The word "say" shows that an absolute constant is asked for; the sheet restates the question in this way. **I agree that Theorem 1 answers the question (yes).** The sheet must say that the value 100 is not proved, and that the constant of the proof is astronomically large.

**(8) Literature.** Section 5.

## 3. The proof, step by step

*Section 4.* (4.1), (4.2): exact. (F1): \(\frac12E_j'=\theta^j\Pi_{-1}-\Pi_j+\varkappa\sum_{m<j}\theta^{j-m}\Pi_m\), so \((Y^{1/2})'\le1+\varkappa Y\), and the starting angle \(\arctan\theta^{-1/2}\to\pi/4\). (F2): the identity for \(W'\) was checked by algebra; \(W(0)\le1\), \(W'\le W^{1/2}-W/\sqrt2<0\) for \(W>2\). Correct.

*Section 5.* Scaling, (H1)–(H3), the step for \(\ell\le n<2\ell\) and for \(n\ge2\ell\), the product. Correct.

*Lemma 6.1.* The summation by parts keeps the term \(\chi_0\mu_{-1}\ge0\). For (6.3): a site \(k_0\ge0\) with \(v_{k_0}=m\ge4\), a site \(k'\in(k_0,k_0+2\ell]\) with \(v_{k'}\le1\) by (H2), and Cauchy–Schwarz give \(m^4\le48\ell\sum(v_{k-1}-v_k)^2\) on sites within \(9\ell\) of \(p\). Correct.

*Proposition 7.1.* The averaged increment and the weight \(\omega\) were recomputed (`omega.txt`: definition against formula, \(\int\omega\,dx\le1\), \(\int\theta=\tau-h\), \(\int\omega\,dr=1/q'\), Lipschitz bounds, (7.4)). The region \(x<-1\) contributes \(-2\Pi_{-1}\le0\). \(I_0\): \(\sum_{k\ge0}\hat\omega_k\le\theta\) and \(L(q')\ge0\). \(I_1\): the boundary term has the sign \(+\frac23\int\hat\omega_0\bar a_0^3\) and is at most 3. \(I_2\): the weight \(\hat\omega_{k-1}\) vanishes at both end times. \(I_3\): Lemma 6.1 with \(|p'|=q'\le4.6\). Correct.

*Lemma 8.1.* Every case was checked again.
* (8.3): four exact formulas; in the case \(a\le2<b\) the remainder is \(xz(x-4)/(z+2)\le0\).
* Regime A: the expansion of \(P\) in \(\delta\), the bounds \(16|a-1|\), \(17\delta^2\), and \(5x^2-\frac\Lambda4x^4\le25/\Lambda\). The condition \(\Lambda^2\le\kappa\) is used only here.
* (B1), (B2): \(\mathcal K<0\) is possible only for \(\xi=1\), \(b<1\), and then \(\mathcal KE\le0\) in (B2). The powers \(\kappa^{9/10}\) lose against \(\kappa\).
* (B3): \(|\partial_bP_\xi|\le16M^2+4\lambda M^2+18\le21M^2(1+\lambda)\); completing the square gives \(183.75\,M^5(1+\lambda)^2/\kappa\); \(W(2)=-\frac12\), \(W'\le-\frac12v^2\). The sub-case \(a<2\le b<4\) is right: \(-0.328+0.07\le-\frac14<-M^3/256\).
* (C1)–(C3): in (C2) the factor \(S(a)-1\ge1\) absorbs \(2a^2b\) in II because \(\Lambda\ge1\); in (C3) the two sub-cases \(ab\ge\kappa\), \(ab<\kappa\) are complete.

*Lemma 9.1.* Formula (9.7) was verified by algebra for a window of three sites with arbitrary functions \(S,S',q,g\) and arbitrary \(y_k\). In (9.8) the full sum telescopes to \(\kappa(\varphi_{k_1}-\varphi_{k_2+1})\), and the omitted terms are at least \(-2\varphi_k\). The cancellation of \(\sigma\Phi\) needs (9.6), which holds although single summands of \(J\) may be negative: \(1-S(v)\ge\frac12(\xi-v^2)\) and \(\sum\varphi_ky_k\le\varphi_{k_1-1}\). Correct. The complete inequality was also tested on random states (`lemma91.txt`), also with windows much longer than \(\kappa\).

*Section 10.* (G1)–(G5), (10.3). (10.4) in the three cases: in case (i) the cone estimate is used for all \(k\) with \(y-2\ell\le k\le y\), and its error \(x^2/(3T)\le C\ell^2/T\) is the reason for \(T>\ell\). (10.5) at \(k_1=0\). At a jump one site is added and at most one is removed; the removed site has \(\varphi\le e^{(E_1+1)/\kappa}\) by (10.5) for the new window. (10.6)–(10.9). Correct.

*Section 11.* The slope changes from 1 to \(-9\) at \(Y=\lfloor X-\ell/2\rfloor\). The right end has \(G+10(k-Y)_+\ge3\ell-32h_1>0\). The cost is \(C\Lambda h_1=C\ell^{0.94}\). The case \(t_0<h_1\) starts from (H1). Correct.

*Section 12.* Corollary 2(b): Arzelà–Ascoli and the weighted \(\ell^2\) estimate for differences; correct. Proposition 3: \(\frac d{dt}\sum u_k=\frac12\sum(u_k-u_{k+1})^2\), bounded sum, Lipschitz integrand; correct.

*Why it works.* For an entropy solution of the limit equation the Lax–Oleinik formula over a time \(T\gg\ell\) gives averages over \(\ell\) sites that exceed those over \(2\ell\) sites by a relative error \(O(\ell/T)\) only. Sections 7–11 show that the chain follows this formula on the scale \(\ell\) up to \(\ell^{99/100}\).

## 4. Numerical evidence (not part of any proof)

| File | Content | Result |
|---|---|---|
| `algebra.py` | all identities, exact | all residuals 0 |
| `pointwise.py` | Lemma 8.1 from the definition (8.2), 500-bit arithmetic, \(10^{14}\le\kappa\le10^{120}\), local search | \(\Lambda F_1\le4.8\) (proof: 200), \(F_{-9}\le113\Lambda\); the inequality already holds for \(\kappa=10^4\), \(\Lambda=30\) |
| `lemma91.py` | Step 2, (9.6), Step 3 of Lemma 9.1 on random states with huge values | no violation |
| `omega.py` | the weight \(\omega\) | agrees |
| `cone.py` | cone estimate for six solutions, \(\tau=5,\dots,80\) | error at most 1.06, no growth in \(\tau\) |
| `windows.c` | 104 runs (constant, periodic, random, sine, bang-bang feedback, energy-regulating forcing; ordered, random, block, ramp and cosine data; 2600 sites, \(t\le600\)) | \(\max\sum_{n\text{ sites}}u_k^2-n\) is at most 1.47 for all \(n=1,2,4,\dots,1024\) |
| `adjoint.c` | gradient ascent with exact adjoint over all forcings and data, window and time fixed, \(n\le128\), \(t\le100\) | largest excess 1.18; it does not grow with \(n\) or \(t\). Largest \(\int_0^t(fu_0-1)\): 0.4109 for all \(t=10,20,\dots,160\) |
| `inflow.py` | Lemma I of Section 8 | exact identity; no violation in \(4\cdot10^6\) states and 7 solutions |
| `related_chains.py` | modified chains, point (6) | see there |

So the key inequality (5.2) is far from being violated: in all runs \(\mathcal A(n)\le1+1.5/n\). (The search with `adjoint.c` finds local maxima only; the simple runs of `windows.c` reach slightly more for small \(n\).)

## 5. Literature and novelty

*Searches, 22 December 2026:* arXiv (energy-preserving chain, dyadic and shell models since September 2026, Obukhov and Desnyansky–Novikov models, single-entropy results), web, Crossref; the literature report of the first pass.
* No paper on the chain with constant coefficients and bounded data of infinite energy was found, and no mention of Nazarov's problem 7. Verdict: **new as far as I can tell.**
* M. Dai, X. Yang, arXiv:2612.22930 (14 December 2026) study \(u_k'=u_{k-1}u_k-au_{k+1}^2\), \(a<1\), also with \(\ell^\infty\) data. It is a different chain (see (6)), and for data with a positive limit there is blow-up. No overlap.
* The method is credited correctly. In De Lellis, Otto, Westdickenberg (Quart. Appl. Math. 62 (2004), no. 4, 687–700) Theorem 2.3 is proved in Section 4: 4.1 subsolution, 4.2 supersolution with the test function \(\min\{h-\zeta-\delta,0\}\) and Proposition 3.2(a), \(3B(u^2,u^2)\ge\langle(u-\langle u\rangle)^4\rangle\). Panov's paper is first (Math. Notes 55 (1994), 517–525). All bibliographic data agree with Crossref.
* One may add: G. Cao, G.-Q. Chen, *Minimal entropy conditions for scalar conservation laws with general convex fluxes*, arXiv:2212.11430.

## 6. Optional remarks (no fix is required)

* **O1.** See Section 8: the number 2 in (5.2) can be replaced by 1.
* **O2.** Section 12: "Periodic Volterra and Toda lattices have nonconstant periodic orbits": say "with at least three sites".
* **O3.** In Section 13 the file `check_pointwise.py` still refers to "Section 5" and to the constant 26 of an earlier version. This does not matter.

## 7. Accepted wording for the sheet

> **Our progress:** verified (passed hostile audit and blind reconstruction) — solved (yes): there is an absolute constant \(C\) with \(\sup_{j\ge0,\,t\ge0}u_j(t)\le C\) for every measurable \(f\colon[0,\infty)\to[0,1]\) and all data \(0\le u_j(0)\le1\). The constant is not explicit in a useful sense; the value 100 named in the source is not proved.

The LaTeX text proposed in Section 17 of the constructor is acceptable. Not acceptable: any statement that \(u_j(t)\le100\) is proved.

## 8. Addition: long windows have average energy at most \(1+o(1)\) (auditor's own; needs a second check before use)

**Lemma I (energy inflow).** Let \(u\) be a solution with \(0\le f\le1\), \(u_j\ge0\), bounded on finite time intervals, and put
\[
B(t)=\tfrac12\sum_{k\ge0}(-\tfrac12)^ku_k(t)+\sum_{k\ge0}2^{-k}(u_k(t)-1)^2 .
\]
Then \(B'\le1-fu_0\) for almost every \(t\). If the data are in \([0,1]\), then \(\int_s^tfu_0\,dr\le(t-s)+7\) for all \(0\le s\le t\).

*Proof.* Write \(\rho=-\frac12\), \(w_k=u_k-1\ge-1\), \(S=\sum_{k\ge0}2^{-k}w_k^2\), \(L=fu_0-1+B'\). The series can be differentiated term by term. With \(u_{-1}^2=f\),
\[
\Bigl(\tfrac12\sum\rho^ku_k\Bigr)'=\tfrac12\Bigl[f+\sum_{k\ge0}\rho^{k+1}u_k^2-\sum_{k\ge0}\rho^ku_ku_{k+1}\Bigr],\qquad
\Bigl(\sum2^{-k}w_k^2\Bigr)'=2(u_0-1)(f-1)-\sum_{k\ge0}2^{-k}(1+u_{k+1})w_k^2 ;
\]
the second formula is the computation in (F2) with \(c=1\). \(L\) is affine in \(f\) with \(\partial_fL=3u_0-\frac32\). For \(f=1\) insert \(u_k=1+w_k\). The constant terms cancel, because \(\sum\rho^{k+1}-\sum\rho^k=-1\). The linear terms cancel, because the coefficient of \(w_0\) is \(1+\frac12(2\rho-1)=0\) and the coefficient of \(w_k\), \(k\ge1\), is \(\frac12\rho^{k-1}(2\rho^2-\rho-1)=0\). Hence
\[
L=R+(1-f)\bigl(\tfrac32-3u_0\bigr),\qquad R=\tfrac12\sum_{k\ge0}\rho^k\bigl(\rho w_k^2-w_kw_{k+1}\bigr)-\sum_{k\ge0}2^{-k}(1+u_{k+1})w_k^2 .
\]
From \(|w_kw_{k+1}|\le\frac{\sqrt2}2w_k^2+\frac1{2\sqrt2}w_{k+1}^2\) and \(\sum_{k\ge0}2^{-k}w_{k+1}^2\le2S\) we get \(\sum2^{-k}|w_kw_{k+1}|\le\sqrt2\,S\). Therefore \(R\le\bigl(\frac14+\frac{\sqrt2}2-1\bigr)S\le0\).
If \(u_0\ge\frac12\), then \(L\le R\le0\). Let \(u_0<\frac12\) and \(x=1-u_0\in(\frac12,1]\). In the same way the terms of \(R\) with \(k\ge1\) have a sum \(\le0\). The terms with \(k=0\) are \(-\frac14x^2+\frac12xw_1-(2+w_1)x^2=-\frac94x^2+w_1x(\frac12-x)\le-\frac94x^2+x(x-\frac12)\), because \(w_1\ge-1\) and \(x(\frac12-x)\le0\). So
\[
L\le-\tfrac94x^2+x^2-\tfrac x2+3x-\tfrac32=-\tfrac54(1-x)^2-\tfrac14<0 .
\]
This proves \(B'\le1-fu_0\). By (F2), \(\sum2^{-k}(u_k-c)^2\le2\) with \(c=2^{-1/2}\). By the triangle inequality \(\sum2^{-k}w_k^2\le2(2-c)^2\le3.35\) and \(\frac12\sum2^{-k}u_k\le\frac1{\sqrt2}\bigl(\sum2^{-k}u_k^2\bigr)^{1/2}\le\frac1{\sqrt2}(\sqrt2+1)\le1.71\). So \(-1.71\le B\le5.06\), and \(B(s)-B(t)\le7\). ∎

**Theorem 1′.** There is an absolute constant \(C\) such that for all \(f\) and data as in Theorem 1
\[
\sum_{k=i+1}^{i+n}u_k(t)^2\le n+C\,n^{99/100}\qquad\text{for all }n\ge1,\ i\ge-1,\ t\ge0 .
\]
The leading term is sharp (\(u\equiv1\)).

*Proof.* In Proposition 5.1 replace (H3) by
(H3′) \(v_{-1}\le1\), \(v_0\le3\), and \(\int_s^{s'}v_{-1}^2v_0\,dr\le(s'-s)+7\) for \(0\le s\le s'\le t_0\).
The proof needs only the following changes. (G2) becomes \(G(-1,s')\ge G(-1,s)-14\) for \(s\le s'\), because \(\partial_sG(-1,s)=2-2v_{-1}^2v_0\). (G2) is used only for lower bounds of \(G(-1,\cdot)\) and \(G(0,\cdot)\): in (10.5) if \(k_1=0\), at the end of (10.9), and in Section 11 (left end if \(X<2\ell\); the case \(i=-1\)). There \(E_1+1\) and \(E_3+1\) are replaced by \(E_1+15\) and \(E_3+15\), which changes nothing in the exponents. In the estimate of \(I_1\) the bound \(\frac23(\frac32)^3\le3\) becomes \(\frac23\cdot27=18\). Lemma 6.1 uses only \(v_{-1}\le1\). Section 9 is not affected.
In Section 5 put \(A=\max(\mathcal A(2\ell),1)\). Then (H1), (H2) hold as before, \(v_{-1}^2=f/A\le1\), \(v_0\le3/\sqrt2\le3\), and by Lemma I
\(\int_\sigma^{\sigma'}v_{-1}^2v_0\,d\tau=A^{-1}\int fu_0\,dt\le A^{-1}\bigl(A^{-1/2}(\sigma'-\sigma)+7\bigr)\le(\sigma'-\sigma)+7\). So
\[
\mathcal A(\ell)\le(1+C_1\ell^{-1/100})\max(\mathcal A(2\ell),1)\qquad(\ell\ge\ell_0).
\]
Since \(\limsup_{\ell\to\infty}\mathcal A(\ell)\le1\), the iteration gives \(\mathcal A(\ell)\le\prod_{i\ge0}\bigl(1+C_1(2^i\ell)^{-1/100}\bigr)\le1+C\ell^{-1/100}\) for \(\ell\ge\ell_0\), for every \(t_*\). For \(n<\ell_0\) use Theorem 1. ∎

By scaling, \(0\le f\le M^2\) and \(0\le u_j(0)\le M\) give \(\sum u_k^2\le M^2(n+Cn^{99/100})\), also for the two-sided chain.
