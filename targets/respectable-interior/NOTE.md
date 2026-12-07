# Target respectable-interior — does the respectable set have nonempty interior in L^p(M_{m,n})? (N152 = P045-Q1)

Author: Curated by Paata Ivanisvili. Literature status: STILL OPEN (catalog/openness/E2_approx_fourier.md, block P045-Q1).
Note written 2026-12-07 by the note-writer (also constructor A). Claim tags: [proved] (after audit), [proved, unaudited]
(written proof exists, no audit yet), [conditional on X], [numerical], [failed], [open], [to prove].

## 1. Source (verbatim)
L. Baratchart, F. L. Nazarov, V. V. Peller (BNP), *Analytic approximation of matrix functions in L^p*, J. Approx. Theory 158 (2009),
no. 2, 242–278; arXiv:0805.4366 (v1, 28 May 2008). §5 "Weird matrix functions", closing Remark after Theorem 5.4 and its proof,
p. 24 of arXiv v1 (TeX `data/src/P045/newestlpap.tex`, lines 1390–1402):

> Secondly, if $\Phi\in L^p(\mathbb M_{m,n})$ and $Q$ is an arbitrary function in $H^\infty(\mathbb M_{m,n})$, then $\Phi$ is
> respectable if and only if $\Phi-Q$ is. Thus to characterize the set of respectable matrix functions, we can restrict ourselves to
> the case of $p$-badly approximable respectable matrix functions. It is easy to see that the set of respectable badly approximable
> matrix functions has nonempty interior in the set of $p$-badly approximable matrix functions. Indeed, it is easy to verify that the
> $p$ badly approximable matrix function
> $$\Phi=\begin{pmatrix}\bar z&\mathbf 0\\ \mathbf 0&\mathbf 0\end{pmatrix}\qquad(5.5)$$
> belongs to the interior of the set of respectable $p$-badly approximable functions.
>
> However, we do not know whether the set of respectable matrix functions has nonempty interior in the space
> $L^p(\mathbb M_{m,n})$. In particular, we do not know whether the matrix function $\Phi$ defined in (5.5) belongs to the interior
> of the set of respectable matrix functions has nonempty interior in the space $L^p(\mathbb M_{m,n})$.

(The last sentence is garbled as printed; its meaning is "whether $\Phi$ of (5.5) is an interior point of the respectable set".)

## 2. Precise statement and notation (BNP §1, §4)
- $2\le p<\infty$, $\frac1p+\frac1q=\frac12$ (so $q=\frac{2p}{p-2}\in(2,\infty]$; $q=\infty$ iff $p=2$); $p'=\frac p{p-1}$.
- $m$ = normalized Lebesgue measure on $\mathbb T$. For $\Phi:\mathbb T\to\mathbb M_{m,n}$:
  $\|\Phi\|_{L^p}=\big(\int\|\Phi(\zeta)\|^p_{\mathbb M_{m,n}}dm\big)^{1/p}$, **$\|\cdot\|_{\mathbb M_{m,n}}$ = operator norm**
  $\mathbb C^n\to\mathbb C^m$ (Euclidean norms). Vector functions: $\|f\|_{L^q(\mathbb C^n)}=\|\,|f(\cdot)|_{\mathbb C^n}\|_{L^q}$.
  Dual side: $L^{p'}(\mathbf S_1^{n,m})$ with the trace norm pointwise; pairing $\langle\Phi,\Psi\rangle=\int\operatorname{tr}(\Phi\Psi)\,dm$.
- $H_\Phi:H^q(\mathbb C^n)\to H^2_-(\mathbb C^m)$, $H_\Phi f=\mathbb P_-(\Phi f)$; $\|H_\Phi\|\le\operatorname{dist}_{L^p}(\Phi,H^p(\mathbb M_{m,n}))$
  (BNP Lemma 4.3). $H_\Phi$ is compact for every $\Phi\in L^p$ (BNP Lemma 4.1).
- $\operatorname{dist}_{L^p}(\Phi,H^p)=\max\{|\langle\Phi,\Psi\rangle|:\Psi\in H^{p'}_0(\mathbb M_{n,m}),\ \|\Psi\|_{L^{p'}(\mathbf S_1)}\le1\}$
  (Hahn–Banach + reflexivity, BNP (4.1)); a maximizer is a *dual extremal function*.
