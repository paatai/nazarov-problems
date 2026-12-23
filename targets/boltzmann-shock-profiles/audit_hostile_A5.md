Curated by Paata Ivanisvili

# Hostile audit A5: smoothness and exponential convergence of the hard-sphere shock profile (N183)

Audited: `constructor_A5.md` (md5 a647a4b5f42e72ae7c30cf7bf1473820) completely. Read as hypotheses, not audited: Theorems 1 and 2, the proof of Proposition 6.3, Section 9 and Proposition 11.1 of `paper/boltzmann-shock-profiles/main.tex` (draft 1, md5 eaa968fa52acedb366a12fa7c5580f9f); for the dependence also the claims of `constructor_A4.md` and the verdict of `audit_hostile_A4.md`.
Started 22 December 2026, 06:26 PT. First version: 06:38 PT. Final: 06:43 PT. Of the `blind_*` files only `blind_statements_A5.md` was opened.

## 1. Verdict

**Theorem 8: VALID, conditional on Theorem 2 of the draft.** I re-derived every estimate and found no gap and no false statement. Two small additions are needed: F1 (a case that is used but not mentioned in the proof of Proposition 6.2) and F2 (one line for the remark on polynomial weights). Both are given in Section 5. The wording for the sheet needs W1–W4.

| Claim | Verdict |
|---|---|
| Proposition 3.1 (all $x$-derivatives in $L^1(e^{b\lvert v\rvert^2}dv)$, bounded marginals) | VALID |
| Proposition 4.1 (Liouville theorem) | VALID |
| Proposition 4.2 (exponential convergence) | VALID |
| Lemma 5.1, Proposition 5.2 (pointwise bounds) | VALID |
| Lemma 6.1 (gain of one derivative) | VALID |
| Proposition 6.2 | VALID WITH FIX F1 (minor, fully specified) |
| Theorem 8 | VALID (conditional) |
| Remark after Theorem 8 (polynomial weights) | VALID WITH FIX F2 |
| Quotations (Grad, spectral gap, Pogan–Zumbrun, Nazarov–Zumbrun) | right (Section 4) |

**What the condition means.** The proof uses only (1.1) and (1.2): a Gaussian moment uniform in $x$, $\nu\ge c\langle v\rangle$, convergence and continuity in $L^1(dv)$. The Gaussian moment is Theorem 2(b) of the draft; according to the status file of the draft it has not been audited yet. *With polynomial weights the hypotheses are covered by audited results*: all moments by Theorem 7(b) of `constructor_A3.md` ($\gamma=1$, $b\equiv1$), bounded density, continuity and convergence in $L^1$ by Theorem 6 of `constructor_A4.md` (read with $\kappa_n=e^{-n}$ as in A3; A4 uses only upper bounds for $\kappa_n$), and $\nu\ge c\langle v\rangle$ follows from these by compactness. So the version with $(1+|v|)^{-k}$ (with F2) does not depend on the draft.

**Novelty:** new for strong shocks as far as I can tell (Section 6).

## 2. The points of attack

### 2.1. Proposition 3.1: what happens at small $|\xi|$
- *(3.1).* $g\,\mathbf P(\xi'\in I)\le|I|$ and $w(v')\le w(v)w(v_*)$ give $[Q^+(g_1,g_2)]_{(b)}\le\|g_1\|_{(b)}\|g_2\|_{(b)}$ *without loss of weight*. This is what makes the inequality for $D_\delta f$ closed. In the loss term $\nu(D_\delta f)f(x+\delta)$ one factor $\langle v\rangle$ is needed for $D_\delta f$ (absorbed for $b>0$) and one for $f$ (absorbed by a larger $b<b_0$). Right.
- *(3.2)* holds for every $x$: for fixed $x$ the map $(\tau,\xi)\mapsto(x-\xi\tau,\xi)$ preserves null sets in $\{\xi\ne0\}$, so the essential supremum in $\xi$ may be used along the characteristics. Right.
- *The representation* $D_\delta f=\mathcal Tq_\delta$ is legitimate because $D_\delta f$ is bounded in $x$ with values in $L^1(e^{b|v|^2}dv)$ for each fixed $\delta$; the boundary term is controlled by the weight. Right.
- *Closing.* $N\le2rCN+C/r$ with $C$ independent of $r$ and $\delta$, $N\le C/\delta<\infty$. Right. So there is no singularity at $\xi=0$: on the whole line $f$ is the mean of $q/\nu$ over a flight of length $O(|\xi|)$, and $q-\nu f$ vanishes at $\xi=0$. (On a half-line this would be false; the boundary values would enter.)
- *Differentiability, not only the Lipschitz bound.* $D_\delta f\to\varphi_1$ in $L^1(e^{b|v|^2}dv)$ uniformly in $x$: error $C\delta/r$ for $|\xi|\ge r$, $Cr$ for $|\xi|<r$. Right. *Induction:* I checked all terms of $q_{m,\delta}$; only $D_\delta\varphi_m$ is not yet bounded, and it occurs with the same closed structure. Right.

