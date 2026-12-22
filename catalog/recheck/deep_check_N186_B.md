Curated by Paata Ivanisvili

# Independent complete reading (reading B): C. D. Long, "Stopping-time moments of Bernoulli factories" (N186)

Started 22 December 2026, 02:05 PT. First version 02:16 PT; final version FINALTIME PT. Read before the verdict: the section "Statement" and the section "Previous results" of the sheet N186, the preprint, and Section 7 of Holtz–Nazarov–Peres. Not read: the section "Our progress" of the sheet, `deep_check_N186_A.md`, `sweep2_*`, `targets/` on this problem, the project's paper `factory-moments`. Disclosure: while working on another task (N020) I saw the first lines of one entry of `PROGRESS.md` on that paper; it says that the local condition fails in both directions by this preprint and that a slightly stronger condition, with an iterated logarithm, is sufficient.

## 1. Verdicts

| Question of the task | Answer |
|---|---|
| (1) Are all proofs complete and correct? | **Yes.** Every numbered statement of the preprint is proved: Theorem 1.1, Propositions 1.2, 2.3, 2.4, 2.7, 2.8, Theorems 2.1, 2.2, 2.5, Lemma 2.6, and the remark on "D1". VALID, no repair needed. (The converse in Proposition 2.3 is quoted from the project's manuscript and was not checked here.) |
| (2) Does Theorem 1.1 answer the question of the source? | **No. Referee verdict on Theorem 1.1: "reformulation".** It is the linear programming dual of the definition. **On the preprint as a whole: "partial answer"**: it proves that two natural smoothness criteria fail, and it has a sharp necessary condition; it gives no criterion. |
| (3) Can the characterization be made concrete? | **Yes, by a theorem of mine with a complete proof (Section 5; not yet audited).** For $0<\alpha<1$ it is an exact criterion for all $f:[0,1]\to(0,1)$, in terms of the local approximation numbers $b_n(f;p)$ with the step $\Delta_n(p)$ of the source: the numbers $b_n(f;p)$ must have a majorant $M_n(p)$ that satisfies two explicit inequalities ("undecided mass is inert") and $\sup_p\sum_nn^\alpha M_n(p)<\infty$ (or $<\infty$ for every $p$). For $\alpha\ge1$ it is exact for all $f$ that are of class $C^\beta$, $\beta>2\alpha$, near $0$ and near $1$. The condition is always sufficient. |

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

**What is really new in the direction of the question.** (i) A necessary condition at a single point (Theorem 2.1), sharp enough to exclude the cusp for every noninteger $\alpha$. (ii) The local approximation sum $\sup_p\sum_nn^\alpha e_n(f;p)$, the natural Besov-type quantity with boundary effects, is necessary in the interior (and everywhere for $\alpha<1$), but not at the end points for $\alpha\ge1$, and it is not sufficient, even inside the interval. (iii) The orders of the global errors $E_k(f)$ do not determine the answer (Proposition 2.8). So the suspicion of the source is refuted for the two most natural readings of "Besov smoothness". Which functions have the property remains open.

## 4. The weakest points, and why they hold

1. **Lemma 2.6: the entropy budget.** The survivors at $u$ have total relative entropy at most $\log(CL)$ with respect to fresh tosses, spread over $L$ blocks. This needs $R_{n_0}(u)\le CLA$, which is not a hypothesis; it follows because otherwise (by log-convexity in the natural parameter) one of the two initial witnesses already pays $LA$. Correct.
2. **Lemma 2.6: "any choices" of witnesses.** The averaging over random descendants in Theorem 2.5 needs the bound for every tuple $(p_j^\pm)$ with one constant. The proof fixes the tuple first and never uses more than $\lvert\lambda_\pm\mp D/\sqrt{n_j}\rvert\le1/(D\sqrt{n_j})$. Correct.
3. **Theorem 2.5: order of quantifiers.** $K$ is given by the hypothetical factory, then a tree with $L\ge L(K)$ is used; all trees are present in one $f$. The upper bound for the local sum is uniform in $L$. Correct.
4. **Theorem 2.1: absorption.** The inequality $n^\alpha M_n\le Cn^\alpha R_n(p)+\frac12(n/16)^\alpha M_{n/16}$ is summed only up to a finite cutoff, where all terms are finite. Correct.
5. **End points.** For $\alpha\ge1$ the bound $R_n(y)\le R_n(0)+y\sum_{i<n}R_i(0)$ cannot be summed, and Theorem 2.2 shows that this is a real effect: $p^\alpha$ has a factory with bounded $\alpha$-th moment although its local sum diverges at $0$.

## 5. Can the criterion be made concrete? Yes: completely for $\alpha<1$, and up to the end points for $\alpha\ge1$

*Status of this section: my own theorem and proof, written on 22 December 2026, 02:35–03:10 PT, and re-read once by me line by line. Nobody else has read it. It needs a hostile audit and a blind reconstruction before it is used anywhere.*

### 5.1 Statement

Notation: $\mathbb D=\{1,2,4,8,\dots\}$, and all sums over $n$ are over $\mathbb D$; $\Delta_n(p)=\max\{\frac1n,\sqrt{p(1-p)/n}\}$; $\vartheta(p)=\arcsin\sqrt p$; $D(p\Vert y)=p\log\frac py+(1-p)\log\frac{1-p}{1-y}$ (relative entropy of two coins). For $q\ge0$ let
$$b_n(f;p)=E_q\bigl(f;\,[0,1]\cap[p-\Delta_n(p),\,p+\Delta_n(p)]\bigr)$$
be the *local approximation numbers* (uniform approximation by polynomials of degree at most $q$), with the step $\Delta_n(p)$ of the source.

**Definition.** Borel functions $M_n:[0,1]\to(0,1]$, $n\in\mathbb D$, form an *inert family* with constants $\gamma>0$, $C\ge2$ if for all $p,y\in[0,1]$, $n\in\mathbb D$, with $\sigma=\lvert\vartheta(p)-\vartheta(y)\rvert$,

- (M1) $M_{2n}(p)\le M_n(p)\le2^\gamma M_{2n}(p)$, $\;M_1(p)\ge1/C$, $\;\lim_nM_n(p)=0$;
- (M2) $M_n(y)\le C\,M_n(p)$ if $\sigma\le n^{-1/2}$;
- (M3) $M_k(y)\le C\,M_n(p)+e^{C(1+nD(p\Vert y))}\bigl(M_k(y)-M_n(y)\bigr)$ if $k\in\mathbb D$, $k\le n$, $\sigma\le2k^{-1/2}$, $0<y<1$.

(M3) says: at time $k$ the biases $p$ and $y$ cannot be distinguished. If between the times $k$ and $n$ only a very small part of the undecided mass at $y$ disappears, less than the probability with which $n$ tosses of the coin $y$ look like tosses of the coin $p$, then at time $n$ there is still a comparable undecided mass at $p$. Undecided mass cannot disappear at $p$ alone.

**Theorem A.** Let $\alpha>0$, $q+1>2\alpha$, and let $f:[0,1]\to(0,1)$ be continuous. Consider

1. $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$;
2. there is an inert family $M$ with $b_n(f;p)\le C\,M_n(p)$ for all $n,p$ and $\sup_p\sum_nn^\alpha M_n(p)<\infty$;
3. there is a randomized stopping time $T$ with $b_n(f;p)\le C\,\mathbf P_p(T>n)$ for all $n,p$ and $\sup_p\mathbf E_pT^\alpha<\infty$.

(a) (2) implies (1) for every $\alpha>0$. (b) If $0<\alpha<1$, then (1), (2), (3) are equivalent. (c) If $\alpha\ge1$ and $f$ is of class $C^\beta$ near $0$ and near $1$ for some $\beta>2\alpha$, then (1), (2), (3) are equivalent.
The same is true if "$\sup_p\dots<\infty$" is replaced by "$\dots<\infty$ for every $p\in[0,1]$" in all three statements.

*Continuity is no restriction.* If $f$ has an exact factory on $[0,1]$ with $N<\infty$ a.s. for every $p\in[0,1]$, then the polynomials $\mathbf P_p(N>n)$ decrease to $0$ at every point of $[0,1]$, hence uniformly (Dini), and $f$ is a uniform limit of polynomials. So Theorem A speaks about all functions $f:[0,1]\to(0,1)$, as in the source.

**Corollary 1 (only the local approximation numbers matter).** Let $b_n(f_1;p)\le C\,b_n(f_2;p)$ for all $n,p$, and let $\alpha<1$, or let $f_1,f_2$ be as in (c). If $f_2$ has a factory with finite $\alpha$-th moments (uniformly bounded, or finite at every $p$), then so has $f_1$.

**Corollary 2 (explicit sufficient condition).** Let $\alpha<1$, or let $f$ be as in (c). Put
$$W_n(p)=\sup\Bigl\{b_m(f;y):\ m\in\mathbb D,\ m\ge n,\ \lvert\vartheta(y)-\vartheta(p)\rvert\le n^{-1/2}\sqrt{\log(4+\log_2(m/n))}\Bigr\}.$$
If $\sup_p\sum_nn^\alpha W_n(p)<\infty$ (or $<\infty$ for every $p$), then $f$ has a factory with uniformly bounded (or everywhere finite) $\alpha$-th moments.

*Comment.* $\sum_nn^\alpha b_n(f;p)$ is a Besov-type quantity with boundary effects. It must be finite (Theorem 2.1 and Proposition 2.4 of the preprint; (2) here), and this is not enough (Theorem 2.5 of the preprint). By Corollary 2 the distance between the necessary and the sufficient condition is only an iterated logarithm in the width of the window. Theorem A gives the exact condition: the numbers $b_n(f;p)$ have an inert majorant with a finite sum. So the suspicion of the source is right in this sense: the property depends on $f$ only through the numbers $b_n(f;p)$. But it is not the finiteness of a norm of these numbers.

### 5.2 Tools

$X_n$ is the mean of the first $n$ tosses. Stopping times are randomized and take values in $\mathbb D\cup\{\infty\}$; rounding up to the next number of $\mathbb D$ changes moments only by constants, and $\mathbf E_p(1+T)^\alpha\asymp1+\sum_nn^\alpha\mathbf P_p(T>n)$. $C$ denotes constants that depend only on the data named in the statement.

**(G1)** With $\sigma=\lvert\vartheta(p)-\vartheta(y)\rvert$, $v=p(1-p)$: $\lvert p-y\rvert=\sin\sigma\,\sin(\vartheta(p)+\vartheta(y))\le2\sigma\sqrt v+\sigma^2$. So $\sigma\le sn^{-1/2}$ implies $\lvert y-p\rvert\le(2s+s^2)\Delta_n(p)$. Conversely $\lvert y-p\rvert\le A\Delta_n(p)$ implies $\sigma\le c_An^{-1/2}$. *(Let $p\le\frac12$. If $y\le\frac34$, then $\sigma\le2\lvert\sqrt p-\sqrt y\rvert\le2\min\{\lvert p-y\rvert^{1/2},\lvert p-y\rvert p^{-1/2}\}$; use the first bound for $np<1$, the second for $np\ge1$. If $y>\frac34$, then $\frac14\le An^{-1/2}$ and $\sigma\le\frac\pi2$.)*

**(G2)** $\Delta_{n'}(p)\le\sqrt{n/n'}\,\Delta_n(p)$ for $n\le n'$. **(G3)** $D(p\Vert y)\ge-2\log\cos\sigma\ge\sigma^2$ (relative entropy is at least the Rényi divergence of order $\frac12$).

**(G4)** (Chernoff) $\mathbf P_y(X_n\in\mathcal A)\le2\exp(-n\inf_{x\in\mathcal A}D(x\Vert y))$ for Borel $\mathcal A\subset[0,1]$. With (G3): $\mathbf P_y(\lvert\vartheta(X_n)-\vartheta(y)\rvert\ge s)\le2e^{-ns^2}$. (H)

**(F1)** Let $0<y<1$, $v_y=y(1-y)$, $p=y+h\in[0,1]$, $\Lambda=d\mathbf P_p/d\mathbf P_y$ on the first $n$ tosses. If the event $\mathcal E$ is determined by these tosses and the auxiliary randomness, then $\mathbf E_y[1_{\mathcal E}\Lambda^2]=(1+h^2/v_y)^n\,\mathbf P_z(\mathcal E)$ with $z=y+\frac{2h+(1-2y)h^2/v_y}{1+h^2/v_y}\in[0,1]$, so $\lvert z-y\rvert\le2\lvert h\rvert+h^2/v_y$.

**(F2)** Let $P(x)=\sum_k\pi_kx^k(1-x)^{N-k}$, $h(x)=\sum_kh_kx^k(1-x)^{N-k}$, $\lvert h_k\rvert\le\pi_k$, $p\in[0,1]$, $P^*=\sup\{P(x):x\in[0,1],\lvert x-p\rvert\le12\Delta_N(p)\}$. Then $\lvert h(z)\rvert\le CP^*$ for complex $\lvert z-p\rvert\le4\Delta_N(p)$, with an absolute constant. Hence for $N'\ge N$ there is a polynomial $Q$ of degree $\le q$ with $\lvert h-Q\rvert\le C_q(N/N')^{(q+1)/2}P^*$ on $[p-\Delta_{N'}(p),p+\Delta_{N'}(p)]$.

