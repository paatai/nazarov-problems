Curated by Paata Ivanisvili

# N047 (maximum principle for Riesz transforms), integers s = n ≥ 2: Theorem T and Theorem M. Complete text for the hostile check

Compiled 29 December 2026, 22:55 PT from the notes of the literature readers. **Source:** `catalog/recheck/sweep_2026_12_29_older/notes_D.md` (md5 0fea94e6f628d206aa556ad568b2a267), lines 279, 287–295, 327–486, and `report.md` (md5 b1b02e59c75fd362f850c2ab907cafeb), Section 1.17b, lines 448–459. Every passage with a tag "[file, lines a–b]" is an unchanged copy; only the order was changed. Sentences without a tag are by the compiler and contain no mathematics that is not in the sources. This is the last version in the notes (parts [R1]–[R7] of 29 December 2026, 13:33 PT). Sheet: N047.

**Credits given in the notes.** Theorems T and M are marked there as own results of the search (29 December 2026). They use: the manuscripts of this project `paper/reflectionless-cubic-identity` ("CI"), `paper/riesz-square-function` ("RSF") and `paper/riesz-max-principle`, which are not refereed; B. Jaye, F. Nazarov (renormalized transforms of reflectionless measures); V. Eiderman, F. Nazarov, arXiv:1701.04500 (compactness argument); B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), arXiv:1612.04754 ("JNT"); N. Edelen, A. Naber, D. Valtorta, Math. Z. 310 (2025), no. 45, arXiv:1612.08052 ("ENV").

**Contents.** 1 Statements. 2 Definitions and quoted statements (from CI, RSF, `paper/riesz-max-principle`; the notes only refer to them). 3 Two passages of the proof for s = 1 that are used. 4 Proof of Theorem T. 5 Proof of Theorem M. 6 Additional pairs (n,d) and the range n ≤ s < n+η. 7 Remarks of the notes that are not part of the proof.

## 1. Statements

As in the report:

*[report.md, line 450]*

**Theorem M.** *Let n be an integer, 2 ≤ n ≤ d−2, and let n ≤ 3 or n ≥ d−3 or d ≤ 11. Then the maximum principle holds for s = n: sup_{ℝ^d}|R^nμ| ≤ C(d) sup_{supp μ}|R^nμ| for μ = ρdm_d, ρ ≥ 0 continuous with compact support.* In particular s = 2 in every dimension d ≥ 4. (Also for n ≤ s < n+η with some η = η(n,d) > 0, not explicit. As s ↑ n the constant tends to ∞, item (B) of the sheet. More generally the theorem holds for all integers n ≤ d−2 for which (n,d) is "good" in the sense of `paper/riesz-square-function`, that is, also for n = 4 and n = d−4 if d ≤ 15, and for n = 5, 7 if d = 12.)

*[report.md, line 452]*

**Theorem T.** *Let 1 < s ≤ d−2 be real, integer or not, with s ≤ 3 or s ≥ d−3 or d ≤ 11. If μ is reflectionless for R^s with μ(B(x,r)) ≤ r^s, and ∫_B∫_0^1θ(x,r)²r^{−κ}(dr/r)dμ < ∞ for all balls B and all κ < 2, θ(x,r) = r^{−s}μ(B(x,r)), then μ = 0.*

As in the notes (with the definition of the class 𝓕_n; "(8)" and "(H)" are explained in the copied text):

*[notes_D.md, line 329]*

*Notation of the manuscript on the cubic identity (paper/reflectionless-cubic-identity, "CI"):* θ(x,r) = r^{−s}μ(B(x,r)), K_s(v) = v|v|^{−s−1}, 0 < κ < 2, s′ = s+κ < d, σ = s+κ/2, a = 1−κ/2, Q_x(ρ) = the quadratic form of CI, (1.7) and Theorem 7; "(H)" means s ≤ 3 or s ≥ d−3 or d ≤ 11.

*[notes_D.md, lines 331–335]*

**Theorem T (mine).** Let 1 < s ≤ d−2 be real and suppose (H). Let μ be a reflectionless measure for the s-Riesz transform with θ ≤ 1 and

(8) ∫_B∫_0^1θ(x,r)²r^{−κ}(dr/r)dμ(x) < ∞ for all balls B and all κ < 2.

Then μ = 0.

*[notes_D.md, line 367]*

**Theorem M.** Let 2 ≤ n ≤ d−2 be an integer with n ≤ 3 or n ≥ d−3 or d ≤ 11. Then 𝓕_n = ∅. So the maximum principle (Conjecture 1.1 of Eiderman–Nazarov) holds for s = n, and also for n ≤ s < n+η with some η = η(n,d) > 0 (proof in [R4]). For s ↑ n the constant tends to ∞ (sheet, (B)).

*[notes_D.md, line 371]*

𝓕_n is the class of Step 1 of the case s = 1 with K_n in place of K: all weak limits μ ≠ 0 of measures ν_j = ρ_jdm_d (ρ_j ≥ 0 continuous, compactly supported) with growth ≤ 1 and sup_{supp ν_j}|K_n∗ν_j| → 0. If the maximum principle fails for s = n, then 𝓕_n ≠ ∅ (CI, Section 9). Every μ ∈ 𝓕_n is reflectionless (CI, Lemma 2.2). (4) and (5) are used with K_n in place of K.

## 2. Definitions and quoted statements

The notes quote CI by the numbers of its PDF. Label in `main.tex` for each number that occurs: Theorem 7 = `thm:identity`; Lemma 2.1 = `lem:JN`; 2.2 = `lem:limit`; 3.1 = `lem:lower`; 3.2 = `lem:sf`; 4.1 = `lem:moll`; 5.1 = `lem:osc`; 5.2 = `lem:J0`; 6.1 = `lem:rigid`; 6.2 = `lem:compact`; Proposition 6.3 = `prop:comp`; Lemma 7.1 = `lem:absorb`; Proposition 7.2 = `prop:finite`; (1.7) = `eq:Q`; (2.2) = `eq:range`; (2.4) = `eq:Omega`; (2.5) = `eq:OmegaH`; (3.4) = `eq:Theta`; (3.7) = `eq:ratio`; (4.3) = `eq:JJ`; (5.4), (5.5), (5.6) = `eq:J0N`, `eq:J0L`, `eq:J0eta`; (6.4) = `eq:cover`; (7.2) = `eq:hyp`; (7.4) = `eq:main1`; (9.1) = `eq:E`. In RSF: Theorem 1.1 = `thm:identity`, "good" = condition `eq:G`, Lemma 4.5 = the statement copied at the end of this section. Only the statements are copied here; the proofs are in the two papers. Macros: `\kc` = κ_c, `\vr` = ϱ, `\ph` = φ, `\sT` = the renormalized transform 𝒯, `\fB` = 𝔅, `\pair f` = ⟨R(fμ),1⟩_μ, `\cH` = Hausdorff measure, `\cA_d` = the class of densities in Section 9 of CI.

**CI, Sections 1.1–1.3: measures, reflectionless measures, the maximum principle, the condition (H), the form Q_x.**

*[paper/reflectionless-cubic-identity/main.tex, lines 61–75]*

