# Blind reconstruction Q (seventeenth pass, level 1) — reflectionless-products (N060)

Curated by Paata Ivanisvili

| Statement | Verdict |
|---|---|
| R1 (variational characterization) | **PROVED** ("not a single atom" is not needed anywhere in R1: single atoms satisfy (a),(b),(c) with $c=w\,k(p)\mathbf 1_{|p|>1}=W_\nu(p)$; for them the minimizer in (c) is not unique) |
| R2 (rigidity) | **PROVED** (needs $\nu\ne0$, which is part of the setting: $\nu=0,\ \nu'=\delta_0$ is a counterexample otherwise). The proof uses only the definition, Lemma local(b) and Theorem F; no window minimality is needed. |
| R3 (product measures) | **PROVED** (from R2, Theorem A, Remark reduction(b),(c), Theorem F). In the exceptional case, the other measure is $0$ or a weighted hyperplane. |

**Black boxes used** (all unmarked in `paper/reflectionless-products/main.tex`, version 14): definitions of §1.2 (subsec:defs: restricted growth, $\ell_\nu$, $k$-reflectionless, field \eqref{eq:field}); Lemma `lem:local`(b) (independence of $\psi$ and the localized formula \eqref{eq:local1}; it is cited inside the definition of $\ell_\nu$); \eqref{eq:WOmega}, \eqref{eq:Gamma}; Proposition `prop:WI` **only for good windows** (its verified case); Theorem `thm:windowmin` (Section 19, with its standing assumption $\nu\ne0$ $k$-reflectionless, not a single atom, $c$ = constant of Prop. WI); Theorem `thm:F`; Theorem `thm:A`; Remark `rem:reduction`(b),(c); Proposition `prop:B` (only for the examples showing necessity). Lemma `lem:goodwindow` is **not** used as a black box for non-reflectionless measures (its standing assumption is reflectionlessness); the facts needed are reproved below under restricted growth alone.

**Files read:** `targets/ROLES.md`, `targets/reflectionless-products/blind_statements_Q.md`, and `paper/reflectionless-products/main.tex` (§1.1–1.3 up to Theorem F, §1 subsection "Without the energy condition" (eq:WOmega, eq:Gamma, Prop. WI), §1 Verification, Section 2 (Theorem A, Lemma local, Remark reduction), Section 19 up to the proof of Theorem windowmin). Nothing else (I did not open `constructor_N.md`, `blind_reconstruction_N.md` or any code; I did not open any forbidden file). No code was run.

Notation: $V(z)=-|z|^{1-\beta}/(1-\beta)$, $V'=-k$ off $0$, $\kappa(t,\tau)=k(t-\tau)-k(-\tau)\mathbf 1_{\{|\tau|>1\}}$, $k(g\nu)(t)=\int k(t-\tau)g(\tau)\,d\nu(\tau)$.

---

## 0. Preliminaries under restricted growth alone

Let $\nu$ be locally finite with restricted growth (no reflectionlessness assumed).

**(P1) Good windows exist everywhere.** If $e$ has finite upper density ($\nu([e-h,e+h])\le Mh$, $0<h\le h_0$), then $\nu(\{e\})=0$ and $\int_{|\tau-e|<1}|e-\tau|^{-\beta}d\nu<\infty$ (dyadic shells: $\sum_j (h_0 2^{-j-1})^{-\beta}M h_02^{-j}<\infty$, plus $h_0^{-\beta}\nu([e-1,e+1])$). By the Lebesgue–Besicovitch differentiation theorem the upper derivative of $\nu$ w.r.t. Lebesgue measure is finite Lebesgue-a.e.; so Lebesgue-a.e. point has finite upper density, and for $x<y$, $\varepsilon>0$ there is a good window $(a,b]$ with $a\in(x-\varepsilon,x)$, $b\in(y,y+\varepsilon)$. Only local finiteness is used.

**(P2) $W^\Omega$ is well defined, bounded and continuous on $[a,b]$** for a good window $\Omega=(a,b]$. The second term of \eqref{eq:WOmega} is a finite constant $C_\Omega(\nu):=\int_\Omega k(-\tau)\mathbf 1_{|\tau|>1}d\nu$ ($\Omega$ bounded). In the first term only $\tau<a$ or $\tau>b$ matter ($a,b$ are not atoms). For $t\in[a,b]$: $0<k(t-\tau)\le(a-\tau)^{-\beta}$ if $\tau<a$, $0<-k(t-\tau)\le(\tau-b)^{-\beta}$ if $\tau>b$; these are $\nu$-integrable near $a$, $b$ by (P1); for $|\tau|\ge R_0=2(|a|+|b|)+2$ the mean value theorem gives $|\kappa(t,\tau)|\le\beta|t|(|\tau|/2)^{-1-\beta}$, integrable by restricted growth. Dominated convergence gives finiteness and continuity on $[a,b]$; $W^\Omega$ is nonincreasing ($k$ decreases on each half-line), strictly decreasing iff $\nu(\R\setminus[a,b])>0$. Hence both terms of \eqref{eq:Gamma} converge absolutely for $g$ Lipschitz on $[a,b]$ (first term: $|k(t-\tau)(g(t)-g(\tau))|\le \mathrm{Lip}(g)(b-a)^{1-\beta}$ on $\Omega^2$, $\nu(\Omega)<\infty$), $U_c\in C^1[a,b]$ with $U_c'=c-W^\Omega$, and $E^{(c)}_\Omega(T)$ is finite for every nondecreasing $T:\Omega\to[a,b]$.

**(P3) Key identity.** Let $\Omega=(a,b]$ be a good window and $g\in\mathrm{Lip}_0(\R)$ with $\mathrm{supp}\,g\subset(a,b)$ and $\int g\,d\nu=0$. Then
$$\Gamma_\Omega(g)=-\ell_\nu(g).$$
*Proof.* Lemma local(b) with $J=(a,b)$ ($\mathrm{dist}(\mathrm{supp}\,g,\R\setminus J)=:\eta>0$):
$\ell_\nu(g)=\frac12\iint_{J^2}k(t-\tau)[g(\tau)-g(t)]\,d\nu\,d\nu+\int_{\R\setminus J}k(g\nu)\,d\nu$.
Since $\nu(\{b\})=0$, $J^2$ and $\Omega^2$, $\R\setminus J$ and $\R\setminus\Omega$ differ by $\nu$-null sets, so the first term of $\Gamma_\Omega(g)$ is minus the first term of $\ell_\nu(g)$. For the second term, $\int_\Omega gW^\Omega d\nu=\int_\Omega g(t)\int_{\R\setminus\Omega}\kappa(t,\tau)d\nu(\tau)d\nu(t)-C_\Omega(\nu)\int g\,d\nu$, and the last product is $0$. Fubini is allowed: for $t\in\mathrm{supp}\,g$, $\tau\notin\Omega$ we have $|t-\tau|\ge\eta$, so $|\kappa|\le\eta^{-\beta}+1$ for $|\tau|\le R_0$ and $|\kappa|\le\beta|t|(|\tau|/2)^{-1-\beta}$ for $|\tau|>R_0$; this is $|g|\nu\otimes\nu$-integrable (local finiteness, restricted growth). For fixed $\tau\notin\Omega$, $\int g(t)\kappa(t,\tau)d\nu(t)=\int g(t)k(t-\tau)d\nu(t)-k(-\tau)\mathbf 1_{|\tau|>1}\int g\,d\nu=-k(g\nu)(\tau)$ ($k$ odd). So $\int_\Omega gW^\Omega d\nu=-\int_{\R\setminus\Omega}k(g\nu)d\nu$, and $\Gamma_\Omega(g)=-\ell_\nu(g)$. (Note the splitting $\int_{\R\setminus\Omega}k(-\tau)\mathbf 1_{|\tau|>1}d\nu$ alone may diverge; the mean-zero cancellation is done inside the $t$-integral.) $\square$

**(P4) Single atoms.** Let $\nu=w\delta_p$, $w>0$, and $c_0:=w\,k(p)\mathbf 1_{\{|p|>1\}}=W_\nu(p)$. A good window never has $p$ as an endpoint. If $p\notin\Omega$: $\nu|_\Omega=0$, both sides of (b) vanish and $E^{(c)}_\Omega\equiv0$. If $p\in\Omega$, then $p\in(a,b)$ and $W^\Omega\equiv -C_\Omega(\nu)=-w k(-p)\mathbf 1_{|p|>1}=c_0$ on $[a,b]$ (no mass outside $\Omega$). So $\Gamma_\Omega(g)=0+g(p)c_0w=c_0\int_\Omega g\,d\nu$ ($k(0)=0$ kills the diagonal), i.e. (b) holds with $c=c_0$ (and only with $c_0$: take $g=1$). And $E^{(c)}_\Omega(T)=\frac12w^2V(0)+wU_c(T(p))=w[(c-c_0)T(p)+c_0a]$, which is minimized at the interior point $T(p)=p$ iff $c=c_0$; then every $T$ is a minimizer. So a single atom satisfies (a) (Prop. B), (b) and (c), all with $c=c_0$.

---

## R1 — PROVED

Let $\nu\ne0$ be locally finite with restricted growth. By (P1)–(P2), $W^\Omega$, $\Gamma_\Omega$, $U_c$, $E^{(c)}_\Omega$ make sense for every good window under restricted growth alone.

**(a)⇒(b).** If $\nu$ is a single atom, (P4). Otherwise Proposition WI applies to good windows (they are windows by (P1)): there is $c$ (unique) with $\Gamma_\Omega(g)=c\int_\Omega g\,d\nu$ for every good window and every $g$ Lipschitz on $[a,b]$.

**(a)⇒(c).** If $\nu$ is a single atom, (P4). Otherwise, with $c$ the constant of Prop. WI, $U_c=U_\Omega$ and $E^{(c)}_\Omega=\mathcal J_\Omega$ (same $V=V_\beta$, same $U$), and Theorem windowmin gives $\mathcal J_\Omega(T)\ge\mathcal J_\Omega(\mathrm{id})$ for every nondecreasing $T:\Omega\to[a,b]$ (if $\nu(\Omega)=0$ the functional is identically $0$).

**(b)⇒(a).** Let $g\in\mathrm{Lip}_0(\R)$, $\int g\,d\nu=0$, $\mathrm{supp}\,g\subset[x,y]$. By (P1) choose a good window $(a,b]$ with $a<x$, $b>y$. By (P3) and (b): $\ell_\nu(g)=-\Gamma_\Omega(g)=-c\int g\,d\nu=0$. Restricted growth is assumed, so $\nu$ is $k$-reflectionless. (Only (b) for mean-zero $g\in\mathrm{Lip}_0$ supported inside $(a,b)$ is used; the value of $c$ is irrelevant here.)

**(c)⇒(a).** Fix a good window $\Omega=(a,b]$ and $\varphi\in\mathrm{Lip}_0$ with $\mathrm{supp}\,\varphi\subset[x_0,y_0]\subset(a,b)$. For $|s|<s_0:=1/(2\mathrm{Lip}\,\varphi)$, $T_s=\mathrm{id}+s\varphi$ is strictly increasing, equals $\mathrm{id}$ off $[x_0,y_0]$ and maps $[x_0,y_0]$ onto itself, so it is an admissible competitor. Let $e(s)=E^{(c)}_\Omega(T_s)$.
*Pair term:* for $x\ne y$, $\frac{d}{ds}V(T_s(x)-T_s(y))=-k(z_s)(\varphi(x)-\varphi(y))$ with $z_s=x-y+s(\varphi(x)-\varphi(y))$, $|z_s|\ge|x-y|/2$, hence $|\cdot|\le2^\beta\mathrm{Lip}(\varphi)|x-y|^{1-\beta}\le 2^\beta\mathrm{Lip}(\varphi)(b-a)^{1-\beta}$; on the diagonal the term is $V(0)=0$ for all $s$. Differentiation under the integral (dominated convergence, $\nu(\Omega)<\infty$) gives derivative $-\frac12\iint_{\Omega^2}k(x-y)(\varphi(x)-\varphi(y))\,d\nu\,d\nu$ at $s=0$.
*Exterior term:* $U_c\in C^1[a,b]$, $U_c'=c-W^\Omega$ (P2), derivative $\int_\Omega(c-W^\Omega)\varphi\,d\nu$.
So $e$ is differentiable on $(-s_0,s_0)$ with $e'(0)=-\Gamma_\Omega(\varphi)+c\int_\Omega\varphi\,d\nu$. By (c), $e$ has a minimum at the interior point $0$, so
$$\Gamma_\Omega(\varphi)=c\int_\Omega\varphi\,d\nu\qquad(\varphi\in\mathrm{Lip}_0,\ \mathrm{supp}\,\varphi\subset(a,b)).\tag{$*$}$$
For $g\in\mathrm{Lip}_0$ with $\int g\,d\nu=0$ take a good window containing $\mathrm{supp}\,g$ in its interior (P1); ($*$) and (P3) give $\ell_\nu(g)=-\Gamma_\Omega(g)=0$.

**Constants.** The constants in (b) and (c) coincide with the constant of Prop. WI (resp. with $c_0$ for a single atom): from (b) with $g=\mathbf 1$ on a good window with $\nu(\Omega)>0$, or from ($*$) with $\varphi\ge0$, $\int\varphi\,d\nu>0$, compared with Prop. WI. So (a)⇔(b)⇔(c), with a common $c$.

**On the hypotheses.** "Not a single atom" is needed only to *cite* Prop. WI and Theorem windowmin; R1 itself holds for single atoms (P4), with $c=W_\nu(p)$, but then the minimizer in (c) is not unique (contrast with the uniqueness part of Theorem windowmin). $\nu\ne0$ is not needed either ($\nu=0$ satisfies all three, any $c$). Restricted growth is needed for $W^\Omega$ (tail of $\kappa$) and is part of the definition of (a).

---

## R2 — PROVED

Let $\nu,\nu'$ be $k$-reflectionless, $\nu\ne0$ not a single atom, $\nu=\nu'$ on Borel subsets of $\R\setminus K$, $K$ compact, $K\subset[-L,L]$.

**Step 1.** By Theorem F, $\nu$ is infinite (a finite nonzero $k$-reflectionless measure is a single atom). Hence $\nu'$ is infinite too ($\nu'(K)<\infty$), so $\nu'\ne0$ is not a single atom, and $\mathrm{supp}\,\nu$ is unbounded (local finiteness). Let $\sigma=\nu-\nu'$: a finite signed measure carried by $K$.