*Proof.* With $s=\lvert z\rvert+\lvert1-z\rvert$, $\lvert h(z)\rvert\le s^NP(\lvert z\rvert/s)$. Let $\lvert z-p\rvert=\varrho=4\Delta_N(p)$. If $Nv<64$, then $\varrho\le32/N$ and $s\le1+2\varrho$. If $Nv\ge64$, then $\varrho\le v/2$ and, expanding the two moduli, $s\le1+\varrho^2/v=1+16/N$. So $s^N\le C$. Moreover $\lvert\lvert z\rvert/s-p\rvert\le\varrho+(s-1)\le3\varrho$. Use the maximum principle, Cauchy's estimate for the Taylor polynomial at $p$, and (G2). $\square$

### 5.3 Survival functions are inert families

For a stopping time $T$ with $R_n(p)=\mathbf P_p(T>n)\to0$ for all $p$, and $\gamma>0$, let $G$ be independent of everything with $\mathbf P(G=2^i)=(1-2^{-\gamma})2^{-\gamma i}$, $i\ge0$, and
$$\rho_n(p)=\mathbf P_p(GT>n)=(1-2^{-\gamma})\sum_{i\ge0}2^{-\gamma i}R_{n2^{-i}}(p)\qquad(R_x:=1\text{ for }x<1).$$
$GT$ is a stopping time, $R_n\le C\rho_n$, $\rho_n\ge\mathbf P(G>n)\ge(2n)^{-\gamma}$, $\rho_{2n}\ge2^{-\gamma}\rho_n$, and $\mathbf E_p(GT)^\alpha=\mathbf EG^\alpha\,\mathbf E_pT^\alpha$ with $\mathbf EG^\alpha<\infty$ for $\alpha<\gamma$.

