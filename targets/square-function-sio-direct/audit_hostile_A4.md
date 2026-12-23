Curated by Paata Ivanisvili

# Hostile audit of `constructor_A4.md` (duality s ↔ d−s for positive pairs)

Audited file: `targets/square-function-sio-direct/constructor_A4.md`, md5 dc5ae677a14710a52c5f63b6ac2ae6ca (`MAIN_READY_A4.txt`). Audit: 22 December 2026, 06:17–06:42 PT; final. No `blind_*` file of the target was opened before this report was finished. Notation of the audited file: [N] = `targets/riesz-null-forms-integer/constructor_A.md` (verified), [N2] = `constructor_A2.md` there, [A3] = `constructor_A3.md` here, [I] = `targets/riesz-square-function/`. Own programs: `code_audit_A4/`.

## 1. Verdicts

| claim | verdict |
|---|---|
| Theorem 1 (duality; formula for the multipliers) | **VALID** (three corrections of wording, F1–F3) |
| Corollary 2 (all real $s>1$, all $d$ with $0<d-s\le13$) | **VALID** |
| Corollary 3 (14 dual pairs; all real $s$ for $d\le51$, all integers for $d\le53$) | **VALID** (F4) |
| Consequences for N037, N041, N045, N050, N056 | **VALID WITH FIXES** (F5–F7: wording) |
| Consequence for N058 and the sheet text of Section 7 | **VALID WITH FIXES** (F8, F9: wording; it rests on parts 2 and 3) |
| Remarks 2 and 3 of Section 5 | Remark 2 correct; Remark 3 is a sketch with numerics, must not be used on a sheet as a result |

No mathematical gap was found.

## 2. The proof, step by step

**Step 1 (derivatives, removal of low exponents): correct.** All monomials have $a+b+c=-\kappa$. For $|\xi|<|\eta|$ the expansion of $R^c$ is the Gegenbauer series $|\eta|^{2c}\sum_n C_n^{(-c)}(\cos)\,(|\xi|/|\eta|)^n$; for $|\xi|\le\frac12|\eta|$ it converges with all derivatives. For fixed $\eta$ and fixed direction of $\xi$ the function is a finite sum of generalized powers of $|\xi|$ with exponents $2a_i+n$, up to any given order. Hence (A2), which holds for degenerate triangles too, forces the coefficient of every exponent $<1-\kappa$ to vanish for every direction, and therefore identically. (The cancellation may involve several $i$ with different $a_i$ whose differences are half-integers; the text sums over all $(i,n)$ with the same $2a_i+n$, as it must.) With $n_i=\min\{n\ge0:2a_i+n\ge1-\kappa\}$ the Leibniz rule gives the exponent $2a_i-|\alpha'|+\max(n_i-|\alpha''|,0)\ge1-\kappa-|\alpha|$ for $\alpha'+\alpha''=\alpha$. Homogeneity gives the power $-\kappa-1-|\beta|$ of $|\eta|$. The other two regions differ by the names of $P,Q,R$ only.

**Step 2 (convergence, (A2) for $D$): correct.** $\mathbf B\in L^1_{loc}(\mathbb R^{2d})$ needs $\kappa-1<d$ and $2\kappa<2d$; it is homogeneous, so it is a tempered distribution. The supports of $\theta_1,\theta_2,\theta_3$ are disjoint, and $j<k$ on the support of $\theta_1$. $|\widehat{\mathbf B_{jk}}|\lesssim2^{jd+j(1-\kappa)}2^{kd-k(\kappa+1)}=2^{j(s+1)}2^{k(s-1)}$ with the decay stated. The sum over $k$ of $2^{k(s-1)}(1+2^k|v|)^{-N}$ converges for $k\to-\infty$ because $s>1$: this is the only place where $s>1$ (that is, $\kappa<d-1$) is used, and it is necessary for (A2). Both cases $|v|\le|u|$, $|v|>|u|$ give $M^{-s-1}m^{1-s}$, since $M\le2\max(|u|,|v|)$. The majorant is locally integrable in $\mathbb R^{2d}$ ($s-1<d$, $2s<2d$), so the partial sums converge in $L^1_{loc}$ with a polynomial bound, hence in $\mathcal S'$, to the function; no measure on $u=0$, $v=0$ or $u=v$ can appear. $\theta_2\mathbf B$ gives a function that is singular at $u=0$, $\theta_3\mathbf B$ one that is singular at $u=v$. $\theta_0\mathbf B$ is homogeneous of degree $-2\kappa\in(-2d,0)$ and smooth off $0$; its transform is homogeneous of degree $-2s>-2d$ and smooth off $0$, so it has no part supported at $0$. Symmetry, reality and invariance under $O(d)$ are correct, also for $d=3$; $d\ge3$ is automatic, because $1<\kappa<d-1$.

