Curated by Paata Ivanisvili

# N032, Part 2: check of the preprint of Laukkarinen and Lorist

**Object.** A. Laukkarinen, E. Lorist, *Sparse domination implies convex body domination*, arXiv:2608.24802. Version 1: 25 August 2026; **version 2: 10 December 2026**. On 21 December 2026 (PT) version 2 was the latest one (there is no version 3). Read: PDF and TeX source of version 2 (all of Sections 1–4), PDF and source of version 1 (statements, disclosure).
Files are in /tmp, not in the repository.
**Times (Pacific).** Part 1 (`constructor_A.md`) was frozen on Mon Dec 21, 2026, 20:09, before the preprint was opened. This check: 20:10–20:53.
**Notation.** The preprint writes $d$ for the dimension of $\mathbb R^d$ and $n$ for the vector dimension. The sheet and Part 1 write $N$ and $d$. In this file the notation of the preprint is used, except in Section 9.

---

## 0. Verdict

> 1. **Theorem A(ii) (pointwise version): the proof is complete and correct.** I checked every step of the chain Lemma 4.1 → Lemma 3.4 → Lemma 4.2 → Proposition 4.3 → Lemma 2.2(ii) → Theorem 4.5 → Theorem A(ii) and the hypotheses of the cited theorems (Section 4). Only routine details are omitted; they are listed and filled in Section 3. I found no error that affects a statement.
> 2. **Theorem A(i) (forms) and Remark 4.6 (sharpness) are also correct** (they use the same lemmas; checked in Sections 2 and 5).
> 3. **It answers the question of the source**: for every linear operator, scalar pointwise sparse domination implies pointwise convex body domination, for bounded compactly supported functions. It even starts from the weaker scalar $(1,1)$ form bound.
> 4. **Dependence on the vector dimension:** for the classical averages ($r=1$) the constant is $c_d\,n\,\eta^{-1}C_{\mathrm{Sp}}$, and linear growth is necessary for each fixed sparseness constant (Remark 4.6). So both questions of the "Precise restatement" are answered. One normalization stays open: if the sparseness constant of the convex body families may tend to $0$ with $n$, the pointwise lower bound is only of order $\sqrt n$ for $C'/\eta'$ (Section 5).
> 5. **Tools:** the authors disclose that proof strategies of version 1 were prototyped with an AI chat tool, that a rough version of the proof of the dyadic form theorem was found in collaboration with it, and that they developed, verified and wrote the final proof (Section 7).
> 6. **Reaction:** no refereed publication, no review, no published objection. Two preprints cite it; one of them uses the method of version 1 (Section 8). I found no reaction to version 2, which is the version with the pointwise theorem.
> 7. The core idea is the same as in Part 1 (random removal of the stopping cubes), but the two proofs are organized differently (Section 6).

---

## 1. The statement that was checked

**Theorem A.** Let $1\le r,s<\infty$, $r<s'$ (that is $\frac1r+\frac1s>1$), and let $\Lambda:L^\infty_c(\mathbb R^d)\times L^\infty_c(\mathbb R^d)\to\mathbb C$ be bilinear. Suppose that for all $f,g\in L^\infty_c$ there is an $\eta$-sparse family $\mathcal S$ of (arbitrary) cubes with $|\Lambda(f,g)|\le C_{\mathrm{Sp}}\sum_{Q\in\mathcal S}|Q|\,\|f\|_{L^r(Q)}\|g\|_{L^s(Q)}$ (normalized norms). Then:
(i) for all $\vec f,\vec g\in L^\infty_c(\mathbb R^d,\mathbb C^n)$ there is a $\frac1{2\cdot3^d}$-sparse family with $|\Lambda(\vec f,\vec g)|\lesssim_{d,r,s}n\,\eta^{-1}C_{\mathrm{Sp}}\sum_{Q}|Q|\,\langle\!\langle\vec f\rangle\!\rangle_{L^r(Q)}\cdot\langle\!\langle\vec g\rangle\!\rangle_{L^s(Q)}$;
(ii) if $s=1$ and $\Lambda(f,g)=\int Tf\cdot g$ with $T:L^\infty_c\to L^1_{loc}$, then for every $\vec f\in L^\infty_c(\mathbb R^d,\mathbb C^n)$ there is a $\frac1{2\cdot3^d}$-sparse family $\mathcal S$ with
$$T\vec f(x)\in c_{d,r}\,n^{\max\{\frac1r,\frac12\}}\,\eta^{-1}C_{\mathrm{Sp}}\sum_{Q\in\mathcal S}\langle\!\langle\vec f\rangle\!\rangle_{L^r(Q)}\mathbf 1_Q(x)\qquad\text{for a.e. }x .$$

*Relation to the hypothesis of the sheet.* If $|Tf|\le C\sum_{j\le J}A_{S_j}|f|$ with $\eta$-sparse $S_j$, then $|\int Tf\,g|\le C\sum_j\sum_{Q\in S_j}|Q|\langle|f|\rangle_Q\langle|g|\rangle_Q\le CJ\sum_{Q\in S_{j_0}}|Q|\langle|f|\rangle_Q\langle|g|\rangle_Q$ for the best $j_0$. So the hypothesis holds with $r=s=1$, $C_{\mathrm{Sp}}=CJ$ and one $\eta$-sparse family. $Tf\in L^1_{loc}$ is automatic. Real-valued operators are covered by complexification
(for real $\vec f$ the real part of the complex convex body is the real one). The conclusion with arbitrary cubes gives the conclusion in finitely many lattices by the usual covering ($Q\subset\widetilde Q$).

---

## 2. Line by line

| step of the preprint | what it says | check |
|---|---|---|
| **Lemma 4.1** | reduction to a local bound in one lattice $\mathcal D$: for $f\in L^\infty(3Q)$, $g\in L^\infty(Q)$, $\lvert\Lambda(f,g)\rvert\lesssim\eta^{-1}C_{\mathrm{Sp}}\sum_{P\in\mathcal S_Q}\lvert P\rvert\,\lVert f\rVert_{L^r(3P)}\lVert g\rVert_{L^s(P)}$ with $\mathcal S_Q\subset\mathcal D(Q)$ sparse | correct |
| **Lemma 3.4** | randomization identity | correct |
| **Lemma 4.2** | stopping cubes that depend only on $\vec f$ | correct |
| **Proposition 4.3** | one step of the recursion for all $\vec g$ | correct |
| **Lemma 2.2(ii)** | lifting: a position $A$ that depends only on $\vec f$ | correct |
| **Theorem 4.5** | pointwise conclusion with averages over $3Q$, $Q\in\mathcal S\subset\mathcal D$ | correct; three routine omissions, Section 3 |
| **passage to Theorem A** | the family $\{3Q\}$ | correct |

