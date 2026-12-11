# Hostile audit K — `constructor_K.md` (eleventh pass), reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor K, 2026-12-11 (started 06:34 UTC). Audited file: `constructor_K.md`, version 3 (final, 06:30 UTC),
**md5 656e678aaf69a76ef7e8c8c0dfb7578f** (checked before reading). Reference: `paper/reflectionless-products/main.tex` version 8
(§1.2 definitions, Lemma periodic, Corollary periodic, Lemma local(b), §15: Lemma potential, eq. (Pi), Lemma periodiccrit and its
proof, Lemma rearr, Prop. minrefl, Lemma nomerge, Lemma countable, proof of Theorem ND; Theorem IP*, Prop. straddle), `NOTE.md`,
`AUDIT.md` (through the eleventh-pass entry). I did **not** open `blind_statements_K.md` or any blind reconstruction of K.
Scratch code: `code_hostile_K/` (own Hurwitz-zeta evaluation and own Newton solver; nothing imported from `code_J/` or `code_K/`).
No git write command was run.

## Verdict summary

| claim | tag in K | verdict |
|---|---|---|
| K.1 straddle characterization (incl. (2.1), (a)⇔(b)⇔(c)) | [proved] | **VALID** |
| K.2 (a) $X,X^\pm\le\mathcal W$ everywhere | [proved] | **VALID** |
| K.2 (b) $\lvert\Phi_1\rvert\ge c_\beta\lvert z\rvert^{-\beta}$ | [proved] | **VALID** |
| K.2 (c), (c′) atom bounds, atom energy = straddle deficit | [proved] | **VALID** |
| K.2 (d) product bound | [proved] | **VALID** (summary must keep $r\le\frac18$) |
| K.2 (e) Frostman exponent $\beta/2$ | [proved] | **VALID WITH FIXES** (F1: restriction $\lvert I\rvert\le\frac1{16}$ missing in §0) |
| K.2 (f) discrete gap bound, virial identity | [proved] | **VALID WITH FIXES** (F2: define $D$ in the general parenthetical) |
| K.3 Cantor measures: bounded straddle function, infinite energy | [proved] | **VALID** (F3 wording) |
| K.4 PLG ⟹ (H1), $\nu_{\rm na}\le Mm_1$ | [proved] | **VALID** (KNOWN, elementary) |
| K.5 discrete approximation (Helly, Steps A–D) | [proved] | **VALID** |
| K.5′ PLG passes to limits | [proved] | **VALID** |
| K.6 (DG$_\kappa$) ⟹ PLG, (H1), $\nu(A'')>0$ | [conditional on (DG)] | **VALID as an implication**; correctly tagged (F4 wording) |
| K.6(b) bounded punctured energies ⟹ (H1) | [proved as implication] | **VALID as an implication**; correctly tagged |
| K.7 discrete maximum principle for the medium | [proved] | **VALID** |
| K.8 (LG$_\kappa$) ⟹ (NS) false under (H1) | [conditional on (LG)] | **VALID as an implication**; correctly tagged (F4, F5 wording) |
| K.9′ atom gap controlled by non-adjacent gaps | [proved] | **VALID WITH FIXES** (F6: parity hypothesis $W=(2p-1)m$ missing from §0; inessential, extension given) |
| §6 "continuum form of PLG" | [proved] | **VALID** |
| K.9, K.3-route | [failed] | correctly tagged |
| K.10, §7 | [numerical] | spot-check **reproduced** (see §N) |

**No fatal error found. Overall: VALID WITH FIXES (all fixes are wording, statement scope or attribution, F1–F7 below).** The main conditional
results (K.6, K.8) are correctly tagged; the smallest missing lemma (LG$_\kappa$) is correctly identified as open.

---------------------------------------------------------------------------------------------------------------

## K.1 (straddle characterization) — VALID

**Set-up and integrability.** For $0<|u-v|_{\mathbb Z}<\frac12$, $\Lambda(u,v)$ is the open short arc; for $|u-v|_{\mathbb Z}\in\{0,\frac12\}$,
$\Lambda=\emptyset$ and $\Phi_1(u-v)=0$ (Lemma periodic (i),(ii): $\Phi_1$ vanishes on $\mathbb Z$ and at $\frac12$). By (Phinbound),
$|\Phi_1(z)||z|_{\mathbb Z}\le 2|z|_{\mathbb Z}^{1-\beta}+C_0|z|_{\mathbb Z}\le 2+C_0$, so $\mathcal W_\nu\le(2+C_0)M^2$. The function
$(u,v,p)\mapsto|\Phi_1(u-v)|\mathbf 1[p\in\Lambda(u,v)]$ is Borel on $\mathbb T^3$: with $z=(u-v)\bmod 1$, the condition is
"$z\in(0,\frac12)$ and $(p-v)\bmod1\in(0,z)$" or "$z\in(\frac12,1)$ and $(p-u)\bmod1\in(0,1-z)$". Tonelli gives $\int X=\mathcal W_\nu$
(on the set $|u-v|_{\mathbb Z}=\frac12$ both sides vanish). ✔

