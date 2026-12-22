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

## 5. Can the criterion be made concrete?

(In work.)

## 6. Numerical control (not used as an argument)

Theorem 1.1: for 60 random data sets ($N\le8$, up to 4 biases, $s\in\{0.4,1,1.7,3\}$) the recursion (1) agrees with the minimum of the linear program over all rules ($8\cdot10^{-8}$), and the minimal budget of the primal program equals the functional (3) at the multipliers ($6\cdot10^{-15}$). Theorem 2.2: for $\alpha=\frac32$ the bound for $\mathbf E_pT^{3/2}$ stays below $2.3$ for $p$ from $0.3$ to $10^{-4}$; for integer $\alpha$ the function $F(t)/t^d$ oscillates between $0.4973$ and $0.5027$, so it is not constant.

## 7. Provenance and reception

Unrefereed preprint, one author. The record says that the text was primarily produced with automated tools, that the author checked and understood the statements and results, that "this declaration does not extend to every step of the proofs", and that independent review is pending. No objection, comment or review was found on 22 December 2026 (web search; the server; an index of preprints with a discussion page, empty). An online encyclopedia mentions the result in one paragraph.
