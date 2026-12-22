Curated by Paata Ivanisvili

# Hostile audit A of N181: backward non-uniqueness for smooth nonlinearities

Main object: `constructor_A.md`, md5 `769964ca6d30b30b8730394df3e73fcc` (as in `MAIN_READY.txt`): Theorems 1-3, Corollary 4, Remarks 3.11.
Audit made on Monday 21 December 2026, from 20:38 PT. Rules: `RULES_AUDIT2.md`; `targets/ROLES.md`, "Hostile auditor". No `blind_*` file of the target was read.
Code of this audit: `code_audit_A/`, written from the definitions; nothing was taken from `code_A/`.

STATUS: main part (Sections 1-8) complete; the optional file `constructor_A2.md` is treated in Part B (in progress).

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

I tried to break the mathematics and found no gap. Every inequality in 3.1-3.10 was rechecked by hand; the ones that can be tested by a machine were tested independently (Section 5).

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

All with truncated numbers of blocks, step function $h$ exactly as in Lemma A.

1. `check_equation.py` (ball arithmetic, Taylor series): $(Ae)'+(I-cS-R)e=0$ **with all $t$-derivatives of order $<8$** at 13 kinds of points per block (inside, all four switching windows, $\sigma_k$), for $(\gamma,s)=(\frac14,2),(\frac14,3),(\frac1{10},\frac32),(\frac14,\frac{11}{10})$ and $d_k$ from 2 to 13: relative residual at most $2\cdot10^{-142}$. The last coordinates are positive.
   The logarithm of the amplitude falls by $24(d_k+d_{k+1})/c$ from $\tau_k$ to $\tau_{k+1}$, as it should.
2. `check_derivatives.py`: $\bigl(\sup_t\|\partial^mR^\bullet_k\|/((m!)^{s'}N_k^me^{-d_k/4})\bigr)^{1/(m+1)}$ for $m\le16$, $d_k=3,\dots,41$, $s=2,3,\frac32$: never above $0.41$, no growth in $m$ or $k$. So (3.3) and Lemma F hold with room to spare.
3. `integrate_ode.cpp`: the differential equation itself, with $R(t)$ from its definition, integrated from $e(0)$ by an extrapolation method of order 16 in 113-bit arithmetic. For $d=2$ the computed solution follows the claimed one through two complete changes of block (error of the direction $4\cdot10^{-20}$ at $\tau_{k_0+1}$, $7\cdot10^{-12}$ at $\tau_{k_0+2}$, $\log|e|$ correct to all
   printed digits). Later, or for larger $d$, it falls onto a slower solution. This must happen: the claimed solution is unstable, relative errors grow like $e^{6d}$ per block. (It is no contradiction to the theorem, but nobody will ever see such an extinction in a simulation.)
4. `check_parameters.py`: (3.1), (3.2), Lemma E(a), the exponent in Lemma E(b) for $c\in[0.002,0.125]$, $\alpha\in[0.02,0.99]$ and all $k$ with $\mu_k\le10^9$; Lemma C at random complex points for $d\le150$ (the bound is attained up to the factor $0.996^i$); (3.4); derivatives of $\Theta$ up to order 30. No violation.
5. The script of the report was run once more: all numbers of its Section 4 are reproduced.

## 6. Literature (point 6 of the task)

* *Works citing the source.* OpenAlex record W4293193617: cited by 0 (record updated 8 December 2026); Crossref 0; Semantic Scholar 0; OpenCitations 0. arXiv listings of both authors from March 2022 to December 2026 (15 and 9 papers): nothing on this equation. arXiv, all papers on "backward uniqueness" from March 2022 on (24 titles read): nothing.
* *Lions-Malgrange 1960*, pp. 277-279 and 284-286 read. Problem 3.4, p. 285, is quoted correctly in the report. 105 citing works in Semantic Scholar: titles read, none answers it. Evidence that it was still considered open: K. Watanabe's project report (KAKENHI 01540133, 1989/90: "this problem is still open up to now"), J. Johnsen, arXiv:1912.09372, Remark 11 (the $t$-independent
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
4. *Section 5, last line, and Remark 3.11(5):* "for $A\ge0$ with $D\mathcal G$ symmetric, uniqueness holds" is verified in the project for injective $A\ge0$ only (`paper/backward-uniqueness`, Theorem 1.3(d)); for general $A\ge0$ refer to the short proof in Part III of the second file, which is correct (Part B below).
5. If a sentence about $D\mathcal G(0)$ is wanted anywhere, it must not say $D\mathcal G(0)=0$ for the $\mathcal G$ of the report; use Remark M1.

**Remarks of the auditor (mine, not verified by anybody else; optional).**
*M1. $\mathcal G$ can be zero near the origin.* Replace $\Psi$ for $y\le y_0:=e^{-t_*}$ by $c\,h\bigl(\frac{3y}{y_0}-1\bigr)S$. This is $cS$ for $y\ge\frac23y_0$ and $0$ for $y\le\frac13y_0$, so $\Psi$ stays Gevrey with $\sup\|\Psi\|\le\gamma_1$; choose $r$ afterwards. $x_2$ still solves the equation since $\mathcal G(y,0)=0$; $x_1$ does because $\Psi$ was changed only where $e=0$. Then $\mathcal G=0$ on
$\{y\le\frac13y_0\}$, in particular $D^m\mathcal G(0)=0$ for all $m$, as for the quadratic nonlinearities of the source.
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