**Lemma 1.** (i) If $0<\gamma<1$, then $(\rho_n)$ is an inert family with a constant $C=C(\gamma)$, and for all $A\ge1$: $\rho_n(y)\le C_A\rho_n(p)$ if $p,y\in[0,1]$, $\lvert y-p\rvert\le A\Delta_n(p)$.
(ii) Let $\gamma>0$, $0<a<\frac12$, $J=[a,1-a]$, and let $\pi$ be the nearest point projection onto $J$. Then $M_n(p):=\rho_n(\pi p)$ is an inert family with $C=C(\gamma,a)$, and $\rho_n(y)\le C_A\rho_n(p)$ if $p\in J$, $y\in[0,1]$, $\lvert y-p\rvert\le A\Delta_n(p)$.

*Proof.* (M1) is clear. We prove the comparison $\rho_n(y)\le C_A\rho_n(p)$. Let $\gamma'\in(\gamma,1)$ in case (i) and $\gamma'=2\gamma$ in case (ii), and let $\rho'_n$ be defined with $\gamma'$. Let $m_n(p)=\sup\{R_n(y):\lvert y-p\rvert\le A\Delta_n(p)\}$. *Claim: $m_n(p)\le C\rho'_n(p)$.* Let $c_A=\max(A^2,16)$, $v=p(1-p)$.

*Step 1: $nv<c_A$.* In case (ii) $n$ is bounded and the claim is trivial. In case (i) let $p\le\frac12$. Then $p\le2c_A/n$, and $\lvert y-p\rvert\le A\Delta_n(p)$ gives $y\le C/n$. Splitting according to the first head, before which the input is the word of zeros, $R_n(y)\le R_n(0)+y\sum_{0\le i<n}R_i(0)\le C\sum_{i\ge0}2^{-i}R_{n2^{-i}}(0)$. For $m\le n$ we have $R_m(p)\ge(1-p)^mR_m(0)\ge cR_m(0)$. As $\gamma'<1$, $R_n(y)\le C\sum_i2^{-\gamma'i}R_{n2^{-i}}(p)\le C\rho'_n(p)$.

*Step 2: $nv\ge c_A$.* Then $n\ge64$, $\Delta_n(p)=\sqrt{v/n}$ and $\lvert h\rvert:=\lvert y-p\rvert\le A\Delta_n(p)\le v$. By the Cauchy–Schwarz inequality and (F1) (base point $p$), $R_n(y)\le e^{A^2/2}(R_n(p)R_n(z))^{1/2}$ with $\lvert z-p\rvert\le3\lvert h\rvert\le A\Delta_{n/16}(p)$. So $m_n(p)\le C_0(R_n(p)\,m_{n/16}(p))^{1/2}$. Iterate until $n_k=n16^{-k}$ satisfies $n_kv<c_A$ for the first time, and use Step 1 there:
$$m_n(p)\le C_0^2\Bigl(\prod_{i<k}R_{n16^{-i}}(p)^{2^{-i-1}}\Bigr)\bigl(C\rho'_{n16^{-k}}(p)\bigr)^{2^{-k}}\le C\rho'_n(p),$$
because $\rho'_{n16^{-i}}\le16^{\gamma'i}\rho'_n$ and the exponents have sum $1$. This proves the claim.

If $\lvert y-p\rvert\le A\Delta_n(p)$, then $\lvert y-p\rvert\le A\Delta_{n2^{-i}}(p)$, so $\rho_n(y)\le C\sum_i2^{-\gamma i}\rho'_{n2^{-i}}(p)\le C\sum_{i,l}2^{-\gamma i-\gamma'l}R_{n2^{-i-l}}(p)\le C\rho_n(p)$. This is the comparison. (M2) follows from (G1) with $s=1$; in case (ii) note $\lvert\pi y-\pi p\rvert\le\lvert y-p\rvert\le3n^{-1/2}$ and $\Delta_n\ge\sqrt{a(1-a)/n}$ on $J$.

(M3). Let $k\le n$, $\sigma\le2k^{-1/2}$, $\tilde T=GT$, $W=1+nD(p\Vert y)$, $\Lambda=d\mathbf P_p/d\mathbf P_y$ on the first $n$ tosses, $\mathcal E=\{\Lambda\le e^{\beta_0W}\}$. The events $\{\tilde T>k\}$, $\{\tilde T>n\}$ are determined by the first $n$ tosses, so
$$\rho_n(p)\ge\mathbf E_y[1_{\tilde T>k}1_{\mathcal E}\Lambda]-\mathbf E_y[1_{k<\tilde T\le n}1_{\mathcal E}\Lambda]\ge\rho_k(p)-\mathbf P_p(\tilde T>k,\mathcal E^c)-e^{\beta_0W}(\rho_k(y)-\rho_n(y)).\tag{5.1}$$
*It is enough to show $\mathbf P_p(\tilde T>k,\mathcal E^c)\le\frac12\rho_k(p)$ for a suitable $\beta_0$*: since $\lvert y-p\rvert\le8\Delta_k(p)$ by (G1), $\rho_k(p)\ge\rho_k(y)/C$, and (M3) follows.

*Case (ii).* Since $\pi$ moves points towards each other, $\lvert\vartheta(\pi p)-\vartheta(\pi y)\rvert\le\sigma$ and $D(\pi p\Vert\pi y)\le D(p\Vert y)$. So let $p,y\in J$. $h^2\le\sigma^2\le D(p\Vert y)$, and with (F1) $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-\beta_0W}\mathbf E_y[1_{\tilde T>k}\Lambda^2]\le e^{-\beta_0W+nD/v_a}\rho_k(z)$, $v_a=a(1-a)$. If $2k^{-1/2}\le v_a$, then $\lvert z-y\rvert\le3\lvert h\rvert\le6k^{-1/2}$ and $\rho_k(z)\le C\rho_k(p)$ by the comparison; otherwise $k$ is bounded and this is trivial. Take $\beta_0$ large.