### 2.2. Proposition 4.1: function space, zero modes, $T_+>2T_-$
- *Space.* $h$ is only assumed in $L^1$: $\sup_{x_0}\int e^{-\delta_0|x-x_0|}\int\langle v\rangle^4|h|\,dvdx<\infty$. Nothing in $L^2(M^{-1}dv)$ is assumed; this is proved in Step 3.
- *(4.2).* For a point mass at $v_*$ the gain gives at most $\frac45\int gM(v_1)(\langle v_1\rangle^2+\langle v_*\rangle^2)^{3/2}$, the loss $C\langle v_*\rangle$. I computed the sum divided by $\nu_M(v_*)\langle v_*\rangle^3$ for $M_\pm$ at Mach 1.2, 3, 10: it tends to $0.80$, and it is below $0.87$ at all tested radii $|v_*-u|\ge30\sqrt T$ (for $M_-$ at Mach 10: $\ge100\sqrt T$). For moderate $|v_*|$ it is large, so the part $A$ is really needed. Right. Both inequalities in (4.2) hold for the same large $R$.
- *(4.3).* $\frac{\nu_M}{\nu_M-\delta_0|\xi|}\le\frac1{1-\delta_0C_M}$; $\frac{21}{20}\cdot\frac{19}{20}=\frac{399}{400}$; $\sqrt2\cdot\frac14<\frac12$. Right.
- *Step 3.* $\int_{|\xi|<1}$ is a convolution of $\|h\|_1\in L^1_{loc}$ (uniformly) with $E_1(c|\cdot|)\in L^2$. So $a\in L^2_{loc}$ uniformly, $N_2(\mathcal T_0Ah)<\infty$, the Neumann series converges in $N_2$, and $h-\tilde h$ is a fixed point of a contraction in $N_1$. Right. This is the place where the whole line is used: there is no boundary term that could carry tails outside of $L^2(M^{-1}dv)$.
- *Zero modes.* The kernel of $L$ (symmetric functions) is spanned by $M,M\xi,M|v|^2$. Such functions are solutions, but their fluxes do not vanish, because $\int\xi\varphi\otimes\varphi M\,dv$ is invertible at $M_\pm$ ($u_\pm\ne\frac58a$; draft, proof of Proposition 6.3). In Step 4 the same matrix bounds $\Pi h$ by $h-\Pi h$ for *each* $x$. Right. At Mach number $1$ the matrix is singular and the statement is false, as it must be. Symmetry about the axis is needed, otherwise $Mv_2$ has to be excluded by the flux of transverse momentum.
- *Step 4.* $\mathsf E'\le-\kappa|\mathsf E|$ excludes a value $\mathsf E(x_1)>0$ by looking to the left and $\mathsf E(x_1)<0$ by looking to the right. $\mathsf E$ is locally absolutely continuous, since $h\,Lh\,M^{-1}$ and $\xi h^2M^{-1}$ are locally integrable by Step 3. Right.
- *The case $T_+>2T_-$.* The theorem is applied at $-\infty$ with $M=M_-$ to the limit $h_\infty$, not to $f-M_-$. $h_\infty$ is only known to be in $L^1$, and then it is in $L^2(M_-^{-1}dv)$ by Step 3, although $f-M_-$ is not. No contradiction and no hidden hypothesis.