**Step 3 ((A1), change of variables): correct.** I recomputed both substitutions. For $\mathbf D(-u,v-u)$: the kernel in the new variables is $B(\hat R,\hat Q,\hat P)=B(\hat Q,\hat R,\hat P)$, for $\mathbf D(-v,u-v)$ it is $B(\hat R,\hat P,\hat Q)=B(\hat P,\hat R,\hat Q)$: these are the two other vertices of the frequency triangle. $K_\kappa(\xi)\cdot K_\kappa(\eta)$ is locally integrable ($\kappa<d$), and its transform is $(ia)(-ia)K_s(u)\cdot K_s(v)=a^2K_s(u)\cdot K_s(v)$. Both sides are continuous on $\mathcal T$, so the identity of distributions is an identity of functions on $\mathcal T$. $c_D=c_Ba^2>0$.

**Step 4 (multipliers): correct.** $f^\natural$ is a Schwartz function that does not vanish near $0$ and has no compact support, so the representation of [N], 2.2 has to be extended; the text does it correctly: $h(t,\omega)=e^{(d-\kappa)t}f^\natural(e^t\omega)$ decays at both ends because $0<\kappa<d$, and Young, Funk–Hecke and Plancherel need only $h\in L^2$ and $\sup_\omega\iint|\beta|<\infty$. Formula (2.1) with its constant: Hecke's identity for $P_l(\xi)e^{-t|\xi|^2}$, multiplied by $t^{(l+a)/2-1}$ and integrated over $t$, gives exactly the constant of the text for complex $a$ with $0<\operatorname{Re}a<d$ and all $l\ge0$. $|g_l(-\tau)|=|g_l(\tau)|$; the test functions $\phi(|u|)Y_{lm}$ isolate one $(l,m)$, and concentration at $\pm\tau_0$ is legitimate, since both sides are continuous of polynomial growth and even.

**Step 5 ((A3)): correct.** For real $\tau$ the quotient of Gamma functions has no zeros or poles ($l+s>0$, $l+\kappa>0$ for all $l\ge0$) and is comparable to $(1+|\tau|)^{s-\kappa}$ with constants that depend on $l$. So all lower bounds pass to $D$: $b_l\ge c_l\tau^2(1+|\tau|)^{-N_l}$ for all $l$ including $l=0$ and $b_1\ge c_1(1+|\tau|)^{-N_1}$ near $\tau=0$. (A3) admits constants $c_l,N_l$ without uniformity in $l$, so nothing is lost. For integers $s$ the exact zero of $b_l$ at $\tau=0$ for even $l$ is kept, as it must be (planes).

