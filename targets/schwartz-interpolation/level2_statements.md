# N163 — statements of the key steps (level 2 of the blind reconstruction; proofs withheld)

## Conventions and facts used (from the claimed proof; you may re-derive or replace them)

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


## Statements of the key steps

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

**Lemma 2.1 (structure of $T$).**  (a) $T:\mathcal S\to E$ is a topological isomorphism onto a closed subspace $X$.
(b) For $s\ge s_0$, $X_s:=T(H_s)$ is closed in $\ell_s$ and equals the $\ell_s$-closure of $X$. (c) $X_s\cap\ell_{s'}=X_{s'}$ for
$s_0\le s\le s'$, and $X_s\cap E=X$.

**Proposition 2.2 (complemented ⟹ formula).**  If $X$ is complemented in $E$, the conclusions of the Main Theorem hold
for $(\Lambda,M)$.

**Lemma 2.3 (the quotient).**  Let $Q:E\to E/X$ be the quotient map and $q_s(Qx):=\operatorname{dist}_{\ell_s}(x,X)=
\operatorname{dist}_{\ell_s}(x,X_s)$, $s\ge s_0$. Then $(q_s)_{s\ge s_0}$ is an increasing fundamental system of Hilbertian seminorms of the
Fréchet space $E/X$, each $q_s$ is a **norm**, $E/X$ is nuclear, and $X$ has property (Ω).

