Curated by Paata Ivanisvili

# Independent complete reading (reading B): C. D. Long, "Stopping-time moments of Bernoulli factories" (N186)

Started 22 December 2026, 02:05 PT. FIRST VERSION. Read before the verdict: the section "Statement" and the section "Previous results" of the sheet N186, the preprint, and Section 7 of Holtz–Nazarov–Peres. Not read: the section "Our progress" of the sheet, `deep_check_N186_A.md`, `sweep2_*`, `targets/` on this problem, the project's paper `factory-moments`. Disclosure: while working on another task (N020) I saw the first lines of one entry of `PROGRESS.md` on that paper; it says that the local condition fails in both directions by this preprint and that a slightly stronger condition, with an iterated logarithm, is sufficient.

## 1. Verdicts

| Question of the task | Answer |
|---|---|
| (1) Are all proofs complete and correct? | **Yes.** Every numbered statement of the preprint is proved: Theorem 1.1, Propositions 1.2, 2.3, 2.4, 2.7, 2.8, Theorems 2.1, 2.2, 2.5, Lemma 2.6, and the remark on "D1". VALID, no repair needed. (The converse in Proposition 2.3 is quoted from the project's manuscript and was not checked here.) |
| (2) Does Theorem 1.1 answer the question of the source? | **No. Referee verdict on Theorem 1.1: "reformulation".** It is the linear programming dual of the definition. **On the preprint as a whole: "partial answer"**: it proves that two natural smoothness criteria fail, and it has a sharp necessary condition; it gives no criterion. |
| (3) Can the characterization be made concrete? | See Section 5. |

**N186 is not solved by this preprint.** Recommended status: PARTIALLY SOLVED (preprint).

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

## 5. Can the criterion be made concrete? Yes, away from the end points

*Status of this section: my own theorem and proof, written on 22 December 2026, 02:35–03:20 PT. Nobody else has read it. It needs a hostile audit before it is used anywhere.*

### 5.1 Statement

Let $\mathbb D=\{1,2,4,8,\dots\}$; all sums over $n$ are over $\mathbb D$. For a continuous function $f$ on an interval $J$ and $q\ge0$ let
$$b_n(f;p)=E_q\bigl(f;\,J\cap[p-n^{-1/2},p+n^{-1/2}]\bigr)$$
be the *local approximation numbers* (uniform approximation by polynomials of degree at most $q$).

**Definition.** Borel functions $M_n:J\to(0,1]$, $n\in\mathbb D$, form an *inert family* with constants $\gamma>0$, $C\ge2$ if for all $p,y\in J$ and $n\in\mathbb D$

- (M1) $M_{2n}(p)\le M_n(p)\le2^\gamma M_{2n}(p)$, $\;M_1(p)\ge1/C$, $\;\lim_nM_n(p)=0$;
- (M2) $M_n(y)\le C\,M_n(p)$ if $\lvert y-p\rvert\le n^{-1/2}$;
- (M3) $M_k(y)\le C\,M_n(p)+e^{Cn/k}\bigl(M_k(y)-M_n(y)\bigr)$ if $k\in\mathbb D$, $k\le n$, $\lvert y-p\rvert\le k^{-1/2}$.

(M3) says: at time $k$ the biases $p$ and $y$ cannot be distinguished; if between the times $k$ and $n$ less than the fraction $e^{-Cn/k}$ of the undecided mass at $y$ disappears, then at time $n$ there is still a comparable undecided mass at $p$.

**Theorem A.** Let $\alpha>0$, $q+1>2\alpha$, and let $f:[0,1]\to(0,1)$ be continuous, and of class $C^\beta$ with some $\beta>2\alpha$ near $0$ and near $1$. The following are equivalent.

1. $f$ has a factory with $\sup_p\mathbf E_pN^\alpha<\infty$.
2. There is an inert family $M$ on $[0,1]$ with $b_n(f;p)\le C\,M_n(p)$ for all $n,p$ and $\sup_p\sum_nn^\alpha M_n(p)<\infty$.
3. There is a randomized stopping time $T$ with $b_n(f;p)\le C\,\mathbf P_p(T>n)$ for all $n,p$ and $\sup_p\mathbf E_pT^\alpha<\infty$.

The same holds if "$\sup_p\dots<\infty$" is replaced by "$\dots<\infty$ for every $p\in[0,1]$" in all three statements.

**Corollary 1 (only the local approximation numbers matter).** Let $f_1,f_2$ be as in Theorem A and $b_n(f_1;p)\le C\,b_n(f_2;p)$ for all $n,p$. If $f_2$ has a factory with finite $\alpha$-th moments (uniformly, or at every $p$), then so has $f_1$.

**Corollary 2 (explicit sufficient condition).** Let $f$ be as in Theorem A and
$$W_n(p)=\sup\Bigl\{b_m(f;y):\ m\in\mathbb D,\ m\ge n,\ \lvert y-p\rvert\le n^{-1/2}\sqrt{\log(4+\log_2(m/n))}\Bigr\}.$$
If $\sup_p\sum_nn^\alpha W_n(p)<\infty$ (or $<\infty$ for every $p$), then $f$ has a factory with uniformly bounded (or everywhere finite) $\alpha$-th moments.

*Comment.* The sum $\sum_nn^\alpha b_n(f;p)$ is a Besov-type quantity. By Theorem 2.1 of the preprint it is necessarily finite, and by its Theorem 2.5 this is not enough. Corollary 2 shows that the distance between the necessary and the sufficient condition is only an iterated logarithm in the width of the window. Theorem A gives the exact condition: the numbers $b_n(f;p)$ must have an inert majorant with a finite sum. So the suspicion of the source is right in the interior in this sense: the property depends on $f$ only through the numbers $b_n(f;p)$; but it is not the finiteness of a norm of these numbers.

### 5.2 Tools

Fix $0<a<\frac12$, $J=[a,1-a]$, $v_a=a(1-a)$, and let $\pi$ be the nearest point projection $[0,1]\to J$. $X_n$ is the mean of the first $n$ tosses. Stopping times are randomized and have values in $\mathbb D\cup\{\infty\}$; rounding up to the next number of $\mathbb D$ changes $\mathbf E_pT^\alpha$ only by constants, and $\mathbf E_p(1+T)^\alpha\asymp1+\sum_nn^\alpha\mathbf P_p(T>n)$. The letter $C$ also denotes other constants that depend on $a,\gamma,q$ and the constant of the inert family only. Hoeffding: $\mathbf P_p(\lvert X_n-p\rvert\ge t)\le2e^{-2nt^2}$ for all $p\in[0,1]$. (H)

**(F1)** Let $p\in J$, $v=p(1-p)$, $y=p+h\in[0,1]$, $\Lambda=d\mathbf P_y/d\mathbf P_p$ on the first $n$ tosses. For every event $\mathcal E$ that is determined by these tosses and the auxiliary randomness, $\mathbf E_p[1_{\mathcal E}\Lambda^2]=(1+h^2/v)^n\,\mathbf P_z(\mathcal E)$ with $z=p+\frac{2h+(1-2p)h^2/v}{1+h^2/v}\in[0,1]$, and $\lvert z-p\rvert\le3\lvert h\rvert$ if $\lvert h\rvert\le v$. (One toss: $\frac{y^2}p+\frac{(1-y)^2}{1-p}=1+\frac{h^2}v$.)

**(F2)** Let $P(x)=\sum_k\pi_kx^k(1-x)^{N-k}$, $h(x)=\sum_kh_kx^k(1-x)^{N-k}$, $\lvert h_k\rvert\le\pi_k$, $p\in J$, and $P^*=\sup\{P(x):x\in[0,1],\lvert x-p\rvert\le12N^{-1/2}\}$. Then $\lvert h(z)\rvert\le C\,P^*$ for complex $\lvert z-p\rvert\le4N^{-1/2}$; hence for $N'\ge N$ there is a polynomial $Q$ of degree $\le q$ with $\lvert h-Q\rvert\le C(N/N')^{(q+1)/2}P^*$ on $[p-N'^{-1/2},p+N'^{-1/2}]$.

