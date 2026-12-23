Curated by Paata Ivanisvili

# Independent complete reading (reading B): C. D. Long, "Stopping-time moments of Bernoulli factories" (N186)

Started 22 December 2026, 02:05 PT. First version 02:16 PT; final version 03:33 PT. Read before the verdict: the section "Statement" and the section "Previous results" of the sheet N186, the preprint, and Section 7 of Holtz–Nazarov–Peres. Not read: the section "Our progress" of the sheet, `deep_check_N186_A.md`, `sweep2_*`, `targets/` on this problem, the project's paper `factory-moments`. Disclosure: while working on another task (N020) I saw the first lines of one entry of `PROGRESS.md` on that paper; it says that the local condition fails in both directions by this preprint and that a slightly stronger condition, with an iterated logarithm, is sufficient. After the verdict was on file and Sections 5.1–5.10 were finished (03:20 PT), I read the project's paper for the comparison in 5.11.

## 1. Verdicts

| Question of the task | Answer |
|---|---|
| (1) Are all proofs complete and correct? | **Yes.** Every numbered statement of the preprint is proved: Theorem 1.1, Propositions 1.2, 2.3, 2.4, 2.7, 2.8, Theorems 2.1, 2.2, 2.5, Lemma 2.6, and the remark on "D1". VALID, no repair needed. (The converse in Proposition 2.3 is quoted from the project's manuscript and was not checked here.) |
| (2) Does Theorem 1.1 answer the question of the source? | **No. Referee verdict on Theorem 1.1: "reformulation".** It is the linear programming dual of the definition. **On the preprint as a whole: "partial answer"**: it proves that two natural smoothness criteria fail, and it has a sharp necessary condition; it gives no criterion. |
| (3) Can the characterization be made concrete? | **Yes, by a theorem of mine with a complete proof (Section 5; not yet audited).** For every $\alpha>0$, in the uniform and in the pointwise version, it gives a necessary and sufficient condition for all $f:[0,1]\to(0,1)$ in terms of the local approximation numbers $b_n(f;p)$ with the step $\Delta_n(p)$ of the source. For $\alpha<1$: the numbers $b_n(f;p)$ must have a majorant $M_n(p)$ that satisfies two explicit inequalities ("undecided mass is inert") and $\sup_p\sum_nn^\alpha M_n(p)<\infty$ (or $<\infty$ for every $p$). For $\alpha\ge1$ the same is needed only on the scales with $np(1-p)\ge1$, together with a simple condition at the two end points (size $n^{-\alpha}$ of the numbers $b_n$; Lipschitz for $\alpha=1$ and in the pointwise version). An explicit sufficient condition without a majorant, for every $\alpha>0$, is $\sup_p\sum_nn^\alpha\sup_yb_n(f;y)(1+\sqrt n\lvert\vartheta(p)-\vartheta(y)\rvert)^{-2\alpha}<\infty$, $\vartheta=\arcsin\sqrt{\cdot}$ (Theorem C, Section 5.12). |

**N186 is not solved by this preprint.** Recommended literature status: PARTIALLY SOLVED (preprint). By the order of the task I did not open the report of reader A, so there is no comparison here. Since my verdict is not "answers the question", I did not prepare a record (sheet, yaml, log, progress).

**Source.** Christopher D. Long, *Stopping-time moments of Bernoulli factories*, Hexagon preprint 2612.01357v1, 12 December 2026 (dated 11 December), 13 pages. PDF md5 `13b6742466687d3da21b047ac5db4dd2`, TeX (`main.tex`) md5 `8c7d18748a7522eb0c2018eb847fc31f`. Version 1 is the only version on 22 December 2026, 02:05 PT (the address of version 2 gives "not found").

## 2. Table of the proofs

Notation: $R_n(p)=\mathbf P_p(T>n)$, $\Delta_n(p)=\max\{1/n,\sqrt{p(1-p)/n}\}$, $v=p(1-p)$; $e_n(f;p)$ is the weighted local error of approximation by polynomials of degree $q$ at $p$ on the scale $\Delta_n(p)$, with weight $(1+\lvert x-p\rvert/\Delta_n(p))^{-(2q+2)}$, where $q+1>2\alpha$; sums over $n$ are dyadic.

| Item | Verdict | What I checked |
|---|---|---|
| Theorem 1.1, finite horizon | VALID | $\min(T,N)^s=\sum_{t<\min(T,N)}d_t$. Backward induction: the cost-to-go of a word depends only on (length, heads) and satisfies (1). Pure rules of horizon $N$ are finitely many, so the attainable vectors $(A,B,C)$ form a polytope; $(f,1-f,b)$ lies in polytope $+\,\mathbb R_+^{3l}$ iff all nonnegative functionals satisfy (2). Checked also by linear programming (Section 6). |
| Theorem 1.1, infinite horizon | VALID | Necessity by truncation; conditioning on the auxiliary randomness gives a mixture of pure rules. Sufficiency: behaviour rules form a compact product; the truncated $A,B,C$ are continuous in finitely many coordinates and increase with $N$; so finite solvability passes to the limit. $b(p)<\infty$ gives $T<\infty$ a.s.; then $A\le f$, $B\le1-f$, $A+B=1$ force equality. |
| (3) and the pointwise version | VALID | Homogeneity; $w=0$ is harmless ($V_{0,0}=0$ by never deciding). Sublevel sets of $p\mapsto\mathbf E_pT^s$ are relatively closed (supremum of polynomials). |
| Remark on paired and input-only tosses | VALID | $2^n\binom nk a(n,k)$ rounded down; $2(\lfloor x\rfloor+\lfloor y\rfloor)\le\lfloor2x+2y\rfloor$ gives nesting; loss $\le2^{1-n}$. So the finiteness statements transfer to the model of the source. |
| Proposition 1.2 | VALID | Gate and test: at fixed $p$ the gate opens with probability $\le2\exp(-2^{2j-1})$ for large $j$, against the cost $2^{sj^4}$. Jump of size $\ge\frac18a_j$ over a distance $4\cdot2^{-j^4/2}$: no Hölder order. Coupling: $\lvert f(q)-f(p)\rvert\le\mathbf E_p\min(1,T\frac{q-p}{1-p})\le M^{a/s}(\frac{q-p}{1-p})^a$, $a=\min(1,s)$. |
| Theorem 2.1 | VALID | $\mathbf E_p[1_{T>n}\Lambda^2]=(1+h^2/v)^nR_n(z)$; $\lvert z-p\rvert\le3\lvert h\rvert$ if $\lvert h\rvert\le v$; $\Delta_{n/16}\ge4\Delta_n$ always. Absorption of $\frac12(n/16)^\alpha M_{n/16}$ up to a finite cutoff. Complex circle: $\lvert P_m(z)\rvert\le s^mP_m(\lvert z\rvert/s)$, $s=1+O(1/m)$. Remainder $C(m/n)^{(q+1)/2}M_{m/2}$, summable because $(q+1)/2>\alpha$. Cusp: $n^\alpha\Delta_n^{2\alpha}=v^\alpha$ is constant. |
| Theorem 2.2, $\alpha\notin\mathbb N$ | VALID | $\mathbf P(K>n)=\prod_{j\le n}(1-\beta/j)\le(n+1)^{-\beta}$ from $(1-z)^{\beta-1}$; success probability $1-\mathbf E(1-p)^K=p^\beta$; $p^d\sum(n+1)^{d-1}(1-p)^n\le(d-1)!$. At $p=0$ the terms of the local sum are constant. The example does not depend on $q$. |
| Theorem 2.2, $\alpha\in\mathbb N$ | VALID | Limit $F(t)=t^{d+1}\int_Ue^{-tu}du$ with $4U=U$; a polynomial with $F(4t)=4^dF(t)$ is $ct^d$, and then $1_U=c$ a.e. by uniqueness of the Laplace transform. |
| Proposition 2.3 (first part) | VALID | $\lvert\cos^2\frac\theta2\rvert+\lvert\sin^2\frac\theta2\rvert=\cosh\Im\theta$; strip of width $m^{-1/2}$; Cauchy; Jackson of order $s>2\alpha$. |
| Proposition 2.4 | VALID | Uniform version of Theorem 2.1 for $nv\ge1$: the finitely many scales $1\le nv<C_A$ by Markov. For $nv<1$: $R_n(y)\le R_n(0)+y\sum_{i<n}R_i(0)$ (first head), summable against $n^\alpha$ exactly for $\alpha<1$. Three cases for $s$ on the circle of radius $4\Delta_m$. Telescoping of local polynomials: $e_n\le C\sum_{m\le n}(m/n)^{q+1}b_m$; I checked the case distinction $j=n$, $j<n$ and the coarse scales $mv<1$. |
| Remark on "D1" | VALID | $(n_j/m_j)^\alpha\asymp1/j$; outside its interval the $j$-th term is $O(j^{-M/(2\alpha)})$, summable for $M>2\alpha$; Theorem 2.1 for sequences with nonnegative decreasing coefficients. |
| Lemma 2.6 | VALID | (a) $R_{n_L}(u)\ge c_0A$ at some $u$ with $\lvert u-z\rvert\le w$: Taylor error $CKAr^{-\gamma}$, $\gamma=\frac{q+1}2-\alpha$. (b) $R_{n_0}(u)\le CLA$ by log-convexity of $e^{n_0B(\theta)}R_{n_0}$. (c) $D_{\rm KL}(Q\Vert P_0)=\log(R_{n_0}(u)/R_{n_L}(u))\le\log(CL)$, chain rule over $L$ blocks. (d) $\Lambda_j^++\Lambda_j^-\ge c_1Y_j$, $\mathbf E Y_j\ge c$, $\mathbf E Y_j^2\le e^{D^2/2}$; truncation at $L^{1/4}$ loses $L^{1/32-1/4}$. (e) Pinsker and Cauchy–Schwarz: loss $L^{3/4}\sqrt{\log L}=o(L)$. The constant does not depend on $K,L,n_0,z$. |
| Theorem 2.5 | VALID | (*): both estimates of $e_n(b;p)$ re-derived, splitting at $w^{-2}$ and $\lvert p-z\rvert^{-2}$. Charges $An_j^\alpha=r^{-(L+1-j)\alpha}$ do not depend on $n_0$; so the tree is fixed before the scales are chosen. Off-path nodes: $\sum A\lvert I\rvert^{-2\alpha}<1$. Lower bound: weights $n_j^{-\alpha}/Z$ cancel $n_j^\alpha$; ratio $\ge c'D^{2\alpha}$; along a path the times are distinct powers of two. $L\to\infty$ after $K$. |
| Proposition 2.7 | VALID | Order of choices: $L_i$ (from $a_i$), then the scales; earlier trees are smooth, later trees are small. The estimate (a) of Lemma 2.6 needs the moment bound only near the tree. Lower semicontinuity and Baire. |
| Proposition 2.8 | VALID | Local lower bound $\Rightarrow$ global one (interior Bernstein inequality). Constants: $z_j-z_{j+1}=0.073\cdot2^{-j/2}>2\delta_j+2\delta_{j+1}=0.053\cdot2^{-j/2}$. $F_j(z_j+t2^{-j})\to\Phi(2t)$. |

## 3. What the source asks, and what Theorem 1.1 says

**The question, verbatim** (Holtz–Nazarov–Peres, Section 7, last paragraph; compared with the TeX source of arXiv:0808.1936): "Finally, we note that that for any $\alpha>0$, it is natural to ask which functions $f$ can be simulated with a finite $\alpha$ moment, i.e., when is there a simulation algorithm for an $f(p)$-coin such that the number $N$ of tosses of $p$-coins and fair coins it uses satisfies $\mathbf E_p(N^\alpha)<\infty$. We suspect that the precise criterion should involve the Besov smoothness of $f$, with proper attention to boundary effects".

The paragraph follows a section in which rates of simulation are characterized by smoothness ($C^\alpha$, Zygmund classes). The authors know that simulation can be "recast as an approximation problem" (their Result 3, polynomial envelopes with nested coefficients), and they do not regard this as an answer. They ask for a criterion on $f$.

**Theorem 1.1, verbatim (first part).** "For any finite-valued $b:D\to[0,\infty)$, one exact randomized factory has $\mathbb E_pT^s\le b(p)$ for all $p\in D$ if and only if every such test satisfies $V_{0,0}\le\sum_i[u_if(p_i)+v_i(1-f(p_i))+w_ib(p_i)]$."

**Why this is a reformulation.**

1. It is the duality theorem for the linear program "find a rule". The left side $V_{0,0}$ is the value of the optimal stopping problem with weights $u,v,w$. The theorem says: a rule exists iff no weighted average forbids it.
2. The proof uses no property of coins. It uses only that a word has finitely many continuations and that probabilities of words are continuous. The same proof characterizes the attainable budgets for every family of laws on $\{0,1\}^{\mathbb N}$ and every sequential decision problem (this is Le Cam's theorem of 1955, as the sheet says).
3. The quantities $V_{0,0}$ are not estimated, not even up to constants. To apply the criterion to a given $f$ one has to solve the original problem.
4. It decides none of the examples of the preprint. The cusp, the power functions, the tree example and the pair $f_0,f_1$ are all treated by other arguments (likelihood ratios, entropy). A criterion that does not decide $\frac12+c\lvert x-\frac12\rvert^{2\alpha}$ is not the "precise criterion" of the source.
5. The author says himself: "It does not give a characterization by intrinsic smoothness."

**What is really new in the direction of the question.** (i) A necessary condition at a single point (Theorem 2.1), sharp enough to exclude the cusp for every noninteger $\alpha$. (ii) The local approximation sum $\sup_p\sum_nn^\alpha e_n(f;p)$, the natural Besov-type quantity with boundary effects, is necessary in the interior (and everywhere for $\alpha<1$), but not at the end points for $\alpha\ge1$, and it is not sufficient, even inside the interval. (iii) The orders of the global errors $E_k(f)$ do not determine the answer (Proposition 2.8). So the suspicion of the source is refuted for the two most natural readings of "Besov smoothness". Which functions have the property is not answered by the preprint.

**A consequence that the preprint does not state.** Nacu and Peres (Question 3 in *Fast simulation of new coins from old*, 2005) ask whether, possibly under technical conditions, a uniformly bounded $k$-th moment is equivalent to $k$ continuous derivatives. As stated the equivalence fails in both directions for every $k\ge1$: $\frac12+c\lvert x-\frac12\rvert^{2\beta}$ with $k<2\beta<2k$, $\beta\notin\mathbb N$, is of class $C^k$ and has infinite $k$-th moment at $\frac12$ for every factory (Theorem 2.1); the function of Theorem 2.2 for $\alpha=k$ has a factory with bounded $k$-th moment and no $k$-th derivative at $0$. (Their Proposition 22 concerns open subsets of $(0,1)$ and uniform tails; it is not contradicted.)

## 4. The weakest points, and why they hold

1. **Lemma 2.6: the entropy budget.** The survivors at $u$ have total relative entropy at most $\log(CL)$ with respect to fresh tosses, spread over $L$ blocks. This needs $R_{n_0}(u)\le CLA$, which is not a hypothesis; it follows because otherwise (by log-convexity in the natural parameter) one of the two initial witnesses already pays $LA$. Correct.
2. **Lemma 2.6: "any choices" of witnesses.** The averaging over random descendants in Theorem 2.5 needs the bound for every tuple $(p_j^\pm)$ with one constant. The proof fixes the tuple first and never uses more than $\lvert\lambda_\pm\mp D/\sqrt{n_j}\rvert\le1/(D\sqrt{n_j})$. Correct.
3. **Theorem 2.5: order of quantifiers.** $K$ is given by the hypothetical factory, then a tree with $L\ge L(K)$ is used; all trees are present in one $f$. The upper bound for the local sum is uniform in $L$. Correct.
4. **Theorem 2.1: absorption.** The inequality $n^\alpha M_n\le Cn^\alpha R_n(p)+\frac12(n/16)^\alpha M_{n/16}$ is summed only up to a finite cutoff, where all terms are finite. Correct.
5. **End points.** For $\alpha\ge1$ the bound $R_n(y)\le R_n(0)+y\sum_{i<n}R_i(0)$ cannot be summed, and Theorem 2.2 shows that this is a real effect: $p^\alpha$ has a factory with bounded $\alpha$-th moment although its local sum diverges at $0$.

## 5. Can the criterion be made concrete? Yes: a complete criterion for every $\alpha>0$

*Status of this section: my own theorem and proof, written on 22 December 2026, 02:35–03:17 PT, and re-read by me line by line. Nobody else has read it. It needs a hostile audit and a blind reconstruction before it is used anywhere.*

### 5.1 Statement

Notation: $\mathbb D=\{1,2,4,8,\dots\}$, and all sums over $n$ are over $\mathbb D$; $v=v(p)=p(1-p)$; $\Delta_n(p)=\max\{\frac1n,\sqrt{v/n}\}$; $\vartheta(p)=\arcsin\sqrt p$; $D(p\Vert y)=p\log\frac py+(1-p)\log\frac{1-p}{1-y}$ (relative entropy of two coins). For $q\ge0$ let
$$b_n(f;p)=E_q\bigl(f;\,[0,1]\cap[p-\Delta_n(p),\,p+\Delta_n(p)]\bigr)$$
be the *local approximation numbers* (uniform approximation by polynomials of degree at most $q$), with the step $\Delta_n(p)$ of the source.

**Definition.** Borel functions $M_n:[0,1]\to(0,1]$, $n\in\mathbb D$, form an *inert family* with constants $\gamma>0$, $C\ge2$ if for all $p,y\in[0,1]$, $n\in\mathbb D$, with $\sigma=\lvert\vartheta(p)-\vartheta(y)\rvert$,

- (M1) $M_{2n}(p)\le M_n(p)\le2^\gamma M_{2n}(p)$, $\;M_1(p)\ge1/C$, $\;\lim_nM_n(p)=0$;
- (M2) $M_n(y)\le C\,M_n(p)$ if $\sigma\le n^{-1/2}$;
- (M3) $M_k(y)\le C\,M_n(p)+e^{C(1+nD(p\Vert y))}\bigl(M_k(y)-M_n(y)\bigr)$ if $k\in\mathbb D$, $k\le n$, $\sigma\le2k^{-1/2}$, $0<y<1$.

Let $\mathcal R=\{(n,p)\in\mathbb D\times(0,1):\ np(1-p)\ge1\}$. A family $(M_n(p))_{(n,p)\in\mathcal R}$ is *inert in $\mathcal R$* if these conditions, without the one on $M_1$, hold whenever all pairs that occur, $(n,p),(n,y),(k,p),(k,y)$, belong to $\mathcal R$.

(M3) says: at time $k$ the biases $p$ and $y$ cannot be distinguished. If between the times $k$ and $n$ only a very small part of the undecided mass at $y$ disappears, less than the probability with which $n$ tosses of the coin $y$ look like tosses of the coin $p$, then at time $n$ there is still a comparable undecided mass at $p$. Undecided mass cannot disappear at $p$ alone.

**Theorem A ($0<\alpha<1$).** Let $0<\alpha<1$, $q+1>2\alpha$, and let $f:[0,1]\to(0,1)$ be continuous. Equivalent are:

1. $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$;
2. there is an inert family $M$ with $b_n(f;p)\le C\,M_n(p)$ for all $n,p$ and $\sup_p\sum_nn^\alpha M_n(p)<\infty$;
3. there is a randomized stopping time $T$ with $b_n(f;p)\le C\,\mathbf P_p(T>n)$ for all $n,p$ and $\sup_p\mathbf E_pT^\alpha<\infty$.

The same holds with "$\dots<\infty$ for every $p\in[0,1]$" in place of "$\sup_p\dots<\infty$" in all three statements. (2)$\Rightarrow$(1) is true for every $\alpha>0$.

**Theorem B ($\alpha\ge1$).** Let $\alpha\ge1$, $q+1>2\alpha$, and let $f:[0,1]\to(0,1)$ be continuous. Consider

- (e) $\lvert f(x)-f(0)\rvert\le Cx$ and $\lvert f(1-x)-f(1)\rvert\le Cx$ for $0\le x\le1$;
- (e$_\alpha$) $E_q(f;[0,\frac1n])+E_q(f;[1-\frac1n,1])\le Cn^{-\alpha}$ for all $n\in\mathbb D$;
- (i) there is a family $M$, inert in $\mathcal R$, with $b_n(f;p)\le C\,M_n(p)$ for $(n,p)\in\mathcal R$.

(P) $f$ has a factory with $\mathbf E_pN^\alpha<\infty$ for every $p\in[0,1]$ if and only if (e) holds and (i) holds with $\sum_{n:(n,p)\in\mathcal R}n^\alpha M_n(p)<\infty$ for every $p\in(0,1)$.

(U) $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$ if and only if (i) holds with $\sup_{0<p<1}\sum_{n:(n,p)\in\mathcal R}n^\alpha M_n(p)<\infty$, and (e) holds in the case $\alpha=1$, (e$_\alpha$) holds in the case $\alpha>1$.

*Continuity is no restriction.* If $f$ has an exact factory on $[0,1]$ with $N<\infty$ a.s. for every $p\in[0,1]$, then the polynomials $\mathbf P_p(N>n)$ decrease to $0$ at every point of $[0,1]$, hence uniformly (Dini), and $f$ is a uniform limit of polynomials. So Theorems A and B speak about all functions $f:[0,1]\to(0,1)$, as in the source.

**Corollary 1 (only the local approximation numbers matter).** Let $b_n(f_1;p)\le C\,b_n(f_2;p)$ for all $n,p$; if $\alpha\ge1$, let $f_1$ also satisfy (e). If $f_2$ has a factory with finite $\alpha$-th moments (uniformly bounded, or finite at every $p$), then so has $f_1$.

**Corollary 2 (explicit sufficient condition, $0<\alpha<1$).** Put
$$W_n(p)=\sup\Bigl\{b_m(f;y):\ m\in\mathbb D,\ m\ge n,\ \lvert\vartheta(y)-\vartheta(p)\rvert\le n^{-1/2}\sqrt{\log(4+\log_2(m/n))}\Bigr\}.$$
If $\sup_p\sum_nn^\alpha W_n(p)<\infty$ (or $<\infty$ for every $p$), then $f$ has a factory with uniformly bounded (or everywhere finite) $\alpha$-th moments.

*Comment.* $\sum_nn^\alpha b_n(f;p)$ is a Besov-type quantity with boundary effects. For $\alpha<1$ it must be finite, and this is not enough (Theorem 2.5 of the preprint). By Corollary 2 the distance between the necessary and the sufficient condition is only an iterated logarithm in the width of the window. The exact condition is that the numbers $b_n(f;p)$ have an inert majorant with a finite sum. For $\alpha\ge1$ the boundary effect is this: on the scales with $np(1-p)<1$ only the size $n^{-\alpha}$ of $b_n$ matters, and no summability is needed. So the suspicion of the source is right in this sense: the property depends on $f$ only through its local approximation numbers (and, for $\alpha=1$ and in (P), the Lipschitz condition at the two end points). But it is not the finiteness of a norm of these numbers.

### 5.2 Tools

$X_n$ is the mean of the first $n$ tosses. Stopping times are randomized and take values in $\mathbb D\cup\{\infty\}$; rounding up to the next number of $\mathbb D$ changes moments only by constants, and $\mathbf E_p(1+T)^\alpha\asymp1+\sum_nn^\alpha\mathbf P_p(T>n)$. $C$ denotes constants that depend only on the data named in the statement.

**(G1)** With $\sigma=\lvert\vartheta(p)-\vartheta(y)\rvert$: $\lvert p-y\rvert=\sin\sigma\,\sin(\vartheta(p)+\vartheta(y))\le2\sigma\sqrt{v(p)}+\sigma^2$. So $\sigma\le sn^{-1/2}$ implies $\lvert y-p\rvert\le(2s+s^2)\Delta_n(p)$. Conversely $\lvert y-p\rvert\le A\Delta_n(p)$ implies $\sigma\le c_An^{-1/2}$. *(Let $p\le\frac12$. If $y\le\frac34$, then $\sigma\le2\lvert\sqrt p-\sqrt y\rvert\le2\min\{\lvert p-y\rvert^{1/2},\lvert p-y\rvert p^{-1/2}\}$; use the first bound for $np<1$, the second for $np\ge1$. If $y>\frac34$, then $\frac14\le An^{-1/2}$ and $\sigma\le\frac\pi2$.)*

**(G2)** $\Delta_{n'}(p)\le\sqrt{n/n'}\,\Delta_n(p)$ for $n\le n'$. **(G3)** $D(p\Vert y)\ge-2\log\cos\sigma\ge\sigma^2$ (relative entropy is at least the Rényi divergence of order $\frac12$).

**(G4)** (Chernoff) $\mathbf P_y(X_n\in\mathcal A)\le2\exp(-n\inf_{x\in\mathcal A}D(x\Vert y))$ for Borel $\mathcal A\subset[0,1]$. With (G3): $\mathbf P_y(\lvert\vartheta(X_n)-\vartheta(y)\rvert\ge s)\le2e^{-ns^2}$. (H)

**(F1)** Let $0<y<1$, $v_y=y(1-y)$, $p=y+h\in[0,1]$, $\Lambda=d\mathbf P_p/d\mathbf P_y$ on the first $n$ tosses. If the event $\mathcal E$ is determined by these tosses and the auxiliary randomness, then $\mathbf E_y[1_{\mathcal E}\Lambda^2]=(1+h^2/v_y)^n\,\mathbf P_z(\mathcal E)$ with $z=y+\frac{2h+(1-2y)h^2/v_y}{1+h^2/v_y}\in[0,1]$, so $\lvert z-y\rvert\le2\lvert h\rvert+h^2/v_y$.

**(F2)** Let $P(x)=\sum_k\pi_kx^k(1-x)^{N-k}$, $h(x)=\sum_kh_kx^k(1-x)^{N-k}$, $\lvert h_k\rvert\le\pi_k$, $p\in[0,1]$, $P^*=\sup\{P(x):x\in[0,1],\lvert x-p\rvert\le12\Delta_N(p)\}$. Then $\lvert h(z)\rvert\le CP^*$ for complex $\lvert z-p\rvert\le4\Delta_N(p)$, with an absolute constant. Hence for $N'\ge N$ there is a polynomial $Q$ of degree $\le q$ with $\lvert h-Q\rvert\le C_q(N/N')^{(q+1)/2}P^*$ on $[p-\Delta_{N'}(p),p+\Delta_{N'}(p)]$.

*Proof.* With $s=\lvert z\rvert+\lvert1-z\rvert$, $\lvert h(z)\rvert\le s^NP(\lvert z\rvert/s)$. Let $\lvert z-p\rvert=\varrho=4\Delta_N(p)$. If $Nv<64$, then $\varrho\le32/N$ and $s\le1+2\varrho$. If $Nv\ge64$, then $\varrho\le v/2$ and, expanding the two moduli, $s\le1+\varrho^2/v=1+16/N$. So $s^N\le C$. Moreover $\lvert\lvert z\rvert/s-p\rvert\le\varrho+(s-1)\le3\varrho$. Use the maximum principle, Cauchy's estimate for the Taylor polynomial at $p$, and (G2). $\square$

### 5.3 Survival functions are inert families

For a stopping time $T$ with $R_n(p)=\mathbf P_p(T>n)$, and $\gamma>0$, let $G$ be independent of everything with $\mathbf P(G=2^i)=(1-2^{-\gamma})2^{-\gamma i}$, $i\ge0$, and
$$\rho_n(p)=\mathbf P_p(GT>n)=(1-2^{-\gamma})\sum_{i\ge0}2^{-\gamma i}R_{n2^{-i}}(p)\qquad(R_x:=1\text{ for }x<1).$$
$GT$ is a stopping time, $R_n\le C\rho_n$, $\rho_n\ge\mathbf P(G>n)=(2n)^{-\gamma}$, $\rho_n\ge\rho_{2n}\ge2^{-\gamma}\rho_n$, $\rho_n(p)\to0$ if $R_n(p)\to0$, and $\mathbf E_p(GT)^\alpha=\mathbf EG^\alpha\,\mathbf E_pT^\alpha$ with $\mathbf EG^\alpha<\infty$ for $\alpha<\gamma$.

**Lemma 1 (all of $[0,1]$, $\gamma<1$).** Let $0<\gamma<1$ and $R_n(p)\to0$ for all $p\in[0,1]$. Then $(\rho_n)$ is an inert family with a constant $C=C(\gamma)$, and for all $A\ge1$: $\rho_n(y)\le C_A\rho_n(p)$ if $p,y\in[0,1]$, $\lvert y-p\rvert\le A\Delta_n(p)$.

*Proof.* (M1) is clear. *The comparison.* Let $\gamma'\in(\gamma,1)$, let $\rho'_n$ be defined with $\gamma'$, and $m_n(p)=\sup\{R_n(y):\lvert y-p\rvert\le A\Delta_n(p)\}$. *Claim: $m_n(p)\le C\rho'_n(p)$.* Let $c_A=\max(A^2,16)$.

*Step 1: $nv<c_A$.* Let $p\le\frac12$. Then $p\le2c_A/n$, and $\lvert y-p\rvert\le A\Delta_n(p)$ gives $y\le C/n$. Splitting according to the first head, before which the input is the word of zeros, $R_n(y)\le R_n(0)+y\sum_{0\le i<n}R_i(0)\le C\sum_{i\ge0}2^{-i}R_{n2^{-i}}(0)$. For $m\le n$ we have $R_m(p)\ge(1-p)^mR_m(0)\ge cR_m(0)$. As $\gamma'<1$, $R_n(y)\le C\sum_i2^{-\gamma'i}R_{n2^{-i}}(p)\le C\rho'_n(p)$.