### 2.3. Proposition 4.2: normalization at contact points
- *Contact points.* I checked the minimization of $U+\frac1m|x-\cdot|$ on $[0,\infty)$, the inequality $Y(x)\le e^{|x-x_m|/m}Y(x_m)$ for $x\ge0$, and that $x_m\le m$ for all $x$ would give exponential decay. Right.
- *The other half-line.* There $h\to M_--M_+$ is not small. (4.4) holds nevertheless, because $\epsilon_m\ge e^{-x_m/m}Y(0)$, so that $\sup Y\le C_*e^{|x|/m}\epsilon_m$ for $x<-x_m$. This is the delicate point of the argument, and it is right.
- *The limit is not zero.* The normalization $\int e^{-\delta_0|x|}\|h_m\|_4dx=1$ survives: no mass escapes in $x$ ((4.4) with $m\to\infty$ against the fixed weight $e^{-\delta_0|x|}$), none to large $v$ (Step 3 with $p=4$), none to $\xi=0$ (Step 4(α)). Right.
- *Step 3.* $B(f,f)-B(M,M)=B(h,f+M)$; the loss term $\nu(h)F$ is estimated by $\iint g|h|F_*\langle v_*\rangle^p$. With $\frac4{p+2}<1$ the inequality has the right sign on the whole line, with a constant that does not depend on $x$, because all moments of $F$ are bounded. Right.
- *Step 4.* (γ): the equation contains no derivative in $\xi$, so the cut-off $\mathbf 1\{|\xi|\ge r\}$ commutes with it; $|\xi+\varsigma_1|\ge\frac r2$. The $L^1$ modulus of continuity of $v_*\mapsto k(\cdot,v_*)$ is uniform on $|v_*|\le B$. Right.
- *Step 6.* Landau–Kolmogorov on a half-line for functions with values in a Banach space (apply functionals). Right.