*Proof.* With $s=\lvert z\rvert+\lvert1-z\rvert$ we have $\lvert h(z)\rvert\le s^NP(\lvert z\rvert/s)$. On $\lvert z-p\rvert=\varrho=4N^{-1/2}$: $s\le1+\varrho^2/v_a$ if $\varrho\le v_a/2$ (expand the two moduli), and $s\le1+2\varrho$ always; so $s^N\le C$. Also $\bigl\lvert\lvert z\rvert/s-p\bigr\rvert\le\varrho+(s-1)\le3\varrho$. Use the maximum principle, and Cauchy's estimate for the Taylor polynomial at $p$. $\square$

**Lemma 1.** Let $T$ be a stopping time, finite a.s. for $p\in J$, $R_n(p)=\mathbf P_p(T>n)$, $R_x=1$ for $x<1$. Let $\gamma>0$, let $G$ be independent of everything, $\mathbf P(G=2^i)=(1-2^{-\gamma})2^{-\gamma i}$, $i\ge0$, and
$$\rho_n(p)=\mathbf P_p(GT>n)=(1-2^{-\gamma})\sum_{i\ge0}2^{-\gamma i}R_{n2^{-i}}(p).$$
Then (a) $(\rho_n)$ is an inert family on $J$ with constants $\gamma$ and $C=C(a,\gamma)$; (b) for every $A\ge1$: $\rho_n(y)\le C_A\,\rho_n(p)$ if $p\in J$, $y\in[0,1]$, $\lvert y-p\rvert\le An^{-1/2}$; (c) $R_n\le C\rho_n$, $\rho_n\ge(2n)^{-\gamma}$, and $\mathbf E_p(GT)^\alpha=\mathbf EG^\alpha\,\mathbf E_pT^\alpha$ with $\mathbf EG^\alpha<\infty$ for $\alpha<\gamma$.

*Proof.* (M1) and (c): $\rho_{2n}\ge(1-2^{-\gamma})\sum_{i\ge1}2^{-\gamma i}R_{n2^{1-i}}=2^{-\gamma}\rho_n$, and $\rho_1\ge\mathbf P(G>1)=2^{-\gamma}$.

(b) Let $\gamma'=2\gamma$ and let $\rho'_n$ be defined with $\gamma'$ in place of $\gamma$. Put $m_n=\sup\{R_n(y):y\in[0,1],\lvert y-p\rvert\le An^{-1/2}\}$. Let $n\ge n_A:=\max(16,(A/v_a)^2)$. By Cauchy–Schwarz and (F1) with $\mathcal E=\{T>n\}$, $R_n(y)\le e^{A^2/(2v_a)}(R_n(p)R_n(z))^{1/2}$, $\lvert z-p\rvert\le3An^{-1/2}\le A(n/16)^{-1/2}$, and $R_n(z)\le R_{n/16}(z)$. So $m_n\le C_0(R_n(p)\,m_{n/16})^{1/2}$. Iterate this $k$ times, where $k$ is minimal with $n16^{-k}<n_A$:
$$m_n\le C_0^2\prod_{i<k}R_{n16^{-i}}(p)^{2^{-i-1}}\le C\prod_{i<k}\bigl(16^{\gamma'i}\rho'_n(p)\bigr)^{2^{-i-1}}\le C\,\rho'_n(p)^{1-2^{-k}}\le C\,\rho'_n(p),$$
because $\rho'_n\ge(2n)^{-\gamma'}$ and $2^k\ge(n/n_A)^{1/4}$. For $n<n_A$ the bound $m_n\le C\rho'_n(p)$ is trivial. So for $\lvert y-p\rvert\le An^{-1/2}$ we get $R_{n2^{-i}}(y)\le C\rho'_{n2^{-i}}(p)$ for all $i$, and
$$\rho_n(y)\le C\sum_i2^{-\gamma i}\rho'_{n2^{-i}}(p)\le C\sum_{i,l}2^{-\gamma i-\gamma'l}R_{n2^{-i-l}}(p)\le C\sum_k2^{-\gamma k}R_{n2^{-k}}(p)=C\rho_n(p).$$
(M2) is (b) with $A=1$.

