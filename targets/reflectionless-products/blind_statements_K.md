# Blind statements K (eleventh pass) — reflectionless-products (N060)

Curated by Paata Ivanisvili

Level 1 blind reconstruction: prove each statement R1–R5 (R6 optional) yourself, from the paper
`paper/reflectionless-products/main.tex` (version 8; verified results may be used as black boxes, with exact numbers).
Do not open `constructor_K.md`, `code_K/`, `audit_hostile_K.md`, `AUDIT.md` or `NOTE.md`. Report for each statement:
PROVED (with your proof), PROVED WITH CORRECTION (state the correction), NOT RECONSTRUCTED, or FALSE (counterexample).

## Setting and notation

$0<\beta<1$, $k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$. $\Phi_1$ is the 1-periodic kernel of Lemma periodic of the paper,
$|z|_{\mathbb Z}=\operatorname{dist}(z,\mathbb Z)$, $\mathbb T=\mathbb R/\mathbb Z$; a 1-periodic locally finite measure is identified with the finite
measure it induces on $\mathbb T$. $m_1$ is Lebesgue measure. $S=\operatorname{supp}\nu$, $A$ the set of atoms, $A'=\bar A\setminus A$, $A''$ the
points that are limits of atoms from both sides. $\mathcal T$, $\mathcal I$, $\Pi_\nu$, (★) (= eq:star), "minimizer" as in Section 15 of the paper.
(H1): $\iint_{I\times I}|k(t-\tau)|\,d\nu(t)\,d\nu(\tau)<\infty$ for every bounded interval $I$.

**PLG$(M)$** (punctured linear growth): $\nu(\{\tau:0<|\tau-t|<r\})\le Mr$ for all $t\in S$ and $0<r\le1$.

Discrete configurations: $\nu=\sum_{r=0}^{n-1}c_r\sum_{j\in\mathbb Z}\delta_{q_r+j}$ with $q_0<q_1<\dots<q_{n-1}<q_0+1$, $c_r>0$, indices mod $n$,
$q_{r+n}=q_r+1$; gaps $\gamma_r=q_{r+1}-q_r$; $\mu_r=(c_r+c_{r+1})/2$; the **ratio** of gap $r$ is $\gamma_r/\hat\mu_r$, $\hat\mu_r=\mu_r/\sum_sc_s$.

**(DG$_\kappa$)** for a discrete configuration: every gap has ratio $\ge\kappa$.

## R1 (punctured linear growth gives (H1))
If $\nu$ is 1-periodic, locally finite and satisfies PLG$(M)$, then $\nu$ satisfies (H1), and $\nu_{\rm na}\le M\,m_1$.

## R2 (discrete approximation; PLG passes to limits)
(a) Let $\nu_\star=\sum_{p\in P}w_p\delta_p+\mu$ be 1-periodic and locally finite, $P$ countable with $P+1=P$, $w_{p+1}=w_p>0$, $\mu=(\nu_\star)_{\rm na}$.
Let $P_1\subset P_2\subset\cdots$ be 1-periodic subsets of $P$ with $\sum_{p\in(P\setminus P_n)\cap[0,1)}w_p\to0$, and let $\mu_n$ be 1-periodic locally
finite measures with $\int_{[0,1)}\varphi\,d\mu_n\to\int_{[0,1)}\varphi\,d\mu$ for every continuous 1-periodic $\varphi$. Let
$\nu_\star^{(n)}=\sum_{p\in P_n}w_p\delta_p+\mu_n$, let $\mathcal I_n$ be its interaction energy, and let $T_n\in\mathcal T$ be a minimizer of $\mathcal I_n$ with
$T_n(0)=0$. Then along a subsequence $T_n\to T$ pointwise, $T$ minimizes $\mathcal I$ (the energy of $\nu_\star$), and
$\nu_n=(T_n)_\#\nu_\star^{(n)}\to\nu=T_\#\nu_\star$ in the sense $\int_{[0,1)}\varphi\,d\nu_n\to\int_{[0,1)}\varphi\,d\nu$ for every continuous 1-periodic $\varphi$.
(b) If moreover every $\nu_n$ satisfies PLG$(M)$, then so does $\nu$.