*Case (i).* By symmetry let $y\le\frac12$.
(I) $p\le\frac y4$. From $\log x\ge1-\frac1x$, $D(p\Vert y)\ge(y-p)-p\log\frac yp\ge0.4y$, and $\Lambda\le(\frac{1-p}{1-y})^n\le e^{2yn}\le e^{5nD}$. So $\mathcal E^c=\emptyset$ for $\beta_0\ge5$.
(II) $\frac y4<p\le4y$. As $\vartheta(x)\le\frac\pi2\sqrt x$ on $[0,1]$, $\lvert h\rvert=\lvert p-y\rvert\le\sigma(\vartheta(p)+\vartheta(y))\le\frac{3\pi}2\sigma\sqrt y$, and $v_y\ge\frac y2$, we have $h^2/v_y\le45\sigma^2\le45D$. So $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-\beta_0W+45nD}\rho_k(z)$ with $\lvert z-y\rvert\le2\lvert h\rvert+h^2/v_y\le8\lvert h\rvert\le64\Delta_k(y)$ (because $\lvert h\rvert\le3y\le6v_y$). By the comparison $\rho_k(z)\le C\rho_k(y)\le C\rho_k(p)$. Take $\beta_0$ large.
(III) $p>4y$. Then $\sigma\ge\sqrt p-\sqrt y\ge\frac12\sqrt p$, so $p\le16/k$. Also $D\ge p\log\frac py-(p-y)\ge0.45\,p\log\frac py$, and $\Lambda\le(p/y)^{S_n}$ with the number $S_n$ of heads. So $\mathcal E^c\subset\{S_n>0.45\beta_0np\}$. If $np\ge1$, then, tilting the law, $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-0.45\beta_0np}\,\mathbf E_p[1_{\tilde T>k}e^{S_n}]\le e^{-(0.45\beta_0-e+1)np}\rho_k(p_1)$, $p_1=\frac{pe}{1+p(e-1)}$, $\lvert p_1-p\rvert\le2p\le32\Delta_k(p)$; hence it is $\le\frac12\rho_k(p)$ for large $\beta_0$. If $np<1$, then $\lvert p-y\rvert\le\Delta_n(p)$ and $\rho_n(y)\le C\rho_n(p)$. In this case (M3) is seen directly: either $\rho_n(y)\ge\frac12\rho_k(y)$ and then $\rho_k(y)\le2C\rho_n(p)$, or $\rho_k(y)\le2(\rho_k(y)-\rho_n(y))$. $\square$

**Lemma 2 (necessity).** Let $f$ have an exact factory on $[0,1]$ with $N$ tosses ($N\in\mathbb D$), $\gamma<\frac{q+1}2$, $\rho_n(p)=\mathbf P_p(GN>n)$. Then $b_n(f;p)\le C\rho_n(p)$ for all $n$, and for all $p\in[0,1]$ if $\gamma<1$; for all $p\in J=[a,1-a]$ (with $C$ depending on $a$) if $\gamma\ge1$.

*Proof.* $f=\sum_{m\le n}h_m+r_n$, $h_m(x)=\mathbf P_x(\text{output }1,N=m)$, $0\le r_n\le R_n$. By (F2) with $N=m$, $N'=n$, the function $h_m$ has on $[p-\Delta_n(p),p+\Delta_n(p)]$ an approximation of degree $\le q$ with error at most $C(\frac mn)^{(q+1)/2}\sup R_{m/2}$, the supremum over $\lvert x-p\rvert\le12\Delta_m(p)$. By Lemma 1 this is $\le C(\frac mn)^{(q+1)/2}\rho_m(p)\le C(\frac mn)^{(q+1)/2-\gamma}\rho_n(p)$. Sum over $m\in\mathbb D$, $m\le n$. On the interval $r_n\le C\rho_n(p)$. $\square$

### 5.4 Height times

Let $M$ be an inert family with constants $\gamma,C$. Going from $p$ to $y$ in steps of $\vartheta$-length $n^{-1/2}$, (M2) gives
$$M_n(y)\le C^{1+\sqrt n\lvert\vartheta(y)-\vartheta(p)\rvert}M_n(p)\qquad(p,y\in[0,1]).\tag{5.2}$$
Put $C_3=C^4$. For $u\in(0,1]$ and $\lambda\in\mathbb D$ let
$$T_u=\lambda\cdot\min\{k\in\mathbb D:\ C_3M_k(X_{\lambda k})<u\}.$$
This is a stopping time with values in $\lambda\mathbb D$, finite a.s. for every $p$ by (5.2), (H) and $M_k(p)\to0$.

**Lemma 3.** For every $\varepsilon\in(0,1)$ there is $\lambda_0\le C'\log(2/\varepsilon)$, $C'=C'(C)$, such that for $\lambda\ge\lambda_0$, all $u$, $p\in[0,1]$ and $m\in\mathbb D$ with $M_m(p)\ge u$: $\ \mathbf P_p(T_u\le\lambda m)\le\varepsilon$.

