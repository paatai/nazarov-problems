Curated by Paata Ivanisvili

# Hostile audit A of N181: backward non-uniqueness for smooth nonlinearities

Main object (Part A): `constructor_A.md`, md5 `769964ca6d30b30b8730394df3e73fcc` (as in `MAIN_READY.txt`): Theorems 1-3, Corollary 4, Remarks 3.11.
Optional object (Part B, separate verdicts): `constructor_A2.md`, version with md5 `cbceb124242ed976702f5b1aacc2eca1` (unchanged from 21:14 PT to the end of this audit): Theorems 5, 6, 7, 9, 10, Corollary 11, Remark 8, Proposition P.
Audit made on Monday 21 December 2026, from 20:38 PT. Rules: `RULES_AUDIT2.md`; `targets/ROLES.md`, "Hostile auditor". No `blind_*` file of the target was read.
Code of this audit: `code_audit_A/` (outputs in `code_audit_A/output/`), written from the definitions; nothing was taken from `code_A/`.

**Summary.** Main file: all claims **VALID**; a few fixes of wording (Section 7). Optional file: all claims **VALID**, with the minor fixes F1-F5 of Section B4. The answer to the question of N181 is *no*. It is supported by two independent proofs: the block construction of the main file, and the explicit parabolic system of Part VI of the second file.

---

# Part A. The main file

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 1 (linear equation, $C^\infty$ coupling of small norm, solution extinct at $t_*$) | **VALID** |
| Theorem 2 (answer *no* to the question of Nazarov and Zumbrun under their condition (1.2)) | **VALID** |
| Theorem 3 (Gevrey classes, every order $s>1$, uniform constants) | **VALID** |
| Corollary 4 (Problem 3.4 of Lions and Malgrange, answer *no*) | **VALID**; one line has to be added (fix 3) |
| Remarks 3.11 (1)-(5) | **VALID** |
| Section 4 (numerical check) | reproduced, all numbers correct |
| Sections 5, 6, 8 (what it means, literature, sheet text) | **VALID WITH FIXES** 1-4 of Section 7: wording only |

I tried to break the mathematics and found no gap. Every inequality in 3.1-3.10 was rechecked by hand; the ones that can be tested by a machine were tested independently (Section 5). Theorems 1-3 also follow from Theorem 10 of the second file, whose proof is short, explicit and shares nothing with the block construction except 3.9 (Part B).

## 2. Is it the question of the source? (point 1 of the task)