(M3) Let $\tilde T=GT$, $k\le n$, $\lvert p-y\rvert\le k^{-1/2}$, $\Lambda=d\mathbf P_p/d\mathbf P_y$ on the first $n$ tosses, $\mathcal E=\{\Lambda\le e^{\beta_0n/k}\}$. Since $\{\tilde T>k\}$ and $\{\tilde T>n\}$ are determined by the first $n$ tosses,
$$\rho_n(p)\ge\mathbf E_y[1_{\tilde T>k}1_{\mathcal E}\Lambda]-\mathbf E_y[1_{k<\tilde T\le n}1_{\mathcal E}\Lambda]\ge\rho_k(p)-\mathbf P_p(\tilde T>k,\mathcal E^c)-e^{\beta_0n/k}(\rho_k(y)-\rho_n(y)).$$
By (F1) (with $y$ in the role of $p$), $\mathbf P_p(\tilde T>k,\mathcal E^c)\le e^{-\beta_0n/k}\mathbf E_y[1_{\tilde T>k}\Lambda^2]\le e^{-\beta_0n/k}e^{n/(kv_a)}\rho_k(z)$, and $\rho_k(z)\le C\rho_k(y)\le C\rho_k(p)$ by (b) if $k\ge v_a^{-2}$, and by (c) if $k<v_a^{-2}$. (The event $\tilde T>k$ depends on the first $k$ tosses only; the other $n-k$ tosses contribute the factor $(1+h^2/v)^{n-k}$, which is included.) As $n/k\ge1$, for a suitable $\beta_0=\beta_0(a,\gamma)$ this is $\le\frac12\rho_k(p)$. So $\rho_n(p)\ge\frac12\rho_k(p)-e^{\beta_0n/k}(\rho_k(y)-\rho_n(y))$ and $\rho_k(p)\ge\rho_k(y)/C$. This is (M3). $\square$

**Lemma 2 (necessity).** Let $f$ have an exact factory on $J$ with $N$ tosses ($N\in\mathbb D$), $0<\gamma<\frac{q+1}2$, and $\rho_n(p)=\mathbf P_p(GN>n)$. Then $b_n(f;p)\le C\rho_n(p)$ for $p\in J$, $n\in\mathbb D$.

*Proof.* $f=\sum_{m\le n}h_m+r_n$ on $J$, $h_m(x)=\mathbf P_x(\text{output }1,N=m)$, $0\le r_n\le R_n$. By (F2) with $N=m$, $N'=n$, by (b) and (M1), $h_m$ has on $[p-n^{-1/2},p+n^{-1/2}]$ an approximation by a polynomial of degree $\le q$ with error at most $C(\frac mn)^{(q+1)/2}\sup R_{m/2}\le C(\frac mn)^{(q+1)/2}\rho_m(p)\le C(\frac mn)^{(q+1)/2-\gamma}\rho_n(p)$. Sum over $m$, and use $r_n\le C\rho_n(p)$ on the interval. $\square$

### 5.3 Height times

Let $M$ be an inert family on $J$ with constants $\gamma,C$. By (M2), going from $p$ to $y$ in steps of length $n^{-1/2}$,
$$M_n(y)\le C^{1+\sqrt n\lvert y-p\rvert}M_n(p)\qquad(p,y\in J).\tag{5.1}$$
Put $C_3=C^4$. For $u\in(0,1]$ and $\lambda\in\mathbb D$ let
$$T_u=\lambda\cdot\min\{k\in\mathbb D:\ C_3M_k(\pi X_{\lambda k})<u\}.$$
This is a stopping time with values in $\lambda\mathbb D$. For $p\in J$ it is finite a.s., by (5.1), (H) and $M_k(p)\to0$.

**Lemma 3.** For every $\varepsilon\in(0,1)$ there is $\lambda_0\le C'\log(2/\varepsilon)$, $C'=C'(C)$, such that for $\lambda\ge\lambda_0$, all $u$, $p\in J$ and $m\in\mathbb D$ with $M_m(p)\ge u$: $\ \mathbf P_p(T_u\le\lambda m)\le\varepsilon$.