*Proof.* If $p\in\{0,1\}$, then $X_n=p$ and $C_3M_k(p)\ge u$ for $k\le m$; so let $0<p<1$. For $k\le m$ let $\mathcal P_k=\{p'\in[0,1]:C_3M_k(p')<u\}$, $\mathcal F_k=\{X_{\lambda k}\in\mathcal P_k\}$, $d_k=\inf\{kD(p'\Vert p):p'\in\mathcal P_k\}$, $\theta_k=M_k(p)/u\ge1$. $\theta_k$ is nonincreasing in $k$. By (G4), $\mathbf P_p(\mathcal F_k)\le2e^{-\lambda d_k}$.

Let $p'\in\mathcal P_k$, $s=\sqrt k\lvert\vartheta(p')-\vartheta(p)\rvert$, $\mathfrak d=kD(p'\Vert p)\ge s^2$. (i) By (5.2), $C^{1+s}>C_3\theta_k$, so $s>3+\log_C\theta_k$. (ii) Let $j\in\mathbb D$ be maximal with $j\le4k/s^2$; it exists since $\lvert\vartheta(p')-\vartheta(p)\rvert\le\frac\pi2<2$, and $2k/s^2<j<k$ since $s\ge3$. Then $\lvert\vartheta(p')-\vartheta(p)\rvert\le2j^{-1/2}$, and (M3) gives $M_j(p)\le CM_k(p')+e^{C(1+\mathfrak d)}(M_j(p)-M_k(p))$. Here $CM_k(p')<Cu/C_3\le\frac18M_j(p)$. Hence $1-M_k(p)/M_j(p)\ge\frac12e^{-C(1+\mathfrak d)}$. With $\delta_i=\log(M_i(p)/M_{2i}(p))\ge0$ this gives $\sum_{j\le i<k}\delta_i\ge\frac12e^{-C(1+\mathfrak d)}$. Choose $p'$ with $\mathfrak d\le2d_k$; then $j>2k/s^2\ge k/d_k$. So, if $\mathcal P_k\ne\emptyset$,
$$d_k\ge(3+\log_C\theta_k)^2,\qquad\sum_{k/d_k<i<k}\delta_i\ge\tfrac12e^{-C(1+2d_k)}.\tag{5.3}$$
Let $K_l=\{k\le m:2^l\le\theta_k<2^{l+1}\}$, $l\ge0$, an interval of $\mathbb D$, $\kappa_l=\min K_l$, $\sigma_l=(3+l\log_C2)^2$; so $d_k\ge\sigma_l$ for $k\in K_l$. Let $\lambda\ge12C$.

*Case 1: $k/d_k<\kappa_l$.* Then $\mathbf P_p(\mathcal F_k)\le2e^{-\lambda\sigma_l/2}e^{-\lambda k/(2\kappa_l)}$; the sum over these $k\in K_l$ is at most $2e^{-\lambda\sigma_l/2}$.

*Case 2: $k/d_k\ge\kappa_l$.* Then all $i$ in (5.3) satisfy $i,2i\in K_l$, and, as $C(1+2d_k)\le3Cd_k\le\frac14\lambda d_k$,
$$\mathbf P_p(\mathcal F_k)\le2e^{-\lambda d_k}\cdot2e^{\lambda d_k/4}\sum_i\delta_i\le4e^{-\lambda\sigma_l/2}\sum_{i<k;\ i,2i\in K_l}\delta_i\,e^{-\lambda k/(4i)},$$
because $d_k>k/i$. Sum over $k$: $\sum_{r\ge1}e^{-\lambda2^r/4}\le1$, and $\sum_{i,2i\in K_l}\delta_i\le\log2$. So these $k$ contribute at most $4e^{-\lambda\sigma_l/2}$.

Hence $\mathbf P_p(T_u\le\lambda m)\le\sum_{k\le m}\mathbf P_p(\mathcal F_k)\le6\sum_{l\ge0}e^{-\lambda(3+l\log_C2)^2/2}\le\varepsilon$ for $\lambda\ge\lambda_0$. $\square$

*Remark.* If $U$ is uniform on $(0,1)$ and independent, then $\mathbf P_p(T_U>\lambda m)\ge(1-\varepsilon)M_m(p)$ by Lemma 3, and Lemma 4(a) gives an upper bound of the same order. So inert families are, up to constants and a shift in time, exactly the survival functions of stopping times.

**Lemma 4.** Let $\lambda,k\in\mathbb D$, $p\in[0,1]$, and let $\sup_y$ be the supremum over $\{y\in[0,1]:\lvert\vartheta(y)-\vartheta(p)\rvert\le k^{-1/2}\}$.

(a) If $B\ge2$ and $u_j=u_0B^{-j}$, then $\sum_{j\ge0}B^{-j}\sup_y\mathbf P_y(T_{u_j}>\lambda k)\le\frac{C_5}{u_0}M_k(p)$.

(b) If $B\ge B_0(C)$, $C_3M_k(p)\le B^{1/2}u$, $d\ge1$ is an integer and $B^du\le1$, then $\sup_y\mathbf P_y(T_{B^du}>\lambda k)\le B^{-11d}$.

*Proof.* On $\{T_w>\lambda k\}$ we have $w\le C_3M_k(X_{\lambda k})\le C_3C^{2+\xi}M_k(p)$, where $\xi=\sqrt k\lvert\vartheta(X_{\lambda k})-\vartheta(y)\rvert$ and $\mathbf P_y(\xi\ge t)\le2e^{-\lambda t^2}\le2e^{-t^2}$. (a) With $H=C_3C^2M_k(p)$ the supremum is at most $\min\{1,2\exp(-(\log_C(u_j/H))_+^2)\}$. Multiply by $u_j$ and sum over the geometric sequence $u_j$: the result is at most $CH$, that is, at most $C_5M_k(p)$; divide by $u_0$. (b) $C^{2+\xi}\ge B^{d-1/2}$, so $\xi\ge\frac d4\log_CB$ if $\log_CB\ge8$, and $2\exp(-\frac{d^2}{16}(\log_CB)^2)\le B^{-11d}$ for large $B$. $\square$

### 5.5 Bernstein operators

$\mathcal B_Nh(x)=\mathbf E_xh(X_N)$ for bounded Borel $h$ on $[0,1]$; $V_N=\sum_{l<\nu}(I-\mathcal B_N)^l$. Then $\mathcal B_NV_N=I-(I-\mathcal B_N)^\nu$ and $\lvert V_Nh\rvert\le2^\nu\sup\lvert h\rvert$.

**Lemma 5.** Let $p\in[0,1]$, $m'\in\mathbb N$, $m'\ge2$, $r=\Delta_{m'}(p)$, $\mathcal I=[0,1]\cap[p-r,p+r]$, $\lvert h\rvert\le1$ on $[0,1]$, $Q$ a polynomial of degree $\le q'$, $\lvert h-Q\rvert\le e\le1$ on $\mathcal I$, $N\ge\tau m'$, $\tau\ge1$. Then $\lvert(I-\mathcal B_N)^\nu h(p)\rvert\le C(e+\tau^{-\nu})$, $C=C(q',\nu)$.

*Proof.* $r\le\frac12$, so $\mathcal I$ has length at least $r$. On polynomials of degree $\le q'$ let $\|Q\|=\sup_{\mathcal I}\lvert Q\rvert$. For $x\in\mathcal I$, $\mathcal B_NQ(x)-Q(x)=\sum_{l=2}^{q'}\frac{Q^{(l)}(x)}{l!}\mathbf E_x(X_N-x)^l$; the term $l=1$ vanishes. Here $\lvert Q^{(l)}(x)\rvert\le Cr^{-l}\|Q\|$ (Markov) and $\mathbf E_x\lvert X_N-x\rvert^l\le C\Delta_N(x)^l$ (Rosenthal). From $x(1-x)\le p(1-p)+r$, $\frac1{m'}\le r$ and $N\ge\tau m'$ we get $\Delta_N(x)\le2\tau^{-1/2}r$. So $\|(I-\mathcal B_N)Q\|\le C\tau^{-1}\|Q\|$; $\mathcal B_N$ maps polynomials of degree $\le q'$ to such polynomials; hence $\|(I-\mathcal B_N)^\nu Q\|\le C\tau^{-\nu}$.

The function $g=h-Q$ is at most $e$ on $\mathcal I$ and at most $C(\lvert x-p\rvert/r)^{q'}$ on $[0,1]\setminus\mathcal I$. $\mathcal B_N^lg(p)=\mathbf Eg(Y_l)$ with $Y_0=p$ and $Y_{i+1}$ the mean of $N$ tosses of bias $Y_i$. By (H), $\mathbf P(\lvert\vartheta(Y_l)-\vartheta(p)\rvert\ge s)\le2le^{-Ns^2/l^2}$. By (G1), $\lvert x-p\rvert>tr$ with $t\ge1$ implies $\lvert\vartheta(x)-\vartheta(p)\rvert\ge c\sqrt{t/m'}$. So $\mathbf P(\lvert Y_l-p\rvert>tr)\le Ce^{-c\tau t}$ and $\lvert\mathcal B_N^lg(p)\rvert\le e+Ce^{-c\tau}$. $\square$

### 5.6 The construction

**Theorem 1.** Let $f:[0,1]\to(0,1)$ be continuous and let $M$ be an inert family with $b_n(f;p)\le C_0M_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$. Then $f$ has an exact factory on $[0,1]$, and there is $C_*$ with $\mathbf P_p(N>C_*n)\le C_*M_n(p)$ for all $n\in\mathbb D$, $p\in[0,1]$.

*Idea.* Expand $f-\frac12$ not in frequencies but in heights $A_i=AB^{-i}$. At height $i$ the algorithm runs until the local error of $f$ near $X_n$ is below $A_i$; then it takes a fresh sample that is $K$ times larger and uses an almost unbiased estimate of the part $g_i$ of $f$ that is still missing. What is left is at most $A_{i+1}$. The height $i$ is used with probability $\asymp B^{-i}$, so the output is a legitimate coin.

*Proof.* Let $\nu=\lceil4\gamma\rceil$, $q'=\max\{q,\lceil16\gamma\rceil\}$; $b'_n$ denotes the local approximation numbers for the degree $q'$; $b'_n\le b_n$. *Structural constants* depend only on $\gamma$, $q'$ and the constant of $M$; in this proof $C,C_{10}$ are structural. The parameters are chosen in this order: $B$ (large, structural); $\varepsilon=1/(4C_{10}B)$; $\lambda\in\mathbb D$ with $\lambda_0(\varepsilon)\le\lambda\le C\log B$ (Lemma 3); $K\in\mathbb D$ minimal such that $\tau:=K\lambda\ge\max\{c_*,(4C_{10}B)^{1/\nu}\}$, where $c_*$ is an absolute constant that is fixed in Step 4; finally $\kappa\in(0,1]$ small, depending also on $f$. For large $B$ we have $\lambda\le B^{1/\nu}$, hence $\tau\le CB^{1/\nu}$.

*Step 1.* $\theta=2\sup\lvert f-\frac12\rvert<1$, $A=\frac{1-\theta}{8\cdot2^\nu}$, $\varphi=f-\frac12$. Choose $n_*$ such that $g_0:=\varphi-\mathcal B_{n_*}\varphi$ satisfies $\lvert g_0\rvert\le A$. $\mathcal B_{n_*}\varphi$ is a polynomial, so its local approximation numbers of degree $q'$ are $O(\Delta_n(p)^{q'+1})=O(n^{-\gamma})$, and $n^{-\gamma}\le CM_n(p)$ by (M1). Hence $b'_n(g_0;p)\le C_fM_n(p)$ for all $n,p$, with $C_f$ depending on $f$.