**(2.1), sign/arc bookkeeping.** Checked all three cases. $z=(x-y)\bmod1\in(0,\frac12)$: $\Phi_1(z)>0$ (Lemma periodic(iii)), the short arc
is $(y,y+z)$ and $G(x)-G(y)=G(y+z)-G(y)=\int_y^{y+z}G'$ by periodicity. $z\in(\frac12,1)$: $\Phi_1(z)<0$, the short arc is $(x,x+1-z)$,
whose right end is $y+1\equiv y$; $G(y)-G(x)=\int_\Lambda G'$, so $\Phi_1(z)(G(x)-G(y))=|\Phi_1(z)|\int_\Lambda G'$. $z\in\{0,\frac12\}$: both vanish.
Fubini on $(\mathbb T^3,\nu\otimes\nu\otimes{\rm Leb})$: choose a Borel version of $G'$ (e.g. $\limsup$ of difference quotients); the
$p$-null set where $G'$ is undefined is null for the product measure; absolute integral $\le L\mathcal W_\nu$. ✔

**(c)⇒(b), (b)⇒(c), (b)⇒(a).** (c)⇒(b): $\int_{\mathbb T}G'=0$. (b)⇒(c): $G=\int_0^xh$ is periodic Lipschitz iff $\int h=0$; the
decomposition $\int(X-\mathcal W)h=\int X(h-\bar h)+\bar h(\int X-\mathcal W)$ uses $\int X=\mathcal W$ and $X\in L^1$; $h={\rm sign}(X-\mathcal W)$. ✔
(b)⇒(a) is exactly the hypothesis of Lemma periodiccrit. ✔

**(a)⇒(b): do Steps 1–3 of the paper's proof of Lemma periodiccrit use the hypothesis $\Pi_\nu\equiv0$?** I re-read the proof
(main.tex l. 2866–2883). Inputs actually used:
- Step 1: restricted growth (Lemma periodic(v), from periodicity), $g\in{\rm Lip}_0$, $\int g\,d\nu=0$ (for Lemma local(b) with $J=J_N$,
  $\operatorname{dist}(\operatorname{supp}g,\mathbb R\setminus J_N)\ge N-R_1>0$) and dominated convergence of $\int_{\mathbb R\setminus J_N}k(g\nu)\,d\nu\to0$. No use of $\Pi$.
- Step 2: periodicity of $\nu$, $\nu(\{a\})=0$ (exists: countably many atoms), $G$ = periodization of $g$. I re-checked the index count:
  for $x,y\in C_0=[a,a+1)$, $g(y+j)\ne0\Rightarrow j\in[-R_1,R_1-1]$; for $0\le m\le M_N=N-R_1-1$, $\Lambda_m=[-N,N-1-m]$ contains
  $[-R_1,R_1-1]$ and $[-R_1-m,R_1-1-m]$ (both need $m\le N-R_1$), and symmetrically for $m<0$; so the inner sums are $G(y)-G(x)$.
  The boundary block ($M_N<|m|<N+R_1$) has $<4R_1+2$ values of $m$, $\le4R_1$ nonzero terms each, $|k(x-y+m)|\le(M_N-1)^{-\beta}$. No use of $\Pi$.
- Step 3: dominated convergence with the bound $|\Phi^{(M_N)}(x-y)(G(y)-G(x))|\le L_G(2+C_0)$ from (Phinbound) for $0<|x-y|<1$, giving
  $D_N\to-\frac12\Pi_\nu(G)$ with $\Pi_\nu$ computed on $C_0^2$ (equal to $[0,1)^2$ by periodicity of the bounded integrand).
  **The hypothesis $\Pi_\nu(G)=0$ enters only in the very last "$=0$".**

So Steps 1–3 give $\ell_\nu(g)=-\frac12\Pi_\nu(G)$ for every $g\in{\rm Lip}_0$ with $\int g\,d\nu=0$, as K claims. K's choice $g=G\chi$
($\chi$ the hat function, $\sum_j\chi(\cdot+j)\equiv1$) has periodization $G$, and $\int_{\mathbb R}g\,d\nu=\sum_j\int_{[0,1)}G(y)\chi(y+j)\,d\nu(y)=\int_{[0,1)}G\,d\nu=0$
after subtracting the constant $\int_{[0,1)}G\,d\nu/M$ (which does not change $\Pi_\nu$). ✔

Numerical sanity check (`code_hostile_K/test1.py`, output `test1_phi_K1.txt`): on exact equilibria with 12 particles of weights
$\propto(5,1,1,2,1,3,1,1,1,4,1,1)$, $\beta=0.5,0.9$, $X$ equals $\mathcal W$ on every gap to relative $1.6\cdot10^{-15}$.

## K.2 — VALID (two minor scope fixes)