*Proof.* For $k\le m$ let $\mathcal F_k=\{C_3M_k(\pi X_{\lambda k})<u\}$ and $\theta_k=M_k(p)/u\ge1$; $\theta_k$ is nonincreasing in $k$. Let $s_k$ be the infimum of $\sqrt k\lvert p'-p\rvert$ over all $p'\in J$ with $C_3M_k(p')<u$. As $\lvert\pi X-p\rvert\le\lvert X-p\rvert$, (H) gives $\mathbf P_p(\mathcal F_k)\le2e^{-2\lambda s_k^2}$.

Let $p'$ be such a point and $s=\sqrt k\lvert p'-p\rvert$. (i) By (5.1), $C^{1+s}>C_3\theta_k$, so $s>3+\log_C\theta_k$. (ii) Let $j\in\mathbb D$ be maximal with $j\le k/s^2$ (note $1\le s\le\sqrt k$). Then $k/j<2s^2$ and $\lvert p'-p\rvert\le j^{-1/2}$, and (M3) gives $M_j(p)\le CM_k(p')+e^{Ck/j}(M_j(p)-M_k(p))$. Here $CM_k(p')<Cu/C_3\le\frac18M_j(p)$. Hence $1-M_k(p)/M_j(p)\ge\frac12e^{-2Cs^2}$. With $\delta_i=\log(M_i(p)/M_{2i}(p))\ge0$ this gives $\sum_{j\le i<k}\delta_i\ge\frac12e^{-2Cs^2}$. Choosing $p'$ with $s\le\sqrt2s_k$ we get
$$s_k\ge3+\log_C\theta_k,\qquad\sum_{k/(4s_k^2)<i<k}\delta_i\ge\tfrac12e^{-4Cs_k^2}.\tag{5.2}$$
Let $K_l=\{k\le m:2^l\le\theta_k<2^{l+1}\}$, $l\ge0$, an interval of $\mathbb D$, $\kappa_l=\min K_l$, $\sigma_l=3+l\log_C2$; so $s_k\ge\sigma_l$ for $k\in K_l$. Let $\lambda\ge8C$.

*Case 1: $k/(4s_k^2)<\kappa_l$.* Then $\mathbf P_p(\mathcal F_k)\le2e^{-\lambda\sigma_l^2}e^{-\lambda k/(4\kappa_l)}$; the sum over these $k\in K_l$ is at most $2e^{-\lambda\sigma_l^2}$.

*Case 2: $k/(4s_k^2)\ge\kappa_l$.* Then all $i$ in (5.2) satisfy $i,2i\in K_l$, and
$$\mathbf P_p(\mathcal F_k)\le2e^{-2\lambda s_k^2}\cdot2e^{4Cs_k^2}\sum_i\delta_i\le4e^{-\lambda\sigma_l^2}\sum_{i<k;\ i,2i\in K_l}\delta_i\,e^{-\lambda k/(8i)},$$
because $2\lambda-4C\ge\frac32\lambda$ and $s_k^2>k/(4i)$. Sum over $k$: $\sum_{r\ge1}e^{-\lambda2^r/8}\le1$; and $\sum_{i,2i\in K_l}\delta_i\le\log2$. So these $k$ contribute at most $4e^{-\lambda\sigma_l^2}$.

Hence $\mathbf P_p(T_u\le\lambda m)\le\sum_{k\le m}\mathbf P_p(\mathcal F_k)\le6\sum_{l\ge0}e^{-\lambda(3+l\log_C2)^2}\le\varepsilon$ for $\lambda\ge\lambda_0$. $\square$

*Remark.* With $U$ uniform on $(0,1)$ and independent, Lemma 3 gives $\mathbf P_p(T_U>\lambda m)\ge(1-\varepsilon)M_m(p)$, and Lemma 4(a) gives an upper bound of the same order. So inert families are, up to constants and a shift in time, exactly the survival functions of stopping times.

**Lemma 4.** Let $\lambda\in\mathbb D$, $p\in J$.

(a) Let $B\ge2$, $u_j=u_0B^{-j}$, $k\in\mathbb D$. Then $\sum_{j\ge0}B^{-j}\sup\{\mathbf P_y(T_{u_j}>\lambda k):y\in[0,1],\lvert y-p\rvert\le k^{-1/2}\}\le\frac{C_5}{u_0}M_k(p)$.

(b) Let $B\ge B_0(C)$, $u>0$, $k_1\in\mathbb D$ with $C_3M_{k_1}(p)\le B^{1/2}u$, $l\ge0$, $d\ge1$ integers, $B^du\le1$, $y\in[0,1]$, $\lvert y-p\rvert\le(4^lk_1)^{-1/2}$. Then $\mathbf P_y(T_{B^du}>\lambda4^lk_1)\le B^{-11d(l+1)}$.

*Proof.* (a) On $\{T_{u_j}>\lambda k\}$ we have $u_j\le C_3M_k(\pi X_{\lambda k})\le C_3C^{2+\xi}M_k(p)$, $\xi=\sqrt k\lvert X_{\lambda k}-y\rvert$, $\mathbf P_y(\xi\ge t)\le2e^{-2t^2}$. With $H=C_3C^2M_k(p)$ the supremum is at most $\min\{1,2\exp(-2(\log_C(u_j/H))_+^2)\}$. Multiply by $u_j$ and sum over the geometric sequence $u_j$: at most $C_5H$.

(b) On this event $C_3M_{4^ik_1}(\pi X_{\lambda4^ik_1})\ge B^du$ for $0\le i\le l$. As $M_{4^ik_1}(p)\le M_{k_1}(p)\le B^{1/2}u/C_3$, (5.1) gives $D_i+2\ge(d-\frac12)\log_CB$ for $D_i=2^i\sqrt{k_1}\,\lvert X_{\lambda4^ik_1}-y\rvert$, so $D_i\ge\beta:=\frac d4\log_CB$ if $\log_CB\ge8$. From time $\lambda4^ik_1$ to $\lambda4^{i+1}k_1$ there are $3\lambda4^ik_1$ fresh tosses, so $D_{i+1}\le\frac12D_i+W_{i+1}$ with independent $W_i\ge0$, $W_0=D_0$, $\mathbf P(W_i\ge t)\le2e^{-2\lambda t^2}$. Hence $\sum_{i\le l}D_i\le2\sum_{i\le l}W_i$. Since $\mathbf Ee^{\lambda W_i^2}\le3$ and $\mu W\le\frac{\mu^2}{4\lambda}+\lambda W^2$, we have $\mathbf Ee^{\mu W_i}\le3e^{\mu^2/(4\lambda)}$. With $\mu=\lambda\beta$,
$$\mathbf P_y(D_i\ge\beta\ \forall i\le l)\le\mathbf P\Bigl(\sum_{i\le l}W_i\ge\tfrac{(l+1)\beta}2\Bigr)\le\bigl(3e^{-\lambda\beta^2/4}\bigr)^{l+1},$$
and $\frac14\beta^2=\frac{d^2}{64}(\log_CB)^2\ge12d\log B$ for $B\ge B_0(C)$. $\square$

### 5.4 Two operators

**Extension.** Let $q'\ge0$, $t_0=\min(a,1-2a)$, and let $c_0,\dots,c_{q'}$ be the solution of $\sum_jc_j(-2^{-j})^l=1$, $0\le l\le q'$. For bounded Borel $g:J\to\mathbb R$ let $\mathcal Eg=g$ on $J$, $\mathcal Eg(a-t)=\sum_jc_jg(a+2^{-j}t)$ for $0<t\le t_0$, symmetrically at $1-a$, and $\mathcal Eg=0$ elsewhere on $[0,1]$. Then $\lvert\mathcal Eg\rvert\le C_{\mathcal E}\sup_J\lvert g\rvert$. If $Q$ is a polynomial of degree $\le q'$, then $\sum_jc_jQ(a+2^{-j}t)=Q(a-t)$. Therefore, if $p\in J$, $r\le t_0$ and $\lvert g-Q\rvert\le e$ on $J\cap[p-r,p+r]$, then $\lvert\mathcal Eg-Q\rvert\le C_{\mathcal E}e$ on $[p-r,p+r]$ (for $a-t\ge p-r$ the points $a+2^{-j}t$ lie in $[a,p+r]$).