*Step 2: $nv\ge c_A$.* Then $n\ge64$, $\Delta_n(p)=\sqrt{v/n}$ and $\lvert h\rvert:=\lvert y-p\rvert\le A\Delta_n(p)\le v$. By the Cauchy–Schwarz inequality and (F1) (base point $p$), $R_n(y)\le e^{A^2/2}(R_n(p)R_n(z))^{1/2}$ with $\lvert z-p\rvert\le3\lvert h\rvert\le A\Delta_{n/16}(p)$. So
$$m_n(p)\le C_0\bigl(R_n(p)\,m_{n/16}(p)\bigr)^{1/2}.\tag{5.1}$$
Iterate until $n_k=n16^{-k}$ satisfies $n_kv<c_A$ for the first time, and use Step 1 there:
$$m_n(p)\le C_0^2\Bigl(\prod_{i<k}R_{n16^{-i}}(p)^{2^{-i-1}}\Bigr)\bigl(C\rho'_{n16^{-k}}(p)\bigr)^{2^{-k}}\le C\rho'_n(p),$$
because $\rho'_{n16^{-i}}\le16^{\gamma'i}\rho'_n$ and the exponents have sum $1$. This proves the claim.

If $\lvert y-p\rvert\le A\Delta_n(p)$, then $\lvert y-p\rvert\le A\Delta_{n2^{-i}}(p)$, so $\rho_n(y)\le C\sum_i2^{-\gamma i}\rho'_{n2^{-i}}(p)\le C\sum_{i,l}2^{-\gamma i-\gamma'l}R_{n2^{-i-l}}(p)\le C\rho_n(p)$. This is the comparison. (M2) follows from (G1) with $s=1$.

