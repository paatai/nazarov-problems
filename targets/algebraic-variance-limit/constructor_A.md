Curated by Paata Ivanisvili

# N094, eleventh pass, rank 2: the variance limit on real algebraic manifolds (Constructor A)

**STATUS: PROVED** — all four parts (a), (b), (c), (d) of Theorem V$_X$; no missing lemma.

*Summary.*
- **(c), the fallback.** For Kostlan's hypersurfaces of $\mathbb{RP}^m$, $m\ge2$, along **all** degrees $n$:
$\lim_n n^{-m/2}\operatorname{Var}N_{\mathbb{RP}^m}(f_n)=\operatorname{vol}(\mathbb{RP}^m)\,\sigma^2_{BF}(m)=\tfrac12|\mathbb S^m|\sigma^2_{BF}(m)$ (Theorem C). The proof runs §§3–9 of the verified Kostlan file [KVL] directly on $\mathbb{RP}^m$. The jump weight of the $\mathbb{RP}^m$ count is bounded by $1$, and on the good event it equals $\mathsf j_R$ (factor $1$ instead of $2$). As a by-product, the number of self-antipodal components of $Z(f_n)\subset\mathbb S^m$ has variance $o(n^{m/2})$ (Corollary C.1), which is exactly the condition in the sheet's "What remains". The planner's claims check out (§3.4). For even $n$ and $m\ge3$ the relation $N=2N'-N_{self}$ has a random defect, but its variance is $o(n^{m/2})$ (Corollary C.2).
- **(a), general $(X,L,h)$.** $\lim_dd^{-m/2}\operatorname{Var}N_d=\operatorname{vol}_{\mathbf g}(\mathbb RX)\,\sigma^2_{BF}(m)$, with $\mathbf g=\pi g_\omega$. The proof has five steps:
  - [AV] Theorem P, rewritten as an integral over pairs of base points with a frame-free jump weight $\mathbf j_x$ (weight $1$; this handles a non-trivial $\mathbb RL^d$) (Prop. 4.2);
  - a reduction to $\int I_d\,dV_{\mathbf g}$ with $\sup_{p,d}|I_d(p)|<\infty$, from [AV] Prop. 5.1 and Lemma 7.4 and the exponential decay (I4) $=$ [MM15, Thm 0.1] (Lemma 4.3);
  - localisation on $\mathbb RX$ with factor $1$, where the good event uses only $B(p,R)$ (Lemma 5.2$_X$, Remark 5.3);
  - Palm convergence at a fixed base point, from the near-diagonal expansion (I3) $=$ [DLM06, Thm 4.18′] through explicit chart transitions (§8, Prop. 4.4);
  - dominated convergence in $p$, used in place of uniform convergence.
- **(b), nodal domains.** The same limit, by [AV] Cor. D ($|\Omega_d-N_d|\le b_1(\mathbb RX;\mathbb Z/2)$) and Minkowski.
- **(d), the double cover.** $\lim d^{-m/2}\operatorname{Var}\tilde N_d=4\operatorname{vol}_{\mathbf g}(\mathbb RX)\sigma^2_{BF}(m)$, and the number of components with connected preimage has variance $o(d^{m/2})$. For $X=\mathbb CP^m$ this recovers N094 item (6) and Corollary C.1.
- **Literature: NEW AS FAR AS WE CAN TELL** (§11). The case $m=1$ (real zeros on curves) is known.
- No numerics were run; none are needed.

---

## 0. Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| C1 | Theorem C: $n^{-m/2}\operatorname{Var}N'_n\to\frac12\lvert\mathbb S^m\rvert\sigma^2_{BF}(m)$ for Kostlan on $\mathbb{RP}^m$, all $m\ge2$, all $n$ | §3 | [proved] |
| C2 | Corollary C.1: $n^{-m/2}\operatorname{Var}N_{self}(f_n)\to0$ | §3.3 | [proved] |
| C3 | Corollary C.2: $n^{-m/2}\lvert\operatorname{Var}N(f_n)-4\operatorname{Var}N'_n\rvert\to0$ | §3.3 | [proved] |
| C4 | Corollary C.3: same limit for the nodal domains of $\mathbb{RP}^m$ | §3.3 | [proved] |
| C5 | Lemma 3.1′, Prop. 3.1′, Cor. 3.2′: BV identity, signed two-point formula and reduction for $N'$ and $N_{self}$ on $\mathbb{RP}^m$ | §3.1 | [proved] |
| C6 | Lemma 5.2′: on the good event, the jump of $N'$ is $\mathsf j_R$ (factor $1$) and the jump of $N_{self}$ is $0$ | §3.2 | [proved] |
| C7 | Lemma 4.1 and Prop. 4.2: frame-free jump weight; signed two-point formula over base points, weight $1$, $\lvert\varpi_t\rvert\le\hat Kp_t$ | §4 | [proved] |
| C8 | Lemma 4.3: $d^{-m/2}\operatorname{Var}N_d=\int I_d\,dV_{\mathbf g}$; domination uniform in $p$ and $d$; localisation in $q$ via (I4) | §4 | [proved] |
| C9 | Lemma 5.2$_X$: localisation on $\mathbb RX$ with factor $1$; Remark 5.3: the good event uses only $B(p,R)$ and Severo's uniqueness for the limit field | §5 | [proved] |
| C10 | Lemma 6.1$_X$: under the two-point conditioning, a.s. $X^c\in\Delta_{reg}$ with $C_0=\{p\}$, $X^{t,c}\in\Delta_{reg}$ with $C_0=\{q\}$, and the zero sets are transverse to the spheres around $p$ and $q$ | §6 | [proved] |
| C11 | Lemmas 8.0, 8.1$_X$, 8.2$_X$: chart transitions; frames and kernels at two nearby points; Palm local fields converge to the conditioned Bargmann–Fock pair | §8 | [proved] |
| C12 | Prop. 4.4: $\Psi_d(p,E_pu)\to\Psi_\infty(u)$ at every fixed $p$ | §9 | [proved] |
| C13 | Theorem V$_X$(a) | §4 | [proved] |
| C14 | Theorem V$_X$(b) | §10.1 | [proved] |
| C15 | Theorem V$_X$(d), with $\operatorname{Var}N^{conn}_d=o(d^{m/2})$ (Lemmas 10.1, 10.2) | §10.2 | [proved] |

*Not claimed:* a central limit theorem; convergence of the Palm expectations uniformly in $p$ (not needed); effective constants or rates.
*Literature verdict (not a mathematical claim):* NEW AS FAR AS WE CAN TELL, with the searches listed in §11.

---

## 1. Statements

**Setting.** As in N094 item (5) and N095 item (15). $X$ is a smooth real projective manifold of complex dimension $m\ge2$ with $\mathbb RX\ne\emptyset$; $(L,h)$ is a real Hermitian holomorphic line bundle with positive curvature; $\mathbf g=\pi g_\omega$ with $\omega=\frac i{2\pi}R^h$, which is the metric $g=\frac i2R^h(\cdot,J\cdot)$ of `targets/algebraic-variance/constructor_A.md` (cited as [AV]); $s_d$ is the standard Gaussian vector of $\mathbb RH^0(X,L^d)$; $N_d:=b_0(Z(s_d)\cap\mathbb RX)$. $\sigma^2_{BF}(m)>0$ is the constant of [BMM24, Thm 1.2] as normalised in N094 item (6), identified with McAuley's integral in [KVL] §9.3. Without loss of generality $X$ is connected: if $X=X_1\sqcup X_2$, then $s_d$ splits into independent sections on $X_1$ and $X_2$, so $N_d$, its variance and $\operatorname{vol}_{\mathbf g}(\mathbb RX)$ all add. $\mathbb RX$ may be disconnected.

**Theorem V$_X$.**
- (a) $\lim_{d\to\infty}d^{-m/2}\operatorname{Var}N_d=\operatorname{vol}_{\mathbf g}(\mathbb RX)\,\sigma^2_{BF}(m)$.
- (b) The same limit holds for $\Omega_d:=b_0(\mathbb RX\setminus Z(s_d))$.
- (d) Let $\tilde X\to\mathbb RX$ be the double cover by the unit vectors $e$ of $\mathbb RL$, and $\tilde N_d$ the number of components of the zero set of $\tilde f_d(e):=h^d(s_d,e^{\otimes d})$ on $\tilde X$. Then $\lim_d d^{-m/2}\operatorname{Var}\tilde N_d=4\operatorname{vol}_{\mathbf g}(\mathbb RX)\,\sigma^2_{BF}(m)$. Moreover the number $N^{conn}_d$ of components of $Z(s_d)\cap\mathbb RX$ whose preimage in $\tilde X$ is connected satisfies $\operatorname{Var}N^{conn}_d=o(d^{m/2})$; note $\tilde N_d=2N_d-N^{conn}_d$.

**Theorem C (part (c): Kostlan on $\mathbb{RP}^m$, all degrees).** Let $f_n$ be Kostlan's ensemble of degree $n$, $m\ge2$, and $N'_n$ the number of components of $Z(f_n)/\pm$ in $\mathbb{RP}^m$ (this is $N_d$ for $X=\mathbb CP^m$, $L=\mathcal O(1)$, $d=n$). Then
$$\lim_{n\to\infty}n^{-m/2}\operatorname{Var}N'_n=\operatorname{vol}(\mathbb{RP}^m)\,\sigma^2_{BF}(m)=\tfrac12|\mathbb S^m|\,\sigma^2_{BF}(m)$$
along all $n$. Here $\operatorname{vol}$ is for $\mathbf g$, the quotient of the round metric of the unit sphere.

**Corollary C.1.** Let $N_{self}(f_n)$ be the number of components $C$ of $Z(f_n)\subset\mathbb S^m$ with $-C=C$. Then $n^{-m/2}\operatorname{Var}N_{self}(f_n)\to0$. (For $n$ odd $N_{self}\equiv1$, and for $m=2$, $n$ even, $N_{self}\equiv0$ [KVL, Prop. C]; the content is $m\ge3$, $n$ even.)

**Corollary C.2.** $n^{-m/2}\big|\operatorname{Var}N(f_n)-4\operatorname{Var}N'_n\big|\to0$, where $N(f_n)=b_0(Z(f_n))$ on $\mathbb S^m$.

**Corollary C.3.** The number $\Omega'_n$ of components of $\mathbb{RP}^m\setminus Z(f_n)$ satisfies $\Omega'_n=N'_n+1-\mathbf 1\{n\text{ odd}\}$ a.s. ([AV] §10, K1), so it has the same limit.

---

## 2. Inputs, with their exact hypotheses

### 2.1 The verified Kostlan limit file [KVL] = `targets/kostlan-variance-limit/constructor_A.md` (v2.1; audit `targets/kostlan-variance-limit/AUDIT.md`, verified, fixes F1–F3 applied)
Notation and facts of [KVL] §2.1 (= [KV] §2): $\mathbf M=\mathbb S^m(\sqrt n)$, $K(x,y)=\cos^n(d(x,y)/\sqrt n)$, $Y(p)$ with $\langle Y(p),Y(q)\rangle=K(p,q)$, $|Y(p)|=1$ (F1); $f_\xi=\langle\xi,Y\rangle$; $U_\xi(p)$, $C_0(\xi)$, $L_p$, $H_\xi(p)$; $\Delta$, $\Delta_{reg}=\{\xi\in\Delta:C_0(\xi)=\{\pm p\},\ H_\xi(p)$ non-degenerate$\}$; $X^t=tX+\bar t\tilde X$, $\gamma_t$; $\Sigma_t$; F3 (parity), F5 (rotation invariance), [KV] Lemma 3.1(b), (★), Lemmas 3.4′, 3.5′, 3.5′.E, 3.5′.G, KV-B, Lemma 5.1, Prop. 5.2 ($p_t$), Lemmas 5.3′, 5.4′, 6.2–6.4, §7.