**Bernstein operators.** $\mathcal B_Nh(x)=\mathbf E_xh(X_N)$ for bounded $h$ on $[0,1]$; $V_N=\sum_{l<\nu}(I-\mathcal B_N)^l$. Then $\mathcal B_NV_N=I-(I-\mathcal B_N)^\nu$ and $\lvert V_Nh\rvert\le2^\nu\sup\lvert h\rvert$.

**Lemma 5.** Let $p\in J$, $r\le t_0$, $\lvert h\rvert\le1$ on $[0,1]$, $Q$ a polynomial of degree $\le q'$, $\lvert h-Q\rvert\le e\le1$ on $[p-r,p+r]$, $Nr^2\ge1$. Then $\lvert(I-\mathcal B_N)^\nu h(p)\rvert\le C\bigl(e+(Nr^2)^{-\nu}\bigr)$, $C=C(q',\nu)$.

*Proof.* On polynomials of degree $\le q'$ use the norm $\|Q\|=\sup_{[p-r,p+r]}\lvert Q\rvert$. $\mathcal B_N$ maps this space into itself, and $\mathcal B_NQ(x)-Q(x)=\sum_{l=2}^{q'}\frac{Q^{(l)}(x)}{l!}\mathbf E_x(X_N-x)^l$; the term $l=1$ vanishes. As $\lvert Q^{(l)}\rvert\le Cr^{-l}\|Q\|$ and $\mathbf E_x\lvert X_N-x\rvert^l\le CN^{-l/2}$, $\|(I-\mathcal B_N)Q\|\le C(Nr^2)^{-1}\|Q\|$. Iterating, $\|(I-\mathcal B_N)^\nu Q\|\le C(Nr^2)^{-\nu}$. The function $k=h-Q$ is $\le e$ on $[p-r,p+r]$ and $\le C(\lvert x-p\rvert/r)^{q'}$ outside. $\mathcal B_N^lk(p)=\mathbf Ek(Y_l)$, where $Y_0=p$ and $Y_{i+1}$ is the mean of $N$ tosses of bias $Y_i$; by (H) $\mathbf P(\lvert Y_l-p\rvert>tr)\le2le^{-2Nr^2t^2/l^2}$. So $\lvert\mathcal B_N^lk(p)\rvert\le e+Ce^{-cNr^2}$. $\square$

### 5.5 The construction

**Theorem 1.** Let $f:J\to(0,1)$ be continuous and let $M$ be an inert family on $J$ with $b_n(f;p)\le C_0M_n(p)$ for all $n\in\mathbb D$, $p\in J$. Then $f$ has an exact factory on $J$, and there is a constant $C_*$ with $\mathbf P_p(N>C_*n)\le C_*M_n(p)$ for all $n\in\mathbb D$, $p\in J$.

*Idea.* Expand $f-\frac12$ not in frequencies but in heights $A_i=AB^{-i}$. At height $i$ the algorithm runs until the local error of $f$ near $X_n$ is below $A_i$, then it takes a fresh sample that is $K$ times larger and uses an almost unbiased estimate of the remaining part $g_i$ of $f$. The error that is left is at most $A_{i+1}$. The height $i$ is used with probability $\asymp B^{-i}$, so the output is a legitimate coin.

*Proof.* Let $\nu=\lceil4\gamma\rceil$, $q'=\max\{q,\lceil16\gamma\rceil\}$; $b'_n$ denotes the local approximation numbers for the degree $q'$; $b'_n\le b_n$. *Structural constants* depend only on $a,\gamma,q'$ and the constant of $M$; $C$ denotes such constants. The parameters are chosen in this order: $B$ (large, structural); $\varepsilon=1/(4C_{10}B)$; $\lambda\in\mathbb D$ with $\lambda_0(\varepsilon)\le\lambda\le C\log B$ (Lemma 3); $K\in\mathbb D$ minimal such that $\tau:=K\lambda\ge\max\{36,(4C_{10}B)^{1/\nu}\}$; finally $\kappa\in(0,1]$ small, depending also on $f$. For large $B$ we have $\lambda\le B^{1/\nu}$, hence $\tau\le CB^{1/\nu}$.

*Step 1.* $\theta=2\sup_J\lvert f-\frac12\rvert<1$, $A=\frac{1-\theta}{8\cdot2^\nu C_{\mathcal E}}$, $\varphi(x)=f(\pi x)-\frac12$. Choose $n_*$ such that $g_0:=f-\frac12-\mathcal B_{n_*}\varphi$ satisfies $\lvert g_0\rvert\le A$ on $J$. $\mathcal B_{n_*}\varphi$ is a polynomial, so its local approximation numbers of degree $q'$ are $O(n^{-(q'+1)/2})=O(n^{-\gamma})$, and $n^{-\gamma}\le CM_n(p)$ by (M1). Hence $b'_n(g_0;p)\le C_fM_n(p)$ for all $n$ and $p$, with $C_f$ depending on $f$.