(M3). Let $k\le n$, $\sigma\le2k^{-1/2}$, $\tilde T=GT$, $W=1+nD(p\Vert y)$, $\Lambda=d\mathbf P_p/d\mathbf P_y$ on the first $n$ tosses, $\mathcal E=\{\Lambda\le e^{\beta_0W}\}$. The events $\{\tilde T>k\}$, $\{\tilde T>n\}$ are determined by the first $n$ tosses, so
$$\rho_n(p)\ge\mathbf E_y[1_{\tilde T>k}1_{\mathcal E}\Lambda]-\mathbf E_y[1_{k<\tilde T\le n}1_{\mathcal E}\Lambda]\ge\rho_k(p)-\mathbf P_p(\tilde T>k,\mathcal E^c)-e^{\beta_0W}(\rho_k(y)-\rho_n(y)).\tag{5.2}$$
*It is enough to show $\mathbf P_p(\tilde T>k,\mathcal E^c)\le\frac12\rho_k(p)$ for a suitable $\beta_0$*: since $\lvert y-p\rvert\le8\Delta_k(p)$ by (G1), $\rho_k(p)\ge\rho_k(y)/C$, and (M3) follows. By symmetry let $y\le\frac12$.

(I) $p\le\frac y4$. From $\log x\ge1-\frac1x$, $D(p\Vert y)\ge(y-p)-p\log\frac yp\ge0.4y$, and $\Lambda\le(\frac{1-p}{1-y})^n\le e^{2yn}\le e^{5nD}$. So $\mathcal E^c=\emptyset$ for $\beta_0\ge5$.

(II) $\frac y4<p\le4y$. As $\vartheta(x)\le\frac\pi2\sqrt x$ on $[0,1]$, $\lvert h\rvert=\lvert p-y\rvert\le\sigma(\vartheta(p)+\vartheta(y))\le\frac{3\pi}2\sigma\sqrt y$, and $v_y\ge\frac y2$, we have $h^2/v_y\le45\sigma^2\le45D$. So $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-\beta_0W}\mathbf E_y[1_{\tilde T>k}\Lambda^2]\le e^{-\beta_0W+45nD}\rho_k(z)$ with $\lvert z-y\rvert\le2\lvert h\rvert+h^2/v_y\le8\lvert h\rvert\le64\Delta_k(y)$ (because $\lvert h\rvert\le3y\le6v_y$). By the comparison $\rho_k(z)\le C\rho_k(y)\le C\rho_k(p)$. Take $\beta_0$ large.

(III) $p>4y$. Then $\sigma\ge\sqrt p-\sqrt y\ge\frac12\sqrt p$, so $p\le16/k$. Also $D\ge p\log\frac py-(p-y)\ge0.45\,p\log\frac py$, and $\Lambda\le(p/y)^{S_n}$ with the number $S_n$ of heads. So $\mathcal E^c\subset\{S_n>0.45\beta_0np\}$. If $np\ge1$, then, tilting the law, $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-0.45\beta_0np}\,\mathbf E_p[1_{\tilde T>k}e^{S_n}]\le e^{-(0.45\beta_0-e+1)np}\rho_k(p_1)$, $p_1=\frac{pe}{1+p(e-1)}$, $\lvert p_1-p\rvert\le2p\le32\Delta_k(p)$; hence it is $\le\frac12\rho_k(p)$ for large $\beta_0$. If $np<1$, then $\lvert p-y\rvert\le\Delta_n(p)$ and $\rho_n(y)\le C\rho_n(p)$. In this case (M3) is seen directly: either $\rho_n(y)\ge\frac12\rho_k(y)$ and then $\rho_k(y)\le2C\rho_n(p)$, or $\rho_k(y)\le2(\rho_k(y)-\rho_n(y))$. $\square$

**Lemma 2 (the region $\mathcal R$, any $\gamma$).** Let $R_n(p)\to0$ for $0<p<1$, $\gamma>0$, and let either

- (P) $a(p)=1$, or
- (U) $a(p)=v(p)^\alpha$, where $\alpha<\gamma$ and $R_n(y)\le Kn^{-\alpha}$ for all $n\in\mathbb D$, $y\in[0,1]$.

Put $\kappa_n(p)=a(p)(nv)^{-\gamma}$ and $M_n(p)=\frac12(\rho_n(p)+\kappa_n(p))$ for $(n,p)\in\mathcal R$. Then $M$ is inert in $\mathcal R$, and for $A\ge1$: $\rho_n(y)\le C_AM_n(p)$ if $(n,p)\in\mathcal R$, $y\in[0,1]$, $\lvert y-p\rvert\le A\Delta_n(p)$. The constants depend on $\gamma,\alpha,K,A$.

*Proof. The comparison.* Let $\gamma'=2\gamma$, $\rho'$, $\kappa'$ as above with $\gamma'$, and $L_n=\rho'_n+\kappa'_n$. *Claim: $m_n(p)\le CL_n(p)$ for $(n,p)\in\mathcal R$.* If $1\le nv<c_A$, then $m_n(p)\le Ca(p)\le C\kappa'_n(p)$; this is trivial in case (P), and in case (U) $Kn^{-\alpha}\le Kv^\alpha$. If $nv\ge c_A$, iterate (5.1) until $n_kv<c_A$ for the first time; then $n_kv\ge c_A/16\ge1$, so $m_{n_k}(p)\le CL_{n_k}(p)$, and we conclude as before, since $L_{n16^{-i}}\le16^{\gamma'i}L_n$. Now
$$\rho_n(y)\le C\sum_{2^i\le nv}2^{-\gamma i}L_{n2^{-i}}(p)+C\sum_{2^i>nv}2^{-\gamma i}R_{n2^{-i}}(y).$$
In the first sum $\sum_i2^{-\gamma i}\rho'_{n2^{-i}}\le C\rho_n$ and $\sum_i2^{-\gamma i}\kappa'_{n2^{-i}}=a\,(nv)^{-\gamma'}\sum_{2^i\le nv}2^{(\gamma'-\gamma)i}\le C\kappa_n$. The second sum is at most $C(nv)^{-\gamma}=C\kappa_n$ in case (P); in case (U) use $R_{n2^{-i}}\le C(n2^{-i})^{-\alpha}$ (true also for $n2^{-i}<1$) and get at most $Cn^{-\alpha}(nv)^{-(\gamma-\alpha)}=C\kappa_n(p)$.

*Two remarks.* If $(k,p),(k,y)\in\mathcal R$ and $\sigma\le2k^{-1/2}$, then $v(p)\asymp v(y)$: let $t(p)=\min\{\vartheta(p),\frac\pi2-\vartheta(p)\}$; then $\frac2\pi t\le\sqrt v\le t$, so $t(p)\ge k^{-1/2}$ and $\lvert t(p)-t(y)\rvert\le2k^{-1/2}\le2t(p)$. And for all $k\le n$ with $(k,y)\in\mathcal R$
$$\kappa_k(y)\le C\bigl[1_{\{n=k\}}\kappa_n(y)+(\kappa_k(y)-\kappa_n(y))\bigr].\tag{5.3}$$
(M1) is clear, and (M2) follows from the comparison and from $\kappa_n(y)\le C\kappa_n(p)$.

(M3). Let $(k,p),(k,y)\in\mathcal R$, $k\le n$, $\sigma\le2k^{-1/2}\le2\sqrt{v_y}$, and use the notation of (5.2). By (G1) $\lvert h\rvert\le2\sigma\sqrt{v_y}+\sigma^2\le4\sigma\sqrt{v_y}$. So $h^2/v_y\le16\sigma^2\le16D$, and $\lvert z-y\rvert\le2\lvert h\rvert+h^2/v_y\le10\lvert h\rvert\le80\Delta_k(y)$. Hence, by the comparison,
$$\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-\beta_0W}\mathbf E_y[1_{\tilde T>k}\Lambda^2]\le e^{-\beta_0W+16nD}\rho_k(z)\le Ce^{-\beta_0}M_k(y)\qquad(\beta_0\ge16).$$
By the comparison and (5.2), $M_k(y)\le CM_k(p)=\frac C2(\rho_k(p)+\kappa_k(p))\le C\bigl[\rho_n(p)+e^{-\beta_0}CM_k(y)+e^{\beta_0W}(\rho_k(y)-\rho_n(y))+\kappa_k(y)\bigr]$. For large $\beta_0$ the second term is absorbed. For the last one use (5.3) and $\kappa_n(y)\le C\kappa_n(p)$ for $n=k$. $\square$

**Lemma 3 (necessity).** Let $f$ have an exact factory on $[0,1]$ with $N$ tosses ($N\in\mathbb D$), $T=N$, $\gamma<\frac{q+1}2$.
(i) If $\gamma<1$, then $b_n(f;p)\le C\rho_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$.
(ii) In both cases of Lemma 2, $b_n(f;p)\le CM_n(p)$ for $(n,p)\in\mathcal R$. In case (U) also $E_q(f;[0,\frac1n])\le Cn^{-\alpha}$ and $E_q(f;[1-\frac1n,1])\le Cn^{-\alpha}$.

*Proof.* $f=\sum_{m\le n}h_m+r_n$, $h_m(x)=\mathbf P_x(\text{output }1,N=m)$, $0\le r_n\le R_n$. By (F2) with $N=m$, $N'=n$, the function $h_m$ has on $[p-\Delta_n(p),p+\Delta_n(p)]$ an approximation of degree $\le q$ with error at most
$$C\Bigl(\frac mn\Bigr)^{\frac{q+1}2}\sup\{R_{m/2}(x):\lvert x-p\rvert\le12\Delta_m(p)\}.$$
(i) By Lemma 1 this is $\le C(\frac mn)^{(q+1)/2}\rho_m(p)\le C(\frac mn)^{(q+1)/2-\gamma}\rho_n(p)$; sum over $m$; and $r_n\le C\rho_n(p)$ on the interval. (ii) For $mv\ge2$ argue in the same way with Lemma 2. For $mv<2$ the supremum is at most $1$ in case (P) and at most $CKm^{-\alpha}$ in case (U); as $\alpha<\gamma<\frac{q+1}2$, these terms sum up to at most $C(nv)^{-(q+1)/2}$ and $C(nv)^{-(q+1)/2}v^\alpha$, that is, to at most $C\kappa_n(p)$. Finally let $p=0$, where $\Delta_n(0)=\frac1n$: in case (U) the sum is at most $C\sum_{m\le n}(\frac mn)^{(q+1)/2}m^{-\alpha}+Kn^{-\alpha}\le Cn^{-\alpha}$. The same holds at $p=1$. $\square$

### 5.4 Height times

Let $M$ be an inert family on $[0,1]$ with constants $\gamma,C$; in this subsection $\lim_nM_n(0)=0$ is not needed. Going from $p$ to $y$ in steps of $\vartheta$-length $n^{-1/2}$, (M2) gives
$$M_n(y)\le C^{1+\sqrt n\lvert\vartheta(y)-\vartheta(p)\rvert}M_n(p)\qquad(p,y\in[0,1]).\tag{5.4}$$
Put $C_3=C^4$. For $u\in(0,1]$ and $\lambda\in\mathbb D$ let
$$T_u=\lambda\cdot\min\{k\in\mathbb D:\ C_3M_k(X_{\lambda k})<u\}.$$
This is a stopping time with values in $\lambda\mathbb D\cup\{\infty\}$, finite a.s. under $\mathbf P_p$ if $M_k(p)\to0$, by (5.4) and (H).

**Lemma 4.** For every $\varepsilon\in(0,1)$ there is $\lambda_0\le C'\log(2/\varepsilon)$, $C'=C'(C)$, such that for $\lambda\ge\lambda_0$, all $u$, $p\in[0,1]$ and $m\in\mathbb D$ with $M_m(p)\ge u$: $\ \mathbf P_p(T_u\le\lambda m)\le\varepsilon$.