Used from [KVL] itself: Definition 3.0, Proposition 3.1, Corollary 3.2 (as templates); §4 entire (Definitions 4.1, 4.3, 4.5; Lemmas 4.0, 4.2, 4.4, 4.6); Lemma 5.2 (sphere); Lemma 5.3 (McAuley's derivative); §6 (Lemma 6.1, the BF Palm pair, Lemma 6.2); §7 (Lemmas 7.1–7.3, Prop. 7.4); §8 (Lemmas 8.1–8.2); §9.

### 2.2 The verified algebraic-variance file [AV] = `targets/algebraic-variance/constructor_A.md` (v2.1; audit `targets/algebraic-variance/AUDIT.md`, verified)
Notation [AV] §1: $\omega=\frac i2R^L$, $g=\omega(\cdot,J\cdot)$ (so $g=\mathbf g$), $g_d=dg$, $\rho_d$, $dV_d=d^{m/2}dV_g$; $\mathbb RH^0$ with the $L^2$ product, orthonormal basis $(S_j)$, $s_\xi=\sum\xi_jS_j$; $N(\xi)=b_0(Z(s_\xi)\cap\mathbb RX)$; $E_d$, $c_d=(d/\pi)^{m/2}$, $\hat K$; the parallel-frame fact (real unit frames of $\mathbb RL^d$ are parallel along $\mathbb RX$, unique up to a constant sign on connected sets); $E_x(u)=\exp_x(u/\sqrt d)$ in a $g$-orthonormal frame $O_x$ of $T_x\mathbb RX$; the real normal frame $\zeta_x$ with $\zeta_x(x)=\zeta^0_x$; $[s]_x(u)=c_d^{-1}\langle s(E_xu),\zeta_x(E_xu)\rangle_{h^d}$, $F_x=[s_d]_x$, $k_{d,x}$; $\tilde U$, $A_x$, $B$, $C$, $\hat S$, $\hat\sigma_i$.
- (I1) [Let19, Prop. 2.6]: $\mathbb E[s_d(x)\otimes s_d(y)^*]=E_d(x,y)$.
- (I2) [Let19, §3.1]: real normal charts and real normal trivialisations on $B(x,2R_X)$, $2R_X<\iota_X$ (injectivity radius of $(X,g)$).
- (I3) [DLM06, Thm 4.18′] (arXiv:math/0404494v2, "Theorem 3.18′"), in the form [Let19, Thm 3.5] (a weak form of [MM07, Thm 4.2.1] with $\mathcal F_1=0$). Hypotheses: $X$ compact Kähler, $(L,h)$ positive, $g$ the metric of $\omega$. Conclusion: the near-diagonal expansion of $E_d$ in real normal trivialisations at $x$, with all constants independent of $x$. Exact display: [AV] §2 (I3).
- (I4) [MM15, Thm 0.1], holomorphic case (Theorem 3.1 of arXiv:1310.3776). Hypotheses: complete manifold with bounded geometry and $iR^L(\cdot,J\cdot)>\varepsilon g^{TX}$, both true for compact Kähler $X$ with positive $(L,h)$ (with $\varepsilon=\pi$ in the prequantum normalisation). Conclusion: there are $C'>0$, $d_{MM}$ and $C_k$ with $\|E_d(x,y)\|_{\mathcal C^k}\le C_kd^{m+k/2}e^{-C'\sqrt d\,d_X(x,y)}$ for $d\ge d_{MM}$, $x,y\in\mathbb RX$.
- (DX1)–(DX3) and (2.1): $e^{-C'\sqrt d\,d_X(x,y)}\le e^{-c_*\hat\rho_d(x,y)}$, where $\hat\rho_d=\rho_d$ within a component of $\mathbb RX$ and $\hat\rho_d=\sqrt d\,\delta_0$ across components, $\delta_0\ge\iota_X>2R_X$.
- Lemma 3.1: for every $k,R_1$, uniformly in $x\in\mathbb RX$ and $d\ge d_{k,R_1}$: (a) $\|k_{d,x}-k_{BF}\|_{\mathcal C^k(\bar B(0,R_1)^2)}\le C_{k,R_1}/d$; (b) $E_x^*g_d=\delta+O_{\mathcal C^k}(1/d)$ on $\bar B(0,R_1)$, $\rho_d(x,E_xu)=|u|$, chart density of $dV_d$ is $1+O(1/d)$.
- Lemma 3.3 (peak sections): $Y(q)=(\langle S_j(q),\zeta^0_q\rangle)_j$, $|Y(q)|^2=E_d(q,q)$, $\hat Y=Y/|Y|$, $\varphi_q=s_{\hat Y(q)}$; (b) $[\varphi_q]_q(u)=k_{d,q}(u,0)/\sqrt{k_{d,q}(0,0)}$; (d) $|\langle\hat Y(p),\hat Y(q)\rangle|=\hat K(p,q)\le Ce^{-c_*\hat\rho_d(p,q)}$.
- Prop. 5.1 (for $d\ge d_1$, $x\ne y$, $\rho=\rho_d(x,y)\in(0,\infty]$): (a) $\frac12I\le A_x\le2I$, $\Theta(x)\in[\frac12,2]$; (b) $\|B\|+\|C\|+\hat K\le C_1e^{-c_*\hat\rho}$; (c) $\hat\sigma_2\ge c_1\min(\rho,1)^2$; (d) $\det\hat S\ge c_1\min(\rho,1)^{2m+6}$, so $\Sigma_1(x,y)>0$.
- Lemma 5.3 (BF non-degeneracy): (i) $(F,\nabla F)(0),(F,\nabla F)(v)$ jointly non-degenerate for $v\ne0$; (iii) the 2-jet $(F,\nabla F,\nabla^2F)(0)$ is non-degenerate.
- §6: local frames $\zeta_\alpha$, $f_\xi=c_d^{-1}\langle s_\xi,\zeta_\alpha\rangle$, $U_\xi(p)=M(p)\xi$, $L_p=\ker M(p)$, $\Theta(p)=\det\operatorname{Cov}(\nabla f_X(p)\mid f_X(p))$, $C_0(\xi)$, $\Delta$, $\Delta_{reg}=\{\xi\in\Delta:C_0(\xi)=\{p\},\ H_\xi(p)$ non-degenerate$\}$, $\Delta_{sing}$. Lemma 6.1 (regular part: $\nabla c=c_d^{-1}Y(p(\xi))$, unit normal $\nu=\hat Y(p(\xi))$, boxes with connected sides $\mathcal U_\pm$); Lemma 6.2 (★) with Jacobian $|\det H_\xi(p)|/\Theta(p)^{1/2}$; Lemma 6.3 ($H^{D-1}(\Delta_{sing})=0$); Lemma 6.4 ((a) $N$ locally constant off $\Delta$; (b) $N\equiv N_\pm$ on $\mathcal U_\pm$, $J=N_+-N_-\in\{-1,0,1\}$, $J\nu$ frame-independent); Lemma 6.5 (BV structure); **Theorem P** ($d\ge d_1$): $\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)\langle\nu(\xi),\nu(\eta)\rangle\gamma_t$, $\operatorname{Var}N_d=\int_0^1\Phi'$.
- §7: Lemma 7.1 (Gaussian disintegration on a kernel); Prop. 7.2 (two-point formula with $p_t$); Lemma 7.3 (Hessian factor $\le c^H_m$; conditional Hessian entries have variance $\le4$); Lemma 7.4 (time integral $\le C^{(1)}_m\hat\sigma_2^{-(m-1)/2}$, with the pointwise bounds of [KV, Lemma 5.4′]); Theorem A ($\operatorname{Var}N_d\le Cd^{m/2}$).
- Corollary D: $\Omega_d-N_d\in[b_0(\mathbb RX)-\beta,\,b_0(\mathbb RX)]$ almost surely, with $\beta$ depending only on $\mathbb RX$.
- §10 (Kostlan): $(\mathbb CP^m,\mathcal O(1),h_{FS})$ gives Kostlan's ensemble on $\mathbb{RP}^m$; K1: $\Omega(\mathbb{RP}^m)=N'+1-\mathbf 1\{n\text{ odd}\}$ a.s.

### 2.3 Euclidean inputs (exact hypotheses in [KVL] §§2.2–2.4; BF satisfies all of them)
[McA26, Lemma 3.1, Lemma 3.9, Lemma 4.4, Thm 2.3(1)] (arXiv v2 numbering); [BMM24, Thms 1.2–1.3]; [Sev23, Cor. 1.2, Lemma 2.4]; [BMM25, Lemma 13].

### 2.4 Standard tools ([KVL] §2.5)
Bulinskaya [AT07, Lemma 11.2.10]; Gaussian regression; the $\bar t$-trick; Skorokhod representation; Sobolev embedding and Arzelà–Ascoli; Ehresmann with boundary ([KV] Lemma 3.5′.E). Also Hadamard's lemma: a $C^\infty$ function $R(U,W)$ on a product of balls with $R(U,0)=R(0,W)=0$ equals $\sum_{i,j}U_iW_jr_{ij}(U,W)$ with $r_{ij}(U,W)=\int_0^1\!\int_0^1\partial_{U_i}\partial_{W_j}R(sU,s'W)\,ds\,ds'$.

---

## 3. Part (c): Kostlan's hypersurfaces of $\mathbb{RP}^m$ along all degrees