*Step 2 (stage $i$).* Let $A_i=AB^{-i}$, $u_i=\kappa A_i$, $T^{(i)}=T_{u_i}$. Given a Borel function $g_i$ on $J$ with $\lvert g_i\rvert\le A_i$, let $h_i=\mathcal Eg_i$. Procedure $i$: run until time $n=T^{(i)}$; toss $Kn$ further coins, with mean $X'$; put $\Psi_i=(V_{Kn}h_i)(X')$. Then $\lvert\Psi_i\rvert\le2^\nu C_{\mathcal E}A_i$. The fresh tosses are independent of the past, so $\mathbf E_p[\Psi_i\mid T^{(i)}=n]=\mathcal B_{Kn}V_{Kn}h_i(p)$ and
$$g_{i+1}(p):=g_i(p)-\mathbf E_p\Psi_i=\sum_{n\in\lambda\mathbb D}\mathbf P_p(T^{(i)}=n)\,(I-\mathcal B_{Kn})^\nu h_i(p),\qquad p\in J.\tag{5.3}$$

*Step 3 (induction).* **Claim: $\lvert g_i\rvert\le A_i$ on $J$ for all $i\ge0$.** Suppose this for $0,\dots,i$. Fix $p\in J$. Let $m\in\mathbb D$ be maximal with $M_m(p)\ge u_i$; it exists for small $\kappa$, since $M_1\ge1/C$. So
$$M_m(p)\ge u_i>M_{2m}(p).\tag{5.4}$$
By (M1) $(2m)^{-\gamma}/C\le M_{2m}(p)<\kappa A$, so $m$ is as large as we like if $\kappa$ is small. Let $r=(2m)^{-1/2}\le t_0$ and $e_i=E_{q'}(g_i;J\cap[p-r,p+r])/A_i\le1$. In (5.3) the terms with $n\le\lambda m$ contribute at most $C A_i\,\mathbf P_p(T^{(i)}\le\lambda m)\le CA_i\varepsilon$, by (5.4) and Lemma 3. For $n\ge2\lambda m$ we have $Kn\,r^2\ge K\lambda=\tau$, and Lemma 5, with the extension property, gives $\lvert(I-\mathcal B_{Kn})^\nu h_i(p)\rvert\le CA_i(e_i+\tau^{-\nu})$. So with a structural constant $C_{10}$
$$\lvert g_{i+1}(p)\rvert\le C_{10}A_i\bigl(\varepsilon+e_i+\tau^{-\nu}\bigr)\le A_i\Bigl(\frac1{4B}+C_{10}e_i+\frac1{4B}\Bigr).$$
It remains to show $e_i\le1/(4C_{10}B)$.

*Step 4 (the remaining function is smooth at the scale $r$).* On $J$, $g_i=g_0-\sum_{j<i}\mathbf E_\cdot\Psi_j$. The first term contributes to $e_i$ at most $b'_{2m}(g_0;p)/A_i\le C_fM_{2m}(p)/A_i\le C_f\kappa$.

Let $j<i$. $\mathbf E_x\Psi_j=\sum_{n\in\lambda\mathbb D}\mathbf E_x[1_{T^{(j)}=n}\Psi_j]$; the $n$-th term depends on at most $2Kn$ tosses, and $\lvert\Psi_j\rvert\le CA_j$. If $Kn\le m$, we apply (F2) (degree $q'$) with $N=2Kn$, $N'=2m$. The terms with $Kn>m$ are approximated by $0$. Write $n=\lambda k$, $k\in\mathbb D$. We get
$$e_iA_i\le C_f\kappa A_i+C\sum_{k:\,\tau k\le m}\Bigl(\frac{\tau k}m\Bigr)^{\frac{q'+1}2}\Pi_k+C\,\Pi_{k'},\qquad\Pi_k=\sum_{j<i}A_j\sup_y\mathbf P_y(T^{(j)}\ge\lambda k),\tag{5.5}$$
where $k'$ is the smallest $k\in\mathbb D$ with $\tau k>m$, and the supremum is over $\lvert y-p\rvert\le12(2\tau k)^{-1/2}$ for $\tau k\le m$, over $\lvert y-p\rvert\le(2m)^{-1/2}$ for $k'$. In all cases $\lvert y-p\rvert\le(k/2)^{-1/2}$, since $\tau\ge36$ and $k'\le2m/\tau$.

Let $k_*\in\mathbb D$ be the largest $k\le m$ with $C_3M_k(p)\ge B^{1/2}u_i$; for small $\kappa$ it exists ($M_1\ge1/C$). By (M1) and (5.4), $B^{1/2}u_i/C_3\le M_{k_*}(p)\le(2m/k_*)^\gamma M_{2m}(p)<(2m/k_*)^\gamma u_i$, so
$$\frac{k_*}m<2\bigl(C_3B^{-1/2}\bigr)^{1/\gamma}.\tag{5.6}$$
Since $\tau\le CB^{1/\nu}\le CB^{1/(4\gamma)}$, for large $B$ we have $4\tau k_*\le m$. So $k\le2k_*$ implies $\tau k\le m$, and $k'\ge4k_*$.

*The terms $k\le2k_*$.* For $k\ge2$, $T^{(j)}\ge\lambda k$ implies $T^{(j)}>\lambda k/2$. By Lemma 4(a) with $u_0=\kappa A$, by (M1) and (5.4), $\Pi_k\le\frac C\kappa M_{k/2}(p)\le\frac C\kappa\bigl(\frac{4m}k\bigr)^\gamma u_i=C\bigl(\frac{4m}k\bigr)^\gamma A_i$. For $k=1$ the same bound holds, because $\Pi_1\le2A\le\frac C\kappa M_1(p)$. The exponent $\frac{q'+1}2-\gamma$ is positive, so by (5.6) these terms of (5.5) sum up to at most
$$CA_i\,\tau^{\frac{q'+1}2}\Bigl(\frac{k_*}m\Bigr)^{\frac{q'+1}2-\gamma}\le CA_i\,B^{\frac{q'+1}{2\nu}-\frac1{2\gamma}\left(\frac{q'+1}2-\gamma\right)}\le CA_i\,B^{-\frac{q'+1}{8\gamma}+\frac12}\le CA_iB^{-3/2},$$
since $\nu\ge4\gamma$ and $q'+1\ge16\gamma$.

*The terms $k\ge4k_*$ (also $k=k'$).* Put $k_1=2k_*\le m$. Then $C_3M_{k_1}(p)<B^{1/2}u_i$. Let $l\ge0$ be the integer with $4^lk_1\le k/2<4^{l+1}k_1$. For $j<i$, $u_j=B^du_i$ with $d=i-j\ge1$, and $T^{(j)}\ge\lambda k$ implies $T^{(j)}>\lambda4^lk_1$. As $\lvert y-p\rvert\le(k/2)^{-1/2}\le(4^lk_1)^{-1/2}$, Lemma 4(b) gives
$$\Pi_k\le\sum_{d\ge1}A_iB^d\,B^{-11d(l+1)}\le2A_iB^{-10(l+1)}.$$
Every $l$ occurs for at most two $k$. So these terms contribute at most $CA_iB^{-10}$ to (5.5).

Altogether $e_i\le C_f\kappa+C(B^{-3/2}+B^{-10})$. Fix $B$ so large that the second summand is $\le1/(8C_{10}B)$ (and that the finitely many conditions "for large $B$" above hold), and then $\kappa$ so small that the first one is. This proves the claim.

*Step 5 (the factory).* By the claim $f-\frac12=\mathcal B_{n_*}\varphi+\sum_{i\ge0}\mathbf E_\cdot\Psi_i$ uniformly on $J$. Let $w_*=\frac{1+\theta}2$, $w_i=\frac{1-\theta}2(1-\frac1B)B^{-i}$; these numbers sum to $1$. With probability $w_*$ toss $n_*$ coins and output $1$ with conditional probability $\frac12+\varphi(X_{n_*})/w_*$; with probability $w_i$ run procedure $i$ and output $1$ with conditional probability $\frac12+\Psi_i/w_i$. These are numbers in $[0,1]$: $\lvert\varphi\rvert/w_*\le\frac\theta{1+\theta}<\frac12$, and $\lvert\Psi_i\rvert/w_i\le2^\nu C_{\mathcal E}A\cdot\frac4{1-\theta}=\frac12$. The probability of the output $1$ is $\frac12+\mathcal B_{n_*}\varphi(p)+\sum_i\mathbf E_p\Psi_i=f(p)$ for every $p\in J$.

*Step 6 (the cost).* Procedure $i$ uses $(K+1)T^{(i)}$ tosses. By Lemma 4(a), for $k\in\mathbb D$,
$$\mathbf P_p\bigl(N>(K+1)\lambda k\bigr)\le1_{\{n_*>k\}}+\sum_iw_i\,\mathbf P_p(T_{u_i}>\lambda k)\le1_{\{n_*>k\}}+\frac{C}{\kappa A}M_k(p)\le C_*M_k(p).\qquad\square$$

### 5.6 Proof of Theorem A and of the corollaries

*(1)$\Rightarrow$(3) and (3)$\Rightarrow$(2).* We may assume $\beta\le q+1$. Take $\gamma\in(\alpha,\beta/2)$ and $a$ with $f\in C^\beta$ on $[0,4a]$ and on $[1-4a,1]$. (1)$\Rightarrow$(3): let $T=GN$. On $J=[a,1-a]$ Lemma 2 bounds $E_q(f;J\cap[p-n^{-1/2},p+n^{-1/2}])$ by $C\mathbf P_p(T>n)$. If the interval $[p-n^{-1/2},p+n^{-1/2}]\cap[0,1]$ is not contained in $J$ and $n^{-1/2}\le a$, it lies in $[0,3a]$ or $[1-3a,1]$, and Taylor's formula gives $b_n(f;p)\le Cn^{-\beta/2}\le Cn^{-\gamma}\le C\,\mathbf P(G>n)$. For $n^{-1/2}>a$ the bound is trivial. (3)$\Rightarrow$(2): replace $T$ by $GT$, let $\rho_n$ be as in Lemma 1 on $J$, and put $M_n(p)=\rho_n(\pi p)$, $p\in[0,1]$. Since $\pi$ does not increase distances, (M1)–(M3) hold on $[0,1]$. For $p$ with $[p-n^{-1/2},p+n^{-1/2}]\cap[0,1]\subset J$ we have $b_n(f;p)\le CM_n(p)$; for the other $p$ we have, as before, $b_n(f;p)\le Cn^{-\gamma}\le CM_n(p)$ or a trivial bound. Finally $\sum_nn^\alpha M_n(p)\le C(1+\mathbf E_{\pi p}T^\alpha)$.

*(2)$\Rightarrow$(1).* Let $J=[\frac14,\frac34]$, $x=\frac14+\frac p2$, $F(x)=f(p)$, and $\hat M_n(x)=M_{n/4}(p)$ with $M_{1/2}=M_{1/4}=M_1$. If $\lvert x-x'\rvert\le n^{-1/2}$, then $\lvert p-p'\rvert\le(n/4)^{-1/2}$; so $\hat M$ is an inert family on $J$ with the same constants (for $n<4$ use $M_1\ge1/C$), and $b_n(F;x)=b_{n/4}(f;p)\le C\hat M_n(x)$ for $n\ge4$, trivially for $n<4$. Theorem 1 gives an exact factory for $F$ on $J$. A coin of bias $x$ is simulated by choosing, with probability $\frac12$ each, the $p$-coin or a fair coin. So $f$ has a factory on the closed interval $[0,1]$ with $\mathbf P_p(N>C_*n)\le C_*M_{n/4}(p)$ for $n\ge4$, and $\mathbf E_pN^\alpha\le C(1+\sum_nn^\alpha M_n(p))$. By the remark on paired tosses (Section 2) the same is true in the model of the source. $\square$

*Corollary 1.* By (1)$\Rightarrow$(3) for $f_2$ there is $T$ with $b_n(f_1;p)\le Cb_n(f_2;p)\le C'\mathbf P_p(T>n)$. Use (3)$\Rightarrow$(1) for $f_1$. (Different degrees $q_1,q_2$ with $q_i+1>2\alpha$ are allowed.) $\square$

*Corollary 2.* Write $\varpi(x)=\sqrt{\log(4+\log_2x)}\ge1$. Let $U$ be uniform on $(0,1)$, independent of the tosses, $\lambda\in\mathbb D$ large, and $T=\lambda\min\{k\in\mathbb D:U>W_k(X_{\lambda k})\}$. If $b_m(f;y)=b$, then $W_k(p')\ge b$ for $k\le m$, $\lvert p'-y\rvert\le\varpi(m/k)k^{-1/2}$. By (H) $\mathbf P_y(T>m)\ge\mathbf P_y(T>\lambda m)\ge b\bigl(1-\sum_{i\ge0}2(4+i)^{-2\lambda}\bigr)\ge\frac b2$. So $b_n(f;p)\le2\mathbf P_p(T>n)$. For the cost let $s=\sqrt k\lvert p'-p\rvert$; if $j\in\mathbb D$ and $j\le k/(1+s)^2$, then $W_k(p')\le W_j(p)$, because $\varpi(m/k)k^{-1/2}+sk^{-1/2}\le\varpi(m/j)j^{-1/2}$. With $W_x=1$ for $x<1$ and (H),
$$\sum_kk^\alpha\mathbf P_p(T>\lambda k)\le\sum_kk^\alpha\sum_{i\ge0}2e^{-2\lambda(2^i-1)^2}W_{k4^{-i-1}}(p)\le C\Bigl(1+\sum_jj^\alpha W_j(p)\Bigr).$$
So (3) of Theorem A holds. $\square$

### 5.7 What this settles and what it does not

- *Settled, if the proof stands:* the question of the source, in the uniform and in the pointwise version, for all $f:[0,1]\to(0,1)$ that are slightly smooth near the two end points ($C^\beta$, $\beta>2\alpha$; for example constant there). The criterion is a condition on the local approximation numbers of $f$. The condition contains the existence of a majorant; this is natural in view of Theorem 2.5 of the preprint, and it can be checked in examples (Corollary 2).
- *Consistency.* The cusp $\frac12+c\lvert x-\frac12\rvert^{2\alpha}$, $\alpha\notin\mathbb N$, has $n^\alpha b_n(f;\frac12)\asymp1$, so (2) fails. The tree example of Theorem 2.5 has bounded sums $\sum n^\alpha b_n$ and violates (2), because (M3) forces the charges of Lemma 2.6. For $\lvert x-\frac12\rvert^{2\alpha+\delta}$ Corollary 2 applies.
- *Open:* the behaviour at the end points without the assumption $C^\beta$ (for $\alpha\ge1$ the numbers with the step $\Delta_n(p)$ are not necessary, Theorem 2.2; for $\alpha<1$ they are, Proposition 2.4, and an analogue of Theorem A with $\Delta_n(p)$ in place of $n^{-1/2}$ is plausible); a formula for the smallest inert majorant.
- *Numerical control:* one stage of the construction was computed for $f(x)=0.42+0.2\lvert x-0.47\rvert^{0.8}+0.05x^2$ on $[\frac14,\frac34]$ with moderate parameters ($\lambda=4$, $K=8$, $\nu=2$, $q'=1$): the stopping scale varied in space by a factor $16$, and the error dropped from $0.0221$ to $0.0003$. This tests the mechanism, not the constants.

## 6. Numerical control (not used as an argument)

Theorem 1.1: for 60 random data sets ($N\le8$, up to 4 biases, $s\in\{0.4,1,1.7,3\}$) the recursion (1) agrees with the minimum of the linear program over all rules ($8\cdot10^{-8}$), and the minimal budget of the primal program equals the functional (3) at the multipliers ($6\cdot10^{-15}$). Theorem 2.2: for $\alpha=\frac32$ the bound for $\mathbf E_pT^{3/2}$ stays below $2.3$ for $p$ from $0.3$ to $10^{-4}$; for integer $\alpha$ the function $F(t)/t^d$ oscillates between $0.4973$ and $0.5027$, so it is not constant.

## 7. Provenance and reception

Unrefereed preprint, one author. The record says that the text was primarily produced with automated tools, that the author checked and understood the statements and results, that "this declaration does not extend to every step of the proofs", and that independent review is pending. No objection, comment or review was found on 22 December 2026 (web search; the server; an index of preprints with a discussion page, empty). An online encyclopedia mentions the result in one paragraph.