*Proof.* If $p\in\{0,1\}$, then $X_n=p$ and $C_3M_k(p)\ge u$ for $k\le m$; so let $0<p<1$. For $k\le m$ let $\mathcal P_k=\{p'\in[0,1]:C_3M_k(p')<u\}$, $\mathcal F_k=\{X_{\lambda k}\in\mathcal P_k\}$, $d_k=\inf\{kD(p'\Vert p):p'\in\mathcal P_k\}$, $\theta_k=M_k(p)/u\ge1$. $\theta_k$ is nonincreasing in $k$. By (G4), $\mathbf P_p(\mathcal F_k)\le2e^{-\lambda d_k}$.

Let $p'\in\mathcal P_k$, $s=\sqrt k\lvert\vartheta(p')-\vartheta(p)\rvert$, $\mathfrak d=kD(p'\Vert p)\ge s^2$. First, by (5.4), $C^{1+s}>C_3\theta_k$, so $s>3+\log_C\theta_k$. Second, let $j\in\mathbb D$ be maximal with $j\le4k/s^2$; it exists since $\lvert\vartheta(p')-\vartheta(p)\rvert\le\frac\pi2<2$, and $2k/s^2<j<k$ since $s\ge3$. Then $\lvert\vartheta(p')-\vartheta(p)\rvert\le2j^{-1/2}$, and (M3) gives $M_j(p)\le CM_k(p')+e^{C(1+\mathfrak d)}(M_j(p)-M_k(p))$. Here $CM_k(p')<Cu/C_3\le\frac18M_j(p)$. Hence $1-M_k(p)/M_j(p)\ge\frac12e^{-C(1+\mathfrak d)}$. With $\delta_i=\log(M_i(p)/M_{2i}(p))\ge0$ this gives $\sum_{j\le i<k}\delta_i\ge\frac12e^{-C(1+\mathfrak d)}$. Choose $p'$ with $\mathfrak d\le2d_k$; then $j>2k/s^2\ge k/d_k$. So, if $\mathcal P_k\ne\emptyset$,
$$d_k\ge(3+\log_C\theta_k)^2,\qquad\sum_{k/d_k<i<k}\delta_i\ge\tfrac12e^{-C(1+2d_k)}.\tag{5.5}$$
Let $K_l=\{k\le m:2^l\le\theta_k<2^{l+1}\}$, $l\ge0$, an interval of $\mathbb D$, $\kappa_l=\min K_l$, $\sigma_l=(3+l\log_C2)^2$; so $d_k\ge\sigma_l$ for $k\in K_l$. Let $\lambda\ge12C$.

*Case 1: $k/d_k<\kappa_l$.* Then $\mathbf P_p(\mathcal F_k)\le2e^{-\lambda\sigma_l/2}e^{-\lambda k/(2\kappa_l)}$; the sum over these $k\in K_l$ is at most $2e^{-\lambda\sigma_l/2}$.

*Case 2: $k/d_k\ge\kappa_l$.* Then all $i$ in (5.5) satisfy $i,2i\in K_l$, and, as $C(1+2d_k)\le3Cd_k\le\frac14\lambda d_k$,
$$\mathbf P_p(\mathcal F_k)\le2e^{-\lambda d_k}\cdot2e^{\lambda d_k/4}\sum_i\delta_i\le4e^{-\lambda\sigma_l/2}\sum_{i<k;\ i,2i\in K_l}\delta_i\,e^{-\lambda k/(4i)},$$
because $d_k>k/i$. Sum over $k$: $\sum_{r\ge1}e^{-\lambda2^r/4}\le1$, and $\sum_{i,2i\in K_l}\delta_i\le\log2$. So these $k$ contribute at most $4e^{-\lambda\sigma_l/2}$.

Hence $\mathbf P_p(T_u\le\lambda m)\le\sum_{k\le m}\mathbf P_p(\mathcal F_k)\le6\sum_{l\ge0}e^{-\lambda(3+l\log_C2)^2/2}\le\varepsilon$ for $\lambda\ge\lambda_0$. $\square$

*Remark.* If $U$ is uniform on $(0,1)$ and independent, then $\mathbf P_p(T_U>\lambda m)\ge(1-\varepsilon)M_m(p)$ by Lemma 4, and Lemma 5(a) gives an upper bound of the same order. So inert families are, up to constants and a shift in time, exactly the survival functions of stopping times.

**Lemma 5.** Let $\lambda,k\in\mathbb D$, $p\in[0,1]$, and let $\sup_y$ be the supremum over $\{y\in[0,1]:\lvert\vartheta(y)-\vartheta(p)\rvert\le k^{-1/2}\}$.

(a) If $B\ge2$ and $u_j=u_0B^{-j}$, then $\sum_{j\ge0}B^{-j}\sup_y\mathbf P_y(T_{u_j}>\lambda k)\le\frac{C_5}{u_0}M_k(p)$.

(b) If $B\ge B_0(C)$, $C_3M_k(p)\le B^{1/2}u$, $d\ge1$ is an integer and $B^du\le1$, then $\sup_y\mathbf P_y(T_{B^du}>\lambda k)\le B^{-11d}$.

*Proof.* On $\{T_w>\lambda k\}$ we have $w\le C_3M_k(X_{\lambda k})\le C_3C^{2+\xi}M_k(p)$, where $\xi=\sqrt k\lvert\vartheta(X_{\lambda k})-\vartheta(y)\rvert$ and $\mathbf P_y(\xi\ge t)\le2e^{-\lambda t^2}\le2e^{-t^2}$. (a) With $H=C_3C^2M_k(p)$ the supremum is at most $\min\{1,2\exp(-(\log_C(u_j/H))_+^2)\}$. Multiply by $u_j$ and sum over the geometric sequence $u_j$: the result is at most $C_5M_k(p)$; divide by $u_0$. (b) $C^{2+\xi}\ge B^{d-1/2}$, so $\xi\ge\frac d4\log_CB$ if $\log_CB\ge8$, and $2\exp(-\frac{d^2}{16}(\log_CB)^2)\le B^{-11d}$ for large $B$. $\square$

### 5.5 Bernstein operators

$\mathcal B_Nh(x)=\mathbf E_xh(X_N)$ for bounded Borel $h$ on $[0,1]$; $V_N=\sum_{l<\nu}(I-\mathcal B_N)^l$. Then $\mathcal B_NV_N=I-(I-\mathcal B_N)^\nu$ and $\lvert V_Nh\rvert\le2^\nu\sup\lvert h\rvert$.

**Lemma 6.** Let $p\in[0,1]$, $m'\in\mathbb N$, $m'\ge2$, $r=\Delta_{m'}(p)$, $\mathcal I=[0,1]\cap[p-r,p+r]$, $\lvert h\rvert\le1$ on $[0,1]$, $Q$ a polynomial of degree $\le q'$, $\lvert h-Q\rvert\le e\le1$ on $\mathcal I$, $N\ge\tau m'$, $\tau\ge1$. Then $\lvert(I-\mathcal B_N)^\nu h(p)\rvert\le C(e+\tau^{-\nu})$, $C=C(q',\nu)$.

*Proof.* $r\le\frac12$, so $\mathcal I$ has length at least $r$. On polynomials of degree $\le q'$ let $\|Q\|=\sup_{\mathcal I}\lvert Q\rvert$. For $x\in\mathcal I$, $\mathcal B_NQ(x)-Q(x)=\sum_{l=2}^{q'}\frac{Q^{(l)}(x)}{l!}\mathbf E_x(X_N-x)^l$; the term $l=1$ vanishes. Here $\lvert Q^{(l)}(x)\rvert\le Cr^{-l}\|Q\|$ (Markov) and $\mathbf E_x\lvert X_N-x\rvert^l\le C\Delta_N(x)^l$ (Rosenthal). From $x(1-x)\le p(1-p)+r$, $\frac1{m'}\le r$ and $N\ge\tau m'$ we get $\Delta_N(x)\le2\tau^{-1/2}r$. So $\|(I-\mathcal B_N)Q\|\le C\tau^{-1}\|Q\|$; $\mathcal B_N$ maps polynomials of degree $\le q'$ to such polynomials; hence $\|(I-\mathcal B_N)^\nu Q\|\le C\tau^{-\nu}$.

The function $g=h-Q$ is at most $e$ on $\mathcal I$ and at most $C(\lvert x-p\rvert/r)^{q'}$ on $[0,1]\setminus\mathcal I$. $\mathcal B_N^lg(p)=\mathbf Eg(Y_l)$ with $Y_0=p$ and $Y_{i+1}$ the mean of $N$ tosses of bias $Y_i$. By (H), $\mathbf P(\lvert\vartheta(Y_l)-\vartheta(p)\rvert\ge s)\le2le^{-Ns^2/l^2}$. By (G1), $\lvert x-p\rvert>tr$ with $t\ge1$ implies $\lvert\vartheta(x)-\vartheta(p)\rvert\ge c\sqrt{t/m'}$. So $\mathbf P(\lvert Y_l-p\rvert>tr)\le Ce^{-c\tau t}$ and $\lvert\mathcal B_N^lg(p)\rvert\le e+Ce^{-c\tau}$. $\square$

### 5.6 The construction

**Theorem 1.** Let $M$ be an inert family on $[0,1]$ with the constant $\gamma$ in (M1), and $\eta=2^{-\lceil4\gamma\rceil-3}$.

(i) Let $f:[0,1]\to(0,1)$ be continuous and $b_n(f;p)\le C_0M_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$. Then $f$ has an exact factory on $[0,1]$, and there is $C_*$ with $\mathbf P_p(N>C_*n)\le C_*M_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$.

(ii) Let $g$ be a Borel function on $[0,1]$ with $\lvert g\rvert\le\eta$ and $b_n(g;p)\le C_0M_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$. Then $\frac12+g$ has an exact factory with the same bound for $N$. Here the condition $\lim_nM_n(0)=0$ may be dropped if $g(0)=0$; then the statement is claimed for $p\in(0,1]$ only.

*Idea.* Expand $f-\frac12$ not in frequencies but in heights $A_i=AB^{-i}$. At height $i$ the algorithm runs until the local error of $f$ near $X_n$ is below $A_i$; then it takes a fresh sample that is $K$ times larger and uses an almost unbiased estimate of the part $g_i$ of $f$ that is still missing. What is left is at most $A_{i+1}$. The height $i$ is used with probability $\asymp B^{-i}$, so the output is a legitimate coin.

*Proof.* Let $\nu=\lceil4\gamma\rceil$, $q'=\max\{q,\lceil16\gamma\rceil\}$; $b'_n$ denotes the local approximation numbers for the degree $q'$; $b'_n\le b_n$. *Structural constants* depend only on $\gamma$, $q'$ and the constant of $M$; in this proof $C,C_{10}$ are structural. The parameters are chosen in this order: $B$ (large, structural); $\varepsilon=1/(4C_{10}B)$; $\lambda\in\mathbb D$ with $\lambda_0(\varepsilon)\le\lambda\le C\log B$ (Lemma 4); $K\in\mathbb D$ minimal such that $\tau:=K\lambda\ge\max\{c_*,(4C_{10}B)^{1/\nu}\}$, where $c_*$ is an absolute constant that is fixed in Step 4; finally $\kappa\in(0,1]$ small, depending also on $f$ (or $g$). For large $B$ we have $\lambda\le B^{1/\nu}$, hence $\tau\le CB^{1/\nu}$.

*Step 1.* In (i) let $\varphi=f-\frac12$, $\theta=2\sup\lvert\varphi\rvert<1$, $A=\frac{1-\theta}{8\cdot2^\nu}$, and choose $n_*$ such that $g_0:=\varphi-\mathcal B_{n_*}\varphi$ satisfies $\lvert g_0\rvert\le A$. $\mathcal B_{n_*}\varphi$ is a polynomial, so its local approximation numbers of degree $q'$ are $O(\Delta_n(p)^{q'+1})=O(n^{-\gamma})$, and $n^{-\gamma}\le CM_n(p)$ by (M1). In (ii) let $g_0=g$, $A=\eta$. In both cases $\lvert g_0\rvert\le A$ and $b'_n(g_0;p)\le C_fM_n(p)$ for all $n,p$, with $C_f$ depending on $f$ (or $g$).

*Step 2 (stage $i$).* Let $A_i=AB^{-i}$, $u_i=\kappa A_i$, $T^{(i)}=T_{u_i}$. Given a Borel function $g_i$ with $\lvert g_i\rvert\le A_i$ on $[0,1]$, *procedure $i$* is: run until time $n=T^{(i)}$; toss $Kn$ further coins, with mean $X'$; put $\Psi_i=(V_{Kn}g_i)(X')$, and $\Psi_i=0$ if $T^{(i)}=\infty$. Then $\lvert\Psi_i\rvert\le2^\nu A_i$. The fresh tosses are independent of the past, so $\mathbf E_p[\Psi_i\mid T^{(i)}=n]=\mathcal B_{Kn}V_{Kn}g_i(p)$. Let $g_{i+1}(p)=g_i(p)-\mathbf E_p\Psi_i$. If $M_n(p)\to0$, then
$$g_{i+1}(p)=\sum_{n\in\lambda\mathbb D}\mathbf P_p(T^{(i)}=n)\,(I-\mathcal B_{Kn})^\nu g_i(p).\tag{5.6}$$
If $M_n(0)\not\to0$ and $g(0)=0$, then $g_i(0)=0$ for all $i$, because $V_Nh(0)=h(0)$ for every $h$.

*Step 3 (induction).* **Claim: $\lvert g_i\rvert\le A_i$ on $[0,1]$ for all $i\ge0$.** Suppose this for $0,\dots,i$. Fix $p$ with $M_n(p)\to0$. Let $m\in\mathbb D$ be maximal with $M_m(p)\ge u_i$; it exists for small $\kappa$, since $M_1\ge1/C$. So
$$M_m(p)\ge u_i>M_{2m}(p).\tag{5.7}$$
Let $r=\Delta_{2m}(p)$ and $e_i=b'_{2m}(g_i;p)/A_i\le1$. In (5.6) the terms with $n\le\lambda m$ contribute at most $2^\nu A_i\,\mathbf P_p(T^{(i)}\le\lambda m)\le2^\nu A_i\varepsilon$, by (5.7) and Lemma 4. For $n\ge2\lambda m$ we have $Kn\ge\tau\cdot2m$, and Lemma 6 with $m'=2m$ gives $\lvert(I-\mathcal B_{Kn})^\nu g_i(p)\rvert\le CA_i(e_i+\tau^{-\nu})$. So with a structural constant $C_{10}$
$$\lvert g_{i+1}(p)\rvert\le C_{10}A_i\bigl(\varepsilon+e_i+\tau^{-\nu}\bigr)\le A_i\Bigl(\frac1{4B}+C_{10}e_i+\frac1{4B}\Bigr).$$
It remains to show $e_i\le1/(4C_{10}B)$.