### 2.1 Lemma 4.1
* $\sum_{P\in\mathcal S}|P|\|f\|_{L^r(P)}\|g\|_{L^s(P)}\le\eta^{-1}\sum_P|E_P|\inf_P\mathcal M_{r,s}(f,g)\le\eta^{-1}\int\mathcal M_{r,s}(f,g)$. Correct. The integral is finite because $\mathcal M_{r,s}(f,g)(x)\lesssim|x|^{-d(1/r+1/s)}$ at infinity and $\frac1r+\frac1s>1$.
* The existence of a $\frac12$-sparse $\mathcal S_1$ with $\int\mathcal M_{r,s}(f,g)\lesssim\sum_{P\in\mathcal S_1}|P|\|f\|_{L^r(P)}\|g\|_{L^s(P)}$ is quoted from (2.1) of Lorist–Nieraeth, Math. Z. 301 (2022). I read that statement (an equivalence with the supremum over all sparse families); it applies. *Direct proof:* pass to $3^d$ dyadic lattices; for one lattice and large $a$ take the maximal cubes of $\{\mathcal M^{\mathcal D}>a^k\}$, $k\in\mathbb Z$.
If $R\subsetneq Q$ are such cubes for $k+1$ and $k$, then $\|f\|_{L^r(R)}\|g\|_{L^s(R)}>a\,2^{-d(1/r+1/s)}\|f\|_{L^r(Q)}\|g\|_{L^s(Q)}$, so one factor increases by a large amount, and the union of these $R$ has measure at most $\frac12|Q|$. Use the best of the $3^d$ lattices.
* For $P\in\mathcal S_1$ the cubes $R\in\mathcal D$ with $\ell(P)\le\ell(R)<2\ell(P)$ that meet $P$ are at most $2^d$ cubes of one generation; they cover $P$, and $P\subset3R$. The two norm estimates (constants $6^d$, $4^d$) are correct, also the choice of $R_P$ by the largest average of $g$.
* $\sum_{P:R_P=R}|P|\le2|3R|$; correct since $E_P\subset P\subset3R$ are disjoint. Tail: for $R\supsetneq Q$, $\ell(R)=2^k\ell(Q)$, the term equals $2^{-kd(1/r+1/s-1)}|Q|\|f\|_{L^r(3Q)}\|g\|_{L^s(Q)}$; the series converges.
* Carleson constant of $\mathcal S_Q$: $\sum_{R\in\mathcal S_2,R\subset S}|R|\le2^{d+1}|3S|=2\cdot6^d|S|$, plus one for the cube $Q$. Correct. Carleson implies sparse: Lerner–Nazarov, Section 6.

### 2.2 Lemma 3.4
$m_\varepsilon=\mathbf 1_{\alpha Q}+\sum_R\varepsilon_R\mathbf 1_{\alpha R}$, $n_\varepsilon=\mathbf 1_Q-\sum_R\varepsilon_R\mathbf 1_R$, $\{\alpha R\}$ disjoint. Expanding $\Lambda(m_\varepsilon f,n_\varepsilon g)$ and using $\mathbb E\varepsilon_R=0$, $\mathbb E\varepsilon_R\varepsilon_{R'}=\delta_{RR'}$ gives $\mathbb E\Lambda(m_\varepsilon f,n_\varepsilon g)=\Lambda(f,g)-\sum_R\Lambda(\mathbf 1_{\alpha R}f,\mathbf 1_Rg)$. On $\alpha R$ $m_\varepsilon=1+\varepsilon_R$ (disjointness), on $R$ $n_\varepsilon=1-\varepsilon_R$; one of them is $0$. Correct (finite families; only these are used in Lemma 4.2). $\alpha R\subset\alpha Q$ for $R\in\mathcal D(Q)$, $\alpha\ge1$: true.

### 2.3 Lemma 4.2
Hypothesis: the local bound of Lemma 4.1. Stop at the maximal $R\in\mathcal D(Q)$ with (1) $\|\vec f\|_{L^r(3R,\mathbb C^n)}>a\|\vec f\|_{L^r(3Q,\mathbb C^n)}$ or (2) $|\Lambda(\mathbf 1_{3Q\setminus3R}\vec f,\vec g)|>b|R|\,\|\vec f\|_{L^r(3Q)}\|\vec g\|_{L^s(R)}$ for some $\vec g\in L^\infty(R,\mathbb C^n)$.
* $Q$ is not stopped ($a>1$; $\Lambda(0,\vec g)=0$). Cubes of type (1): weak type of the maximal function of $|\vec f|^r$, total measure $\le c_da^{-r}|Q|$. Correct.
* Cubes of type (2): finite subfamily, Vitali with disjoint triples and $R'\subset7R$ for the discarded cubes. Correct ($3R'\cap3R\ne\emptyset$, $\ell(R')\le\ell(R)$ gives distance of the centres at most $3\ell(R)$, so $R'\subset7R$).
* With $\vec g=\sum\vec g_R$, $\|\vec g_R\|_{L^s(R)}=1$ and $\alpha=3$ Lemma 3.4 gives $\mathbb E\Lambda(m_\varepsilon\vec f,n_\varepsilon\vec g)=\sum_R\Lambda(\mathbf 1_{3Q\setminus3R}\vec f,\vec g_R)$. Correct, because $\vec f$ lives on $3Q$ and $\vec g$ on the union of the $R$.
* *Key point.* For scalar $h\in L^\infty(3Q)$, $k\in L^\infty(Q)$ apply the local bound to $m_\varepsilon|\vec f|h$ and $n_\varepsilon|\vec g|k$. If $P\subset R$ for a selected $R$, the summand is $0$ ($3P\subset3R$). The other $P\in\mathcal D(Q)$ with a non-zero $g$-average strictly contain some selected $R$; by maximality of $R$ the cube $P$ is not stopped, so $\|\vec f\|_{L^r(3P)}\le a\|\vec f\|_{L^r(3Q)}$. The $g$-average is at most $1$ by the normalization. With $\sum_{P\in\mathcal S_Q}|P|\le\eta^{-1}|Q|$ the form
$\Lambda_0(h,k)=\Lambda(m_\varepsilon|\vec f|h,n_\varepsilon|\vec g|k)$ has norm $\le4\eta^{-1}C_{\mathrm{Sp}}a|Q|\|\vec f\|_{L^r(3Q)}$ on $L^\infty\times L^\infty$. Correct. The families $\mathcal S_Q$ depend on $h,k,\varepsilon$; this does no harm, since only the packing constant is used.
* Grothendieck's inequality with $\vec h=\vec f/|\vec f|$, $\vec k=\vec g/|\vec g|$ gives $|\Lambda(m_\varepsilon\vec f,n_\varepsilon\vec g)|\le2\|\Lambda_0\|$. Correct ($K_G^{\mathbb C}<2$, $K_G^{\mathbb R}<2$).
* Constants: $c_da^{-r}\le2^{-d-2}$ and $7^d\cdot8\eta^{-1}C_{\mathrm{Sp}}a/b=2^{-d-2}$, total $\le2^{-d-1}|Q|$. Correct ($a$ may be chosen independent of $r\ge1$).
* The final family $\mathcal F_Q$ consists of the maximal *dyadic parents* of the stopped cubes: total measure $\le2^d2^{-d-1}|Q|$. Every cube that satisfies (1) or (2) is *strictly* inside a cube of $\mathcal F_Q$, so the cubes of $\mathcal F_Q$ themselves and all cubes not inside them satisfy both estimates. Correct. This is how the preprint solves the "parent problem".

