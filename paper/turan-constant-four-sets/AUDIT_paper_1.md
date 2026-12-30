Curated by Paata Ivanisvili

# N129: paper audit 1 of paper/turan-constant-four-sets (draft)

**Verdict: ACCEPT WITH FIXES** (fatal 0, major 0, minor 3, cosmetic 1, status 1; 4 optional). All theorems, lemmas and propositions are VALID.
main.tex md5 8afa7ca60105ac24918c3c3defb7999d, commit babe29bbb. Started 30 December 2026, 06:02 PT. Finished 06:16 PT. The report of the other auditor was not opened.

## 1. Statements
| Statement | Result |
|---|---|
| beta(delta) <= log(2/delta), Corollary 1.2 | VALID |
| Lemmas 2.1, 2.2, **2.3 (with the new part (b))**, 2.5, Remark 2.4 | VALID |
| Lemmas 3.1-3.4, Proposition 3.5 | VALID |
| **Theorem 1.1** | VALID |
| **Theorem 1.3** (one proof before) | VALID |
| **Theorem 1.4** | VALID, given [L1, Corollary 1.4(b)] |
| **Theorem 1.5** | VALID, given [L1, Theorem 1.2] |
| Proposition 5.2, Corollary 5.3 | VALID |
| Remark 4.1; Section 1.3 | VALID; one sentence of 1.3 (a) needs an exception (correction 3) |
| Remark 5.1 | one sentence is wrong (correction 2) |
| Abstract | one sentence says more than is proved (correction 1) |

Degenerate cases: repeated frequencies are treated by limits with constants that do not depend on the list (Theorem 1.1), with 2K in place of K (Theorem 1.3), and are contained in [L1] (Theorems 1.4, 1.5). Sets of small measure: K_0 in Lemma 2.3 (b) does not depend on delta, so Theorem 1.3 holds for all |E| > 0. End points: x_0 may be an end point of I, and E need not come near it (Theorem 1.1 uses only (1.4) for intervals in [0,1]). Point components of E have no influence. Complex frequencies: all lists are real and nothing is claimed for complex ones; Lemma 2.2 (reflection) and Lemma 3.1 (Langer) are used for real frequencies only. n = 1: all statements are trivial. Compactness: the only limits are those in the last part of the proof of Lemma 2.3 (fixed m, S; L^2 bounds from (2.1)) and the uniform limits for repeated frequencies; both are correct.

## 2. Necessary corrections (old text, new text)

**1 (minor). Abstract, case (1), and sheet N129, (g).** In Corollary 1.2 the number $r_0$ depends on $\delta_0$, $\theta$ **and** $A$. The abstract says that $r$ depends on $\theta$ and on the lower bound for $|E|/|I|$ only, "and every constant larger than $2/\theta$ is sufficient". One $r$ for all constants $A>2/\theta$ is not proved.
Old: `There is no condition on the frequencies, and every constant larger than $2/\theta$ is sufficient.`
New: `There is no condition on the frequencies. Every constant larger than $2/\theta$ is sufficient, if $r$ may depend also on this constant.`
Sheet, old: `There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$.`
New: `There is no factor, and every constant larger than $2/\theta$ is possible in place of $4$, if $r$ may depend also on this constant.`

**2 (minor, wrong sentence). Remark 5.1.** "We do not know whether these costs can occur in all steps at the same time": they can. For $p=(1-e^{iSt})^{n-1}$ every step gives $q_1=c\,e^{iSt}(1-e^{iSt})^{k-1}$ from $q=(1-e^{iSt})^k$, and $2|q_1|/(S(q)|q|)=1/|\sin\frac{St}2|$. On the set $E$ below each step costs exactly $\beta(\delta)$ (checked also numerically, `test_sharp.py`). What is open is the best base for $\sup_E|p|$.
Old: `By Remark~\ref{rem:sharp} the cost $\beta(\delta)$ of one step is exact, but we do not know whether these costs can occur in all steps at the same time. For one progression with a large step the constant is smaller, see (b) in Section~\ref{ss:limits}.`
New:
```latex
By Remark~\ref{rem:sharp} the cost $\beta(\delta)$ of one step is exact. These costs can also occur in all steps at the same time. Let $I=[0,1]$, $S=2\pi M$ with an integer $M\ge1$, $p(t)=(1-e^{iSt})^{n-1}$ and $E=\{t\in I\,\colon\ |\sin\frac{St}2|\le\sin\frac{\pi\delta}2\}$. Then $|E|=\delta$, and for the uniform probability measure $\mu$ on $E$ and $x_0=\frac1{2M}$ we have $|p(x_0)|=2^{n-1}=\max_I|p|$ and $D_\mu(p)=(n-1)\beta(\delta)$. So the base $e^{\beta(\delta)}$ is best possible if $\sup_E|p|$ is replaced by the geometric mean of $|p|$ over $E$, and this is what the proof estimates. For $\sup_E|p|$ we do not know the best base. For one progression with a large step it is smaller, see (b) in Section~\ref{ss:limits}.
```