**(a)** For fixed $(u,v)$, $p\mapsto\mathbf 1[p\in\Lambda(u,v)]$ is l.s.c.; Fatou gives l.s.c. of $X$; $X=\mathcal W$ on a dense set, so
$X\le\mathcal W$ everywhere. For $\Lambda^+=[l,r)$ and $p_k\downarrow p$, $p_k>p$: $\mathbf 1[p\in\Lambda^+]\le\liminf\mathbf 1[p_k\in\Lambda]$ (both for $p=l$
and $p\in(l,r)$), so $X^+(p)\le\liminf X(p_k)\le\mathcal W$. ✔
**(b)** For $0<z<\frac12$ every term of the series of Lemma periodic(i) is positive; $(1-z)^{-\beta}\le(3z)^{-\beta}$ for $z\le\frac14$. ✔
**(c)** The ordered pairs $(a,y),(y,a)$, $y\in(a,a+\frac12)$, have short arc $(a,y)$, so $a\in\Lambda^+$; they carry $2w\,|\Phi_1(y-a)|\,d\nu(y)$
(also when $y$ is an atom). Adding the $X^+$ and $X^-$ bounds gives $w\int_{0<|y-a|<1/2}|\Phi_1|\,d\nu\le\mathcal W$. ✔
**(c′)** Checked the arc combinatorics: if $(a,a+\varepsilon)\cap S=\emptyset$ and $p\in(a,a+\varepsilon)$, an open arc of length $<\frac12$
with endpoints $l,r\in S$ contains $p$ iff $l<a<r$ or $l=a$ (going back from $p$ the first point of $S$ is $a$; going forward the
first point of $S$ is $\ge a+\varepsilon$); conversely $a\in\Lambda$ or $l=a$ forces $r\ge a+\varepsilon>p$. Only pairs in $S\times S$ matter
($\nu(\mathbb T\setminus S)=0$). $X$ is constant on $(a,a+\varepsilon)$, hence $=\mathcal W$ (K.1(c)). ✔ Remark (not an error): for a
discrete configuration, "the two one-sided potentials are equal" is exactly $E(q_i)=0$, consistent with Corollary periodic.
Numerically, $c_i\sum_{j\ne i}c_j|\Phi_1(q_i-q_j)|=\mathcal W-X(q_i)$ holds to $7\cdot10^{-16}$ (`test1_phi_K1.txt`).
**(d)** For $r\le\frac18$ the pairs have $|x-y|<2r\le\frac14$ and $p\in[x,y)$; (b) applies. ✔
**(e)** Median point $p$ of $\nu_{\rm na}|_I$ exists by continuity of the distribution function; $I\subset(p-2r,p+2r)$, $2r\le\frac18$. ✔
**F1 (scope).** §0 states "$\nu_{\rm na}(I)\le C_\beta\mathcal W_\nu^{1/2}|I|^{\beta/2}$" and the product bound without the restrictions
$|I|\le\frac1{16}$, $r\le\frac18$ of §3. Without a restriction the Frostman bound is false for long intervals ($\nu_{\rm na}(I)$ grows like
$|I|$). Add "$|I|\le\frac1{16}$" (or "$|I|\le1$, with another constant") and "$0<r\le\frac18$" to the summary.
**(f)** (i) If $\gamma_r<\frac12$ the short arc of the pair $(q_r,q_{r+1})$ is gap $r$; otherwise $\gamma_r>\frac14$. ✔ (ii) $X\equiv\mathcal W$ on each
gap and $\sum_r\mu_r=1$; $D_{ij}=\frac{c_i}2+c_{i+1}+\dots+c_{j-1}+\frac{c_j}2$; identity verified numerically to $10^{-17}$. ✔
**F2.** The parenthetical "for general periodic reflectionless $\nu$ with $M=1$, (a) gives $\iint|\Phi_1|D\le\mathcal W$" leaves $D$ undefined.
With $D(u,v)=\nu(\Lambda(u,v))+\frac12\nu(\{u\})+\frac12\nu(\{v\})$ it is correct, by integrating $\frac12(X^++X^-)\le\mathcal W$ against $\nu$
($\int X^+d\nu=\iint|\Phi_1|\nu([l,r))$, $\int X^-d\nu=\iint|\Phi_1|\nu((l,r])$). State this.

## K.3 (Cantor measures) — VALID