- $\Phi\in L^p\setminus H^p$ is **respectable** if $\|H_\Phi\|=\operatorname{dist}_{L^p}(\Phi,H^p)$, **weird** otherwise;
  **$p$-badly approximable** (p.b.a.) if $\|\Phi\|_{L^p}=\operatorname{dist}_{L^p}(\Phi,H^p)$.
- $\Phi_0:=\operatorname{diag}(\bar z,\mathbf 0)\in L^p(\mathbb M_{m,n})$ ($\bar z$ in the (1,1) entry, zeros elsewhere).

**Interpretation fixed.** "Interior" = interior in the norm topology of $L^p(\mathbb M_{m,n})$ (the $L^p$-operator-norm above).
Since $H^p\cap\{\text{respectable}\}=\varnothing$ by definition, "closed" in BNP means closed in $L^p\setminus H^p$; this does not
affect the interior question.

**(Q)** For $2\le p<\infty$, $m,n\ge2$: does the respectable set $\mathcal R_p\subset L^p(\mathbb M_{m,n})$ have nonempty interior?
**(Q0)** Is $\Phi_0$ an interior point of $\mathcal R_p$?
(For $\min(m,n)=1$ every $\Phi\notin H^p$ is respectable — dual extremal functions are vectors, rank $\le1$ — so $m,n\ge2$ is needed.)

## 3. Known results (BNP; verified in the TeX source)
- **Thm 4.4** ($\Phi\notin H^p$): respectable ⇔ $\Phi$ is in the $L^p$-closure of the regularly approximable functions ⇔ some dual
  extremal function has rank 1 on a set of positive measure ⇔ ... of rank 1 a.e. ⇔ factorization (4.2) for a best approximant.
  Consequence: weird set open, respectable set closed (in $L^p\setminus H^p$).
- **Lemma 4.6**: $|\operatorname{tr}(AB)|=\|A\|\,\|B\|_{\mathbf S_1}$ and $A$ has a one-dimensional space of maximizing vectors ⇒
  $\operatorname{rank}B=1$. Hence (2×2): if $\Phi$ is weird and $Q$ is a best approximant, then $(\Phi-Q)(\zeta)=\rho(\zeta)U(\zeta)$
  with $U$ unitary a.e.