**3 (minor). Section 1.3 (a).** The sentence contradicts Theorem 1.4, which covers all lists for some unions of two long intervals.
Old: `For them \eqref{eq:T4} is open if both the set and the list are general.`
New: `For them \eqref{eq:T4} is open if both the set and the list are general, except for the sets of Theorem~\ref{thm:two}.`

**4 (cosmetic). `code/constants.py`.** "Decimal constants of the paper": the lines `4 sqrt2 <= 6`, `f(1/4)=0, f(1)=log 2` and `f>0 on (1/4,1]` (with the definition of `f`) belong to an older text; no such number is in the paper. Remove them, and add the numbers of Lemma 3.2 (0.9297 <= 1), Remark 4.1 (1.2784) and Section 1.6 ($2e/\pi=1.7305$).

**5 (status, sheet).** The sentences on the state of the checks ("they have no independent check yet"; "two papers are drafts"; "draft" in the list of papers) have to be changed when the papers are final.

## 3. Optional improvements

**O1 (stronger form of Theorem 1.3, my remark; needs a second reader).** *For every $\eta>0$ there are $\theta>0$ and $K$, depending only on $\eta$, such that for all lists of different frequencies as in Theorem 1.3 and $\delta=|E|/|I|$: $\sup_I|p|\le e^{(\beta(\delta)+\eta)(n-1)}\exp\bigl(\frac1{|E|}\int_E\log|p|\,dt\bigr)$. For every $\delta$ the number $\beta(\delta)$ is best possible.* Proof: in (5.1) keep $\beta(\delta)$; for the remaining $m'\le\theta(n-1)$ steps use $\log\frac2\delta-\beta(\delta)=f(\delta)/\delta\le f'(0+)=\log\frac\pi e<0.15$ ($f$ is concave, $f(0)=0$). The example of correction 2 with large $M$ satisfies the hypothesis for $n\ge2/\theta$.
**O2.** Explicit $\theta$: if the last step uses [L3, (1.5)], which has the geometric mean on the right side, then $D_\mu(q_i)\le m'\log\frac{21}\delta$, and $\theta\log\frac{21}2\le\eta$ is enough. So $\theta=\frac17$ for $A=4$ and $\theta=\frac1{12}$ for $A=3$ (lists of different frequencies).
**O3.** After Theorem 1.3: "The hypothesis implies $n\ge1/\theta$."
**O4.** Section 1.1: "We consider only real frequencies." (The question on the sheet has a factor for complex ones.)