**Corollary 2: correct.** $\kappa=13<d'-1$ for $d'\ge15$, and the form of order 13 has $K=1$, so [N], Proposition 2.5 gives (A3)$_{d'}$ for all $d'\ge15$ (condition $d'>14$). With $d'\ge\max(15,s+14)$, $s'=d'-13$, $j=s'-s$: $j\ge1$; $j\le d'-d$ is equivalent to $d-s\le13$; $d<d'$; $1<s'-j=s<d$. These are the hypotheses of [N], Theorem 3(ii). Its proof ([N], Lemmas 3.3, 3.4) uses only (A1)–(A3) and continuity, not the form of the kernel, so it applies to $D$.

**Corollary 3: correct.** The list of 14 dual pairs is right; $s_1<d_1-1$ in all cases. Own program with exact rational end points, open and closed ends (`aud1_coverage.py`): all real $s$ for $d\le51$; first uncovered real $s$: $d=52$, the non-integers in $(18,33)$; all integers for $d\le53$; first uncovered integers: $d=54$, $s=20,\dots,34$. The constructor's program gives the same sets.

**Use of the pairs.** [N], Theorem 2 and Section 7, and Theorem I and Corollary J of [A3] use a kernel only through (A1)–(A3) and continuity (I checked each place where the kernel enters). So they apply to $D$, which is in general not a finite sum of monomials.

## 3. Independent checks

1. **Exact test for a whole family.** For the kernel $VL_0$ of [I] of order $\kappa$ (real, $1<\kappa<d-1$), with $\Delta=\frac d2+1$, $H=\frac{\kappa+1}2$, $x=\frac{l-1}2$, $\eta=\frac\tau2$: $b_l=\pi^{d/2-1}\tau\frac{\Gamma(\Delta-H)}{\Gamma(H-1)}\operatorname{Im}\frac{\Gamma(x-i\eta)\Gamma(x+H+i\eta)}{\Gamma(x+\Delta+i\eta)\Gamma(x+\Delta-H-i\eta)}$ and $c_B=2(\kappa-1)$. The factor of Theorem 1 is $\pi^d2^{2s}|\Gamma(x+\Delta-H+i\eta)/\Gamma(x+H+i\eta)|^2$; multiplication turns the quotient into the one with $\Delta-H=\frac{s+1}2$ in place of $H$. So the dual of $VL_0^{(\kappa)}$ is $\pi^d2^{2s}\frac{\Gamma(\Delta-H)\Gamma(\Delta-H-1)}{\Gamma(H-1)\Gamma(H)}\,VL_0^{(s)}$, whose vertex constant is $4(H-1)\pi^d2^{2s}\Gamma(\Delta-H)^2/\Gamma(H)^2=c_Ba^2$: exactly the constant of Step 3. This confirms the constants and Steps 3 and 4 for real exponents, by an identity that was proved in [I] without Fourier duality. (400 random $(\kappa,d,l,\tau)$: relative error $<10^{-38}$, `aud3_exact_and_size.py`.)
2. **Vertex sums with the absolute constant** (`aud2_vertex_sum.py`). For odd $\kappa$ the multipliers of $D$ are rational functions of $\tau$; I computed $D$ from them by residues and the sum over $l$ in multiprecision, and compared the vertex sum with $c_Ba^2p_s$, without any fit. Orders $\kappa=5,7$ ($VL_0$ and the form of order 5), the form of order 13 with $d=15,19,27,41$ (dual pairs $(2,15)$, $(6,19)$, $(14,27)$, $(28,41)$), Table 2 with $(15,56)\to(41,56)$ and $(21,53)\to(32,53)$, which are new pairs: relative error at most $3\cdot10^{-46}$ for all $34$ triangles, while the single values have different signs.
3. **Size** (`aud3_exact_and_size.py`; $\kappa=5$ with $d=7,10$; $\kappa=13$ with $d=15$, shortest side at the vertex only): $|D|M^{s+1}m^{s-1}/c_D$ stays bounded when the shortest side tends to $0$; at the vertex it tends to a constant near $1$ ($m/M$ down to $10^{-3}$), opposite to the vertex it is between $1.5$ and $10$ ($m/M$ down to $0.03$).
4. **Consistency with the obstruction.** [N2], Theorem 6 excludes $s\ge62$, $d-s\ge36$ and $s\ge32$, $d-s\ge60$; Corollaries 2 and 3 do not meet these sets, and the two sets are almost dual to each other, as they should be.

## 4. Required fixes (all minor, fully specified)

- **F1** (Step 2, first sentence). Replace "bounded at infinity in the mean; it is a tempered distribution" by "homogeneous; hence it is a tempered distribution".
- **F2** (formula (2.1)). The cited theorem is for real exponents and $l\ge1$. Add: "for complex $a$ by analytic continuation, for $l=0$ it is the formula for Riesz potentials; or directly: integrate Hecke's identity for $P_l(\xi)e^{-t|\xi|^2}$ against $t^{(l+a)/2-1}dt$".
- **F3** (Theorem 1). "$a,b,c$ real" with $a+b+c=-\kappa$; say that (A2) is assumed for all triples in $\mathcal T$, degenerate ones included (it is used in Step 1).
- **F4** (proof of Corollary 3). The forms of Table 2 have integer exponents, not only real ones.
- **F5** (Consequence (b)). [N], Theorem 2 is for $s>1$: write "for integers $n\ge2$ with $d-n\le13$" ($n=1$ is classical), and "for $s>1$" in N041, N045, N056.
- **F6** (open range). "Open are only pairs with $s>13$, $d-s>13$, $d\ge52$" is right, but not all of them are open: for $52\le d\le57$ further pairs are settled by Corollary 3, in particular all integers $s$ for $d=52,53$. On the sheets: "open: $s>13$, $d-s>13$, $d\ge52$, except for some further pairs, among them all integers $s$ if $d\le53$".
- **F7** (kernels on the sheets). For the pairs that come from Theorem 1 the kernel of the identity of N041 and of the criterion of N037 is $D$ (explicit through its multipliers), not a finite sum of monomials. A sheet that speaks of explicit rational kernels has to say this.
- **F8** (Section 7, N058). "this is known for $s\le13$ and for $d\le50$": write "this is proved on the sheet of N041"; the range $s\le1$ comes from part 1, $s>1$ from parts 2 and 3 and this part.
- **F9** (Section 7). In "Open, as direct implications" add the exception of F6.

## 5. Novelty

Searches (22 December 2026, 06:33–06:36 PT): arXiv (Menger curvature with Fourier transform; Riesz transforms with symmetrization, three points, codimension, odd kernels, Wolff energy), Crossref, zbMATH, two web searches. Papers on the symmetrization of Riesz kernels (Prat; Mateu–Prat–Verdera; Chousionis–Prat; Chousionis–Prat–Tolsa) use the signs of the vertex sum in physical space for $s\le1$ or for special kernels; the codimension smaller than one is treated by other methods (Jaye–Nazarov–Reguera–Tolsa). None uses a passage from $s$ to $d-s$ for three-point kernels. The ingredients (transform of homogeneous harmonics, Plancherel on the cylinder) are classical. **Verdict: Theorem 1 and Corollaries 2, 3 are new as far as I can tell**, and so are the applications to N037, N041, N045, N050, N056 for the new pairs with $1<s<d-1$, with the exceptions that are on the sheets already: for AD-regular measures and integers $s$ the statements follow, for all pairs, from the 2026 preprint on N046. For N058 the equivalences are known (Jaye–Nazarov–Tolsa); new is the direct proof.

## 6. Accepted wording for the sheets

*Range:* "for all real $s$ and all integers $d$ with $1<s<d$ and $\min(s,d-s)\le13$, for all $1<s<d$ if $d\le51$, and for all integers $1<s<d$ if $d\le53$."

*Open:* "$s>13$ and $d-s>13$ (so $d\ge52$ for real $s$, $d\ge54$ for integers), except for some further pairs with $d\le57$."

*Reason:* "The Fourier transform in the two variables $y-x$, $z-x$ maps a kernel for the order $s$ to a kernel for the order $d-s$: the vertices of the triangle go to the vertices of the triangle of frequencies with sum zero, positive definite kernels go to positive definite kernels, and the multiplier of degree $l$ is multiplied by $\pi^d2^{2(d-s)}|\Gamma(\frac{l+d-s+i\tau}2)/\Gamma(\frac{l+s+i\tau}2)|^2$. So the range $s\le13$ gives the range $d-s\le13$." (Do not write that the covered set is symmetric under $s\leftrightarrow d-s$: for non-integer $s$ this is not shown; the rules of [N] give $(39.5,54)$ but not $(14.5,54)$. See Section 7.)

*N058:* the text of Section 7 with F8 and F9.

## 7. Remark of the auditor (not needed, not checked by a second person)

Theorem 1 uses the special form of $B$ only through the derivative bounds of Step 1, and the same argument gives these bounds for $D$. So the class of kernels with (A1), (A3) and these bounds is closed under the duality. If [N], Theorem 3(ii) is shown to preserve the bounds, then a pair $(s',d')$ in this class with $d'-d\ge2$ gives $(s'-j,d)$ for *all* real $0\le j\le d'-d$ (the case $0<j<1$ by going to the dual and back). This would add non-integer $s$ for $d\ge52$, for example leave only the non-integers in $(19,33)$ for $d=52$; it does not change Corollary 2.