$\lambda=2^{-1/s}<\frac12$ since $s<1$; two maps of ratio $\lambda$ into $[0,\frac12]$ satisfy strong separation, so $\mu_0$ is Ahlfors
$s$-regular; for the periodization, balls of radius $\le\frac12$ meet at most two translates, so $\mu(B(x,\rho))\le2C\rho^s$ for all $x$. ✔
Straddle bound: a pair whose open short arc contains $p$ and has length in $[2^{-j-1},2^{-j})$ lies in $B(p,2^{-j})^2$; with
$|\Phi_1|\le2^{(j+1)\beta+1}+C_0$ there, $X_\mu(p)\lesssim\sum_j2^{j\beta}2^{-2js}<\infty$ uniformly in $p$ as $\beta<2s$ (the extra factor 2 in K
is harmless). Energy: $|u-v|^{-\beta}\ge c\sum_j2^{j\beta}\mathbf 1[|u-v|<2^{-j}]$ and $\mu\otimes\mu(|u-v|<2^{-j})\ge c2^{-js}\mu([0,1))$ on the
support, so the energy is $\gtrsim\sum2^{j(\beta-s)}=\infty$; the diagonal is $\mu\otimes\mu$-null. ✔ The logical conclusion ("no argument
that uses only $X^\pm\le{\rm const}$ can give (H1)") is correct; $\mu$ is not claimed to be reflectionless.
**F3 (wording).** "Every bound of §3(c)–(f)(i) uses only $X^\pm\le$ const": (c′) and (f)(ii) use the equality $X=\mathcal W$ on free
intervals; say "(c), (d), (e), (f)(i)". The tag "[failed]" for the route is appropriate.

## K.4 (PLG ⟹ (H1), $\nu_{\rm na}\le Mm_1$) — VALID; KNOWN (elementary)

Dyadic sum: $\int_{0<|\tau-t|<1}|t-\tau|^{-\beta}d\nu\le\sum_j2^{(j+1)\beta}\nu(\{0<|\tau-t|<2^{-j}\})\le2^\beta M\sum_j2^{-j(1-\beta)}$. ✔ (H1) with the
pairs at distance $\ge1$ bounded by $1$ and the diagonal excluded by $k(0)=0$. ✔ Density bound: $J\subset(t-|J|,t+|J|)$ for $t\in J\cap S$;
$\nu_{\rm na}(\{t\})=0$; decomposition of open sets; outer regularity of Lebesgue measure. ✔ $|S\cap[0,1)|\ge\nu_{\rm na}([0,1))/M$ since
$\nu_{\rm na}$ is carried by $S$. ✔ Periodicity is not needed. This is the standard Frostman-type energy estimate plus the standard
density comparison (e.g. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, 1995: §8 for energies, Thm 2.12 for
densities), with the self-interaction punctured.

## K.5 (discrete approximation) — VALID

- **Normalization and compactness.** Lemma rearr: $\mathcal I_n(T+c)=\mathcal I_n(T)$, so $T_n-T_n(0)$ is a minimizer. For $x=k+y$,
  $y\in[0,1)$: $T_n(x)=k+T_n(y)\in[k,k+1]$, so $|T_n(x)|\le|x|+1$. Helly + diagonal give pointwise convergence **at every point**
  (rationals first, then continuity points of the limit, then the countably many jumps). The limit is nondecreasing and satisfies
  $T(x+1)=T(x)+1$, so **$T\in\mathcal T$** ($\mathcal T$ imposes no continuity). ✔
- **Step A** holds along any sequence $m_k\to\infty$ (not only increasing), which is what Step B needs. ✔
- **Step B.** This is the delicate point (the $h_m=\varphi\circ T_m$ are discontinuous and $\mu_m\to\mu$ only weakly). The argument
  is correct: $h_m\le H^{\delta,N}\le\bar H^{\delta,N}\le H^{2\delta,N}$ for $m\ge N$ (the last because $H^{\delta,N}(x')\le H^{2\delta,N}(x)$ for
  $|x'-x|<\delta$); $\bar H^{\delta,N}$ is a bounded u.s.c. function on $\mathbb T$, hence a decreasing limit of continuous $\psi_k$, and
  $\limsup_m\int\bar H\,d\mu_m\le\inf_k\int\psi_k\,d\mu=\int\bar H\,d\mu$ (portmanteau, monotone convergence; only positivity of $\mu_m$
  is used). $H^{2\delta_k,N_k}$ decreases in $k$; at $x\notin D$ its limit is $\le h(x)$ — if not, pick $m_k\ge N_k$, $|y_k-x|<2\delta_k$ with
  $h_{m_k}(y_k)>h(x)+\varepsilon$, contradicting Step A. $\mu(D)=0$ ($D$ countable, $\mu$ non-atomic). Dominated convergence, then $-\varphi$. ✔
  The upper envelope is taken uniformly over $m\ge N$, which is why weak convergence against continuous functions suffices.
- **Step C.** "Every $p$ lies in $P_n$ for large $n$" follows from $\sum_{(P\setminus P_n)\cap[0,1)}w_p\to0$, $P_n$ increasing and $w_p>0$. Pointwise
  convergence at atoms that are jump points of $T$ is available because Helly gives convergence everywhere. ✔ Transfer formula
  $\int_{[0,1)}\varphi\,d(S_\#\rho)=\int_{[0,1)}\varphi\circ S\,d\rho$: from Lemma rearr(a) ($S^{-1}([0,1))$ is a half-open interval of length 1;
  the proof of rearr(a) does not use anything about $\nu_\star$, so it applies to $\nu_\star^{(n)}$). ✔
- **Step D.** $\nu_n(\mathbb T)\to\nu(\mathbb T)$ ($\varphi\equiv1$); weak convergence of finite measures on a compact space implies weak
  convergence of the products ($f\otimes g$ dense in $C(\mathbb T^2)$ by Stone–Weierstrass, masses bounded); $\mathcal V(u-v)$ is continuous on
  $\mathbb T^2$ (Lemma potential). With $T_n\equiv S$ the same steps give $\mathcal I_n(S)\to\mathcal I(S)$ (A for a fixed monotone $S$; B needs
  $\mu(D_S)=0$). Minimality passes to the limit. ✔
- "Equivalently, vaguely on $\mathbb R$": periodize $f\in C_c$ one way, multiply a periodic $\varphi$ by the hat function the other way. ✔

## K.5′ (PLG passes to limits) — VALID

$t\in\operatorname{supp}\nu$ gives $\nu(B(t,1/k))>0$ and, by lower semicontinuity on open sets, points $t_n\in\operatorname{supp}\nu_n$, $t_n\to t$.
For $|t_n-t|<\varepsilon/2$: $U_\varepsilon\subset\{0<|\tau-t_n|<r+\varepsilon/2\}$, and $r+\varepsilon/2<1$ by the choice of $\varepsilon$. $U_\varepsilon$ is open, so
$\nu(U_\varepsilon)\le\liminf\nu_n(U_\varepsilon)\le M(r+\varepsilon/2)$; monotone limits in $\varepsilon$ and $r\uparrow1$. ✔

## K.6 and K.6(b) — VALID as implications; correctly tagged

- **Riemann sums.** $|\int\varphi\,d\mu_n-\int\varphi\,d\mu|=|\sum_i\int_{I_{n,i}}(\varphi(x_{n,i})-\varphi(x))d\mu|\le\omega_\varphi(2^{-n})\mu([0,1))$. ✔ $P_n$
  increasing, missing weights = tail of a convergent series. ✔ (Under (★) and $\mu\ne0$ there are infinitely many atoms per
  period, so "the first $n$ atoms" is meaningful; immaterial anyway.)
- **$\nu_n$ is a discrete configuration with the stated weights.** $x_{n,i}\in I_{n,i}\setminus P$ and $P+\mathbb Z=P$, so medium points never
  coincide mod 1 with a kept atom, and two medium points lie in different cells of $[0,1)$; hence $\nu_\star^{(n)}$ has finitely many
  atoms per period, pairwise distinct mod 1. Lemma nomerge applies to the minimizer $T_n$ of the discrete reference measure (its
  proof uses only Prop. minrefl and Theorem IP* for $T_\#\nu_\star$, nothing about non-discreteness): if $T_n(p')=T_n(p)+j$ then
  $p,p'-j\in J_{T_n(p)}$, two distinct atoms in one $J_q$ — excluded. So $T_n$ is strictly increasing on the atoms, $T_n(p')<T_n(p+1)$
  for $p<p'<p+1$, and $\nu_n(\{T_n(p)\})=\nu_\star^{(n)}(J_{T_n(p)})=w_p$. ✔ Medium points that coincide mod 1 with nothing else are
  covered by the same argument (each is a single atom of $\nu_\star^{(n)}$). ✔
- **PLG constant.** $q_j-q_i\ge\frac\kappa{2M_n}(c_i+2c_{i+1}+\dots+2c_{j-1}+c_j)\ge\frac\kappa{2M_n}\sum_{l=i+1}^jc_l$, $j<i+N$ for $r\le1$; so each side
  carries $<2M_\star r/\kappa$; PLG$(4M_\star/\kappa)$. ✔
- **Theorem ND for the LIMIT minimizer.** Theorem ND is stated as an existence result ("there is $T$…"). I checked the proof
  (main.tex l. 2945–2958): it begins "Let $T\in\mathcal T$ minimize $\mathcal I$" and uses only Lemma rearr(a), Prop. minrefl, Lemma nomerge,
  Theorem IP*, (★) and Lemma countable — all valid for an arbitrary minimizer. The paper itself uses it this way (proof of Theorem PS,
  Remark notmin: "by the proof of Theorem ND(iii) … the image of a minimizer"). So (i)–(v) hold for the limit minimizer $T$ of K.5:
  $S=\bar A$, atoms isolated, $\nu_{\rm na}$ carried by $A''$, $\nu(A'')=\mu([0,1))$ per period. K's table entry "its proof applies to every
  minimizer $T$" is correct. ✔
- **K.6(b).** $K_\varepsilon$ is continuous on $\mathbb T^2$; its diagonal parts are $\varepsilon^{-\beta}\sum$(atom weights)$^2$, for $\nu_n$ (nomerge) and for
  $\nu$ (Theorem ND(ii) for the limit $T$); $\sum_i\mu(I_{n,i})^2\le\max_i\mu(I_{n,i})\,\mu([0,1))\to0$ (non-atomic $\mu$ on the compact circle).
  Weak convergence of $\nu_n\otimes\nu_n$ then bounds the off-diagonal $K_\varepsilon$-energy of $\nu$ by the $\liminf$ of the punctured energies;
  monotone convergence in $\varepsilon$. The passage to (H1) (multiplicity $\le|I|+1$ for pairs at distance $<\frac12$; $|k|\le2^\beta$ otherwise) is
  correct. ✔ This is the analogue for these discretizations of Remark finitelevels(b) (one-pass in the paper).
- **F4 (wording).** "the measure of Theorem ND" (§0, K.6, K.8) should read "the measure $\nu=T_\#\nu_\star$ for the limit minimizer $T$ of
  K.5, which has properties (i)–(v) of Theorem ND". Calling it *the* measure presupposes uniqueness (Lemma unique, one-pass only),
  which K correctly does not use in any proof.

## K.7 (discrete maximum principle for the medium) — VALID

- $E(q_r)$ equal for all $r$ and $\sum_rc_rE(q_r)=0$ (oddness) give $E(q_r)=0$. ✔ (5.1): the $\sigma=r$ and $\sigma=r+1$ terms give
  $(c_r+c_{r+1})\Phi_1(\gamma)$ (using $\Phi_1(0)=0$, oddness); for $\sigma\ne r,r+1$, $d_\sigma=(q_\sigma-q_{r+1})\bmod1\in(0,1-\gamma)$ and
  $\Phi_1(q_r-q_\sigma)-\Phi_1(q_{r+1}-q_\sigma)=-\Phi_1(\gamma+d_\sigma)+\Phi_1(d_\sigma)=\tau_\gamma(d_\sigma)$. ✔
- $\psi=-\Phi_1'$ from Lemma periodic(iii) with $P=1$: positive, termwise convex, symmetric about $\frac12$. $\tau_\gamma''=\psi'(d+\gamma)-\psi'(d)\ge0$. Symmetry
  $\tau_\gamma(1-\gamma-d)=-\Phi_1(\gamma+d)+\Phi_1(d)$ by periodicity and oddness. Convex + symmetric ⟹ nonincreasing on $[0,h]$. ✔
  (Note: $T$ here clashes with the rearrangement $T$; harmless.)
- $\min(d_\sigma,1-\gamma-d_\sigma)\ge\lambda\min(R_\sigma,L_\sigma)=\phi(R_\sigma)$; $\phi\le\lambda(1-m)/2\le(1-\lambda m)/2=h$ iff $\lambda\le1$. ✔ $T\circ\phi$ is convex
  (convex nonincreasing ∘ concave). ✔
- **Split points.** $R_\sigma-\frac{c_\sigma}2=\frac m2+\sum_{\tau=r+2}^{\sigma-1}c_\tau$, so the points of $\sigma$ are $(\sum_{\tau<\sigma}k_\tau+i)m$,
  $i=1,\dots,k_\sigma$; over all $\sigma\ne r,r+1$ they are exactly $m,2m,\dots,(K-2)m$ (total count $K-2$ since $k_r=k_{r+1}=1$), all inside
  the domain $[0,1-m]$ of $\phi$. ✔ Jensen per $\sigma$. ✔
- $m\sum_{j=1}^{K-2}T(\gamma\min(j,K-1-j))$ splits as stated with $J_R=\lfloor\frac{K-1}2\rfloor$, $J_L=K-2-J_R$; every argument is $\le J_R\gamma\le h$, so
  $T(i\gamma)=\Phi_1(i\gamma)-\Phi_1((i+1)\gamma)$ and the sums telescope. ✔
- **Final sign.** $J_R+1\le\frac{K+1}2$, $J_L+1\le\frac K2$; $(J+1)\gamma\le\lambda\frac{1+m}2<\frac12$ and $>0$; $\Phi_1>0$ on $(0,\frac12)$. ✔ Edge case $K=2$
  ($J_R=J_L=0$) gives $2\Phi_1(\gamma)\le0$, also a contradiction; consistent with $\gamma=\frac12$ for two equal particles.
- Consequence $\min\ge\min\{1/(1+m),\lambda_*\}$: every gap is either $m$–$m$ or counted in $\lambda_*$. ✔
- Numerics (evidence): 60 random integer-weight equilibria ($\beta\in\{0.1,\dots,0.95\}$, up to 40 particles, weights up to $500m$): the
  bound was never violated (`test1_K7_K9p_K8.txt`); $m$–$m$ ratios were $\ge1.018$ in all printed runs. Adversarial "squeeze" test
  (`test2_k7_squeeze.py`, 96 configurations $[H,1^a,H,1^b]$ and $[H,1]^8$ in units of $m$, $H\le2000$, $\beta\in\{0.2,0.5,0.9,0.97\}$, residuals
  $\le7.3\cdot10^{-14}$): no violation, the global minimum was never at an $m$–$m$ gap, smallest $m$–$m$ ratio $1.0000369$
  ($\beta=0.2$, $H=3$; `test2_mm_min.txt`) — consistent with K's numerical observation that the medium is never compressed.

## K.8 (reduction to (LG)) — VALID as an implication; correctly tagged

Weights $2^{-j}=2^{n-j}\cdot2^{-n}$ ($j\le n$) and $2^{-n}$; $M_n=2-2^{-n}$; $m=2^{-n}/M_n$, $K=2^nM_n=2^{n+1}-1\in\mathbb Z$; $m\le\frac13$ (equality at
$n=1$), so $1/(1+m)\ge\frac34$. ✔ Normalized weight of $r_j$ is $2^{n-j}m>m$ iff $j<n$; $r_n$ and the medium particles have weight $m$; by
nomerge the heavy particles are exactly $T_n(r_j)$, $j<n$. ✔ K.7 applies to the normalized configuration (reflectionlessness is invariant
under scaling the weights). (LG$_\kappa$) bounds $\lambda_*$, so (DG$_{\min(\kappa,3/4)}$) holds; K.6 with $M_\star=2$ gives PLG$(8/\kappa')$, (H1),
$\nu(A'')=1$ per period, $\nu_{\rm na}\le(8/\kappa')m_1$, $|S\cap[0,1)|\ge\kappa'/8$, $S$ nowhere dense (ND(iv)). ✔ (★) holds for this $\nu_\star$
(paper, after the proof of ND). ✔
**F5 (wording).** In §7, "always at the atom $\frac12$ next to a medium particle" means the atom of **weight** $\frac12$, which sits at $r_1=0$
in `k8_test.py` (kind 1); say so, since $r_2=\frac12$ is also an atom.

## K.9′ — VALID WITH FIXES

Checked line by line: the case $\gamma>\frac18$ ($\mu_r=pm\le\frac12$); $R_\sigma+L_\sigma=1-pm$, $\mu_{r-1}=pm$; $1-\gamma-d_\sigma\ge\gamma_{r-1}+\lambda'(L_\sigma-pm)$ with
$\gamma_{r-1}\ge\lambda\mu_{r-1}=\gamma$; $\phi$ concave with $0<\phi\le\frac12(\gamma+\lambda'(1-2pm))\le h$ (uses $\lambda\le\lambda'\le1$); split points $m,\dots,(K-2p)m$;
the integral comparisons (each $j$ assigned to one branch, the integration intervals disjoint and inside $[0,h]$, $T>0$ nonincreasing);
$\int_h^{h+\gamma}\Phi_1=0$ by $\Phi_1(1-x)=-\Phi_1(x)$ (interval symmetric about $\frac12$); $\int_0^hT=\int_0^\gamma\Phi_1$, $\int_\gamma^hT=\int_\gamma^{2\gamma}\Phi_1$;
dropping $-m\Phi_1(2\gamma)<0$; $W=(2-\frac1p)\gamma/\lambda$; the bound $\rho_\beta$ from K.2(b) and (Phinbound) with $2C_0\gamma\le2C_0\gamma^{1-\beta}$;
the small-$\gamma$ limit $2^{\beta-1}(1-\beta)$; the "all cases" reduction (apply with $\min(1,\lambda')$; $2-\frac1p\ge1$; $\rho_\beta<1$). All ✔.
**F6.** The lemma assumes $W=(2p-1)m$ (odd multiple of $m$, so that $\mu_r=pm$), but §0 states K.9′ for any atom whose neighbours have the
minimal weight. In the dyadic setting of K.8 the heavy atoms have **even** multiples $2^{n-j}m$, so K.9′ as stated does not cover them.
The restriction is inessential: the same proof with $\mu_r=\frac{W+m}2$ in place of $pm$ (split points $m,\dots,(1-2\mu_r)$, all steps
unchanged) gives $\lambda\ge\min\{\frac14,\lambda'(2-\frac m{\mu_r})\rho_2(\gamma_r)\}$ for every integer multiple $W\ge m$, and the "all cases"
bound $\min\{\frac14,\rho_\beta\min(1,\lambda')\}$ unchanged ($2-m/\mu_r\ge1$). Either state this general form or add the parity hypothesis to §0.
Numerics (evidence): $W\Phi_1(\gamma)\le\frac1{\lambda'}\int_0^{2\gamma}\Phi_1$ held in 40 random equilibria with $W/m\in[2,80]$ of both parities
(minimum relative slack 0.094; `test1_K7_K9p_K8.txt`). The circularity remark (K.7 + K.9′ do not give (LG)) is correct.

## §6 "continuum form of PLG" [proved] — VALID

The gap of an atom $a\ne t$ on the side of $t$ lies between $a$ and $t$ (it is a component of $\mathbb R\setminus S$ adjacent to $a$ and $t\in S$);
a gap faces $t$ only for its endpoint farther from $t$; the gaps are disjoint and inside $(t-r,t+r)$. ✔

## §N Numerical spot-check (no long runs)

- Stored outputs `code_K/k8_test_b{0.2,0.5,0.9,0.97}.txt` agree with every number quoted in §7 for $n=8$–$11$ (LG minima, medium
  minimum $\ge1.008$ attained at $\beta=0.2$, $n=2$; PLG constants $2.128,2.374,2.853,2.964$; punctured energies $2.169,2.187,2.200,2.209$
  for $\beta=0.5$).
- **Independent reproduction** with my own Hurwitz-zeta routine (validated against mpmath to $2.6\cdot10^{-15}$) and my own Newton solver:
  K.8 configuration $n=5$, $\beta=0.5$ ($N=37$, $K=63$): LG-min $0.8948$, medium-min $1.0401$; $n=6$, $\beta=0.9$ ($N=70$, $K=127$): LG-min $0.7701$,
  medium-min $1.0912$ — identical to the stored values to 4 digits. Residuals $\le1.4\cdot10^{-14}$.
- The extrapolations in K.10 are consistent with the stored sequences (e.g. $\beta=0.97$: increments $0.0135,0.0088,0.0058$, ratio
  $\approx0.65$, limit $\approx0.663$). All of this is evidence only; no claim tagged [proved] depends on it.

## Consistency remark (not a fix)

For discrete configurations K.1 is a summation by parts of Corollary periodic: crossing the particle $q_r$ from gap $r-1$ to gap $r$,
only the pairs with endpoint $q_r$ change status, and $X|_{\text{gap }r}-X|_{\text{gap }r-1}=2c_r\bigl[\sum_{\rm right}c_j|\Phi_1|-\sum_{\rm left}c_j|\Phi_1|\bigr]=-2c_rE(q_r)$.
So "$X$ constant" ⟺ "$E\equiv$ const" (and then $E\equiv0$). The content of K.1 beyond Corollary periodic is the measure-theoretic
version (no (H1), arbitrary periodic $\nu$), which is what K.2 uses.

## Novelty

- **K.1: mechanism KNOWN, statement NEW AS FAR AS I CAN TELL.** The function $X(p)$ is the one-dimensional configurational stress
  ("method of planes": the sum of the pair forces whose line of action crosses the cut $p$), and "mechanical equilibrium ⟺ constant
  stress" is the classical Irving–Kirkwood picture (J. H. Irving, J. G. Kirkwood, J. Chem. Phys. 18 (1950) 817–829; for periodic
  systems with image pairs see the 2023 survey "A perspective on the microscopic pressure (stress) tensor", J. Chem. Phys. 158, 040901).
  Within the paper, Proposition straddle (energy across a point, one-pass) is the inequality form. I found no rigorous statement
  "periodic measure is $k$-reflectionless ⟺ straddle function $=\mathcal W$ a.e." (searches: Riesz-gas equilibrium/stress identities,
  method-of-planes stress in 1D, reflectionless-measure literature already in NOTE/AUDIT). Recommend crediting the stress interpretation.
- **K.4: KNOWN (elementary).** Frostman-type energy bound from an upper density bound and the density comparison $\nu\le Mm_1$
  (Mattila 1995, §8 and Theorem 2.12); the only twist is the puncture at atoms.
- **K.7: equal-mass case KNOWN; the weighted lemma NEW AS FAR AS I CAN TELL.** For identical particles with a strictly decreasing
  repulsive force, A. Georgakopoulos and M. N. Kolountzakis, *On particles in equilibrium on the real line*, Proc. Amer. Math. Soc.
  (2017), doi:10.1090/proc/13492, Theorem 1 and Corollary 3, prove that an equilibrium with a gap of minimal (or maximal) length, in
  particular every equilibrium on the circle, is equally spaced, by an index-shifted comparison of the forces at the two endpoints of
  the extremal gap — the same "maximum principle at the extremal gap" as K.7 (their paper also recalls Ulam's remark that unequal
  masses allow non-equally-spaced equilibria). Convexity/Jensen comparisons with the lattice are classical for 1D ground states
  (Ventevogel 1978, cited in the paper; Bétermin–Knüpfer–Nolte, J. Stat. Phys. 2020, for alternating two-component chains). The
  splitting of heavy particles into unit masses combined with Jensen and the exact telescoping, for unequal integer-multiple weights,
  I did not find. Recommend citing Georgakopoulos–Kolountzakis (not cited anywhere in the project) next to K.7 and next to
  Theorem discreteunique. (Their argument applied to equal masses with the kernel $\Phi_1$ gives ratio exactly 1; K.7's loss $1/(1+m)$
  comes from the antipodal truncation; whether their index shift sharpens K.7 to "$m$–$m$ minimum $\ge1$" is a possible improvement,
  not needed for K.8.)

## Most dangerous steps (all survive)

1. K.5 Step B (discontinuous integrands against weakly convergent measures): survives via the uniform-in-$m$ u.s.c. envelope.
2. Use of Theorem ND for the limit minimizer in K.6/K.8: survives — the paper's proof is written for an arbitrary minimizer.
3. K.1 (a)⇒(b): survives — the hypothesis of Lemma periodiccrit enters only in the last equality of Step 3.
4. K.7 split-point bookkeeping and the range of the arguments ($\le h$, $<\frac12$): survives; checked algebraically and numerically.

## Required fixes (all minor, fully specified)

- **F1** (§0, K.2): add the scope restrictions "$0<r\le\frac18$" to the product bound and "$|I|\le\frac1{16}$" to the Frostman bound.
- **F2** (§3(f)(ii) parenthetical): define $D(u,v)=\nu(\Lambda(u,v))+\frac12\nu(\{u\})+\frac12\nu(\{v\})$ and derive the inequality from
  $\frac12(X^++X^-)\le\mathcal W$.
- **F3** (§4): replace "§3(c)–(f)(i)" by "§3(c), (d), (e), (f)(i)" ((c′) and (f)(ii) use the equality $X=\mathcal W$).
- **F4** (§0, K.6, K.8): replace "the measure of Theorem ND" by "the measure $T_\#\nu_\star$ for the limit minimizer $T$ of K.5, which has
  properties (i)–(v) of Theorem ND (the proof of Theorem ND applies to every minimizer)"; uniqueness (Lemma unique) is one-pass and
  is not needed.
- **F5** (§7, K.10): "the atom $\frac12$" → "the atom of weight $\frac12$ (at $r_1=0$)".
- **F6** (§0, K.9′): either add the hypothesis $W=(2p-1)m$ to the summary, or (better) state K.9′ for every integer multiple $W\ge m$
  with $\mu_r=\frac{W+m}2$ and the factor $2-\frac m{\mu_r}$ in place of $2-\frac1p$ (same proof); note that the K.8 atoms are even multiples.
- **F7** (attribution): credit the Irving–Kirkwood stress interpretation for K.1, Georgakopoulos–Kolountzakis (2017) for the
  equal-mass extremal-gap principle behind K.7, and mark K.4 as standard.

## Final verdict

**VALID WITH FIXES (F1–F7, wording/scope/attribution only).** VALID: K.1, K.2(a)–(d), K.3, K.4, K.5, K.5′, K.7, §6 continuum PLG.
VALID WITH FIXES: K.2(e) (F1), K.2(f) (F2), K.9′ (F6). VALID as implications and correctly tagged as conditional: K.6 (on (DG$_\kappa$) for
the $\nu_n$), K.6(b) (on uniformly bounded punctured energies), K.8 (on (LG$_\kappa$)). Tags [failed] (K.9, the K.3 route) and
[numerical] (K.10) are appropriate. (NS) under (H1) remains **undecided**; the reduction to (LG$_\kappa$) is sound.

Finished 2026-12-11 06:50 UTC. Scratch files: `code_hostile_K/eq.py`, `test1.py`, `test2_k7_squeeze.py` and their `.txt` outputs
(each run well under one minute, at most 2 threads, nice 10).