### 2.4 Proposition 4.3
* The local bound gives $|\Lambda(h,k)|\lesssim\eta^{-1}C_{\mathrm{Sp}}|S|\,\|h\|_{L^{2r}(3S)}\|k\|_{L^{2s}(S)}$: $\eta^{-1}\int_SM_rh\,M_sk$, Hölder with $\frac1{2r}+\frac1{2s}\le1$, and $\|M_rh\|_{2r}\lesssim_d\|h\|_{2r}$. Correct. Its vector-valued version follows from the Krivine–Grothendieck inequality in $L^{2r}\times L^{2s}$. Correct.
* $\mathcal P_k(Q)$ (cubes of $\mathcal F_Q$ of side $\ge2^{-k}\ell(Q)$ and the cubes of generation $k$ not contained in a cube of $\mathcal F_Q$) is a finite partition of $Q$. Correct.
* $\Lambda(\vec f,\vec g)-\sum_{R\in\mathcal P_k\cap\mathcal F_Q}\Lambda(\mathbf 1_{3R}\vec f,\mathbf 1_R\vec g)=\sum_{R\in\mathcal P_k}\Lambda(\mathbf 1_{3Q\setminus3R}\vec f,\mathbf 1_R\vec g)+\sum_{R\in\mathcal P_k\setminus\mathcal F_Q}\Lambda(\mathbf 1_{3R}\vec f,\mathbf 1_R\vec g)$. Correct. No $R\in\mathcal P_k$ is strictly inside a cube of $\mathcal F_Q$, so Lemma 4.2 applies to every term of the first sum, and Hölder gives $|Q|\|\vec g\|_{L^s(Q)}$.
* Second sum: it is $\lesssim\int\Phi_k$ with $\Phi_k\to\mathbf 1_{E_Q}|\vec f||\vec g|$ a.e., $E_Q=Q\setminus\bigcup\mathcal F_Q$; dominated convergence; $|\vec f|\le a\|\vec f\|_{L^r(3Q)}$ a.e. on $E_Q$. Correct. So the points outside the stopping cubes are treated without any weak type bound for $T$.
* $\mathcal F_Q$ depends on $\vec f$ only. This is what is needed for the pointwise statement.

### 2.5 Lemma 2.2(ii), the lifting
$U=\operatorname{span}\langle\!\langle\vec x\rangle\!\rangle_X$, $\dim U=m$, unit ball $\langle\!\langle\vec x\rangle\!\rangle_X$; $\alpha$ is the norm on $\mathcal L(\ell^2_m,U^*)$ dual to the square function norm in $X^*$; Lewis' lemma gives $T$ with $\alpha(T)=1$, $\alpha^*(T^{-1})=m$; $A$ maps the dual basis $(u_j)$ to the orthonormal basis.
* $\alpha$ is a norm: if $\alpha(S)=0$, then $Se_j$ vanishes on $\langle\!\langle\vec x\rangle\!\rangle_X$, which spans $U$. Correct. $\|(\sum|x_j'|^2)^{1/2}\|_X=\alpha(T)=1$ by duality. Correct.
* First part (used for (i)): $\sum_j\langle y'_j,y^*_j\rangle=\operatorname{tr}(T^{-1}S)\le m\,\alpha(S)\le m\cdot2\,\langle\!\langle\vec x\rangle\!\rangle_X\cdot\langle\!\langle\vec y\rangle\!\rangle_Y\,\|(\sum|y^*_j|^2)^{1/2}\|_{Y^*}$. Correct.
* Second part ($Y=\mathbb C$, $X$ $r$-convex, used for (ii)): with $\sum|y_j'|^2=1$ and $(Se_j)(u)=\overline{y'_j}\,u\cdot\vec y$ one has $\operatorname{tr}(T^{-1}S)=1$, and $\sum_jx_j'y_j'=\vec x\cdot\vec y$ makes the cross term equal to $2t|\vec x\cdot\vec y|^2$. The expansion, Bernoulli's inequality ($q=\min\{2,r\}\le2$, $a\le1$ by Cauchy–Schwarz), $q$-convexity and $m+t\le m\,\alpha(T+tS)$ are correct; $t\to0$ gives $\|\vec x\cdot\vec y\|_X\ge m^{-1/q}$. Correct. (The pairing $\langle y,y^*\rangle$ is sesquilinear here and bilinear
in the first part; harmless.)
* $A$ does not depend on $\vec y$. This is essential for (ii), where all $v\in\mathbb C^n$ are tested with one $A$. Correct.
* *Independent check for the spaces that are used* ($X=L^r(3Q)$, $Y=\mathbb C$ or $L^s(Q)$): Lemma R2 in Section 9 gives a direct proof in a few lines. Numerical check: `code_A/check_lifting.py` (real and complex, $r\in\{1,1.3,1.7,2,3,5\}$: smallest value of $m^{\max(1/r,1/2)}\|u\cdot v\|_{L^r}/(|v|\,\||u|\|_{L^r})$ found: $1.0000$, as predicted $\ge1$; for $r=s=1$ largest value of $\||u|\|_1\||w|\|_1/(m\beta)$ found: $1.13\le K_G$).

### 2.6 Theorem 4.5 and Theorem A(ii)
* $\vec a_Q=\mathbf 1_QT(\mathbf 1_{3Q}\vec f)-\sum_{R\in\mathcal F_Q}\mathbf 1_RT(\mathbf 1_{3R}\vec f)\in L^1(Q)$: the sum converges in $L^1$ since $\int_R|T(\mathbf 1_{3R}f_j)|\lesssim|R|\|f\|_\infty$. Correct.
* Testing Proposition 4.3 (for $\vec f^{\,Q}=A_Q\vec f$) with $g_j^Q=\phi\,A_Q^{-\top}v\cdot e_j$, $j\le m$, gives $|\int_Q(\vec a_Q\cdot v)\phi|\lesssim\eta^{-1}C_{\mathrm{Sp}}\,m^{\max\{1/r,1/2\}}\|\vec f\cdot v\|_{L^r(3Q)}\|\phi\|_{L^1(Q)}$. Correct: $\sum_{j\le m}f_j^Qg_j^Q=\phi\,\vec f\cdot v$ on $3Q$ because $f_j^Q=0$ on $3Q$ for $j>m$.
* $L^1$–$L^\infty$ duality and the support function $h(v)=\|\vec f\cdot v\|_{L^r(3Q)}$ give $\vec a_Q(x)\in c\,\eta^{-1}C_{\mathrm{Sp}}m^{\max}\langle\!\langle\vec f\rangle\!\rangle_{L^r(3Q)}$ a.e. Correct up to the remark (a) in Section 3.
* Iteration, covering: see (b), (c) in Section 3. $\{3Q:Q\in\mathcal S\}$ is $\frac1{2\cdot3^d}$-sparse with the sets $E_Q$. Correct.

### 2.7 Theorem 4.4 and Theorem A(i)
Lemma 2.2(ii) (first part) with $X=L^r(3Q)$, $Y=L^s(Q)$ and Proposition 4.3 give the step with the factor $2m\le2n$. The iteration is as usual; the remainder after $k$ steps is $\lesssim\sum|R|\to0$. Correct. As $A_Q$ and $\mathcal F_Q$ depend only on $\vec f$, the sparse family in (i) can be chosen independently of $\vec g$ (not stated in the preprint).

---

## 3. What is omitted in the proof (routine), and how to fill it