*Step 4 (the remaining function is smooth at the scale $\Delta_{2m}(p)$).* Let $k_*\in\mathbb D$ be the largest $k\le m$ with $C_3M_k(p)\ge B^{1/2}u_i$; for small $\kappa$ it exists ($M_1\ge1/C$). By (M1) and (5.7), $B^{1/2}u_i/C_3\le M_{k_*}(p)\le(2m/k_*)^\gamma M_{2m}(p)<(2m/k_*)^\gamma u_i$, so
$$\frac{k_*}m<2\bigl(C_3B^{-1/2}\bigr)^{1/\gamma}.\tag{5.8}$$
Since $\tau\le CB^{1/\nu}\le CB^{1/(4\gamma)}$, for large $B$ we have $4\tau k_*\le m$. Let $k'$ be the smallest $k\in\mathbb D$ with $\tau k>m$. Then $k'>4k_*$, in particular $k'\ge2$, and $k'\le2m/\tau$ by minimality.

$g_i=g_0-\sum_{j<i}\mathbf E_\cdot\Psi_j$. The first term contributes to $e_i$ at most $C_fM_{2m}(p)/A_i\le C_f\kappa$. Let $j<i$. $\mathbf E_x\Psi_j=\sum_{n\in\lambda\mathbb D}\mathbf E_x[1_{T^{(j)}=n}\Psi_j]$; the $n$-th term depends on at most $2Kn$ tosses, and $\lvert\Psi_j\rvert\le CA_j$. If $Kn\le m$, apply (F2) (degree $q'$) with $N=2Kn$, $N'=2m$. The terms with $Kn>m$ are approximated by $0$. Write $n=\lambda k$, $k\in\mathbb D$, so that $Kn=\tau k$. We get
$$e_iA_i\le C_f\kappa A_i+C\sum_{k:\,\tau k\le m}\Bigl(\frac{\tau k}m\Bigr)^{\frac{q'+1}2}\Pi_k+C\,\Pi_{k'},\qquad\Pi_k=\sum_{j<i}A_j\sup_y\mathbf P_y(T^{(j)}\ge\lambda k),\tag{5.9}$$
where the supremum is over $\lvert y-p\rvert\le12\Delta_{2\tau k}(p)$ if $\tau k\le m$, and over $\lvert y-p\rvert\le\Delta_{2m}(p)\le\Delta_{\tau k'}(p)$ if $k=k'$. By (G1), if the absolute constant $c_*\le\tau$ is large enough, in all cases $\lvert\vartheta(y)-\vartheta(p)\rvert\le(k/2)^{-1/2}$, so that Lemma 5 can be used with $k/2$ in place of $k$ when $k\ge2$.

*The terms $k\le2k_*$.* For $k\ge2$, $T^{(j)}\ge\lambda k$ implies $T^{(j)}>\lambda k/2$. By Lemma 5(a) (with $k/2$ and $u_0=\kappa A$), (M1) and (5.7), $\Pi_k\le\frac C\kappa M_{k/2}(p)\le\frac C\kappa\bigl(\frac{4m}k\bigr)^\gamma u_i=C\bigl(\frac{4m}k\bigr)^\gamma A_i$. For $k=1$ the same bound holds, because $\Pi_1\le2A\le\frac C\kappa M_1(p)$. As $\frac{q'+1}2>\gamma$, by (5.8) these terms of (5.9) sum up to at most
$$CA_i\,\tau^{\frac{q'+1}2}\Bigl(\frac{k_*}m\Bigr)^{\frac{q'+1}2-\gamma}\le CA_i\,B^{\frac{q'+1}{2\nu}-\frac1{2\gamma}\left(\frac{q'+1}2-\gamma\right)}\le CA_i\,B^{-\frac{q'+1}{8\gamma}+\frac12}\le CA_iB^{-3/2},$$
since $\nu\ge4\gamma$ and $q'+1\ge16\gamma$.

*The terms $k\ge4k_*$ (also $k=k'$).* Here $k_*<k/2\le m$, so, by the choice of $k_*$, $C_3M_{k/2}(p)<B^{1/2}u_i$. For $j<i$ we have $u_j=B^du_i$ with $d=i-j\ge1$, and Lemma 5(b) (with $k/2$) gives $\Pi_k\le\sum_{d\ge1}A_iB^d\,B^{-11d}\le2A_iB^{-10}$. Since $\sum_{\tau k\le m}(\tau k/m)^{(q'+1)/2}\le C$, these terms contribute at most $CA_iB^{-10}$ to (5.9).

Altogether $e_i\le C_f\kappa+C(B^{-3/2}+B^{-10})$. Fix $B$ so large that the second summand is $\le1/(8C_{10}B)$ and that the finitely many conditions "for large $B$" above hold; then $\kappa$ so small that the first one is $\le1/(8C_{10}B)$ and that the conditions "for small $\kappa$" hold. This proves the claim.

*Step 5 (the factory).* By the claim $g_0=\sum_{i\ge0}\mathbf E_\cdot\Psi_i$ uniformly. In (i) let $w_*=\frac{1+\theta}2$, $w_i=\frac{1-\theta}2(1-\frac1B)B^{-i}$; in (ii) let $w_i=(1-\frac1B)B^{-i}$, $w_*=0$. These numbers sum to $1$. With probability $w_*$ toss $n_*$ coins and output $1$ with conditional probability $\frac12+\varphi(X_{n_*})/w_*$; with probability $w_i$ run procedure $i$ and output $1$ with conditional probability $\frac12+\Psi_i/w_i$. These are numbers in $[0,1]$: $\lvert\varphi\rvert/w_*\le\frac\theta{1+\theta}<\frac12$, and $\lvert\Psi_i\rvert/w_i\le\frac12$ since $2^\nu A\le\frac{1-\theta}8$ in (i) and $2^\nu A\le\frac18$ in (ii). The probability of the output $1$ is $\frac12+\mathcal B_{n_*}\varphi(p)+\sum_i\mathbf E_p\Psi_i=f(p)$ in (i), and $\frac12+g(p)$ in (ii).

*Step 6 (the cost).* Procedure $i$ uses $(K+1)T^{(i)}$ tosses. By Lemma 5(a), for $k\in\mathbb D$,
$$\mathbf P_p\bigl(N>(K+1)\lambda k\bigr)\le1_{\{n_*>k\}}+\sum_iB^{-i}\,\mathbf P_p(T_{u_i}>\lambda k)\le1_{\{n_*>k\}}+\frac{C}{\kappa A}M_k(p)\le C_*M_k(p).\qquad\square$$

### 5.7 Proof of Theorem A and of the corollaries

*Theorem A.* (2)$\Rightarrow$(1): Theorem 1(i) gives $\mathbf E_pN^\alpha\le C(1+\sum_nn^\alpha M_n(p))$. The remark on paired tosses (Section 2) transfers this to the model of the source. Now let $\alpha<1$ and $\gamma\in(\alpha,\min\{1,\frac{q+1}2\})$. (1)$\Rightarrow$(3): $T=GN$, by Lemma 3(i). (3)$\Rightarrow$(2): let $\rho_n(p)=\mathbf P_p(GT>n)$; it is an inert family by Lemma 1, $b_n(f;p)\le C\mathbf P_p(T>n)\le C\rho_n(p)$, and $\sum_nn^\alpha\rho_n(p)\le C(1+\mathbf E_pT^\alpha)$. $\square$

*Corollary 1.* Let $\alpha<1$. By (1)$\Rightarrow$(3) for $f_2$ there is $T$ with $b_n(f_1;p)\le Cb_n(f_2;p)\le C'\mathbf P_p(T>n)$. Use (3)$\Rightarrow$(1) for $f_1$. Let $\alpha\ge1$. The family $M$ in (i) of Theorem B for $f_2$ serves for $f_1$, and for (U) with $\alpha>1$ condition (e$_\alpha$) for $f_1$ follows from the one for $f_2$, since $b_n(f;0)=E_q(f;[0,\frac1n])$, $b_n(f;1)=E_q(f;[1-\frac1n,1])$. $\square$

*Corollary 2.* Write $\varpi(x)=\sqrt{\log(4+\log_2x)}\ge1$. Let $U$ be uniform on $(0,1)$, independent of the tosses, $\lambda\in\mathbb D$ large, and $T=\lambda\min\{k\in\mathbb D:U>W_k(X_{\lambda k})\}$. If $b_m(f;y)=b$, then $W_k(p')\ge b$ for $k\le m$ and $\lvert\vartheta(p')-\vartheta(y)\rvert\le\varpi(m/k)k^{-1/2}$. By (H) $\mathbf P_y(T>m)\ge\mathbf P_y(T>\lambda m)\ge b\bigl(1-\sum_{i\ge0}2(4+i)^{-\lambda}\bigr)\ge\frac b2$. So $b_n(f;p)\le2\,\mathbf P_p(T>n)$. For the cost let $s=\sqrt k\lvert\vartheta(p')-\vartheta(p)\rvert$; if $j\in\mathbb D$ and $j\le k/(1+s)^2$, then $W_k(p')\le W_j(p)$, because $(\varpi(m/k)+s)k^{-1/2}\le\varpi(m/k)j^{-1/2}\le\varpi(m/j)j^{-1/2}$. With $W_x=1$ for $x<1$ and (H),
$$\sum_kk^\alpha\mathbf P_p(T>\lambda k)\le\sum_kk^\alpha\sum_{i\ge0}2e^{-\lambda(2^i-1)^2}W_{k4^{-i-1}}(p)\le C\Bigl(1+\sum_jj^\alpha W_j(p)\Bigr).$$
So (3) of Theorem A holds. $\square$

### 5.8 Proof of Theorem B

**Necessity.** Let $N\in\mathbb D$ (rounded up). An input of bias $x$ is the word of zeros up to the first head, so $\lvert f(x)-f(0)\rvert\le\sum_{i\ge0}x\,\mathbf P_0(N>i)=x\,\mathbf E_0N$, and $\mathbf E_0N\le\mathbf E_0N^\alpha<\infty$. The same holds at $1$. This is (e). Let $\alpha<\gamma<\frac{q+1}2$ and take $T=N$ in Lemma 2, with $a=1$ for (P) and $a=v^\alpha$ for (U), where $R_n\le Kn^{-\alpha}$ by Markov's inequality. Lemma 3(ii) gives (i), and also (e$_\alpha$) for (U). Finally
$$\sum_{n:nv\ge1}n^\alpha M_n(p)\le C\bigl(1+\mathbf E_pN^\alpha\bigr)+a(p)\sum_{n:nv\ge1}n^\alpha(nv)^{-\gamma}\le C\bigl(1+\mathbf E_pN^\alpha+a(p)v^{-\alpha}\bigr),$$
which is finite for every $p\in(0,1)$ in (P) and bounded in (U). $\square$

**Sufficiency.** Let $a=1$, $\mu=0$ for (P), and $a=v^\alpha$, $\mu=\alpha-1$ for (U).

*Step 1 (normalization).* We may increase $q$: the numbers $b_n$, $E_q$ decrease. Fix $\gamma_1>\alpha$ and $\kappa_n(p)=a(p)(nv)^{-\gamma_1}$. We may replace $M$ by $\frac12(M+\kappa)$: this family is inert in $\mathcal R$ (for (M3) use (5.3)), and the sums remain finite (bounded). So let $M\ge\frac12\kappa$. We enlarge $\gamma$ in (M1) so that $\gamma\ge\gamma_1$, and take $q$ with $\frac{q+1}2>\gamma$, $q\ge2\alpha+2$. For (U) let $K\ge1$ be such that $n^\alpha M_n(p)\le K$ on $\mathcal R$; for (P) let $K=1$. From now on $C$ may depend on $f$.

*Step 2.* **Lemma 7 (products).** Let $x\in(0,1)$, $n_1\in\mathbb D$, $n_1v(x)\ge1$, $r_0\ge\Delta_{n_1}(x)$, $I_m=[x-\Delta_m(x),x+\Delta_m(x)]$. On $I_{n_1}$ let $\lvert\zeta^{(l)}\rvert\le Zr_0^{-l}$ for $0\le l\le q+1$, and $\lvert\varphi\rvert\le s$. Let $E_q(\varphi;I_m)\le CM_m(x)$ for $m\in\mathbb D$, $m\ge n_1$. Then for $n\ge n_1$
$$E_q(\zeta\varphi;I_n)\le C'Z\Bigl[M_n(x)+\bigl(s+M_{n_1}(x)\bigr)\Bigl(\frac{n_1}n\Bigr)^{\frac{q+1}2}\Bigr].$$

*Proof.* For $m\ge n_1$, $\Delta_m(x)=\sqrt{v/m}\le v$, so $I_m\subset[0,1]$. Let $P_m$ be best approximations of $\varphi$ on $I_m$. $\lvert P_{n_1}\rvert\le C(s+M_{n_1})$ on $I_{n_1}$ and $\lvert P_{2m}-P_m\rvert\le CM_m$ on $I_{2m}$; so by Markov's inequality $\lvert P_n^{(j)}(x)\rvert\le C(s+M_{n_1})\Delta_{n_1}^{-j}+C\sum_{n_1\le m<n}M_m\Delta_m^{-j}$. Let $\zeta_0$ be the Taylor polynomial of $\zeta$ at $x$ of degree $q$, and $Q$ the part of $\zeta_0P_n$ of degree $\le q$ in the powers of $t-x$. On $I_n$, $\lvert\zeta(\varphi-P_n)\rvert\le CZM_n$; $\lvert(\zeta-\zeta_0)P_n\rvert\le CZ(\Delta_n/r_0)^{q+1}(s+M_{n_1})$; and, since $r_0\ge\Delta_{n_1}\ge\Delta_m$,
$$\lvert\zeta_0P_n-Q\rvert\le C\sum_{l+j>q}Zr_0^{-l}\Delta_n^{l+j}\lvert P_n^{(j)}(x)\rvert\le CZ\Bigl[(s+M_{n_1})\Bigl(\frac{\Delta_n}{\Delta_{n_1}}\Bigr)^{q+1}+\sum_{n_1\le m<n}M_m\Bigl(\frac{\Delta_n}{\Delta_m}\Bigr)^{q+1}\Bigr].$$
Here $\Delta_n/\Delta_m=(m/n)^{1/2}$ and $M_m\le(n/m)^\gamma M_n$ with $\gamma<\frac{q+1}2$. $\square$

*Step 3.* **Lemma 8 (the family of the quotient).** Let $F(t)=\frac t{1+t}$, $\beta(t)=\frac12(1+\frac1t)$, $c_K=\frac1{8K}$. For $0<x\le\frac12$ put
$$M^\sharp_n(x)=c_K\,\beta(nv)\,F\Bigl(\frac{M_n(x)}x\Bigr)\ \text{ if }nv\ge1,\qquad M_n^\sharp(x)=\frac{n^{-\mu}}{1+nv}\ \text{ if }nv<1,$$
$M_n^\sharp(0)=n^{-\mu}$, and $M_n^\sharp(x)=M_n^\sharp(\frac12)$ for $x>\frac12$. Then $M^\sharp$ is an inert family on $[0,1]$, except that $M_n^\sharp(0)=1$ for all $n$ if $\mu=0$. Moreover, for $0\le x\le\frac12$,
$$M_n^\sharp(x)\ge\tfrac12n^{-\mu}\text{ if }nv<1,\qquad M_n^\sharp(x)\le\tfrac18n^{-\mu}\text{ if }nv\ge1,\qquad M_n^\sharp(x)\ge c(H)\,n^{-\mu}\text{ if }nv\le H.\tag{5.10}$$

*Proof.* (5.10): Let $nv\ge1$, so $nx\ge1$. For (U) $M_n(x)/x\le Kn^{-\alpha}/x\le Kn^{-\mu}$; for (P) use $F\le1$. This is the second inequality. If $1\le nv\le H$, then $M_n(x)/x\ge c(H)a(x)/x$, which is $\ge c$ for (P), and $\ge cx^{\alpha-1}\ge cn^{-\mu}$ for (U); and $F(t)\ge\frac12\min\{1,t\}$.

(M1) follows from (5.10), $\beta(2t)\ge\frac12\beta(t)$ and $F(2^{-\gamma}t)\ge2^{-\gamma}F(t)$ (with a larger $\gamma$). For (M2), (M3) we may assume $p,y\in[0,\frac12]$, because the projection $x\mapsto\min\{x,\frac12\}$ does not increase $\sigma$ and $D(p\Vert y)$. There $\frac x2\le v(x)\le x$ and $\lvert\sqrt p-\sqrt y\rvert\le\sigma$.

(M2) If $(n,p),(n,y)\in\mathcal R$, then $p\asymp y$ (Lemma 2), $M_n(y)/y\le CM_n(p)/p$, and $F(Ct)\le CF(t)$. Otherwise $\min\{p,y\}<2/n$, hence $\max\{p,y\}\le6/n$, and both values are $\asymp n^{-\mu}$ by (5.10).

(M3) Let $k\le n$, $\sigma\le2k^{-1/2}$, $y>0$. *Case A: $(k,p),(k,y)\in\mathcal R$.* Then $p\asymp y$. Write $t_n=M_n(y)/y$, $t'_n=M_n(p)/p$. We show
$$F(t_k)\le CF(t'_n)+e^{C(1+nD)}\bigl(F(t_k)-F(t_n)\bigr);\tag{5.11}$$
this implies (M3) for $M^\sharp$, since $\frac12\le\beta\le1$ and $\beta(kv)F(t_k)-\beta(nv)F(t_n)\ge\frac12(F(t_k)-F(t_n))$. Let $j\in\mathbb D$ be maximal with $k\le j\le n$, $\sigma\le2j^{-1/2}$. The points between $p$ and $y$ are in $\mathcal R$ at time $j$ ($v$ is concave), so $M_j(y)\le CM_j(p)$ by (M2). By (M3) for $j,n$, either $M_j(y)\le CM_n(p)$, and then $F(t_j)\le CF(t'_n)$; or $j<n$ and $M_j(y)-M_n(y)\ge ce^{-C(1+nD)}M_j(y)$. In the second case $\sigma^2>2/j$, so $nD\ge2n/j$, and
$$F(t_j)-F(t_n)=\frac{t_j-t_n}{(1+t_j)(1+t_n)}\ge ce^{-C(1+nD)}\frac{F(t_j)}{1+t_j}.$$
If $1+t_j\le e^{2(1+nD)}$, this is at least $e^{-C(1+nD)}F(t_j)$. If $1+t_j>e^{2(1+nD)}\ge e^{2+4n/j}$, then $t'_n\ge c(j/n)^\gamma t'_j\ge c(j/n)^\gamma t_j\ge c$ by (M1), so $F(t_j)\le1\le CF(t'_n)$. So in all cases $F(t_j)\le CF(t'_n)+e^{C(1+nD)}(F(t_j)-F(t_n))$. Add $F(t_k)-F(t_j)$ to get (5.11).

*Case B: $(k,p)\notin\mathcal R$ or $(k,y)\notin\mathcal R$.* Then $\min\{p,y\}<2/k$, so $\max\{p,y\}\le12/k$, and $M_k^\sharp(y)$, $M_k^\sharp(p)$ are $\asymp k^{-\mu}$. Let $H_1$ be a large constant. If $n\le H_1k$, then $M_k^\sharp(y)\le CM_k^\sharp(p)\le CM_n^\sharp(p)$ by (M1). Let $n>H_1k$. We show that the loss $M_k^\sharp(y)-M_n^\sharp(y)$ is large enough.

- $(k,y)\in\mathcal R$: here $1\le kv(y)\le12$ and $\beta(kv)-\beta(nv)\ge\frac1{4kv}\ge\frac1{48}$, so the loss is at least $\frac1{48}c_KF(t_k)\ge\frac1{48}M_k^\sharp(y)$.
- $(k,y)\notin\mathcal R$, $(n,y)\in\mathcal R$: by (5.10) $M_n^\sharp(y)\le\frac18k^{-\mu}\le\frac14M_k^\sharp(y)$.
- $(n,y)\notin\mathcal R$, $\mu>0$: $M_n^\sharp(y)\le n^{-\mu}\le H_1^{-\mu}k^{-\mu}\le\frac14k^{-\mu}\le\frac12M_k^\sharp(y)$.
- $(n,y)\notin\mathcal R$, $\mu=0$: the loss is $\frac1{1+kv}-\frac1{1+nv}\ge\frac{(n-k)v}4\ge\frac{nv}8\ge\frac{ny}{16}$. If $np\le16$, then $M_n^\sharp(p)\ge c$ by (5.10). If $np>16$, then $p>8y$ (as $ny<2$), so $D(p\Vert y)\ge0.45\,p\log\frac py$ (see (III) in Lemma 1) and $e^{C(1+nD)}\frac{ny}{16}\ge\frac py\cdot\frac{ny}{16}=\frac{np}{16}\ge1\ge M_k^\sharp(y)$. $\square$

*Step 4 (the quotient at the end point $0$).* First, (e$_\alpha$) implies (e) for $\alpha>1$, with more information. Let $P_n(t)=\sum_{s\le q}c_{s,n}t^s$, $\lvert f-P_n\rvert\le Cn^{-\alpha}$ on $[0,\frac1n]$. Then $\lvert P_n-P_{2n}\rvert\le Cn^{-\alpha}$ on $[0,\frac1{2n}]$, so $\lvert c_{s,n}-c_{s,2n}\rvert\le Cn^{s-\alpha}$. Hence for $s<\alpha$ the limits $c_s=\lim_nc_{s,n}$ exist, $\lvert c_{s,n}-c_s\rvert\le Cn^{s-\alpha}$, $c_0=f(0)$; for $s>\alpha$ $\lvert c_{s,n}\rvert\le Cn^{s-\alpha}$; and if $\alpha\in\mathbb N$, $\lvert c_{\alpha,n'}-c_{\alpha,n}\rvert\le C(1+\log\frac{n'}n)$ for $n\le n'$. Let $S_n(t)=\sum_{1\le s<\alpha}c_st^s+c_{\alpha,n}t^\alpha$, the last term only if $\alpha\in\mathbb N$. Then
$$\lvert f(t)-f(0)-S_n(t)\rvert\le Ct^\alpha\Bigl(1+\log\frac1{nt}\Bigr)\qquad(0<t\le\tfrac1n).\tag{5.12}$$
*(Take $n'\in\mathbb D$ with $\frac1{2n'}<t\le\frac1{n'}$; compare $f$ with $P_{n'}$, $P_{n'}$ with $f(0)+S_{n'}$, and $S_{n'}$ with $S_n$.)* In particular (e) holds at $0$, and in the same way at $1$.

Let $L\ge8$ be an integer, $\delta=\frac1L$, $\chi\in C^\infty[0,1]$, $0\le\chi\le1$, $\chi=1$ on $[0,\delta]$, $\chi=0$ on $[2\delta,1]$, and $G_L(x)=1-(1-x)^L$, the probability of at least one head in $L$ tosses. $\omega(x)=\chi(x)\frac x{G_L(x)}=\chi(x)\bigl(\sum_{i<L}(1-x)^i\bigr)^{-1}$ belongs to $C^\infty[0,1]$. Let
$$\psi(x)=\frac{\chi(x)(f(x)-f(0))}{G_L(x)}=\omega(x)\,\frac{f(x)-f(0)}x\qquad(0<x\le1),$$
$\psi(0)=0$ if $\mu=0$, and $\psi(0)=\omega(0)c_1=\lim_{x\to0}\psi(x)$ (with the coefficient $c_1$ of $S_n$) if $\mu>0$. Since $G_L(x)\ge1-e^{-Lx}\ge cLx$ for $Lx\le2$, (e) gives $\lvert\psi\rvert\le C_f/L$ with $C_f$ independent of $L$. Let $\theta=2\sup\lvert f-\frac12\rvert<1$, $w_b=\frac{1-\theta}4$, and let $\eta$ be the constant of Theorem 1 for the family $M^\sharp$; it does not depend on $L$. Fix $L$ such that $\lvert\psi\rvert\le w_b\eta$. From now on $C$ may depend on $L$.

**Claim: $b_n(\psi;x)\le CM_n^\sharp(x)$ for all $n\in\mathbb D$, $x\in[0,1]$.** For $x>\frac12$: $\psi=0$ on $[\frac14,1]$, so $b_n(\psi;x)=0$ for $n\ge4$; and for $n<4$ the claim is trivial. Let $x\le\frac12$, and let $H$ be a large constant. If $nv(x)>H$, let $n_1\in\mathbb D$ be minimal with $n_1v(x)\ge H$; then $\Delta_{n_1}(x)\le x/\sqrt H\le\frac x2$, and the function $\zeta(t)=\omega(t)/t$ satisfies on $[\frac x2,\frac{3x}2]\cap[0,1]$ the assumption of Lemma 7 with $r_0=x$, $Z=C/x$.

*The case $\mu=0$.* $\psi$ is bounded, so the claim is trivial for $nv\le H$ by (5.10). For $nv>H$ use Lemma 7 with $\varphi=f-f(0)$, $s=Cx$. Here $s+M_{n_1}(x)\le Ca(x)$ (for (U), $\alpha=1$: $M_{n_1}(x)\le K/n_1\le Cx$). As $a(x)(nv)^{-(q+1)/2}\le\kappa_n(x)\le2M_n(x)$, we get $b_n(\psi;x)\le C\min\{1,M_n(x)/x\}\le CM_n^\sharp(x)$.

*The case $\mu>0$, that is (U) with $\alpha>1$.* Let $nv\le H$. Then $x\pm\Delta_n(x)\le C'/n$ with $C'\in\mathbb D$. For $n<C'$ the claim is trivial. For $n\ge C'$ let $\tilde n=n/C'$. By (5.12), on $[0,\frac1{\tilde n}]$ $\psi=\omega\cdot S_{\tilde n}(t)/t+O(n^{-(\alpha-1)})$. $S_{\tilde n}(t)/t$ is a polynomial of degree $\le\lfloor\alpha\rfloor-1$ with coefficients $O(1+\log n)$; replacing $\omega$ by its Taylor polynomial at $0$ of degree $q+1-\lfloor\alpha\rfloor$ costs $O((1+\log n)n^{-(q+2-\alpha)})=O(n^{-(\alpha-1)})$. So $b_n(\psi;x)\le Cn^{-\mu}\le CM_n^\sharp(x)$. Let $nv>H$, and let $m\in\mathbb D$ be maximal with $2x\le\frac1m$. On $[\frac x2,\frac{3x}2]$ we have $\psi=\omega S_m(t)/t+\zeta\varphi$, $\varphi=f-f(0)-S_m=O(x^\alpha)$ by (5.12). The $(q+1)$-st derivative of the first function is $O(1+\log\frac1x)$, so its local approximation number is $O((1+\log\frac1x)\Delta_n(x)^{q+1})=O((1+\log\frac1x)v^{q+1}(nv)^{-(q+1)/2})=O(x^{-1}\kappa_n(x))$. For the second use Lemma 7 with $s=Cx^\alpha$; $M_{n_1}(x)\le Kn_1^{-\alpha}\le Cx^\alpha$ and $E_q(\varphi;I_j)=E_q(f;I_j)$. So $b_n(\psi;x)\le\frac Cx\bigl[\kappa_n(x)+M_n(x)+x^\alpha(nv)^{-(q+1)/2}\bigr]\le C\frac{M_n(x)}x\le CM_n^\sharp(x)$, because $M_n(x)/x\le K$. This proves the claim.

*Step 5 (the middle part).* Let $\tilde\chi(x)=\chi(1-x)$ and $f_2=f-\chi(f-f(0))-\tilde\chi(f-f(1))=\chi f(0)+\tilde\chi f(1)+(1-\chi-\tilde\chi)f$. This is a convex combination, so $\lvert f_2-\frac12\rvert\le\frac\theta2$; and $f_2$ is constant on $[0,\delta]$ and on $[1-\delta,1]$. Let $J=[\frac\delta2,1-\frac\delta2]$, $\pi$ the projection onto $J$, $n_0\in\mathbb D$ large (depending on $\delta$), $M^J_n(p)=1$ for $n<n_0$ and $M^J_n(p)=\frac12M_n(\pi p)$ for $n\ge n_0$. $M^J$ is an inert family on $[0,1]$: for $n\ge n_0$ all pairs $(n,\pi p)$ are in $\mathcal R$; $\pi$ does not increase $\sigma$ and $D(p\Vert y)$; if $k<n_0\le n$, then $M_k^J(y)-M_n^J(y)\ge\frac12$; and $M_{n_0}\ge\frac12\kappa_{n_0}\ge c$ on $J$. Moreover $b_n(f_2;p)\le CM^J_n(p)$: this is trivial for $n<n_0$; for $n\ge n_0$, $p\notin J$, $f_2$ is constant on the interval; and for $p\in J$ use Lemma 7 with $n_1=n_0$, $r_0=1$, $\zeta=1-\chi-\tilde\chi$, $\varphi=f$; the smooth part $\chi f(0)+\tilde\chi f(1)$ has $b_n=O(n^{-(q+1)/2})$, and $n^{-(q+1)/2}\le C\kappa_n(p)$ on $J$. Let $w_a=\frac{1+\theta}2$. By Theorem 1(i) the function $\frac12+(f_2-\frac12)/w_a$, whose values are in $(0,1)$, has a factory with $\mathbf P_p(N_2>C_*n)\le C_*M_n^J(p)$.

*Step 6 (assembly).* With probability $w_a$ run the factory of Step 5. With probability $w_b$ toss $L$ coins; if there is no head, output a fair coin; if there is a head, run the factory for $\frac12+\psi/w_b$ from Theorem 1(ii) with the family $M^\sharp$. With probability $w_b$ do the same at the other end, with $f(1-\cdot)$ in place of $f$ and heads and tails interchanged. As $w_a+2w_b=1$, the success probability at $x$ is
$$\tfrac12+(f_2-\tfrac12)+G_L(x)\psi(x)+\tilde\chi(x)(f(x)-f(1))=f(x).$$
At $x=0$ the factory of Theorem 1(ii) is never started, so it does not matter that Theorem 1(ii) says nothing there if $\mu=0$.

*The cost.* First, $\mathbf E_pN_2^\alpha\le C\bigl(1+\sum_{n\ge n_0}n^\alpha M_n(\pi p)\bigr)$, which is finite for every $p\in[0,1]$ in (P) and bounded in (U). Second, the factory for $\frac12+\psi/w_b$ is started with probability at most $G_L(x)\le Lx$. For $0<x\le\frac12$, since $M_n^\sharp(x)\le M_n(x)/x$ for $nv\ge1$,
$$x\Bigl(1+\sum_nn^\alpha M_n^\sharp(x)\Bigr)\le x+x\sum_{n:nv<1}n^{\alpha-\mu}+\sum_{n:nv\ge1}n^\alpha M_n(x)\le x+Cx^{1-\alpha+\mu}+\sum_{n:nv\ge1}n^\alpha M_n(x).$$
For (U) $1-\alpha+\mu=0$, and this is bounded. For (P) it is finite for every $x\in(0,\frac12]$. For $x\in[\frac12,1]$ $M_n^\sharp(x)=M_n^\sharp(\frac12)$, and the bound is a finite constant. For $x=0$ at most $L$ tosses are used. The other end is symmetric. $\square$

### 5.9 What this settles and what it does not

- *Settled, if the proof stands:* the question of the source for every $\alpha>0$, in the uniform and in the pointwise version, for all $f:[0,1]\to(0,1)$, with the boundary effects. The criterion is a condition on the local approximation numbers of $f$. It contains the existence of a majorant with two explicit inequalities. This is natural in view of Theorem 2.5 of the preprint, and it can be checked in examples (Corollary 2).
- *Consistency with the preprint.* (1) The cusp $\frac12+c\lvert x-\frac12\rvert^{2\alpha}$, $\alpha\notin\mathbb N$: $n^\alpha b_n(f;\frac12)\asymp1$, so the sums diverge. (2) The function of Theorem 2.5 has bounded sums $\sum n^\alpha b_n$ and no factory, so no inert majorant of its numbers $b_n$ has bounded sums; (M3) is the general form of the mechanism of Lemma 2.6. (3) The functions of Theorem 2.2 ($\frac12+\frac14p^\alpha$ for $\alpha\ge1$, $\alpha\notin\mathbb N$) satisfy (e$_\alpha$), and (i) with $M=\kappa$: they are smooth on the scale $p$, so $b_n(f;p)\le Cp^\alpha(np)^{-(q+1)/2}$ for $np\ge1$, $p\le\frac12$. The full sum of $n^\alpha b_n(f;0)$ diverges, but Theorem B does not ask for it.
- *Two new examples at the end point.* For $\alpha=2$ the function $\frac12+cx^2\log\frac2x$ ($c>0$ small) satisfies (e$_2$) and (i), so it has a factory with $\sup_p\mathbf E_pN^2<\infty$, although it is not of class $C^{1,1}$ at $0$. *(A direct check: let $\mathbf P(D\ge l)=\frac1l$, $l\ge1$, with $D$ independent of the tosses. Stop at once if the first toss is a tail; otherwise wait for the next head, but at most $D$ further tosses. Output $1$ if this second head comes in time. The success probability is $x\sum_{l\ge1}\frac1lx(1-x)^{l-1}=\frac{x^2\log(1/x)}{1-x}$, and $\mathbf E_xN^2\le C\bigl(1+x\sum_{l\ge1}l\cdot\frac1l(1-x)^{l-1}\bigr)\le2C$.)* For $\alpha=1$ the function $\frac12+cx\log\frac2x$ satisfies (e$_\alpha$) with $\alpha=1$ but not (e), and it has no factory with $\mathbf E_0N<\infty$. So the difference between $\alpha=1$ and $\alpha>1$ in (U) is real.
- *Consistency with Farrell's theorem (iterated logarithm).* Let $f$ jump at $p_0$ and let a factory be exact for $p\ne p_0$. Then $\mathbf P_{p_0}(N=\infty)>0$, so for the family of Lemma 2 $M_n(p_0)\ge c$ for all $n$, while $M_n(p)\to0$ for $p\ne p_0$ (the proof of (M3) does not use $R_n\to0$). For $\sigma=\lvert\vartheta(p)-\vartheta(p_0)\rvert=k^{-1/2}$ and $M_n(p)\le c/(2C)$, $n=Hk$, (M3) with $y=p_0$ forces the loss $M_k(p_0)-M_n(p_0)\ge ce^{-C(1+H)}$. The losses of disjoint time blocks have sum $\le1$, and there are about $\log_2(1/\sigma)/\log H$ blocks before the scale $\sigma$. So $H\gtrsim\log\log(1/\sigma)$ for most scales, and $\mathbf E_pN\gtrsim\sigma^{-2}\log\log(1/\sigma)$ there. This is the effect that sums of local errors do not see.
- *How concrete is it?* The criterion separates smoothness from stopping: all information on $f$ is in the numbers $b_n(f;p)$, and what remains is a question about an explicit class of majorants (equivalently, by (3) of Theorem A, about survival functions). There is still an existential quantifier over the majorant. By Theorem 2.5 of the preprint it cannot be replaced by the finiteness of the sums themselves.
- *Not given:* a formula for the smallest inert majorant; an analogue of Corollary 2 for $\alpha\ge1$ (it should follow in the same way, but I did not write it out). An explicit sufficient condition for all $\alpha>0$ is Theorem C in 5.12.
- *Where the preprint helped.* Theorem 2.1 (likelihood ratios), the circle estimate and the first-head decomposition of Proposition 2.4 are used here in modified form, and Lemma 2.6 suggested (M3). Theorem 1.1 is not used.
- *Numerical controls:* Section 6. They are no part of the proof.

### 5.10 For the auditor: where an error would be most likely

1. *(M3) for survival functions* (Lemmas 1 and 2): the order of constants in the absorption of $\mathbf P_p(\tilde T>k,\mathcal E^c)$, and the use of $D\ge\sigma^2$. In Lemma 1 the case (III) with $np<1$.
2. *Lemma 4*: the sum over $k\le m$ must not grow with the number of scales. This rests on (5.5) (a possible stop at time $k$ is paid by a loss of $M(p)$ between $k/d_k$ and $k$) and on $\sum_{i,2i\in K_l}\delta_i\le\log2$ in each group.
3. *Theorem 1, Step 4*: the exponents of $B$ in the terms $k\le2k_*$ (this is why $\nu\ge4\gamma$, $q'+1\ge16\gamma$), the cancellation of $\kappa$ there, and that $c_*$, $C$, $C_{10}$ do not depend on $B$. The function $g_i$ is not assumed to be smooth; its smoothness near $p$ on the scale $\Delta_{2m}(p)$ comes from (F2) and Lemma 5.
4. *Lemma 8*: Case A with large $t_j$ (the function $F$ cuts $M_n(x)/x$ at height $1$), and Case B with $\mu=0$, where $(M3)$ holds only because of the small losses that are built in by $\beta(nv)$ and $\frac1{1+nv}$.
5. *Theorem C, Step 5*: the charging argument (5.14), in particular that (b) may be applied to $n_2$ at the time $n''$, which needs $j_{n_2}$ much larger than $H^{2\alpha}$.
6. *Section 5.8, Step 4* for $\alpha\in\mathbb N$, $\alpha\ge2$, with the logarithms in (5.12), and the value $p=0$, where in the case $\mu=0$ the second factory does not stop.

### 5.11 Relation to the project's earlier results (added at 03:22 PT)

*At 03:21 PT, when the verdict and Sections 5.1–5.10 were on file, I read "Our progress" on the sheet and Section 7 of the project's paper `factory-moments` (version 2), only to write this paragraph.* The paper proves for every $\alpha>0$ that a local condition with the weights $(1+\sqrt n\,\lvert\vartheta(p)-\vartheta(y)\rvert)^{-\kappa}$, $\kappa<2\alpha$, is sufficient for (U) and (P), and that for $\kappa>2\alpha$ it is equivalent to the local condition (L), which is not sufficient. It names as open "a characterization of (U), or of (P), by the smoothness of $f$, with proper attention to boundary effects". Theorems A and B are such a characterization.

- *The sufficient condition of the paper is the case in which (M3) is trivial.* If a family satisfies (M1), (M2) and $M_{2n}\le2^{-\sigma_0}M_n$ for some $\sigma_0>0$, then it is inert: for $n\ge2k$ the loss $M_k(y)-M_n(y)$ is at least $(1-2^{-\sigma_0})M_k(y)$, and for $n=k$ (M3) follows from (M2). The majorant $\Phi_n$ in the paper's proof has this property, is regular as in (M2), and satisfies $\sum_nn^\alpha\Phi_n(p)\le C\,S_\kappa(f;p)$; so a constant multiple of $\sum_i2^{-\gamma i}\Phi_{n2^{-i}}$, $\gamma>\alpha$ (with $\Phi_{2^{-l}}:=2^{\sigma_0l}\Phi_1$ for $l>0$, $\sigma_0<\gamma$), is an inert family, and (2)$\Rightarrow$(1) of Theorem A gives the paper's theorem again, for every $\alpha>0$. (M3) is needed exactly when the undecided mass at a point does not decrease by a constant factor on each scale; there the iterated logarithm enters.
- *The paper's result on sums of bumps* (cost $(1+s)^{-2\alpha}(1+\log(1+\log(1+s)))^\alpha$) has the same form as Corollary 2.
- *New relative to the paper:* the necessity part (inert majorants), the sufficiency under this necessary condition, the end points for $\alpha\ge1$, and the pointwise version. The method is different: height times and an almost unbiased estimate with a fresh sample, instead of nested sandwiches. Theorem C below answers a question that the paper leaves open (the exponent $\kappa=2\alpha$).

### 5.12 An explicit sufficient condition for every $\alpha>0$, at the critical exponent (added at 03:31 PT)

Write $d(p,y)=\lvert\vartheta(p)-\vartheta(y)\rvert$ and
$$\varepsilon_n(p)=\sup_{y\in[0,1]}b_n(f;y)\bigl(1+\sqrt n\,d(p,y)\bigr)^{-2\alpha},\qquad S(p)=\sum_nn^\alpha\varepsilon_n(p).$$

**Theorem C.** Let $\alpha>0$, $q+1>2\alpha$, and let $f:[0,1]\to(0,1)$ be continuous. If $\sup_pS(p)<\infty$, then $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$. If $S(p)<\infty$ for every $p\in[0,1]$, then $f$ has a factory with $\mathbf E_pN^\alpha<\infty$ for every $p$.

This is a condition on $f$ alone, without a majorant. In the project's paper the weight has the exponent $-\kappa$; $\kappa<2\alpha$ is shown to be sufficient, $\kappa>2\alpha$ is shown to be not sufficient (and necessary for (U) if $\alpha<1$), and the case $\kappa=2\alpha$ is left open. By Theorem C it is sufficient.

*Proof. Step 1 (regularization).* Fix $\gamma>\alpha$, put $\varepsilon_x=1$ for $x<1$ and $M_n(p)=(1-2^{-\gamma})\sum_{i\ge0}2^{-\gamma i}\varepsilon_{n2^{-i}}(p)$. The intervals in the definition of $b_n(f;y)$ decrease in $n$, so $b_n$ and $\varepsilon_n$ decrease in $n$. Hence $0<M_n\le1$ and
$$M_{2n}\le M_n\le2^\gamma M_{2n},\qquad M_n(y)\le\bigl(1+\sqrt n\,d(p,y)\bigr)^{2\alpha}M_n(p),\tag{5.13}$$
$b_n(f;p)\le CM_n(p)$ and $\sum_nn^\alpha M_n(p)\le C(1+S(p))$. If $S(p)<\infty$ for some $p$, then $M_n(y)\to0$ for all $y$ by (5.13), since $n^\alpha M_n(p)\to0$.

*Step 2 (two-sided windows).* For $n\in\mathbb D$, $y\in[0,1]$ let
$$j(n,y)=\max\{j\in\mathbb Z_{\ge0}:\ 2^j\le n,\ M_{n2^{-j}}(y)\le2M_{n2^j}(y)\},\qquad\omega(j)=\sqrt{2\log(2+j)}\ge1.$$
So $j(n,y)$ is large if the family is almost constant at $y$ for a long time before *and* after $n$. Let $W_k(x)=\sup\{M_k(y):\sqrt k\,d(x,y)\le\omega(j(k,y))\}\ge M_k(x)$, let $U$ be uniform on $(0,1)$, independent of the tosses, and $T=\lambda\min\{k\in\mathbb D:U>W_k(X_{\lambda k})\}$.

*Step 3: $\mathbf P_y(T>m)\ge\frac12M_m(y)$ if $\lambda\ge\lambda_0(\alpha)$.* Let $A=M_m(y)$, $k\le m$, $\theta_k=M_k(y)/A\ge1$. If $\sqrt k\,d(X_{\lambda k},y)\le\omega(j(k,y))$, then $W_k(X_{\lambda k})\ge M_k(y)\ge A$. If $(1+\sqrt k\,d(X_{\lambda k},y))^{2\alpha}\le\theta_k$, then $W_k(X_{\lambda k})\ge M_k(X_{\lambda k})\ge A$ by (5.13). So by (H)
$$\mathbf P_y(W_k(X_{\lambda k})<A)\le2\exp\Bigl(-\tfrac\lambda2\omega(j(k,y))^2-\tfrac\lambda2\bigl(\theta_k^{1/(2\alpha)}-1\bigr)^2\Bigr)=2\bigl(2+j(k,y)\bigr)^{-\lambda}e^{-\frac\lambda2(\theta_k^{1/(2\alpha)}-1)^2}.$$
Let $K_l=\{k\le m:2^l\le\theta_k<2^{l+1}\}=[a_l,b_l]\cap\mathbb D$. For $k\in K_l$ and an integer $j\le\min\{\log_2\frac k{a_l},\log_2\frac{b_l}k\}$ we have $M_{k2^{-j}}(y)\le2M_{k2^j}(y)$; so $j(k,y)$ is at least this minimum, and $\sum_{k\in K_l}(2+j(k,y))^{-\lambda}\le2\sum_{t\ge0}(2+t)^{-\lambda}\le C2^{-\lambda}$. Sum over $l$: $\sum_{k\le m}\mathbf P_y(W_k(X_{\lambda k})<A)\le C(\alpha)2^{-\lambda}\le\frac12$. Therefore $\mathbf P_y(T>m)\ge\mathbf P_y(T>\lambda m)\ge\frac12\mathbf P(U\le A)=\frac12A$.

*Step 4: $\mathbf E_pT^\alpha\le C(1+\sum_nn^\alpha W'_n(p))$, where $W'_n(p)=\sup\{M_n(y):\sqrt n\,d(p,y)\le2\omega(j(n,y))\}$.* Let $s=\sqrt k\,d(x,p)$, $2^i\le1+s<2^{i+1}$, $g=2i+2$, $k'=2^{-g}k\ge1$. *Claim: $W_k(x)\le CW'_{k'}(p)$.* Let $\sqrt k\,d(x,y)\le\omega(j)$, $j=j(k,y)$. Then $\sqrt{k'}\,d(p,y)\le2^{-i-1}(s+\omega(j))$. If $j\ge2g$, then $[k'2^{-(j-g)},k'2^{j-g}]\subset[k2^{-j},k2^j]$, so $j(k',y)\ge j-g\ge\frac j2$, and $\sqrt{k'}\,d(p,y)\le\frac{s+\omega(j)}{1+s}\le\omega(j)\le2\omega(\frac j2)$, because $2+j\le(2+\frac j2)^2$; hence $M_k(y)\le M_{k'}(y)\le W'_{k'}(p)$. If $j<2g$, then $\sqrt{k'}\,d(p,y)\le1+2^{-i-1}\omega(4i+4)\le C$, and $M_k(y)\le M_{k'}(y)\le CM_{k'}(p)$ by (5.13). This proves the claim. With $W'_x=1$ for $x<1$ and (H),
$$\sum_kk^\alpha\mathbf P_p(T>\lambda k)\le\sum_kk^\alpha\mathbf E_pW_k(X_{\lambda k})\le C\sum_{i\ge0}e^{-\lambda(2^i-1)^2}\sum_kk^\alpha W'_{k4^{-i-1}}(p)\le C\Bigl(1+\sum_nn^\alpha W'_n(p)\Bigr).$$

*Step 5: $\sum_nn^\alpha W'_n(p)\le C\sum_nn^\alpha M_n(p)$.* Let $s_n=n^\alpha M_n(p)$. For every $n$ choose $y_n$ with $\sqrt n\,d(p,y_n)\le2\omega(j_n)$, $j_n=j(n,y_n)$, $M_n(y_n)\ge\frac12W'_n(p)$, and let $D_n=n^\alpha M_n(y_n)$, $H_n=(1+2\omega(j_n))^2$. For $n'\in\mathbb D$:

- (a) $s_{n'}\ge cH_n^{-\alpha}D_n$ if $n\le n'\le n2^{j_n}$. Indeed $M_{n'}(y_n)\ge\frac12M_n(y_n)$ and $1+\sqrt{n'}\,d(p,y_n)\le(n'H_n/n)^{1/2}$.
- (b) $s_{n'}\le C(n'/n)^\alpha D_n$ if $n2^{-j_n}\le n'\le n/H_n$. Indeed $\sqrt{n'}\,d(p,y_n)\le1$ and $M_{n'}(p)\le4^\alpha M_{n'}(y_n)\le2\cdot4^\alpha M_n(y_n)$.
- (c) $s_{n'}\ge c(n'/n)^\alpha D_n$ if $n'\le n/H_n$. Indeed $M_{n'}(p)\ge4^{-\alpha}M_{n'}(y_n)\ge4^{-\alpha}M_n(y_n)$.

Let $J_0$ be a large constant depending on $\alpha$. For $j_n\le J_0$ (a) with $n'=n$ gives $D_n\le Cs_n$. For $j_n>J_0$ let $L_n=\lceil H_n^{2\alpha}\rceil$; $H_n$ is of the size $\log j_n$, so $L_n\le j_n$. Let $B_n=\{n2^i:0\le i\le L_n\}$. Then $D_n\le\sum_{n'\in B_n}D_nH_n^{-2\alpha}$, and it is enough to show
$$\sum_{n:\ j_n>J_0,\ n'\in B_n}D_nH_n^{-2\alpha}\le Cs_{n'}\qquad(n'\in\mathbb D).\tag{5.14}$$
Let $\mathcal G_h$ be the set of the $n$ in (5.14) with $2^h\le H_n<2^{h+1}$, and let $n_1<n_2$ belong to $\mathcal G_h$. Then $n_2/n_1\le2^{L_{n_1}}$, since $n_2\le n'\le n_12^{L_{n_1}}$. Take $n''\in\mathbb D$ with $n''\le n_1/H_{n_1}<2n''$; it exists, since $n_1\ge2^{j_{n_1}}\ge H_{n_1}$. As $n_2\ge2n_1$ and $H_{n_2}<2H_{n_1}$, also $n''\le n_2/H_{n_2}$. Moreover $n_2/n''\le2H_{n_1}2^{L_{n_1}}\le2^{j_{n_2}}$, because $L_{n_1}\le1+2^{2\alpha(h+1)}$, while $j_{n_2}$ is at least $\exp(c2^h)$ and $h$ is large ($J_0$ is large). So (c) for $n_1$ and (b) for $n_2$ give
$$c\Bigl(\frac{n''}{n_1}\Bigr)^\alpha D_{n_1}\le s_{n''}\le C\Bigl(\frac{n''}{n_2}\Bigr)^\alpha D_{n_2},\qquad\text{that is}\qquad D_{n_1}\le C\Bigl(\frac{n_1}{n_2}\Bigr)^\alpha D_{n_2}.$$
Hence $\sum_{n\in\mathcal G_h}D_n\le CD_{n_2}$ with $n_2=\max\mathcal G_h$, and by (a) for $n_2$ $\sum_{n\in\mathcal G_h}D_nH_n^{-2\alpha}\le C2^{-2\alpha h}D_{n_2}\le C2^{-2\alpha h}2^{\alpha(h+1)}s_{n'}\le C2^{-\alpha h}s_{n'}$. Sum over $h$. This proves (5.14).

*Step 6 (conclusion).* By Steps 3–5 $b_n(f;p)\le C\,\mathbf P_p(T>n)$ and $\mathbf E_pT^\alpha\le C(1+S(p))$ for all $p$. For $\alpha<1$ this is (3) of Theorem A. Let $\alpha\ge1$. By Lemma 2 for this $T$ (for (U), $\mathbf P_p(T>n)\le Kn^{-\alpha}$ by Markov's inequality) the family $\frac12(\rho+\kappa)$ is inert in $\mathcal R$, it dominates $b_n(f;p)$ up to a constant, and its sums are finite (bounded). This is (i) of Theorem B. Since $b_n(f;0)\le\varepsilon_n(0)$, we have $n^\alpha b_n(f;0)\le S(0)$, and the same at $1$; this gives (e$_\alpha$). Finally $\sum_nn\,b_n(f;0)\le S(0)<\infty$ gives (e): in the notation of (5.12), $\lvert c_{1,n}-c_{1,2n}\rvert\le Cn\,b_n(f;0)$ is summable and $\lvert c_{s,n}\rvert\le Cn^{s-1}$ for $s\ge2$, so $\lvert f(t)-f(0)\rvert\le2b_n(f;0)+\sum_{s\ge1}\lvert c_{s,n}\rvert t^s\le Ct$ for $\frac1{2n}\le t\le\frac1n$. Use Theorem B. $\square$

## 6. Numerical control (not used as an argument)

*The preprint.* Theorem 1.1: for 60 random data sets ($N\le8$, up to 4 biases, $s\in\{0.4,1,1.7,3\}$) the recursion (1) agrees with the minimum of the linear program over all rules ($8\cdot10^{-8}$), and the minimal budget of the primal program equals the functional (3) at the multipliers ($6\cdot10^{-15}$). Theorem 2.2: for $\alpha=\frac32$ the bound for $\mathbf E_pT^{3/2}$ stays below $2.3$ for $p$ from $0.3$ to $10^{-4}$; for integer $\alpha$ the function $F(t)/t^d$ oscillates between $0.4973$ and $0.5027$, so it is not constant.

*Section 5.* Items 1–4 use exact binomial laws (in item 4 cut off at $8$ standard deviations, with interpolation of $g_i$ on a grid of about $700$ points). Programs: `/tmp/deepB_n186/num/` (`dual.py`, `inert.py`, `inert2.py`, `inert3.py`, `inert3b.py`, `lemma3.py`, `stage4.py`, `claimB.py`, `claimB2.py`); they are not in the repository.

1. *Lemma 1.* Smallest $C$ in (M2), (M3) for $\rho_n$ and adversarial stopping rules (tubes of constant and of $\sqrt{\log\log}$ width, one-sided killing, sudden stops; near $0$: stop at the first or second head, stop if no head has come), with $5,7,9,11$ dyadic scales: it stays bounded, at most $3.8$ in the interior ($\gamma=1$) and at most $7.0$ near the end point ($\gamma=0.7$).
2. *Lemma 4.* $\sup_{p,u}\mathbf P_p(T_u\le\lambda m)$ for five families $\rho_n$ with $5,7,9$ scales and the constant $2$ in place of $C_3$: at most $0.033$ for $\lambda=2$, at most $0.0031$ for $\lambda=4$, no growth with the number of scales. A control family that satisfies (M1), (M2) and violates (M3) shows growth ($0.57,\,0.61,\,0.64$ for $\lambda=2$).
3. *Lemma 8.* Smallest constants in (M1)–(M3) for the family $M^\sharp$ near the end point $0$, for families $M$ from five stopping rules (tubes, iterated-logarithm tube, no stop until a late time, survival with at least 2 or at most 1 heads), versions (P) with $\gamma=1.6$ and (U) with $\alpha=1,\frac32$, up to $12$–$14$ scales: they stay bounded. In (P) at most $25$; in (U) at most $220$, where the extreme values occur at $np\approx3.5$ and saturate at the value given by the lower bound $\kappa_n$.
4. *Theorem 1.* Two consecutive stages for $f(x)=0.35+0.25x^{0.6}+0.12\lvert x-0.3\rvert^{1.2}$ on $[0,1]$, $\nu=2$, $\lambda=2$, $K=4$: $\sup\lvert g_i\rvert=0.0099\to0.00041\to0.000022$, of the same order near $0$, near $0.3$ and elsewhere, while the stopping scale varies in space by a factor $8$ (stage 0) and $16$ (stage 1). This tests the mechanism, not the constants.
5. *Theorem C, Step 5.* The ratio of the two sums for adversarial data (every $n$ in a long stretch has its own point $y_n$ at distance $1$–$6$ times $n^{-1/2}$, sparse sets, random sets), with up to $484$ dyadic scales, $\alpha=\frac12,1,2$: it does not grow with the number of scales; the largest values are $1.6$, $2.9$, $17.4$.

## 7. Provenance and reception

Unrefereed preprint, one author. The record says that the text was primarily produced with automated tools, that the author checked and understood the statements and results, that "this declaration does not extend to every step of the proofs", and that independent review is pending. No objection, comment or review was found on 22 December 2026 (web search; the server; an index of preprints with a discussion page, empty). An online encyclopedia mentions the result in one paragraph.

## 8. Proposed text for the sheet

For "Previous results" (it replaces the item "Claimed solution"; status PARTIALLY SOLVED (preprint)):

> *Dual characterization; failure of the natural local condition (unrefereed preprint, read completely by this project, no gap found).* C. D. Long [Lon] (12 December 2026; automated assistance disclosed by the author). Theorem 1.1 characterizes the attainable budgets $b(p)\ge\mathbf E_pN^\alpha$ by inequalities on finitely many target values. It is the linear programming dual of the definition (compare Le Cam [LeC]); it contains no condition on the smoothness of $f$ and decides none of the examples below. So it does not answer the question of [HNP], which asks for a criterion on $f$. The preprint also proves: a finite moment at one point $p$ forces $\sum_nn^\alpha b_n(f;p)<\infty$ for the local approximation numbers on the scale $\Delta_n(p)$, so the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails (P) for every $\alpha\notin\mathbb N$ (Theorem 2.1); this local condition, uniformly in $p$, is not sufficient for (U), for any $\alpha$ (Theorem 2.5), and for $\alpha\ge1$ it is not necessary at the end points (Theorem 2.2); the orders of the numbers $E_k(f)$ do not decide (U) (last proposition). A criterion on $f$ is not known in the literature.

Bibliography:

- [Lon] C. D. Long, *Stopping-time moments of Bernoulli factories*, Hexagon preprint 2612.01357v1, 12 December 2026, https://hexagonmath.org/abs/2612.01357v1. Unrefereed.
- [LeC] L. Le Cam, *An extension of Wald's theory of statistical decision functions*, Ann. Math. Statist. 26 (1955), no. 1, 69–81.
- [HNP] O. Holtz, F. Nazarov, Y. Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011), no. 3, 331–363.

If Section 5 passes a hostile audit and a blind reconstruction, then N186 is solved by this project for every $\alpha>0$, in both versions, by a criterion on the local approximation numbers of $f$; this belongs to "Our progress". Before that nothing of Section 5 should go into the sheet.