## 4. Checks, section by section (derived again; saved as I go)
- **Section 1.3:** (a) OK. (b): the example (T_N, |p| <= 1 on E, frequencies 2 pi M {0,...,N}, cot(phi/2) = 1/sin(phi) + cot(phi), cot x >= 1/x - x) OK; it gives the lower bound cot(pi delta/4) for the best base also after eta -> 0.
- **Section 1.6:** f(0+) = f(1) = 0, f' decreasing, beta <= log(2/delta) OK; proof of Corollary 1.2 (finite net delta_k, sigma^2 = A theta/2) OK.
- **Section 2.1:** (2.1) from (1.1) for order m OK (m = 0: empty set); Lemma 2.1 OK.
- **Section 2.2, Lemma 2.2:** (2.3), reflection (same imaginary part, larger real part), (a), (c) with the point at infinity, (b) by |grad P_y| = P_y/y OK, also with zeros on the unit circle.
- **Lemma 2.3, first part:** h >= 0, (2.4) (Fatou, continuity of H up to Re = 1), (a) OK.
- **Lemma 2.3 (b) (new, no second reader before):** T >= 0, H = Poisson integral of (log|1+i xi| - T)^+, H >= log|zeta| - T, (2.5), the strip mean (1-2kappa/pi), Harnack in |zeta-2| < 1, H(2) = delta(beta-T), beta - T <= 1, the order kappa, then K_0 (independent of delta): derived again, every line. OK. Passage to arbitrary frequencies (Vitali: L^2 bounds from (2.1), also for Q_nu', which has order m-1) OK. (c) by scaling OK. Remark 2.4 OK.
- **Lemma 2.5:** q_- - q_+ = iSq, loss of exactly one frequency, (2.7), the function Q in both cases OK.
- **Lemma 3.1 (Langer), Lemma 3.2:** OK (constant (1/pi) int log(1+|v|)/(1+v^2) dv = 0.93 <= 1).
- **Lemma 3.3:** minimum -1-log 2 at Re z = 1/2, k <= u for |z| >= 2, 2.85+0.5 < 4 OK. **Lemma 3.4:** OK (h <= 1/4 gives 2h^{1/2} <= 1).
- **Prop. 3.5:** zero count (width 2(R+1)), disc in the strip, X (N <= 2m), gradient 2R/(R-1)^2 <= 8/R for R >= 2, the final formula, the order R, then eps', h OK.
- **Section 4.1-4.5:** constants in order, U_j in (0,1], s/M >= 2r, mu_s admissible and carried by E, (4.3) after dilation, e_{j+1} = a_j, disjoint index sets, the choice of j OK. Multiple frequencies: uniform limit; order m of p may be smaller than n-1 (b > 0) OK.
- **Section 4.6 and end of the proof of Theorem 1.1:** (4.4); S_e s <= eps' m' on U; strips increase, at most 2m' zeros in the largest one; 8m'/L = gamma m'; (beta+4 gamma)m <= bm OK. Remark 4.1: k(x) = 1+(1-x) log(x/(1-x)), maximum 1.278 at x = 0.782 OK. **Theorem 1.1: VALID.**
- **Section 5.1, Theorem 1.3 (one proof, no second reader before):** stopping index, m'+1 <= theta n gives m' <= theta(n-1) because theta <= 1, mean over E by (2.1), sum with 2 eta = log(A/2); lists with multiplicities (2K, limit) OK. If theta n < 1, no list satisfies the hypothesis. **VALID.**
- **Prop. 5.2, Cor. 5.3:** OK (B_i = 0 is trivial). The remark on 2e: uniform measure on a short interval, q = (z-a)^m gives log(2e|x_0-a|/|E|) OK.
- **Section 6, Theorem 1.5:** rho = W^{-2} nondecreasing with the jump at essinf E, 1+|G| <= 2, division by sqrt 2 OK, given [L1, Theorem 1.2]. **Theorem 1.4:** min d_i/|J_i| <= g/e, the product formula, alpha <= 1/4, g/|C| <= (4/3)(1/4-alpha), u+v <= sqrt(7/12), uv <= 1/(4 sqrt 3), 1.9081 < 1.91, 3.6481 < 3.65; degenerate intervals (points) can be dropped; n >= 103 (n = 102 fails) OK, given [L1, Corollary 1.4(b)].
- **Numerical tests** (`n129_paper_sets_audit1_code/`): Lemma 2.3 (b) with 400 sums (random, clustered, progressions, zeros on and near the unit circle), d = 0.02 to 1: the excess of the cost over beta(d) is at most 0.049, 0.007, 0.006, 0.001 for S/m = 30, 100, 400, 1500, uniformly in d, as the lemma says; beta <= log(2/d) and cot(pi d/4) <= e^beta on a grid; Lemma 3.3: 1.89 (bound 4). `code/constants.py`: all lines ok.

## 5. Known and new, quotations, sheet, formal points
- [L1, Theorem 1.2] (one polynomial for all a, hence for all nondecreasing weights; frequencies with Im <= 0) and [L1, Corollary 1.4(b)] (rho(1+x) = (sqrt(1+x)+sqrt x)^2) agree with (6.1), (6.2). [L3, Theorem 1.4]: 21. [L4, Section 10]: progression with step 4 pi, two intervals, 1.842 against 1.345: correct. [S, Theorem 1.1]: base tends to 1 for |E|/|I| -> 1: correct. [Rep]: Theorem A there, |E|/|I| -> 0: correct.
- [Fr] (opened, arXiv v1): two farthest exponents, |p| <= |Q_a|+|Q_b|, geometric means over the original set: described correctly. [TY] (opened, arXiv): T_n(sec(s/4)) with s = 2 pi(1-delta) is the example of Section 1.3 (b), with equality only for it: correct. [Na]: the extreme frequency is removed by d/dz(z^{-r_1}p) or d/dz(z^{-r_k}p) (seen in the summary of C. Marx, not in the original).
- [Ko] (opened, arXiv): Theorem 2, spectrum in $n$ intervals, constant $(C/\gamma)^{ab(C/\gamma)^n+n-(p-1)/p}$ with an unspecified $C$: described correctly. Data of [Ko] and [TY] agree with Crossref. **Not opened:** [Na], [Re], [Tu].
- **Novelty.** Two searches (30 December 2026: sharp constant in Turán's lemma for measurable or thick sets; sums with widely spread frequencies): besides [Fr] only a paper on fractal sets (arXiv:2607.17505), which has other constants. No earlier result like Theorems 1.1, 1.3 found. The sentence on what is new in Section 1.4 is correct. The companion [L4] quotes Theorem 1.3 of this paper correctly.
- **Sheet N129,** Section "the lists and the sets for which the constant 4 is known": (c) = Theorem 1.3 with $A=3$, (g) = Corollary 1.2, (h) = Theorem 1.4, "Proof in brief of (c) and (g)": correct; changes: corrections 1 and 5.
- **Formal points.** 11 pages, no warnings, no undefined references, every reference is cited; first page, pdfauthor and acknowledgments as required; no other names of companies or AI products; no e-mail addresses.
- **STATUS.md** says "no second reader yet" for Lemma 2.3 (b) and Theorem 1.3: this audit is one.