Notation of [KVL] §2.1. Let $\pi:\mathbf M\to\mathbf P:=\mathbf M/\{\pm1\}$ be the Riemannian double cover; $\mathbf P$ is $\mathbb{RP}^m$ with the metric $g_n=n\mathbf g$, and $\operatorname{Vol}(\mathbf P)=\frac12|\mathbb S^m|n^{m/2}$. For $\xi\in\mathbb R^D$ put
$$N(\xi):=b_0(Z(f_\xi)),\qquad N'(\xi):=b_0\big(\pi(Z(f_\xi))\big),\qquad N_{self}(\xi):=2N'(\xi)-N(\xi).$$
*$N_{self}$ counts self-antipodal components.* $Z(f_\xi)=-Z(f_\xi)$. For a component $C$, $\pi(C)$ is closed and connected, $\pi(C)=\pi(C')$ iff $C'\in\{C,-C\}$, and otherwise $\pi(C)\cap\pi(C')=\emptyset$. So the components of $\pi(Z)$ are the sets $\pi(C)$, one per orbit $\{C,-C\}$; hence $N'=N_{self}+\frac12(N-N_{self})$.

**Dictionary with [AV] for $(\mathbb CP^m,\mathcal O(1),h_{FS})$, $d=n$.** The $L^2$ product on real forms of degree $n$ is a constant multiple of the Bombieri product, for which the Kostlan basis is orthonormal ([AV] §10). So we may take $S_j=c\cdot(\text{Kostlan basis})$ with a constant $c>0$; then the coordinates $\xi\in\mathbb R^D$ of [AV] and of [KV] coincide, $Z(s_\xi)\cap\mathbb{RP}^m=\pi(Z(f_\xi))$ (identifying $\mathbb{RP}^m$ with $\mathbf P$), and [AV]'s count $N(\xi)$ is $N'(\xi)$ for **every** $\xi$. A point of $\mathbb{RP}^m$ is in [AV]'s $C_0(\xi)$ iff its two lifts are in [KV]'s $C_0(\xi)$, since near a lift $\tilde p$, $f^{AV}_\xi\circ\pi=\pm\lambda f_\xi$ with a constant $\lambda>0$. Hence [AV]'s $\Delta$, $\Delta_{reg}$ and $\Delta_{sing}$ are [KV]'s. [AV]'s unit normal $\nu(\xi)=\hat Y^{AV}(p(\xi))$ equals $\pm Y(\tilde p)$ for a lift $\tilde p\in C_0(\xi)$, because both are unit normals of the hypersurface $\Delta_{reg}$ at $\xi$ ([AV] Lemma 6.1(b), [KV] Lemma 3.1(b)).

### 3.1 Properties of $N'$
- (P1) $N'\le N\le M_{n,m}$; $N'$ is Borel ([AV] Lemma 4.1 for $\mathbb CP^m$).
- (P2) $N'$ is locally constant on $\mathbb R^D\setminus\Delta$. Let $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{\pm p_0\}$, and let $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ be a box of [AV] Lemma 6.1(b) with connected sides $\mathcal U_\pm$, labelled so that $Y(p_0)$ points into $\mathcal U_+$. Then $N'\equiv N'_\pm$ on $\mathcal U_\pm$, and $J'(\xi_0;p_0):=N'_+-N'_-\in\{-1,0,1\}$. Replacing $p_0$ by $-p_0$ multiplies $Y(p_0)$, hence $J'$, by $(-1)^n$. *Proof:* [AV] Lemma 6.4 for $\mathbb CP^m$, $n\ge d_1$, through the dictionary. [proved]
- (P3) $\Delta_{sing}$ is closed and $H^{D-1}$-null for $n\ge3$ ([KV] Lemma 3.4′), and $H^{D-1}(\Delta\cap B_R)\le C_nR^{D-1}$ ([KV] Lemma 3.6; [AV] Cor. 6.2′(a)).

The same properties hold for $N$ ([KV] Lemmas 3.4′, 3.5′, with $|J|\le2$), hence for $N_{self}=2N'-N$, with jump $J_{self}(\xi_0;p_0)=2J'-J$, $|J_{self}|\le4$. The boxes of [AV] Lemma 6.1(b) serve all three functions: each is locally constant off $\Delta$, and $\mathcal U_\pm$ are connected.

Fix $n_1:=\max(3,d_1)$, where $d_1$ is the threshold of [AV] Prop. 5.1 for $(\mathbb CP^m,\mathcal O(1),h_{FS})$. Everything below is for $n\ge n_1$, which suffices for limits.

**Lemma 3.1′ (pivotal identity for $N'$ and $N_{self}$).** Let $n\ge n_1$ and $G\in\{N',N_{self}\}$, and put $\Phi_G(t):=\mathbb E[G(X)G(X^t)]$. Then $\operatorname{Var}G(X)=\int_0^1\Phi_G'(t)\,dt$ and, for $0<t<1$,
$$\Phi_G'(t)=\iint_{\Delta_{reg}^2}J_G(\xi)J_G(\eta)\,K(p(\xi),p(\eta))\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),$$
where $p(\xi)\in C_0(\xi)$ is either point, $J_G(\xi):=J_G(\xi;p(\xi))$, $J_{N'}=J'$ and $J_{N_{self}}=2J'-J$. The integrand does not depend on the choices of $p(\xi),p(\eta)$: $J_G$ and $K$ both acquire $(-1)^n$ under $p\mapsto-p$ (F3).

*Proof.* The N096 argument ([KV] Lemma 3.6 and §4; restated as [AV] Lemma 6.5 and Theorem P) uses only the following properties of $G$: Borel and bounded; locally constant off the closed Lebesgue-null set $\Delta$; boxes around each point of $\Delta_{reg}$ with $G\equiv G_\pm$ on the two connected sides; $\Delta_{sing}$ closed and $H^{D-1}$-null; $H^{D-1}(\Delta\cap B_R)\le CR^{D-1}$. These are (P1)–(P3). Its conclusion is $\Phi'_G(t)=\iint J_G(\xi)J_G(\eta)\langle\nu(\xi),\nu(\eta)\rangle\gamma_t$, with $\nu(\xi)=Y(p(\xi))$ the unit normal pointing to the side where $G=G_+$. Finally $\langle Y(p),Y(q)\rangle=K(p,q)$. For $G=N'$ this is literally [AV] Theorem P for $\mathbb CP^m$. $\square$ [proved]

**Definition 3.0′.** For $p\in\mathbf M$ and $\xi\in L_p$ put
$$j'_p(\xi):=\mathbf 1_{\Delta_{reg}}(\xi)\lim_{\kappa\downarrow0}\big[N'(\xi+\kappa Y(p))-N'(\xi-\kappa Y(p))\big],\qquad j^{self}_p:=2j'_p-j_p,$$
with $j_p$ as in [KVL] Def. 3.0. For $\xi\in\Delta_{reg}\cap L_p$: $C_0(\xi)=\{\pm p\}$; the limit exists and is attained for all small $\kappa>0$, by (P2) and $c(\xi\pm\kappa Y(p))=\pm\kappa+o(\kappa)$ ([KV] Lemma 3.1(b)); and $j'_p(\xi)=J'(\xi;p)$. Moreover $j'_{-p}=(-1)^nj'_p$, $|j'_p|\le1$, $|j^{self}_p|\le4$, and $(p,\xi)\mapsto j'_p(\xi)$ is Borel (as in [KVL] Def. 3.0).

**Proposition 3.1′ (signed two-point formula on $\mathbb{RP}^m$).** For $n\ge n_1$ and $0<t<1$,
$$\Phi_{N'}'(t)=\frac14\iint_{\mathbf M^2}K(p,q)\,\varpi'_t(p,q)\,dV(p)\,dV(q),$$
where $\varpi'_t$ is $\varpi_t$ of [KVL] Prop. 3.1 with $j'$ in place of $j$; $|\varpi'_t|\le p_t$. The same holds for $N_{self}$ with $j^{self}$, $\varpi^{self}_t$, $|\varpi^{self}_t|\le16p_t$.

*Proof.* [KVL] Prop. 3.1 verbatim, with Lemma 3.1′ in place of KV-B and $j'_{-p}=(-1)^nj'_p$ in place of $j_{-p}=(-1)^nj_p$. The four-fold identity
$J'(\xi)J'(\eta)K(p(\xi),p(\eta))=\frac14\sum_{p'\in C_0(\xi)}\sum_{q'\in C_0(\eta)}j'_{p'}(\xi)j'_{q'}(\eta)K(p',q')$ uses only these parities. The bounds follow from $|j'|\le1$ and $|j^{self}|\le4$. $\square$ [proved]

(One may also integrate over $\mathbf P^2$ with weight $1$ instead of over $\mathbf M^2$ with weight $\frac14$; the two are the same, and the $\mathbf M^2$ form keeps rotation invariance visible.)

**Corollary 3.2′ (reduction).** With $p_0$, $E=\exp_{p_0}$, frames and $J_n$ as in [KVL] Cor. 3.2, for $n\ge n_1$:
$$n^{-m/2}\operatorname{Var}N'_n=\frac{|\mathbb S^m|}2\int_{|u|<\pi\sqrt n/2}\Psi'_n(u)\,J_n(u)\,du,\qquad\Psi'_n(u):=\int_0^1K(p_0,E(u))\,\varpi'_t(p_0,E(u))\,dt,$$
and $|\Psi'_nJ_n|\le C_me^{-|u|^2/2}(1+|u|^{1-m})$. The same holds for $N_{self}$ with $\Psi^{self}_n$ and the majorant multiplied by $4$ ([KVL]'s $C_m$ is the constant for $|\varpi_t|\le4p_t$, and $|\varpi^{self}_t|\le16p_t$).

*Proof.* [KVL] Cor. 3.2 verbatim. *Rotation invariance:* $R\in SO(m+1)$ commutes with $-1$, so it induces an isometry $\bar R$ of $\mathbf P$, and $\pi(Z(f_{\varrho(R)\xi}))=\bar R\,\pi(Z(f_\xi))$ by F5. Hence $N'\circ\varrho(R)=N'$, and $j'_{Rp}(\varrho(R)\xi)=j'_p(\xi)$ since $Y(Rp)=\varrho(R)Y(p)$. *Antipodal symmetry:* $j'_{-q}=(-1)^nj'_q$. *Domination:* $|\varpi'_t|\le p_t$. $\square$ [proved]

Note $\frac12|\mathbb S^m|=\operatorname{vol}_{\mathbf g}(\mathbb{RP}^m)$. In [KVL] the same prefactor arose as $\frac14\cdot|\mathbb S^m|\cdot2$. The jump bound $|j|\le2$ there produced the limit $4\cdot\frac12|\mathbb S^m|\sigma^2$; here $|j'|\le1$ and the factor $4$ disappears (§3.3).

### 3.2 Localisation on $\mathbb{RP}^m$ (factor 1)

**Lemma 5.2′ ($\mathbb{RP}^m$).** Let $n\ge n_1$, $\xi\in\Delta_{reg}$, $p\in C_0(\xi)$, and $R\in\{R_k\}$ with $R+1<\pi\sqrt n/2$. Let $g:=f_\xi\circ\exp_p$ on $\bar B_{R+1}$, in an orthonormal frame at $p$. If $0$ is a regular value of $g|_{\partial B_{r_1}}$ and of $g|_{\partial B_R}$, then $g$ is $R$-regular, and
$$\mathsf{Good}_R(g)\ \Longrightarrow\ j'_p(\xi)=\mathsf j_R(g)\quad\text{and}\quad j^{self}_p(\xi)=0.$$

*Proof.* $R$-regularity is the first step of [KVL] Lemma 5.2. Let $k,b,f_s=f_{\xi+sY(p)}$ and the regions $E_\pm,I_\pm,A_\pm,O\subset\mathbf M$ be as in that proof, and put $\bar E:=\pi(E_+)=\pi(E_-)$, $\bar I:=\pi(I_+)$, $\bar A:=\pi(A_+)$, $O':=\pi(O)=\mathbf P\setminus\operatorname{int}\bar E$. Two points $x,y\in E_+=\bar B(p,R)$ are never antipodal, since $d(x,-y)=\pi\sqrt n-d(x,y)\ge\pi\sqrt n-2R>0$. So $\pi|_{E_+}$ is an isometric embedding onto $\bar E$, and $\pi|_O:O\to O'$ is a double cover. Since $f_s$ has parity $(-1)^n$, $Z(f_s)=-Z(f_s)$, and $\pi(Z(f_s))\cap\bar E=\pi(Z(f_s)\cap E_+)$. Note $j'_p(\xi)=N'(f_\kappa)-N'(f_{-\kappa})$ for small $\kappa>0$, writing $N'(f)$ for $b_0(\pi(Z(f)))$.

*Step 1′ (outside the inner ball).* For $|s|\le\kappa_1$ ([KVL] Lemma 5.2, Step 1), $f_s$ has no level-$0$ critical point on $A_+\cup O$ and $Z(f_s)$ is transverse to $\partial I_\pm$ and $\partial E_\pm$. Hence $\pi(Z(f_s))$ is a regular hypersurface of $\bar A\cup O'$, transverse to $\partial\bar I$ and $\partial\bar E$, since $\pi$ is a local isometry.
- On $\bar A$, Ehresmann ([KV] Lemma 3.5′.E) applies to $\mathcal Z_{\bar A}:=(\pi\times\mathrm{id})(\mathcal Z_{A_+})$.
- On $O'$ it applies to $\mathcal Z_{O'}:=(\pi\times\mathrm{id})(\mathcal Z_O)$, where $\mathcal Z_O:=\{(x,s)\in O\times J:f_s(x)=0\}$. This is the quotient of the $C^3$ manifold with boundary $\mathcal Z_O$ by the free involution $(x,s)\mapsto(-x,s)$, hence a $C^3$ manifold with boundary; its projection to $J$ is proper and a submersion, also on the boundary.
- Together with the trivial fibrations of the zero sets on $\partial\bar I$ and $\partial\bar E$ (as in [KVL] Lemma 4.2), this gives canonical bijections between $s=\kappa$ and $s=-\kappa$ of $\pi_0(\pi(Z)\cap\bar A)$, $\pi_0(\pi(Z)\cap O')$, and the components of $\pi(Z)$ on $\partial\bar I$ and $\partial\bar E$, compatible with all incidences.

*Step 2′ (inner ball).* Shrink $\kappa_1$ so that $\kappa b\in\mathcal P_R(g;\cdot)$ for $0<\kappa\le\kappa_1$ ($b(0)=1$, $\nabla b(0)=0$). Through the diffeomorphism $\pi\circ\exp_p:\bar B_R\to\bar E$, the local graph of $\pi(Z(f_{\pm\kappa}))$ at $\pi(p)$ (pieces in $\bar I$ and $\bar A$, edges on $\partial\bar I$, marks "meets $\partial\bar E$") is $\Gamma(g\pm\kappa b;R)=\Gamma^\pm(g;R)$ (Lemma 4.4).

*Step 3′ (global graph and contraction).* Apply Lemma 4.0 on $\mathbf P$ to the pieces $\pi(Z)\cap\bar I$, $\pi(Z)\cap\bar A$, $\pi(Z)\cap O'$. Then $N'(f_{\pm\kappa})=b_0(\mathcal G'^\pm)$, where $\mathcal G'^\pm$ is formed by **one** local graph, the $O'$-vertices and the $\partial\bar E$-edges. As in [KVL] Step 3, the $a^\pm$ unmarked local components are whole components of $\mathcal G'^\pm$; deleting them and contracting each marked local component gives $\mathcal Q'^\pm$ with $b_0(\mathcal G'^\pm)=a^\pm+b_0(\mathcal Q'^\pm)$.

*Step 4′.* [KVL] Step 4 verbatim at the single point $\pi(p)$: on $\mathsf{Good}_R(g)$, $\mathcal Q'^+\cong\mathcal Q'^-$. It uses only Step 1′'s identifications and $c^\pm\le1$.

Hence $j'_p(\xi)=a^+-a^-=\mathsf j_R(g)$. With [KVL] Lemma 5.2 ($j_p(\xi)=2\mathsf j_R(g)$ on $\mathsf{Good}_R(g)$), $j^{self}_p(\xi)=2\mathsf j_R(g)-2\mathsf j_R(g)=0$. $\square$ [proved]

*Remarks.* (1) No statement about which components of $Z(f_\xi)$ are self-antipodal enters: Lemma 4.0 is applied on $\mathbf P$ itself. [KVL] Proposition C was used only for Cor. A.3 (the relation $N=2N'-\mathbf 1\{n\text{ odd}\}$), which is not needed here.
(2) Off $\mathsf{Good}_R$ the jumps of $N$ and $N'$ need not be in ratio $2$. *Example* ($m\ge3$, $n$ even): at a crossing where an antipodal pair of index-1 saddles $\pm p$ joins two antipodal components $C$ and $-C$, $(N,N',N_{self})$ changes from $(2,1,0)$ to $(1,1,1)$. So $J'=0$ and $J_{self}=-J=\pm1$. At such a crossing $\mathsf{Good}_R$ fails at $p$: the local pieces of $C$ and of $-C$ near $p$ both reach $\partial B_R$, since a piece not reaching it would be a whole component inside $B(p,R)$, whose antipode would lie in $B(-p,R)$, which is disjoint from $B(p,R)$. So $c^-=2$.

### 3.3 The limit

**9.1′ (pointwise limit).** Fix $u\ne0$, $t\in(0,1)$ and $q=\exp_{p_0}(u)$, with $X^c,X^{t,c},g_n,h_n,W_n$ and $G,G^t,h,W$ as in [KVL] §§6, 8, 9. Let
$$\mathcal E'_n:=\mathbb E\big[j'_{p_0}(X^c)\,j'_q(X^{t,c})\,W_n\big],\qquad \mathcal E^{self}_n:=\mathbb E\big[j^{self}_{p_0}(X^c)\,j^{self}_q(X^{t,c})\,W_n\big],$$
so that $\varpi'_t(p_0,q)=(2\pi)^{-(m+1)}(\det\Sigma^{(n)}_t)^{-1/2}\mathcal E'_n$, and likewise for $\varpi^{self}_t$. Fix $R=R_k$ and $n$ with $R+1<\pi\sqrt n/2$; let $\mathsf{Good}_n$, $\mathsf{Good}$ be as in [KVL] §9.1.
- By [KVL] Lemma 6.1 and Lemma 5.2′ (at $p_0$ and at $q$), almost surely on $\mathsf{Good}_n$: $j'_{p_0}(X^c)j'_q(X^{t,c})=\mathsf j_R(g_n)\mathsf j_R(h_n)$, and $j^{self}_{p_0}(X^c)=0$. Since $|j'|\le1$ and $|j^{self}|\le4$ everywhere,
$$\big|\mathcal E'_n-\mathbb E[\mathsf j_R(g_n)\mathsf j_R(h_n)W_n\mathbf 1_{\mathsf{Good}_n}]\big|\le\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}],\qquad|\mathcal E^{self}_n|\le16\,\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}].$$
- The other bullets of [KVL] §9.1 are unchanged: the BF identity on $\mathsf{Good}$ (Lemmas 6.2, 5.3); Borel measurability (Lemma 4.6); the Skorokhod coupling (Lemma 8.2); uniform integrability. They give $\mathbb E[W_n\mathbf 1_{\mathsf{Good}_n^c}]\to\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$, and $\mathbb E[\mathsf j_R\mathsf j_RW_n\mathbf 1_{\mathsf{Good}_n}]\to\mathbb E[\mathsf j_R(G)\mathsf j_R(h)W\mathbf 1_{\mathsf{Good}}]$, which is within $9\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$ of $\mathcal E_\infty$.

Hence $\limsup_n|\mathcal E'_n-\mathcal E_\infty|\le10\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c_{R_k}}]$ and $\limsup_n|\mathcal E^{self}_n|\le16\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c_{R_k}}]$ for every $k$. Both right sides tend to $0$ as $k\to\infty$ (Prop. 7.4, $W\in L^1$). With $\Sigma^{(n)}_t\to\Sigma^{BF}_t(u)$ and $K(p_0,q)\to e^{-|u|^2/2}$:
$$K(p_0,q)\varpi'_t(p_0,q)\to e^{-|u|^2/2}\mu^t_{0,u}\big(d_0\Phi_\infty\,d^t_u\Phi_\infty\big),\qquad K(p_0,q)\varpi^{self}_t(p_0,q)\to0.$$

**9.2′ (domination).** $|K\varpi'_t|$ and $\frac1{16}|K\varpi^{self}_t|$ are at most $(2\pi)^{-(m+1)}c^H_m(\det\Sigma^{(n)}_t)^{-1/2}\le C\,D_u(t)$, with $D_u$ as in [KVL] §9.2 (integrable on $[0,1)$, independent of $n$). So $\Psi'_n(u)\to e^{-|u|^2/2}\int_0^1\mu^t_{0,u}(d_0\Phi_\infty d^t_u\Phi_\infty)dt$ and $\Psi^{self}_n(u)\to0$. Corollary 3.2′ supplies the majorant in $u$. Hence
$$\lim_nn^{-m/2}\operatorname{Var}N'_n=\frac{|\mathbb S^m|}2\int_{\mathbb R^m}e^{-|u|^2/2}\int_0^1\mu^t_{0,u}\big(d_0\Phi_\infty d^t_u\Phi_\infty\big)dt\,du=\frac{|\mathbb S^m|}2\,\sigma^2_{BF}(m),$$
by [KVL] §9.3 (identification with [McA26, Thm 2.3(1)] and [BMM24, Thm 1.2]), and $\lim_nn^{-m/2}\operatorname{Var}N_{self}(f_n)=0$. This proves Theorem C and Corollary C.1. $\blacksquare$ [proved]

**Proof of Corollary C.2.** $N=2N'-N_{self}$, so $\operatorname{Var}N=4\operatorname{Var}N'-4\operatorname{Cov}(N',N_{self})+\operatorname{Var}N_{self}$, and $|\operatorname{Cov}(N',N_{self})|\le(\operatorname{Var}N'\operatorname{Var}N_{self})^{1/2}=O(n^{m/4})\,o(n^{m/4})$. $\square$ [proved]

**Proof of Corollary C.3.** $\Omega'_n-N'_n$ is a.s. the deterministic number $1-\mathbf 1\{n\text{ odd}\}$ ([AV] §10, K1). $\square$ [proved]

### 3.4 Checks of the plan's claim for part (c)
- "Singular points form antipodal pairs on $\mathbb S^m$, i.e. single points of $\mathbb{RP}^m$": correct. For $\xi\in\Delta_{reg}$, $C_0(\xi)=\{\pm p\}$ projects to one point, and [AV] Lemma 6.4 (one Morse ball) gives $|J'|\le1$.
- "The factor 2 of §5 becomes 1": correct (Lemma 5.2′). The prefactor $\frac14|\mathbb S^m|\cdot2=\frac12|\mathbb S^m|=\operatorname{vol}(\mathbb{RP}^m)$ is the same as in [KVL]. The limit changes from $4\cdot\frac12|\mathbb S^m|\sigma^2$ to $1\cdot\frac12|\mathbb S^m|\sigma^2$.
- "Rotation invariance is kept": correct (Cor. 3.2′).
- "Proposition C is not needed": correct (Remark (1) after Lemma 5.2′).
- *What changes and what does not.* Changed and re-proved above: the BV identity (Lemma 3.1′), Def. 3.0′, Prop. 3.1′, Cor. 3.2′, Lemma 5.2′, §9.1′–9.2′. Unchanged: §4, Lemma 5.3, §§6–8, §9.3; these concern the local fields $g_n,h_n$ and the BF limit, which are the same objects for $N$ and $N'$.
- *Even degrees: the relation between the two counts.* For $m\ge3$, $n$ even, $N=2N'-N_{self}$ with $N_{self}$ random. Item (6) and Theorem C together do **not** give Corollary C.1 by algebra: that would need the covariance of $N'$ and $N_{self}$. Corollary C.1 needs the BV identity for $N_{self}$ and the vanishing of its jump on $\mathsf{Good}$ (Lemma 5.2′). Conversely, Theorem C follows from item (6) and Corollary C.1, which is the route named in the sheet's "What remains". Both routes rest on the same localisation, so they are not independent proofs.
- *Consistency.* Theorem V$_X$(a) with $X=\mathbb CP^m$ is Theorem C. Theorem V$_X$(d) with $X=\mathbb CP^m$ ($\tilde X=\mathbb S^m$, $\tilde N_d=N(f_n)$) is item (6), and its corollary on $N^{conn}_d$ is Corollary C.1.

---

## 4. General $X$: signed two-point formula with an integral over the base point

Notation of [AV] §§1, 3, 6, 7. The radii $r_1\in[\frac12,1]$ and $R_k\in[k,k+1]$ ($k\ge2$) are those of [KVL] §4; no radius is excluded here, since the transversality of Lemma 6.1$_X$(iii) holds for every fixed radius. For a Gaussian vector $V$ with $\operatorname{Cov}V>0$, conditional expectations given $V=0$ are taken in the regression version ([KVL] §2.5).

**Definition 4.1 (frame-free jump weight).** For $x\in\mathbb RX$ and a unit vector $\zeta^0\in\mathbb RL^d_x$ let $Y(x;\zeta^0):=(\langle S_j(x),\zeta^0\rangle_{h^d})_{j\le D}$, so $|Y(x;\zeta^0)|^2=E_d(x,x)>0$ for $d\ge d_1$, and $\hat Y(x;\zeta^0):=Y/|Y|$. For $\xi\in L_x$ put
$$j_x(\xi;\zeta^0):=\mathbf 1_{\Delta_{reg}}(\xi)\lim_{\kappa\downarrow0}\big[N(\xi+\kappa\hat Y(x;\zeta^0))-N(\xi-\kappa\hat Y(x;\zeta^0))\big],\qquad\mathbf j_x(\xi):=j_x(\xi;\zeta^0)\,\hat Y(x;\zeta^0)\in\mathbb R^D,$$
and $\mathbf j_x(\xi):=0$ for $\xi\notin L_x$.

**Lemma 4.1.** Let $d\ge d_1$.
- (a) $\mathbf j_x(\xi)$ does not depend on the choice of $\zeta^0$.
- (b) If $\xi\in\Delta_{reg}\cap L_x$, then $C_0(\xi)=\{x\}$, the limit exists and is attained for all small $\kappa>0$, and $\mathbf j_x(\xi)=J(\xi)\nu(\xi)$, the vector of [AV] Lemma 6.4(b) and Theorem P.
- (c) $|j_x|\le1$ and $|\mathbf j_x|\le1$.
- (d) $(x,\xi)\mapsto\mathbf j_x(\xi)$ is Borel on $\mathbb RX\times\mathbb R^D$.

*Proof.* (a) $\hat Y(x;-\zeta^0)=-\hat Y(x;\zeta^0)$, which exchanges the two terms of the bracket. (b) $x\in C_0(\xi)$ because $\xi\in L_x$, and $C_0(\xi)$ is a single point because $\xi\in\Delta_{reg}$. Take the frame $\zeta$ of [AV] Lemma 6.1(b) with $\zeta(x)=\zeta^0$; then $\nu(\xi)=\hat Y(x;\zeta^0)$ and $c(\xi+\kappa\nu)=c_d^{-1}|Y(x)|\kappa+o(\kappa)$. So $\xi\pm\kappa\nu\in\mathcal U_\pm$ for small $\kappa>0$, where $N\equiv N_\pm$ ([AV] Lemma 6.4(b)). (c) [AV] Lemma 6.4(b). (d) Take a countable Borel partition $(B_\alpha)$ of $\mathbb RX$ with $B_\alpha\subset O_\alpha$, a domain of a real unit frame $\zeta_\alpha$. On $B_\alpha$, $x\mapsto\hat Y(x;\zeta_\alpha(x))$ is continuous, $N$ is Borel ([AV] Lemma 4.1), and $\Delta_{reg}=\Delta\setminus\Delta_{sing}$ is Borel. Take $\kappa=1/k$ and $\limsup_k$, which equals the limit on $\Delta_{reg}$ by (b). The set $\mathcal W:=\{(x,\xi):\xi\in L_x\}$ is closed, since $s_\xi(x)$ is continuous in $(x,\xi)$, so the extension by $0$ is Borel. $\square$ [proved]

**Proposition 4.2 (signed two-point formula over base points; weight $1$).** For $d\ge d_1$ and $0<t<1$,
$$\Phi'(t)=\iint_{\mathbb RX\times\mathbb RX}\varpi_t(p,q)\,dV_d(p)\,dV_d(q),$$
where, for $p\ne q$,
$$\varpi_t(p,q):=\frac{(2\pi)^{-(m+1)}}{\sqrt{\Theta(p)\Theta(q)}}\prod_{i=1}^{m+1}\big(1-t^2+t^2\hat\sigma_i(p,q)\big)^{-1/2}\,\mathbb E\Big[\big\langle\mathbf j_p(X),\mathbf j_q(X^t)\big\rangle\,|\det H_X(p)|\,|\det H_{X^t}(q)|\ \Big|\ U_X(p)=0,\ U_{X^t}(q)=0\Big],$$
and $|\varpi_t(p,q)|\le\hat K(p,q)\,p_t(p,q)$ with $p_t$ as in [AV] Prop. 7.2. Consequently $\int_0^1\!\iint|\varpi_t|\,dV_d\,dV_d\,dt\le C\,d^{m/2}$, and
$$\operatorname{Var}N_d=\iint_{\mathbb RX^2}\Psi_d(p,q)\,dV_d(p)\,dV_d(q),\qquad\Psi_d(p,q):=\int_0^1\varpi_t(p,q)\,dt.$$
The right side of the definition of $\varpi_t$ does not depend on frames: $\langle\mathbf j_p,\mathbf j_q\rangle$ is frame-free (Lemma 4.1(a)); the conditioning event, $|\det H|$, $\Theta$ and the $\hat\sigma_i$ are invariant under the changes $\operatorname{diag}(\pm1,O)$ of [AV] §1.

*Proof.* By Lemma 4.1(b), on $\Delta_{reg}^2$ we have $J(\xi)J(\eta)\langle\nu(\xi),\nu(\eta)\rangle=\sum_{x\in C_0(\xi)}\sum_{y\in C_0(\eta)}\langle\mathbf j_x(\xi),\mathbf j_y(\eta)\rangle$, with exactly one term. The right side vanishes for $\xi\notin\Delta_{reg}$ or $\eta\notin\Delta_{reg}$, and $\Delta_{sing}$ is $H^{D-1}$-null ([AV] Lemma 6.3). So by Theorem P,
$$\Phi'(t)=\iint\sum_{x\in C_0(\xi)}\sum_{y\in C_0(\eta)}\mathcal G(x,\xi,y,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),\qquad\mathcal G:=\langle\mathbf j_x(\xi),\mathbf j_y(\eta)\rangle\gamma_t(\xi,\eta).$$
Split $\mathcal G=\mathcal G^+-\mathcal G^-$; these are Borel by Lemma 4.1(d). Apply (★) ([AV] Lemma 6.2) in $\xi$ and then in $\eta$ (Tonelli), on a Borel partition of $\mathbb RX$ into frame domains, exactly as in the proof of [AV] Prop. 7.2. Both results are finite: $\mathcal G^++\mathcal G^-\le\hat K(x,y)\gamma_t$ by Lemma 4.1(c) and [AV] Lemma 3.3(d), and the corresponding integral is the left side of [AV] Prop. 7.2, which equals $\iint\hat Kp_t<\infty$ ($p_t\le2(2\pi)^{-(m+1)}c^H_m(1-t^2)^{-(m+1)/2}$ for fixed $t<1$, and $\mathbb RX$ is compact). Subtracting,
$$\Phi'(t)=\iint_{\mathbb RX^2}\int_{L_p\times L_q}\langle\mathbf j_p(\xi),\mathbf j_q(\eta)\rangle\,|\det H_\xi(p)||\det H_\eta(q)|\,\gamma_t(\xi,\eta)\,dH\,dH\ \frac{dV_d(p)\,dV_d(q)}{\sqrt{\Theta(p)\Theta(q)}}.$$
Apply [AV] Lemma 7.1 to the positive and negative parts of the inner integrand, with $W=(X,X^t)$, $T=M(p)\oplus M(q)$, $\ker T=L_p\times L_q$, and $\sqrt{\det TT^*}\,p_{TW}(0)=(2\pi)^{-(m+1)}\prod_i(1-t^2+t^2\hat\sigma_i)^{-1/2}$ as in [AV] Prop. 7.2; then subtract. The bound $|\varpi_t|\le\hat Kp_t$ follows from $|\langle\mathbf j_p,\mathbf j_q\rangle|\le\hat K(p,q)$. The time integral is bounded as in the proof of [AV] Theorem A, and Fubini gives the last identity. $\square$ [proved]

*Remark (factor $1$; frames).* Each $\xi\in\Delta_{reg}$ has exactly one point in $C_0(\xi)$, so there is no factor $\frac14$ and no sum over antipodal copies, unlike [KVL] Prop. 3.1. A non-trivial $\mathbb RL^d$ (e.g. odd $d$ on $\mathbb{RP}^m$) causes no difficulty: only local frames are used, and the weight $\langle\mathbf j_p,\mathbf j_q\rangle$ is frame-free. In [KVL] the parity $Y(-p)=(-1)^nY(p)$ played this role.

In coordinates: fix unit vectors $\zeta^0_p,\zeta^0_q$. Then
$$\varpi_t(p,q)=\frac{(2\pi)^{-(m+1)}\langle\hat Y(p;\zeta^0_p),\hat Y(q;\zeta^0_q)\rangle}{\sqrt{\Theta(p)\Theta(q)}\prod_i(1-t^2+t^2\hat\sigma_i)^{1/2}}\ \mathbb E\big[j_p(X^c;\zeta^0_p)\,j_q(X^{t,c};\zeta^0_q)\,|\det H_{X^c}(p)|\,|\det H_{X^{t,c}}(q)|\big],\tag{4.1}$$
with $(X^c,X^{t,c})$ the regression version of $(X,X^t)$ given $(U_X(p),U_{X^t}(q))=0$.

### 4.3 Reduction to one base point

Let $\vartheta_p(z)$ be the density of $\exp_p^*dV_g$ with respect to Lebesgue measure in the frame $O_p$, for $|z|<2R_X$.

**Lemma 4.3.** There are $C_\Psi$ and $\Theta_{max}$ such that for $d\ge d_1$:
- (i) $|\Psi_d(p,q)|\le C_\Psi\,e^{-c_*\hat\rho_d(p,q)}\min(\rho_d(p,q),1)^{1-m}$ for $p\ne q$;
- (ii) for $|u|<R_X\sqrt d$: $\hat\rho_d(p,E_pu)=\rho_d(p,E_pu)=|u|$, and $E_p^*dV_d=\vartheta_p(u/\sqrt d)\,du$; moreover $\vartheta_p(0)=1$, $\vartheta_p$ is continuous, and $0<\vartheta_p\le\Theta_{max}$ on $\bar B(0,R_X)$, uniformly in $p$;
- (iii) $\hat\rho_d(p,q)\ge R_X\sqrt d$ and $\rho_d(p,q)\ge R_X\sqrt d$ whenever $q\notin B_{\mathbb RX}(p,R_X)$ (with $\rho_d=\infty$ across components).

Consequently $I_d(p):=\int_{\mathbb RX}\Psi_d(p,q)\,dV_d(q)$ satisfies $\sup_{p\in\mathbb RX,\,d\ge d_1}|I_d(p)|<\infty$, and
$$d^{-m/2}\operatorname{Var}N_d=\int_{\mathbb RX}I_d(p)\,dV_g(p).\tag{4.2}$$

*Proof.* (i) By Prop. 4.2, $\Theta\ge\frac12$ ([AV] Prop. 5.1(a)), Lemma 7.3 and Lemma 7.4: $|\Psi_d|\le2(2\pi)^{-(m+1)}c^H_mC^{(1)}_m\hat K\,\hat\sigma_2^{-(m-1)/2}$. Then use [AV] Prop. 5.1(b), (c). (ii) By (I2), $\exp_p$ maps $B(0,2R_X)$ diffeomorphically onto the metric ball $B_{\mathbb RX}(p,2R_X)$, so $\rho_g(p,\exp_pz)=|z|$ (Gauss lemma). With $u=\sqrt dz$, $dV_d=d^{m/2}dV_g$ and $dz=d^{-m/2}du$. The function $(O_p,z)\mapsto\vartheta_p(z)$ is smooth and positive on the compact set (orthonormal frame bundle of $(\mathbb RX,g)$)$\times\bar B(0,R_X)$. (iii) Within the component of $p$, $\hat\rho_d=\rho_d=\sqrt d\rho_g\ge\sqrt dR_X$. Across components $\hat\rho_d=\sqrt d\,\delta_0\ge\sqrt d\,\iota_X>\sqrt dR_X$ (DX3).

Bound: split the $q$-integral at $B_{\mathbb RX}(p,R_X)$. Inside, by (i)–(ii), it is at most $\Theta_{max}C_\Psi\int_{\mathbb R^m}e^{-c_*|u|}\max(|u|^{1-m},1)\,du<\infty$ ($m\ge2$). Outside, by (i) and (iii), it is at most $C_\Psi e^{-c_*R_X\sqrt d}d^{m/2}\operatorname{vol}_g(\mathbb RX)$, which is bounded and tends to $0$ uniformly in $p$. (4.2) is Prop. 4.2 with $dV_d(p)=d^{m/2}dV_g(p)$. $\square$ [proved]

The *localisation in $q$* uses only (I4) [MM15, Thm 0.1], through [AV] Prop. 5.1(b) and (2.1). This is the exact source of the off-diagonal bound $|E_d(x,y)|\le Cd^me^{-C'\sqrt d\,d_X(x,y)}$, with $d_X$ the distance of $(X,g)$; its hypotheses (complete, bounded geometry, $iR^L(\cdot,J\cdot)>\varepsilon g^{TX}$) hold for compact $X$ with positive $(L,h)$ and $g^{TX}=g$.

**Proposition 4.4 (pointwise limit at a fixed base point).** For every $p\in\mathbb RX$, every choice of $O_p,\zeta^0_p$, and every $u\in\mathbb R^m\setminus\{0\}$,
$$\Psi_d(p,E_p(u))\ \longrightarrow\ \Psi_\infty(u):=e^{-|u|^2/2}\int_0^1\mu^t_{0,u}\big(d_0\Phi_\infty\,d_u^t\Phi_\infty\big)\,dt\qquad(d\to\infty),$$
with $\mu^t_{0,u}$ and $d\Phi_\infty$ as in [KVL] §§2.2, 9.1 (Bargmann–Fock field on $\mathbb R^m$). (Proof in §§5–9.)

**Proof of Theorem V$_X$(a), given Proposition 4.4.** Fix $p$. By Lemma 4.3(ii), (iii),
$$I_d(p)=\int_{|u|<R_X\sqrt d}\Psi_d(p,E_pu)\,\vartheta_p(u/\sqrt d)\,du+O\big(d^{m/2}e^{-c_*R_X\sqrt d}\big).$$
The integrand tends to $\Psi_\infty(u)$ for every $u\ne0$ (Prop. 4.4; $\vartheta_p$ is continuous at $0$ with $\vartheta_p(0)=1$), and is dominated by $\Theta_{max}C_\Psi e^{-c_*|u|}\max(|u|^{1-m},1)\in L^1(\mathbb R^m)$. So $I_d(p)\to\int_{\mathbb R^m}\Psi_\infty=\sigma^2_{BF}(m)$, the last equality by [KVL] §9.3. By (4.2), the uniform bound of Lemma 4.3 and dominated convergence on $(\mathbb RX,dV_g)$, $d^{-m/2}\operatorname{Var}N_d\to\operatorname{vol}_g(\mathbb RX)\,\sigma^2_{BF}(m)$, and $g=\mathbf g$. $\blacksquare$ [proved, given Prop. 4.4]

*Remark (uniformity in $p$).* The plan asked for convergence of the Palm local fields uniformly in $p$. It is not needed: dominated convergence in $p$ uses only the uniform bound $\sup_{p,d}|I_d(p)|<\infty$, and that bound is uniform because the bounds of [AV] are. Prop. 4.4 is proved at each fixed $p$, along the moving points $q_d=E_p(u)$. The kernel convergence (Lemmas 8.1$_X$, 8.2$_X$(ii)) is in fact uniform in $p$, since (I3) and Lemma 8.0 are; the Skorokhod step in §9 is not made uniform.

---

## 5. Localisation on $\mathbb RX$ (factor 1)

**Lemma 5.2$_X$.** Let $d\ge d_1$, $\xi\in\Delta_{reg}$ with $C_0(\xi)=\{p\}$, $\zeta^0\in\mathbb RL^d_p$ a unit vector, and $R\in\{R_k\}$ with $R+1<R_X\sqrt d$. Let $g:=[s_\xi]_p$ on $\bar B_{R+1}$, in the chart $E_p$ and the real normal frame $\zeta_p$ with $\zeta_p(p)=\zeta^0$. If $0$ is a regular value of $g|_{\partial B_{r_1}}$ and of $g|_{\partial B_R}$, then $g$ is $R$-regular, and
$$\mathsf{Good}_R(g)\ \Longrightarrow\ j_p(\xi;\zeta^0)=\mathsf j_R(g).$$

*Proof.*
- *$R$-regularity.* Near $p$, $\zeta_p=\pm\zeta_\alpha$, so $g=\pm f_\xi\circ E_p$ there. Hence $g(0)=0$, $\nabla g(0)=0$, and $D^2g(0)=\pm H_\xi(p)$ in the frame $O_p$, which is invertible; these are $g_d$-normal coordinates. $E_p$ maps $\bar B_{R+1}$ diffeomorphically into $B_{\mathbb RX}(p,R_X)$ (since $R+1<R_X\sqrt d$), and $\zeta_p$ does not vanish there. As $C_0(\xi)=\{p\}$, $(g,\nabla g)\ne0$ on $\bar B_{R+1}\setminus\{0\}$. Condition (iii) of Def. 4.3 is the hypothesis.
- *Set-up.* Let $\varphi:=\varphi_p=s_{\hat Y(p;\zeta^0)}$ be the peak section ([AV] Lemma 3.3) and $b:=[\varphi]_p=k_{d,p}(\cdot,0)/\sqrt{k_{d,p}(0,0)}$, so $b(0)=\sqrt{k_{d,p}(0,0)}>0$. Unlike the sphere, $\nabla b(0)$ need not vanish. Put $f_s:=s_\xi+s\varphi=s_{\xi+s\hat Y(p;\zeta^0)}$; then $[f_s]_p=g+sb$ and $j_p(\xi;\zeta^0)=N(f_\kappa)-N(f_{-\kappa})$ for all small $\kappa>0$ (Lemma 4.1(b)).
- *$\kappa b$ is an admissible small positive perturbation.* For a parameter triple $(\delta,M_2,\mu)$ of $g$ (Def. 4.3), $\kappa b\in\mathcal P_R(g;\delta,M_2,\mu)$ for all small $\kappa>0$. Indeed $\|D^2(\kappa b)\|_{L^\infty(B_\delta)}\le\lambda_0/8$ and $\|\kappa b\|_{C^1(\bar B_{R+1})}<\mu/2$ for small $\kappa$, and $\kappa b(0)>\frac{2M_2}{\lambda_0^2}\kappa^2|\nabla b(0)|^2$ as soon as $\kappa<b(0)\lambda_0^2/(2M_2|\nabla b(0)|^2)$.
- *Regions.* $E:=E_p(\bar B_R)$, $I:=E_p(\bar B_{r_1})$, $A:=E\setminus\operatorname{int}I$, $O:=\mathbb RX\setminus\operatorname{int}E$. $O$ is a compact $m$-manifold with boundary $\partial E$; it contains every component of $\mathbb RX$ other than that of $p$. Nothing else about $O$ is used.

*Step 1 (outside the inner ball).* At $s=0$: $f_0=s_\xi$ has no level-$0$ critical point on $A\cup O$, as $C_0(\xi)=\{p\}\subset\operatorname{int}I$; and $Z(f_0)\cap\mathbb RX$ is transverse to $\partial I=E_p(\partial B_{r_1})$ and $\partial E=E_p(\partial B_R)$ by hypothesis. These conditions are open, so by compactness they hold for $|s|\le\kappa_1$. In local real unit frames, $\mathcal Z_A:=\{(x,s)\in A\times J:f_s(x)=0\}$ and $\mathcal Z_O$ (likewise) are $C^\infty$ manifolds with boundary, and their projections to $J=(-\kappa_1,\kappa_1)$ are proper submersions, also on the boundary. Ehresmann ([KV] Lemma 3.5′.E) on $A$ and on $O$, with the trivial fibrations of the zero sets on $\partial I$ and $\partial E$ (as in [KVL] Lemma 4.2), gives canonical bijections between $s=\kappa$ and $s=-\kappa$ of $\pi_0(Z\cap A)$, $\pi_0(Z\cap O)$, and the components of $Z$ on $\partial I$ and on $\partial E$, compatible with all incidences.

*Step 2 (inner ball).* Shrink $\kappa_1$ so that $\kappa b\in\mathcal P_R(g;\cdot)$ for $0<\kappa\le\kappa_1$. Then $Z(f_{\pm\kappa})\cap E=E_p(Z(g\pm\kappa b)\cap\bar B_R)$, and the local graph of $f_{\pm\kappa}$ at $p$ (pieces $Z\cap I$, $Z\cap A$, edges on $\partial I$, marks "meets $\partial E$") is $\Gamma(g\pm\kappa b;R)=\Gamma^\pm(g;R)$ (Lemma 4.4).

*Step 3 (global graph).* Lemma 4.0 applies to the pieces $Z\cap I$, $Z\cap A$, $Z\cap O$ of $Z(f_{\pm\kappa})\cap\mathbb RX$ (pairwise intersections $Z\cap\partial I$, $Z\cap\partial E$, and $\emptyset$). So $N(f_{\pm\kappa})=b_0(\mathcal G^\pm)$, where $\mathcal G^\pm$ consists of the local graph at $p$, the $O$-vertices, and the $\partial E$-edges. As in [KVL] Lemma 5.2, Step 3, the $a^\pm$ unmarked local components are whole components of $\mathcal G^\pm$, and $b_0(\mathcal G^\pm)=a^\pm+b_0(\mathcal Q^\pm)$.

*Step 4.* [KVL] Lemma 5.2, Step 4, verbatim: on $\mathsf{Good}_R(g)$, $\mathcal Q^+\cong\mathcal Q^-$. That step uses only Step 1's identifications and $c^\pm\le1$.

Hence $j_p(\xi;\zeta^0)=a^+-a^-=\mathsf j_R(g)$. $\square$ [proved]

**Remark 5.3 (the good event is local and Euclidean).** This is the check asked for in deliverable 2.
- $\mathsf{Good}_R(g)$ is a property of $g|_{\bar B_{R+1}}$ only: Def. 4.5 builds $\Gamma^\pm(g;R)$ from $g\pm p$ on $\bar B_R$, with $p\in\mathcal P_R(g;\cdot)$, a set defined by $g$ on $\bar B_{R+1}$.
- In Lemma 5.2$_X$ the rest of $\mathbb RX$ enters only through three facts: no level-$0$ critical points on $O$ for small $|s|$, transversality at $\partial E$, and Ehresmann on the compact manifold with boundary $O$. No topological property of $O$ or of $\mathbb RX$ is used: not connectedness, the number of components, $\pi_1$, $H_{m-1}$, orientability, or the triviality of $\mathbb RL^d$. Step 4 is graph-theoretic, and the outside graph is identified between the two signs whatever its shape.
- On $\mathbb S^m$, [KVL] Lemma 5.2 used the antipodal map (Step 2) and the separation $E_+\cap E_-=\emptyset$; neither is needed here. The only geometric input is that $E_p$ embeds $\bar B_{R+1}$, i.e. $R+1<R_X\sqrt d$.
- That $\mathsf{Good}_{R_k}$ eventually holds for the limit fields (Prop. 7.4) uses only that, after a compactly supported resolution, $G$ (resp. $h$) has at most one unbounded nodal component a.s. ([Sev23, Cor. 1.2] transferred by [Sev23, Lemma 2.4] and [KVL] Lemmas 7.1–7.3). This is a statement about the Bargmann–Fock field on $\mathbb R^m$. So is the identity $d_0\Phi_\infty=\mathsf j_R$ on $\mathsf{Good}$ ([KVL] Lemma 5.3).

---

## 6. Palm regularity on $\mathbb RX$

**Lemma 6.1$_X$.** There is $d_2\ge d_1$ such that the following holds for $d\ge d_2$. Fix $p\ne q$ in $\mathbb RX$, $t\in[0,1)$ and frames at $p$ and $q$. Let $(X^c,X^{t,c})$ be the regression version of $(X,X^t)$ given $V:=(U_X(p),U_{X^t}(q))=0$; here $\operatorname{Cov}V=\Sigma_t(p,q)>0$ ([AV] Prop. 7.2). Then:
- (i) almost surely $X^c\in\Delta_{reg}$ and $C_0(X^c)=\{p\}$;
- (ii) almost surely $X^{t,c}\in\Delta_{reg}$ and $C_0(X^{t,c})=\{q\}$;
- (iii) for each fixed $r\in(0,R_X\sqrt d)$, almost surely $Z(s_{X^c})\cap\mathbb RX\pitchfork\partial B_{g_d}(p,r)$ and $Z(s_{X^{t,c}})\cap\mathbb RX\pitchfork\partial B_{g_d}(q,r)$.

*Proof.* *Choice of $d_2$.* Let $\Gamma_{BF}$ be the covariance of the 2-jet $(F,\nabla F,\nabla^2F)(0)$ of the Bargmann–Fock field, non-degenerate by [AV] Lemma 5.3(iii), with smallest eigenvalue $\lambda_{BF}>0$. By [AV] Lemma 3.1(a) ($k=4$, $R_1=1$), the covariance of $(F_x,\nabla F_x,\nabla^2F_x)(0)$ is within $C/d$ of $\Gamma_{BF}$, uniformly in $x$. Take $d_2\ge d_1$ with $C/d_2\le\lambda_{BF}/2$. In $g_d$-normal coordinates, $(U_X(x),H_X(x))$ is $\pm(F_x,\nabla F_x,\nabla^2F_x)(0)$ up to the orthogonal frame change ([AV] proof of Lemma 7.3), so it is non-degenerate for $d\ge d_2$.

*Two rank computations (the $\bar t$-trick, [KVL] §2.5).*
- (R1) For $q'\in\mathbb RX\setminus\{p\}$, including $q'=q$, the conditional covariance of $U_X(q')$ given $V$ has rank $m+1$. Apply the trick with $Y_1=(U_X(q'),U_X(p))$, $Y_2=U_X(q)$ and $W=U_{\tilde X}(q)$ (independent of $(Y_1,Y_2)$, $\operatorname{Cov}W=A_q>0$). The rank of $\operatorname{Cov}(U_X(q'),U_X(p),U_{X^t}(q))$ is then $\operatorname{rank}\operatorname{Cov}(Y_1)+(m+1)=3(m+1)$, by [AV] Prop. 5.1(d). The rank of $\operatorname{Cov}V$ is $2(m+1)$, and the conditional rank is the difference. For $q'=q$ the trick still applies: the conditional covariance of $tY_2+\bar tW$ given $Y_1$ is $\bar t^2A_q>0$.
- (R2) For $q'\in\mathbb RX\setminus\{q\}$, including $q'=p$, the conditional covariance of $U_{X^t}(q')$ given $V$ has rank $m+1$. This is (R1) with the roles of $X$ and $X^t$ exchanged, using $(X,X^t)\overset d=(X^t,X)$.

(i) $U_{X^c}(p)=0$, so $p\in C_0(X^c)$.
- *Hessian.* The conditional law of $H_X(p)$ given $V$ is a non-degenerate Gaussian on $\operatorname{Sym}(m)$: by the trick with $Y_1=(H_X(p),U_X(p))$, non-degenerate for $d\ge d_2$, the vector $(H_X(p),U_X(p),U_{X^t}(q))$ is non-degenerate. Hence $H_{X^c}(p)$ is invertible a.s.
- *No other critical point at level $0$.* By (R1), on each compact $K\subset\mathbb RX\setminus\{p\}$ contained in a frame domain, the Gaussian vector $U_{X^c}(q')$ has a non-degenerate covariance depending continuously on $q'$. Its density is therefore bounded uniformly in $q'\in K$, and Bulinskaya ($\mathbb R^{m+1}$-valued $C^1$ field on an $m$-dimensional set) shows that a.s. it has no zero on $K$. Countably many such $K$ cover $\mathbb RX\setminus\{p\}$.

So $C_0(X^c)=\{p\}$ with a non-degenerate Hessian, i.e. $X^c\in\Delta_{reg}$.

(ii) The same, with (R2) and the Hessian of $X^t$ at $q$.

(iii) Fix $r$. $S_r:=\partial B_{g_d}(p,r)=E_p(\partial B_r)$ is a smooth $(m-1)$-sphere. At $q'\in S_r$, $(f_{X^c},\nabla_{tan}f_{X^c})(q')\in\mathbb R^m$ (local frames of $\mathbb RL^d$ and $TS_r$) is the image of $U_{X^c}(q')$ under an onto linear map. Its law is non-degenerate by (R1), since $q'\ne p$, with covariance continuous in $q'$. Bulinskaya on the $(m-1)$-manifold $S_r$ shows that $0$ is a.s. a regular value of $f_{X^c}|_{S_r}$, i.e. $Z\pitchfork S_r$. The sphere around $q$ is treated with $X^{t,c}$ and (R2); it does no harm if $p\in\partial B_{g_d}(q,r)$, because $U_{X^{t,c}}(p)$ is not conditioned to vanish. $\square$ [proved]

---

## 7. The Bargmann–Fock side

Unchanged from [KVL]: the BF Palm pair $(G,G^t)$ and $h=G^t(u+\cdot)$ (§6), Lemma 6.2, §7 (Lemmas 7.1–7.3, Prop. 7.4), Lemma 5.3 and §9.3. These concern only the Bargmann–Fock field on $\mathbb R^m$ and do not see $X$.

---

## 8. Local convergence at a fixed base point

**Lemma 8.0 (chart transitions).** Let $\mathbb F$ be the orthonormal frame bundle of $(\mathbb RX,g)$. For $O_p\in\mathbb F_p$ and $U,W\in B(0,R_X)\subset\mathbb R^m$, let $q(U):=\exp_p(O_pU)$, let $O_{q(U)}$ be the parallel transport of $O_p$ along $s\mapsto\exp_p(sO_pU)$, $s\in[0,1]$, and
$$\Phi(O_p;U,W):=O_p^{-1}\exp_p^{-1}\big(\exp_{q(U)}(O_{q(U)}W)\big).$$
Then $\Phi$ is $C^\infty$ on $\mathbb F\times B(0,R_X)^2$ and satisfies $\Phi(O_p;U,0)=U$ and $\Phi(O_p;0,W)=W$. For every $k$, $A\ge1$ and $u\in\mathbb R^m$, the map $\tau_d(w):=\sqrt d\,\Phi(O_p;u/\sqrt d,w/\sqrt d)$ satisfies
$$\|\tau_d-(u+\cdot)\|_{C^k(\bar B_A)}\le C_{k,A,|u|}\,d^{-1/2}\qquad\big(d\ge(2(A+|u|)/R_X)^2\big),$$
with $C_{k,A,|u|}$ independent of $p$ and $O_p$. Moreover $E_{q_d}(w)=E_p(\tau_d(w))$ for $|w|\le A$, where $q_d:=E_p(u)=q(u/\sqrt d)$ and $E_{q_d}$ uses the frame $O_{q_d}$.

*Proof.* $\rho_g(p,\exp_{q(U)}(O_{q(U)}W))\le|U|+|W|<2R_X$. By (I2) the map $(p,z)\mapsto(p,\exp_pz)$ is a diffeomorphism from $\{|z|<2R_X\}$ onto $\{(p,y):\rho_g(p,y)<2R_X\}$ (inverse function theorem and injectivity), so $\exp_p^{-1}$ is defined and smooth in $(p,y)$ there. The geodesic flow and parallel transport are solutions of smooth ODEs, so they are smooth in their initial data. Hence $\Phi$ is smooth, and its derivatives on $\mathbb F\times\bar B(0,R_X/2)^2$ are bounded ($\mathbb F$ is compact). The identities at $W=0$ and $U=0$ are immediate. Put $\mathcal R:=\Phi-U-W$, which vanishes at $U=0$ and at $W=0$. By Hadamard's lemma (§2.4), $\mathcal R(U,W)=\sum_{i,j}U_iW_jr_{ij}(U,W)$ with $r_{ij}$ smooth and with derivatives bounded uniformly in $O_p$ on $\bar B(0,R_X/2)^2$. Then
$$\tau_d(w)-u-w=\sqrt d\,\mathcal R(u/\sqrt d,w/\sqrt d)=d^{-1/2}\sum_{i,j}u_iw_j\,r_{ij}(u/\sqrt d,w/\sqrt d),$$
and every $w$-derivative of order $\le k$ of the right side is $O_{k,A,|u|}(d^{-1/2})$ on $\bar B_A$. Finally $E_{q_d}(w)=\exp_{q_d}(O_{q_d}w/\sqrt d)=\exp_p(O_p\Phi(O_p;u/\sqrt d,w/\sqrt d))=E_p(\tau_d(w))$. $\square$ [proved]

**Lemma 8.1$_X$ (frames and kernels at two nearby points).** Fix $p$, $O_p$, $\zeta^0_p$, $u\in\mathbb R^m$ and $A\ge1$. Put $q_d:=E_p(u)$, give $q_d$ the frame $O_{q_d}$ of Lemma 8.0, and set $\zeta^0_{q_d}:=\zeta_p(q_d)$. For $d\ge d(A,u)$:
- (a) $\zeta_{q_d}=\zeta_p$ on $B_{\mathbb RX}(p,R_X)$;
- (b) $[s]_{q_d}=[s]_p\circ\tau_d$ on $\bar B_A$ for every real section $s$;
- (c) $k_{d,q_d}(w,w')=k_{d,p}(\tau_dw,\tau_dw')$, and $\operatorname{Cov}([s_X]_p(v),[s_{X^t}]_{q_d}(w))=t\,k_{d,p}(v,\tau_dw)$;
- (d) in $C^k(\bar B_A^2)$, for every $k$: $k_{d,p}(v,v')\to e^{-|v-v'|^2/2}$, $k_{d,p}(\tau_dw,\tau_dw')\to e^{-|w-w'|^2/2}$ and $k_{d,p}(v,\tau_dw)\to e^{-|v-u-w|^2/2}$;
- (e) $\langle\hat Y(p;\zeta^0_p),\hat Y(q_d;\zeta^0_{q_d})\rangle=k_{d,p}(0,u)/\sqrt{k_{d,p}(0,0)k_{d,p}(u,u)}\to e^{-|u|^2/2}$.

*Proof.* (a) For $d_X(p,q_d)\le|u|/\sqrt d<R_X$, both frames are defined on $B_X(p,R_X)\supset B_{\mathbb RX}(p,R_X)$ ($d_X\le\rho_g$), and both are real unit sections of $\mathbb RL^d$ there ((I2)). $B_{\mathbb RX}(p,R_X)$ is connected, so by the parallel-frame fact they differ by a constant sign; they agree at $q_d$. (b) By Lemma 8.0, $E_{q_d}(w)=E_p(\tau_dw)\in B_{\mathbb RX}(p,R_X)$ for $|w|\le A$ and $d$ large; use (a) in the definition of $[s]_{q_d}$. (c) follows from (b) and (I1). (d) [AV] Lemma 3.1(a) at the base point $p$, with $R_1:=A+|u|+1$, composed with $\tau_d$ via Lemma 8.0 (chain rule). (e) In the trivialisation $\zeta_p$, $\langle E_d(p,q_d)\zeta^0_{q_d},\zeta^0_p\rangle=c_d^2k_{d,p}(0,u)$, while $|Y(p)|^2=E_d(p,p)=c_d^2k_{d,p}(0,0)$ and $|Y(q_d)|^2=E_d(q_d,q_d)=c_d^2k_{d,p}(u,u)$; then use (d). $\square$ [proved]

**Lemma 8.2$_X$ (Palm local fields).** Fix $p$, $t\in[0,1)$, $u\ne0$, $A\ge1$, and the frames of Lemma 8.1$_X$. Let $(X^c,X^{t,c})$ be the regression version of $(X,X^t)$ given $(U_X(p),U_{X^t}(q_d))=0$, and put $g_d:=[s_{X^c}]_p|_{\bar B_A}$ and $h_d:=[s_{X^{t,c}}]_{q_d}|_{\bar B_A}$. As $d\to\infty$:
- (i) $(g_d,h_d)\to(G,h)$ in law in $C^3(\bar B_A)^2$, with $(G,G^t)$ the BF Palm pair at $(0,u)$ and $h=G^t(u+\cdot)$ ([KVL] §6);
- (ii) $\Theta(p),\Theta(q_d)\to1$ and $\prod_i(1-t^2+t^2\hat\sigma_i(p,q_d))\to\det\Sigma^{BF}_t(u)>0$;
- (iii) $W_d:=|\det D^2g_d(0)|\,|\det D^2h_d(0)|=|\det H_{X^c}(p)|\,|\det H_{X^{t,c}}(q_d)|$, and $\sup_d\mathbb EW_d^2<\infty$.

*Proof.* $U_X(p)$ and $U_{X^t}(q_d)$ are $\operatorname{diag}(\pm1,O)$-images of the chart jets $(F_p,\nabla F_p)(0)$ and $(F^t_{q_d},\nabla F^t_{q_d})(0)$, where $F^t_{q_d}:=[s_{X^t}]_{q_d}$ ([AV] §1; $g_d$-normal coordinates). So the conditioning is on $V_d:=(F_p(0),\nabla F_p(0),F^t_{q_d}(0),\nabla F^t_{q_d}(0))=0$, the regression versions coincide, and $\det\Sigma_t(p,q_d)=\det\operatorname{Cov}V_d$.
- By Lemma 8.1$_X$(c)–(d), the covariance kernels of the unconditioned pair $(F_p,F^t_{q_d})$ on $\bar B_{A+1}^2$ converge in every $C^k$ to those of $(F,F^t(u+\cdot))$. So $\operatorname{Cov}V_d\to\Sigma^{BF}_t(u)$, which is invertible, and $A_p,A_{q_d}\to I$, which gives (ii): $\prod_i(1-t^2+t^2\hat\sigma_i)=\det\Sigma_t/(\det A_p\det A_{q_d})$ ([AV] proof of Prop. 7.2), and $\Theta$ is the determinant of a Schur complement of $A$.
- The regression formulas converge, so the covariance kernels of $(g_d,h_d)$ converge in $C^{2j}(\bar B_{A+1}^2)$, $j=4+\lceil m/2\rceil$, to those of $(G,h)$. Tightness in $C^3(\bar B_A)$ and convergence of the finite-dimensional distributions are then as in [KVL] Lemma 8.2 (Sobolev embedding, Arzelà–Ascoli; Gaussian vectors with converging covariances). This gives (i).
- (iii) The 2-jets at $0$ are Riemannian Hessians up to sign and orthogonal changes (normal coordinates at $p$ and at $q_d$). Every Hessian entry of $g_d$ and of $h_d$ has variance at most the unconditioned one, which is $\le4$ ([AV] Lemma 7.3, uniform in the base point; $X^t\sim N(0,I_D)$). So $\mathbb E|\det D^2g_d(0)|^4$ and $\mathbb E|\det D^2h_d(0)|^4$ are bounded by a constant depending only on $m$, and Cauchy–Schwarz bounds $\mathbb EW_d^2$. $\square$ [proved]

The kernel inputs of this section are exactly (I3) through [AV] Lemma 3.1(a): [DLM06, Thm 4.18′] (arXiv "Theorem 3.18′"), in the form of [Let19, Thm 3.5] and [MM07, Thm 4.2.1]. Hypotheses: $X$ compact Kähler with the metric of $\omega$, $(L,h)$ positive, real structures compatible ([Let19, §§2–3]). The constants are independent of the base point.

---

## 9. Proof of Proposition 4.4

Fix $p$, $O_p$, $\zeta^0_p$, $u\ne0$ and $t\in(0,1)$. Let $q_d:=E_p(u)$, with the frames of Lemma 8.1$_X$; for large $d$, $q_d\ne p$ and $\rho_d(p,q_d)=|u|$. By (4.1),
$$\varpi_t(p,q_d)=\frac{(2\pi)^{-(m+1)}\langle\hat Y(p;\zeta^0_p),\hat Y(q_d;\zeta^0_{q_d})\rangle}{\sqrt{\Theta(p)\Theta(q_d)}\prod_i(1-t^2+t^2\hat\sigma_i(p,q_d))^{1/2}}\ \mathcal E_d,\qquad\mathcal E_d:=\mathbb E\big[j_p(X^c;\zeta^0_p)\,j_{q_d}(X^{t,c};\zeta^0_{q_d})\,W_d\big].$$
Let $\mathcal E_\infty:=\mathbb E[d_0\Phi_\infty(G)\,d_u\Phi_\infty(G^t)\,W]$ as in [KVL] §9.1, so that $\mu^t_{0,u}(d_0\Phi_\infty d^t_u\Phi_\infty)=(2\pi)^{-(m+1)}(\det\Sigma^{BF}_t(u))^{-1/2}\mathcal E_\infty$.

Fix $R=R_k$, and let $d$ be large with $R+1<R_X\sqrt d$. Apply Lemma 8.2$_X$ with $A:=R+1$, and put $\mathsf{Good}_d:=\mathsf{Good}_R(g_d)\cap\mathsf{Good}_R(h_d)$ and $\mathsf{Good}:=\mathsf{Good}_R(G)\cap\mathsf{Good}_R(h)$.
- By Lemma 6.1$_X$ and Lemma 5.2$_X$, applied at $p$ (to $\xi=X^c$, $g=g_d$) and at $q_d$ (to $\xi=X^{t,c}$, $g=h_d$, chart $E_{q_d}$, frame $\zeta_{q_d}$): almost surely on $\mathsf{Good}_d$, $j_p(X^c;\zeta^0_p)\,j_{q_d}(X^{t,c};\zeta^0_{q_d})=\mathsf j_R(g_d)\mathsf j_R(h_d)$. Since $|j|\le1$ everywhere,
$$\big|\mathcal E_d-\mathbb E[\mathsf j_R(g_d)\mathsf j_R(h_d)W_d\mathbf 1_{\mathsf{Good}_d}]\big|\le\mathbb E[W_d\mathbf 1_{\mathsf{Good}_d^c}].$$
- The BF side, measurability, the Skorokhod coupling (now from Lemma 8.2$_X$(i)) and uniform integrability (Lemma 8.2$_X$(iii)) are exactly as in [KVL] §9.1. Thus $\mathbb E[\mathsf j_R\mathsf j_RW_d\mathbf 1_{\mathsf{Good}_d}]\to\mathbb E[\mathsf j_R(G)\mathsf j_R(h)W\mathbf 1_{\mathsf{Good}}]$, which is within $9\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$ of $\mathcal E_\infty$, and $\mathbb E[W_d\mathbf 1_{\mathsf{Good}^c_d}]\to\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$.

Hence $\limsup_d|\mathcal E_d-\mathcal E_\infty|\le10\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c_{R_k}}]$ for every $k$, and this tends to $0$ as $k\to\infty$ (Prop. 7.4, $W\in L^1$). With Lemma 8.1$_X$(e) and Lemma 8.2$_X$(ii),
$$\varpi_t(p,q_d)\ \longrightarrow\ e^{-|u|^2/2}(2\pi)^{-(m+1)}(\det\Sigma^{BF}_t(u))^{-1/2}\mathcal E_\infty=e^{-|u|^2/2}\mu^t_{0,u}\big(d_0\Phi_\infty d^t_u\Phi_\infty\big).$$
*Domination in $t$.* By Prop. 4.2, $\Theta\ge\frac12$, $\hat K\le1$, Lemma 7.3 and the pointwise bounds in the proof of [KV] Lemma 5.4′, together with [AV] Prop. 5.1(c) at $\rho_d=|u|$: $|\varpi_t(p,q_d)|\le C\,D_u(t)$, where
$$D_u(t):=(4/3)^{(m+1)/2}\mathbf 1_{t<1/2}+(1-t^2)^{-1/2}\big(c_1\min(|u|,1)^2/4\big)^{-m/2}\mathbf 1_{t\ge1/2}$$
is integrable on $[0,1)$ and independent of $d$. So $\Psi_d(p,q_d)\to\Psi_\infty(u)$. $\blacksquare$ [proved]

This completes the proof of Theorem V$_X$(a).

---

## 10. Parts (b) and (d)

### 10.1 Part (b): nodal domains
By [AV] Corollary D, for $d\ge d_1$, almost surely $\Omega_d-N_d\in[b_0(\mathbb RX)-\beta,\,b_0(\mathbb RX)]$ with $\beta=\dim H_{m-1}(\mathbb RX;\mathbb Z/2)$. A random variable with values in an interval of length $\beta$ has variance at most $\beta^2/4$, so by Minkowski's inequality $|\sqrt{\operatorname{Var}\Omega_d}-\sqrt{\operatorname{Var}N_d}|\le\beta/2$. With (a), $d^{-m/2}\operatorname{Var}\Omega_d\to\operatorname{vol}_{\mathbf g}(\mathbb RX)\sigma^2_{BF}(m)$. $\blacksquare$ [proved]

### 10.2 Part (d): the double cover
Let $\tilde\pi:\tilde X\to\mathbb RX$ be the double cover by unit vectors of $\mathbb RL$, with deck involution $\tau(e)=-e$; $\tilde X$ is a compact $m$-manifold with the metric $\tilde\pi^*g_d$. For $\xi\in\mathbb R^D$ put $\tilde f_\xi(e):=h^d(s_\xi(\tilde\pi e),e^{\otimes d})$, so $\tilde f_\xi\circ\tau=(-1)^d\tilde f_\xi$.
- (T1) For a unit section $\varepsilon$ of $\mathbb RL$ over an open $U\subset\mathbb RX$, $\varepsilon^{\otimes d}$ is a real unit frame of $\mathbb RL^d$ over $U$, and $\tilde f_\xi(\pm\varepsilon(x))=(\pm1)^d\langle s_\xi(x),\varepsilon(x)^{\otimes d}\rangle$. Hence $Z(\tilde f_\xi)=\tilde\pi^{-1}(Z(s_\xi)\cap\mathbb RX)$, and $e$ is a level-$0$ critical point of $\tilde f_\xi$ iff $\tilde\pi(e)\in C_0(\xi)$.
- Put $\tilde N(\xi):=b_0(Z(\tilde f_\xi))$ for $\xi\notin\Delta$ and $\tilde N:=0$ on $\Delta$; only the $L^\infty$ class matters below, apart from values off $\Delta$. Put $N^{conn}:=2N-\tilde N$. For $\xi\notin\Delta$, each component $C$ of $Z(s_\xi)\cap\mathbb RX$ has preimage a double cover of $C$, so either connected or two components exchanged by $\tau$. Hence $N^{conn}(\xi)$ is the number of components $C$ with $\tilde\pi^{-1}(C)$ connected, and $N\le\tilde N\le2N$.

**Lemma 10.1 (BV properties).** $\tilde N$ and $N^{conn}$ are bounded and Borel and locally constant on $\mathbb R^D\setminus\Delta$. At $\xi_0\in\Delta_{reg}$ they are constant on each side $\mathcal U_\pm$ of the boxes of [AV] Lemma 6.1(b), with jumps $|\tilde J|\le4$ and $|J^{conn}|\le6$. Hence the pivotal identity holds: $\operatorname{Var}\tilde N_d=\int_0^1\!\iint_{\Delta_{reg}^2}\tilde J(\xi)\tilde J(\eta)\langle\nu(\xi),\nu(\eta)\rangle\gamma_t$, and likewise for $N^{conn}$.

*Proof.* Boundedness: $\tilde N\le2M_d$. Local constancy: Ehresmann on $\tilde X$, as in [AV] Lemma 6.4(a), because $\{(e,\xi)\in\tilde X\times B:\tilde f_\xi(e)=0\}$ is a manifold ($\partial_\xi\tilde f_\xi(e)=\pm(\langle S_j(x),\varepsilon^{\otimes d}\rangle)_j\ne0$) and its projection to a ball $B\subset\mathbb R^D\setminus\Delta$ is a proper submersion. Borel: locally constant on the open set $\mathbb R^D\setminus\Delta$. Constancy on $\mathcal U_\pm$: these sides are connected and lie in $\mathbb R^D\setminus\Delta$.

*Jump bound.* Let $B$ be the small Morse ball around $p_0$ of [AV] Lemma 6.4(b) and $M':=\mathbb RX\setminus\operatorname{int}B$. For $\xi_\pm=\xi_0\pm\kappa\nu$ with small $\kappa>0$, Ehresmann on $M'$ ([AV] Lemma 6.4(b), Step 2) identifies the zero sets on $M'$ by an isotopy, which lifts to $\tilde\pi^{-1}(M')$. Components of $Z(s_{\xi_\pm})\cap\mathbb RX$ not meeting $B$ correspond bijectively, and corresponding components have isotopic preimages, so they contribute equally to $\tilde N(\xi_+)$ and $\tilde N(\xi_-)$. By the Morse model ((M1)–(M3) of [KV] Lemma 3.5′), $Z(s_{\xi_\pm})\cap B$ has at most two components. So on each side at most two components meet $B$, each contributing $1$ or $2$ to $\tilde N$; hence $|\tilde J|\le4$, and $|J^{conn}|\le2|J|+|\tilde J|\le6$.

The identity: the N096 argument needs only these properties together with (P3) ([AV] Lemmas 6.3, 6.5 and Cor. 6.2′(a)), as in Lemma 3.1′. $\square$ [proved]

**Lemma 10.2 (localisation on $\tilde X$, factor 2).** Under the hypotheses of Lemma 5.2$_X$, with $\tilde j_p(\xi;\zeta^0):=\lim_{\kappa\downarrow0}[\tilde N(\xi+\kappa\hat Y(p;\zeta^0))-\tilde N(\xi-\kappa\hat Y(p;\zeta^0))]$:
$$\mathsf{Good}_R(g)\ \Longrightarrow\ \tilde j_p(\xi;\zeta^0)=2\,\mathsf j_R(g)\quad\text{and}\quad j^{conn}_p(\xi;\zeta^0):=2j_p-\tilde j_p=0.$$

*Proof.* $E=E_p(\bar B_R)$ is a closed ball, so $\mathbb RL$ has a unit section $\varepsilon$ on a neighbourhood of $E$ and $\tilde\pi^{-1}(E)=\tilde E_+\sqcup\tilde E_-$ with $\tilde E_\pm:=\{\pm\varepsilon(x):x\in E\}$. Since $E$ is connected, $\varepsilon^{\otimes d}=\sigma\zeta_p$ on $E$ for a constant $\sigma\in\{\pm1\}$ (parallel-frame fact). In the chart $v\mapsto\pm\varepsilon(E_pv)$ of $\tilde E_\pm$, $\tilde f_{\xi+s\hat Y}$ reads $(\pm1)^d\sigma c_d\,(g+sb)$, whose zero set is that of $g+sb$. So the local graphs at both lifts $\pm\varepsilon(p)$ are $\Gamma(g\pm\kappa b;R)=\Gamma^\pm(g;R)$, computed directly, with no symmetry argument.

Let $\tilde I_\pm,\tilde A_\pm$ be the lifts of $I,A$, and $\tilde O:=\tilde\pi^{-1}(O)$. $\mathcal Z_{\tilde O}:=(\tilde\pi\times\mathrm{id})^{-1}(\mathcal Z_O)$ is a double cover of the manifold with boundary $\mathcal Z_O$, so Ehresmann applies on $\tilde O$ and on $\tilde A_\pm$ (Step 1). Steps 3–4 of [KVL] Lemma 5.2 apply with two local graphs, each handled separately in Step 4. Both carry the same condition $\mathsf{Good}_R(g)$. So $\tilde N(f_{\pm\kappa})=2a^\pm+b_0(\tilde{\mathcal Q}^\pm)$, with $\tilde{\mathcal Q}^+\cong\tilde{\mathcal Q}^-$ on $\mathsf{Good}_R(g)$. Then use Lemma 5.2$_X$ for $j_p$. $\square$ [proved]

**Proof of Theorem V$_X$(d).** Repeat §§4–9 with $\tilde{\mathbf j}_x:=\tilde j_x(\cdot;\zeta^0)\hat Y(x;\zeta^0)$, frame-free and with $|\tilde{\mathbf j}_x|\le4$. Then $|\tilde\varpi_t|\le16\hat Kp_t$, and Lemma 4.3 holds with $16C_\Psi$. In §9, Lemma 10.2 gives $\tilde j_p\tilde j_{q_d}=4\,\mathsf j_R(g_d)\mathsf j_R(h_d)$ on $\mathsf{Good}_d$, so $|\tilde{\mathcal E}_d-4\,\mathbb E[\mathsf j_R\mathsf j_RW_d\mathbf 1_{\mathsf{Good}_d}]|\le16\,\mathbb E[W_d\mathbf 1_{\mathsf{Good}_d^c}]$ and $\tilde{\mathcal E}_d\to4\mathcal E_\infty$. Hence $d^{-m/2}\operatorname{Var}\tilde N_d\to4\operatorname{vol}_{\mathbf g}(\mathbb RX)\sigma^2_{BF}(m)$. For $N^{conn}$ the jump weight vanishes on $\mathsf{Good}_d$ and $|j^{conn}|\le6$. So $|\mathcal E^{conn}_d|\le36\,\mathbb E[W_d\mathbf 1_{\mathsf{Good}^c_d}]$, $\limsup_d|\mathcal E^{conn}_d|\le36\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c_{R_k}}]\to0$, and $\operatorname{Var}N^{conn}_d=o(d^{m/2})$. $\blacksquare$ [proved]

*Checks.* For $X=\mathbb CP^m$, $\tilde X=\mathbb S^m$ and $\tilde N_d=N(f_n)$, so (d) gives $4\cdot\frac12|\mathbb S^m|\sigma^2_{BF}=2|\mathbb S^m|\sigma^2_{BF}$, which is item (6); and $N^{conn}_d=N_{self}$, so (d) also gives Corollary C.1. If $\mathbb RL|_M$ is trivial on a component $M$ of $\mathbb RX$, then $\tilde\pi^{-1}(M)$ is two copies of $M$ and $N^{conn}$ counts no component in $M$; the statement is consistent with that.

---

## 11. Literature

**Verdict: NEW AS FAR AS WE CAN TELL**, for both questions asked:
- a variance limit for $N_d$ on a real algebraic manifold $X\ne\mathbb CP^m$, $m\ge2$;
- a variance limit for even-degree Kostlan hypersurfaces of $\mathbb{RP}^m$, $m\ge3$.

We found no statement that $\lim_dd^{-m/2}\operatorname{Var}N_d$ exists for $m\ge2$, on any real projective manifold, in any degree sequence other than that of N094 item (6) (Kostlan, $m=2$ or odd $n$). We found no central limit theorem for $N_d$ ($m\ge2$) either. A negative search cannot prove absence.

**What is known.**
- *The case $m=1$.* Here components are points. Variance asymptotics of order $d^{1/2}$ for the number of real zeros of random real sections on real algebraic curves follow from Letendre–Puchol [LP19] (arXiv:1707.09771, Thms 1.6 and 1.8; the case of codimension equal to the dimension). Ancona–Letendre [AL21] (arXiv:1911.12182, Thm 1.9) prove a CLT for real projective curves. For Kostlan polynomials, Dalmao [Dal15] gives the variance asymptotics and a CLT. Theorem numbers are as reported by our search, not re-read here.
- *Real algebraic setting, $m\ge2$.* For the volume (and linear statistics) of $Z(s_d)\cap\mathbb RX$: variance asymptotics [Let19, Thm 1.6], [LP19]. For Betti numbers: expectations only [GW14, GW16]; Gayet's 2024 lecture notes and Lerario's 2024 survey (arXiv:2411.04705) mention no variance result for $b_0$. Also expectations only: Kişisel–Bayraktar (arXiv:2604.18350, large components and nests of Kostlan curves). Not probabilistic: Ancona–Cao (arXiv:2610.24134). Local functionals only (nodal volume, critical points): Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226), arXiv:2603.04588 (complex common zeros).
- *Component counts on compact manifolds.* Lower bounds only: [NS20] gives $\operatorname{Var}N\ge L^\sigma$ for regular isotropic ensembles on $\mathbb S^2$, not stated for Kostlan. Upper bounds from concentration: [NS09]. The law of large numbers: [NS16]. Gass–Marinucci–Peccati–Pistolato–Stecconi (arXiv:2512.17076, Cor 2.20) prove chaos cancellations for Betti numbers of uniform spherical harmonics, with no variance asymptotics for counts. Muirhead–Wigman [MW26] concern the volume of the giant component on $\mathbb S^2$.
- *Euclidean component counts.* [BMM24], [BMM25], [McA26] treat stationary fields on $\mathbb R^m$. McAuley [McA26, §2.5] names limit theorems on manifolds as future work and points to [BMR20] as a route (credited in N094 item (6)). Our route is the finite-dimensional identity of N096, not [BMR20].

**Searches done (Dec 21, 2026, 09:43–10:00 PT; delegated to a read-only background search that wrote only to `/tmp`; I checked the report and its verdicts).**
- *Web searches (14), exact phrases:* "variance number of connected components random real algebraic hypersurface asymptotic"; "central limit theorem Betti numbers random real algebraic hypersurfaces"; "variance nodal components Kostlan polynomial sphere asymptotic 2026"; "Bergman kernel random sections number of connected components variance limit"; "real projective manifold random hypersurface number of components fluctuations"; "Letendre variance Betti number"; "Ancona Letendre central limit theorem connected components"; "Gass Stecconi nodal components variance"; "limit theorems number of nodal domains compact manifold Gaussian"; "\"Fluctuations of the Nodal Number\" Two-Energy Planar Berry Random Wave Model"; "central limit theorem number of connected components Kostlan random polynomial zero set sphere"; "variance of the number of nodal domains random spherical harmonics asymptotic order"; "variance Betti numbers random real algebraic hypersurfaces open problem Gayet Welschinger d^{n/2} fluctuations 2025"; "arXiv 2026 central limit theorem number of components random real algebraic submanifolds line bundle Bergman kernel".
- *Works citing* [BMM24], [BMM25], [NS20], [McA26], [MW26], Ancona–Gass–Letendre–Stecconi, Ancona–Letendre (Anal. PDE 2025, arXiv:2307.10659), [Let19], [LP19], [GW14], [GW16], Gayet–Welschinger (J. Reine Angew. Math. 2014; Comm. Math. Phys. 2016). Two public citation indexes were used: 39 citing works from the first, before its free daily budget ran out, and the rest from the second. Together these gave 144 distinct citing titles, all screened, with abstracts opened when relevant. Also screened: all 71 titles from 2023–2026 among the 310 works citing [NS16], Sarnak–Wigman, and Gayet–Welschinger (Comm. Math. Phys.).
- *arXiv API (2023–2026, by date):* author queries Letendre, Ancona, Gass, Stecconi, McAuley, Muirhead, Gayet, Welschinger, Wigman, Beliaev, Sodin, Lerario, Vanneuville, Puchol; identifier lookups of 22 candidate papers, abstracts read.
- *Full texts read:* [McA26] v2 §§1.2, 2.5; [BMM24] v2 introduction and Thm 1.2; arXiv:2512.17076. *Inspected:* arXiv:2006.07730, 0706.2409, 1003.4237, 1608.05658, 1707.09771, 1911.12182, 2501.10226 (§1.5), 2411.04705, 2402.18219, 2603.04588, 2604.18350, and Gayet's lecture notes (2024).
- *Seen only through metadata:* the 2026 monograph of Armentano–Azaïs–Dalmao–De Castro–Delmas–León (chapter "Related Works") and the 2025 lecture-notes chapter of Estrade–Fournier. An auditor with access may wish to check these two.

**Credit.** The method is that of N094 items (5) and (6). [McA26, §2.5] anticipated manifold limit theorems. The new points here are:
- the base-point integral with the frame-free weight $\mathbf j_x$, which replaces rotation invariance;
- the localisation with factor $1$ on $\mathbb RX$;
- the use of dominated convergence in the base point in place of uniform Palm convergence;
- the double-cover count;
- for Kostlan, the even degrees when $m\ge3$ and the bound $o(n^{m/2})$ on the variance of the self-antipodal count.

---

## 12. Steps an auditor should attack hardest

1. **Prop. 4.2 (base-point form of Theorem P).** The identity $J(\xi)\nu(\xi)=\mathbf j_{p(\xi)}(\xi)$ (Lemma 4.1(b)): is the side into which $\hat Y(x;\zeta^0)$ points the side where $N=N_+$ in [AV] Lemma 6.4(b)? Also check the use of (★) on the positive and negative parts of a signed integrand, the finiteness that allows subtraction, and the frame independence of each factor of $\varpi_t$.
2. **Lemma 5.2$_X$, the perturbation.** On $\mathbb RX$ the peak section $b=[\varphi_p]_p$ need not have $\nabla b(0)=0$. Check that $\kappa b\in\mathcal P_R(g;\cdot)$ for small $\kappa>0$ (the middle condition $p(0)>\frac{2M_2}{\lambda_0^2}|\nabla p(0)|^2$), so that Lemma 4.4 gives $\Gamma(g\pm\kappa b)=\Gamma^\pm(g)$. Check that Steps 1–4 use nothing about $O=\mathbb RX\setminus\operatorname{int}E$ beyond compactness, regularity and Ehresmann (Remark 5.3).
3. **Lemmas 8.0–8.1$_X$ (moving second point).** Check $E_{q_d}=E_p\circ\tau_d$ with the transported frame, and $\zeta_{q_d}=\zeta_p$ on $B_{\mathbb RX}(p,R_X)$ given $\zeta^0_{q_d}:=\zeta_p(q_d)$. Check the $C^k$ rate $d^{-1/2}$ for $\tau_d$ (Hadamard), and that composing with $\tau_d$ preserves the $C^k$ convergence of [AV] Lemma 3.1(a).
4. **Lemma 6.1$_X$, the rank computations (R1) and (R2).** The edge cases are $q'=q$ in (R1) and $q'=p$ in (R2). Check the threshold $d_2$ for the 2-jet non-degeneracy (needs [AV] Lemma 3.1(a) with $k=4$).
5. **Dominated convergence (Lemma 4.3).** Check the uniformity in $p$ of $C_\Psi$ and $\Theta_{max}$, and the tail bound $\hat\rho_d\ge R_X\sqrt d$ off $B_{\mathbb RX}(p,R_X)$, including cross-component pairs ($\delta_0\ge\iota_X>2R_X$). Check that the majorant $e^{-c_*|u|}\max(|u|^{1-m},1)$ is integrable ($m\ge2$).
6. **Part (c), Step 1′.** Check Ehresmann on the quotient $O'=\pi(O)$ via the free involution on $\mathcal Z_O$. Check Lemma 3.1′ for $N_{self}=2N'-N$: one box family serves $N$ and $N'$, and the bound $|J_{self}|\le4$.
7. **Part (d), Lemma 10.1.** Check the jump bound $|\tilde J|\le4$: at most two components of the zero set meet the Morse ball, and preimage-connectivity is invariant under the Ehresmann isotopy on $M'$. Check the BV identity for $\tilde N$, which is defined only off $\Delta$.
8. **Normalisations.** Check $\mathbf g=\pi g_\omega=[AV]$'s $g$, and $\operatorname{vol}(\mathbb{RP}^m)=\frac12|\mathbb S^m|$. Check that the constant $\int\Psi_\infty$ is $\sigma^2_{BF}(m)$ exactly as identified in [KVL] §9.3; a factor-$2$ error would show up in the Kostlan check $4\cdot\frac12|\mathbb S^m|=2|\mathbb S^m|$ of §10.2.
9. **Literature.** The two items seen only through metadata (§11).

---

## 13. Proposed text for the N094 sheet (item number left as (N))

*New item, after the current last item of the list containing (5)–(6):*

```latex
\item[(N)] \emph{Variance asymptotics for real algebraic manifolds.} In the setting of (5), let $\mathbf g$ be the Riemannian metric
$\frac i2R^h(\cdot,J\cdot)$ restricted to $\R X$, where $R^h$ is the curvature of $(L,h)$ and $J$ the complex structure (for
$(\mathbb CP^m,\mathcal O(1),h_{FS})$, the quotient of the round metric of the unit sphere). Then
\[
\lim_{d\to\infty}d^{-m/2}\operatorname{Var}N_d=\operatorname{vol}_{\mathbf g}(\R X)\,\sigma^2_{BF}(m),
\]
with $\sigma^2_{BF}(m)>0$ as in (6), and the same limit holds for the number of components of $\R X\setminus Z(s_d)$. Let
$\tilde N_d$ be the number of components of the zero set of $e\mapsto h^d(s_d,e^{\otimes d})$ on the double cover $\tilde X$ of
$\R X$ formed by the unit vectors $e$ of $\R L$. Then $d^{-m/2}\operatorname{Var}\tilde N_d\to4\operatorname{vol}_{\mathbf g}(\R X)\,
\sigma^2_{BF}(m)$, and the number of components of $Z(s_d)\cap\R X$ whose preimage in $\tilde X$ is connected has variance
$o(d^{m/2})$. For $X=\mathbb CP^m$ ($\tilde X=\mathbb S^m$) the statement for $\tilde N_d$ is (6). For Kostlan's hypersurfaces
of $\R P^m$, (N) gives $n^{-m/2}\operatorname{Var}N_n\to\frac12|\mathbb S^m|\,\sigma^2_{BF}(m)$ along all $n$, for every $m\ge2$,
and the number of components of $Z(f_n)\subset\mathbb S^m$ invariant under $x\mapsto-x$ has variance $o(n^{m/2})$.
```

*Optional edits elsewhere.*
- In the summary at the top, replace "$\operatorname{Var}N_d\asymp d^{m/2}\asymp\E N_d$, also for nodal domains" by "$\operatorname{Var}N_d\sim\operatorname{vol}_{\mathbf g}(\R X)\,\sigma^2_{BF}(m)\,d^{m/2}$, with $\E N_d\asymp d^{m/2}$, also for nodal domains".
- In (6), after "for $m=2$ along all $n$ and for $m\ge3$ along odd $n$", add: "(along all $n$ by (N))".
- In the remark after (5), after "for even $n\ge4$ it fails, …", one may add: "but the defect $2N_n-N(f_n)$ has variance $o(n^{m/2})$ by (N)."

*Proof-sketch bullet for "Our progress" (after the bullet for (6)):*

```latex
\item \emph{The limit on real algebraic manifolds} (item (N)). The variance identity behind (5) becomes a signed two-point Kac--Rice
integral over pairs of base points of $\R X$. Its weight is the product of the jumps of $N_d$ in the directions of the peak sections at
the two points; it does not depend on the choice of local frames, so a non-trivial $\R L^d$ causes no difficulty. On an event of
probability close to $1$, the jump equals the jump of the number of components of the zero set in a ball of fixed radius $R$, in the
scale $d^{-1/2}$, around the singular point, now with factor $1$: there is one singular point, and the argument uses nothing about
$\R X$ outside the ball. At a fixed base point, the conditioned fields in normal charts at the two points converge to the conditioned
Bargmann--Fock pair, by the near-diagonal expansion of the Bergman kernel \cite{DLM06} and an explicit comparison of the two charts.
The two-point bounds behind (5), uniform in the base point, and the exponential decay \cite{MM15} give dominated convergence, first in
the second point and then in the base point, so the local limits need not be uniform in the base point. The limit is the integral of
(6), with $\operatorname{vol}_{\mathbf g}(\R X)$ in place of $\frac12|\mathbb S^m|$. For Kostlan's ensemble the argument runs directly on
$\R P^m$; applied to the number of self-antipodal components, whose jump vanishes on the good event, it gives the bound $o(n^{m/2})$.
On the double cover $\tilde X$ the jump is twice the local one, which gives the factor $4$. Nodal domains follow from the bound on
$\Omega_d-N_d$ recalled under (5).
```

*Novelty paragraph (to append to the list of novelty items):*

```latex
\item Item (N): we found no variance asymptotics for the number of components of random real algebraic hypersurfaces of a
real projective manifold of dimension $m\ge2$, including Kostlan's hypersurfaces of $\R P^m$ in even degree when $m\ge3$
(searches of Dec.~21, 2026). For $m=1$ the components are points, and variance asymptotics and a central limit theorem for
their number are known \cite{LP19,AL21}. The proof is that of (6), run on $\R X$ with an integral over the base point in place
of rotation invariance: the signed two-point formula behind (5), weighted by the jumps of the count on $\R X$; the
localization of the jumps with factor $1$ (one critical point per crossing, instead of an antipodal pair); the near-diagonal
expansion of the Bergman kernel \cite{DLM06} for the local limits, and its exponential decay \cite{MM15} for the domination.
New are the general $(X,L,h)$, the even degrees for Kostlan's ensemble when $m\ge3$, the double-cover count, and the bound
$o(n^{m/2})$ for the variance of the number of self-antipodal components.
```

*"What remains": replace the real-algebraic bullet by*

```latex
\item For real algebraic manifolds: a central limit theorem for $N_d$, with the normalization $d^{m/4}$ that (N) shows to be the
right one; effective constants.
```

*New bibliography entries (journal data as reported by the literature search; to be checked):*

```latex
\bibitem{LP19} T.~Letendre, M.~Puchol, \emph{Variance of the volume of random real algebraic submanifolds II}, Indiana Univ.\
Math.\ J.\ \textbf{68} (2019); arXiv:1707.09771.
\bibitem{AL21} M.~Ancona, T.~Letendre, \emph{Roots of Kostlan polynomials: moments, strong law of large numbers and central limit
theorem}, Ann.\ H.\ Lebesgue \textbf{4} (2021); arXiv:1911.12182.
```

*Audit-record line, once verified:* `item (N): \texttt{targets/algebraic-variance-limit/AUDIT.md}`.

---

## 14. References

Repository files: [KV] `targets/kostlan-variance/constructor_A.md`; [KVL] `targets/kostlan-variance-limit/constructor_A.md`; [AV] `targets/algebraic-variance/constructor_A.md`; N096 (the finite-dimensional pivotal identity).

- [AT07] R. J. Adler, J. E. Taylor, *Random Fields and Geometry*, 2007.
- [AL21] M. Ancona, T. Letendre, Roots of Kostlan polynomials: moments, strong law of large numbers and central limit theorem, Ann. H. Lebesgue 4 (2021); arXiv:1911.12182.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, A central limit theorem for the number of excursion set components of Gaussian fields, Ann. Probab. 52 (2024), 882–922; arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, A covariance formula for the number of excursion set components of Gaussian fields and applications, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745; arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, A covariance formula for topological events of smooth Gaussian fields, Ann. Probab. 48 (2020), no. 6, 2845–2893; arXiv:1811.08169.
- [Dal15] F. Dalmao, C. R. Math. Acad. Sci. Paris (2015): variance asymptotics and a CLT for the number of real zeros of Kostlan polynomials (as reported by the literature search; not re-read).
- [DLM06] X. Dai, K. Liu, X. Ma, On the asymptotic expansion of Bergman kernel, J. Differential Geom. 72 (2006), no. 1, 1–41; arXiv:math/0404494.
- [GW14] D. Gayet, J.-Y. Welschinger, Lower estimates for the expected Betti numbers of random real hypersurfaces, J. London Math. Soc. (2) 90 (2014), 105–120; arXiv:1303.3035.
- [GW16] D. Gayet, J.-Y. Welschinger, Betti numbers of random real hypersurfaces and determinants of random symmetric matrices, J. Eur. Math. Soc. 18 (2016), no. 4, 733–772; arXiv:1207.1579.
- [Let19] T. Letendre, Variance of the volume of random real algebraic submanifolds, Trans. Amer. Math. Soc. 371 (2019), no. 6, 4129–4192; arXiv:1608.05658.
- [LP19] T. Letendre, M. Puchol, Variance of the volume of random real algebraic submanifolds II, Indiana Univ. Math. J. 68 (2019); arXiv:1707.09771.
- [McA26] M. McAuley, Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association, arXiv:2601.04002 (v2, 25 Feb 2026).
- [MM07] X. Ma, G. Marinescu, *Holomorphic Morse Inequalities and Bergman Kernels*, Progr. Math. 254, 2007.
- [MM15] X. Ma, G. Marinescu, Exponential estimate for the asymptotics of Bergman kernels, Math. Ann. 362 (2015), no. 3–4, 1327–1347; arXiv:1310.3776.
- [MW26] S. Muirhead, I. Wigman, Probab. Theory Related Fields 194 (2026), 2099–2172; arXiv:2406.09659 (the giant excursion component on $\mathbb S^2$).
- [NS09] F. Nazarov, M. Sodin, On the number of nodal domains of random spherical harmonics, Amer. J. Math. 131 (2009), no. 5, 1337–1357; arXiv:0706.2409.
- [NS16] F. Nazarov, M. Sodin, Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278; arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, Fluctuations in the number of nodal domains, J. Math. Phys. 61 (2020), 123302.
- [Sev23] F. Severo, Uniqueness of unbounded component for level sets of smooth Gaussian fields, Int. Math. Res. Not. IMRN 2024, no. 11, 9002–9009; arXiv:2208.04340.

---

## 15. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 09:43 — bases read (plan, N094 sheet, [KVL] with its AUDIT.md, [AV] with its AUDIT.md, `targets/kodaira-lower-tail/constructor_A.md` §7′ (uniform local limit; consulted, not needed beyond [AV] Lemma 3.1), N095 item (15)); proof design for (a)–(d) fixed; literature search launched in the background (writes only to `/tmp/avl_lit/`).
- 09:47 — writing started.
- 09:52 — §§0–3 saved: part (c) complete (Theorem C, Corollaries C.1–C.3).
- 09:59 — §§4–10 saved: Theorem V$_X$(a), (b), (d).
- 10:01 — literature report checked (`/tmp/avl_lit/report.md`); §§11–15 written.
- 10:07 — header, STATUS and claim ledger finalised; Def. 4.1 extended by $0$ off $L_x$; proofreading pass of §§1–10; complete version saved.
- No numerics were run (`code_A/` is empty); no step of any proof uses numerics.