### 2.4. Section 5
- *Lemma 5.1.* I recomputed the Jacobian $\frac{s^2}4$, the relation $(v'-v)\cdot\sigma=|y|s^2$, $|v'-v|=|y|s$, and the integral: with the density $\frac12$ of $s$ the constant is $2\int_0^1s^{-1/2}(1-s^2)^{-3/4}ds=7.42$; it converges at both ends. In 60 random Gaussian pairs the quotient is at most $2.05$. Right.
- *Proposition 5.2.* (5.1) uses Proposition 4.2 for both signs: $\int_{\mathbb R}\|\varphi_{i+1}\|_{(b)}dx<\infty$. In (5.2) the factor $e^{-b|v_*|^2}$ absorbs $|v_*|$, so the inequality is closed with the *same* $b$. The iteration: $\mathcal M$ is positive, of norm $\le\frac12$ on $L^1$ and $L^2$, and $\mathcal M^nF\to0$ in $L^1$. Right. For $i\ge1$ the inequality is linear in $\Phi_i$, and one step each gives $L^2$ and $L^\infty$. Right.

### 2.5. Section 6: the $v$-derivative near $\xi=0$
- *Lemma 6.1.* I checked $\widehat{Q^+}(k)=\int\Phi(k^+,k^-)d\sigma$, the measure identity ($dS=|k|\,\delta(\alpha\cdot\beta)$ on the sphere with diameter $[0,k]$, factor $\frac{|\alpha+\beta|}{|\alpha|}\le\sqrt2$ for $|\alpha|\ge|\beta|$), the trace theorem ($H^1(\mathbb R^3)\to L^2$ of a plane) and the weights. For $g_1=g_2=e^{-a|v|^2}$ the quotient of the two sides stays bounded for $a$ from $0.01$ to $100$. Right.
- *Proposition 6.2(3).* No division by $\xi$ occurs. In $f(x,v)=\int_0^\infty q(x-\xi\tau,v)e^{-N}d\tau$ a derivative in $\xi$ costs a factor $\tau$ and a derivative in $x$, and all $x$-derivatives are available ($\mathsf P(s)$ is assumed for all $i$). The factor $\tau^l$ is absorbed by $e^{-c\langle v\rangle\tau}$. For fixed $\tau$ the map $(x,v)\mapsto(x-\xi\tau,v)$ is a diffeomorphism, so the chain rule holds for distributional derivatives, also across $\xi=0$. The bounds are of the form $\sup_x|\cdot|\le G(v)$ with $G\in L^2(\langle v\rangle^kdv)$; this is needed, because $x$ is shifted by an amount that depends on $v$, and it is provided by the integration in $x$. Right.
- *A case that is missing in the text (F1).* In (3) the functions $\partial_x^{i_0}q$ with $\beta_0=0$ occur, but (1) treats only $|\beta|\ge1$. See Section 5.
- *Proof of Theorem 8.* The rate $\delta$ does not depend on $(i,\beta)$, because the derivatives are bounded and one interpolates with $h$. Right.

## 3. Attempts to break the proof
1. *A profile with a kink or a logarithm at $\xi=0$.* This is what happens near walls. On the whole line it is excluded by 2.1.
2. *Bounded solutions of the linearized equation that oscillate* ($h=e^{i\omega x}\psi(v)$). Excluded by $\mathsf E'\le-c\|h\|^2$: for such a solution $\mathsf E$ would be bounded with $\int\mathsf E'=-\infty$.
3. *Slow, non-exponential decay of the fat upstream tail.* For hard spheres $\nu(v)/|\xi|\ge c$ for all $v$, so free flight against the stream is damped exponentially at a rate that does not depend on $v$. For $\gamma<1$ this fails ($e^{-|x|^{2/(3-\gamma)}}$ for weak shocks), and the constructor claims nothing for $\gamma<1$.
4. *A limit $h_\infty$ that is large on the left.* Allowed growth $e^{|x|/m}$; in the limit it is bounded in the sense of (4.1).

## 4. Quotations
- *Kernel and (G1):* $|k|\le C(|v-v_*|^{-1}+|v-v_*|M(v))$ follows from Carleman's representation of the gain term; $\int|\tilde k|dv_*\le C\langle v\rangle^{-1}$ is Grad's estimate. Right, also for $u_\pm\ne0$ (translation).
- *(G2):* the form with $\nu_M^{1/2}$ follows from the usual gap and $-\langle Lh,h\rangle\ge\|\nu_M^{1/2}h\|^2-C\|h\|^2$. Right.
- *A. Pogan, K. Zumbrun* (arXiv:1607.03028, Corollary 1.4 and Section 1.3): exponential decay for solutions with $u^*-u_\pm\in H^1(\mathbb R_\pm,\mathbb H)$. *F. Nazarov, K. Zumbrun* (arXiv:2203.14862, Theorem 1.3 and Section 4): solutions that stay small in $L^\infty(0,\infty;\mathbb H)$ are $C^\infty$ in $x$ and decay exponentially with all derivatives; for the Boltzmann equation $\mathbb H$ is "the standard square-root Maxwellian-weighted $L^2$ space", after a factor $\langle\xi\rangle^{1/2}$. So the description in Remark 1 of A5 is right, and Theorem 8 is not contained in these theorems when $T_+>2T_-$, as far as the end $x=-\infty$ is concerned. Neither paper contains derivatives in $v$.

## 5. Fixes and wording
- **F1.** Proof of Proposition 6.2, (1), add: "For $\beta=0$: by $\mathsf P(0)$ $|\partial_x^iq(x,v)|\le Ce^{-\delta|x|\mathbf 1\{i\ge1\}}\sum_{i_1+i_2=i}Q^+(G_{i_1,0},G_{i_2,0})(v)$, and $Q^+(G,G')\in L^2(\langle v\rangle^kdv)$ for all $k$ by Lemma 5.1, since $g\le\langle v'\rangle+\langle v_*'\rangle$."
- **F2.** Remark after Theorem 8 (polynomial weights): in Section 5 put $F=\langle v\rangle^kf^*$, $k\ge1$, and use $\langle v\rangle^{k-1}|v-v_*|\le2(\langle v\rangle^2+\langle v_*\rangle^2)^{k/2}\le C_k(\langle v'\rangle^k+\langle v_*'\rangle^k)$; then $F\le C(\mathcal B(F,f^*)+\mathcal B(f^*,F))\le2C\,\mathcal B(F,F)$, because $f^*\le F$; this is (5.2). The rest is unchanged ($\langle v'\rangle\le\langle v\rangle\langle v_*\rangle$ in Section 3).
- **W1.** The theorem must be stated as conditional until Theorem 2(b) of the draft is audited, or with polynomial weights.
- **W2.** The proof does not use how $f$ was constructed: Theorem 8 holds for *every* mild solution, symmetric about the axis, with the fluxes $J$, (1.1) and (1.2). This is worth saying, since uniqueness is open.
- **W3.** "For weak shocks such statements are known" (Section 8 of A5) is too generous: G. Métivier and K. Zumbrun (Theorem 1.1) have all derivatives in $x$ with nearly Maxwellian weight; I found no statement on derivatives in $v$ there or in R. Caflisch, B. Nicolaenko.
- **W4.** "What remains open" on the sheet: remove smoothness and rate of convergence for hard spheres; keep uniqueness, monotonicity, stability, width, explicit rates, and smoothness for $\gamma<1$.

*Accepted wording:* "(Conditional on the Gaussian bound in Theorem 2(b) of the paper; with the weights $(1+|v|)^{-k}$, $k$ arbitrary, instead of $e^{-b|v|^2}$ the statement rests only on audited parts.) The hard-sphere profile is in $C^\infty(\mathbb R\times\mathbb R^3)$, and there are $\delta,b>0$ with $|\partial_x^i\partial_v^\beta(f-M_\pm)|\le C_{i,\beta}e^{-\delta|x|-b|v|^2}$ for $\pm x\ge0$ and all $i,\beta$, at every Mach number larger than $1$."

## 6. Novelty and literature
One web search (22 December 2026) on regularity in $v$ and on exponential convergence for shock profiles, and the papers quoted above. For strong shocks the statement could not be known, since existence was open. The method in Section 4 (change of the function space by a splitting $L=A+(L-A)$) is known for evolution problems (M. P. Gualdani, S. Mischler, C. Mouhot) and is credited; the combination with a normalization at contact points on the whole line I have not seen for the stationary Boltzmann equation. R. Duan, Z. Li, Z. Zhang (arXiv:2608.23056, abstract) mention "a possible singularity along the grazing characteristic $v_1=s$" for cut-off kernels; Theorem 8 shows that for hard spheres there is none.

## 7. Numerical checks (evidence only, `code_audit_A5/`)
- `check_inequalities.py`: third bound of Lemma 5.1, with the Jacobian and the angle used in its proof (error $10^{-10}$); the first inequality in (4.2) for $M_\pm$ at Mach 1.2, 3, 10; Lemma 6.1 for Gaussians; the measure identity in its proof, both sides computed by quadrature in three cases where $\Phi$ is explicit (equal to 9 digits).
- `decay_dsmc.cpp`: particle simulation of the hard-sphere shock at Mach 3 and 6 ($T_+>2T_-$ in both cases). Upstream, on the interval from 4 to 2 mean free paths before the front, $\rho-\rho_-$ decays like $e^{1.6x/\lambda_-}$, and the density of the particles with $\xi<0$, which carry the fat tail, like $e^{1.6x/\lambda_-}$ (Mach 3) and $e^{1.7x/\lambda_-}$ (Mach 6); it falls to the value that belongs to $M_-$ (Mach 3) or below $10^{-4}$ (Mach 6). At Mach 6 the density of $\{|v|>u_-+7\sqrt{T_-}\}$ falls by a factor of about 170 over 2.4 mean free paths. Downstream the deviation from $(\rho_+,u_+,T_+)$ decays at a rate of about $2.2/\lambda_-$ until it reaches the noise. This agrees with Proposition 4.2.

## 8. Not checked
Theorem 2 of the draft; the books and Grad's paper were not opened (the estimates are classical, and I indicated how they follow).
