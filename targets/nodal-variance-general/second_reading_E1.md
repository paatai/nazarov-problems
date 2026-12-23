Curated by Paata Ivanisvili

# Second reading of S1, S2, R1 and E1 (`audit_hostile_A3.md`, Section 6): Theorem C of the sheet N225 for balls and without the hypothesis (O)

22 December 2026, 05:50–06:22 PT, by the author of `constructor_A3.md`. The four statements and their proofs are due to auditor A3. I had found S1, S2 and R1 independently (version of `constructor_A4.md` finished at 05:43 PT, Corollary 17 and Proposition 16; I opened the audit report only after that). E1 was new to me. I read every step of E1 and wrote the argument again in full in `constructor_A4.md`, Lemmas 1.2–1.5, for cubes and balls at the same time and under weaker non-degeneracy (condition (A) there).

## Verdict: VALID

| Part | Verdict |
|---|---|
| S1 (the local jump stabilises in every exhausting family of bounded domains; Theorem 3 of [I] is not needed) | VALID |
| S2 ((O) can be dropped in Theorem 13(a)–(c)) | VALID |
| R1 ($c_\star=-\nu_\star'$ almost everywhere; everywhere and $\nu_\star\in C^1$ under (O)) | VALID; the last part given Proposition 3 of `constructor_A3.md` |
| E1 (Theorem 13(a)–(c) for balls, with the same constants) | VALID |

## What I checked

1. *S1.* A component that meets the small ball $W$ about the critical point consists of pieces in $W$ and of arms; it is contained in a bounded domain $\mathcal D\supset\bar B_r$ if and only if all its arms are bounded. There are finitely many arms, because $\{g=0\}\cap\partial W$ is compact with finitely many components. A compact component that does not meet $\bar W$ is the same for $g\pm\varepsilon p$.
2. *S2.* An exponential polynomial that vanishes on a set of positive measure vanishes identically (it is real analytic). This gives the independence of $F(0),\nabla F(0),F(x),\nabla F(x)$ and of $F(0),\nabla F(0),\partial_v\nabla F(0),\partial_v^3F(0)$; nothing else about the support is used.
3. *R1.* The Kac–Rice formula with marks for the critical points with a value in $(\ell,\ell')$; bounded convergence. For the last part, $G^u-G^\ell$ is $(u-\ell)$ times a fixed function, and $\mathsf j_\varrho$ is locally constant on $\mathsf G_\varrho$; together with $\mathbb P(G^\ell\notin\mathsf G_\varrho)\to0$, which is monotone in $\varrho$, this gives continuity (Dini).
4. *E1.*
   - *Step 1.* At a point of the sphere the event is a non-degenerate contact of the level set with the sphere. Only a definite contact changes the number of the components inside, by $\pm1$ or $0$. Two events at one time, and an event on the sphere that is critical for the full gradient, have too many equations. The Jacobian of $(u,x)\mapsto(A_u-\ell,\nabla_xA_u)$ on the sphere is $\pm sh(x)\det\nabla_x^2A_u(x)$ as in the interior.
   - *Step 2.* The identity $\Phi'(t)=\mathbb E\|\mathcal I[\theta_{\sqrt t}]\|^2$ follows from $\mathbb E\|DS\|^2=\sum_qq\,s^{2q}\mathbb E|J_qN|^2$, $s^2=t$. For given $F$, $\mathbb E|\theta_{\sqrt t}(x)\theta_{\sqrt t}(y)|\le I_t(x,y)$, because $(\sqrt tF+\sqrt{1-t}F',\sqrt tF+\sqrt{1-t}F'')$ has the law of $(F,F^t)$. The determinant: with $k+1$ canonical correlations and the $k$-dimensional space of the functionals $w\cdot\nabla_yF(y)$, Courant–Fischer gives $1-\rho_2^2\ge c|x-y|^2$. If the two strata have different dimensions, one must take the functionals on the stratum of the smaller dimension; this is what the text does. The integrals over $y$ give $C\log\frac e{1-t}$ for equal dimensions and $C$ otherwise, and $(1-t)^{-1/2}\log\frac e{1-t}$ is integrable.
   - *The conditional means.* $y_0^T\operatorname{Cov}(Y)^{-1}y_0$ is the smallest variance of $Z'$ with $\mathbb E[Z'Y]=y_0$; it increases if the full gradients are used. The remaining claim, a lower bound for $\operatorname{Var}[F(x)|F^t(y)-F(x),\nabla F(x),\nabla F^t(y)]$ uniformly for $0\le t\le1$, $0<|x-y|\le1$, is quoted from [BMM25]. `constructor_A4.md`, Lemma 1.4(a), has a short direct proof by compactness: if the bound fails along a sequence, either the coefficients stay bounded and a limit relation contradicts the independence, or $1-t$ tends to $0$ so fast that $t$ may be replaced by $1$, and then the divided differences converge to $\nabla F(0)$, $\partial_v\nabla F(0)$, $-\frac1{12}\partial_v^3F(0)$. A numerical check with high precision for two fields (`code_A4/conditional_variance_check.py`) gives the minima $0.50$ and $0.33$ on a grid with $10^{-3}\le|x-y|\le1$ and $10^{-12}\le1-t\le1$, for $m=2$, $K(0)=1$.
   - *Step 3.* The sphere and the layer of width $\varrho$ contribute $C_s\varrho R^{m-1}$; the constants in (3.1), (3.2) do not depend on $R\ge1$.
   - *Step 4.* Section 4 of `constructor_A3.md` uses about the window only $|\Lambda_R\triangle(\Lambda_R+u)|=o(R^m)$, the operator norms, the mean ergodic theorem and the lower bound of the variance; Theorem B(a) of the sheet includes balls. For (c): $|D_R|^{-1}|\widehat{\mathbf 1_{D_R}}|^2$ has the integral $(2\pi)^m$ and concentrates at $0$.

## Remark on the sheet

The remark in the list of audit records that for balls, and without a lower bound for the density on an open set, the proofs "were checked by one person only" can be replaced by "were read by a second person (`second_reading_E1.md`)".
