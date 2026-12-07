# Constructor A — N163 / P138-Q1 (mechanism: (DN)–(Ω) splitting + two-level interpolation)

Author: Curated by Paata Ivanisvili. First pass, 2026-12-07. Statement, notation and sources: `NOTE.md`. Code: none (`code_A/` unused).
Tags as in `targets/ROLES.md`: **[proved]** = complete proof written here (not yet audited), **[conditional on X]**, **[numerical]**, **[failed]**.

Status of the main claim: **[proved — written proof below; pending hostile audit and blind reconstruction]**.

## 0. Result

**Main Theorem.** Let $(\Lambda,M)$ be a supercritical pair with parameters $p,q$ ($1/p+1/q=1$). There exist
$a_\lambda,b_\mu\in\mathcal S$ ($\lambda\in\Lambda$, $\mu\in M$), independent of $s$, such that for every $f\in\mathcal S$
$$f=\sum_{\lambda\in\Lambda}f(\lambda)a_\lambda+\sum_{\mu\in M}\hat f(\mu)b_\mu ,$$
the series converging absolutely in the Fréchet space $\mathcal S$. Moreover: (i) for every $s\ge s_0$ there are $s'\ge s$ and
$C$ with $\|a_\lambda\|_{H_s}\le C(1+|\lambda|)^{N}$, $\|b_\mu\|_{H_s}\le C(1+|\mu|)^{N}$, $N=N(s)$; (ii) for every rapidly decreasing
$x\in E$ the series $\sum_\lambda x_\lambda a_\lambda+\sum_\mu x_\mu b_\mu$ converges absolutely in $\mathcal S$ and depends
continuously on $x$; (iii) for $f\in H_{s'}$ the formula holds with unconditional convergence in $H_s$.

Equivalently (for separated pairs): the range $X=T(\mathcal S)$ of the sampling map is complemented in $E$; this is the conjecture
"KNS-frame" of Cassese–Ramos [CR]. The proof is non-constructive (it uses the Vogt–Wagner splitting theorem).

Plan: §2 reduces the theorem to the property (DN) of the quotient $E/X$ and then to a two-level K-closedness estimate; §3 proves
a weighted lower frame bound uniform over all convex weights of bounded growth (this is the KNS §6.1 argument, with the
observation that its constants depend on the weight only through its growth exponent); §4 computes the K-functional of the function
scale $(H_{k_0},H_m)$ by a phase-space box cutoff; §5 combines them; §6 assembles the proof.

## 1. Conventions, standing reductions, facts used

Notation as in `NOTE.md` §2. $\langle x\rangle=(1+x^2)^{1/2}$. $s_0=1/\min(p,q)$. For $s\ge s_0$: $H_s=\mathcal H_{s,p,q}$ with
$\|f\|_{H_s}^2=\int(1+|x|^{2ps})|f|^2+\int(1+|\xi|^{2qs})|\hat f|^2$ (typo of KNS line 412 corrected; see NOTE). $\Gamma=\Lambda\sqcup M$,
$w_s(\lambda)=(1+|\lambda|)^{(2s-1)p+1}$, $w_s(\mu)=(1+|\mu|)^{(2s-1)q+1}$, $\ell_s=\ell^2(\Gamma,w_s)$, $E=\bigcap_{s\ge s_0}\ell_s$
with the norms $\|\cdot\|_{\ell_s}$, $Tf=((f(\lambda))_\lambda,(\hat f(\mu))_\mu)$, $(Tf)_\gamma$ its entries. For a Banach couple
$(A_0,A_1)$ with $A_1\hookrightarrow A_0$: $K(\tau,a;A_0,A_1)=\inf\{\|a_0\|_{A_0}+\tau\|a_1\|_{A_1}:a=a_0+a_1\}$, $\tau>0$.

**R1 (separated pairs).** KNS Claim 1 (`main.tex` lines 440–468): every supercritical pair contains a supercritical sub-pair
$(\Lambda',M')$ with $\Lambda'$ $p$-separated and $M'$ $q$-separated. A formula for $(\Lambda',M')$ is a formula for $(\Lambda,M)$
with $a_\lambda=0$ ($\lambda\notin\Lambda'$), $b_\mu=0$ ($\mu\notin M'$). **From now on $(\Lambda,M)$ is separated.**

**R2 (symmetry $p\leftrightarrow q$).** If $(\Lambda,M)$ is a separated supercritical pair with parameters $(p,q)$, then $(M,-\Lambda)$
is one with parameters $(q,p)$. The map $f\mapsto\hat f$ is an isometry $\mathcal H_{s,p,q}\to\mathcal H_{s,q,p}$ (since
$\hat{\hat f}(\xi)=f(-\xi)$), and the sampling map $T'$ of $(M,-\Lambda)$ satisfies $T'\hat f=J\,Tf$, where $J$ is the reindexing
$\lambda\mapsto-\lambda$, $\mu\mapsto\mu$, which is an isometry $\ell_s(\Lambda\sqcup M;p,q)\to\ell_s(M\sqcup(-\Lambda);q,p)$ (the weights
correspond). Hence every statement below (K-closedness, complementedness) transfers between the two pairs. **In §3 and §5 we assume
$p\ge2\ge q$**, so $s_0=1/q$; put $a=p-1\ge1$, $b=q-1\le1$, $ab=1$.

**Facts used from [KNS]** (A. Kulikov, F. Nazarov, M. Sodin, arXiv:2306.14013, source `data/src/P138/main.tex`):
- (F1) Theorem 2 (lines 474–486): for a separated supercritical pair and $s\ge s_0$ there are $0<c_s\le C_s$ with
  $c_s\|f\|_{H_s}^2\le\|Tf\|_{\ell_s}^2\le C_s\|f\|_{H_s}^2$ for all $f\in\mathcal H$ (both sides may be $+\infty$). Moreover, if
  $f\in\mathcal H$ and $Tf\in\ell_s$ then $f\in H_s$ (lines 487–489; proof lines 1754–1758).
- (F2) Point evaluations (lines 528–532): $|f(x)|,|\hat f(x)|\le\sqrt{2\pi}\|f\|_{H_s}$ for $s\ge s_0$, $x\in\mathbb R$.
- (F3) Lemma 3.1 = `wirt1` (lines 659–668): for $\varepsilon>0$, $\alpha<\beta$, $g\in H^1(\mathbb R)$:
  $\int_\alpha^\beta|g|^2\le(1+\varepsilon)(\frac{\beta-\alpha}{\pi})^2\int_\alpha^\beta|g'|^2+(1+\varepsilon^{-1})(\beta-\alpha)(|g(\alpha)|^2+|g(\beta)|^2)$.

**Standard facts.**
- (S1) $C_c^\infty(\mathbb R)$ is dense in $H_s$. Proof: for $f\in H_s$ put $g_n=\chi(x/n)f$ ($\chi\in C_c^\infty$, $\chi=1$ near $0$). Then
  $\int\langle x\rangle^{2ps}|g_n-f|^2\to0$ by dominated convergence, and $\hat g_n=\hat f*\phi_n$ with $\phi_n=n\hat\chi(n\cdot)$,
  $\int\phi_n=1$; by Peetre's inequality $\langle\xi\rangle^{r}\le2^{r/2}\langle\xi-\eta\rangle^{r}\langle\eta\rangle^{r}$ the operators
  $h\mapsto h*\phi_n$ are uniformly bounded on $L^2(\langle\xi\rangle^{2qs})$ (bound $2^{qs/2}\|\langle\cdot\rangle^{qs}\hat\chi\|_1$) and
  converge strongly on $C_c$, hence everywhere. Finally mollify the compactly supported $g_n$.
- (S2) $\bigcap_{s}H_s=\mathcal S$ and the norms $\{\|\cdot\|_{H_s}\}$ define the Schwartz topology. Proof: $\mathcal S\hookrightarrow H_s$
  continuously is clear. Conversely, for $f\in C_c^\infty$, integrating by parts $b$ times,
  $\|x^aD^bf\|_2^2=\pm\sum_{j}c_{j}\langle x^{2a-j}D^{2b-j}f,f\rangle$ and $|\langle x^cD^df,f\rangle|\le\|D^df\|_2\|x^cf\|_2$, so
  $\|x^aD^bf\|_2\le C_{a,b}\|f\|_{H_s}$ for $s\ge2\max(a,b)/\min(p,q)$; this extends to $f\in H_s$ by (S1) and lower semicontinuity
  (distributional convergence). With $\sup|g|\le\|g\|_2+\|g'\|_2$ this shows that the Schwartz seminorms are dominated by the $H_s$ norms
  and that $\bigcap_sH_s\subset\mathcal S$.
- (S3) For a $p$-separated $\Lambda$: $\#\{\lambda:r\le|\lambda|\le2r\}\le C(1+r)^p$ (gaps $\ge c(1+2r)^{1-p}$ there), hence
  $\sum_\lambda(1+|\lambda|)^{-2p}<\infty$; likewise $\sum_\mu(1+|\mu|)^{-2q}<\infty$. Thus $\sum_\gamma w_s(\gamma)/w_{s+1}(\gamma)<\infty$
  and $E$ is a nuclear Köthe echelon space (Grothendieck–Pietsch criterion, Meise–Vogt Ch. 28).
- (S4) $\mathcal S\cong\mathfrak s$ (Hermite expansion), and $\mathfrak s$ has (DN) and (Ω) (Vogt's survey "Operators between Fréchet
  spaces", Example (1)–(2) of §6; Meise–Vogt Ch. 29). Directly for (Ω) of $\mathfrak s$ with $\|x\|_k^2=\sum n^{2k}|x_n|^2$: the dual
  norms $\|y\|_k^{*2}=\sum n^{-2k}|y_n|^2$ satisfy $\|y\|^*_{k_1}\le\|y\|_{k_0}^{*\,1-\vartheta}\|y\|_{k_2}^{*\,\vartheta}$ for
  $k_1=(1-\vartheta)k_0+\vartheta k_2$ by Hölder. (DN) and (Ω) are linear topological invariants (Meise–Vogt Ch. 29).

## 2. Functional-analytic reduction

**Lemma 2.1 (structure of $T$).** [proved] (a) $T:\mathcal S\to E$ is a topological isomorphism onto a closed subspace $X$.
(b) For $s\ge s_0$, $X_s:=T(H_s)$ is closed in $\ell_s$ and equals the $\ell_s$-closure of $X$. (c) $X_s\cap\ell_{s'}=X_{s'}$ for
$s_0\le s\le s'$, and $X_s\cap E=X$.

*Proof.* (a) By (F1) and (S2), $\|Tf\|_{\ell_s}\le C_s^{1/2}\|f\|_{H_s}$ and $\|f\|_{H_s}\le c_s^{-1/2}\|Tf\|_{\ell_s}$ for all $s$, so $T$
is continuous, injective, with continuous inverse on $X$; $X$ is complete (image of the complete $\mathcal S$ under a topological
embedding), hence closed. (b) $T$ is bounded and bounded below on $H_s$ (F1), so $T(H_s)$ is closed; $\mathcal S$ is dense in $H_s$
(S1), so $T(H_s)=\overline{T(\mathcal S)}^{\ell_s}$. (c) If $y=Tf$ with $f\in H_s\subset\mathcal H$ and $y\in\ell_{s'}$, then $f\in H_{s'}$ by
(F1). If $y\in X_s\cap E$, then $f\in\bigcap_{s'}H_{s'}=\mathcal S$ (S2). $\square$

**Proposition 2.2 (complemented ⟹ formula).** [proved] If $X$ is complemented in $E$, the conclusions of the Main Theorem hold
for $(\Lambda,M)$.

*Proof.* Let $P:E\to E$ be a continuous projection onto $X$ and $R:=T^{-1}P:E\to\mathcal S$; then $RT=\mathrm{id}_{\mathcal S}$. Put
$a_\lambda=R e_\lambda$, $b_\mu=Re_\mu$ ($e_\gamma$ unit vectors). Continuity of $R$: for each $s$ there are $s'$, $C$ with
$\|Rx\|_{H_s}\le C\|x\|_{\ell_{s'}}$; hence $\|a_\gamma\|_{H_s}\le Cw_{s'}(\gamma)^{1/2}$, which is (i). For $x\in E$,
$\sum_\gamma|x_\gamma|\|a_\gamma\|_{H_s}\le C\|x\|_{\ell_{s'+1}}(\sum_\gamma w_{s'}/w_{s'+1})^{1/2}<\infty$ by Cauchy–Schwarz and (S3); the
finite partial sums of $\sum x_\gamma e_\gamma$ converge to $x$ in $E$, so $Rx=\sum_\gamma x_\gamma a_\gamma$ with absolute convergence in
$\mathcal S$, which is (ii). For $f\in\mathcal S$ take $x=Tf$. For (iii): $R$ extends to $\bar R:\ell_{s'}\to H_s$; if $f\in H_{s'}$ and
$f_n\in\mathcal S$, $f_n\to f$ in $H_{s'}$ (S1), then $f_n=RTf_n\to\bar RTf$ in $H_s$, so $\bar RTf=f$, and the finite partial sums of
$Tf$ converge in $\ell_{s'}$. $\square$

**Lemma 2.3 (the quotient).** [proved] Let $Q:E\to E/X$ be the quotient map and $q_s(Qx):=\operatorname{dist}_{\ell_s}(x,X)=
\operatorname{dist}_{\ell_s}(x,X_s)$, $s\ge s_0$. Then $(q_s)_{s\ge s_0}$ is an increasing fundamental system of Hilbertian seminorms of the
Fréchet space $E/X$, each $q_s$ is a **norm**, $E/X$ is nuclear, and $X$ has property (Ω).

*Proof.* Quotient seminorms of Hilbertian seminorms are Hilbertian; they define the quotient topology. If $q_s(Qx)=0$ then
$x\in X_s$ (closed), and $x\in E$, so $x\in X$ by Lemma 2.1(c). Nuclearity passes to quotients (S3). $X\cong\mathcal S\cong\mathfrak s$ (S4). $\square$

(The fact that the $q_s$ are norms is the functional-analytic content of KNS Corollary 1; it fails in the [CR] counterexample, see §7.)

**Definitions** (Vogt; Meise–Vogt Ch. 29; Vogt's survey §6). A Fréchet space with increasing fundamental system of seminorms
$(\|\cdot\|_k)$ has **(DN)** if $\exists k_0\ \forall k\ \exists m,C:\ \|\cdot\|_k^2\le C\|\cdot\|_{k_0}\|\cdot\|_m$. It has **(Ω)** if
$\forall p\ \exists q\ \forall k\ \exists\vartheta\in(0,1),C:\ \|\cdot\|_q^*\le C\|\cdot\|_p^{*\,1-\vartheta}\|\cdot\|_k^{*\,\vartheta}$ on the dual
($\|y\|_k^*=\sup\{|y(x)|:\|x\|_k\le1\}$).

**Theorem 2.4 (splitting theorem).** [cited] Let $0\to F\xrightarrow{j}G\xrightarrow{\pi}H\to0$ be a topologically exact sequence of
Fréchet spaces with $H\in$(DN) and $F\in$(Ω). If one of the three spaces is nuclear [Vogt 1977, Vogt–Wagner 1980; stated as Theorem 6.1
in D. Vogt, *Operators between Fréchet spaces*, survey (Wuppertal manuscript N_03b): "If $0\to F\to G\to E\to0$ is an exact sequence of
Fréchet spaces, one of which is nuclear, if $E$ has property (DN) and $F$ has property (Ω), then the sequence splits" (verbatim; the
survey's (DN) and (Ω) are exactly the definitions above)], or if all three are hilbertizable [same survey, Theorem 6.2 (verbatim): "If
$0\to F\to G\to E\to0$ is an exact sequence of hilbertizable Fréchet spaces, if $E$ has property (DN) and $F$ has property (Ω) then
the sequence splits", attributed there to Vogt's preprint on interpolation of nuclear operators; textbook proof of the Fréchet–Hilbert
version: R. Meise, D. Vogt, *Einführung in die Funktionalanalysis*, Vieweg 1992, §30 "Ein Splittingsatz", 30.1 (paraphrase, wording
not checked); English edition *Introduction to Functional Analysis*, Oxford Grad. Texts Math. 2, Clarendon Press 1997, Ch. 30
"A splitting theorem"], then the sequence splits: $\pi$ has a continuous linear right inverse and $j$ a continuous linear left inverse. Original sources:
D. Vogt, *Charakterisierung der Unterräume von s*, Math. Z. 155 (1977) 109–117; D. Vogt, M. J. Wagner, *Charakterisierung der
Quotientenräume von s und eine Vermutung von Martineau*, Studia Math. 67 (1980), no. 3, 225–240, doi:10.4064/sm-67-3-225-240.
In our application all three spaces are both nuclear and Fréchet–Hilbert, so either formulation applies.

Hypotheses in our application ($F=X$, $G=E$, $H=E/X$): exactness by Lemma 2.1(a); $X$ has (Ω) and is nuclear (Lemma 2.3, (S4));
all three are Fréchet–Hilbert. So: **if $E/X$ has (DN), then $X$ is complemented in $E$.**

**Definition (two-level K-closedness).** For $s_0\le k_0<m$, say that $T$ is *$(k_0,m)$-K-closed* if there is $C$ such that
$$K(\tau,u;H_{k_0},H_m)\le C\,K(\tau,Tu;\ell_{k_0},\ell_m)\qquad(u\in H_{k_0},\ \tau>0).$$
(The reverse inequality, with $C=\max(C_{k_0},C_m)^{1/2}$, is trivial by (F1).)

**Proposition 2.5 (K-closedness ⟹ (DN)).** [proved] Fix $k_0\ge s_0$. If $T$ is $(k_0,m)$-K-closed for every $m>k_0$, then $E/X$ has
(DN) (with dominating norm $q_{k_0}$).

*Proof.* Let $k>k_0$, $m:=2k-k_0$, and $C$ the K-closedness constant. Let $x\in E$, $\alpha=q_{k_0}(Qx)$, $\beta=q_m(Qx)$. If
$\alpha\beta=0$ then $Qx=0$ (Lemma 2.3) and there is nothing to prove. Otherwise pick nearest points: $f_0\in H_{k_0}$ with
$\|x-Tf_0\|_{\ell_{k_0}}=\alpha$ and $f_1\in H_m$ with $\|x-Tf_1\|_{\ell_m}=\beta$ (Lemma 2.1(b)). Put $u=f_0-f_1\in H_{k_0}$; then
$Tu=(x-Tf_1)-(x-Tf_0)$, so with $\tau:=\alpha/\beta$, $K(\tau,Tu;\ell_{k_0},\ell_m)\le\alpha+\tau\beta=2\alpha$. By K-closedness there are
$g_0\in H_{k_0}$, $g_1\in H_m$ with $u=g_0+g_1$ and $\|g_0\|_{H_{k_0}}+\tau\|g_1\|_{H_m}\le4C\alpha$. Let $h:=f_0-g_0=f_1+g_1\in H_m$. Then
$$\|x-Th\|_{\ell_{k_0}}\le\alpha+C_{k_0}^{1/2}\|g_0\|_{H_{k_0}}\le(1+4CC_{k_0}^{1/2})\alpha,\qquad
\|x-Th\|_{\ell_m}\le\beta+C_m^{1/2}\|g_1\|_{H_m}\le(1+4CC_m^{1/2})\beta .$$
Since $w_k=w_{k_0}^{1/2}w_m^{1/2}$ pointwise, Cauchy–Schwarz gives $\|y\|_{\ell_k}^2\le\|y\|_{\ell_{k_0}}\|y\|_{\ell_m}$. As $Th\in X_m\subset X_k$,
$$q_k(Qx)^2\le\|x-Th\|_{\ell_k}^2\le(1+4CC_{k_0}^{1/2})(1+4CC_m^{1/2})\,q_{k_0}(Qx)\,q_m(Qx).\qquad\square$$

**Corollary 2.6.** [proved, given Thm 2.4] If $T$ is $(s_0,m)$-K-closed for every $m>s_0$, then $X$ is complemented in $E$ and the Main
Theorem holds for $(\Lambda,M)$.

*Remark (necessity).* Conversely, if $X$ is complemented then $E/X$ is isomorphic to a closed subspace of $E$, which has (DN)
(as $E\cong\mathfrak s$ by (S3), or directly by Hölder in the weights); so (DN) of $E/X$ is *equivalent* to the Main Theorem's
conclusion (ii). Nothing is lost in the reduction.

## 3. Lemma A: lower frame bound uniform over convex weights

**Class.** For $\theta\ge1$ let $\mathfrak C_\theta$ be the set of $\Phi:[0,\infty)\to[0,\infty)$ that are $C^1$, convex, non-decreasing,
$\Phi(0)=0$, $\Phi\not\equiv0$, with $t\mapsto\Phi(t)t^{-\theta}$ non-increasing on $(0,\infty)$. (KNS use the truncated powers
$\Phi_T(t)=t^\theta$ for $0\le t\le T$, $\Phi_T(t)=T^\theta+\theta T^{\theta-1}(t-T)$ for $t>T$ (`main.tex` lines 1050–1051), which lie in
$\mathfrak C_\theta$: on $[T,\infty)$ the derivative of $\Phi_T(t)t^{-\theta}$ is $\theta(1-\theta)T^{\theta-1}(t-T)t^{-\theta-1}\le0$.)

**Elementary properties** [proved] for $\Phi\in\mathfrak C_\theta$, $c\ge1$, $t>0$:
(P1) $\Phi(ct)\le c^\theta\Phi(t)$ (monotone ratio). (P2) $\Phi(ct)\ge c\Phi(t)$ (convexity, $\Phi(0)=0$). (P3) $t\Phi'(t)\le\theta\Phi(t)$
(derivative of the ratio is $\le0$). (P4) $\Phi(t)\le\Phi(1)\max(1,t^\theta)$. (P5) $\Phi>0$ on $(0,\infty)$ (if $\Phi(t_1)=0$, then
$\Phi=0$ on $[0,t_1]$ by monotonicity and on $[t_1,\infty)$ by the ratio). (P6) If $a\ge1$ then $\Psi(t):=\Phi(t^a)\in\mathfrak C_{a\theta}$
(convex non-decreasing composed with convex $t^a$; $\Psi'(t)=at^{a-1}\Phi'(t^a)$ is continuous; $\Psi(t)t^{-a\theta}=\Phi(t^a)(t^a)^{-\theta}$).

**Lemma 3.1 (local Poincaré–Wirtinger; KNS Lemma 3.3(i), localized).** [proved] Let $t>0$, $\varepsilon\in(0,1)$, $\Gamma\subset\mathbb R$
discrete, $g\in\mathcal H$ with $\operatorname{supp}g\subset[\upsilon-1,\upsilon+1]$, and assume every component of $\mathbb R\setminus\Gamma$
meeting $(\upsilon-1,\upsilon+1)$ is a bounded interval of length $\le(1-\varepsilon)/(2t)$. Then for every convex non-decreasing $C^1$
function $\Phi$ on $[0,\infty)$,
$$\Phi(t^2)\int|g|^2\le\int\Phi(\xi^2)|\hat g(\xi)|^2d\xi+C_\varepsilon\,t\,\Phi'(t^2)\sum_{\gamma\in\Gamma}|g(\gamma)|^2,\qquad C_\varepsilon=(1+\varepsilon^{-1})(1-\varepsilon).$$
*Proof.* Apply (F3) on each gap $[\gamma,\gamma']$ meeting $(\upsilon-1,\upsilon+1)$ (length $L\le(1-\varepsilon)/(2t)$) and sum; $g=0$ on the
other gaps, and each $\gamma$ is an endpoint of at most two gaps:
$\int|g|^2\le(1+\varepsilon)\frac{(1-\varepsilon)^2}{4\pi^2t^2}\int|g'|^2+(1+\varepsilon^{-1})\frac{1-\varepsilon}{t}\sum_\gamma|g(\gamma)|^2$. With
$\int|g'|^2=4\pi^2\int\xi^2|\hat g|^2$ and $(1+\varepsilon)(1-\varepsilon)^2\le1$: $\int(\xi^2-t^2)|\hat g|^2\ge-C_\varepsilon t\sum|g(\gamma)|^2$.
By convexity $\Phi(\xi^2)-\Phi(t^2)\ge\Phi'(t^2)(\xi^2-t^2)$ for all $\xi$; multiply the previous inequality by $\Phi'(t^2)\ge0$ and
integrate (if $\int\Phi(\xi^2)|\hat g|^2=\infty$ there is nothing to prove). $\square$

**Lemma A.** [proved] Let $p\ge2\ge q$, $(\Lambda,M)$ supercritical (separation not needed), $\theta\ge1$. There exist $K\ge2$, finite
sets $F_\Lambda,F_M\subset[-2K-1,2K+1]$ and $C_A<\infty$ such that, with $U(x)=\max(K,|x|)^a$, $V(\xi)=\max(K,|\xi|)^b$,
$\langle\xi\rangle_K=\max(K,|\xi|)$, $\Lambda'=\Lambda\cup F_\Lambda$, $M'=M\cup F_M$, **for every $\Phi\in\mathfrak C_\theta$** and every
$f\in\mathcal H$ with $A_\Phi(f):=\int|f|^2\Phi(U(x)^2)dx<\infty$ and $B_\Phi(f):=\int|\hat f|^2\Phi(\langle\xi\rangle_K^2)d\xi<\infty$:
$$A_\Phi(f)+B_\Phi(f)\le C_A\Big[\sum_{\lambda\in\Lambda'}|f(\lambda)|^2\frac{\Phi(U(\lambda)^2)}{U(\lambda)}+\sum_{\mu\in M'}|\hat f(\mu)|^2\frac{\Phi(\langle\mu\rangle_K^2)}{V(\mu)}\Big].$$
$K,F_\Lambda,F_M,C_A$ depend on $(\Lambda,M,p,\theta)$ and a fixed bump, **not on $\Phi$**.

*Proof.* (This is KNS §6.1, lines 1519–1689, with $\Phi_T$ replaced by an arbitrary $\Phi\in\mathfrak C_\theta$; we track that every
constant depends on $\Phi$ only through $\theta$.)

*Step 0 (parameters).* Let $\varkappa:=\max(\limsup_{|j|\to\infty}|\lambda_j|^a(\lambda_{j+1}-\lambda_j),\ \limsup_{|j|\to\infty}|\mu_j|^b(\mu_{j+1}-\mu_j))<\tfrac12$;
fix $\varkappa_1\in(\varkappa,\tfrac12)$, then $\sigma>1$ and $\varepsilon\in(0,1)$ with $2\sigma\varkappa_1<1-\varepsilon$. Fix a real
$F\in C_c^\infty(-1,1)$ with $\int F^2=1$, $F_\upsilon=F(\cdot-\upsilon)$. Fix $\delta>0$ with $1+2\delta\le\sigma^{1/2}$ and $c\in(0,1]$ with
$(1+c)^{2a\theta}\le1+\delta$; put $D_\delta:=\int|\hat F(\eta)|^2\max(1,(1+c^{-1})^{2a\theta}|\eta|^{2a\theta})d\eta$ (finite, and also
an upper bound for the same integral with exponent $\theta\le a\theta$). Choose $K\ge2$ so large that: (K1) $K^2\ge D_\delta/\delta$;
(K2) $\epsilon_1:=a\theta\,(1-(1-K^{-1})^{2a})\le1-\sigma^{-1/2}$ (this also bounds $\theta(1-(1-K^{-1})^{2a})$ and
$a\theta(1-(1-K^{-1})^{2b})$ since $a\ge1\ge b$); (K3) for $|\upsilon|\ge K$ every gap of $\Lambda$ meeting $[\upsilon-1,\upsilon+1]$ has
length $\le(1-\varepsilon)(2\sigma U(\upsilon))^{-1}$, and the same for $M$ with $V$ (possible: gaps tend to $0$, so such a gap
$(\lambda_j,\lambda_{j+1})$ has $|\lambda_j|\ge|\upsilon|-2$ and length $\le\varkappa_1(|\upsilon|-2)^{-a}\le\varkappa_1(1-2/K)^{-a}|\upsilon|^{-a}$
for large $K$; and $2\sigma\varkappa_1(1-2/K)^{-a}\le1-\varepsilon$ for large $K$). Then choose finite $F_\Lambda,F_M\subset[-2K-1,2K+1]$
such that every gap of $\Lambda'$ (resp. $M'$) meeting $[-2K,2K]$ has length $\le(1-\varepsilon)(2\sigma(2K)^a)^{-1}$ (resp.
$(1-\varepsilon)(2\sigma(2K)^b)^{-1}$). Consequently, for **every** $\upsilon\in\mathbb R$, the gaps of $\Lambda'$ meeting
$(\upsilon-1,\upsilon+1)$ have length $\le(1-\varepsilon)(2\sigma U(\upsilon))^{-1}$ (for $|\upsilon|\le2K-1$ because $U(\upsilon)\le(2K)^a$;
for $|\upsilon|\ge K$ by (K3), adding points only shortens gaps), and similarly for $M'$, $V$.

*Step 1 (space side).* For $\upsilon\in\mathbb R$ apply Lemma 3.1 to $g_\upsilon=fF_\upsilon\in\mathcal H$, $t=\sigma U(\upsilon)$, $\Gamma=\Lambda'$:
$$\Phi(\sigma^2U(\upsilon)^2)\!\int\!|f|^2F_\upsilon^2\le\!\int\!\Phi(\xi^2)|\hat g_\upsilon(\xi)|^2d\xi+C_\varepsilon\sigma U(\upsilon)\Phi'(\sigma^2U(\upsilon)^2)\!\sum_{\lambda\in\Lambda'}\!|f(\lambda)|^2F_\upsilon(\lambda)^2.\tag{1}$$
Integrate (1) over $\upsilon\in\mathbb R$.

(1a) *Left side.* Claim: for $|x-\upsilon|<1$, $\Phi(\sigma^2U(\upsilon)^2)\ge(1-\epsilon_1)\Phi(\sigma^2U(x)^2)$. If $U(\upsilon)\ge U(x)$ this is
monotonicity. Otherwise $|x|>K$ and $\max(K,|\upsilon|)\ge|x|-1\ge(1-K^{-1})|x|$, so with $t_1=\sigma^2U(x)^2$, $t_2=\sigma^2U(\upsilon)^2\ge(1-K^{-1})^{2a}t_1$:
$\Phi(t_1)-\Phi(t_2)\le\Phi'(t_1)(t_1-t_2)\le\theta\Phi(t_1)(1-t_2/t_1)\le\epsilon_1\Phi(t_1)$ by convexity and (P3). Since $\int F_\upsilon(x)^2d\upsilon=1$,
the integrated left side is $\ge(1-\epsilon_1)\int|f|^2\Phi(\sigma^2U^2)\ge(1-\epsilon_1)\sigma^2A_\Phi(f)$ by (P2).

(1b) *Sample term.* By (P3) and (P1), $\sigma U\Phi'(\sigma^2U^2)\le\theta\Phi(\sigma^2U^2)/(\sigma U)\le\theta\sigma^{2\theta-1}\Phi(U^2)/U$. For
$|\upsilon-\lambda|<1$: $(1-K^{-1})\max(K,|\lambda|)\le\max(K,|\upsilon|)\le(1+K^{-1})\max(K,|\lambda|)$, hence
$\Phi(U(\upsilon)^2)/U(\upsilon)\le C_1\Phi(U(\lambda)^2)/U(\lambda)$ with $C_1=(1+K^{-1})^{2a\theta}(1-K^{-1})^{-a}\le4^{a\theta}2^a$ (by (P1)). Since
$\int F_\upsilon(\lambda)^2d\upsilon=1$, the integrated sample term is $\le C_2\Sigma_\Lambda$ with $C_2=C_\varepsilon\theta\sigma^{2\theta-1}4^{a\theta}2^a$ and
$\Sigma_\Lambda:=\sum_{\lambda\in\Lambda'}|f(\lambda)|^2\Phi(U(\lambda)^2)/U(\lambda)$.

(1c) *Fourier term.* $\hat g_\upsilon(\xi)=\int\hat f(\xi-\eta)\hat F(\eta)e^{-2\pi i\upsilon\eta}d\eta$; for a.e. $\xi$ the integrand is in $L^1\cap L^2$ in
$\eta$, so by Plancherel in $\upsilon$ and Tonelli,
$\iint\Phi(\xi^2)|\hat g_\upsilon(\xi)|^2d\xi\,d\upsilon=\iint|\hat f(\xi)|^2|\hat F(\eta)|^2\Phi((\xi+\eta)^2)d\eta\,d\xi$. For fixed $\xi$: if $|\eta|\le c|\xi|$,
$\Phi((\xi+\eta)^2)\le(1+c)^{2\theta}\Phi(\xi^2)\le(1+\delta)\Phi(\xi^2)$ (P1); if $|\eta|>c|\xi|$, $\Phi((\xi+\eta)^2)\le\Phi((1+c^{-1})^2\eta^2)\le
\Phi(1)\max(1,(1+c^{-1})^{2\theta}|\eta|^{2\theta})$ (P4). Hence $\int|\hat F|^2\Phi((\xi+\eta)^2)d\eta\le(1+\delta)\Phi(\xi^2)+D_\delta\Phi(1)$.
By (P2) and (K1), $D_\delta\Phi(1)\le\delta K^2\Phi(1)\le\delta\Phi(K^2)\le\delta\Phi(\langle\xi\rangle_K^2)$; also $\Phi(\xi^2)\le\Phi(\langle\xi\rangle_K^2)$.
So the integrated Fourier term is $\le(1+2\delta)B_\Phi(f)$. Altogether
$$(1-\epsilon_1)\sigma^2A_\Phi(f)\le(1+2\delta)B_\Phi(f)+C_2\Sigma_\Lambda.\tag{2}$$

*Step 2 (Fourier side).* Repeat Step 1 for $\tilde f=\hat f$ (note $\hat{\tilde f}(x)=f(-x)$), with $M'$, $b$, $V$ in place of $\Lambda'$, $a$,
$U$, and with $\Psi(t)=\Phi(t^a)\in\mathfrak C_{a\theta}$ (P6) in place of $\Phi$. All constants above were chosen valid for exponent
$a\theta$ as well ((K1), (K2), $D_\delta$). Since $\Psi(V(\xi)^2)=\Phi(\max(K,|\xi|)^{2ab})=\Phi(\langle\xi\rangle_K^2)$ and
$\Psi(\max(K,|x|)^2)=\Phi(U(x)^2)$ ($U$ even), the output is
$$(1-\epsilon_1)\sigma^2B_\Phi(f)\le(1+2\delta)A_\Phi(f)+C_2'\Sigma_M,\qquad\Sigma_M:=\sum_{\mu\in M'}|\hat f(\mu)|^2\frac{\Phi(\langle\mu\rangle_K^2)}{V(\mu)},\tag{3}$$
$C_2'=C_\varepsilon a\theta\sigma^{2a\theta-1}4^{a\theta}2^{b}$.

*Step 3.* By (K2) and the choice of $\delta$, $\kappa:=(1+2\delta)/((1-\epsilon_1)\sigma^2)\le\sigma^{1/2}/\sigma^{3/2}=\sigma^{-1}<1$. Dividing (2), (3) by
$(1-\epsilon_1)\sigma^2$ and adding (all quantities finite): $(1-\kappa)(A_\Phi+B_\Phi)\le\sigma^{-3/2}\max(C_2,C_2')(\Sigma_\Lambda+\Sigma_M)$. $\square$

## 4. Lemma B: the K-functional of the function scale

**Lemma B.** [proved] Let $1<p,q<\infty$, $0<k_0<m$, $W_0=\langle x\rangle^{2pk_0}$, $W_1=\langle x\rangle^{2pm}$, $V_0=\langle\xi\rangle^{2qk_0}$,
$V_1=\langle\xi\rangle^{2qm}$, $\|u\|_{(j)}^2=\int W_j|u|^2+\int V_j|\hat u|^2$ (equivalent to $\|u\|_{H_{k_0}}$, $\|u\|_{H_m}$), and for
$\tau>0$: $\tilde W_\tau=\min(W_0,\tau^2W_1)$, $\tilde V_\tau=\min(V_0,\tau^2V_1)$, $N_\tau(u)^2=\int\tilde W_\tau|u|^2+\int\tilde V_\tau|\hat u|^2$.
There is $C_B=C_B(p,q,k_0,m)$ with $K(\tau,u;(H_{k_0},\|\cdot\|_{(0)}),(H_m,\|\cdot\|_{(1)}))\le C_BN_\tau(u)$ for all $u\in H_{k_0}$, $\tau>0$.

*Proof.* For $\tau\le1$, $\tilde W_\tau\ge\tau^2W_0$ and $\tilde V_\tau\ge\tau^2V_0$, so $N_\tau(u)\ge\tau\|u\|_{(0)}$; for $\tau\ge1$, $N_\tau(u)=\|u\|_{(0)}$.
Since $K(\tau,u)\le\|u\|_{(0)}$, the claim holds with $C_B=\tau_*^{-1}$ for $\tau\ge\tau_*$, where $\tau_*\in(0,1)$ is chosen so that for
$\tau<\tau_*$ the numbers $R,R'>0$ defined by $\langle R\rangle^{2p(m-k_0)}=\tau^{-2}$, $\langle R'\rangle^q=\langle R\rangle^p$ satisfy $R,R'\ge1$.
Let $\tau<\tau_*$. Then (crossovers): $\tau^2W_1\le W_0$ iff $|x|\le R$; $\tau^2V_1\le V_0$ iff $|\xi|\le R'$; $\tau^2W_1\le4^{p(m-k_0)}\tilde W_\tau$
on $|x|\le2R$; $\tau^2V_1\le4^{q(m-k_0)}\tilde V_\tau$ on $|\xi|\le2R'$; $\tilde W_\tau=W_0$ on $|x|\ge R$, $\tilde V_\tau=V_0$ on $|\xi|\ge R'$; and
$V_0(R')=W_0(R)$ (all from $\langle2r\rangle\le2\langle r\rangle$ and the definitions).

*Moderate weights.* If $\omega=\min(\langle x\rangle^{2r_0},c\langle x\rangle^{2r_1})$ with $0\le r_0\le r_1$, $c>0$, then
$\omega(x)\le2^{r_1}\langle x-y\rangle^{2r_1}\omega(y)$ (Peetre), so by Cauchy–Schwarz $\int\omega|\kappa*h|^2\le2^{r_1}\|\kappa\|_1\big(\int|\kappa(z)|\langle z\rangle^{2r_1}dz\big)\int\omega|h|^2$.
Let $\chi\in C_c^\infty$, $0\le\chi\le1$, $\chi=1$ on $[-1,1]$, $\operatorname{supp}\chi\subset[-2,2]$; $\check\chi=\mathcal F^{-1}\chi$. The kernels
$\kappa_{R'}=R'\check\chi(R'\cdot)$ (so that $\widehat{\kappa_{R'}*u}=\chi(\cdot/R')\hat u$) and $\rho_R=R\hat\chi(R\cdot)$ (so that
$\widehat{\chi(\cdot/R)g}=\rho_R*\hat g$) satisfy, for $R,R'\ge1$ and $r_1\le r:=\max(pm,qm)$, $\|\kappa\|_1\int|\kappa|\langle z\rangle^{2r_1}\le c_\chi:=
\|\check\chi\|_1\int|\check\chi(w)|\langle w\rangle^{2r}dw$. Hence $\int\omega|\kappa*h|^2\le2^rc_\chi\int\omega|h|^2$ uniformly in $R,R'\ge1$ and $c>0$.

*Decomposition.* $v:=\kappa_{R'}*u$, $u_1:=\chi(\cdot/R)v$, $u_0:=u-u_1$.
(a) $\tau^2\int W_1|u_1|^2\le\tau^2\int_{|x|\le2R}W_1|v|^2\le4^{p(m-k_0)}\int\tilde W_\tau|v|^2\le4^{p(m-k_0)}2^rc_\chi\int\tilde W_\tau|u|^2$.
(b) $\tau^2\int V_1|\hat u_1|^2=\tau^2\int V_1|\rho_R*\hat v|^2\le2^rc_\chi\tau^2\int_{|\xi|\le2R'}V_1|\hat u|^2\le2^rc_\chi4^{q(m-k_0)}\int\tilde V_\tau|\hat u|^2$.
(c) $u_0=(1-\chi(\cdot/R))u+\chi(\cdot/R)(u-v)$. First part: $\int W_0|(1-\chi(\cdot/R))u|^2\le\int_{|x|\ge R}\tilde W_\tau|u|^2$. Second part:
$\int W_0|\chi(\cdot/R)(u-v)|^2\le\langle2R\rangle^{2pk_0}\|u-v\|_2^2\le4^{pk_0}W_0(R)\int_{|\xi|\ge R'}|\hat u|^2\le4^{pk_0}\int_{|\xi|\ge R'}V_0|\hat u|^2\le4^{pk_0}\int\tilde V_\tau|\hat u|^2$.
(d) $u_0=(u-v)+g$, $g:=(1-\chi(\cdot/R))v$. $\int V_0|\widehat{u-v}|^2\le\int_{|\xi|\ge R'}V_0|\hat u|^2\le\int\tilde V_\tau|\hat u|^2$. For $g$:
(d1) on $|\xi|\le4R'$, $V_0\le16^{qk_0}V_0(R')=16^{qk_0}W_0(R)$ and $\|g\|_2^2\le\int_{|x|\ge R}|v|^2$, so
$\int_{|\xi|\le4R'}V_0|\hat g|^2\le16^{qk_0}\int_{|x|\ge R}W_0|v|^2=16^{qk_0}\int_{|x|\ge R}\tilde W_\tau|v|^2\le16^{qk_0}2^rc_\chi\int\tilde W_\tau|u|^2$.
(d2) on $|\xi|>4R'$: $\hat v=0$ there, so $\hat g(\xi)=-\int_{|\eta|\le2R'}\rho_R(\xi-\eta)\hat v(\eta)d\eta$ with $|\xi-\eta|\ge|\xi|/2$; using
$|\hat\chi(\zeta)|\le C_N|\zeta|^{-N}$ and $\|\hat v\|_1\le(4R')^{1/2}\|u\|_2$: $|\hat g(\xi)|\le C_NR(R|\xi|/2)^{-N}(4R')^{1/2}\|u\|_2$. With $2N>2qk_0+1$ and
$\langle\xi\rangle\le\sqrt2|\xi|$ for $|\xi|\ge1$: $\int_{|\xi|>4R'}V_0|\hat g|^2\le C'_NR^{2-2N}R'^{2qk_0+2-2N}\|u\|_2^2$. Finally
$\|u\|_2^2\le\tau^{-2}\int\tilde W_\tau|u|^2$ ($\tilde W_\tau\ge\tau^2$) and $\tau^{-2}=\langle R\rangle^{2p(m-k_0)}\le(2R^2)^{p(m-k_0)}$; taking
$2N\ge2+2p(m-k_0)+2qk_0$ all powers of $R,R'\ge1$ are non-positive, so (d2) $\le C''_N\int\tilde W_\tau|u|^2$.
Summing (a)–(d): $\|u_0\|_{(0)}^2+\tau^2\|u_1\|_{(1)}^2\le C N_\tau(u)^2$, and $K(\tau,u)\le\|u_0\|_{(0)}+\tau\|u_1\|_{(1)}$. $\square$

## 5. Two-level K-closedness

**Lemma 5.1 (convex model of the K-weight).** [proved] Let $1\le\theta_0<\theta_1$ and $\psi(s)=s^{\theta_1}$ on $[0,1]$,
$\psi(s)=\frac{\theta_1}{\theta_0}s^{\theta_0}-\frac{\theta_1}{\theta_0}+1$ on $[1,\infty)$. Then $\psi\in\mathfrak C_{\theta_1}$ and
$\phi\le\psi\le\frac{\theta_1}{\theta_0}\phi$, $\phi(s):=\min(s^{\theta_0},s^{\theta_1})$. For $\tau>0$ let $t_*=\tau^{-2/(\theta_1-\theta_0)}$ and
$\Phi_\tau(t)=t_*^{\theta_0}\psi(t/t_*)$; then $\Phi_\tau\in\mathfrak C_{\theta_1}$ and
$\min(t^{\theta_0},\tau^2t^{\theta_1})\le\Phi_\tau(t)\le\frac{\theta_1}{\theta_0}\min(t^{\theta_0},\tau^2t^{\theta_1})$.

*Proof.* At $s=1$ both pieces equal $1$ with derivative $\theta_1$, so $\psi\in C^1$; $\psi''\ge0$ on each piece ($\theta_1,\theta_0\ge1$) and $\psi'$ is
continuous, so $\psi$ is convex; $\psi$ is non-decreasing, $\psi(0)=0$. On $[0,1]$, $\psi(s)/s^{\theta_1}\equiv1$; on $[1,\infty)$,
$s\psi'(s)\le\theta_1\psi(s)\iff(\frac{\theta_1}{\theta_0}-1)(s^{\theta_0}-1)\ge0$, true; so the ratio is non-increasing. On $[1,\infty)$,
$\psi(s)-s^{\theta_0}=(\frac{\theta_1}{\theta_0}-1)(s^{\theta_0}-1)\ge0$ and $\psi(s)\le\frac{\theta_1}{\theta_0}s^{\theta_0}$. Rescaling $t\mapsto t/t_*$ and
multiplying by a positive constant preserve $\mathfrak C_{\theta_1}$, and $t_*^{\theta_0}\phi(t/t_*)=\min(t^{\theta_0},t_*^{\theta_0-\theta_1}t^{\theta_1})=\min(t^{\theta_0},\tau^2t^{\theta_1})$. $\square$

(The point: the K-functional weights $\min(t^{\theta_0},\tau^2t^{\theta_1})$ are not convex, but they are equivalent, **uniformly in $\tau$**,
to convex weights in $\mathfrak C_{\theta_1}$, to which Lemma A applies with constants independent of $\tau$.)

**Theorem 5.2 (two-level K-closedness).** [proved] Let $(\Lambda,M)$ be a separated supercritical pair and $s_0\le k_0<m$. Then $T$ is
$(k_0,m)$-K-closed.

*Proof.* By R2 assume $p\ge2\ge q$, so $s_0=1/q$. Put $\theta_0=qk_0\ge1$, $\theta_1=qm$. Let $K,F_\Lambda,F_M,C_A$ be given by Lemma A with
$\theta=\theta_1$, and let $u\in H_{k_0}$, $\tau>0$, $\Phi=\Phi_\tau$ (Lemma 5.1). Note $a\theta_j=pk_j$ (as $(p-1)q=p$), so
$U(x)^{2\theta_j}=\max(K,|x|)^{2pk_j}$ and $\langle\xi\rangle_K^{2\theta_j}=\max(K,|\xi|)^{2qk_j}$ ($k_1:=m$).

*Finiteness.* $A_\Phi(u)\le\frac{\theta_1}{\theta_0}\int|u|^2\max(K,|x|)^{2pk_0}<\infty$, $B_\Phi(u)\le\frac{\theta_1}{\theta_0}\int|\hat u|^2\max(K,|\xi|)^{2qk_0}<\infty$.

*Left side.* Since $\max(K,|y|)^2\ge\frac12\langle y\rangle^2$ ($K\ge1$), $A_\Phi(u)\ge2^{-pm}\int\tilde W_\tau|u|^2$ and $B_\Phi(u)\ge2^{-qm}\int\tilde V_\tau|\hat u|^2$,
so $N_\tau(u)^2\le2^{\max(p,q)m}(A_\Phi+B_\Phi)$.

*Right side.* For $\lambda\in\Lambda$ with $|\lambda|\ge K$: $U^{2\theta_j}/U=|\lambda|^{2pk_j-p+1}\le w_{k_j}(\lambda)$ (the exponent
$2pk_j-p+1\ge p-1>0$ because $pk_j\ge p/q=p-1$); for $|\lambda|<K$: $U^{2\theta_j}/U=K^{2pk_j-p+1}\le K^{2pm}w_{k_j}(\lambda)$. Hence
$\Phi(U(\lambda)^2)/U(\lambda)\le\frac{\theta_1}{\theta_0}K^{2pm}\min(w_{k_0}(\lambda),\tau^2w_m(\lambda))$. Likewise for $\mu\in M$ (exponent
$2qk_j-q+1>0$ as $qk_j\ge1$): $\Phi(\langle\mu\rangle_K^2)/V(\mu)\le\frac{\theta_1}{\theta_0}K^{2qm}\min(w_{k_0}(\mu),\tau^2w_m(\mu))$. For the added
points $\gamma\in F_\Lambda\cup F_M$ ($|\gamma|\le2K+1$, $1\le U,V$): the weight is $\le\frac{\theta_1}{\theta_0}(2K+1)^{2\max(p,q)m}\min(1,\tau^2)$,
and $|u(\gamma)|^2,|\hat u(\gamma)|^2\le2\pi\|u\|_{H_{k_0}}^2$ (F2). So, by Lemma A,
$$N_\tau(u)^2\le C_4\Big[\sum_{\gamma\in\Gamma}\min(w_{k_0}(\gamma),\tau^2w_m(\gamma))|(Tu)_\gamma|^2+\min(1,\tau^2)\|u\|_{H_{k_0}}^2\Big].$$
*Sequence K-functional.* For $y=y^0+y^1$: $\min(w_{k_0},\tau^2w_m)|y_\gamma|^2\le2w_{k_0}|y^0_\gamma|^2+2\tau^2w_m|y^1_\gamma|^2$, so
$\sum_\gamma\min(w_{k_0},\tau^2w_m)|y_\gamma|^2\le2K(\tau,y;\ell_{k_0},\ell_m)^2$. Also $\|y^0\|_{\ell_{k_0}}+\tau\|y^1\|_{\ell_m}\ge\min(1,\tau)\|y\|_{\ell_{k_0}}$
($w_{k_0}\le w_m$), so $\min(1,\tau)\|y\|_{\ell_{k_0}}\le K(\tau,y)$. With (F1) at the single level $k_0$:
$\min(1,\tau^2)\|u\|_{H_{k_0}}^2\le c_{k_0}^{-1}\min(1,\tau^2)\|Tu\|_{\ell_{k_0}}^2\le c_{k_0}^{-1}K(\tau,Tu)^2$. Hence $N_\tau(u)\le C_5K(\tau,Tu;\ell_{k_0},\ell_m)$.

*Conclusion.* By Lemma B (and equivalence of $\|\cdot\|_{(j)}$ with $\|\cdot\|_{H_{k_j}}$, which changes $K$ by a constant factor),
$K(\tau,u;H_{k_0},H_m)\le C_6N_\tau(u)\le C_6C_5K(\tau,Tu;\ell_{k_0},\ell_m)$. $\square$

*Remark on the finitely many auxiliary points.* KNS remove $F_\Lambda,F_M$ by a Duffin–Schaeffer compactness argument whose constant is
not controlled. Here the auxiliary samples enter only with weight $\lesssim\min(1,\tau^2)$, and that term is absorbed by the frame bound
at the **single fixed level** $k_0$, which is where the non-quantitative constant $c_{k_0}$ appears; no uniformity in $\tau$ is needed
from KNS §6.2.

## 6. Proof of the Main Theorem

By R1 we may assume $(\Lambda,M)$ separated. By Theorem 5.2, $T$ is $(s_0,m)$-K-closed for every $m>s_0$. By Proposition 2.5, $E/X$ has
(DN). By Lemma 2.3 and Theorem 2.4 (with $F=X$, $G=E$, $H=E/X$), $X$ is complemented in $E$. By Proposition 2.2 the conclusions
(i)–(iii) and the formula hold. $\blacksquare$

## 7. Remarks, sanity checks, what an auditor/killer should attack

1. **Consistency with the [CR] counterexample** ($\mathcal D([0,2\pi])$, Fourier coefficients; frames at every level $H^s_0$, range not
   complemented). There (a) the analogue of Lemma 2.3 fails: the quotient $\cong\mathbb C^{\mathbb N}$ has no continuous norm (rapid decay of
   Fourier coefficients gives periodic smoothness, not membership in $\mathcal D$); and (b) the analogue of Lemma B fails: the
   K-functional of $(H^{s_0}_0,H^m_0)$ is not given by the min-weight norm because of the boundary conditions, while the analogue of
   Lemma A is a trivial identity. In our setting both (a) and (b) hold: (a) is KNS Corollary 1, (b) is a whole-line cutoff argument.
2. **Where supercriticality enters:** only through the strict contraction $\kappa<1$ in Lemma A (via $\sigma>1$) and through (F1) at
   the single level $k_0$ (which contains KNS's uniqueness theorem). In the critical case $\sigma=1$ the argument breaks, consistent
   with the special role of Radchenko–Viazovska.
3. **Loss of levels; non-constructive.** Vogt's theorem gives $\|a_\gamma\|_{H_s}\le Cw_{s'}(\gamma)^{1/2}$ with an uncontrolled $s'\ge s$.
   A tame version (fixed loss $s'-s$) would need a tame splitting theorem; not attempted. [open]
4. **Necessity.** (DN) of $E/X$ is equivalent to complementedness (Remark after Cor. 2.6), so the reduction is sharp.
5. **Points to attack (for killer/auditor).** (i) Uniformity in Lemma A: check that every constant in Steps 0–3 depends on $\Phi$ only
   through $\theta$ (list: $\epsilon_1$, $C_1$, $C_2$, $C_2'$, $D_\delta$, $K$, $F_\Lambda$, $F_M$); in particular the local form of Lemma 3.1
   and the use of $\Lambda'$ without separation. (ii) Lemma B, step (d2) tails and the regime $\tau\ge\tau_*$. (iii) Exact hypotheses of
   Theorem 2.4 (exactness, (Ω) of the *kernel*, (DN) of the *quotient*; Fréchet–Hilbert or nuclear).
   (iv) Proposition 2.5: nearest points exist; $h\in H_m$; $Th\in X_k$; log-convexity $w_k=\sqrt{w_{k_0}w_m}$. (v) The typo
   correction in the definition of $\mathcal H_{s,p,q}$ (all weights used are the ones of KNS Theorem 2). (vi) R2 symmetry bookkeeping.
6. **Numerics.** None needed for the logic; a possible evidence check is a discretized test of Lemma A for $\Phi_\tau$ with small $\tau$
   on a truncated pair (not done). [not done]

## 8. Claims ledger (constructor A)
| # | Claim | Tag | Where |
|---|---|---|---|
| C1 | Complemented ⟹ Schwartz formula (absolute convergence, polynomial bounds, $H_{s'}\to H_s$ validity) | [proved] | Prop. 2.2 |
| C2 | $E/X$ nuclear Fréchet–Hilbert, $q_s$ are norms; $X$ has (Ω) | [proved] | Lemma 2.3 |
| C3 | (DN) of $E/X$ ⟹ $X$ complemented | [proved, cited: Vogt–Wagner / Meise–Vogt 30.1] | Thm. 2.4 |
| C4 | $(s_0,m)$-K-closedness for all $m$ ⟹ (DN) of $E/X$ | [proved] | Prop. 2.5 |
| C5 | Lemma A: uniform lower frame bound over $\mathfrak C_\theta$ (with finitely many added points) | [proved] | §3 |
| C6 | Lemma B: $K(\tau,u;H_{k_0},H_m)\lesssim N_\tau(u)$ | [proved] | §4 |
| C7 | Convex model $\Phi_\tau\in\mathfrak C_{\theta_1}$ of the K-weight, uniform in $\tau$ | [proved] | Lemma 5.1 |
| C8 | Two-level K-closedness for all $s_0\le k_0<m$ | [proved] | Thm. 5.2 |
| C9 | **Main Theorem: positive answer to (Q+) for every supercritical pair** ([CR] Conjecture KNS-frame) | [proved] — **pending hostile audit + blind reconstruction** | §6 |
| C10 | Tame version (fixed loss of levels) | [open] | §7.3 |

All claims are unaudited. No numerics were used.

## Post-audit fixes (applied by the coordinator, 2026-12-07 02:31 PT; verbatim from `audit_hostile_1.md`, none changes a statement or a proof step)
- **F1.** Ledger numbering: `NOTE.md` §6 uses C7 = Thm 5.2 and C8 = Main Theorem; this file's §8 uses C7 = Lemma 5.1, C8 = Thm 5.2,
  C9 = Main Theorem, C10 = tame version. (Mapping recorded in `NOTE.md` §7.)
- **F2.** (In `NOTE.md`, applied there.) The "2005 paper on Fréchet frames" is S. Pilipović, D. T. Stoeva, N. Teofanov, *Frames for Fréchet
  spaces*, Bull. Cl. Sci. Math. Nat. Sci. Math. 32 (2007), 69–84, Thm 5.3 / Cor. 5.4 (as cited in [CR] §4).
- **F3 (Thm 2.4, l. 118).** Replace "paraphrase, wording not checked" by the checked wording (`audit_hostile_1.md`, A4): Meise–Vogt 30.1
  assumes E, F, G Fréchet–Hilbert; Vogt's survey Thm 6.1 assumes one of the three spaces nuclear; add Vogt N_12. The survey's (Ω) exponent t
  is 1 − ϑ.
- **F4 (§7, Remark 2).** Replace by the accurate statement of `audit_hostile_1.md` A7: (F1) is used at every level; only the uniformity in τ
  is confined to σ > 1 in Lemma A plus the single level k₀.
- **F5 (S3).** Replace "Σ w_s/w_{s+1} < ∞, hence nuclear (Grothendieck–Pietsch)" by "Σ_γ (w_s/w_{s+2})^{1/2} < ∞ (Grothendieck–Pietsch for
  ℓ²-Köthe spaces); equivalently, the inclusions ℓ_{s+1} ↪ ℓ_s are Hilbert–Schmidt".