**Step 2 (the field of $\sigma$ is constant on $\mathrm{supp}\,\nu\setminus K$).** Put $h(t)=\int_K k(t-\tau)\,d\sigma(\tau)$ for $t\notin K$; $h$ is continuous on $\R\setminus K$. Let $g\in\mathrm{Lip}_0$ with $\mathrm{supp}\,g\cap K=\emptyset$ and $\int g\,d\nu=0$ (then also $\int g\,d\nu'=0$ and $g\nu=g\nu'$). Take $\psi\in\mathrm{Lip}_0$ with $\psi=1$ on a neighbourhood of $K\cup\mathrm{supp}\,g$ and use the definition of $\ell$ with the same $\psi$ for both measures. The tail terms agree: $k(g\nu)=k(g\nu')$, and $\int k(g\nu)(1-\psi)\,d\sigma=0$ since $\psi=1$ on $K$. In $B_\nu(g,\psi)-B_{\nu'}(g,\psi)$ write $\nu\otimes\nu-\nu'\otimes\nu'=\sigma\otimes\nu'+\nu'\otimes\sigma+\sigma\otimes\sigma$; each piece converges absolutely (on $K\times\mathrm{supp}\,g$ the kernel is bounded by $\mathrm{dist}(K,\mathrm{supp}\,g)^{-\beta}$, and $H_{g,\psi}$ vanishes on $K\times K$ and wherever neither variable is in $\mathrm{supp}\,g$, except the $\sigma\otimes\sigma$ part where it is $0$). With $H_{g,\psi}(t,\tau)=\frac12 g(\tau)$ for $t\in K$ and $-\frac12 g(t)$ for $\tau\in K$:
$\sigma\otimes\nu'$ gives $\frac12\iint k(t-\tau)g(\tau)\,d\sigma(t)d\nu'(\tau)=-\frac12\int g\,h\,d\nu'$, and $\nu'\otimes\sigma$ gives $-\frac12\int g\,h\,d\nu'$. Hence
$$0=\ell_\nu(g)-\ell_{\nu'}(g)=-\int g\,h\,d\nu .$$
Since $\nu(\R\setminus K)>0$, fix $g_0\in\mathrm{Lip}_0$ supported in $\R\setminus K$ with $\int g_0d\nu=1$; applying the above to $g-(\int g\,d\nu)g_0$ gives $\int g\,(h-\gamma)\,d\nu=0$ for all $g\in\mathrm{Lip}_0$ supported in $\R\setminus K$, $\gamma:=\int g_0h\,d\nu$. The locally finite signed measure $(h-\gamma)\nu$ on the open set $\R\setminus K$ annihilates $\mathrm{Lip}_c(\R\setminus K)$, hence vanishes; by continuity of $h$, $h=\gamma$ on $\mathrm{supp}\,\nu\setminus K$.
(Equivalently, subtracting the window identities of Prop. WI for $\nu$ and $\nu'$ on a common good window $\Omega\supset K$ — same exterior field, $W^\Omega_\nu-W^\Omega_{\nu'}=-\int_K k(-\tau)\mathbf 1_{|\tau|>1}d\sigma$ — gives the same conclusion.)