*Step 2 (stage $i$).* Let $A_i=AB^{-i}$, $u_i=\kappa A_i$, $T^{(i)}=T_{u_i}$. Given a Borel function $g_i$ with $\lvert g_i\rvert\le A_i$ on $[0,1]$, *procedure $i$* is: run until time $n=T^{(i)}$; toss $Kn$ further coins, with mean $X'$; put $\Psi_i=(V_{Kn}g_i)(X')$. Then $\lvert\Psi_i\rvert\le2^\nu A_i$. The fresh tosses are independent of the past, so $\mathbf E_p[\Psi_i\mid T^{(i)}=n]=\mathcal B_{Kn}V_{Kn}g_i(p)$ and
$$g_{i+1}(p):=g_i(p)-\mathbf E_p\Psi_i=\sum_{n\in\lambda\mathbb D}\mathbf P_p(T^{(i)}=n)\,(I-\mathcal B_{Kn})^\nu g_i(p).\tag{5.4}$$

*Step 3 (induction).* **Claim: $\lvert g_i\rvert\le A_i$ on $[0,1]$ for all $i\ge0$.** Suppose this for $0,\dots,i$. Fix $p$. Let $m\in\mathbb D$ be maximal with $M_m(p)\ge u_i$; it exists for small $\kappa$, since $M_1\ge1/C$. So
$$M_m(p)\ge u_i>M_{2m}(p).\tag{5.5}$$
Let $r=\Delta_{2m}(p)$ and $e_i=b'_{2m}(g_i;p)/A_i\le1$. In (5.4) the terms with $n\le\lambda m$ contribute at most $2^\nu A_i\,\mathbf P_p(T^{(i)}\le\lambda m)\le2^\nu A_i\varepsilon$, by (5.5) and Lemma 3. For $n\ge2\lambda m$ we have $Kn\ge\tau\cdot2m$, and Lemma 5 with $m'=2m$ gives $\lvert(I-\mathcal B_{Kn})^\nu g_i(p)\rvert\le CA_i(e_i+\tau^{-\nu})$. So with a structural constant $C_{10}$
$$\lvert g_{i+1}(p)\rvert\le C_{10}A_i\bigl(\varepsilon+e_i+\tau^{-\nu}\bigr)\le A_i\Bigl(\frac1{4B}+C_{10}e_i+\frac1{4B}\Bigr).$$
It remains to show $e_i\le1/(4C_{10}B)$.

*Step 4 (the remaining function is smooth at the scale $\Delta_{2m}(p)$).* Let $k_*\in\mathbb D$ be the largest $k\le m$ with $C_3M_k(p)\ge B^{1/2}u_i$; for small $\kappa$ it exists ($M_1\ge1/C$). By (M1) and (5.5), $B^{1/2}u_i/C_3\le M_{k_*}(p)\le(2m/k_*)^\gamma M_{2m}(p)<(2m/k_*)^\gamma u_i$, so
$$\frac{k_*}m<2\bigl(C_3B^{-1/2}\bigr)^{1/\gamma}.\tag{5.6}$$
Since $\tau\le CB^{1/\nu}\le CB^{1/(4\gamma)}$, for large $B$ we have $4\tau k_*\le m$. Let $k'$ be the smallest $k\in\mathbb D$ with $\tau k>m$. Then $k'>4k_*$, in particular $k'\ge2$, and $k'\le2m/\tau$ by minimality.