## R3 (discrete maximum principle for the medium)
Let $m>0$ with $K=1/m\in\mathbb Z$, $c_r=k_rm$ with integers $k_r\ge1$, $\sum_rc_r=1$, and let the discrete configuration be $k$-reflectionless.
Let $\lambda=\min_s\gamma_s/\mu_s$. If this minimum is attained at a gap $r$ with $c_r=c_{r+1}=m$, then $\lambda\ge1/(1+m)$. Consequently
$\min_s\gamma_s/\mu_s\ge\min\{1/(1+m),\lambda_*\}$ with $\lambda_*=\min\{\gamma_s/\mu_s:\max(c_s,c_{s+1})>m\}$ ($\min\emptyset=+\infty$).

## R4 (the reduction)
(a) Let $\nu_\star$ be 1-periodic, locally finite, satisfying (★), with $\mu=(\nu_\star)_{\rm na}\ne0$ and $M_\star=\nu_\star([0,1))$. Fix an enumeration of the
atoms of $\nu_\star$ in $[0,1)$; let $P_n$ consist of the first $n$ of them, $+\mathbb Z$; let $\mu_n=\sum_{i<2^n}\mu(I_{n,i})\sum_{j}\delta_{x_{n,i}+j}$ with
$I_{n,i}=[i2^{-n},(i+1)2^{-n})$ and points $x_{n,i}\in I_{n,i}$ that are not atoms of $\nu_\star$ (terms with $\mu(I_{n,i})=0$ omitted). Let $T_n$, $T$, $\nu_n$, $\nu$
be as in R2. If every $\nu_n$ satisfies (DG$_\kappa$), then $\nu=T_\#\nu_\star$ is $k$-reflectionless, satisfies PLG$(4M_\star/\kappa)$ and (H1),
$\nu(A''\cap[0,1))=\mu([0,1))>0$, and $\nu_{\rm na}\le(4M_\star/\kappa)\,m_1$. (Check in particular that the conclusions of Theorem ND hold for this
minimizer $T$, not only for the minimizer whose existence Theorem ND asserts.)
(b) For $\nu_\star=m_1+\sum_{j\ge1}2^{-j}\sum_{i\in\mathbb Z}\delta_{r_j+i}$, $(r_j)$ an enumeration of $\mathbb Q\cap[0,1)$, with the discretizations of (a) (so all
weights are integer multiples of $2^{-n}$), suppose **(LG$_\kappa$)**: for every $n$, every gap of $\nu_n$ with an endpoint $T_n(r_j)$, $j<n$ (these are the
particles heavier than $2^{-n}$), has ratio $\ge\kappa$. Then every $\nu_n$ satisfies (DG$_{\min(\kappa,3/4)}$), so the conclusions of (a) hold; in particular there is a $k$-reflectionless measure
satisfying (H1) with $\nu(A'')>0$.

## R5 (straddle characterization)
Let $\nu\ne0$ be 1-periodic and locally finite. For $u,v\in\mathbb T$ with $0<|u-v|_{\mathbb Z}<\frac12$ let $\Lambda(u,v)$ be the open short arc between
them, and $\Lambda(u,v)=\emptyset$ if $|u-v|_{\mathbb Z}\in\{0,\frac12\}$. Put
$X(p)=\iint_{\mathbb T^2}|\Phi_1(u-v)|\,\mathbf 1[p\in\Lambda(u,v)]\,d\nu(u)\,d\nu(v)$ and $\mathcal W_\nu=\iint_{\mathbb T^2}|\Phi_1(u-v)|\,|u-v|_{\mathbb Z}\,d\nu\,d\nu$.
Then $\Pi_\nu(G)=\int_{\mathbb T}G'(p)X(p)\,dp$ for every 1-periodic Lipschitz $G$, and the following are equivalent: (a) $\nu$ is $k$-reflectionless;
(b) $\Pi_\nu(G)=0$ for every 1-periodic Lipschitz $G$; (c) $X=\mathcal W_\nu$ Lebesgue-a.e.

## R6 (optional: an atom gap is controlled by the non-adjacent gaps)
In the setting of R3, let $q_r$ have weight $W=(2p-1)m$ and both neighbours weight $m$; suppose gap $r$ has ratio $\lambda$, gap $r-1$ has ratio
$\ge\lambda$, and every other gap has ratio $\ge\lambda'$, where $\lambda\le\lambda'\le1$. Then $\lambda\ge\min\{\frac14,\lambda'(2-\frac1p)\rho_2(\gamma_r)\}$ with
$\rho_2(\gamma)=\gamma\Phi_1(\gamma)/\int_0^{2\gamma}\Phi_1$, and $\rho_2(\gamma)\ge\rho_\beta>0$ for $\gamma\le\frac18$ with an explicit $\rho_\beta$.