**Step 3 (moments).** By Step 1, say $\mathrm{supp}\,\nu$ is unbounded above (the other case is the mirror image: for $t<-L$, $h(t)=-|t|^{-\beta}\sum_n\frac{(\beta)_n}{n!}(-1)^nM_n|t|^{-n}$). For $t>L$ and $\tau\in K$, $(t-\tau)^{-\beta}=t^{-\beta}\sum_{n\ge0}\frac{(\beta)_n}{n!}(\tau/t)^n$, $(\beta)_n=\beta(\beta+1)\cdots(\beta+n-1)>0$, uniformly in $\tau\in K$ for $t\ge L'>L$. With $M_n=\int\tau^n\,d\sigma$, $|M_n|\le|\sigma|(K)L^n$:
$$h(t)=t^{-\beta}G(1/t),\qquad G(z)=\sum_{n\ge0}\frac{(\beta)_n}{n!}M_nz^n\ \text{ analytic in }|z|<1/L .$$
Pick $t_j\in\mathrm{supp}\,\nu$, $t_j>L$, $t_j\uparrow\infty$ (distinct). By Step 2, $G(1/t_j)=\gamma t_j^{\beta}$. $G$ is bounded near $0$, so $\gamma=0$; then $G$ vanishes on $\{1/t_j\}$, which accumulates at the interior point $0$, so $G\equiv0$ and $M_n=0$ for all $n$. By Weierstrass, $\int\phi\,d\sigma=0$ for every continuous $\phi$ on $[-L,L]$, so $\sigma=0$, i.e. $\nu=\nu'$; then the constants of Proposition WI coincide trivially (the constant is determined by the measure).