$g_i=g_0-\sum_{j<i}\mathbf E_\cdot\Psi_j$. The first term contributes to $e_i$ at most $C_fM_{2m}(p)/A_i\le C_f\kappa$. Let $j<i$. $\mathbf E_x\Psi_j=\sum_{n\in\lambda\mathbb D}\mathbf E_x[1_{T^{(j)}=n}\Psi_j]$; the $n$-th term depends on at most $2Kn$ tosses, and $\lvert\Psi_j\rvert\le CA_j$. If $Kn\le m$, apply (F2) (degree $q'$) with $N=2Kn$, $N'=2m$. The terms with $Kn>m$ are approximated by $0$. Write $n=\lambda k$, $k\in\mathbb D$, so that $Kn=\tau k$. We get
$$e_iA_i\le C_f\kappa A_i+C\sum_{k:\,\tau k\le m}\Bigl(\frac{\tau k}m\Bigr)^{\frac{q'+1}2}\Pi_k+C\,\Pi_{k'},\qquad\Pi_k=\sum_{j<i}A_j\sup_y\mathbf P_y(T^{(j)}\ge\lambda k),\tag{5.7}$$
where the supremum is over $\lvert y-p\rvert\le12\Delta_{2\tau k}(p)$ if $\tau k\le m$, and over $\lvert y-p\rvert\le\Delta_{2m}(p)\le\Delta_{\tau k'}(p)$ if $k=k'$. By (G1), if the absolute constant $c_*\le\tau$ is large enough, in all cases $\lvert\vartheta(y)-\vartheta(p)\rvert\le(k/2)^{-1/2}$, so that Lemma 4 can be used with $k/2$ in place of $k$ when $k\ge2$.

*The terms $k\le2k_*$.* For $k\ge2$, $T^{(j)}\ge\lambda k$ implies $T^{(j)}>\lambda k/2$. By Lemma 4(a) (with $k/2$ and $u_0=\kappa A$), (M1) and (5.5), $\Pi_k\le\frac C\kappa M_{k/2}(p)\le\frac C\kappa\bigl(\frac{4m}k\bigr)^\gamma u_i=C\bigl(\frac{4m}k\bigr)^\gamma A_i$. For $k=1$ the same bound holds, because $\Pi_1\le2A\le\frac C\kappa M_1(p)$. As $\frac{q'+1}2>\gamma$, by (5.6) these terms of (5.7) sum up to at most
$$CA_i\,\tau^{\frac{q'+1}2}\Bigl(\frac{k_*}m\Bigr)^{\frac{q'+1}2-\gamma}\le CA_i\,B^{\frac{q'+1}{2\nu}-\frac1{2\gamma}\left(\frac{q'+1}2-\gamma\right)}\le CA_i\,B^{-\frac{q'+1}{8\gamma}+\frac12}\le CA_iB^{-3/2},$$
since $\nu\ge4\gamma$ and $q'+1\ge16\gamma$.

*The terms $k\ge4k_*$ (also $k=k'$).* Here $k_*<k/2\le m$, so, by the choice of $k_*$, $C_3M_{k/2}(p)<B^{1/2}u_i$. For $j<i$ we have $u_j=B^du_i$ with $d=i-j\ge1$, and Lemma 4(b) (with $k/2$) gives $\Pi_k\le\sum_{d\ge1}A_iB^d\,B^{-11d}\le2A_iB^{-10}$. Since $\sum_{\tau k\le m}(\tau k/m)^{(q'+1)/2}\le C$, these terms contribute at most $CA_iB^{-10}$ to (5.7).

Altogether $e_i\le C_f\kappa+C(B^{-3/2}+B^{-10})$. Fix $B$ so large that the second summand is $\le1/(8C_{10}B)$ and that the finitely many conditions "for large $B$" above hold; then $\kappa$ so small that the first one is $\le1/(8C_{10}B)$ and that the conditions "for small $\kappa$" hold. This proves the claim.

*Step 5 (the factory).* By the claim $f-\frac12=\mathcal B_{n_*}\varphi+\sum_{i\ge0}\mathbf E_\cdot\Psi_i$ uniformly on $[0,1]$. Let $w_*=\frac{1+\theta}2$, $w_i=\frac{1-\theta}2(1-\frac1B)B^{-i}$; these numbers sum to $1$. With probability $w_*$ toss $n_*$ coins and output $1$ with conditional probability $\frac12+\varphi(X_{n_*})/w_*$; with probability $w_i$ run procedure $i$ and output $1$ with conditional probability $\frac12+\Psi_i/w_i$. These are numbers in $[0,1]$: $\lvert\varphi\rvert/w_*\le\frac\theta{1+\theta}<\frac12$, and $\lvert\Psi_i\rvert/w_i\le2^\nu A\cdot\frac4{1-\theta}=\frac12$. The probability of the output $1$ is $\frac12+\mathcal B_{n_*}\varphi(p)+\sum_i\mathbf E_p\Psi_i=f(p)$ for every $p\in[0,1]$.

*Step 6 (the cost).* Procedure $i$ uses $(K+1)T^{(i)}$ tosses. By Lemma 4(a), for $k\in\mathbb D$,
$$\mathbf P_p\bigl(N>(K+1)\lambda k\bigr)\le1_{\{n_*>k\}}+\sum_iB^{-i}\,\mathbf P_p(T_{u_i}>\lambda k)\le1_{\{n_*>k\}}+\frac{C}{\kappa A}M_k(p)\le C_*M_k(p).\qquad\square$$

### 5.7 Proof of Theorem A and of the corollaries

*(a)* Theorem 1 gives $\mathbf E_pN^\alpha\le C(1+\sum_nn^\alpha M_n(p))$. The remark on paired tosses (Section 2) transfers this to the model of the source.

*(b)* Let $\alpha<1$ and $\gamma\in(\alpha,\min\{1,\frac{q+1}2\})$. (1)$\Rightarrow$(3): $T=GN$, by Lemma 2. (3)$\Rightarrow$(2): let $\rho_n(p)=\mathbf P_p(GT>n)$; it is an inert family by Lemma 1(i), $b_n(f;p)\le C\mathbf P_p(T>n)\le C\rho_n(p)$, and $\sum_nn^\alpha\rho_n(p)\le C(1+\mathbf E_pT^\alpha)$. (2)$\Rightarrow$(1) is (a).

*(c)* We may assume $\beta\le q+1$. Let $\gamma\in(\alpha,\beta/2)$, and let $f\in C^\beta$ on $[0,2a]$ and $[1-2a,1]$, $J=[a,1-a]$. If $p\notin J$ and $n^{-1/2}\le a$, Taylor's formula gives $b_n(f;p)\le C\Delta_n(p)^\beta\le Cn^{-\gamma}$; for $n^{-1/2}>a$ this is trivial. (E) (1)$\Rightarrow$(3): $T=GN$; for $p\in J$ use Lemma 2, for $p\notin J$ use (E) and $n^{-\gamma}\le C\mathbf P(G>n)$. (3)$\Rightarrow$(2): $M_n(p)=\mathbf P_{\pi p}(GT>n)$ is an inert family by Lemma 1(ii); it dominates $b_n(f;p)$, by (3) for $p\in J$ and by (E) for $p\notin J$; and $\sum_nn^\alpha M_n(p)\le C(1+\mathbf E_{\pi p}T^\alpha)$. $\square$

*Corollary 1.* By (1)$\Rightarrow$(3) for $f_2$ there is $T$ with $b_n(f_1;p)\le Cb_n(f_2;p)\le C'\mathbf P_p(T>n)$. Use (3)$\Rightarrow$(1) for $f_1$. (Different degrees $q_1,q_2$ with $q_i+1>2\alpha$ are allowed.) $\square$

*Corollary 2.* Write $\varpi(x)=\sqrt{\log(4+\log_2x)}\ge1$. Let $U$ be uniform on $(0,1)$, independent of the tosses, $\lambda\in\mathbb D$ large, and $T=\lambda\min\{k\in\mathbb D:U>W_k(X_{\lambda k})\}$. If $b_m(f;y)=b$, then $W_k(p')\ge b$ for $k\le m$ and $\lvert\vartheta(p')-\vartheta(y)\rvert\le\varpi(m/k)k^{-1/2}$. By (H) $\mathbf P_y(T>m)\ge\mathbf P_y(T>\lambda m)\ge b\bigl(1-\sum_{i\ge0}2(4+i)^{-\lambda}\bigr)\ge\frac b2$. So $b_n(f;p)\le2\,\mathbf P_p(T>n)$. For the cost let $s=\sqrt k\lvert\vartheta(p')-\vartheta(p)\rvert$; if $j\in\mathbb D$ and $j\le k/(1+s)^2$, then $W_k(p')\le W_j(p)$, because $(\varpi(m/k)+s)k^{-1/2}\le\varpi(m/k)j^{-1/2}\le\varpi(m/j)j^{-1/2}$. With $W_x=1$ for $x<1$ and (H),
$$\sum_kk^\alpha\mathbf P_p(T>\lambda k)\le\sum_kk^\alpha\sum_{i\ge0}2e^{-\lambda(2^i-1)^2}W_{k4^{-i-1}}(p)\le C\Bigl(1+\sum_jj^\alpha W_j(p)\Bigr).$$
So (3) holds. $\square$

### 5.8 What this settles and what it does not

- *Settled, if the proof stands:* the question of the source for $0<\alpha<1$, in the uniform and in the pointwise version, for all continuous $f:[0,1]\to(0,1)$, with the boundary effects; and for $\alpha\ge1$ for all $f$ that are slightly smooth near the two end points ($C^\beta$, $\beta>2\alpha$; for example constant there). The criterion is a condition on the local approximation numbers of $f$. It contains the existence of a majorant with two explicit inequalities. This is natural in view of Theorem 2.5 of the preprint, and it can be checked in examples (Corollary 2).
- *Consistency.* The cusp $\frac12+c\lvert x-\frac12\rvert^{2\alpha}$, $\alpha\notin\mathbb N$, has $n^\alpha b_n(f;\frac12)\asymp1$, so (2) fails. The function of Theorem 2.5 has bounded sums $\sum n^\alpha b_n$ and no factory, so by (a) no inert majorant of its numbers $b_n$ has bounded sums; (M3) is the general form of the mechanism of Lemma 2.6. For $\alpha\ge1$, $\alpha\notin\mathbb N$, the function $\frac12+\frac14p^\alpha$ of Theorem 2.2 has a factory with bounded $\alpha$-th moment, but $n^\alpha b_n(f;0)$ is a positive constant, so (2) and (3) fail. This does not contradict (c), since $p^\alpha$ is not of class $C^\beta$, $\beta>2\alpha$, near $0$; it shows that some condition at the end points is needed in (c).
- *Open:* $\alpha\ge1$ and functions that are rough at an end point (there the numbers $b_n(f;p)$ with $np(1-p)<1$ are not necessary, and (M2) is too strong); a formula for the smallest inert majorant.
- *Where the preprint helped.* Theorem 2.1 (likelihood ratios), the circle estimate and the first-head decomposition of Proposition 2.4 are used here in modified form, and Lemma 2.6 suggested (M3).
- *Numerical controls:* Section 6. They are no part of the proof.

## 6. Numerical control (not used as an argument)

*The preprint.* Theorem 1.1: for 60 random data sets ($N\le8$, up to 4 biases, $s\in\{0.4,1,1.7,3\}$) the recursion (1) agrees with the minimum of the linear program over all rules ($8\cdot10^{-8}$), and the minimal budget of the primal program equals the functional (3) at the multipliers ($6\cdot10^{-15}$). Theorem 2.2: for $\alpha=\frac32$ the bound for $\mathbf E_pT^{3/2}$ stays below $2.3$ for $p$ from $0.3$ to $10^{-4}$; for integer $\alpha$ the function $F(t)/t^d$ oscillates between $0.4973$ and $0.5027$, so it is not constant.

*Section 5.* All laws are exact binomial laws.

1. *Lemma 1.* Smallest $C$ in (M2), (M3) for $\rho_n$ and adversarial stopping rules (tubes of constant and of $\sqrt{\log\log}$ width, one-sided killing, sudden stops; near $0$: stop at the first or second head, stop if no head has come), with $5,7,9,11$ dyadic scales: it stays bounded, at most $3.8$ in the interior ($\gamma=1$) and at most $7.0$ near the end point ($\gamma=0.7$).
2. *Lemma 3.* $\sup_{p,u}\mathbf P_p(T_u\le\lambda m)$ for five families $\rho_n$ with $5,7,9$ scales and the constant $2$ in place of $C_3$: at most $0.033$ for $\lambda=2$, at most $0.0031$ for $\lambda=4$, no growth with the number of scales. A control family that satisfies (M1), (M2) and violates (M3) shows growth ($0.57,\,0.61,\,0.64$ for $\lambda=2$).
3. *Theorem 1.* Two consecutive stages for $f(x)=0.35+0.25x^{0.6}+0.12\lvert x-0.3\rvert^{1.2}$ on $[0,1]$, $\nu=2$, $\lambda=2$, $K=4$: $\sup\lvert g_i\rvert=0.0099\to0.00041\to0.000022$, of the same order near $0$, near $0.3$ and elsewhere, while the stopping scale varies in space by a factor $8$ (stage 0) and $16$ (stage 1). This tests the mechanism, not the constants.

## 7. Provenance and reception

Unrefereed preprint, one author. The record says that the text was primarily produced with automated tools, that the author checked and understood the statements and results, that "this declaration does not extend to every step of the proofs", and that independent review is pending. No objection, comment or review was found on 22 December 2026 (web search; the server; an index of preprints with a discussion page, empty). An online encyclopedia mentions the result in one paragraph.

## 8. Proposed text for the sheet

For "Previous results" (it replaces the item "Claimed solution"; status PARTIALLY SOLVED (preprint)):

> *Dual characterization; failure of the natural local condition (unrefereed preprint, read completely by this project, no gap found).* C. D. Long [Lon] (12 December 2026; automated assistance disclosed by the author). Theorem 1.1 characterizes the attainable budgets $b(p)\ge\mathbf E_pN^\alpha$ by inequalities on finitely many target values. It is the linear programming dual of the definition (compare Le Cam [LeC]); it contains no condition on the smoothness of $f$ and decides none of the examples below. So it does not answer the question of [HNP], which asks for a criterion on $f$. The preprint also proves: a finite moment at one point $p$ forces $\sum_nn^\alpha b_n(f;p)<\infty$ for the local approximation numbers on the scale $\Delta_n(p)$, so the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails (P) for every $\alpha\notin\mathbb N$ (Theorem 2.1); this local condition, uniformly in $p$, is not sufficient for (U), for any $\alpha$ (Theorem 2.5), and for $\alpha\ge1$ it is not necessary at the end points (Theorem 2.2); the orders of the numbers $E_k(f)$ do not decide (U) (last proposition). A criterion on $f$ is not known in the literature.

Bibliography:

- [Lon] C. D. Long, *Stopping-time moments of Bernoulli factories*, Hexagon preprint 2612.01357v1, 12 December 2026, https://hexagonmath.org/abs/2612.01357v1. Unrefereed.
- [LeC] L. Le Cam, *An extension of Wald's theory of statistical decision functions*, Ann. Math. Statist. 26 (1955), no. 1, 69–81.
- [HNP] O. Holtz, F. Nazarov, Y. Peres, *New coins from old, smoothly*, Constr. Approx. 33 (2011), no. 3, 331–363.

If Section 5 passes a hostile audit and a blind reconstruction, then N186 is solved by this project for $0<\alpha<1$, and for $\alpha\ge1$ up to the behaviour at the two end points; this belongs to "Our progress".
