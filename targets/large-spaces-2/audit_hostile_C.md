Curated by Paata Ivanisvili

# Hostile audit C: Theorem A of `audit_hostile_A.md`, Section 6 (problems N141, N142)

Tuesday 22 December 2026 (Pacific time). Second check of a theorem that had been read by its author only.
*Stage 1* (own proof from the statement alone): `blind_reconstruction_C.md`, 01:02-01:08 PT, md5 87f528a582f4fc5f105c10a3952e1426, closed before the printed proof was opened.
*Stage 2* (this file): 01:08-01:31 PT; first version 01:27 PT. Audited text: `audit_hostile_A.md`, md5 9754edd8842b541754f14767432975a6, Section 6 (lines 109-144): setting, Theorem A, consequences, Lemma W with Steps 1-3, proof of Theorem A, checks, side remark on N139.
Compared with: `targets/coefficient-problem-u/constructor_A.md`, md5 618c398a63025bb3033657e63d37c143 (Theorem 2; since then only errata were appended there).

*What I had seen.* I wrote `blind_reconstruction_B.md` and `blind_reconstruction_C.md` of this target. `blind_reconstruction_A.md` was not opened before this audit was finished.
*Disclosure.* At about 01:19 PT one of the web searches of Section 6 returned, among its results, the index page of an older public copy of this repository. The search output showed the old status lines of N140, N141, N142 (nothing on Theorem A). The page was not opened and this search was stopped. My own proof had been closed eleven minutes before.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemma W (from a convex function on $Z$ with quadratic gain to an element of $X$) | **VALID** | the device is Nazarov's ($L^\infty(T)\to C(T)$, 1997, Part 3); in this generality new as far as I can tell |
| Theorem A (a), complex scalars, 2-uniformly PL-convex | **VALID** | new as far as I can tell |
| Theorem A (b), real scalars, 2-uniformly convex | **VALID** | new as far as I can tell |
| Theorem A (b), real scalars, subspaces of $L^1(\nu)$ | **VALID**; the citation for the change of density has to be replaced (C1) | for $X=L^p$ and $C(T)$ Nazarov's, for $X=L^\infty(\nu)$ and $x_j\in L^1(\nu)$ Theorem 12 of Ball's chapter; in general new as far as I can tell |
| Consequences for N141 and N142 | **VALID** (C5: two references) | as above |
| Checks at the end | correct, except that $K(\ell^2)$ with all matrix units is not an instance of the theorem (C6) | – |
| Side remark on N139 | **VALID**, but superseded by the positive answer to N139 (C7) | – |

There is no gap in the proof. **Theorem A may be recorded.** It now has two complete proofs, found independently: the printed one (checked here line by line) and `blind_reconstruction_C.md`. They have the main device in common (the weighted sum over all accuracies). They differ in Step 1 (finite-dimensional subgradients and Helly's theorem; there Goldstine's theorem) and in the $L^1$ case (little Grothendieck theorem; there a self-contained separation argument).

## 2. The printed proof, line by line

**Setting.** For $c\in\ell^2$ the series $\sum c_jx_j$ converges in $Z$, $\|\sum c_jx_j\|\le M|c|$. $S'$ is the continuous image of a product of compact discs (intervals), so it is norm compact; it is convex, and $\|\cdot\|\le M$ on it. Correct.