- **Thm 5.4**: $U=\bar zQ^{-1}A$ (2×2, unitary-valued, built from Lemma 5.1's $B$ via Wiener–Masani factorizations) is p.b.a. and
  weird; the proof gives $\|H_U\|<1=\|U\|_{L^p}=\operatorname{dist}(U,H^p)$ for every $p\in[2,\infty)$ (the construction does not
  depend on $p$).
- **§5 Remark**: respectability is invariant under $\Phi\mapsto\Phi-Q$, $Q\in H^\infty$ (indeed $Q\in H^p$); $\Phi_0$ is interior to
  the respectable set *relative to the p.b.a. functions* (stated as "easy", no proof given).
- §6: $\operatorname{dist}(\Phi,H^p)=\|\mathbf H_\Phi\|_{H^q(\mathbf S_2^n)\to H^2_-(\mathbf S_2^n)}$ (Thm 6.1); order $k$ of $\Phi$ (Thms 6.6–6.7).
- No later work addresses (Q) (openness check 2026-12-06; citing works arXiv:2004.06415, 1301.7209, 0810.3425 do not).

## 4. Case split / sub-questions
1. (Q0) and (Q) for $2<p<\infty$ ($q<\infty$, $H^q$ reflexive) — main case.
2. $p=2$ ($q=\infty$; $H^\infty$ with weak-* compactness instead of reflexivity).
3. General $m,n\ge2$: reduce to 2×2 by embedding $U\oplus\mathbf 0$.
4. Side questions: (S1) radius of the p.b.a.-relative neighbourhood of $\Phi_0$ (BNP's "easy" claim); (S2) is $\Phi_0$ interior
   in the **$L^\infty$ topology** (perturbations small in $L^\infty$, distance still measured in $L^p$)? (S3) density of functions of
   order $>k$ (BNP §6) whenever one exists.

## 5. Forbidden / false routes
- Perturbations small in $L^\infty$ cannot be the mechanism for (a) in naive form: heuristically (Nehari for the (2,2) entry) they
  keep a rank-one dual extremal function; the $L^p$-small perturbations that work are large on small arcs. (Partly rigorous: C7.)
- Do not try to find **p.b.a.** weird functions near $\Phi_0$: there are none within $L^p$-distance $1/2$ (see ledger, C4). The best
  approximant of a weird perturbation of $\Phi_0$ must jump far from $0$.
- "Generic matrices have simple top singular value, hence respectable functions are dense" is false (BNP §4 Remark, §5).
- Brezis–Lieb splitting of $L^q$ norms needs a.e. convergence, which weak convergence in $H^q$ does not give; use instead a
  splitting along disjoint arcs adapted to the Möbius dislocation (constructor_A §3, Lemma 3.4).

## 6. Claims ledger
| id | claim | status |
|---|---|---|
| C1 | Möbius covariance: for $\phi_r(z)=\frac{z-r}{1-rz}$, $r\in(-1,1)$ (general disc automorphisms by composing with rotations, audit Fix 1), $V_{\phi_r}^{s}F=(F\circ\phi_r)(\phi_r')^{s}$; $V^{1/p}_{\phi_r}$ preserves $\operatorname{dist}_{L^p}(\cdot,H^p)$, $\|H_\cdot\|$, respectability and weirdness | [proved; hostile audit VALID] constructor_A §2 |
| C2 | (Main) $2\le p<\infty$, $m,n\ge2$, any $\Phi\in L^p(\mathbb M_{m,n})$, any weird $W$, any $\epsilon>0$: $\Phi+\epsilon V^{1/p}_{\phi_r}W$ is weird for all $r\in(r_0,1)$, $\phi_r(z)=\frac{z-r}{1-rz}$. Hence weird functions are dense, $\mathcal R_p$ is nowhere dense, **(Q) and (Q0) have answer NO** | [proved, unaudited] constructor_A §3–§4 (uses BNP Thm 5.4 for existence of $W$) |
| C3 | Asymptotics: $\liminf_{r\to1}\operatorname{dist}(\Phi+\epsilon V_{\phi_r}W)^p\ge d_\Phi^p+\epsilon^pd_W^p$ ($2\le p<\infty$) and $\limsup\|H_{\Phi+\epsilon V_{\phi_r}W}\|^p\le\|H_\Phi\|^p+\epsilon^p\|H_W\|^p$ ($p>2$; for $p=2$ the same with exponent 2, Prop. 3.6′); both are limits (equalities) for $2<p<\infty$ (Prop. 3.7) | [proved, unaudited] constructor_A §3 |
| C4 | (S1) 2×2 and general: every p.b.a. weird $\Phi$ has $\|\Phi-\Phi_0\|_{L^p}\ge\frac12$; so BNP's relative-interior claim holds with radius $\frac12$ | [proved, unaudited] constructor_A §5 |
| C5 | (S3) for each $k$, $\{\Phi:\|H^{\{k\}}_\Phi\|<\operatorname{dist}(\Phi,H^p)\}$ is open and, if nonempty, dense | [proved, unaudited] constructor_A §6 (same proof as C2) |
| C6 | (S2) $\Phi_0$ is interior in the $L^\infty$ topology (2×2, distance in $L^p$) | [open] constructor_A §7; equivalent reformulation (S2-L) [proved, unaudited]; sufficient missing lemma (S2-M) stated there |
| C7 | (S2, partial) if $G$ is p.b.a. weird 2×2, $\rho=\|G(\cdot)\|$, then $\|G-(\Phi_0-Q)\|_{L^\infty}\ge\frac12\operatorname{ess\,inf}\rho$ for all $Q\in H^p$; so a weird $\Phi$ with $\|\Phi-\Phi_0\|_\infty<\delta$ has residual modulus with $\operatorname{ess\,inf}\le2\delta$ | [proved, unaudited] constructor_A §7, Prop. 7.1 (uses BNP Thms 6.2, 6.4) |
| C8 | (S3) functions of order $>k$ exist in $L^p(\mathbb M_n)$ for some $2\le k<n$ | [open] (BNP give order 2 only; $U\oplus\mathbf 0$, $U\oplus U$ have order $\le2$) |
| C9 | transport identities of constructor_A §2 and the $(1-r)^{1/3}$ rates in Lemmas 3.2–3.3 | [numerical] `code_A/check_transport.py` |