**Definitions** (Vogt; Meise–Vogt Ch. 29; Vogt's survey §6). A Fréchet space with increasing fundamental system of seminorms
$(\|\cdot\|_k)$ has **(DN)** if $\exists k_0\ \forall k\ \exists m,C:\ \|\cdot\|_k^2\le C\|\cdot\|_{k_0}\|\cdot\|_m$. It has **(Ω)** if
$\forall p\ \exists q\ \forall k\ \exists\vartheta\in(0,1),C:\ \|\cdot\|_q^*\le C\|\cdot\|_p^{*\,1-\vartheta}\|\cdot\|_k^{*\,\vartheta}$ on the dual
($\|y\|_k^*=\sup\{|y(x)|:\|x\|_k\le1\}$).

**Theorem 2.4 (splitting theorem).** (cited theorem) Let $0\to F\xrightarrow{j}G\xrightarrow{\pi}H\to0$ be a topologically exact sequence of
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

**Proposition 2.5 (K-closedness ⟹ (DN)).**  Fix $k_0\ge s_0$. If $T$ is $(k_0,m)$-K-closed for every $m>k_0$, then $E/X$ has
(DN) (with dominating norm $q_{k_0}$).

**Corollary 2.6.**  If $T$ is $(s_0,m)$-K-closed for every $m>s_0$, then $X$ is complemented in $E$ and the Main
Theorem holds for $(\Lambda,M)$.

*Remark (necessity).* Conversely, if $X$ is complemented then $E/X$ is isomorphic to a closed subspace of $E$, which has (DN)
(as $E\cong\mathfrak s$ by (S3), or directly by Hölder in the weights); so (DN) of $E/X$ is *equivalent* to the Main Theorem's
conclusion (ii). Nothing is lost in the reduction.

**Lemma 3.1 (local Poincaré–Wirtinger; KNS Lemma 3.3(i), localized).**  Let $t>0$, $\varepsilon\in(0,1)$, $\Gamma\subset\mathbb R$
discrete, $g\in\mathcal H$ with $\operatorname{supp}g\subset[\upsilon-1,\upsilon+1]$, and assume every component of $\mathbb R\setminus\Gamma$
meeting $(\upsilon-1,\upsilon+1)$ is a bounded interval of length $\le(1-\varepsilon)/(2t)$. Then for every convex non-decreasing $C^1$
function $\Phi$ on $[0,\infty)$,
$$\Phi(t^2)\int|g|^2\le\int\Phi(\xi^2)|\hat g(\xi)|^2d\xi+C_\varepsilon\,t\,\Phi'(t^2)\sum_{\gamma\in\Gamma}|g(\gamma)|^2,\qquad C_\varepsilon=(1+\varepsilon^{-1})(1-\varepsilon).$$

**Lemma A.**  Let $p\ge2\ge q$, $(\Lambda,M)$ supercritical (separation not needed), $\theta\ge1$. There exist $K\ge2$, finite
sets $F_\Lambda,F_M\subset[-2K-1,2K+1]$ and $C_A<\infty$ such that, with $U(x)=\max(K,|x|)^a$, $V(\xi)=\max(K,|\xi|)^b$,
$\langle\xi\rangle_K=\max(K,|\xi|)$, $\Lambda'=\Lambda\cup F_\Lambda$, $M'=M\cup F_M$, **for every $\Phi\in\mathfrak C_\theta$** and every
$f\in\mathcal H$ with $A_\Phi(f):=\int|f|^2\Phi(U(x)^2)dx<\infty$ and $B_\Phi(f):=\int|\hat f|^2\Phi(\langle\xi\rangle_K^2)d\xi<\infty$:
$$A_\Phi(f)+B_\Phi(f)\le C_A\Big[\sum_{\lambda\in\Lambda'}|f(\lambda)|^2\frac{\Phi(U(\lambda)^2)}{U(\lambda)}+\sum_{\mu\in M'}|\hat f(\mu)|^2\frac{\Phi(\langle\mu\rangle_K^2)}{V(\mu)}\Big].$$
$K,F_\Lambda,F_M,C_A$ depend on $(\Lambda,M,p,\theta)$ and a fixed bump, **not on $\Phi$**.

**Lemma B.**  Let $1<p,q<\infty$, $0<k_0<m$, $W_0=\langle x\rangle^{2pk_0}$, $W_1=\langle x\rangle^{2pm}$, $V_0=\langle\xi\rangle^{2qk_0}$,
$V_1=\langle\xi\rangle^{2qm}$, $\|u\|_{(j)}^2=\int W_j|u|^2+\int V_j|\hat u|^2$ (equivalent to $\|u\|_{H_{k_0}}$, $\|u\|_{H_m}$), and for
$\tau>0$: $\tilde W_\tau=\min(W_0,\tau^2W_1)$, $\tilde V_\tau=\min(V_0,\tau^2V_1)$, $N_\tau(u)^2=\int\tilde W_\tau|u|^2+\int\tilde V_\tau|\hat u|^2$.
There is $C_B=C_B(p,q,k_0,m)$ with $K(\tau,u;(H_{k_0},\|\cdot\|_{(0)}),(H_m,\|\cdot\|_{(1)}))\le C_BN_\tau(u)$ for all $u\in H_{k_0}$, $\tau>0$.

**Lemma 5.1 (convex model of the K-weight).**  Let $1\le\theta_0<\theta_1$ and $\psi(s)=s^{\theta_1}$ on $[0,1]$,
$\psi(s)=\frac{\theta_1}{\theta_0}s^{\theta_0}-\frac{\theta_1}{\theta_0}+1$ on $[1,\infty)$. Then $\psi\in\mathfrak C_{\theta_1}$ and
$\phi\le\psi\le\frac{\theta_1}{\theta_0}\phi$, $\phi(s):=\min(s^{\theta_0},s^{\theta_1})$. For $\tau>0$ let $t_*=\tau^{-2/(\theta_1-\theta_0)}$ and
$\Phi_\tau(t)=t_*^{\theta_0}\psi(t/t_*)$; then $\Phi_\tau\in\mathfrak C_{\theta_1}$ and
$\min(t^{\theta_0},\tau^2t^{\theta_1})\le\Phi_\tau(t)\le\frac{\theta_1}{\theta_0}\min(t^{\theta_0},\tau^2t^{\theta_1})$.

**Theorem 5.2 (two-level K-closedness).**  Let $(\Lambda,M)$ be a separated supercritical pair and $s_0\le k_0<m$. Then $T$ is
$(k_0,m)$-K-closed.