(a) *Theorem 4.5, null sets.* The estimate for $|\vec a_Q(x)\cdot v|$ is obtained for each fixed $v$ outside a null set that depends on $v$. Take $v$ in a countable dense subset of $\mathbb C^n$; both sides are continuous in $v$.
(b) *"Standard iteration".* Put $\mathcal F_0=\{Q\}$, $\mathcal F_{k+1}=\bigcup_{R\in\mathcal F_k}\mathcal F_R$. As $|\bigcup\mathcal F_k|\le2^{-k}|Q|$, a.e. $x\in Q$ leaves the families after finitely many steps, so $T(\mathbf 1_{3Q}\vec f)(x)\in c\sum_{R\ni x}\langle\!\langle\vec f\rangle\!\rangle_{L^r(3R)}$ with a finite sum. The sets $R\setminus\bigcup\mathcal F_R$ show that the family is $\frac12$-sparse.
(c) *"Covering argument".* Let $Q_0\in\mathcal D$ contain $\operatorname{supp}\vec f$ and let $Q_0\subset Q_1\subset\dots$ be its dyadic ancestors; their union is $\mathbb R^d$ by property (3) of a dyadic lattice. $\mathbb R^d$ is the disjoint union of $Q_0$ and of the $2^d-1$ siblings $Q'$ of $Q_{k-1}$ in $Q_k$, $k\ge1$; for each of them $\operatorname{supp}\vec f\subset Q_{k-1}\subset3Q'$. So $T(\mathbf 1_{3Q'}\vec f)=T\vec f$, and (b) can be used in $Q'$.
(d) *Trivial cases* $C_{\mathrm{Sp}}=0$ and $\vec f=0$ on $3Q$ are not mentioned.

None of these is a gap.

---

## 4. The cited theorems

| cited for | source | check |
|---|---|---|
| Krivine–Grothendieck inequality with constant $2$ | Sánchez-Pérez–Tradacete, Monatsh. Math. 188 (2019), Corollary 3.10 | read (arXiv:1708.03363): it is the pre-dual form of Krivine's theorem with the constant $K_G$. For Lebesgue spaces it follows at once from Grothendieck's inequality on $L^\infty\times L^\infty$: with $x_0=(\sum\lvert x_j\rvert^2)^{1/2}$, $y_0=(\sum\lvert y_j\rvert^2)^{1/2}$ apply it to $(h,k)\mapsto\Lambda(x_0h,y_0k)$ and $h_j=x_j/x_0$, $k_j=y_j/y_0$. Real and complex $K_G$ are smaller than $2$ |
| Lewis' lemma | Lewis 1979; Tomczak-Jaegermann, Studia Math. 66 (1980), Theorem 0.1 | standard for every norm on $\mathcal L(\ell_m^2,U^*)$, real or complex (maximize $\lvert\det\rvert$ on the unit ball, as in Lemma G of Part 1). The 1980 paper itself was not opened |
| sparse domination of $\mathcal M_{r,s}$ | Lorist–Nieraeth, Math. Z. 301 (2022), (2.1) | read (arXiv:2003.02233); direct proof in 2.1 |
| Carleson implies sparse | Lerner–Nazarov, Expo. Math. 37 (2019), Section 6 | standard |
| support functions | Rockafellar, Theorem 13.1 | standard |
| uniform sparse bound for shifts (only for Remark 4.6) | Culiuc–Di Plinio–Ou, Math. Res. Lett. 25 (2018), Theorem 1 | read (arXiv:1610.01958): absolute constant times the complexity, one sparse family for all shifts of this complexity. $T/4$ satisfies A1–A3 with complexity $2$, uniformly in $n$ |

---

## 5. Remark 4.6: sharpness of the dependence on $n$

Checked in detail; all three parts are correct.
* **Forms, linear in $n$.** $T=\sum_{j\le n}\sum_{J\in\mathcal D_{3j}}\frac4{|J|}\langle\cdot,u_J\rangle v_J$, $f_j=\sum_Ju_J$, $g_j=\sum_Jv_J$, so $\int T\vec f\cdot\vec g=n/4$, while every sparse sum of convex body products is $\lesssim\eta^{-1}$. The two facts that make it work: for the scales $8^{-j}>4|I|$ the supports of $f_j$ and $g_j$ are farther apart than $|I|$; for the smaller scales the $f_j$ are independent symmetric variables, so Khintchine's inequality applies. This bounds $C_n/\eta$ from below by $cn$. (Same mechanism as the earlier lower bound of this project for the sibling shift.)
* **Pointwise, $r\ge2$:** $C_n\gtrsim\eta\sqrt n$ from the same example.
* **Pointwise, $1\le r<2$:** $K>24/\eta$ blocks of $m=\lfloor n/K\rfloor$ coordinates at separated scales; by pigeonhole one block $k$ is almost not met by $\mathcal S$ in the range of scales $[\ell_k/4,m\ell_k]$, and there the coordinate $(k,a)$ of $T\vec f(x)$ has modulus $1$ although all averages are $\lesssim m^{-1/r}$. This gives $C_n\gtrsim_r\eta^{1+1/r}n^{1/r}$.
* **What is sharp, exactly.** In the pointwise case the lower bound is linear in $n$ ($r=1$) *for fixed $\eta$*. The preprint fixes the sparseness constant $\frac1{2\cdot3^d}$ in the upper bound, so the statement "sharp" is justified. If one asks for $\inf C'/\eta'$ over all $\eta'$ (the normalization $\gamma^{\mathrm{pw}}_n$ of the sheet), the lower bounds give only $\max(c\eta' n,c\sqrt n)$, that is $\sqrt n$; the gap between $\sqrt n$ and $n$ in this normalization is not closed by the preprint and not by Part 1.
* The shift in Remark 4.6 has $n$ scales, so it depends on $n$ (with a uniform scalar bound).

---

## 6. Comparison with Part 1

**Same idea.** Both proofs remove a random subfamily of the bad cubes so that the scalar sparse bound does not see small cubes. With $G=\{R:\varepsilon_R=-1\}$ one has $m_\varepsilon f=2f_G-f_{\text{all}}$ ($f_G$: the triples of the cubes of $G$ are removed; $f_{\text{all}}$: all triples are removed) and, for $g$ supported on the bad cubes, $n_\varepsilon g=2g\mathbf 1_{\bigcup G}$, and the identity of Lemma 3.4 becomes identity (10.2) of Part 1. The primal version in Section 5 of Part 1 (identity (5.1) and a Carleson sequence that does not depend on the bad cube) is not in the preprint. Both proofs use Lewis' lemma for the linear dependence on $n$, and the lower bound of
Part 1 (Theorem 4) is the same construction as the third part of Remark 4.6. The ideas were found independently here (the random removal is in the coordinator's sketch), but the preprint has priority for the theorem.

| | preprint, version 2 | Part 1 |
|---|---|---|
| intermediate statement | none of weak type; the randomized form is bounded directly, because the stopping rule controls the averages of $\lvert\vec f\rvert$ on all cubes above the stopping cubes | $M_{T,P}$ is of weak type $(1,1)$ (Proposition 2), uniformly in $P$; this gives the equivalences of Corollary 7 |
| localization | first Lemma 4.1 (one lattice, $\mathcal S_Q\subset\mathcal D(Q)$) | not needed; cubes $R$ are replaced by $R^*\supset3R$ |
| parent problem | the stopping family consists of the parents of the bad cubes | density rule of Lerner: every stopping cube contains a good point |
| points off the stopping cubes | $L^{2r}\times L^{2s}$ bound, partitions $\mathcal P_k$, Lebesgue differentiation | weak type of $T$ |
| scalar to vector | Grothendieck's inequality for the form $\Lambda_0$ on $L^\infty\times L^\infty$ | random signs and Paley–Zygmund (pointwise); Grothendieck only for forms |
| position for forms | depends on $\vec f$ only (better) | Lemma P of Part 1 depends on both functions |
| range | all $r<s'$, forms, commutators | $(1,1)$ only (see Section 9 for the general case) |
| lower bound | a shift that depends on $n$ | one positive operator for all $n$, and the Hilbert transform |
| other measures | Lebesgue measure; pointwise result with averages over $3Q$ | also one lattice without dilation, arbitrary atomic filtration and measure (Theorem 6) |

**What Part 1 adds to the preprint:** Proposition 2 and the characterization in Corollary 7; the pointwise theorem inside one lattice (relevant for the big Haar shifts and paraproducts of the source, whose sparse families lie in the lattice of the shift), without any condition on the measure (the parents in Lemma 4.2 cost a factor $2^d$, so the argument of the preprint uses doubling); the linear lower bound for the Hilbert transform.
**What the preprint has and Part 1 has not:** all exponents $(r,s)$, the exponent $\max\{\frac1r,\frac12\}$, a sparse family for forms that depends only on $\vec f$ (implicitly), commutators and the converse (Corollary B, Proposition 4.8).

**The class of functions.** The source treats compactly supported $f\in L^1$; the preprint and Part 1 treat $f\in L^\infty_c$. For $(1,1)$ the extension is immediate from Part 1. $T$ is of weak type $(1,1)$ on $L^\infty_c$, so it has a unique continuous linear extension to $L^1_c\to L^{1,\infty}$. If $g\in L^1_c$ and $g_k=g\mathbf 1_{\{|g|\le k\}}$, then along a subsequence $T(g_k\mathbf 1_{3P\setminus3W})\to T(g\mathbf 1_{3P\setminus3W})$ a.e. for all $W\in\mathcal D(P)$, so
$M_{T,P}\,g\le\liminf M_{T,P}\,g_k$, and Proposition 2 holds for $g$. By the remark at the end of Section 7 of Part 1, Theorems 1 and 3 hold for all $f\in L^1_c(\mathbb R^N;\mathbb F^d)$.

---

## 7. What the authors say about the use of tools

There is a section "AI disclosure statement" at the end of both versions. Product and company names are replaced by [tool] here (rule of this project). Version 2:

> "[tool], accessed through [service], was used to prototype proof strategies for the first version of this paper. More precisely, in a long initial conversation with [tool] we iteratively constructed a proof that sparse domination for commutators $[b,T]$ as in Corollary B implies convex body domination for $T$. In this proof the function $b$ played the role of the functions $m_\varepsilon$ and $n_\varepsilon$ of Lemma 3.4. After we suggested replacing the role of the function $b$ in that proof by Rademacher random variables, a rough version of the proof of Theorem 3.5 was found in collaboration with [tool]. The proof in its final form, and its extension to the non-dyadic setting, was fully developed, verified, and
> written by the authors and subsequently checked for typos and errors using [tool]. For the second version of this paper, the authors used [a newer tool]. A final polishing round was performed with [another tool]. The authors take full responsibility for all claims and arguments in the paper."

So: (1) the idea to use random signs is attributed to the authors; (2) the rough proof of the *dyadic form theorem* (Theorem 3.5) was found together with the tool; (3) for the new results of version 2, among them the pointwise Theorem A(ii), the sharp dependence on $n$ and Remark 4.6, the statement says only that a newer tool was "used", without details. The acknowledgements say that the project started from a talk of S. Pott on commutators and matrix weights.

---

## 8. Published reaction (searched on 21 December 2026, PT)

* **Journal version, review, erratum, objection:** none found (arXiv record without journal reference; web page of the second author: listed under "Preprints"; zbMATH title search and web search without result).
* **Citations.** The one citation index that could be queried lists two papers, both preprints:
  1. X. Cen, *Sharp convex body sparse bounds and quantitative matrix weighted estimates for Hilbert transforms along curves*, arXiv:2610.40820v1 (29 October 2026). It adapts Theorem 3.4 of **version 1** (the form version for arbitrary cubes) to anisotropic boxes and writes that the "abstract lifting and matrix embedding are used as cited, rather than reproved". So it relies on the result, but it is not an independent confirmation.
  2. F. Gonçalves, E. Lorist, *Sharp mixed $A_p$–$A_\infty$ estimates for sparse operators on filtered and nonhomogeneous measure spaces*, arXiv:2609.20531v1 (17 September 2026): a citation in the introduction, by a coauthor.
  I also searched the full texts of 17 other papers on matrix weights, sparse bounds and related topics posted between August and December 2026: no further citation.
* **Web.** Two public trackers of computer-assisted mathematics have entries on **version 1**. One says explicitly "Unreviewed ... none of the analysis was checked here"; the other describes the contributions and names no referee. Both are not mathematical reviews.
* **Version 2** (with the pointwise theorem) was 11 days old at the time of this check; no reaction to it was found.
* OpenAlex could not be queried (daily quota used up). MathSciNet was not available.

---

## 9. Supplement: all exponents $(r,s)$ by the method of Part 1

*Status of this section.* It was written after the preprint was read. It is not part of the frozen Part 1 and **needs its own audit**. The statement is Theorem A of the preprint (here with finitely many lattices, real or complex scalars, and with the additional information that the sparse families depend only on $f$). Purpose: a second, short and complete proof of the general form version, so that N032 does not
depend on an unrefereed text at any point. The position in Lemma R2 is the lifting lemma 2.2(ii) of the preprint for Lebesgue spaces, with a shorter proof; the rest follows Sections 4–7 and 10 of Part 1, which are cited as [P1].

**Notation** (that of Part 1): $N$ is the space dimension, $d$ the vector dimension, $D_1,\dots,D_J$ the lattices. $\langle g\rangle_{q,Q}=\big(|Q|^{-1}\int_Q|g|^q\big)^{1/q}$, $\langle g\rangle_{\infty,Q}=\operatorname{ess\,sup}_Q|g|$. $\langle\!\langle f\rangle\!\rangle_{r,Q}=\{\langle\varphi f\rangle_Q:\langle\varphi\rangle_{r',Q}\le1\}$, and $\|f,g\|_{Q}=\sup\{|v\cdot w|:v\in\langle\!\langle f\rangle\!\rangle_{r,Q},w\in\langle\!\langle g\rangle\!\rangle_{s,Q}\}$.
$c$ denotes positive constants that depend only on $N,J,r,s$; they may change from line to line.

**Hypothesis (H$_{r,s}$).** $1\le r,s<\infty$, $\frac1r+\frac1s>1$; $T:L^\infty_c(\mathbb R^N;\mathbb F)\to L^1_{loc}$ is linear, and for all $g,\psi\in L^\infty_c$ there are $\eta$-sparse families $S_j\subset D_j$ with $\big|\int(Tg)\psi\big|\le C\sum_{j\le J}\sum_{Q\in S_j}|Q|\,\langle g\rangle_{r,Q}\langle\psi\rangle_{s,Q}$.

> **Theorem R.** Assume (H$_{r,s}$). For every $d$ and $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ there are $\tfrac12\,18^{-N}$-sparse families $S'_j\subset D_j$ (depending on $T$ and $f$ only) such that
> (a) for every $g\in L^\infty_c(\mathbb R^N;\mathbb F^d)$, $\ \big|\int Tf\cdot g\big|\le c\,\frac C\eta\,d\,\sum_{j}\sum_{Q\in S'_j}|Q|\,\|f,g\|_Q$;
> (b) if $s=1$: $\ Tf(x)\in c\,\frac C\eta\,d^{\max\{\frac1r,\frac12\}}\sum_j\sum_{Q\in S'_j}\langle\!\langle f\rangle\!\rangle_{r,Q}\mathbf 1_Q(x)$ for a.e. $x$.

(It is no loss to speak of operators: by (R.1) a bilinear form on $L^\infty_c\times L^\infty_c$ with such a sparse bound is bounded on $L^p\times L^{p'}$, $1<p<\infty$, so it is $\int(Tg)\psi$ with a bounded $T:L^p\to L^p$.)

**9.1 Preparations.** Fix $p$ with $r<p<s'$. Then $1<p<\infty$ and $p'>s$. For a dyadic lattice $D$ let $M^D_qg=(M^D|g|^q)^{1/q}$; $M^D_r$ is bounded on $L^p$ and $M^D_s$ on $L^{p'}$.

(R.1) $\ \big|\int(Tg)\psi\big|\le c\frac C\eta\|g\|_p\|\psi\|_{p'}$ for $g,\psi\in L^\infty_c$. Use [P1, (4.1)] with $F=M^{D_j}_rg\,M^{D_j}_s\psi$ and Hölder's inequality.

(R.2) *If $a$ is $\Lambda$-Carleson in $D$, $h\in L^r$, $|F_0|<\infty$, $t>0$, then* $\displaystyle\sum_{Q\in D:\langle h\rangle_{r,Q}\le t}a_Q|Q|\,\langle h\rangle_{r,Q}\,\langle\mathbf 1_{F_0}\rangle_Q^{1/s}\le c\,\Lambda\,t^{1-\frac rp}\,\|h\|_r^{\frac rp}\,|F_0|^{\frac1{p'}}.$
By [P1, (4.1)] with $F=\min(M^D_rh,t)\,(M^D\mathbf 1_{F_0})^{1/s}$ the sum is at most $\Lambda\|\min(M^D_rh,t)\|_p\|(M^D\mathbf 1_{F_0})^{1/s}\|_{p'}$. Here $\|\min(M_r^Dh,t)\|_p^p\le\int_0^tp\sigma^{p-1}\frac{\|h\|_r^r}{\sigma^r}d\sigma=\frac p{p-r}t^{p-r}\|h\|_r^r$, and $\|(M^D\mathbf 1_{F_0})^{1/s}\|_{p'}=\|M^D\mathbf 1_{F_0}\|_{p'/s}^{1/s}\le c\,|F_0|^{1/p'}$ since $p'/s>1$.

**9.2 Weak type.** For a cube $P$ and $u\in L^\infty_c(\mathbb R^N;\mathbb F^n)$ let $M_{T,P}\,u(x)=\sup_{x\in W\in\mathcal D(P)}\big\langle|T(u\mathbf 1_{3P\setminus3W})|\big\rangle_{s',W}$, $x\in P$ (Euclidean norm inside).

**Lemma R1.** With $K_1=c\,C/\eta$, independent of $n$: $\ |\{|Tu|>\lambda\}|\le\big(\frac{K_1}\lambda\big)^r\int|u|^r$ and $|\{x\in P:M_{T,P}\,u(x)>\lambda\}|\le\big(\frac{K_1}\lambda\big)^r\int_{3P}|u|^r$ for all $\lambda>0$ and all cubes $P$.

*Proof. (1) $n=1$, the operator $T$.* Let $u=g$, $\|g\|_r>0$, $F\subset\{|Tg|>\lambda\}$ bounded, $|F|>0$; $t=(2J/|F|)^{1/r}\|g\|_r$, $\Omega=\bigcup_j\{M^{D_j}_rg>t\}$, so $|\Omega|\le J\|g\|_r^r/t^r=\frac12|F|$; $F'=F\setminus\Omega$, $\psi=\mathbf 1_{F'}\overline{Tg}/|Tg|$. In (H$_{r,s}$) only cubes $Q\not\subset\Omega$ contribute, and for them $\langle g\rangle_{r,Q}\le t$. By (R.2) with $\Lambda=1/\eta$
$$\tfrac12\lambda|F|\le\int(Tg)\psi\le c\,\tfrac C\eta\,t^{1-\frac rp}\|g\|_r^{\frac rp}|F|^{\frac1{p'}}=c\,\tfrac C\eta\,\|g\|_r\,|F|^{-\frac1r+\frac1p+1-\frac1p},$$
that is $\lambda|F|^{1/r}\le c\frac C\eta\|g\|_r$.

*(2) $n=1$, the operator $M_{T,P}$.* Let $g=0$ outside $3P$. As in [P1, Section 5, Step 1] it is enough to bound $|F_0|$, $F_0=\bigcup_{k\le m}W_k$, for finitely many $W_k\in\mathcal D(P)$ with disjoint triples and $\langle T(g\mathbf 1_{(3W_k)^c})\rangle_{s',W_k}>\lambda$. Let $t=(2J/|F_0|)^{1/r}\|g\|_r$, $\Omega=\bigcup_j\{M_r^{D_j}g>t\}$, $|\Omega|\le\frac12|F_0|$, $\mathcal K=\{k:W_k\not\subset\Omega\}$, so
$\sum_{k\in\mathcal K}|W_k|\ge\frac12|F_0|$. By duality (truncate if the norm is infinite) there are bounded $\psi_k$, supported in $W_k$, with $\langle\psi_k\rangle_{s,W_k}\le1$ and $\int T(g\mathbf 1_{(3W_k)^c})\psi_k\ge\lambda|W_k|$ (for $s=1$ take the $\psi_k$ of [P1, 10.1]). With $g_G$, $\psi_G$, $G\subset\mathcal K$, as in [P1, 10.1], identity [P1, (10.2)] gives
$\frac12\lambda|F_0|\le5\max_G|\int(Tg_G)\psi_G|$. Let $R$ be a cube of the families in (H$_{r,s}$) for $(g_G,\psi_G)$ with a non-zero product. As in [P1, 10.1], every $W_k$, $k\in G$, that meets $R$ lies in $3R\subset R^*$, there is at least one, and so $\langle g\rangle_{r,R^*}\le t$. Moreover $\int_R|\psi_G|^s\le\sum_{k\in G,W_k\cap R\ne\emptyset}|W_k|\le|R^*\cap F_0|$. Hence
$|R|\langle g_G\rangle_{r,R}\langle\psi_G\rangle_{s,R}\le c\,|R^*|\langle g\rangle_{r,R^*}\langle\mathbf 1_{F_0}\rangle_{R^*}^{1/s}$. The multiplicities of $R\mapsto R^*$ form Carleson sequences with constant $18^NJ/\eta$ [P1, Section 5, Step 4]. By (R.2) $\frac12\lambda|F_0|\le c\frac C\eta t^{1-\frac rp}\|g\|_r^{\frac rp}|F_0|^{\frac1{p'}}=c\frac C\eta\|g\|_r|F_0|^{1-\frac1r}$.

*(3) General $n$.* Let $\varepsilon$ be random signs. By Khintchine's inequality there are $0<a_q\le b_q<\infty$ with $a_q|v|\le(\mathbb E|\varepsilon\cdot v|^q)^{1/q}\le b_q|v|$ for all $n$, $v\in\mathbb F^n$. For $T$ repeat the proof of [P1, Lemma F]: $\frac3{16}|A|\le\mathbb E|\{x\in A:|\varepsilon\cdot Tu|>\frac\lambda2\}|\le(\frac{2K_1}\lambda)^r\int\mathbb E|\varepsilon\cdot u|^r\le(\frac{2b_rK_1}\lambda)^r\int|u|^r$; enlarge the constant $c$ in $K_1$. For $M_{T,P}$ and $s=1$ the proof of
[P1, Lemma F] applies in the same way. Let $s>1$. $\{M_{T,P}\,u>\lambda\}$ is the disjoint union of the maximal $W\in\mathcal D(P)$ with $\langle|v_W|\rangle_{s',W}>\lambda$, $v_W=T(u\mathbf 1_{3P\setminus3W})$. Choose $A\subset W$ on which $v_W$ is bounded, with $I:=|W|^{-1}\int_A|v_W|^{s'}>\lambda^{s'}$, and let $X=|W|^{-1}\int_A|\varepsilon\cdot v_W|^{s'}$. Then $\mathbb EX\ge a_{s'}^{s'}I$ and, by Minkowski's inequality, $(\mathbb EX^2)^{1/2}\le b_{2s'}^{s'}I$. By Paley–Zygmund
$\mathbb P(X>\frac12\mathbb EX)\ge\frac14(a_{s'}/b_{2s'})^{2s'}=:\rho>0$. On this event $\langle\varepsilon\cdot v_W\rangle_{s',W}>c_1\lambda$, $c_1=2^{-1/s'}a_{s'}$, so $W\subset\{M_{T,P}(\varepsilon\cdot u)>c_1\lambda\}$. Summing over $W$ and using (2) for the scalar functions $\varepsilon\cdot u$, $\ \rho\sum_W|W|\le\mathbb E|\{M_{T,P}(\varepsilon\cdot u)>c_1\lambda\}|\le(\frac{K_1}{c_1\lambda})^r\int_{3P}\mathbb E|\varepsilon\cdot u|^r\le(\frac{b_rK_1}{c_1\lambda})^r\int_{3P}|u|^r$. $\square$

**9.3 The position.**

**Lemma R2.** Let $(Y,\nu)$ be a probability space, $1\le r<\infty$, and $u_0\in L^r(Y;\mathbb F^n)$ such that $\theta\cdot u_0$ is not a.e. zero for any $\theta\ne0$. There is an invertible matrix $A$ such that $u=Au_0$ satisfies
$$\int|u|^r\,d\nu=1,\qquad n\int_{\{u\ne0\}}|u|^{r-2}\,u\,\overline u^{\,\mathsf T}\,d\nu=I_n.\tag{R.3}$$
Consequently: ($\alpha$) $|\omega|\le n^{\max\{\frac1r,\frac12\}}\|\omega\cdot u\|_{L^r(\nu)}$ for all $\omega\in\mathbb F^n$. ($\beta$) Let $(Y',\nu')$ be a probability space, $1\le s<\infty$, $w\in L^s(Y';\mathbb F^n)$ and $\beta=\sup\{|\int\varphi u\,d\nu\cdot\int\psi w\,d\nu'|:\|\varphi\|_{r'}\le1,\|\psi\|_{s'}\le1\}$. Then $\||w|\|_{L^s(\nu')}\le K_G\,n\,\beta$.

*Proof.* $\Phi(B)=\||Bu_0|\|_{L^r}$ is a norm on the space of matrices. Let $A$ maximize $|\det|$ on $\{\Phi\le1\}$; it is invertible and $\Phi(A)=1$. Let $C$ be a matrix and $t\in\mathbb R$ small. By homogeneity
$$|\det(I+tC)|=\frac{|\det((I+tC)A)|}{|\det A|}\le\Phi((I+tC)A)^n=\Big(\int|u+tCu|^r\,d\nu\Big)^{n/r}.$$
The left side is $1+t\operatorname{Re}\operatorname{tr}C+O(t^2)$. On $\{u\ne0\}$ the function $t\mapsto|u+tCu|^r$ has at $t=0$ the derivative $r|u|^{r-2}\operatorname{Re}(\overline u^{\,\mathsf T}Cu)$, on $\{u=0\}$ it is $0$, and its difference quotients are bounded by $c_C|u|^r$. So the right side is $1+tn\int|u|^{r-2}\operatorname{Re}(\overline u^{\,\mathsf T}Cu)\,d\nu+o(t)$. As $t$ may be positive or negative, $\operatorname{Re}\operatorname{tr}C=\operatorname{Re}\operatorname{tr}\big(C\,n\int|u|^{r-2}u\,\overline u^{\,\mathsf T}\big)$ for
every $C$. This is (R.3).
($\alpha$) By (R.3) $|\omega|^2=n\int|u|^{r-2}|\omega\cdot u|^2\,d\nu$. If $r\le2$, use $|\omega\cdot u|^2\le(|\omega||u|)^{2-r}|\omega\cdot u|^r$: $|\omega|^r\le n\|\omega\cdot u\|_r^r$. If $r\ge2$, Hölder's inequality with exponents $\frac r{r-2},\frac r2$ gives $|\omega|^2\le n\|\omega\cdot u\|_r^2$.
($\beta$) Let $w\ne0$. Put $k=\||w|\|_s^{1-s}|w|^{s-2}\overline w$ on $\{w\ne0\}$, $h=|u|^{r-2}\overline u$ on $\{u\ne0\}$, and $0$ elsewhere. Then $\||k|\|_{s'}\le1$, $\int w\cdot k\,d\nu'=\||w|\|_s$, $\||h|\|_{r'}\le1$. By (R.3), for $y'\in Y'$,
$$w(y')\cdot k(y')=n\int|u(y)|^{r-2}\,(w(y')\cdot u(y))\,(\overline{u(y)}\cdot k(y'))\,d\nu(y)=n\sum_{j=1}^n\int h_j(y)\,k_j(y')\,u(y)\cdot w(y')\,d\nu(y).$$
Integrate: $\||w|\|_s=n\sum_{j}B(h_j,k_j)$ with $B(\varphi,\psi)=\int\varphi u\,d\nu\cdot\int\psi w\,d\nu'$. The form $(\varphi,\psi)\mapsto B(|h|\varphi,|k|\psi)$ on $L^\infty(\nu)\times L^\infty(\nu')$ has norm at most $\beta$. Grothendieck's inequality for the functions $h_j/|h|$ and $k_j/|k|$, whose square functions are at most $1$, gives $|\sum_jB(h_j,k_j)|\le K_G\beta$. $\square$

**9.4 One step.** Let $f\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ and let $P$ be a cube. Let $\mathcal N=\{\theta\in\mathbb F^d:\theta\cdot f=0\text{ a.e. on }3P\}$, $Z$ a complement of $\mathcal N$, $n=\dim Z$, and $E_f=\{v:\theta\cdot v=0\ \forall\theta\in\mathcal N\}$. As $T(0)=0$, $f\in E_f$ a.e. on $3P$ and $T(f\mathbf 1_B)\in E_f$ a.e. for measurable $B\subset3P$. If $n=0$ put $\mathrm{ch}(P)=\emptyset$. Let $n\ge1$. By Lemma R2 on $3P$ (normalized measure) there is a basis $\zeta_1,\dots,\zeta_n$ of $Z$ such that
$u=(\zeta_1\cdot f,\dots,\zeta_n\cdot f)$ satisfies (R.3). Let $K=K_1(2^{N+3}3^N)^{1/r}$ and
$$\mathcal E=\{x\in P:|T(u\mathbf 1_{3P})|>K\}\cup\{x\in P:M_{T,P}\,u>K\},\qquad|\mathcal E|\le2\Big(\frac{K_1}K\Big)^r3^N|P|=2^{-N-2}|P|$$
by Lemma R1. Let $\mathrm{ch}(P)$ be the family of [P1, Lemma D0]; it depends only on $f$ and $P$. Let $V=T(f\mathbf 1_{3P})-\sum_{W\in\mathrm{ch}(P)}\mathbf 1_WT(f\mathbf 1_{3W})$ on $P$, and $V_u=(\zeta_i\cdot V)_{i\le n}$, the same expression for $u$. Then $|V_u|\le K$ a.e. on $P\setminus\bigcup\mathrm{ch}(P)$, and $\langle|V_u|\rangle_{s',W}\le K$ for $W\in\mathrm{ch}(P)$, because $V_u=T(u\mathbf 1_{3P\setminus3W})$ on $W$ and $W$ contains a point where $M_{T,P}\,u\le K$. Therefore
$$\langle|V_u|\rangle_{s',P}\le K.\tag{R.4}$$
*Forms.* Since $Z\oplus\mathcal N=\mathbb F^d$, there are $\zeta^*_1,\dots,\zeta^*_n\in E_f$ with $\zeta_i\cdot\zeta_l^*=\delta_{il}$, and $v=\sum_i(\zeta_i\cdot v)\zeta_i^*$ for $v\in E_f$. For $g\in L^\infty_c(\mathbb R^N;\mathbb F^d)$ let $w=(\zeta_i^*\cdot g)_{i\le n}$. Then $v\cdot g=(\zeta_i\cdot v)_i\cdot w$ for $v\in E_f$; so $V\cdot g=V_u\cdot w$ a.e. on $P$, and $\langle\varphi f\rangle_{3P}\cdot\langle\psi g\rangle_P=\langle\varphi u\rangle_{3P}\cdot\langle\psi w\rangle_P$. With
$\beta_P=\sup\{|\langle\varphi f\rangle_{3P}\cdot\langle\psi g\rangle_P|:\langle\varphi\rangle_{r',3P}\le1,\langle\psi\rangle_{s',P}\le1\}$ Lemma R2 ($\beta$), (R.4) and Hölder's inequality give
$$\Big|\int_PT(f\mathbf 1_{3P})\cdot g-\sum_{W\in\mathrm{ch}(P)}\int_WT(f\mathbf 1_{3W})\cdot g\Big|=\Big|\int_PV_u\cdot w\Big|\le|P|\,K\,\langle|w|\rangle_{s,P}\le K\,K_G\,d\,\beta_P\,|P|.\tag{R.5}$$
*Pointwise, $s=1$.* Now $|V_u|\le K$ a.e. on $P$. For $\theta=\sum\omega_i\zeta_i+\nu$, $\nu\in\mathcal N$, Lemma R2 ($\alpha$) gives $|\theta\cdot V|=|\omega\cdot V_u|\le K|\omega|\le Kn^{\max\{1/r,1/2\}}\langle\theta\cdot f\rangle_{r,3P}$ a.e. on $P$, simultaneously for all $\theta$. The support function of $\langle\!\langle f\rangle\!\rangle_{r,3P}$ is $\theta\mapsto\langle\theta\cdot f\rangle_{r,3P}$, so (as in [P1, Lemma A])
$$V(x)\in K\,d^{\max\{\frac1r,\frac12\}}\,\langle\!\langle f\rangle\!\rangle_{r,3P}\qquad\text{for a.e. }x\in P.\tag{R.6}$$

**9.5 Conclusion.** (b) follows from (R.6) by [P1, Section 7] word for word; the only change is $\langle\!\langle f\rangle\!\rangle_{r,3P}\subset\big(\frac{|P^*|}{|3P|}\big)^{1/r}\langle\!\langle f\rangle\!\rangle_{r,P^*}\subset6^{N/r}\langle\!\langle f\rangle\!\rangle_{r,P^*}$ (extend $\varphi$ by $0$). (a) follows from (R.5) as in [P1, 10.3]: by (R.1) for the coordinates $\int_W|T(f\mathbf 1_{3W})\cdot g|\le c_0|W|$ with $c_0$ independent of $W$, so the remainder after $k$ steps is at most $c_0|\Omega_k|\to0$;
use the partition $\mathcal R$, of which only finitely many cubes meet $\operatorname{supp}g$; and $|P|\beta_P\le6^{N/r}18^{N/s}|P^*|\,\|f,g\|_{P^*}$, with at most $2\cdot18^N$ cubes $P$ for one $P^*\in D_j$. The families $\mathcal F$, and so $S'_j$, do not depend on $g$. $\square$

*Consequence for Part 1.* For $r=s=1$ Theorem R shows that the families in Theorem 5 (b) of Part 1 can be chosen independently of $g$, and Lemma R2 ($\beta$) replaces Lemma P there by a shorter argument.

---

## 10. What this means for the sheet (proposal)

* The pointwise question of the source and the question about the dependence on $d$ (for fixed sparseness) are answered. Priority and credit: Laukkarinen–Lorist (version 2). The proof of the preprint was checked here line by line and is correct; an independent proof of the $(1,1)$ case is in `constructor_A.md`, and Section 9 proves the general case.
* What stays open: the pointwise constant in the normalization $\inf C'/\eta'$ (between $\sqrt d$ and $d$).
* *Remark on this open point (heuristic, no claim).* Take the dyadic model (finite tree, top cube $P$) and replace families by Carleson sequences. By the minimax theorem the smallest $\Lambda$ for which $Tf(x)\in\sum_Qa_Q\langle\!\langle f\rangle\!\rangle_Q\mathbf 1_Q(x)$ holds with some $\Lambda$-Carleson sequence $(a_Q)$ is
  $\sup_g\int Tf\cdot g\,\big/\int\sup_{Q\ni x}p_Q\,dx$, where $p_Q$ is the average of $|f(y)\cdot g(z)|$ over $(y,z)\in Q\times Q$. In the examples that I tried (spikes at separated scales, random signs, mixtures of both) the quotient is $O(\sqrt d)$. If $\|T\|_{2\to2}\le1$ and $|f(y)\cdot g(z)|\le Cp_P$ on $P\times P$, the quotient is at most $C\sqrt d$, because $|\operatorname{tr}(TK)|\le\|T\|\sqrt{\operatorname{rank}K}\,\|K\|_{HS}$ for the
  operator $K$ with kernel $f(y)\cdot g(z)$. What is missing is the case of kernels with heavy tails away from the diagonal. So $\sqrt d$ may be the truth, but this is not proved.
* Proposed text for the item "Claimed solution":

```latex
\item \emph{Solution.} Laukkarinen and Lorist \cite{LL} (version~2, 10~December 2026, preprint): if a bilinear form has an $(r,s)$-sparse
bound, $1/r+1/s>1$, then its $\C^d$-valued extension has a convex body $(r,s)$-sparse bound with constant $\lesssim d\,\eta^{-1}C_{\mathrm{Sp}}$; if
$s=1$ and the form is $\int Tf\cdot g$, then $T$ has pointwise convex body domination with constant
$\lesssim d^{\max\{1/r,1/2\}}\eta^{-1}C_{\mathrm{Sp}}$. Both powers of $d$ are sharp for fixed sparseness constants. The paper discloses the use of
an AI tool for prototyping the proof of its first version. The proof of version~2 was checked line by line in this project; a proof of the
case $r=s=1$ that was found independently is given below. The paper is not yet refereed.
```

---

**Times.** Preprint opened Mon Dec 21, 2026, 20:10 PT; Sections 0–8 written 20:26; Sections 9–10 were added until 20:53.
**Weakest points of this check.** The original texts of Lewis (1979), Tomczak-Jaegermann (1980), Lerner–Nazarov and Rockafellar were not opened (standard facts; Lewis' lemma is proved in Part 1, Lemma G, and here in Lemma R2 for the spaces that are used). Corollary B and Proposition 4.8 (commutators) were read but not checked in the same detail, since they are not needed for N032. Section 9 is new text and has not been audited.