**Necessity of the exclusion of single atoms.** $\nu=\delta_0$, $\nu'=\delta_1$ (both $k$-reflectionless by Prop. B) agree outside $[-2,2]$ and differ. The proof shows exactly where it enters: only through Theorem F (an unbounded support). Also $\nu\ne0$ (from the setting) is needed: $\nu=0$ is not a single atom, and $\nu'=\delta_0$ agrees with it outside $[-1,1]$. Under $\nu\ne0$, the hypothesis is symmetric in $\nu,\nu'$ (Step 1).

**Remark.** Theorem windowmin is not needed for R2; in fact only the reflectionless condition for mean-zero test functions supported outside $K$, Theorem F, and real-analyticity of the field of a compactly supported signed measure are used. The same argument shows: if $\nu,\nu'$ are $k$-reflectionless, agree off $K$, and $\mathrm{supp}\,\nu\setminus K$ has an unbounded part, then $\nu=\nu'$.

---

## R3 — PROVED

Let $n$ be a unit normal of $L$ and $O$ orthogonal with $On=e_d$; by Remark reduction(b), $O_\#\mu$, $O_\#\mu'$ are reflectionless, invariant under translations by $\R^{d-1}\times\{0\}$, and agree outside $\{|x_d|\le R\}$. By Remark reduction(c), $O_\#\mu=m_{d-1}\otimes\nu$, $O_\#\mu'=m_{d-1}\otimes\nu'$ with $\nu,\nu'$ locally finite, and by Theorem A, $\nu,\nu'$ are $k$-reflectionless. For Borel $E\subset\R\setminus[-R,R]$ and $A=[0,1)^{d-1}$, $\nu(E)=\mu(O^{-1}(A\times E))=\mu'(O^{-1}(A\times E))=\nu'(E)$; so $\nu=\nu'$ off $K=[-R,R]$.
- If $\nu$ or $\nu'$ is a single atom $w\delta_p$, the corresponding measure is $w\,\mathcal H^{d-1}|_{\{\langle x,n\rangle=p\}}$, a weighted hyperplane parallel to $L$: the exceptional case.
- Otherwise, if $\nu\ne0$, R2 gives $\nu=\nu'$, so $\mu=\mu'$. If $\nu=0$, then $\nu'$ is carried by $[-R,R]$, finite and $k$-reflectionless, so $\nu'=0$ by Theorem F (it is not a single atom); again $\mu=\mu'$.

The exception is necessary ($\mathcal H^{d-1}|_{L}$ and $\mathcal H^{d-1}|_{L+v}$, $v\parallel n$, $|v|<R$, are reflectionless by Prop. B and agree outside the slab). Sharper: if $\mu$ is a weighted hyperplane $w\mathcal H^{d-1}|_{\{\langle x,n\rangle=p\}}$ and $\mu\ne\mu'$, then $|p|\le R$ and $\mu'$ is $0$ or a weighted hyperplane inside the slab (Theorem F applied to $\nu'$, which is finite).

---

## Comparison with the written proof

Not performed: comparison requires opening `constructor_Q.md`, which this role forbids. The proofs above are independent.