Source text, read in the arXiv TeX file of 2203.14862v1 (the only arXiv version; the journal text on the publisher's page has the same paragraph): equation (1.1), $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$; $\mathbb H$ separable, "$A$ is a constant bounded self-adjoint
operator" (one-to-one is mentioned only as the case they have in mind); (1.2): $\mathcal G$ infinitely differentiable, $\mathcal G(0)=0$, $\sup\|D_x\mathcal G\|\le1/4$, $\sup\|D^k_x\mathcal G\|<\infty$ for all $k$; solutions: $x\in L^2_{loc}$, $Ax\in H^1_{loc}$, (1.1) in $L^2_{loc}$.
Section 5, second paragraph: "... the question of backward uniqueness of solutions of (1.1), i.e., whether $L^\infty(0,+\infty)$ solutions agreeing on $t\ge t'>0$ must agree on $t>0$."

| | source | counterexample |
|---|---|---|
| $A$ | bounded, self-adjoint; "in mind": one-to-one, not boundedly invertible | compact, positive, one-to-one, not boundedly invertible |
| $\mathcal G$ | $C^\infty(\mathbb H;\mathbb H)$, (1.2) | Fréchet $C^\infty$, (1.2) with $\gamma$ in place of $\frac14$, also bounded (so (1.2) holds with $k=0$ too) |
| solutions | $L^\infty(0,\infty)$, weak $L^2_{loc}$ | $C^\infty([0,\infty))$, bounded, exponentially decaying, in $H^1$ |
| property | agree for $t\ge t'$ $\Rightarrow$ agree for $t>0$ | agree exactly for $t\ge t_*$ |

So the counterexample is of exactly the required type; the notion is "two solutions that coincide from some time on coincide always", not only "a solution that vanishes vanishes" ($x_2\neq0$ here). The precise restatement on the sheet is the same question.
Two differences to the wording of my task: (a) the report does **not** claim $D\mathcal G(0)=0$, and it is false for its $\mathcal G$: $D\mathcal G(0)=0\oplus cS\ne0$. The source does not ask for it. It can be had for free, see Remark M1. (b) The answer is for *some* $A$ and *some* $\mathcal G$; the bilinear Boltzmann-type $\mathcal G$ is
analytic and not touched. The report says so.

## 3. Line by line

*Lemma A.* $\operatorname{Re}z^{-a}\ge\frac12x^{-a}$ on $|z-x|\le\varepsilon x$, Cauchy, $\sup y^{m/a}e^{-y/2}=(2m/(ae))^{m/a}$, order $1+\frac1a=s'$: correct; product and primitive: correct.
*Lemma B.* Number of compositions $\binom{m-1}{k-1}$, $\sum_k(k!)^{s-1}\binom{m-1}{k-1}(A_1B)^k\le(m!)^{s-1}A_1B(1+A_1B)^{m-1}$: correct.
*Lemma C.* $Q_i(\varsigma)=\mathbb E(-\varsigma/L+iZ/\sqrt L)^i$, $(\mathbb E|Z|^i)^{1/i}\le\sqrt i$ for even and odd $i$: correct, for complex $\varsigma$ too.
*Lemma D.* (a) is an identity (rechecked for $j=1$, $j\ge2$ and $j=d$). (c) the disc $|z-t|\le T/8$ stays in $|z-\tau|\le\frac58T$, so $|Q_i|\le(\frac34)^i$: correct.
*(3.1), (3.2).* $8/T_j=c\mu_j/(8d_j)\le\frac c8\mu_j^{1-\alpha}$; $\frac{cq}8\le1$; $\theta_k\ge T_k/(8q)$; $c\mu_k\theta_k\ge8d_k/q$: correct. The windows are disjoint and ordered, $J_k$ contains them, $t_*<\infty$ because $\alpha<1$.
*Lemma E.* (a) lower bound $\mu_k[\frac{3c}8+\frac{c^2}{32}]$, upper bound $c\mu_k$; $D_k$ is a polynomial of degree 2, $|D_k''|\le2c\mu_k/T_k$ since $q^2<2$: correct. (b) $\frac3{32}-\frac2{64}=\frac1{16}$, $\frac1{16}\cdot\frac8q=\frac1{2q}>\frac13$: correct, also on $W_k^-$.
*Supports, (i)-(iv).* $\chi_k=1$ on $W_k^+$, $\chi_{k+1}=1$ on $W_k^-$, $\eta_k=1$ on $\operatorname{supp}\chi_k$, all windows in $J_k\cap J_{k+1}$: correct, also for the first block ($\sigma_{k_0-1}+\theta_{k_0-1}<0$).
*Lemma F.* All factors are of the form (constant)$^{j+1}(j!)^{s'}N_k^j$; the constant $C_1$ depends on $h,s'$ only, not on $c$, $k$, $k_0$; one factor carries $e^{-d_k/4}$; $N_k=(\mu_k^\alpha)^b$ and $d_k\ge\mu_k^\alpha$ give the loss $(m!)^b$. The series of all derivatives converge uniformly in operator norm, so $R\in C^\infty(\mathbb R;\mathcal L(H_0))$ *across* $t_*$. $C_2$ does not depend on
$k_0$, therefore $k_0$ can be chosen afterwards. Correct. This is the point where a construction with infinitely many blocks could have failed (point 2 of the task); it does not.
*Lemma G.* $\int_{\sigma_{k-1}}^{\sigma_k}\rho_k=\frac34\mu_kT_k=48d_k/c$; $a_k\ell_k\le\lambda_{k-2}$ on $\operatorname{supp}\chi_k$; $\sum_k\mu_k^mB_k<\infty$: correct. $e(t)\ne0$ for $t<t_*$ because the coordinate $\langle e,\phi_{k,d_k}\rangle$ equals $a_k\ell_k>0$ for some $k$.
*Lemma H.* The three rank-one terms reproduce exactly the three error terms of (3.5): correct. At and after $t_*$ both sides vanish, $e$ is $C^\infty$ there; so the equation holds in the classical sense for every $t\ge0$ (point 3 of the task).
*3.8.* $c=\frac\gamma2\le\frac18$, $b=\frac{s-1}2$, $s'+b=s$; $\|P\|\le c+\varepsilon(k_0)C_2\le\gamma$: correct.
*3.9.* $\Theta$ is smooth because it is a function of $|u|^2$ times $u$; (3.6) and the polarization constant $e^m$: correct (for real Hilbert spaces the constant is even 1). $\Lambda$ depends only on $h$, not on $H_0$, so choosing it before $P$ is legitimate. $\Psi$ is $C^\infty$ across $y=e^{-t_*}$, since $P=cS$ for $t\ge t_*$, and
constant near and below $0$. $\|D\mathcal G\|\le2r\sup\|\Psi'\|+\Lambda\gamma_1\le\gamma$, the bounds for $D^m\mathcal G$ hold on all of $\mathbb H$. Both functions solve the equation. Correct.
*3.10.* $w=A^{1/2}e$, $V=\operatorname{Ran}A^{1/2}$: correct; see fix 3.
*3.11.* (1)-(5) correct. In (5): $\mathcal G$ is linear in $u$ near the common trajectory, $D_u\mathcal G(y,0)=\Psi(y)$, and $\Psi$ is constant on one side of $e^{-t_*}$ but not on the other, so it is not analytic there.

*Gevrey statement (point 5 of the task).* The class used is: $\|D^m\mathcal G(x)\|\le C^{m+1}(m!)^s$ for all $x\in\mathbb H$ and $m\ge1$, norms of bounded $m$-linear maps, one $C$ for the whole space. This is the usual (Roumieu) definition in its strongest, global form; for $s=1$ it is uniform real-analyticity. As $s>1$ is arbitrary, the
Beurling-type condition ($\forall\varepsilon\,\exists C_\varepsilon$: $\le C_\varepsilon\varepsilon^m(m!)^s$) can be had as well. Constants depend on $\gamma$ and $s$, as they must.

## 4. No conflict with the positive results (point 4 of the task)

* `paper/smooth-backward-uniqueness`, Corollaries B, B', C, B$_M$: $\mathcal G$ analytic or in a strongly log-convex quasi-analytic class. Here $\mathcal G$ is neither, near the point $(e^{-t_*},0)$ of the common trajectory. Proposition `prop:structure` lists what a counterexample must satisfy: extinction to infinite order (true, $\log\frac1{|e(t)|}$ grows like
  $(t_*-t)^{-\alpha/(1-\alpha)}$), no analyticity on balls that contain the tail (true), $C^\infty$ coupling of norm $\le\frac14$ (true). Proposition `prop:ML`(ii): the coupling must be non-constant on every interval ending at $t_*$ (true).
* Theorem A$_M$ (regularity in time in the class of $\mathcal G$, with a constant independent of $A$) predicts that $x$ is Gevrey of order $s$ in time. Direct estimate for the example: $\sup_k\mu_k^m\exp(-C\sum_{j<k}d_j)\approx(m!)^{1/\alpha}$, so $e$ is Gevrey of order $\max(s',\frac1\alpha)=\frac{1+s}2<s$. Consistent.
* `paper/backward-uniqueness`, Theorem 1.3: (a) closed range, (b) $A\le0$, (c) constant linear $\mathcal G$, (d) $D\mathcal G$ self-adjoint. In the example $A>0$ has non-closed range, $P$ depends on $t$, and $P$ is close to $cS$ with skew part of norm about $c$. No conflict. Proposition `prop:smooth` (no $C^{1,\alpha}$ map for spirals) concerns another geometry.
* Problem `prob:ML` of the first paper ("must $e$ vanish?") is answered by Theorem 1: no. The sentences "the question remains open" in both papers and on the sheets N181, N182 have to be changed when the result is adopted.
* Classical theorems (Lions-Malgrange, Agmon-Nirenberg, Bardos-Tartar): they need a symmetric principal part or a skew part of lower order. Here the skew part has the order of the principal part. No conflict.

## 5. Numerical verification (point 7 of the task)

All with truncated numbers of blocks; step function $h$ exactly as in Lemma A, except in item 3, which uses another smooth step (the identities hold for every smooth step).

1. `check_equation.py` (ball arithmetic, Taylor series): $(Ae)'+(I-cS-R)e=0$ **with all $t$-derivatives of order $<8$** at 13 kinds of points per block (inside, all four switching windows, $\sigma_k$), for $(\gamma,s)=(\frac14,2),(\frac14,3),(\frac1{10},\frac32),(\frac14,\frac{11}{10})$ and $d_k$ from 2 to 13: relative residual at most $2\cdot10^{-142}$. The last coordinates are positive.
   The logarithm of the amplitude falls by $24(d_k+d_{k+1})/c$ from $\tau_k$ to $\tau_{k+1}$, as it should.
2. `check_derivatives.py`: $\bigl(\sup_t\|\partial^mR^\bullet_k\|/((m!)^{s'}N_k^me^{-d_k/4})\bigr)^{1/(m+1)}$ for $m\le16$, $d_k=3,\dots,41$, $s=2,3,\frac32$: never above $0.41$, no growth in $m$ or $k$. So (3.3) and Lemma F hold with room to spare.
3. `integrate_ode.cpp`: the differential equation itself, with $R(t)$ from its definition, integrated from $e(0)$ by an extrapolation method of order 16 in 113-bit arithmetic. For $d=2$ the computed solution follows the claimed one through two complete changes of block (error of the direction $4\cdot10^{-20}$ at $\tau_{k_0+1}$, $7\cdot10^{-12}$ at $\tau_{k_0+2}$, $\log|e|$ correct to all
   printed digits). Later, or for larger $d$, it falls onto a slower solution. This must happen: the claimed solution is unstable, relative errors grow like $e^{6d}$ per block. (This does not contradict the theorem; it means that a floating point simulation will not show the extinction.)
4. `check_parameters.py`: (3.1), (3.2), Lemma E(a), the exponent in Lemma E(b) for $c\in[0.002,0.125]$, $\alpha\in[0.02,0.99]$ and all $k$ with $\mu_k\le10^9$; Lemma C at random complex points for $d\le150$ (the bound is attained up to the factor $0.996^i$); (3.4); derivatives of $\Theta$ up to order 30. No violation.
5. The script of the report was run once more: all numbers of its Section 4 are reproduced.

## 6. Literature (point 6 of the task)

* *Works citing the source.* OpenAlex record W4293193617: cited by 0 (record updated 8 December 2026); Crossref 0; Semantic Scholar 0; OpenCitations 0. arXiv listings of both authors from March 2022 to December 2026 (15 and 9 papers): nothing on this equation except the source itself. arXiv, all papers on "backward uniqueness" from March 2022 on (24 titles read): nothing.
* *Lions-Malgrange 1960*, pp. 277-279 and 284-286 read. Problem 3.4, p. 285, is quoted correctly in the report. 105 citing works in Semantic Scholar: titles read, none answers it. Evidence that it was still considered open: K. Watanabe's project report (KAKENHI 01540133, about 1990: "this problem is still open up to now"; seen only in the copy of a search engine, the server was down), J. Johnsen, arXiv:1912.09372, Remark 11 (the $t$-independent
  case is treated as progress on Problem 3.4), and Problem 27 (A. Lunardi, 2003) in arXiv:2410.00416.
* *Pliś 1960*, all six pages read: the description in the report is correct (blocks of size $m+3$, coefficients $C^m$, frequencies $\zeta_n>0$, slow decay with a corner entry, then fast decay, exponentially small transfer, infinitely many steps before $t=0$).
* *Pliś 1961* (Comm. Pure Appl. Math. 14, 599-617) was not accessible to me either. W. Matsumoto, Proc. Japan Acad. 50 (1974), p. 101, Example 1, attributes to it: for $m\ge6$, $\frac{m+3}2<n\le m-1$, $k>\frac{m-1}{2n-m-3}$ there are $Q$ of order $\le2m-2$ and $u\in C^\infty$, $u=0$ for $t\le0$, $u\not\equiv0$ near $0$, with
  $[\Delta^m+P_{2m-1}+t^k(\partial_t+i\partial_{x_1})^m(i\partial_{x_1})^n+Q]u=0$. So elliptic examples with $C^\infty$ coefficients and *fixed* multiplicity are known since 1961, and if only one sign of the frequencies occurs, as in the 1960 paper, they are backward parabolic examples. **Hence the $C^\infty$ (not Gevrey) part of Theorem 1 and Corollary 4 may be implicit in Pliś 1961.** The report mentions the paper in its
  Section 6 but not in the proposed sheet text (fix 2).
* Related and worth a line: A. Eden, V. Kalantarov, S. Zelik, arXiv:1108.0217 (smooth nonlinearity in Hilbert space, pairs of trajectories approaching each other like $e^{-\kappa t^2}$, coupling made autonomous by an additional variable). No extinction in finite time there.

**Novelty verdict.** Theorems 2 and 3 (the question of Nazarov and Zumbrun): NEW AS FAR AS WE CAN TELL. Theorem 1 and Corollary 4: mechanism KNOWN (Pliś 1960); $C^m$ version for every finite $m$ deducible from Pliś 1960; $C^\infty$ version possibly implicit in Pliś 1961, not checked; Gevrey version, small non-symmetric part, coercive forms and the
answer to Problem 3.4: NEW AS FAR AS WE CAN TELL.

## 7. Required fixes (all minor)

1. *Sheet text, "The norms of the solutions can be made arbitrarily small."* Say that $\mathcal G$ changes with the norm: $\mathcal G_\varepsilon(z)=\varepsilon\mathcal G(z/\varepsilon)$ has the same $\sup\|D\mathcal G\|$, but the constants for the higher derivatives grow. (Or use Remark M2.)
2. *Sheet text, credit.* Add Pliś 1961: "elliptic operators with $C^\infty$ coefficients without uniqueness were constructed by Pliś (1961)", and restrict the novelty claim to the Gevrey version, the coercive forms with small non-symmetric part and the application to (1.1).
3. *Corollary 4.* To answer Problem 3.4 literally, add that $w$ satisfies (1.1)-(1.4) of Lions-Malgrange on $(0,T)$, $T=t_*$: $w\in L^2(0,T;V)$, $w'\in L^2(0,T;V)\subset L^2(0,T;H)$, and $\psi\mapsto a(t;w(t),\psi)=-\langle w'(t),\psi\rangle_H$ is continuous for the norm of $H$, that is $w(t)\in D[A(t)]$, $w'+A(t)w=0$. (The second file contains this line.)
4. *Section 5, last line:* "for $A\ge0$ with $D\mathcal G$ symmetric, uniqueness holds" is verified in the project for injective $A\ge0$ only (`paper/backward-uniqueness`, Theorem 1.3(d)); for general $A\ge0$ refer to the short proof in Part III of the second file, which is correct (Part B below).
5. If a sentence about $D\mathcal G(0)$ is wanted anywhere, it must not say $D\mathcal G(0)=0$ for the $\mathcal G$ of the report; use Remark M1.

**Remarks of the auditor (mine, not verified by anybody else; optional).**
*M1. $\mathcal G$ can be zero near the origin.* Replace $\Psi$ for $y\le y_0:=e^{-t_*}$ by $c\,h\bigl(\frac{3y}{y_0}-1\bigr)S$. This is $cS$ for $y\ge\frac23y_0$ and $0$ for $y\le\frac13y_0$, so $\Psi$ stays Gevrey with $\sup\|\Psi\|\le\gamma_1$; choose $r$ afterwards. $x_2$ still solves the equation since $\mathcal G(y,0)=0$; $x_1$ does because $\Psi$ was changed only where $e=0$. Then $\mathcal G=0$ on
$\{y\le\frac13y_0\}$, in particular $D\mathcal G(0)=0$, as for the quadratic nonlinearities of the source, and even $D^m\mathcal G(0)=0$ for all $m$.
*M2. One $\mathcal G$ and arbitrarily small solutions.* Let $\varepsilon_n=2^{-n}$ and let $\mathcal G_n$ be the map of 3.9/M1 with $c=c_n:=e^{-1/\varepsilon_n}$ (times a small constant), $k_0=k_0(n)$ so large that $\varepsilon(k_0)C_2\le c_n$ and $t_*,t_0\le1$. As $C_2$ does not depend on $c$ or $k_0$, $\sup\|D^m\mathcal G_n\|\le C(m)c_n$ for $m\ge1$ with $r$ fixed. Put $\mathcal G=\bigoplus_n\varepsilon_n\mathcal G_n(\cdot/\varepsilon_n)$,
$A=\bigoplus_n2^{-n}\mathcal A_n$ (time scaling). Then $\sup\|D^m\mathcal G\|\le\sup_n\varepsilon_n^{1-m}C(m)c_n<\infty$, $A$ is compact and injective, and the $n$-th summand gives two solutions of norm $\le2\varepsilon_n$ that violate backward uniqueness. So for this single $\mathcal G$, flat at $0$, uniqueness fails for arbitrarily small solutions, in contrast to item (C) of the sheet.

## 8. Accepted wording for the sheet (main part only)

```latex
\textbf{Answer: no.} For every $\gamma\in(0,\frac14]$ and every $s>1$ there are a compact, injective, positive self-adjoint operator $A$ on $\ell^2$ and
$\mathcal G\in C^\infty(\ell^2;\ell^2)$ with $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\gamma$ and $\|D^m\mathcal G(x)\|\le C^{m+1}(m!)^s$ for all $x$ and $m\ge1$, for which
$\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ has two bounded $C^\infty$ solutions on $[0,\infty)$, exponentially decaying with all derivatives, that coincide for $t\ge t_*$ and differ at every
$t\in[0,t_*)$. Replacing $\mathcal G$ by $\varepsilon\mathcal G(\cdot/\varepsilon)$ one can make both solutions as small as one likes. The linear equation $\frac{d}{dt}(Ae)=-(I-P(t))e$ with a
Gevrey coupling $P$, $\sup\|P\|\le\gamma$, has a solution with $e(t)\ne0$ for $t<t_*$ and $e(t)=0$ for $t\ge t_*$. In terms of coercive, non-symmetric forms depending smoothly on $t$ this
answers Problem~3.4 of Lions and Malgrange (1960) in the negative. The result says nothing about analytic nonlinearities such as the quadratic one of the Boltzmann equation, for which see
(B), (C) below, and it does not say that uniqueness fails for every $A$.
\emph{Credit.} The mechanism (nilpotent blocks, slow decay followed by fast decay, transfer to faster blocks by tiny couplings, infinitely many steps in finite time) is that of Pli\'s, who
constructed elliptic systems with $C^m$ coefficients ($m<\infty$, 1960) and elliptic operators with $C^\infty$ coefficients and characteristics of high multiplicity (1961) without uniqueness.
As far as we can tell, the Gevrey version, the version for coercive forms with small non-symmetric part and the application to (1.1) are new.
```

---

# Part B. The optional file `constructor_A2.md` (md5 `cbceb124242ed976702f5b1aacc2eca1`)

## B1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 5(a) (non-uniqueness in every non-quasi-analytic $C\{M\}$, $(M_l/l!)$ log-convex) | **VALID** |
| Theorem 5(b) (uniqueness for all $A$, all $\mathcal G$ in $C\{M\}$ $\iff$ $C\{M\}$ quasi-analytic) | **VALID**; (i)$\Rightarrow$(ii) is item (E) of the sheet, already verified |
| Theorem 9 (the same for linear equations and for coercive forms) | **VALID** |
| Theorem 6(a) (uniqueness if $\sum_ke^{-C_\gamma N_k}=\infty$, e.g. $A=\operatorname{diag}(2^{-n})$) | **VALID** for $\gamma\le\frac14$; for $\frac14<\gamma<1$ **VALID WITH FIX** F2 |
| Theorem 6(b) (uniqueness for Lipschitz $\mathcal G$ if there are spectral gaps larger than the Lipschitz constant) | **VALID** |
| Theorem 7 and the examples (failure for a given $A$ with $\gg\log k$ dimensions in each window, e.g. $\operatorname{diag}(n^{-a})$, the kinetic multiplier) | **VALID** |
| paragraph "The threshold" in Section 0 | **VALID WITH FIX** F1 |
| Theorem 10 (explicit strongly parabolic $2\times2$ system on the circle), Corollary 11 | **VALID** |
| Remark 8 ($A\ge0$, $D\mathcal G$ symmetric) | **VALID**, also for non-injective $A$ |
| Proposition P (Pliś 1960 gives the $C^m$ version of Theorem 1 for each finite $m$) | **VALID** (checked against the six pages of Pliś) |

As far as I know, these claims have not had a blind reconstruction. By the rules of the project they are not "proved" before that. If only one of them is to be reconstructed, take Theorem 10: it is the shortest complete negative answer.

## B2. What was checked

**Theorem 5(a), Part I.**
*Lemma I1.* $\omega(\mu)=\int_0^\mu n(\sigma)\frac{d\sigma}\sigma$; $n(\Theta\sigma)\le\Theta(n(\sigma)+1)$ uses that $\lambda_l/l$ is nondecreasing; (c) for $l>\Gamma$ uses that $m_l^{1/l}$ is nondecreasing: correct. *Lemma I2*: (T1)-(T4) correct. *Lemma I3*: correct; the bump in (c) is the classical one.
*Proposition N.* The order of the choices is $c\to K\to\epsilon\to k_0$; all constants $C_i,c_i$ depend on $c$ only, $K$ and $\epsilon$ do not see the sequence $(T_k)$, only $k_0$ does. So $\delta$ may be fixed before Lemma I2 is applied; this is essential and it is right. (I.2)-(I.10) rechecked, including the case distinction for $|\xi|$ in Lemma N1 and the poles of $\tanh$ (at distance $\frac{\pi}6T_k$, outside $U_k$).
(I.12): for far $k$ each product contains one factor $B_i^\bullet$ with $\Delta_i^\bullet\ge c_2\Delta$, and $K\Delta^2/\Gamma_i\gtrsim K\Delta$ beats $|\log(\beta_k/\beta)|\le4\Delta$ for large $K$: correct. (I.14): at every time either the derivative of the step is small or $\beta_{j\pm1}/\beta_j$ is; the borderline $\frac14\theta$ works. The factor $e^{C_2\Gamma/K}$ in the functional $\psi$ is harmless because $\delta_2$ does not depend on $K$. $|1-\mathcal M|\le\frac12$ needs (T3): correct.
(N2) by Cauchy on discs inside $\Omega_{j-1}\cup\Omega_j\cup\Omega_{j+1}$: correct. In I.6 the exponential is split into two halves, one pays for $\omega(\mu_j)$: correct. The nonlinear step uses $\Lambda$ of the new cut-off, fixed before $P$: correct.

**Theorem 9.** (ii)$\Rightarrow$(iii) by $\mathcal A:V\to V$, $\langle\mathcal Av,\psi\rangle_V=\langle v,\psi\rangle_H$: correct. (I.17): correct, for $A$ of any sign. Induction (I.18): the two terms are $\le\frac{6C^2}{\alpha B}(\frac{l+1}{\lambda_l}+1)$ times the claim; $\lambda_l\ge l\lambda_1$; correct. Substitution $x\mapsto\delta+e^x$ and Denjoy-Carleman on $\mathbb R$: correct.

**Theorem 6(a).** *Lemma 6.1.* $M_{11}$ is accretive after multiplication by $J$: $1-\frac5{16}(1-\gamma)-\gamma\ge\frac{1-\gamma}2$; the negative and zero spectrum of $A$ is on the good side. Schur complement, $\|T^{-1}\|\le\|T\|^{N-1}/|\det T|$, Jensen, Blaschke product, Harnack, and one common $x\in[1,2]$ for all zeros: correct, uniform in $P_*$ and $\Lambda$, exponential in $N$.
*Proposition 6.2*: Fourier transform of $u=\zeta e^{\lambda t}e$, absorption of $P(t)-P_*$: correct. *Proposition 6.3*: monotonicity of $\hat t(\mu)$, (II.5) used with $\mu=2^{k-1},\lambda,2^{k+2}$, exponents $2^{k-3}\tau_k$ against $2^{k-6}\tau_k$, constant $8\sqrt2\cdot2^7<2^{12}$, sum of the overlapping intervals $\le3(t_*-t_0)$: correct.
**Theorem 6(b).** $J(I-\lambda_nA)\ge(g_*+\gamma)I$, $AJ\le\alpha_nI$, $\frac d{dt}\langle AJw,w\rangle\le-2g_*|w|^2$: correct. It fits the first counterexample of the project: there $A=\operatorname{diag}(q^n)$, $q=1-\gamma_0/8$, needs $\operatorname{Lip}(\mathcal G)\ge\gamma_0/16$, and (b) gives uniqueness below $\frac{1-q}{1+q}=\frac{\gamma_0}{16-\gamma_0}$.
**Theorem 7.** The formulas of the main file hold for every $L\ge64d$ with $T=L/(c\mu)$: checked for Lemmas C-H. $\sum_kk^{2m}e^{-d_k/4}<\infty$ for all $m$ is exactly $d_k/\log k\to\infty$. Step 3: $\|I-\mathbf D\|\le\frac c8$; the correction $P_2=\zeta\varrho\otimes\psi$ is bounded by $C(m)\varepsilon_0(k+1)\mu_{k+1}^{m+1}e^{-\mu_k}$, with constants that do not depend on the vectors, so $\varepsilon_k$ can be fixed first: correct. Step 4: $P\phi_0=0$, $\operatorname{Ran}P\perp\phi_0$,
$\|D\mathcal G\|\le\frac c8+\frac\gamma4+\frac\gamma4$: correct. The five examples: correct.

**Theorem 10, Corollary 11.** *Lemma 10.1(a)*: correct ($\theta>\frac12$ is needed and used). *(b)*: scaling $\lambda=r\mu$, $\mathsf V(z)=\theta-1+iz+O(z^2)$, so the error in the exponent is $|r|^\theta|z|^2=O(|r|^{1-\theta})$; (VI.4) with one $\delta$ for all $s$; Laplace's method uniform in $\arg\tau$ and $|y|\le\mathcal R$: correct. In particular $W\ne0$ for small $|\tau|$ in a sector and $|y|\le\mathcal R$, which is needed because the coupling is a quotient by $W$.
*The coupling*: $F$ is supported where $\frac{2\pi}3\le|x|\le\frac{5\pi}6$, there $v=W(\tau,\mathsf y(x^\flat))$, $\operatorname{Im}(\mathsf y(x)-\mathsf y(x^\flat))=-2\kappa\cos x\ge\kappa$; $\sqrt r\gg r^{1-\theta}$; Cauchy in $\tau$ gives the Gevrey order $1+\frac1p=3-2\theta=s$: correct. Both equations of (VI.1), the smoothness at the edge of the support and at $t_*$, $u(t,0)\ne0$: correct.
$\operatorname{Re}b^2>0$, $|b^2-1|\le2\kappa$, $|bb'|\le\kappa$: correct. The passage to $(Ae)'=-(I-P)e$ on $H^1(\mathbb T;\mathbb C^2)$, $\|P\|\le3\kappa+\sup|q|$: correct; 3.9 of the main file applies because $P$ has the same constant value for $t\ge t_*$ and $t\le-t_*$.
*Sanity checks:* there is no conflict with uniqueness for autonomous sectorial equations: on the line, with $\mathsf y(x)=x+i\kappa|x|$, $\kappa<1$, the function $W(\tau,\mathsf y(x))$ grows like $e^{(1-\kappa^2)x^2/4\tau}$, so it is no admissible solution; on the circle the cut-off is essential and costs the coupling $q$. For $\kappa=0$ the coupling would not be small.

**Remark 8, Proposition P**: correct as written.

## B3. Numerics for the second file

* `check_A2_analytic.py` (ball arithmetic, $c=\frac18$, $d=10,11$, $K=1500$, four blocks, 25 times per block): $f=(Ae)'+(I-cS)e$ with all derivatives of order $<39$ (relative error $e^{-395}$), $\langle e,\psi\rangle=1$; $\log\|R\|\le-0.0023\,\Gamma_j$; $T_j(\|R^{(m)}\|/(m!\max\|R\|))^{1/m}\le2300$ for $m\le38$, levelling off: (N2) holds with a radius of analyticity of about $T_j/2300$.
* `check_A2_weights.py`: Lemmas I1, I2 for $\lambda_l=l\log^{1.2}l$, $l\log^2l$, $l^{1.3}$: no violation.
* `check_A2_resolvent.py`: $\min_{x\in[1,2]}\sup_y$ of the resolvent norm for $N\le20$ and unfavourable $A,P_*$ (shift, cyclic shift, random; eigenvalues equal or spread over the window): between $e^{0.1(N+1)}$ and $e^{0.55(N+1)}$; for a bad $x$ it is unbounded. So Lemma 6.1 has the right form, and the exponential dependence on $N$ is real.
* `check_A2_operator.py`: Theorem 7 with simple eigenvalues and vectors $\phi_{k,j}$ that are *not* eigenvectors: $(Ae)'=-(I-P)e$ with $P=[I-\mathbf D(I-cS-R)]\Pi_1+\varrho\otimes\psi$, all derivatives of order $<7$, relative error $10^{-264}$.
* `check_A2_pde.py` ($\theta=0.75,\kappa=0.3$ and $\theta=0.6,\kappa=0.9$): $W=0$ for $\tau\le0$; (VI.2) at 150 points with real and complex $\tau$, $|y|\le6.1$: the quotient stays in $[-25,27]$, no zeros; both equations of (VI.1), with $u$ differentiated by finite differences, at points where $|qv|$ is up to $0.7\,|(b\partial_x)^2u|$: relative residual between $10^{-38}$ and $10^{-13}$; $\log\max|q|$ tends to $-\kappa\sqrt r$;
  $(|\partial_t^mq|/(m!)^s)^{1/m}$ bounded for $m\le16$.
* The two scripts of `code_A/` for this file were run; their reported numbers are reproduced.

## B4. Required fixes for the second file (all minor)

* **F1.** Section 0, "The threshold": "$\gg\log k$ [in the octave] is enough" is false as it stands. $A=\bigoplus_n2^{-n}I_{\mathbb R^n}$ has about $k$ eigenvalues in the $k$-th octave, and by Theorem 6(b) uniqueness holds for all $\mathcal G$ with (1.2) (gaps $\frac13>\frac14$). This is Remark 3 of II.3 of the file itself. Write: "$\gg\log k$ in *every* window $(q^{-k-1},q^{-k}]$ with a fixed ratio $q=q_\gamma$ close to 1 is enough".
* **F2.** Theorem 6(a) for $\frac14<\gamma<1$ uses the smoothness of bounded solutions, i.e. Theorem 1.3 of the source with $\gamma$ in place of $\frac14$, for which the source has only a remark (Remark 1.2, footnote). State it for $\gamma\le\frac14$, or for solutions that are $C^1$ with bounded derivative on $[t_0,\infty)$ (for these the proof is complete for every $\gamma<1$).
* **F3.** Sheet text V.1, credit: add Pliś 1961 (fix 2 of Part A), and say that the explicit system uses Tychonoff's function and exponentially accurate quasimodes of a non-normal operator.
* **F4.** Sheet text V.1: define "$\mathcal G$ in the class $C\{M\}$" by $\|D^l\mathcal G(x)\|\le C^{l+1}M_l$ for **all** $x\in\mathbb H$.
* **F5.** Remark 1 of II.3 (Gevrey orders for a given growth of $d_k$) is proved for $R$. If the $\phi_{k,j}$ are only approximate eigenvectors, choose $\varepsilon_k$ much smaller, e.g. $\varepsilon_k=\exp(-e^{\mu_k})$, so that $P_2$ does not spoil the order. (A remark, not used.)

## B5. Novelty of the claims of the second file

* Theorems 5, 7, the equivalences in Theorem 9, the $\log k$ threshold in Theorem 6(a): NEW AS FAR AS WE CAN TELL. The scheme of Theorem 6(a) is classical: A. Friedman, Arch. Rational Mech. Anal. 17 (1964), Theorem 1 (statement read) gives uniqueness for continuous $\mathcal A(t)$ if the resolvent is $\le C/(1+|\lambda|)$ on a sequence of lines going to infinity. New are the bound of Lemma 6.1 by the local multiplicity and Proposition 6.3. The file says so.
* Theorem 10: my searches (backward uniqueness and complex coefficients, strongly parabolic systems, quasimodes/pseudospectrum, non-autonomous sectorial operators, injectivity of evolution families; arXiv, web, 105 works citing Lions-Malgrange) found no example of backward non-uniqueness for a parabolic system with $C^\infty$ coefficients. R. Redheffer, W. Walter, Math. Z. 171 (1980), 83-90, "Counterexamples for uniqueness in strongly coupled parabolic systems", is about
  *forward* uniqueness for nonlinear systems. NEW AS FAR AS WE CAN TELL; this is the most quotable result of the target.
* The general problem (uniqueness backward in time for $u'=A(t)u$, $A(t)$ sectorial) is listed as open in arXiv:2410.00416, Problem 27, and Problem 3.4 of Lions-Malgrange is mentioned as open for $t$-dependent forms in arXiv:1912.09372, Remark 11 (both read).

## B6. Accepted wording for the sheet, if both files are adopted (after a blind reconstruction of the new parts)

```latex
\textbf{Answer: no.} Let $M=(M_l)_{l\ge0}$ be positive with $M_0=1$ and $(M_l/l!)$ log-convex. We say that $\mathcal G$ is of class $C\{M\}$ if $\|D^l\mathcal G(x)\|\le C^{l+1}M_l$ for some $C$
and all $x\in\mathbb H$, $l\ge1$.
\begin{itemize}
\item[(1)] If $\sum_lM_{l-1}/M_l<\infty$ (for instance $M_l=(l!)^s$, $s>1$), then for every $\gamma\in(0,\frac14]$ there are a compact, injective, positive self-adjoint operator $A$ on $\ell^2$ and
$\mathcal G\in C^\infty(\ell^2;\ell^2)$ of class $C\{M\}$ with $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|\le\gamma$, for which $\frac{d}{dt}(Ax)=-x+\mathcal G(x)$ has two bounded $C^\infty$ solutions on
$[0,\infty)$ that coincide for $t\ge t_*$ and differ at every $t\in[0,t_*)$. With (E) below: backward uniqueness holds for all bounded self-adjoint $A$ and all $\mathcal G$ of class $C\{M\}$
satisfying (1.2) if and only if $C\{M\}$ is quasi-analytic.
\item[(2)] For a fixed $A$ the answer depends on the spectrum near $0$. Let $N_k$ be the dimension of the spectral subspace of $A$ for $[2^{-k}/11,11\cdot2^{-k}]$. There is an absolute constant $C$
such that backward uniqueness holds for all $\mathcal G$ satisfying (1.2) if $\sum_ke^{-CN_k}=\infty$, for example for $A=\mathrm{diag}(2^{-n})$. It fails for some $\mathcal G$ satisfying (1.2), with
$\sup\|D\mathcal G\|$ as small as one likes, if for every $q>1$ the dimension of the spectral subspace for $(q^{-k-1},q^{-k}]$ divided by $\log k$ tends to infinity, for example for
$A=\mathrm{diag}(n^{-a})$, $a>0$, and for the kinetic multiplier $\xi_1/\langle\xi\rangle$.
\item[(3)] Parabolic equations $\frac{d}{dt}(u,v)+a(t;u,v)=0$ with coercive forms of class $C\{M\}$ in $t$, not necessarily symmetric, have backward uniqueness in general if and only if $C\{M\}$ is
quasi-analytic. This answers Problem~3.4 of Lions and Malgrange (1960) in the negative for $C^\infty$ forms. An explicit example is the strongly parabolic system
$u_t=(b\partial_x)^2u+q(t,x)v$, $v_t=(\check b\partial_x)^2v+q(t,x-\pi)u$ on $\R/2\pi\Z$, $b=(1+i\kappa\sin x)^{-1}$, $\check b=(1-i\kappa\sin x)^{-1}$, $0<\kappa<1$, with a suitable
$q\in C^\infty$, as small as one likes, and a $C^\infty$ solution that vanishes for $t\ge t_*$ but at no time $t<t_*$.
\end{itemize}
The nonlinearities in (1) and (2) are constructed for the purpose; nothing is said about analytic ones such as the quadratic nonlinearity of the Boltzmann equation, for which see (B), (C).
\emph{Credit.} The mechanism in (1), (2) is that of Pli\'s, who constructed elliptic systems with $C^m$ coefficients, $m<\infty$ (1960), and elliptic operators with $C^\infty$ coefficients and multiple
characteristics (1961) without uniqueness. The uniqueness part of (2) uses the resolvent method of Lyubi\v{c}, Agmon--Nirenberg and Friedman. The example in (3) uses Tychonoff's solution of the heat
equation at complex points. As far as we can tell the results are new in this form.
```

## 9. Consequences for other files of the project (for the coordinator)

Sheet N181: "Literature status", "Open: the Question for general $\mathcal G$ ...", "this linear problem is also open". Sheet N182: "the smooth case (problem N181) remains open". `paper/smooth-backward-uniqueness`: abstract/introduction ("remains open"), Section `s:counter` (Problem `prob:ML`), open problems. `paper/backward-uniqueness`: introduction ("remains open in general"), Remark `rem:scope`, Section `ss:open`.