```tex
Let $d\ge2$, $0<s<d$ and
\[
K_s(v)=\frac{v}{|v|^{s+1}}\qquad(v\in\R^d\setminus\{0\}).
\]
In this paper a \emph{measure} is a nonnegative Borel measure on $\R^d$ that is finite on bounded sets, and $B(x,r)$ is the open ball with centre $x$ and radius $r$. A measure $\mu$ is \emph{$\Lambda$-nice} (for the exponent $s$) if
\begin{equation}\label{eq:nice}
\mu(B(x,r))\le\Lambda r^s\qquad\text{for all }x\in\R^d\text{ and }r>0,
\end{equation}
and \emph{nice} if it is $\Lambda$-nice for some $\Lambda<\infty$. Let $\mu$ be nice, and let $f$ be a real-valued Lipschitz function with compact support and $\int f\,d\mu=0$. Choose a Lipschitz function $g$ with compact support such that $g=1$ in a neighbourhood of $\supp f$, and put
\begin{equation}\label{eq:pairing}
\begin{aligned}
\pair f={}&\frac12\iint K_s(x-y)\bigl[f(y)g(x)-f(x)g(y)\bigr]d\mu(x)\,d\mu(y)\\
&+\int\bigl(1-g(x)\bigr)\int K_s(x-y)f(y)\,d\mu(y)\,d\mu(x).
\end{aligned}
\end{equation}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 83–87]*

```tex
A related question concerns the size of the Riesz transform off the support. For a measure $\mu$ with bounded density and compact support let $R^s\mu(x)=\int K_s(y-x)\,d\mu(y)$. Eiderman and Nazarov \cite[Conjecture~1.1]{EN18} consider the conjecture that
\begin{equation}\label{eq:mp}
\sup_{x\in\R^d}|R^s\mu(x)|\le C\sup_{x\in\supp\mu}|R^s\mu(x)|
\end{equation}
for all measures with a continuous density and compact support, with $C$ depending only on $d$ and $s$.
```

*[paper/reflectionless-cubic-identity/main.tex, lines 102–106]*

```tex
The other results hold for larger $s$ under the assumption
\begin{equation}\label{eq:H}
s\le3,\quad\text{or}\quad s\ge d-3,\quad\text{or}\quad d\le11 ,
\end{equation}
which is used only for the positivity in Theorem~\ref{thm:identity}(c) below.
```

*[paper/reflectionless-cubic-identity/main.tex, lines 153–180]*

```tex
Let $1<s<d$, let $0<\kappa<2$ with $s'=s+\kappa<d$, and put $\sigma=s+\frac\kappa2$. For a bounded real Borel function $\rho$ with compact support we write $d\rho=\rho\,dx$ and
\begin{equation}\label{eq:Q}
\begin{gathered}
p(y)=\frac1{1-s'}\int|y-z|^{1-s'}d\rho(z),\\
Q_x(\rho)=\int\Bigl[(y-x)\cdot\nabla p(y)-\bigl(1-\tfrac\kappa2\bigr)\bigl(p(y)-p(x)\bigr)\Bigr]\frac{d\rho(y)}{|y-x|^{s+1}} .
\end{gathered}
\end{equation}
So $\nabla p=K_{s'}*\rho$. For every $l\ge0$ let $\{Y_{lm}\}_m$ be an orthonormal basis of the space of real spherical harmonics of degree $l$ on the unit sphere $S\subset\R^d$, and for $\xi\in\R$, $\xi\ne0$, let
\begin{equation}\label{eq:beta}
\begin{gathered}
\beta_l(\xi)=\frac{\pi^{\frac d2-1}\,\Gamma(\frac{d+1-s'}2)}{2(s'-1)\,\Gamma(\frac{s'-1}2)}\;\xi\,\im k_l(\xi),\\
k_l(\xi)=\frac{\Gamma\bigl(\frac{l+\sigma+i\xi}2\bigr)\,\Gamma\bigl(\frac{l-1+\kappa/2-i\xi}2\bigr)}{\Gamma\bigl(\frac{l+d-\sigma-i\xi}2\bigr)\,\Gamma\bigl(\frac{l+d+1-\kappa/2+i\xi}2\bigr)} .
\end{gathered}
\end{equation}

\begin{theorem}\label{thm:identity}
Let $1<s<d$, $0<\kappa<2$ and $s'=s+\kappa<d$, and let $\rho$ be a bounded real Borel function with compact support.
\begin{enumerate}
\item[(a)] $\displaystyle\int(K_s*\rho)\cdot(K_{s'}*\rho)\,d\rho=\int Q_x(\rho)\,d\rho(x)$.
\item[(b)] For every $x\in\R^d$
\begin{equation}\label{eq:mellin}
Q_x(\rho)=\sum_{l\ge0}\sum_m\int_\R\beta_l(\xi)\,\Bigl|\int|y-x|^{-\sigma-i\xi}\,Y_{lm}\Bigl(\frac{y-x}{|y-x|}\Bigr)d\rho(y)\Bigr|^2d\xi .
\end{equation}
\item[(c)] If $s\le3$, or $s'\ge d-3$, or $d\le11$, then $\beta_l(\xi)>0$ for all $l\ge0$ and $\xi\ne0$. In this case $Q_x(\rho)\ge0$ for all $x$.
\end{enumerate}
\end{theorem}

In the limit $\kappa\to0$ this is, up to a factor $2(s-1)$ in the definition of $Q_x$, the identity for $\int|K_s*\rho|^2d\rho$ of the companion paper \cite[Theorem~1.1]{RSF}. The proof of (b) and (c) follows the proof given there. Theorems~\ref{thm:zero} and~\ref{thm:mp} use (c) only for $s\le3$, where its proof is short.
```

**CI, Section 2: two facts on reflectionless measures, and the notation.**

*[paper/reflectionless-cubic-identity/main.tex, lines 209–222]*

```tex
The class of reflectionless measures for a fixed $s$ is invariant under translations, dilations and multiplication by positive constants \cite[Section~5]{JN18}. So in all proofs we may assume that a given nice reflectionless measure is $1$-nice. Nice measures have no atoms. For a measure $\mu$ let
\[
\theta_\mu(x,r)=r^{-s}\mu(B(x,r)).
\]
For $\delta>0$ let $K_{s,\delta}(v)=v\max(|v|,\delta)^{-s-1}$. This kernel is odd, it agrees with $K_s$ for $|v|\ge\delta$, and $|K_{s,\delta}(v)|\le\min(|v|^{-s},\delta^{-s})$. We need the following facts from \cite{JN18}.

\begin{lemma}[Jaye--Nazarov]\label{lem:JN}
Let $1<s<d$, and let $\mu\ne0$ be a $1$-nice reflectionless measure for the $s$-Riesz transform. For every $\delta>0$ there is a continuous function $\sT_\delta:\R^d\to\R^d$ with the following properties.
\begin{enumerate}
\item[(a)] $|\sT_\delta(x)|\le C$ for all $x\in\R^d$ and $\delta>0$.
\item[(b)] $\sT_\delta(x)-\sT_{\delta'}(x)=\int[K_{s,\delta}(x-y)-K_{s,\delta'}(x-y)]\,d\mu(y)$ for $0<\delta\le\delta'$, and $\sT_\delta(x)-\sT_\delta(z)=\int[K_{s,\delta}(x-y)-K_{s,\delta}(z-y)]\,d\mu(y)$ for $x,z\in\R^d$.
\item[(c)] $\int\sT_\delta f\,d\mu\to0$ as $\delta\to0$ for every Lipschitz function $f$ with compact support.
\end{enumerate}
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 230–232]*

```tex
\begin{lemma}[limits]\label{lem:limit}
Let $s_n\to s$ with $s_n,s\in(1,d)$, let $\Lambda<\infty$, and let $\nu_n$ be measures with $\nu_n(B(x,r))\le\Lambda r^{s_n}$ for all $x$ and $r$. Suppose that $\nu_n\to\nu$ weakly, that is, $\int f\,d\nu_n\to\int f\,d\nu$ for all continuous $f$ with compact support. For $T>0$ let $\eps_n(T)$ be the supremum of $|\langle R(f\nu_n),1\rangle_{\nu_n}|$ for the exponent $s_n$ over all Lipschitz functions $f$ with support in $B(0,T)$, Lipschitz constant at most $1$, and $\int f\,d\nu_n=0$. If $\eps_n(T)\to0$ as $n\to\infty$ for every $T>0$, then $\nu$ is $\Lambda$-nice for the exponent $s$ and reflectionless for the $s$-Riesz transform.
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 241–264]*

```tex
From now on let $d\ge3$, let $s\in(1,d-1)$ be not an integer, and
\begin{equation}\label{eq:gamma}
k=\lceil s\rceil,\qquad\kc=2(k-s)\in(0,2),\qquad\gamma=\frac{2-\kc}4=\frac{s+1-k}2\in\bigl(0,\tfrac12\bigr).
\end{equation}
Then $2\le k\le d-1$. For $0<\kappa\le\kc$ let $s'=s+\kappa$ and $\sigma=s+\frac\kappa2$. We have
\begin{equation}\label{eq:range}
s'\le2k-s<k+1\le d,\qquad\sigma\le k,\qquad1-\frac\kappa2\ge2\gamma .
\end{equation}
The dependence on $\kappa$ is not always shown. For a finite measure $\nu$, $r>0$ and $\eps>0$ let
\begin{equation}\label{eq:DEH}
D_r(x)=\frac{\nu(B(x,r))}{r^\sigma}=r^{-\frac\kappa2}\theta_\nu(x,r),\qquad E_r=\int D_r^2\,d\nu,\qquad H_\eps=\int_\eps^\infty E_r\,\frac{dr}r .
\end{equation}
We write $H_0$ for the integral over $(0,\infty)$, which may be infinite. For $\eps>0$ it is finite, since $D_r\le r^{-\sigma}\nu(\R^d)$. Let
\begin{equation}\label{eq:Omega}
w(t)=\min\{t,t^{-\gamma}\},\qquad\Omega_\eps=\int_0^\infty w\Bigl(\frac r\eps\Bigr)E_r\,\frac{dr}r .
\end{equation}
In this paper $\Omega_\eps$ is the size of the errors that come from a mollification at the scale $\eps$. Since $\int_0^\infty w(\frac r\eps)\frac{d\eps}\eps=1+\frac1\gamma$,
\begin{equation}\label{eq:OmegaH}
\int_0^\infty\Omega_\eps\,\frac{d\eps}\eps=\Bigl(1+\frac1\gamma\Bigr)H_0 .
\end{equation}
We often replace sums over dyadic shells by integrals: $D_r(x)\le2^\sigma D_{r'}(x)$ for $r\le r'\le2r$, and if $G\ge0$ is a function on $(0,\infty)$ with $G(t)\le AG(t')$ for $t\le t'\le2t$, then
\begin{equation}\label{eq:shell}
\int_{\{a\le|x-y|<b\}}G(|x-y|)\,d\nu(y)\le2A\int_a^{2b}G(r)\,\nu(B(x,r))\,\frac{dr}r .
\end{equation}
```

**CI, Section 3.4: lower bound for the multipliers, square functions.**

*[paper/reflectionless-cubic-identity/main.tex, lines 345–352]*

```tex
We return to the notation of Section~\ref{ss:scales} and assume \eqref{eq:H}. By \eqref{eq:range} Theorem~\ref{thm:identity} applies to all $\kappa\in(0,\kc]$, and by \eqref{eq:H} so does part (c).

\begin{lemma}\label{lem:lower}
Suppose \eqref{eq:H}. For every $l\ge0$ there is $c_l>0$, which depends only on $d$, $s$ and $l$, with
\[
\beta_l(\xi)\ge c_l\min\{\xi^2,|\xi|^{-d}\}\qquad\text{for all }\xi\in\R\text{ and }0<\kappa\le\kc .
\]
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 370–384]*

```tex
For $\ph\in C_c^\infty(0,\infty)$, a spherical harmonic $Y$, a measure $\nu$, $\sigma>0$ and $r>0$ let
\begin{equation}\label{eq:S}
S_r^{\ph Y,\sigma}\nu(x)=r^{-\sigma}\int\ph\Bigl(\frac{|y-x|}r\Bigr)Y\Bigl(\frac{y-x}{|y-x|}\Bigr)d\nu(y).
\end{equation}

\begin{lemma}\label{lem:sf}
Suppose \eqref{eq:H}, and let $0<\kappa\le\kc$ and $\sigma=s+\frac\kappa2$. Let $\ph\in C_c^\infty(0,\infty)$ with $\int_0^\infty\ph(t)\,t^{\sigma-1}dt=0$, and let $Y$ be a spherical harmonic. Then for every bounded $\rho$ with compact support and every $x\in\R^d$
\begin{equation}\label{eq:sf}
\int_0^\infty\bigl|S_r^{\ph Y,\sigma}\rho(x)\bigr|^2\,\frac{dr}r\le C_{\ph,Y}\,Q_x(\rho).
\end{equation}
The constant depends only on $d$, $s$, $Y$, and on bounds for the support and for finitely many derivatives of $\ph$. If $\rho\ge0$, then
\begin{equation}\label{eq:sfJ}
\int\int_0^\infty\bigl|S_r^{\ph Y,\sigma}\rho(x)\bigr|^2\,\frac{dr}r\,d\rho(x)\le C_{\ph,Y}\int(K_s*\rho)\cdot(K_{s'}*\rho)\,d\rho .
\end{equation}
\end{lemma}
```

**CI, Sections 4 and 5: mollification, and the use of the reflectionless property.** (ν = χ_Rμ, m = ν(ℝ^d). The cut-off χ of CI: "Fix a function χ ∈ C_c^∞(B(0,2)) with 0 ≤ χ ≤ 1 and χ = 1 on B(0,1), and let χ_R = χ(·/R)"; line 140.)

*[paper/reflectionless-cubic-identity/main.tex, lines 392–402]*

```tex
Fix a radial function $\varpi\in C_c^\infty(B(0,1))$ with $\varpi\ge0$ and $\int\varpi=1$, and let $\varpi_\eps=\eps^{-d}\varpi(\cdot/\eps)$. We use the notation of Section~\ref{ss:scales}. For a finite measure $\nu$ and $\eps>0$ let $\nu_\eps=\nu*\varpi_\eps$; this is a measure with a smooth density, which has compact support if $\nu$ has. For $0<\kappa\le\kc$ let
\begin{equation}\label{eq:J}
\begin{gathered}
J_\eps=\int(K_s*\nu_\eps)\cdot(K_{s'}*\nu_\eps)\,d\nu_\eps,\qquad F_\eps=K_{s'}*\varpi_\eps*\varpi_\eps*\nu,\\
J_\eps^0=\frac12\iint K_s(a-b)\cdot\bigl[F_\eps(a)-F_\eps(b)\bigr]d\nu(a)\,d\nu(b).
\end{gathered}
\end{equation}

\begin{lemma}\label{lem:moll}
Let $\nu$ be a finite measure with compact support and $\theta_\nu\le1$, and let $0<\kappa\le\kc$ and $\eps>0$. Then the integral $J^0_\eps$ converges absolutely, and $|J_\eps-J^0_\eps|\le C\,\Omega_\eps$.
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 447–457]*

```tex
In this section $\mu\ne0$ is a $1$-nice reflectionless measure for the $s$-Riesz transform, $R>0$, $\nu=\chi_R\mu$, and $m=\nu(\R^d)\le\mu(B(0,2R))\le(2R)^s$. We estimate the number $J^0_\eps$ of \eqref{eq:J} for $0<\kappa\le\kc$ and $0<\eps\le R$. For $x\in\R^d$ and $\vr>0$ let
\begin{equation}\label{eq:N}
N(x,\vr)=\int_\vr^\infty\theta_\mu(x,t)\min\Bigl\{1,\frac Rt\Bigr\}\frac{dt}t+\frac1\vr\int_0^{6\vr}\theta_\mu(x,t)\,dt .
\end{equation}

\begin{lemma}\label{lem:osc}
For $\delta>0$ let $V_\delta=K_{s,\delta}*\nu-\chi_R\sT_\delta$ with the function $\sT_\delta$ of Lemma~\textup{\ref{lem:JN}}. If $x,z\in B(0,2R)$ and $\vr=|x-z|\ge\delta$, then
\begin{equation}\label{eq:osc}
|V_\delta(x)-V_\delta(z)|\le C\,\frac\vr R\,\bigl[N(x,\vr)+N(z,\vr)+|\sT_\vr(z)|\bigr].
\end{equation}
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 475–488]*

```tex
\begin{lemma}\label{lem:J0}
Let $L^{\eps\eps}=K_{s'}*\varpi_\eps*\varpi_\eps$. For $0<\eps\le R$
\begin{equation}\label{eq:J0N}
|J_\eps^0|\le\frac CR\iint(\eps+|x-z|)^{-s'}\,|x-z|\,\bigl[N(x,|x-z|)+N(z,|x-z|)+|\sT_{|x-z|}(z)|\bigr]\,d\nu(x)\,d\nu(z).
\end{equation}
Consequently, with $\ell(r)=1+\log^+\frac Rr$,
\begin{equation}\label{eq:J0L}
|J_\eps^0|\le\frac CR\int\int_\eps^{16R}r^{1-\frac\kappa2}\,D_r(x)\,\ell(r)\,\frac{dr}r\,d\nu(x),
\end{equation}
and for every $\eta\in(0,1]$
\begin{equation}\label{eq:J0eta}
|J^0_\eps|\le C\Bigl\{\bigl(H_\eps\,mR^{-\kappa}\,\eta^{2-\kappa}\,\ell(\eta R)^2\bigr)^{\frac12}+mR^{-\kappa}\,(mR^{-s})\,\eta^{-(s'-1)}\,\ell(\eta R)\Bigr\}.
\end{equation}
\end{lemma}
```

**CI, Section 6: rigidity, the square functions S^{i,σ}, compactness, and the inequality H_ε ≤ C{J_ε+Ω_ε}.**

*[paper/reflectionless-cubic-identity/main.tex, lines 511–517]*

```tex
\begin{lemma}\label{lem:rigid}
Let $\sigma>0$, and let $\lambda\ne0$ be a measure such that
\begin{equation}\label{eq:vanish}
\int\ph(|z-y|)\,Y\Bigl(\frac{z-y}{|z-y|}\Bigr)d\lambda(z)=0
\end{equation}
for all $y\in\supp\lambda$, all spherical harmonics $Y$ and all $\ph\in C_c^\infty(0,\infty)$ with $\int_0^\infty\ph(t)\,t^{\sigma-1}dt=0$. Then either $\lambda$ is a multiple of a point mass, or $\sigma$ is an integer and $\lambda=c\,\cH^\sigma|_V$ with an affine $\sigma$-plane $V$ and $c>0$.
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 527–549]*

```tex
\subsection{A sequence of square functions}\label{ss:family}
Fix $\ph_0\in C_c^\infty((\frac12,2))$ with $\ph_0\ge0$, $\ph_0\ne0$, and for $\ph\in C_c^\infty(0,\infty)$ and $\sigma>0$ let
\[
\ph^\sigma=\ph-\ph_0\int_0^\infty\ph(t)\,t^{\sigma-1}dt\Big/\int_0^\infty\ph_0(t)\,t^{\sigma-1}dt .
\]
So $\int\ph^\sigma t^{\sigma-1}dt=0$, and $\ph^\sigma$ depends continuously on $\sigma$ in $C^j$ for every $j$, with supports in a fixed compact set. Let $\cD$ be a countable subset of $C_c^\infty(0,\infty)$ such that every $\ph\in C_c^\infty(0,\infty)$ is a limit in $C^3$ of functions in $\cD$ with supports in a fixed compact subset of $(0,\infty)$. Let $(\ph_i,Y_i)_{i\ge1}$ be an enumeration of $\cD\times\{Y_{lm}\}_{l,m}$, and
\[
S^{i,\sigma}_r\nu=S_r^{\ph_i^\sigma Y_i,\sigma}\nu
\]
with the notation \eqref{eq:S}. If $\int\ph\,t^{\sigma-1}dt=0$ and $\ph_{i_n}\to\ph$ as above, then $\ph_{i_n}^\sigma\to\ph$. So if $S^{i,\sigma}_r\lambda(y)=0$ for all $i$ and all $r>0$, then \eqref{eq:vanish} holds at $y$ for all $\ph$ and $Y$.

\begin{lemma}[compactness]\label{lem:compact}
Let $0<\kappa_1<\kc$ and $A\ge1$. There are $N\in\N$ and $\eta_0>0$, which depend only on $d$, $s$, $\kappa_1$ and $A$, with the following property. Let $\sigma\in[s,s+\frac{\kappa_1}2]$, and let $\lambda$ be a measure such that
\begin{enumerate}
\item[(i)] $\lambda(B(0,1))=1$;
\item[(ii)] $\lambda(B(0,t))\le At^{k+1}$ for $t\ge1$;
\item[(iii)] there is a Borel set $G\subset B(0,1)$ with $\lambda(G)\ge\frac12$ and $\lambda(B(y,t))\le At^{s-\frac14}$ for all $y\in G$ and $\frac1N\le t\le1$.
\end{enumerate}
Then
\[
\sum_{i\le N}\int_{B(0,N)}\int_{1/N}^N|S^{i,\sigma}_t\lambda(y)|^2\,\frac{dt}t\,d\lambda(y)\ge\eta_0 .
\]
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 555–560]*

```tex
\begin{proposition}\label{prop:comp}
Suppose \eqref{eq:H}, and let $0<\kappa_1<\kc$. There is a constant $C$ that depends only on $d$, $s$ and $\kappa_1$ such that for all $\kappa\in(0,\kappa_1]$, all $\eps>0$ and all finite measures $\nu$ with compact support and $\theta_\nu\le1$
\[
H_\eps\le C\,\{J_\eps+\Omega_\eps\}.
\]
\end{proposition}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 574–577]*

```tex
Let $(x,r)$ be lower bad. For $y\in G'$ we have $D_r(x)^2\le A_0^{-2}(\frac tr)^{\frac12}D_t(y)^2\le CA_0^{-2}\int_\eps^{2r}(\frac{t'}r)^{\frac12}D_{t'}(y)^2\frac{dt'}{t'}$. We take the mean over $y\in G'$ with respect to $\nu$. For $M\ge1$ and $y\in\R^d$ we have
\begin{equation}\label{eq:cover}
\int_{B(y,Mr)\cap\supp\nu}\frac{d\nu(x)}{\nu(B(x,r))}\le C(d)\,M^d ;
\end{equation}
```

**CI, Section 7: the main estimate and the induction.**

*[paper/reflectionless-cubic-identity/main.tex, lines 591–607]*

```tex
In this section we suppose \eqref{eq:H}, and $\mu$, $R$, $\nu=\chi_R\mu$ and $m$ are as in Section~\ref{s:cut}. Then $\theta_\nu\le1$. For $0<\kappa\le\kc$ let
\begin{equation}\label{eq:h}
h_\kappa(R)=\int\int_0^\infty\theta_\nu(x,r)^2\,r^{-\kappa}\,\frac{dr}r\,d\nu(x)\in[0,\infty].
\end{equation}
This is the number $H_0$ for the exponent $\kappa$.

\begin{lemma}\label{lem:absorb}
Let $0<\kappa\le\kappa_1<\kc$. Suppose that $\fB>0$ and $A_1\ge1$ are such that
\begin{equation}\label{eq:hyp}
|J^0_\eps|\le A_1\bigl\{(H_\eps\fB)^{\frac12}+\fB\bigr\}\qquad\text{for }0<\eps\le R .
\end{equation}
There is a constant $C_0\ge1$ that depends only on $d$, $s$, $\kappa_1$ and $A_1$ such that
\begin{equation}\label{eq:absorb}
H_\eps\le C_0\{\Omega_\eps+\fB\}\qquad\text{for }0<\eps\le R ,
\end{equation}
and if $h_\kappa(R)<\infty$, then $h_\kappa(R)\le C_0\fB$.
\end{lemma}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 613–615]*

```tex
\begin{proposition}\label{prop:finite}
$h_\kappa(R)<\infty$ for all $\kappa\in(0,\kc)$ and $R>0$.
\end{proposition}
```

*[paper/reflectionless-cubic-identity/main.tex, lines 617–622]*

```tex
\begin{proof}
We may assume that $m>0$. Let $\kappa_1\in(0,\kc)$. By \eqref{eq:J0eta} with $\eta=1$ and $m\le(2R)^s$ the hypothesis \eqref{eq:hyp} holds for all $\kappa\in(0,\kappa_1]$ with $\fB=mR^{-\kappa}$ and with one constant $A_1$ that depends only on $d$ and $s$. So
\begin{equation}\label{eq:main1}
H_\eps\le C_0\{\Omega_\eps+mR^{-\kappa}\}\qquad\text{for }0<\eps\le R\text{ and }0<\kappa\le\kappa_1 ,
\end{equation}
where $C_0$ does not depend on $\kappa$. Let $\tau_0=[4C_0(2+\frac1\gamma)]^{-1}\le\frac18$.
```

**CI, Section 9: reduction of the maximum principle to a class of limits** (with the proof, since the notes use it for s = n and for s_j ↓ n).

*[paper/reflectionless-cubic-identity/main.tex, lines 863–876]*

```tex
We prove Theorem~\ref{thm:mp} by the argument of Eiderman and Nazarov \cite[Section~2]{EN18}. Let $\cA_d$ be the class of all measures $\mu=\rho\,dx$, where $\rho\ge0$ is continuous with compact support and $\rho\ne0$, and for $\mu\in\cA_d$ let $\theta_\mu^*=\sup_{x,r}r^{-s}\mu(B(x,r))$. By \cite[Theorem~E]{MP} there are constants $C_1$ and $C_2$, which depend only on $d$ and $s$, such that for $0<s<d-1$ and $\mu\in\cA_d$
\begin{equation}\label{eq:E}
\sup_{\R^d}|R^s\mu|\le\sup_{\supp\mu}|R^s\mu|+C_1\theta^*_\mu,\qquad\theta_\mu^*\le C_2\sup_{\R^d}|R^s\mu| .
\end{equation}

\begin{proof}[Proof of Theorem~\textup{\ref{thm:mp}}]
We have $1<s<\frac43+\eta_d\le\frac53<d-1$. Suppose that there is no such constant $C$ for this $s$. Then for every $n\in\N$ there is $\mu_n\in\cA_d$ with $\sup_{\R^d}|R^s\mu_n|=1$ and $\sup_{\supp\mu_n}|R^s\mu_n|\le\frac1n$. By \eqref{eq:E}, $\theta^*_{\mu_n}\le C_2$, and $\theta^*_{\mu_n}\ge\frac1{2C_1}$ for $n\ge2$. Choose $x_n$ and $r_n$ with $\mu_n(B(x_n,r_n))\ge\frac1{4C_1}r_n^s$, and let $\nu_n(A)=r_n^{-s}\mu_n(x_n+r_nA)$. Then $\nu_n\in\cA_d$ is $C_2$-nice, $\nu_n(B(0,1))\ge\frac1{4C_1}$, and $R^s\nu_n(x)=R^s\mu_n(x_n+r_nx)$. In particular $|R^s\nu_n|\le\frac1n$ on $\supp\nu_n$. A subsequence converges weakly to a measure $\nu$ with $\nu(\overline{B(0,1)})\ge\frac1{4C_1}$.

Let $f$ be a Lipschitz function with support in $B(0,T)$, Lipschitz constant at most $1$, and $\int f\,d\nu_n=0$. As $\nu_n$ has a bounded density with compact support, all integrals in \eqref{eq:pairing} for $\nu_n$ can be separated, and
\[
\langle R(f\nu_n),1\rangle_{\nu_n}=\iint K_s(x-y)f(y)\,d\nu_n(y)\,d\nu_n(x)=\int f\,R^s\nu_n\,d\nu_n .
\]
So $|\langle R(f\nu_n),1\rangle_{\nu_n}|\le\frac1n\,T\,\nu_n(B(0,T))\le\frac{C_2}nT^{s+1}$, and the hypothesis of Lemma~\ref{lem:limit} holds. Hence $\nu$ is a nonzero nice reflectionless measure for the $s$-Riesz transform. This contradicts Theorem~\ref{thm:zero}, applied to a multiple of $\nu$.
\end{proof}
```

**`paper/riesz-max-principle`, Theorem E** (called "(E)" in the notes).

*[paper/riesz-max-principle/main.tex, lines 130–136]*

```tex
\begin{thmL}{E}[the density form]\label{thm:E}
\textup{(a)} Let $0<s<d$ and $\mu\in\cA_d$. Then
\[
\sup_{\R^d}|R^s\mu|\le\sup_{\supp\mu}|R^s\mu|+C_1\theta_\mu,\qquad C_1=C_1(d,s)=\tfrac73\,4^s+8\max(1,s)\,4^{d+1}+(s+1)\max(1,s)\,2^s.
\]
\textup{(b)} Let $0<s<d-1$ and $\mu\in\cA_d$. Then $\theta_\mu\le c_2\sup_{\R^d}|R^s\mu|$ with $c_2=d\,2^{s+1}/(d-s-1)$.
```

**RSF: the identity for κ = 0, good pairs, lower bounds for the multipliers.** (K = K_s; d ≥ 2.)

*[paper/riesz-square-function/main.tex, lines 87–116]*

```tex
Let $1<s<d$. For three points $x,y,z\in\R^d$ we write throughout
\[
p=|x-y|,\qquad q=|x-z|,\qquad r=|y-z| .
\]
For distinct $x,y,z$ let
\begin{equation}\label{eq:B}
B_x(y,z)=\frac{r^{1-s}-q^{1-s}}{p^{s+1}}+\frac{r^{1-s}-p^{1-s}}{q^{s+1}}+(s-1)\bigl[K(y-x)\cdot K(y-z)+K(z-x)\cdot K(z-y)\bigr].
\end{equation}
Let $S=S^{d-1}$ be the unit sphere with its surface measure $\sigma$, and for every integer $l\ge0$ let $\{Y_{lm}\}_m$ be an orthonormal basis in $L^2(\sigma)$ of the space of real spherical harmonics of degree $l$. For $\tau\in\R$, $\tau\ne0$, let
\begin{equation}\label{eq:bl}
b_l(\tau)=\frac{\pi^{\frac d2-1}\,\Gamma(\frac{d+1-s}2)}{\Gamma(\frac{s-1}2)}\;\tau\,\im k_l(\tau),\qquad
k_l(\tau)=\frac{\Gamma\bigl(\frac{l+s+i\tau}2\bigr)\,\Gamma\bigl(\frac{l-1-i\tau}2\bigr)}{\Gamma\bigl(\frac{l+d-s-i\tau}2\bigr)\,\Gamma\bigl(\frac{l+d+1+i\tau}2\bigr)},
\end{equation}
and let $b_l(0)$ be the limit of $b_l(\tau)$ as $\tau\to0$.

\begin{theorem}\label{thm:identity}
Let $1<s<d$, and let $d\mu=\rho\,dx$ with a bounded real Borel function $\rho$ of compact support. Then
\begin{equation}\label{eq:identity}
\int|K*\mu|^2\,d\mu=\frac1{2(s-1)}\int\cQ_x(\mu)\,d\mu(x),\qquad \cQ_x(\mu)=\iint B_x(y,z)\,d\mu(y)\,d\mu(z),
\end{equation}
where all integrals converge absolutely. For every $x\in\R^d$
\begin{equation}\label{eq:mellin}
\cQ_x(\mu)=\sum_{l\ge0}\sum_m\int_\R b_l(\tau)\,\Bigl|\int|y-x|^{-s-i\tau}\,Y_{lm}\Bigl(\frac{y-x}{|y-x|}\Bigr)d\mu(y)\Bigr|^2d\tau .
\end{equation}
The functions $b_l$ are even, continuous and bounded, uniformly in $l$, and the series converges absolutely.
\end{theorem}

The proof of \eqref{eq:identity} is short. The first fraction in \eqref{eq:B} changes sign if $x$ and $y$ are exchanged, the second one if $x$ and $z$ are exchanged. So they do not contribute to the triple integral, and the last two terms contribute $2(s-1)\int|K*\mu|^2\,d\mu$. The two fractions are important nevertheless: they improve the size of the kernel for $|y-x|\ll|z-x|$ and for $|z-x|\ll|y-x|$, and they make the form $\cQ_x$ positive in many cases. For $s=d-1$ the identity \eqref{eq:identity} is an integrated version of the monotonicity formula of Weiss \cite{Wei99}; see Section~\ref{ss:weiss}.

\subsection{The sign}\label{ss:sign}
```

*[paper/riesz-square-function/main.tex, lines 118–132]*

```tex
\begin{theorem}\label{thm:sign}
Let $1<s<d$. The following statements are equivalent.
\begin{enumerate}
\item[(i)] $b_l(\tau)\ge0$ for all $l\ge0$ and $\tau\in\R$.
\item[(ii)] $\cQ_x(\mu)\ge0$ for all $x\in\R^d$ and all measures $\mu$ with a density in $C_c^\infty(\R^d)$.
\item[(iii)] We have
\begin{equation}\label{eq:G}
\psi\Bigl(\frac s2\Bigr)+\psi\Bigl(\frac{d-s}2\Bigr)\le\psi\Bigl(\frac32\Bigr)+\psi\Bigl(\frac{d+1}2\Bigr).
\end{equation}
\end{enumerate}
In this case $b_l(\tau)>0$ for all $l\ge0$ and $\tau\ne0$.
\end{theorem}

We call the pair $(s,d)$ \emph{good} if $1<s<d$ and \eqref{eq:G} holds.
```

*[paper/riesz-square-function/main.tex, line 476]*

```tex
Let $(s,d)$ be good. For every $l\ge0$ there is $\kappa_l>0$ such that $b_l(\tau)\ge\kappa_l|\tau|^{-(d+1-s)}$ for $|\tau|\ge1$. For $|\tau|\le1$ we have $b_1(\tau)\ge\kappa_1$, $b_l(\tau)\ge\kappa_l\tau^2$ if $l\ge2$, and $b_0(\tau)\ge\kappa_0\tau^4$.
```

## 3. Passages of the proof for s = 1 that are used for s = n (formulas (4) and (5), the class 𝓕)

In this section of the notes K(x) = x/|x|², R = R¹ and θ_μ = sup_{x,r}μ(B(x,r))/r; for Theorem M they are used with K_n in place of K. (1) is the inequality θ_μ ≤ C sup_{supp μ}|R¹μ|.

*[notes_D.md, line 279]*

- (K3) The compactness argument of Eiderman–Nazarov (arXiv:1701.04500, Theorem 2.3) and (E) on the sheet: sup_{ℝ^d}|R¹μ| ≤ sup_{supp μ}|R¹μ| + C_1θ_μ.

*[notes_D.md, lines 287–295]*

**Step 1 (compactness).** Suppose that (1) fails. By scaling there are ν_n = ρ_n dm_d (ρ_n ≥ 0 continuous, compactly supported) with θ_{ν_n} ≤ 1, ε_n := sup_{supp ν_n}|Rν_n| → 0 and ν_n(B(0,1)) ≥ ½. Let 𝓕 be the set of all measures ν ≠ 0 that are weak limits of sequences with θ_{ν_n} ≤ 1 and ε_n → 0. So 𝓕 ≠ ∅. Every ν ∈ 𝓕 satisfies ν(B(x,r)) ≤ r. 𝓕 ∪ {0} is closed under weak limits (diagonal sequences), and 𝓕 is invariant under rigid motions and under ν ↦ λ^{−1}ν(a+λ·). We show that 𝓕 = ∅.

*Decomposition.* Let φ be Lipschitz with support in B(a,2R), let χ = 1 on B(a,4R), χ = 0 off B(a,8R), χ smooth, 0 ≤ χ ≤ 1. For ν with bounded density and compact support and for y ∈ B(a,2R)

(4) R(φν)(y) = φ(y)Rν(y) + g(y) − φ(y)(V + h(y)), where g(y) = ∫(φ(w)−φ(y))χ(w)K(y−w)dν(w), V = ∫(1−χ(w))K(a−w)dν(w), h(y) = ∫(1−χ(w))[K(y−w)−K(a−w)]dν(w).

V does not depend on φ. Let P = P_ν(a,R) = Σ_{k≥0}2^{−k}ν(B̄(a,2^kR))/(2^kR) ≤ 2. If |∇φ| ≤ C/R and θ_ν ≤ 1, then |g|, |h| ≤ CP and |∇h| ≤ CP/R on B(a,2R), and |g(y)−g(x)| ≤ C(|x−y|/R)log(20R/|x−y|); use |K(p)−K(q)| = |p−q|/(|p||q|). Since ∫R(φν)·dφν = 0 by antisymmetry, (4) gives

(5) |V|∫φ²dν ≤ (sup_{supp ν}|Rν| + CP)∫φ dν for φ ≥ 0.

## 4. Proof of Theorem T

*[notes_D.md, line 337]*

*Remark.* CI, Proposition 7.2, gives (8) for κ < 2(⌈s⌉−s) if s ∉ ℤ. For an integer s = n and any κ_0 > 0, the induction in its proof leads from (8) for κ_0 to (8) for all κ < 2, because σ = n+κ/2 is not an integer for 0 < κ < 2. So for integers n (with (H)) a nonzero reflectionless measure cannot satisfy (8) for any κ > 0. Flat measures do not satisfy it. In Theorem T the positivity is used only for κ close to 2. In the limit κ = 2 it is the condition of Theorem A of the block N055 with d−s in place of s; so by Lemma 1 there one expects Theorem T for all 1 < s ≤ d−2 if d ≤ 19. This is checked only numerically (κ ≥ 1.7), and it is not used below.

*[notes_D.md, lines 339–361]*

*Proof of Theorem T.* Suppose μ ≠ 0. μ has no atoms. Let W ∈ C_c^∞(B(0,2)), 0 ≤ W ≤ 1, W = 1 on B(0,1), and let μ(B(0,1)) > 0. Put ρ = Wμ, P(y) = ∫|y−z|^{1−s′}dρ(z), 𝓛W(y) = ∫(W(y)−W(x))|y−x|^{−s−1}dμ(x).

*Step 1: an identity without cut-off errors.* Here Q_x(Wμ) is defined by the double integral over (y,z) whose integrand is symmetrized in y and z; for κ ≥ 1 the field K_{s′}∗(Wμ) alone need not converge absolutely. We integrate the center x of Q_x over the full measure μ, and only the two other points against ρ = Wμ:

(9) ∫Q_x(Wμ) dμ(x) = (a/(s′−1))∫P·𝓛W dμ.

By definition ∫Q_x(ρ)dμ(x) = I_1+I_2 with I_1 = ½∬K_{s′}(y−z)·D(y,z)dρ(y)dρ(z), D(y,z) = ∫[K_s(y−x)−K_s(z−x)]dμ(x), and I_2 = (a/(s′−1))∭(|y−z|^{1−s′}−|x−z|^{1−s′})|y−x|^{−s−1}dρ(y)dρ(z)dμ(x). The integrands (symmetrized in y,z) are absolutely integrable: with r = |y−z| and t = |x−y| the integrals are at most C∫∫∫_{r<t}(r/t)^{a}f(r)f(t)(dr/r)(dt/t)dμ and C∫∫∫_{t<3r}(t/r)^{κ/2}f(r)f(t)(dr/r)(dt/t)dμ with f(r) = r^{−κ/2}θ(y,r), and Schur's test and (8) apply; for large |x| the integrand is O(|x|^{−s−1}). By (8) ∫_0^1θ(y,t)dt/t < ∞ for μ-almost every y, so the renormalized transforms 𝒯_δ of Jaye–Nazarov (CI, Lemma 2.1) converge μ-a.e. and boundedly to a function 𝒯_0, and 𝒯_0 = 0 μ-a.e. because ∫𝒯_δf dμ → 0. So D = 0 a.e. and I_1 = 0. In I_2 exchange x and y in one half: I_2 = (a/(2(s′−1)))∭(|y−z|^{1−s′}−|x−z|^{1−s′})(W(y)−W(x))|y−x|^{−s−1}W(z)dμ³, which is the right side of (9).

*Step 2: a lower bound that does not degenerate as κ → 2.* By CI, Theorem 7 (b), (c), Q_x(ρ) is a sum of squares with multipliers β_l(ξ) ≥ 0, for every x (first for bounded densities; for μ-a.e. x also for ρ = Wμ, see [R6]). For l = 0 the factor Γ((l−1+κ/2−iξ)/2) = Γ((−a−iξ)/2) has a pole at a = ξ = 0, and therefore

(10) β_0(ξ) ≥ c·min{ξ²/(a²+ξ²), |ξ|^{−d}} with c > 0 independent of κ ∈ [1,2).

(So at κ = 2 the form also sees constant densities: σ-planes are no longer invisible.) Let h be the measure e^{−σt}ρ({z: log|z−y| ∈ dt}) on (−∞,t_0], t_0 = log 10, y ∈ B(0,8). Since s′−1 = σ−a, P(y) = ∫e^{at}dh(t). Let E ∈ C^∞(ℝ) with E(u) = e^u for u ≤ 3, E = 0 for u ≥ 5 and ∫E = 0. Then aP(y) = ∫aE(at)dh(t), and by Plancherel, Cauchy–Schwarz and (10)

(11) (aP(y))² ≤ C·∫|Ê(ξ/a)|²β_0(ξ)^{−1}dξ·Q_y(ρ) ≤ C·a·Q_y(ρ), because ∫|Ê(u)|²[(1+u²)/u²+|u|^d]du < ∞.

*Step 3.* Let 𝒬 = ∫Q_y(ρ)dμ(y). We have |𝓛W(y)| ≤ C(1+∫_0^1θ(y,t)dt/t), and this function is in L²(μ) on B(0,8) by (8); the part |y| > 8 of the right side of (9) is O(a). So (9) and (11) give 𝒬 ≤ C_μ(a𝒬)^{1/2}+C_μa, with C_μ independent of κ. Hence 𝒬 ≤ C_μ′a → 0 as κ → 2.

*Step 4.* So for a sequence κ_i → 2 and μ-almost every x ∈ B(0,1), Q_x(ρ) → 0. Fix x, let ζ ≥ 0 be a bump function on ℝ, g = h∗ζ (h for x in place of y) and g_a = (a/2)e^{−a|·|}∗g. Then −g_a″+a²g_a = a²g, and with u = g−g_a

∫(ξ²/(a²+ξ²))|ĝ|²dξ/(2π) = ∫gu dt = ∫u²dt + a^{−2}∫|g_a′|²dt ≥ ∫u²dt.

The left side is at most C·Q_x(ρ) → 0, and on every bounded interval g_a ≤ C·a∫e^{at}dh+o(1) → 0 by (11). So g → 0 in L² on bounded intervals. As κ → 2, g tends to (e^{−(s+1)t}dm(t))∗ζ, where m is the image of ρ under z ↦ log|z−x|. Hence ρ(ℝ^d∖{x}) = 0, which is impossible. ∎

*[notes_D.md, line 363]*

**[R6] Addition to Theorem T, Step 2: the sum of squares for ρ = Wμ.** Let B_x^κ(y,z) be the kernel of Q_x, symmetrized in y, z. For μ-almost every x we have (α) ∬|B_x^κ|dρdρ < ∞, by Step 1 and Fubini's theorem, and (β) ∫|y−x|^{−σ}dρ(y) < ∞, by (8) for an exponent κ′ ∈ (κ,2) and the Cauchy–Schwarz inequality. Fix such an x. Let ρ_δ be the restriction of ρ to {|y−x| > δ}, G the group generated by the dilations and rotations about x, and ρ_{δ,ε} = ∫η_ε(g)g_*ρ_δdg with an approximate identity η_ε on G. ρ_{δ,ε} has a bounded density with compact support, so CI, Theorem 7 (b), applies to it and to differences of such measures. For |y−x|, |z−x| ≥ δ/2 we have |B_x^κ| ≤ C_δ(1+|y−z|^{1−s′}); the averages of |gy−g′z|^{1−s′} over small g, g′ are at most C|y−z|^{1−s′}, and ∬|y−z|^{1−s′}dρdρ < ∞ by (8). So by dominated convergence Q_x(ρ_{δ,ε}) → Q_x(ρ_δ) as ε → 0, and Q_x(ρ_δ) → Q_x(ρ) as δ → 0 by (α); the same holds for differences. Hence the coefficient vectors converge in 𝓗, and by (β) the limit consists of the coefficients of ρ. ∎

## 5. Proof of Theorem M

### 5.1. Structure of the proof

*[notes_D.md, line 373]*

*Structure.* By Theorem T it is enough to prove (8) for every μ ∈ 𝓕_n. Fix κ_1 ∈ [1,2) and put γ = (2−κ_1)/4 ≤ ¼. By [R1] below, the results of CI, Sections 2–5, hold for s = n and 0 < κ ≤ κ_1, with constants that depend only on d, n, κ_1 and stay bounded as κ → 0; the weight w in CI, (2.4), is replaced by w(t) = min{t^{1/2},t^{−γ}}. For κ ∈ [κ_2,κ_1] with a fixed κ_2 > 0 no σ = n+κ/2 is an integer, and CI, Proposition 6.3, holds: H_ε ≤ C(J_ε+Ω_ε). So only small κ need a new argument:

*[notes_D.md, line 375]*

**Proposition B.** There are κ_2 ∈ (0,¼] and C, depending only on d, n (and the cut-off χ), such that for μ ∈ 𝓕_n, 0 < κ ≤ κ_2, R > 0, ν = χ_Rμ, m = ν(ℝ^d) and 0 < ε ≤ R: H_ε ≤ C{J_ε+Ω_ε+mR^{−κ}}. (Ω_ε depends on κ_1 through γ, and it grows when γ decreases; so it is enough to prove this for γ = ¼.)

*[notes_D.md, line 377]*

*Then (8) follows:* with CI, Lemma 4.1 and (5.6), H_ε ≤ C_0{Ω_ε+mR^{−κ}} with one constant C_0 for all κ ∈ (0,κ_1]. This is CI, (7.4), and the induction of CI, Proposition 7.2, gives h_κ(R) < ∞ for all κ < κ_1. As κ_1 < 2 is arbitrary, (8) holds, and μ = 0 by Theorem T, a contradiction.

### 5.2. [R1]: the results of CI for s = n

*[notes_D.md, lines 441–459]*

**[R1] The results of CI for s = n, 2 ≤ n ≤ d−2, and 0 < κ ≤ κ_1 < 2, place by place.** (Rewritten; it replaces the sentence "hold with the same proofs".) Conventions for s = n: CI puts k = ⌈s⌉, κ_c = 2(k−s), γ = (2−κ_c)/4, which would give κ_c = 0. We put instead **k := n+1, κ_1 ∈ (0,2) arbitrary in place of κ_c, γ := (2−κ_1)/4.** Then CI, (2.2), reads s′ = n+κ ≤ n+κ_1 < n+2 ≤ d, n < σ ≤ n+κ_1/2 < n+1 = k, 1−κ/2 ≥ 2γ. (This is the place where n ≤ d−2 is needed.) CI, (2.4), is replaced by the larger weight w(t) = min{t^{1/2},t^{−γ}}; so CI, (2.5), holds with 2+1/γ in place of 1+1/γ. The cut-off is χ = ψ⁸.

| Place in CI | Where s ∉ ℤ enters | What replaces it for s = n | Constant as κ → 0 |
|---|---|---|---|
| Lemmas 2.1, 2.2 (Jaye–Nazarov; limits) | nowhere; stated for 1 < s < d | – | no κ |
| Theorem 7 (a), (b) (identity, multipliers) | nowhere; needs 1 < s < d, 0 < κ < 2, s′ < d | – | an identity. For κ = 0 it is Theorem 1.1 of the manuscript on square functions (all real 1 < s < d): Q_x^0 = 𝒬_x/(2(s−1)) |
| Theorem 7 (c) (positivity) | nowhere; only (H) | – ; for other pairs see [R5] | – |
| Lemma 3.1 (β_l ≥ c_l min{ξ²,∣ξ∣^{−d}}) | only through the interval [0,κ_c] and through a_0 ≤ −γ | the interval [0,κ_1]; a_0 = −½+κ/4 ∈ [−½,−γ] again. The other arguments (l+σ)/2, (l+d−σ)/2, (l+d+1)/2−κ/4 stay in a compact subset of (0,∞), because σ < n+1 ≤ d−1 | c_l = c_l(d,n,κ_1). The proof treats the closed interval 0 ≤ κ ≤ κ_1; so c_l does not degenerate as κ → 0 |
| Lemma 3.2 (square functions ≤ Q_x) | nowhere | σ ∈ [n,n+κ_1/2] | uniform |
| Lemma 4.1 (∣J_ε−J_ε^0∣ ≤ CΩ_ε) | only through (2.2): s′ < d in (4.3), and 1−κ/2 ≥ 2γ in Schur's test; also s > 1 | d−s′ ≥ 2−κ_1 = 4γ, so (4.3) holds with C = C(d,n,κ_1). Schur's test: the exponent c_0 = min{3γ/2,½} does not depend on κ. In the last step (r/ε)^{1+κ/2} ≤ (r/ε)^{1/2} = w(r/ε) for r < ε | uniform |
| Lemma 5.1 (oscillation of V_δ) | nowhere; needs s > 1 | – | no κ |
| Lemma 5.2, (5.4)–(5.6) | only 2−κ ≥ 2−κ_c > 0 | 2−κ ≥ 4γ (integral ∫_0^ηu^{2−κ}(1+log(1/u))²du/u) and s′−1 ≥ n−1 ≥ 1 | uniform, C = C(d,n,κ_1) |
| Lemma 6.1 (rigidity) | nowhere; any σ > 0. For integers σ the measures cH^σ on σ-planes are allowed | – | – |
| **Lemma 6.2 (compactness)** | **essential: "σ is not an integer" excludes the planes** | true for κ ∈ [κ_2,κ_1], κ_2 > 0, because [n+κ_2/2,n+κ_1/2] contains no integer; in (ii) k+1 = n+2 | N and η_0 depend on κ_2 and degenerate as κ_2 → 0 |
| Proposition 6.3 (H_ε ≤ C{J_ε+Ω_ε}) | only through Lemma 6.2 | true for κ ∈ [κ_2,κ_1]; for κ ≤ κ_2 it is replaced by **Proposition B**, which is proved only for μ ∈ 𝓕_n | **not uniform for general reflectionless μ**, see below |
| Lemma 7.1 | only through Proposition 6.3 | formal: (5.6) with η = 1 gives (7.2) with 𝔅 = mR^{−κ}; insert it in Proposition 6.3 or in Proposition B and absorb H_ε < ∞ | C_0 = C_0(d,n,κ_1,χ), the same for all κ ∈ (0,κ_1] |
| Proposition 7.2 (h_κ(R) < ∞ for κ < κ_c) | only κ_1 < κ_c and Lemma 7.1 | κ_1 < 2 and μ ∈ 𝓕_n. With the new w the integral ∫_0^{ε_1}ε^τw(r/ε)dε/ε is ≤ (3+1/γ)min{r,ε_1}^τ for τ ≤ 1/8, so take τ_0 = min{1/8,[4C_0(3+1/γ)]^{−1}}. Start: E_r ≤ mr^{−κ} and κ = min{τ_0/2,κ_1}. The step τ_0 is the same at each stage because C_0 does not depend on κ | uses exactly that C_0 is uniform on (0,κ_1] |

*The constant in CI, Proposition 6.3, cannot be uniform as κ → 0 for all reflectionless measures.* Let μ = cH^n|_V, ν = χ_Rμ. Then H_ε ≥ c′mκ^{−1}(ε^{−κ}−(R/2)^{−κ}), but J_ε+Ω_ε+mR^{−κ} ≤ Cmε^{−κ}. So the constant is at least c/κ (take ε ≤ 2^{−1/κ}R/2). Hence Proposition B must use more than "reflectionless". It uses that μ is a limit of measures with bounded densities and small field; the small field enters in Step 3, the bounded densities in Steps 3 and 5. (For flat μ: E_r ≤ mr^{−κ} gives Ω_ε ≤ Cmε^{−κ} for κ ≤ ¼, and CI, (5.5), gives |J_ε^0| ≤ CmR^{−κ}.)

### 5.3. Proof of Proposition B: the classes of pairs and the Claim

*[notes_D.md, lines 379–386]*

*Proof of Proposition B.* We take the cut-off χ = ψ⁸ with ψ ∈ C_c^∞; so |∇χ_R| ≤ CR^{−1}χ_R^{7/8}. We follow the proof of CI, Proposition 6.3, with these classes of pairs (x,r), x ∈ supp ν, r ≥ ε:
- *trivial* if θ_ν(x,r) ≤ (r/R)^{1/4} or r ≥ δR. They contribute at most C_δmR^{−κ} to H_ε (use κ ≤ ¼, and θ_ν(x,r) ≤ C(R/r)^n for r ≥ R);
- *upper bad* as in CI: D_t(x) > A_0(t/r)^{1/4}D_r(x) for some t ≥ r. They contribute at most CA_0^{−2}H_ε;
- *lower bad* if ∫_{B(x,8r)}∫_0^r(t/r)^{1/2}D_t(y)²(dt/t)dν(y) > A_0²D_r(x)²ν(B(x,r)). By the covering inequality CI, (6.4), with M = 8, and Fubini they contribute at most CA_0^{−2}(H_ε+Ω_ε).

Fix A_0 so that the bad pairs give at most ½H_ε+CΩ_ε. The pairs with ε ≤ r ≤ Nε give at most C_NΩ_ε. For the other ("good") pairs it is enough to prove the

**Claim.** There are N, δ, κ_2, η_0 such that for all μ ∈ 𝓕_n, κ ≤ κ_2 and all good pairs Σ_{i≤N}∫_{B(x,Nr)}∫_{r/N}^{Nr}|S_t^{i,σ}ν|²(dt/t)dν ≥ η_0D_r(x)²ν(B(x,r)).

### 5.4. Proof of the Claim, Steps 1 to 3

*[notes_D.md, lines 388–404]*

*Step 1 (the limit is flat).* If the Claim fails, there are κ_i → 0, μ_i ∈ 𝓕_n, R_i and good pairs (x_i,r_i) with r_i/R_i → 0 for which the sum with N = i is less than i^{−1}D²ν(B). Let λ_i = ν_i(x_i+r_i·)/ν_i(B(x_i,r_i)). As in CI, Lemma 6.2, a subsequence converges to a measure λ for which all square functions with σ = n vanish on supp λ. By CI, Lemma 6.1, λ is a point mass or cH^n|_V. A point mass contradicts the lower-good inequality. So λ = cH^n|_V, where V meets the closed unit ball and c is bounded above and below.

*Step 2 (measures with bounded density near λ).* Let χ_i(y) = χ_{R_i}(x_i+r_iy). The pair is not trivial, so max_{B(0,1)}χ_i ≥ (r_i/R_i)^{1/4}, and |∇log χ_i| ≤ C(r_i/R_i)χ_i^{−1/8}; hence χ_i/χ_i(0) → 1, uniformly for |y| ≤ T_i := (R_i/r_i)^{1/2}. So μ̃_i := χ_i(0)μ_i(x_i+r_i·)/ν_i(B(x_i,r_i)) also converges to λ. It satisfies μ̃_i(B(y,t)) ≤ G_it^n with G_i ≤ T_i^{1/2}, and by the goodness of the pairs

(12) ∫_{B(0,7)}∫_0^1t^{1/2}(t^{−n}μ̃_i(B(y,t)))²(dt/t)dμ̃_i(y) ≤ C, ∫_{|x|>T}|x|^{−n−1}dμ̃_i ≤ C(T^{−1/2}+T_i^{−1/2}) for T ≥ 1.

As μ_i ∈ 𝓕_n, there are measures m_{ij} → μ̃_i (j → ∞) with bounded densities and compact supports, growth ≤ G_i and |K_n∗m_{ij}| ≤ e_{ij} on supp m_{ij}, e_{ij} → 0.

*Step 3 (no energy is lost).* Let W ∈ C_c^∞(B(0,4)), 0 ≤ W ≤ 1, W = 1 on B(0,3). For a measure m with bounded density and compact support the identity behind (9), for κ = 0, is

(13) ∫Q_x^0(Wm)dm(x) = ∫W(K_n∗(Wm))·(K_n∗m)dm + (2(n−1))^{−1}∬(P(y)−P(x))(W(y)−W(x))|y−x|^{−n−1}dm(x)dm(y), P = |·|^{1−n}∗(Wm).

For m = m_{ij} the first term is at most C(i)e_{ij}, because K_n∗(Wm_{ij}) is bounded on supp m_{ij} uniformly in j by (4) and (5). In the second term the triples (x,y,z) with a distance < τ contribute at most Cτ^{1/2} by (12), for j ≥ j(i), and large |x| is controlled by (12); see [R7]. So for suitable j = j(i) and m_i := m_{ij(i)} the right side of (13) converges to its value for λ. For λ itself (13) holds without the first term:

(14) ∫Q_x^0(Wλ)dλ(x) = b²c³∫_VW²dH^n = the second term for λ, b = π^{(n+1)/2}/Γ((n+1)/2).

(The proof is in [R2]; here Q_x^0(Wλ) is defined as the sum of squares.) Hence ∫Q_x^0(Wm_i)dm_i(x) → ∫Q_x^0(Wλ)dλ(x).

### 5.5. [R7]: addition to Step 3

*[notes_D.md, line 482]*

**[R7] Addition to Step 3: triples with a small distance.** Write the second term of (13) as an integral over (x,y,z) with the factor W(z). If t is the smallest of the three distances and the two others are between r and 2r, t ≤ r ≤ 16, then the integrand is at most Ct^{1−n}r^{−n}, both for t = |x−y| and for t = |y−z| or |x−z|. Integrate over the two shells around the common point y of the two shorter sides: we get Ctθ(y,t)θ(y,r) = C(t/r)^{1/4}t^{1/2}f(t)f(r), f(t) = t^{1/4}θ(y,t), θ(y,t) = t^{−n}m(B(y,t)). By Schur's test for the kernel (t/r)^{1/4}, t ≤ r, and (12), the triples with smallest distance < τ contribute at most Cτ^{1/2}. The part |x| > T contributes at most C(T^{−1/2}+T_i^{−1/2}) by the second inequality in (12). In (12) m_{ij} may replace μ̃_i for j ≥ j(i): the scales t < τ_i contribute at most C(i)τ_i^{1/2} by the growth of m_{ij}, and for t ≥ τ_i one uses the weak convergence.

### 5.6. [R2]: proof of formula (14)

*[notes_D.md, lines 461–472]*

**[R2] Proof of (14).** (Rewritten; it replaces the remark in brackets after (14).) Let s ∈ (n−½,n) be so close to n that (s,d) is still a good pair; good means ψ(s/2)+ψ((d−s)/2) ≤ ψ(3/2)+ψ((d+1)/2), and for s = n the inequality is strict. Let T2_s(m) be the second term of (13) with s in place of n, and Q_x^{0,s} the form for the exponent s and κ = 0.

(a) *∫Q_x^{0,s}(Wλ)dλ(x) = T2_s(λ).* λ has growth n > s, so all integrals in the derivation of (9) for κ = 0 converge absolutely near the diagonals; for large |x| the integrand (symmetrized in y,z) is O(|x|^{−s−1}), and s+1 > n. The first term vanishes, because ∫_V[K_s(y−x)−K_s(z−x)]dλ(x) = 0 for y,z ∈ V by symmetry.

(b) *For x ∈ V the number Q_x^{0,s}(Wλ) is the sum of squares Σ_{l,m}∫β_l^{(s)}|ĥ^{(s)}_{lm}|²dξ, ĥ^{(s)}_{lm}(ξ;x) = ∫|y−x|^{−s−iξ}Y_{lm}(…)W(y)dλ(y).* This holds for the bounded densities ρ_ε = (Wλ)∗ϖ_ε. They have growth n uniformly in ε, and by the bounds for the kernel (manuscript on square functions, Lemma 2.1) the double integrals over {p < τ or q < τ or r < τ} tend to 0 as τ → 0, uniformly in ε, since n > s. So Q_x(ρ_ε) → Q_x(Wλ) and Q_x(ρ_ε−ρ_{ε′}) → 0. As β_l^{(s)} ≥ 0, the coefficient vectors form a Cauchy sequence, and they converge pointwise.

(c) *Limit s ↑ n.* Write y = x+rω, ω ∈ S^{n−1} ⊂ V. Then ĥ^{(s)}_{lm}(ξ;x) = c∫_0^∞r^{z−1}F_{lm}(r)dr, z = n−s−iξ, F_{lm}(r) = ∫_{S^{n−1}}Y_{lm}(ω)W(x+rω)dω. Integrating by parts, ĥ^{(s)}_{lm} = c(−z)^{−k}∫_0^∞r^{z−1}(r∂_r)^kF_{lm}(r)dr, and (r∂_r)^kF_{lm} = O(r) for k ≥ 1. We use two bounds.
(M1) Σ_m|∫_{S^{n−1}}Y_{lm}g dω|² ≤ Cl^{d−n−1}‖g‖²_{L²(S^{n−1})} for l ≥ 1. *Proof:* by O(n)×O(d−n)-invariance the left side is Σ_jμ_{l,j}‖g_j‖², g_j = component of degree j of g, where μ_{l,j} = 0 unless l−j = 2m, m ≥ 0 an integer, and then, with α = (d−n)/2−1 ≥ 0, β′ = n/2−1+j (value at the end point and norm of the Jacobi polynomial P_m^{(α,β′)}), μ_{l,j} = 2|S^{d−n−1}|^{−1}(l+d/2−1)Γ(m+α+1)Γ(m+α+β′+1)/(Γ(α+1)²m!Γ(m+β′+1)) ≤ Cl(m+1)^α(m+β′+1)^α ≤ Cl^{1+2α}.
(M2) β_l^{(s)}(ξ) ≤ Cξ²(l²+ξ²)^{(s−d−3)/2} for l ≥ 2, β_0^{(s)} ≤ C min{ξ²,1}, β_1^{(s)} ≤ C, uniformly in s. *Proof:* |k_l| ≤ C(l²+ξ²)^{(s−d−1)/2} by Stirling's formula, and by CI, (3.4), 0 < Θ_l ≤ C|ξ|/(l²+ξ²).
By (M1) (with Minkowski's inequality in r) and (M2) the part l ≥ 2 of the sum is dominated by C_kΣ_ll^{d−n−1}(l²+ξ²)^{(n−d−3)/2}ξ²|z|^{−2k} ≤ C_kΣ_ll^{−4}min{1,|ξ|^{2−2k}}, uniformly in s and in x ∈ V∩B(0,9) (k = 1 for |ξ| < 1, k = 2 for |ξ| ≥ 1). For l = 0 the bound is the same; for l = 1 we have F_{1m}(0) = 0, so ĥ_{1m} is bounded near ξ = 0. For x ∈ V∖B(0,9) both sides are O(|x|^{−n−1/2}). So we may let s ↑ n under the sum and the integrals: ∫Q_x^0(Wλ)dλ(x) = lim T2_s(λ) = T2_n(λ), where Q_x^0(Wλ) := Σ∫β_l|ĥ_{lm}|²dξ with ĥ_{lm} = lim_{s↑n}ĥ^{(s)}_{lm} (for even l this has a simple pole at ξ = 0, which is harmless since β_l = O(ξ²) for l ≠ 1). ∎

*Check:* by homogeneity both sides of (14) are a constant times c³∫_VW²dH^n. For T2_n(λ) the constant is b² (symbols 2π^{(n+1)/2}Γ((n−1)/2)^{−1}|k|^{−1} of W ↦ P and π^{(n+1)/2}Γ((n+1)/2)^{−1}|k| of the second factor). The sum of squares, computed with (M1) as an identity for (n,d) = (2,4), (2,5), (3,5), (3,7), (4,6) and l ≤ 40, 80, 160, extrapolates to b²·(1.000 ± 0.0004). So no energy is lost in the limit s ↑ n.

### 5.7. Step 4

*[notes_D.md, lines 406–408]*

*Step 4 (strong convergence).* CI, Theorem 7, excludes κ = 0. For κ = 0 the sum of squares is Theorem 1.1 of the manuscript on square functions (RSF, for all real 1 < s < d, 2(s−1)Q_x^0 = 𝒬_x), with the lower bounds for the multipliers in RSF, Lemma 4.5. So Q_x^0(ρ) = ‖T_xρ‖² with values T_xρ = (β_l(ξ)^{1/2}·(Mellin coefficients)) in a Hilbert space 𝓗. Let e = (e_{lm}) with finitely many e_{lm} = β_l^{−1/2}g̃_{lm} ≠ 0, where g̃_{lm} is the Mellin transform of a function g_{lm} ∈ C_c^∞(0,∞), and ∫g_{lm}dt/t = 0 if l ≠ 1. These e are dense in 𝓗 (if f ⊥ e for all of them, the Fourier transform of ξf_{lm}β_l^{−1/2} vanishes), and ⟨T_xρ,e⟩ is an integral of ρ against a continuous function with compact support in ℝ^d∖{x}, which depends continuously on x. So T_x(Wm_i) converges weakly to T_x(Wλ), and the integrals of the squared norms against dm_i and dλ converge by Step 3. Therefore limsup_i∫‖T_x(Wm_i)−g(x)‖²dm_i(x) ≤ δ² if g is a finite sum of functions a_k(x)e_k, a_k ∈ C_c, with ∫‖T_x(Wλ)−g‖²dλ ≤ δ². *Decisive for what follows:* at κ = 0 the factor Γ((l−1−iξ)/2) has a pole for l = 1, ξ = 0, so β_1(0) > 0, and β_1(ξ) ≥ c·min{1,|ξ|^{−d}}. Hence the square functions with l = 1 are bounded linear functions of T_xρ in L²(dt/t) without a moment condition. This is what allows the square function of Jaye–Nazarov–Tolsa in Step 5, whose kernel has no cancellation; for κ > 0, β_1(0) = 0 and it would be false. It follows that they have no energy at small scales:

(15) limsup_i∫∫_0^τ|t^{−n}∫((y−x)/t)ϕ(|y−x|/t)W(y)dm_i(y)|²(dt/t)dm_i(x) → 0 as τ → 0, for every ϕ ∈ C_c^∞([0,∞)) that is constant near 0.

### 5.8. Step 5, with [R3a], [R3b], [R3c]

*[notes_D.md, lines 410–439]*

*Step 5 (contradiction).* **[R3] (Rewritten completely; the covering by balls of radius τ is no longer needed.)**

**[R3a] What is used from Jaye–Nazarov–Tolsa** (JNT: Adv. Math. 339 (2018), arXiv:1612.04754; the numbers are those of the arXiv version). Let s = n, 𝒟 a dyadic lattice, B_Q = B(x_Q,4√d ℓ(Q)), ϕ_Q the bump function of the cube Q (ϕ_Q = 1 on B(x_Q,2√d ℓ(Q)), support in B_Q), I(Q) = ∫ϕ_Qdμ, D(Q) = ℓ(Q)^{−n}I(Q), β(Q)² = I(Q)^{−1}inf_L∫(dist(x,L)/ℓ(Q))²ϕ_Qdμ over n-planes L, S_tμ(x) = t^{−n−1}∫(x−y)ϕ(|x−y|/t)dμ(y), and S^A(Q) = ∫_{AB_Q}∫_{ℓ(Q)/A}^{Aℓ(Q)}|S_tμ|²(dt/t)dμ. *Theorem 3.2 of JNT:* Σ_{Q∈𝒟}β(Q)²D(Q)²I(Q) ≤ CΣ_{Q∈𝒟}S^A(Q) for all locally finite μ with sup_QD(Q) < ∞. This is not enough here: the right side contains the scales near 1, where Wλ is cut off, and there it does not tend to 0. We need the following localized form.

**Lemma L.** There are C, A and ε > 0, depending only on d, n and ϕ, such that for every locally finite measure μ with sup_QD(Q) < ∞ and every ℓ_0 > 0
(M3) Σ_{ℓ(Q)≤ℓ_0}β(Q)²D(Q)²I(Q) ≤ C{Σ_{ℓ(Q)≤ℓ_0}S^A(Q) + Σ_{ℓ(P)>ℓ_0}(ℓ_0/ℓ(P))^{2ε}β(P)²D(P)²I(P)}.

*Proof.* Let 𝒟_0 = {Q ∈ 𝒟: ℓ(Q) ≤ ℓ_0} and Υ = βD. The proof is the one of JNT, Theorem 3.2; one has to observe in which direction the scales move. ε is the number of JNT, Section 6; Λ and α are those of Proposition 9.1; M is that of Proposition 7.1; A is the largest of the numbers A there (S^A(Q) increases with A).
(i) *Lemma 8.1 (domination from above): the only step that goes to larger cubes.* Q′ dominates Q from above if ½B_{Q′} ⊃ B_Q and Υ(Q′) > (ℓ(Q′)/ℓ(Q))^εΥ(Q); 𝒟_up is the set of the cubes that are not dominated. As sup Υ < ∞, every Q ∉ 𝒟_up with Υ(Q) > 0 is dominated by some Q̃ ∈ 𝒟_up. For P ∈ 𝒟_up and j ≥ 1 the cubes Q with Q̃ = P and ℓ(Q) = 2^{−j}ℓ(P) satisfy Υ(Q)² ≤ 2^{−2εj}Υ(P)² and ΣI(Q) ≤ CI(P). If Q ∈ 𝒟_0, then 2^{−j}ℓ(P) ≤ ℓ_0. Summing over these j we get Σ_{𝒟_0}Υ²I ≤ CΣ_{P∈𝒟_up∩𝒟_0}Υ(P)²I(P) + CΣ_{ℓ(P)>ℓ_0}(ℓ_0/ℓ(P))^{2ε}Υ(P)²I(P).
(ii) *Proposition 9.1.* If P ∈ 𝒟_up∩𝒟_0, β(P) > 0 and α_μ(ΛP) ≤ α, then Υ(P)²I(P) ≤ CS^A(P), with the same cube P.
(iii) *Alternative 8.2 and Lemma 6.3.* If P ∈ 𝒟_up∩𝒟_0, β(P) > 0 and α_μ(ΛP) ≥ α, then either D(P)²I(P) ≤ CS^A(P), or P is dominated from below by a finite bunch of cubes Q_j ∈ 𝒟_M(μ). By Definition 6.1 (3), 3B_{Q_j} ⊂ 3B_P; so ℓ(Q_j) ≤ ℓ(P) ≤ ℓ_0. The computation of Lemma 6.3 gives for the cubes P of the second kind ΣD(P)²I(P) ≤ C(ε)Σ_{𝒟_M(μ)∩𝒟_0}D(Q)²I(Q). Note Υ ≤ CD.
(iv) *Lemmas 6.2 and 7.2 (instead of Proposition 7.1).* Let 𝒢 = 𝒟_M(μ)∩𝒟_0. If a bunch of cubes of 𝒟_M(μ) dominates Q ∈ 𝒢 from below, its cubes are in 𝒢 by the same inclusion. So 𝒢_down = 𝒟_{M,down}(μ)∩𝒟_0. By Lemma 6.2 for 𝒢 and Lemma 7.2 for the cubes of 𝒢_down, Σ_𝒢D²I ≤ CΣ_{𝒢_down}D²I ≤ CΣ_{𝒟_0}S^A(Q).
(i)–(iv) give (M3). ∎ (JNT write "finite measure" in Proposition 7.1, Corollary 8.3 and Section 9, but the proofs, including Sections 10 and 11, use only sup_QD(Q) < ∞. Here all measures are finite anyway.)

**[R3b] The β-energy tends to 0.** Let ρ_i = Wm_i. These are finite measures with bounded density and support in the closed ball B̄(0,4), sup_QD(Q) < ∞ for each i, and ρ_i → Wλ weakly. Let 𝔅_i = Σ_{Q∈𝒟}β(Q)²D(Q)²I(Q) for μ = ρ_i. *Claim:* 𝔅_i → 0. Fix ℓ_0 > 0. For ℓ(P) > ℓ_0 use the plane V in the definition of β(P), D(P) ≤ ℓ(P)^{−n}ρ_i(ℝ^d) and Σ_{ℓ(P)=2^k}ϕ_P ≤ C:
Σ_{ℓ(P)>ℓ_0}β(P)²D(P)²I(P) ≤ Cℓ_0^{−2n−2}ρ_i(ℝ^d)²η_i, η_i := ∫dist(x,V)²dρ_i(x) → 0 (i → ∞), because Wλ lives on V.
For ℓ(Q) ≤ ℓ_0 use (M3). The last sum in (M3) is at most the sum just estimated. The first one is at most C∫∫_0^{Aℓ_0}|S_tρ_i(x)|²(dt/t)dm_i(x), since ρ_i ≤ m_i and the balls AB_Q with ℓ(Q) = 2^k overlap at most C(A) times. This is (15) with τ = Aℓ_0; the function in (15) is −S_tρ_i. So limsup_i𝔅_i ≤ C limsup_i∫∫_0^{Aℓ_0}|S_tρ_i|²(dt/t)dm_i for every ℓ_0 > 0, and the right side tends to 0 as ℓ_0 → 0 by (15).

In the notation D_i(x,r) = r^{−n}ρ_i(B(x,r)), β_i(x,r)² = inf_Lr^{−n−2}∫_{B(x,r)}dist(y,L)²dρ_i(y) (n-planes L) this means
(M4) ∫∫_0^∞β_i(x,r)²D_i(x,r)(dr/r)dρ_i(x) ≤ C𝔅_i → 0.
Indeed, for 2^k ≤ r < 2^{k+1} choose Q ∈ 𝒟 with ℓ(Q) = 2^{k+1} and x in the closure of Q; then B(x,r) ⊂ B(x_Q,2√d ℓ(Q)), so β_i(x,r)² ≤ Cβ(Q)²D(Q), D_i(x,r) ≤ CD(Q) and ϕ_Q(x) = 1. (Note the two normalizations: JNT divide by the mass, Edelen–Naber–Valtorta by r^n.)

**[R3c] The theorem of Edelen, Naber and Valtorta** (ENV: Math. Z. 310 (2025), no. 45, arXiv:1612.08052), Theorem 2.11 (U), with k = n in ℝ^d. *Statement:* let μ* be a non-negative Borel-regular measure in B_1, (𝒞,r_x) a covering pair for μ* with r_x ≤ 1, and μ*{z ∈ B_1: ∫_{r_z}^2β^k_{μ*,2,ε̄_β}(z,r)²dr/r > M} ≤ Γ (their (2.13)). If Θ_*^k(μ*,𝒞,x) ≤ b for μ*-a.e. x, then μ*(B_1) ≤ c(d)(ε̄_β+b+M)+Γ.
*Application.* Choose ϱ_0 < 1 with λ(B(0,ϱ_0)) ≥ ½; this is possible because λ(B(0,1)) = 1. Let μ* = ρ_i|_{B̄(0,ϱ_0)}, 𝒞 = B̄(0,ϱ_0), δ′ > 0 and r_x = max{r ∈ (0,1]: r^{−n}μ*(B(x,r)) ≤ δ′} for x ∈ 𝒞. The hypotheses:
1. *μ* is a non-negative Borel-regular measure in B_1:* it is finite with a bounded density and support in B̄(0,ϱ_0) ⊂ B_1.
2. *(𝒞,r_x) is a covering pair (Definition 2.5: 𝒞 closed, 𝒞 ⊃ spt μ*, r_x ≥ 0), and r_x ≤ 1:* clear. The maximum exists, since r ↦ μ*(B(x,r)) is continuous. **r_x > 0 for every x, since μ*(B(x,r)) ≤ C_ir^d and d > n.** So 𝒞 = 𝒞_+, 𝒞_0 = ∅. Here it is decisive that the approximating measures have density 0 in dimension n; for the flat limit itself r_x would be 0.
3. *The truncation ε̄_β:* we take ε̄_β = 0, which is allowed by their Remark 2.2. Then β^n_{μ*,2,0}(x,r)² = inf_Lr^{−n−2}∫_{B(x,r)}dist(y,L)²dμ* ≤ β_i(x,r)².
4. *(2.13):* for r_x < r ≤ 1 we have D_i(x,r) ≥ r^{−n}μ*(B(x,r)) > δ′, so β_i(x,r)² ≤ δ′^{−1}β_i(x,r)²D_i(x,r). For 1 ≤ r ≤ 2, β_i(x,r)² ≤ η_i → 0. By Chebyshev's inequality and (M4), for i large (2.13) holds with Γ = Γ_i := 2C(δ′M)^{−1}𝔅_i → 0.
5. *Density bound:* for 𝒞 = 𝒞_+ and finite μ* the density is Θ_*^n(μ*,𝒞,x) = (r_x/50)^{−n}μ*(B(x,r_x/50)) (their remark after (2.11)); this is at most 50^nr_x^{−n}μ*(B(x,r_x)) ≤ 50^nδ′ =: b.
*Conclusion:* ρ_i(B̄(0,ϱ_0)) ≤ c(d)(50^nδ′+M)+Γ_i. Choose δ′ and M with c(d)(50^nδ′+M) ≤ ⅛ and let i → ∞. The left side tends to λ(B̄(0,ϱ_0)) ≥ ½, a contradiction. This proves the Claim, hence Proposition B and Theorem M. ∎

## 6. Additional pairs (n,d), and the range n ≤ s < n+η

*[notes_D.md, line 480]*

**[R5] Which pairs (n,d).** (Rewritten; a proof replaces the numerical statement.) (H) is used only for 0 < Θ_l < π (CI, Section 3.3) for s = n and 0 ≤ κ < 2. *This holds for every good pair (s,d) and every κ ∈ [0,2) with s+κ < d.* Proof: Θ_l > 0 is proved in CI without (H), and so is Θ_l < π if s ≤ 3 or s+κ ≥ d−3. In the other case put p_1 = 3/2+κ/4, p_2 = (d+1)/2−κ/4, σ = s+κ/2. The proof in CI (Lemma 4.2 of the manuscript on square functions and CI, (3.7)) needs only the order of the four numbers, which is shown there, and f(κ) := ψ(p_1)+ψ(p_2)−ψ(σ/2)−ψ((d−σ)/2) > 0. For κ = 0 this is the condition "good" (strict for all integer pairs in question). And 4f′(κ) = [ψ′(p_1)−ψ′(σ/2)]+[ψ′((d−σ)/2)−ψ′(p_2)] > 0, because ψ′ is decreasing, p_1 < σ/2 and (d−σ)/2 < p_2. ∎ *What is needed is a uniform lower bound, not only β_l ≥ 0:* the bound of CI, Lemma 3.1, for 0 ≤ κ ≤ κ_1, and (10). Its proof uses that the limit of Ξ_l/η as η → 0 is positive for every κ ∈ [0,κ_1]; for l = 0 this limit is f(κ) ≥ f(0) > 0, and for l ≥ 1 it is positive by the same argument with ψ in place of A. The rest of the proof of Lemma 3.1 and (10) do not change. So (H) can be replaced by "(n,d) is good" in Theorems T and M. This adds n = 4 and n = d−4 for d ≤ 15, and n = 5, 7 for d = 12.

*[notes_D.md, lines 474–478]*

**[R4] The range n ≤ s < n+η.** (Rewritten; it replaces "the same proof applies".) Suppose that the maximum principle fails for exponents s_j ↓ n, s_j > n. The constants in CI, (9.1), are bounded for s near n < d−1. So, as for s = n, there are measures ν_j with bounded densities and compact supports, ν_j(B(x,r)) ≤ r^{s_j}, sup_{supp ν_j}|K_{s_j}∗ν_j| → 0 and ν_j(B(0,1)) ≥ c > 0, and a subsequence converges weakly to some μ ≠ 0. By CI, Lemma 2.2, μ is reflectionless for the exponent n, and θ_μ ≤ 1. Let 𝓕_n^+ be the class of these limits. We show 𝓕_n^+ = ∅ in the same way as 𝓕_n = ∅. [R1] and Theorem T concern only μ and the exponent n. The approximating measures occur only in Steps 2–5 of the proof of Proposition B. There m_{ij} now belongs to the exponent s_j: its growth is ≤ 2G_it^{s_j} for large j, and |K_{s_j}∗m_{ij}| ≤ e_{ij} → 0 on supp m_{ij}.
*Step 3:* (13) holds with s_j in place of n. Its first term is ≤ C(i)e_{ij}. Its second term converges for j → ∞ to the value for μ̃_i and the exponent n: off the diagonals the integrand converges uniformly, and the triples with a distance < τ contribute at most C(i)τ^{1/2}, uniformly in j. So with suitable j(i) the integrals ∫Q_x^{0,s_{j(i)}}(Wm_i)dm_i(x) converge to ∫Q_x^0(Wλ)dλ(x).
*Step 4:* the multipliers β_l^{(s)} depend continuously on s, and β_l^{(s)} ≥ c_l min{ξ²,|ξ|^{−d}} uniformly for s near n. The test vectors e are chosen for each s, as β_l^{(s)}(ξ)^{−1/2} times the Mellin transform of a fixed g ∈ C_c^∞(0,∞) (with ∫g dt/t = 0 if l ≠ 1); they converge in 𝓗 as s ↓ n. So (15) holds with t^{−s_i} in place of t^{−n}, and as t^{−n} ≤ t^{−s_i} for t < 1, it holds as stated.
*Step 5* uses only (15), the weak limit and the exponent n. For each i the measure ρ_i has a bounded density, so sup_QD(Q) < ∞ and r_x > 0. Nothing changes. ∎
For s_j ↑ n the inequality t^{−n} ≤ t^{−s_i} is false for t < 1, and Step 5 fails, as it must: C*(d,s) → ∞ as s ↑ n.

## 7. Remarks of the notes that are not part of the proof

*[notes_D.md, line 369]*

**Changes since the version of 12:47 PT (made at 13:33 PT).** No statement was withdrawn. Rewritten: Step 5, now with a proof of the localized form of the theorem of Jaye–Nazarov–Tolsa and the list of hypotheses of Edelen–Naber–Valtorta [R3]; the covering argument in the old Step 5 is no longer needed. Written out for the first time: the lemmas of CI for s = n [R1], the proof of (14) [R2], the range n ≤ s < n+η [R4], the triples with a small distance in Step 3 [R7], and in Theorem T the sum of squares for ρ = Wμ [R6]. A numerical statement is replaced by a proof in [R5]. Steps 1–3 and the rest are as before, up to references; in Step 4 the test vectors are now named.

*[notes_D.md, line 484]*

**Points that need the most care in a check (new list):** Theorem T, Steps 1–3 and [R6]; in [R1] the rows on Lemma 4.1 and Proposition 7.2; Step 2 (the pairs near the edge of the cut-off); Step 4 (the energy integrals converge, so the convergence is strong); in Lemma L the parts (i) and (iv).

*[notes_D.md, line 486]*

**[SKETCH]** *(marked by the compiler: the notes call this remark a sketch; it is not used in Theorems T and M)*

*For non-integer s the same reasoning gives less (sketch).* A nonzero reflectionless measure must have positive ⌈s⌉-density on a set of positive measure. If not, near-flat scales are excluded at σ = ⌈s⌉ as in Step 5, the induction passes σ = ⌈s⌉ and reaches κ = 2, and Theorem T applies.

What the notes and the report say on the state of the result:

*[notes_D.md, line 492]*

**Verdict.** HIT (b) for s = 1 (all d; checked). Settled also for the integers s = n, 2 ≤ n ≤ d−2, with n ≤ 3 or n ≥ d−3 or d ≤ 11 (and the pairs in [R5]), and for n ≤ s < n+η, by Theorem M (checked by a hostile reader and read completely by the coordinator, 29 December, 14:15 PT; it rests on the manuscripts CI, RSF and paper/riesz-max-principle). Not settled: all other non-integer s, and integers 4 ≤ s ≤ d−4 for d ≥ 12 outside [R5]. NEAR MISS (T1) for the other s.

*[report.md, line 454]*

*Structure of the proof* (complete text: `notes_D.md`, block N047; it uses the identity of `paper/reflectionless-cubic-identity`, "CI"). (1) *Theorem T.* In the positive form Q_x(ρ) of CI one integrates the centre x over the full measure μ and only the other two points against Wμ, W a cut-off. Because μ is reflectionless, this gives an identity without cut-off errors: ∫Q_x(Wμ)dμ(x) = (a/(s+κ−1))∫P·𝓛W dμ, a = 1−κ/2. As κ → 2 the factor a tends to 0, while a pole of a Gamma factor keeps the form coercive on densities; so all densities vanish. (2) *Theorem M.* If the principle fails, there is a nonzero limit μ of measures with bounded densities whose fields on their supports tend to 0. The induction of CI gives the hypothesis of Theorem T, except for one new point: scales at which μ is close to c·H^n on an n-plane. There the identity for κ = 0, applied to the approximating measures, shows that the flat limit carries the whole energy (its value is exactly b²c³∫W²dH^n); so no energy is left at small scales. By the theorem of Jaye–Nazarov–Tolsa (Adv. Math. 339 (2018), Theorem 3.2, in a form localized to small scales) and the measure bound of Edelen–Naber–Valtorta (arXiv:1612.08052, Theorem 2.11 (U)) a measure with bounded density, whose n-dimensional density vanishes at small scales, cannot do this. So μ = 0.

*[report.md, line 456]*

*With this* the principle is known for 0 < s < 4/3+η_d, for the integers above, and for d−1 ≤ s < d. **Still open:** non-integers 4/3+η_d ≤ s < d−1 (away from the integers), and integers 4 ≤ s ≤ d−4 with d ≥ 12, except the few just named. In ℝ³ only 4/3+η ≤ s < 2 is left.

*[report.md, line 458]*

**Status.** One helper wrote the proof. I read it completely: Theorem T re-derived in all steps; Theorem M: the reduction, Proposition B, Steps 1–5, the localization of the theorem of Jaye–Nazarov–Tolsa (checked in their text) and the hypotheses of Edelen–Naber–Valtorta; Sections 3–7 of CI with s = n in mind (s ∉ ℤ is used only in Lemma 6.2 there). A third reader then re-derived every step and tested the formulas numerically: **both theorems stand as stated.** Five places were too short to be called proofs: the sum of squares for ρ = Wμ in Theorem T; formula (14) for harmonics of ℝ^d; the localized form of the theorem of Jaye–Nazarov–Tolsa, which is not a statement of their paper; the truncation in the theorem of Edelen–Naber–Valtorta; the range n ≤ s < n+η. All five are now written out in the notes ([R1]–[R7]), and the third reader gave proofs of his own for them. *What the proof rests on:* CI and `paper/riesz-square-function`, two manuscripts of this project that are not refereed, and three published theorems, whose proofs were not re-read except where the text of the proof is used. *Not done:* the audit and the blind reconstruction of the project. **Confidence:** high.