**Step 1.** $e\in E$, $\|e\|\le M$, is an interior point of the ball of radius $M+1$, on which $W$ is $L$-Lipschitz. So the convex function $W|_E$ has a subgradient at $e$, it is real-linear with norm $\le L$, and the subgradient inequality holds on all of $E$. A real-linear functional is the real part of a complex-linear one with the same norm. $E\subset X^*$ is finite-dimensional, hence weak* closed, and $E^*=X/E_\perp$ isometrically; so $f_e\in X$ with $\|f_e\|\le L+1$ exists.
For $e'\in E$, $\|e'\|\le M$, and a point $e$ of the net with $\|e-e'\|\le\delta$: $A_e(e')\ge W(e)-L\delta\ge W(e')-2L\delta$. The truncations of the points of $S'$ lie in $E\cap\{\|\cdot\|\le M\}$. The total error on $S'$ is $2L\delta+(L+1)\delta+L\delta$, so $C_2=4L+1$. Correct.

**Step 2.** $|V_{\delta_m}(y)|\le|W(0)|+C_2+(L+1)\|y\|$, so $V$ is finite, convex, and the series converges uniformly on bounded sets; $V$ is continuous and has a maximum on the compact set $S$. $F=\sum p_mf_m$ converges absolutely in $X$, $\|F\|\le L+1$.
- *Complex case.* $z=y-h\in S'$ and $z+e^{it}h\in S$. Both comparisons $V_{\delta_m}\leftrightarrow W$ take place on $S'$. The mean of $V_{\delta_m}(z+e^{it}h)$ is $\ge V_{\delta_m}(z)$ for every $m$ by convexity, and $\ge V_{\delta_m}(z)+\kappa a_j^2-2C_2\delta_m\ge V_{\delta_m}(z)+\frac12\kappa a_j^2$ for $m\ge m_j$. $\sum_{m\ge m_j}p_m=1/m_j$. $V_{\delta_m}(z)\ge\mathrm{Re}\,z(f_m)-c_m=V_{\delta_m}(y)-\mathrm{Re}\,h(f_m)$. Summation gives $\mathrm{Re}\,h(F)\ge\kappa a_j^2/(2m_j)$. Correct; one functional $F$ serves all $j$.
- *Real case.* $\varphi(2)\ge2\varphi(1)-\varphi(0)$ gives $V_{\delta_m}(y-2h)\ge V_{\delta_m}(y)-2h(f_m)+2\kappa a_j^2-4\varepsilon$ with $\varepsilon=C_2\delta_m$: recomputed, correct. For $m<m_j$ the inequality without gain is used. $y-2h\in S$. Correct.

**Step 3.** Order of the choices: first $b_j$, then $m_j$, then $a_j=\frac12m_jb_j$ ($\sum a_j^2\le1$), then $\delta_m$ (for each $m$ finitely many conditions), then $V$, then $y$ and $F$. There is no circularity: $\kappa$ and $L$ do not depend on $(a_j)$. $|x_j(F)|\ge\kappa a_j/(2m_j)=\kappa b_j/4$. Correct. Indices with $b_j=0$ and finite families are covered.

**Theorem A (a) and the 2-uniformly convex case.** On $\{\|z\|\le M+1\}$ the function $|||\cdot|||^2$ has the Lipschitz constant $2C_0^2(M+1)$; the gain is $k|||h|||^2\ge kC_0^{-2}\beta^2a_j^2$ (with $s$ in the real case: $t\mapsto|||y-th|||^2-st^2|||h|||^2$ is convex because the inequality of 2-uniform convexity holds for all pairs of points of the line). Correct.

**Theorem A (b), $L^1$.** $|s|\le\frac\pi2|u|$ and $|s'|\le\frac\pi2$, so $W$ is finite, convex and $\frac\pi2C_0$-Lipschitz on $Z$. The coefficient vector of $y-th$ is $(\zeta_ia_i)_{i\ne j}$, $(1-t)\zeta_ja_j$, and $|1-t|\le1$ on $[0,2]$; so $\|u_t\|_{L^2(\varphi d\nu)}\le K$. The Cauchy-Schwarz step is right: $(\int|ih|)^2\le\int(ih/\varphi)^2(1+u_t^2)^{-1}\varphi\cdot\int(1+u_t^2)\varphi$. So the second derivative is $\ge\beta^2a_j^2/(C_0^2(1+K^2))=2\kappa a_j^2$. Correct.

**Dependence on $\beta$.** $L$ and $K$ do not depend on $\beta$ (for $K$ see C1), and $\kappa$ is a multiple of $\beta^2$. So $\|F\|\le C\beta^{-2}$ with $C=C(M,C_0,k)$ or $C(M,C_0,s)$ or $C(M,C_0)$. This order is right for real scalars already for $X=L^\infty$ on a two-point space (Nazarov 1997, Part 2, Remark 1).

**Consequences.** (D) for $b$ close to a unit vector gives $\|\psi_j\|_{X^*}\ge c$; finite $C$-largeness for one-point sets gives $\|\psi_j\|_{X^*}\ge1/C$; a large space has one constant for all $(a_j)$ (source, Part 1), so it satisfies (D). With Theorem A all these conditions are equivalent if $Z$ is as in (a) or (b). Subspaces of spaces of type (a), (b) are of the same type, so it is enough to look at $X^*$. The examples are right:
$C(K)^*$ is an $L^1(\nu)$; $(C(K)/N)^*=N^\perp$; preduals of $L^1$; $L^p(\mu)^*=L^q(\mu)$, $1<q\le2$, embeds isometrically in an $L^1$ (constants independent of $p$); $L^\infty(\mu)^*$ is an $L^1(\nu)$; duals of C*-algebras. For complex lattices of cotype 2: such a lattice is 2-concave and has an equivalent lattice norm with 2-concavity constant 1, and then
$\bigl(\frac1{2\pi}\int\|z+e^{it}h\|^2dt\bigr)^{1/2}\ge\bigl\|\frac1{2\pi}\int|z+e^{it}h|dt\bigr\|\ge\bigl\|(|z|^2+\frac12|h|^2)^{1/2}\bigr\|\ge(\|z\|^2+\frac12\|h\|^2)^{1/2}$.

## 3. Fixes (none changes a statement)

- **C1 (citation; the only point of substance).** The printed text takes the density $\varphi$ from "K. Ball, Handbook I, Theorem 16" with $K=K(C_0M)$. At the source (author's version of the chapter) Theorem 16 is stated for *unit vectors* of $L^1$, without a constant and without proof. The functions $g_j=ix_j$ satisfy only $\beta/C_0\le\|g_j\|_1\le C_0M$. If one normalizes them, the upper estimate holds with $C_0^2M/\beta$, and then $K$, hence $C$, would depend on $\beta$; the order $\beta^{-2}$ would be lost.
  Correct reference: the little Grothendieck theorem for operators, G. Pisier, *Grothendieck's theorem, past and present*, Bull. Amer. Math. Soc. 49 (2012), 237-323 (arXiv:1101.4195), Theorem 5.2, applied to the adjoint $L^\infty(\nu)\to\ell^2$ of $c\mapsto\sum c_jg_j$. It gives $K=(\pi/2)^{1/2}C_0M$ for real scalars, for arbitrary norms of the $g_j$. (The theorem gives a finitely additive measure on the measurable sets; its singular part can be dropped, because the adjoint is weak*-to-weakly continuous.) Or use Lemma 3 of `blind_reconstruction_C.md`, which is self-contained ($K=\sqrt3\,C_0M$).
- **C2.** Say that $iz=0$ a.e. on $\{\varphi=0\}$ for all $z\in Z$ (true for the $g_j$, and it is a closed condition in $L^1$), so that all integrals are over $\{\varphi>0\}$; and that one may differentiate twice under the integral, because $(ih/\varphi)^2\varphi\in L^1(\nu)$.
- **C3.** $C_2=4L+1$; $V$ is finite by the bound in Section 2.
- **C4 (simplification, used on the sheet).** The argument of the complex case works for both scalar fields, if $\sigma$ denotes the invariant probability measure on the scalars of modulus 1 (for real scalars: mass $\frac12$ at $\pm1$) and the hypothesis is $\int W(y-h+\zeta h)d\sigma(\zeta)\ge W(y-h)+\kappa a_j^2$. In the real case this is weaker than the printed hypothesis (put $t=0,1,2$ in the convex function).
- **C5 (references).** For lattices: "isomorphic to a complex Banach lattice of cotype 2", with Davis-Garling-Tomczak-Jaegermann (1984); for C*-algebras Theorem 4.3 there (Haagerup). For the first also H. J. Lee, J. Math. Anal. Appl. 307 (2005), 86-101, Corollary 4.2.
- **C6.** Drop the line on $K(\ell^2)$ and Lust-Piquard's Theorem 3(d). The theorem is true for $X=K(\ell^2)$, but the family of all matrix units has no upper 2-estimate in $S_1$ ($\|\sum_{i\le n}e_{ii}\|_{S_1}=n$), so her theorem on matrices is not an instance.
- **C7.** The side remark on N139 is correct. (Read $X$ as the real space of real-valued functions of $U(\mathbb T)$. For $q<2$ use $\|\cdot\|_{q'}\le\|\cdot\|_2^{2/q'}\|\cdot\|_\infty^{1-2/q'}$ and $\|g\|_\infty\le\|g\|_U$. That $\inf_j\|\psi_j\|_{U(\mathbb T)^*}>0$ follows from $\inf_j\int|\psi_j|>0$ is again Kislyakov's theorem.) After the full answer to N139 it is not needed.

## 4. Theorem A and Theorem 2 of `coefficient-problem-u`: neither contains the other

**The two theorems.** *Theorem 2* there: $Y\subset L^2(\mu)$ is a Banach space on a probability space, $\|f\|_2\le\|f\|_Y$; for every $f$ with $\|f\|_\infty\le1$ and $\delta\in(0,\frac12]$ there is $g\in Y$ with $\|f-g\|_2\le\delta$, $\|g\|_Y\le A(\delta)$, where $A(\delta)=A\delta^{-\theta}$; and $\|\sum c_j\psi_j\|_2\le|c|$, $\int|\psi_j|d\mu\ge\beta'$.
Then for $\sum a_j^2\le1$ some $f\in Y$ has $|(f,\psi_j)|\ge a_j$ and $\|f\|_Y\le C$. It solves the problem for a pair $(X,(x_j))$ if there is a bounded linear map $\pi:Y\to X/N$, $N=\{F\in X:x_j(F)=0\ \forall j\}$, with $x_j(\pi f)=(f,\psi_j)$ for all $f\in Y$ and all $j$ (the $x_j$ act on $X/N$, with the same norms of all linear combinations). I call this a *transfer*. In 4.0 and 4.2 only $A(\delta)<\infty$ is used, so they also apply to the version of Theorem 2 with larger costs that is now on the sheet N139.

**4.0.** If there is a transfer, then for all finitely supported $c$ and $0<\delta\le\frac12$
$$\int\Bigl|\sum c_j\psi_j\Bigr|d\mu\le\delta|c|+\|\pi\|A(\delta)\Bigl\|\sum c_jx_j\Bigr\|_{X^*}.\qquad(*)$$
(For $|f|\le1$ take $g$ as above; $|\int f\psi|\le\|f-g\|_2\|\psi\|_2+|(g,\psi)|$ and $(g,\psi)=(\sum c_jx_j)(\pi g)$ for $\psi=\sum c_j\psi_j$.)

**4.1. Theorem A does not contain Theorem 2.** Theorem 2 applies to $X=U(\mathbb T)$ with all characters. *The closed span $Z$ of the characters in $U(\mathbb T)^*$ has no equivalent 2-uniformly PL-convex norm.* Proof. Let $e_n(F)=\hat F(n)$ and $f(w)=\sum_{n\ge0}w^ne_n\in Z$, $|w|<1$; so $f(w)(F)=\sum_{n\ge0}\hat F(n)w^n$, and by summation by parts $\|f(w)\|\le1$ (the partial sums of $F$ over the intervals $[0,n]$ are bounded by $\|F\|_U$).
For $F_w(z)=(z-w)/(1-\bar wz)$ we have $\hat F_w(0)=-w$, $\hat F_w(n)=(1-|w|^2)\bar w^{n-1}$ for $n\ge1$, so $\|F_w\|_U\le3$, and $F_w'(w)=(1-|w|^2)^{-1}$. Hence $\|f'(w)\|\ge\frac13(1-|w|^2)^{-1}$.
If $|||\cdot|||$ is an equivalent norm with constant $k$, then $k\int_{\mathbb D}(1-|w|^2)|||f'(w)|||^2dA\le4\pi\sup|||f|||^2$ (Remark 2 in `AUDIT.md` of this target; I checked this computation: mean over circles, distributional inequality $\Delta|||f|||^2\ge k|||f'|||^2$, Green's formula with the weight $r^2-|w|^2$). But $\int_{\mathbb D}(1-|w|^2)^{-1}dA=\infty$. $\square$
*Real scalars* (real functions, the system $1,\sqrt2\cos n\theta,\sqrt2\sin n\theta$): the complexification of the closed real span $Z_{\mathbb R}$ is isomorphic to $Z$. If $Z_{\mathbb R}$ were isomorphic to a subspace of $L^1(\nu)$, or to a 2-uniformly convex $(E,|\cdot|)$, then $Z$ would be isomorphic to a subspace of complex $L^1(\nu)$, or to $E_{\mathbb C}$ with the norm $\bigl(\frac1{2\pi}\int|\mathrm{Re}(e^{i\theta}z)|^2d\theta\bigr)^{1/2}$; both are 2-uniformly PL-convex. So (b) does not apply either.

**4.2. Theorem 2 does not contain Theorem A.** *Case (a).* Let $X$ be the C*-algebra $\overline{\bigcup_kM_{2^k}}$ (infinite tensor product of $M_2$), $\tau$ its trace, $w_1,w_2,\dots$ the tensor products of the four Pauli matrices with almost all factors equal to 1, and $x_j(F)=\tau(Fw_j)$.
Then $\|\sum c_jx_j\|_{X^*}=\|\sum c_jw_j\|_{L^1(\tau)}\le|c|$, $\|x_j\|=1$, and Theorem A (a) applies. *There is no transfer.* Suppose there is one. Let $n=2^k$; the $n^2$ products with nontrivial factors only in the first $k$ places are an orthonormal basis of $M_n$ in $L^2(\tau)$. Let $\xi,\eta$ be independent and uniformly distributed on the unit sphere of $\mathbb C^n$, $z=\sqrt n\,\xi\eta^*$, $c_j=\tau(zw_j^*)$. Then $z=\sum_{j\le n^2}c_jw_j$, $|c|=\|z\|_{L^2(\tau)}=1$ and $\|z\|_{L^1(\tau)}=n^{-1/2}$.
For fixed $t$ in the probability space, $\sum_jc_j\psi_j(t)=\tau(zB^*)=n^{-1/2}\eta^*B^*\xi$ with $B=\sum_j\overline{\psi_j(t)}w_j$, $\|B\|_{HS}^2=n\sum_{j\le n^2}|\psi_j(t)|^2$. We have $E|\eta^*B^*\xi|^2=n^{-2}\|B\|_{HS}^2$ and $E|\eta^*B^*\xi|^4\le4(E|\eta^*B^*\xi|^2)^2$, hence $E|\cdot|\ge\frac12(E|\cdot|^2)^{1/2}$ and
$$E\Bigl|\sum_jc_j\psi_j(t)\Bigr|\ge\frac12\Bigl(\frac1{n^2}\sum_{j\le n^2}|\psi_j(t)|^2\Bigr)^{1/2}\ge\frac1{2n^2}\sum_{j\le n^2}|\psi_j(t)|.$$
Integration in $t$ gives $E\int|\sum c_j\psi_j|d\mu\ge\beta'/2$. So for some $z$ the left side of $(*)$ is $\ge\beta'/2$, while with $\delta=\beta'/4$ the right side is $\frac{\beta'}4+\|\pi\|A(\beta'/4)n^{-1/2}$. For large $n$ this is a contradiction. $\square$ (For $X=M_n$ alone: every transfer has $\|\pi\|A(\beta'/4)\ge\frac{\beta'}4\sqrt n$.)
*Case (b), 2-uniformly convex.* The same with $X=L^4(R,\tau)_{sa}$, $R$ the hyperfinite factor with trace $\tau$, $X^*=L^{4/3}(R,\tau)_{sa}$ (2-uniformly convex by Ball-Carlen-Lieb), the same $w_j$ (they are self-adjoint) and $z=\sqrt n\,\xi\xi^*$: now $|c|=1$, $\|z\|_{L^{4/3}(\tau)}=n^{-1/4}$, and $E|\sum c_j\psi_j(t)|\ge26^{-1/2}\bigl(n^{-2}\sum_{j\le n^2}\psi_j(t)^2\bigr)^{1/2}$ by the formulas for the second and the fourth moment of $\langle B\xi,\xi\rangle$.

**4.3. The case of subspaces of $L^1$ does follow from Theorem 2, with a worse power of $\beta$.** Let $J:Z\to L^1(\nu)$, $C_0^{-1}\|z\|\le\|Jz\|_1\le C_0\|z\|$, $g_j=Jx_j$, and let $\varphi$, $K$ be as in C1. Put $\mu=\varphi\nu$ on $\{\varphi>0\}$ and $\psi_j=g_j/(K\varphi)$. Then $\|\sum c_j\psi_j\|_{L^2(\mu)}\le|c|$ and $\int|\psi_j|d\mu\ge\beta'=\beta/(KC_0)$. Let $H$ be the closed span of the $\overline{\psi_j}$ in $L^2(\mu)$.
For $F\in X$ we have $|\sum c_jx_j(F)|\le\|F\|\,\|\sum c_jx_j\|\le C_0K\|F\|\int|\sum c_j\psi_j|d\mu$; so there is $v(F)\in H$ with $(v(F),\psi_j)=x_j(F)$ for all $j$ and $\|v(F)\|_2\le C_0K\|F\|$. Let $Y=H^\perp\oplus v(X)$ with the norm $\|u+v\|_Y=\|u\|_2+C_0K\inf\{\|F\|:v(F)=v\}$. This is a Banach space, and $\|\cdot\|_2\le\|\cdot\|_Y$.
*Bounded functions are approximated at a bounded cost:* let $|f|\le1$, $f=u+v$, $u\in H^\perp$, $v\in H$. The functional $z\mapsto\int fJz\,d\nu$ on $Z$ has norm $\le C_0$. By the theorems of Hahn-Banach and Goldstine there are $F_\alpha\in X$, $\|F_\alpha\|\le C_0$, with $x_j(F_\alpha)\to\int fg_jd\nu=K(v,\psi_j)$ for all $j$; so $v(F_\alpha)/K\to v$ weakly in $H$, and by Mazur's theorem some $F$ with $\|F\|\le C_0$ has $\|v(F)/K-v\|_2\le\delta$. Then $g=u+v(F)/K$ satisfies $\|f-g\|_2\le\delta$ and $\|g\|_Y\le1+C_0^2$.
So Theorem 2 holds for $Y$ with $A=1+C_0^2$ and any $\theta>0$, and a solution $f=u+v(F)$ in $Y$ gives $|x_j(F)|=|(f,\psi_j)|\ge a_j$. This proves the $L^1$ case (for real and for complex scalars), with the constant of Theorem 2, which is of order $\beta^{-3-\varepsilon}$, in place of $\beta^{-2}$. $\square$

**Summary.** Theorem 2 admits a cost $A(\delta)$ that tends to infinity, but its lower bound is an $L^1(\mu)$ norm; Theorem A admits other convexity, but only a bounded cost. $U(\mathbb T)$ needs the first, C*-algebras need the second. Both belong on the sheets N141 and N142. A common generalization (vectors $y_j$ in a space of type (a) or (b) with $\|\sum c_jy_j\|\le\delta|c|+A(\delta)\|\sum c_jx_j\|_{X^*}$) is not claimed.

## 5. Cited theorems, checked at the source

| Theorem | Source | Result |
|---|---|---|
| Little Grothendieck theorem | Ball's chapter, Theorem 16 (text read) | not in the form that is needed, see C1; Pisier's survey, Theorem 5.2 (text read), is |
| $L^1$, trace class, duals of C*-algebras are 2-uniformly PL-convex; $L^1/H^1_0$ has no such norm | Davis-Garling-Tomczak-Jaegermann 1984 | paper not accessible; quoted in this form, with numbers (Corollary 4.2, Theorem 4.3), in arXiv:1701.03823, p. 10, and by Bourgain-Davis 1986, Section 3 (both read). Short proofs: for $L^1$ in `blind_reconstruction_B.md`, 9.3; for $L^1/H^1_0$ Remark 2 of `AUDIT.md` |
| $L^1/Y$, $Y$ reflexive | Bourgain-Davis 1986, Theorem 3.2, p. 512 (read) | as quoted |
| Helly, Goldstine, Kakutani, embedding of $L^q$ in $L^1$, Pitt | textbooks | used correctly |
| The device $\sum\frac1{m(m+1)}V_{\delta_m}$ | Nazarov 1997, Part 3 (author's text read) | credited correctly |

*Observation (my own, not checked by anybody else; not for the sheets).* If $\mathbb Z\setminus\Lambda$ is a $\Lambda(q)$-set for some $q>1$, then the dual of $C_\Lambda=\{f\in C(\mathbb T):\hat f=0\text{ off }\Lambda\}$ is $(L^1/L^1_E)\oplus_1M_s(\mathbb T)$, $E=-(\mathbb Z\setminus\Lambda)$, and $L^1_E=L^q_E$ is reflexive. So by Theorem 3.2 of Bourgain-Davis it is of type (a), and N141, N142 have positive answers for these $C_\Lambda$ and all complex Bessel systems.

## 6. Novelty

Searched on 22 December 2026, 01:19-01:22 PT, after both proofs were on file: six web searches (Ball's question and cotype 2; Bang's argument with complex uniform convexity and C*-algebras; the coefficient problem in Banach spaces 2024-2026; maximal signs in uniformly convex spaces; the duality question; a thesis on the coefficient problem), and the list of the works that cite Lust-Piquard 1997 (13 titles) and Davis-Garling-Tomczak-Jaegermann 1984 (125 titles).
Looked at: *Plank problems, Hadamard matrices and Lipschitz maps* (thesis, Warwick, September 2026; planks and cotype, but only Nazarov's theorem for $L^1$ is quoted), G. Ajjanagadde's thesis (MIT 2020; Nazarov's theorem on $\mathbb Z_n$), arXiv:1911.08052 (signings of matrices), arXiv:2503.14133 and 2605.06025 (characters), Verreault's survey (§5.3: only $L^1$), Ball's chapter (§3.4: the question). No version of Theorem A was found.
**Verdict: new as far as I can tell. Credits that must stand on the sheet:** Bang's method and the passage from $L^\infty(T)$ to $C(T)$ are Nazarov's; the little Grothendieck theorem; the convexity theorems of Davis-Garling-Tomczak-Jaegermann and Haagerup.

## 7. Special cases and numerics

$X$ finite-dimensional, $X$ reflexive, one vector, zero coefficients, $k$ or $s\to0$: consistent. $X=c_0$: an infinite family with $\|x_j\|\ge\beta$ and an upper 2-estimate does not exist (Pitt). The merely normed space $X=\mathrm{span}\{\psi_j\}\subset L^2$ satisfies the hypotheses on $Z$ but is not large; completeness of $X$ is used exactly once, for $F=\sum p_mf_m\in X$. So the proof uses what it must.
Numerical checks (scratch programs outside the repository, evidence only): `blind_reconstruction_C.md`, Section 8; the moments in 4.2 for $n=2,4,8$ (second moments agree to 0.3 percent, first moments are above the bounds); the reduction 4.3 for 25 random families in $\ell^1_d$.

## 8. Accepted wording for the sheets

On the sheet N141 an item (viii) (spaces that approximate the bounded functions; prepared by the recorder of N139) will stand before the new item. The numbers below assume this.

**N141, new item (ix).**

```latex
\item[(ix)] \emph{A condition on the span of the $\psi_j$ in $X^*$.} Let $X$ be a real or complex Banach space, let $x_1,x_2,\ldots\in X^*$ satisfy
$\|\sum_jc_jx_j\|\le M(\sum_j|c_j|^2)^{1/2}$ for all finitely supported $(c_j)$ and $\|x_j\|\ge\beta>0$ for all $j$, and let $Z$ be the closed linear span of the $x_j$ in $X^*$.
Suppose that $Z$ is isomorphic
(a) for complex scalars, to a $2$-uniformly PL-convex space (see (iv)); or
(b) for real scalars, to a subspace of some $L^1(\nu)$, or to a space whose norm satisfies the last inequality in (iv).
Then for all $a_j\ge0$ with $\sum_ja_j^2\le1$ some $F\in X$ has
\[
|x_j(F)|\ge a_j\quad\text{for all }j,\qquad\|F\|_X\le C\beta^{-2},
\]
where $C$ depends only on $M$, on the isomorphism constant and on the constant of convexity. For a Bessel system and $x_j=(\,\cdot\,,\psi_j)$ the upper estimate holds with $M=1$. So, if $Z$ is of this kind,
the following are equivalent: $\inf_j\|\psi_j\|_{X^*}>0$; (D); $X$ is large; $X$ is finitely $C$-large for some $C$. Hence N141 and N142 have positive answers for $X$ and all Bessel systems whenever $X^*$ itself is
of this kind. Examples for complex scalars: $C(T)$ with compact $T$, all $C^*$-algebras \cite[Theorem~4.3]{DGT}, all $X$ for which $X^*$ is isomorphic to a complex Banach lattice of cotype~$2$ \cite{DGT}. Examples for
real scalars: all $X$ for which $X^*$ is isomorphic to a subspace of some $L^1(\nu)$, such as $L^p(\mu)$, $2\le p\le\infty$ (with a constant that does not depend on $p$), $C(T)$, the quotients of $C(T)$, and the
preduals of $L^1$-spaces. Here $X$ need not be a dual space, and the $\psi_j$ need not be represented in a predual; so (ix) contains (iv), except for the explicit constant. Neither of (viii) and (ix) contains the
other: (ix) does not apply to $X=U(\T)$ with the characters, and (viii) does not apply to general $C^*$-algebras.
```

*Proof on the sheet:* Lemma W in the simplified form C4, then the functions $W$; it fits on one page. *Credits:* "(ix) joins Bang's argument to the device by which Nazarov passes from $L^\infty(T)$ to $C(T)$ \cite[Part~3]{N97}; for $L^p$ and $C(T)$ it is his theorem. In this generality it is new as far as we can tell."

**N141, what remains open.** "FD-Q3 and N142, hence N141 itself, for real and for complex scalars. In a counterexample the closed span $Z$ of the $\psi_j$ in $X^*$ cannot be of the kind described in (ix). Open in particular: spaces for which $Z$ has cotype $2$ but is not of this kind (then $\inf_j\|\psi_j\|_{X^*}>0$ implies (D), and we do not know whether $X$ is large). For real scalars this includes the self-adjoint parts of $C^*$-algebras."
The sentence on $H^\infty$ and the disc algebra (Bessel systems in $L^2(\mathbb T)$, answer to N140) stays.

**N142, new item (vii).**

```latex
\item[(vii)] \emph{A condition on the span of the functionals.} Let $Z$ be the closed linear span in $X^*$ of the functionals $f\mapsto(f,\psi_j)$. If $Z$ is isomorphic to a $2$-uniformly PL-convex space (complex scalars),
or to a subspace of some $L^1(\nu)$ or to a $2$-uniformly convex space (real scalars), then every finitely $C$-large $X$ is large. Indeed, finite $C$-largeness for one-point sets gives $\|\psi_j\|_{X^*}\ge1/C$ for all $j$,
and in this case this lower bound alone implies largeness, with a constant of order $C^2$ (see item (ix) of the sheet of N141, also for the definitions and the proof). So the answer is yes for all Bessel systems if
$X^*$ itself is of this kind: for real scalars if $X^*$ is isomorphic to a subspace of some $L^1(\nu)$, for example for $C(T)$ and its quotients; for complex scalars for all $C^*$-algebras and for all $X$ for which $X^*$ is
isomorphic to a complex Banach lattice of cotype~$2$.
```

*Optional, also accepted (Lemma W as a principle):* "The proof gives a criterion. Suppose that there are $L,\kappa>0$ such that for all $a_j>0$ with $\sum_ja_j^2\le1$ there is a convex function $W$ on $Z$, with Lipschitz constant $L$ on the ball of radius $2$, for which $\int W(y-h+\zeta h)\,d\sigma(\zeta)\ge W(y-h)+\kappa a_j^2$ for all $j$ and all $y=\sum_i\zeta_ia_ix_i$ with $|\zeta_i|=1$, where $h=\zeta_ja_jx_j$, $x_i=(\,\cdot\,,\psi_i)$, and $\sigma$ is the invariant probability measure on the scalars of modulus $1$. Then $X$ is large. So whenever finite largeness is obtained by Bang's method with a convex function of this kind, it passes to infinite systems."

**N142, what remains open.** "The question in general; a counterexample needs, besides the properties listed, a closed span $Z$ that is not of the kind in (vii)." The test cases $C_\Lambda$ with systems other than the characters stay on the sheet.

**Head lines and `our_status`.** Accepted: "the conjecture is true for all Bessel systems if the closed span of the $\psi_j$ in $X^*$ is isomorphic to a 2-uniformly PL-convex space (complex scalars; for example $C(T)$, all C*-algebras, $L^p$ for $2\le p\le\infty$), or to a subspace of $L^1$ or a 2-uniformly convex space (real scalars; for example $L^p$, $2\le p\le\infty$, $C(T)$ and its quotients)". Status words: N141 and N142 stay *open, partial*.
*Not accepted:* "true for all spaces whose dual has cotype 2"; "true for C*-algebras" without the words "complex scalars".

## 9. Not checked

`extension_predual_of_Hinfty.md` (Theorem B, and the remark there that Lemma W gives all systems in the dual of the disc algebra) is not part of this audit; nothing here depends on it. The original paper of Davis, Garling and Tomczak-Jaegermann was not accessible to me.
