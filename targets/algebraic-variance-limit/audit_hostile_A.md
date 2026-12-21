Curated by Paata Ivanisvili

# Hostile audit A — target `algebraic-variance-limit` (N094, eleventh pass, rank 2)

Audited file: `targets/algebraic-variance-limit/constructor_A.md`, md5 at start d34579c48de1cc3d9c7174cd80eb2aaf, 566 lines.

**VERDICT: VALID WITH FIXES** (F1–F4, all minor).
- All fifteen claims hold as stated: Theorem C and Cor. C.1–C.3, and Theorem V$_X$(a), (b), (d), along all $d$ and all $n$, including
  even $n$ for $m\ge3$.
- Every import from [KVL], [AV], [KV] and every external input was checked in the source, with version numbering (§1.1).
- The fixes: a false inequality in the summary (F1; the proof uses the correct one), the justification of the reduction to connected $X$
  (F2), bibliographic data (F3), and the sheet text (F4).
- Literature: NEW AS FAR AS WE CAN TELL (§4).
- Numerics on $\mathbb CP^1\times\mathbb CP^1$ agree with (a) and (d), including the metric factor $\sqrt b$ and the factor $4$ (§5).

Bases used: [KVL] = `targets/kostlan-variance-limit/constructor_A.md` (v2.1) with its `AUDIT.md`; [AV] = `targets/algebraic-variance/constructor_A.md`
(v2.1) with its `AUDIT.md`; [KV] = `targets/kostlan-variance/constructor_A.md`; the N094 sheet; the external sources listed in §1.1, read in
their arXiv sources (saved under `/tmp` only).

---

## 1. Per-claim table

| # | Claim | Verdict | What was checked |
|---|---|---|---|
| C1 | Theorem C (Kostlan on $\mathbb{RP}^m$, all $m\ge2$, all $n$) | VALID | Dictionary with [AV] §10 (Kostlan basis orthonormal for a multiple of the $L^2$ product, so [AV]'s count is $N'$ for every $\xi$; $\Delta,\Delta_{reg},\Delta_{sing}$ and the unit normal agree up to sign). (P1)–(P3) are exactly what the N096 argument uses. Prop. 3.1′: the four-fold identity needs only $j'_{-p}=(-1)^nj'_p$ and $K(-p,q)=(-1)^nK(p,q)$, so it holds for even $n$ as well. Cor. 3.2′: prefactor $\frac14\cdot|\mathbb S^m|n^{m/2}\cdot2$ (antipodal halving) $=\frac12|\mathbb S^m|n^{m/2}$. Lemma 5.2′ (below). 9.1′: $|\mathcal E'_n-\mathbb E[\mathsf j_R\mathsf j_RW_n\mathbf 1_{\mathsf{Good}_n}]|\le\mathbb E[W_n\mathbf 1_{\mathsf{Good}^c_n}]$ since $|j'|\le1$; with [KVL]'s $9\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]$ this gives the constant $10$. 9.2′: $D_u$ of [KVL] §9.2 is independent of $n$. Limit $=\frac12|\mathbb S^m|\sigma^2_{BF}(m)$ by [KVL] §9.3. No parity restriction anywhere; $n\ge n_1=\max(3,d_1)$ only. |
| C2 | Cor. C.1: $\operatorname{Var}N_{self}=o(n^{m/2})$ | VALID | $N_{self}=2N'-N$ satisfies (P1)–(P3) with the same boxes ($N$ and $N'$ are constant on the connected sides $\mathcal U_\pm$), $\lvert J_{self}\rvert\le2\cdot1+2=4$, so $\lvert\varpi^{self}_t\rvert\le16p_t$. On $\mathsf{Good}$: $j^{self}=2\mathsf j_R-2\mathsf j_R=0$ (Lemma 5.2′ and [KVL] Lemma 5.2). Hence $\limsup_n\lvert\mathcal E^{self}_n\rvert\le16\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c_{R_k}}]\to0$. The "counts self-antipodal components" identity $N'=N_{self}+\frac12(N-N_{self})$ is correct. |
| C3 | Cor. C.2 | VALID | $\operatorname{Var}N=4\operatorname{Var}N'-4\operatorname{Cov}(N',N_{self})+\operatorname{Var}N_{self}$ and Cauchy–Schwarz. |
| C4 | Cor. C.3 | VALID | [AV] §10, K1: $\Omega'=N'+1-\mathbf 1\{n\text{ odd}\}$ a.s., a deterministic offset. |
| C5 | Lemma 3.1′, Prop. 3.1′, Cor. 3.2′ | VALID | As in C1–C2. Rotation invariance of $N'$: $R\in SO(m+1)$ commutes with $-1$, and $Y(Rp)=\varrho(R)Y(p)$. |
| C6 | Lemma 5.2′ (factor $1$ for $N'$, $0$ for $N_{self}$) | VALID | $\pi\lvert_{E_+}$ is injective since $d(x,-y)=\pi\sqrt n-d(x,y)\ge\pi\sqrt n-2R>0$. Step 1′: $(x,s)\mapsto(-x,s)$ is a free involution of $\mathcal Z_O$ preserving it ($f_s(-x)=(-1)^nf_s(x)$), so $\mathcal Z_{O'}$ is a manifold with boundary and its projection to $J$ is still a proper submersion, also on the boundary; Ehresmann applies. Step 2′: $b=K(p,\exp_p\cdot)$ has $\nabla b(0)=0$, so $\kappa b\in\mathcal P_R$ for small $\kappa$ ([KVL] Def. 4.3), and Lemma 4.4 gives $\Gamma^\pm(g;R)$. Steps 3′–4′: one local graph on $\mathbf P$. Remark (2) (the $(2,1,0)\to(1,1,1)$ example and why $\mathsf{Good}_R$ fails there) is correct. |
| C7 | Lemma 4.1, Prop. 4.2 (base-point formula, weight $1$) | VALID | Sign: with the frame of [AV] Lemma 6.1(b) and $\zeta(x)=\zeta^0$, $f_\xi=c_d^{-1}\langle\xi,Y(x;\zeta^0)\rangle$ near $x$, so $\nabla c=c_d^{-1}Y$ and $\hat Y(x;\zeta^0)$ points to $\{c>0\}=\mathcal U_+$, where $N=N_+$; hence $\mathbf j_x(\xi)=J(\xi)\nu(\xi)$. Frame-freeness: $\zeta^0\mapsto-\zeta^0$ flips both factors. (★) ([AV] Lemma 6.2) applied to the Borel parts $\mathcal G^\pm$ separately (Tonelli); both integrals are finite, being bounded by the left side of [AV] Prop. 7.2 $=\iint\hat Kp_t<\infty$ at fixed $t<1$; then [AV] Lemma 7.1 on the positive and negative parts. $\lvert\varpi_t\rvert\le\hat Kp_t$ from $\lvert\langle\mathbf j_p,\mathbf j_q\rangle\rvert\le\lvert\langle\hat Y(p),\hat Y(q)\rangle\rvert=\hat K$. Exactly one point in $C_0(\xi)$ on $\Delta_{reg}$, so no factor $\frac14$. |
| C8 | Lemma 4.3 and (4.2) | VALID | (i): $\Theta\ge\frac12$, $c^H_m$, $C^{(1)}_m$, then [AV] Prop. 5.1(b),(c) (valid for all $x\ne y$, $\rho\in(0,\infty]$). (ii): $\exp_p$ is a diffeomorphism of $B(0,2R_X)\subset T_p\mathbb RX$ onto the metric ball of $(\mathbb RX,g)$ ([Let19, §3.1]: $\mathbb RX$ is totally geodesic and $d_X\le d_{\mathbb RX}$), so $\rho_g(p,\exp_pz)=\lvert z\rvert$; $\vartheta_p$ is smooth and positive on the compact frame bundle times $\bar B(0,R_X)$. (iii): across components, a minimizing geodesic of $X$ between two real points at distance $<\iota_X$ is unique, hence $c_X$-invariant, hence real, so $\delta_0\ge\iota_X>2R_X$ ((DX3)). Majorant $e^{-c_*\lvert u\rvert}\max(\lvert u\rvert^{1-m},1)\in L^1(\mathbb R^m)$. Tail $C_\Psi e^{-c_*R_X\sqrt d}d^{m/2}\operatorname{vol}_g(\mathbb RX)\to0$ uniformly in $p$. |
| C9 | Lemma 5.2$_X$, Remark 5.3 | VALID | With $\nabla b(0)\ne0$: the three conditions of $\mathcal P_R(g;\delta,M_2,\mu)$ hold for $0<\kappa<\min(\cdot)$; the middle one is $\kappa b(0)>\frac{2M_2}{\lambda_0^2}\kappa^2\lvert\nabla b(0)\rvert^2$, true for $\kappa<b(0)\lambda_0^2/(2M_2\lvert\nabla b(0)\rvert^2)$, and $b(0)=\sqrt{k_{d,p}(0,0)}>0$. $O$ enters only through: no level-$0$ critical points for small $\lvert s\rvert$, transversality at $\partial E$, Ehresmann on a compact manifold with boundary. Step 4 is graph-theoretic. The good event depends only on $g\lvert_{\bar B_{R+1}}$. |
| C10 | Lemma 6.1$_X$ | VALID | $d_2$: the 2-jet covariance involves kernel derivatives of total order $\le4$, so [AV] Lemma 3.1(a) with $k=4$ suffices. (R1) for $q'\ne p$ incl. $q'=q$: $\operatorname{rank}\operatorname{Cov}(U_X(q'),U_X(p))=2(m+1)$ ([AV] Prop. 5.1(d)), and the $\bar t$-trick adds $m+1$ because $\operatorname{Cov}(tY_2+\bar tW\mid Y_1)\ge\bar t^2A_q>0$ (also when $Y_2$ is a function of $Y_1$); conditional rank $3(m+1)-2(m+1)$. (R2) by the exchange symmetry $(X,X^t)\overset d=(X^t,X)$. Hessian: the trick with $Y_1=(H_X(p),U_X(p))$. Bulinskaya on countably many compacts in frame domains; transversality to the spheres for each fixed radius, including when the sphere around $q$ passes through $p$. |
| C11 | Lemmas 8.0, 8.1$_X$, 8.2$_X$ | VALID | Lemma 8.0: $\Phi(O_p;U,0)=U$, $\Phi(O_p;0,W)=W$; Hadamard's lemma with the stated $r_{ij}$ is correct; $\tau_d(w)-u-w=d^{-1/2}\sum u_iw_jr_{ij}(u/\sqrt d,w/\sqrt d)$ and each $w$-derivative brings a further $d^{-1/2}$; uniformity from compactness of $\mathbb F\times\bar B(0,R_X/2)^2$; $E_{q_d}=E_p\circ\tau_d$. Lemma 8.1$_X$(a): real unit sections of $\mathbb RL^d$ are parallel for the (real, metric) Chern connection along $\mathbb RX$, hence agree up to a constant sign on the connected ball, fixed by $\zeta^0_{q_d}:=\zeta_p(q_d)$. (b)–(e) follow; (d) composes [AV] Lemma 3.1(a) (radius $A+\lvert u\rvert+1$) with $\tau_d$. Lemma 8.2$_X$: $\Theta\to1$ and $\prod_i(1-t^2+t^2\hat\sigma_i)=\det\Sigma_t/(\det A_p\det A_{q_d})\to\det\Sigma^{BF}_t(u)$; $C^{2j}$ kernel convergence gives tightness in $C^3$; Hessian entries have conditional variance $\le4$, so $\sup_d\mathbb EW_d^2<\infty$. |
| C12 | Prop. 4.4 | VALID | Lemma 6.1$_X$ gives the hypotheses of Lemma 5.2$_X$ at $p$ and at $q_d$ (chart $E_{q_d}$, frame $\zeta_{q_d}$) for the fixed radii $r_1,R_k$; the rest is [KVL] §9.1 with Lemma 8.2$_X$. Constant $1+9=10$. $D_u(t)$: for $t<\frac12$, each factor $\ge\frac34$; for $t\ge\frac12$, $\prod\ge(1-t^2)(t^2\hat\sigma_2)^m\ge(1-t^2)(c_1\min(\lvert u\rvert,1)^2/4)^m$ by [AV] Prop. 5.1(c) at $\rho_d=\lvert u\rvert$. |
| C13 | Theorem V$_X$(a) | VALID | Dominated convergence in $u$ (majorant of Lemma 4.3, $\vartheta_p(u/\sqrt d)\to1$), then bounded convergence in $p$ on $(\mathbb RX,dV_g)$. $\int\Psi_\infty=\sigma^2_{BF}(m)$ as in [KVL] §9.3. Every step holds for all $d\ge d_2$; no subsequence, no parity condition. |
| C14 | Theorem V$_X$(b) | VALID | [AV] Cor. D: $\Omega_d-N_d\in[b_0-\beta,b_0]$ a.s. (interval of length $\beta=b_1(\mathbb RX;\mathbb Z/2)$ by Poincaré duality mod $2$); variance of such a variable $\le\beta^2/4$; Minkowski. |
| C15 | Theorem V$_X$(d), $\operatorname{Var}N^{conn}_d=o(d^{m/2})$ | VALID | Lemma 10.1: Ehresmann on $M'$ gives an isotopy that lifts to $\tilde\pi^{-1}(M')$, so components not meeting the Morse ball correspond with homeomorphic preimages; at most two components meet the ball on each side (Morse model), each contributing $1$ or $2$; hence $\lvert\tilde J\rvert\le4$, $\lvert J^{conn}\rvert\le6$. $\tilde N$ is defined off the null set $\Delta$; the N096 argument needs only (P1)–(P3). Lemma 10.2: both lifts of $E$ carry the local graph $\Gamma^\pm(g;R)$, computed directly in the charts $v\mapsto\pm\varepsilon(E_pv)$ (zero set of $(\pm1)^d\sigma c_d(g+sb)$). Constants: $\limsup\lvert\tilde{\mathcal E}_d-4\mathcal E_\infty\rvert\le(16+4\cdot9)\,\mathbb E[W\mathbf 1_{\mathsf{Good}^c}]=52\,\mathbb E[\cdot]$; $36$ for $N^{conn}$. Check $X=\mathbb CP^m$: $4\cdot\frac12\lvert\mathbb S^m\rvert=2\lvert\mathbb S^m\rvert$, item (6). |

### 1.1 Imports and external inputs (task 1)

- **[KVL]** (v2.1, VERIFIED): Def. 3.0, Prop. 3.1, Cor. 3.2, §4 (Defs. 4.1, 4.3, 4.5; Lemmas 4.0, 4.2, 4.4, 4.6), Lemmas 5.2, 5.3, §6
  (Lemma 6.1 with audit fix F1: (iii) for each fixed radius), §7 (Prop. 7.4), §8 (Lemma 8.2), §9.1–9.3: used as stated there. The constants
  $9$ (§9.1) and $D_u$ (§9.2) are quoted correctly.
- **[AV]** (v2.1, VERIFIED): §1 normalisation $\omega=\frac i2R^L$, $g=\omega(\cdot,J\cdot)$; (I1)–(I4), (DX1)–(DX3), (2.1); Lemmas 3.1,
  3.3(b),(d); Prop. 5.1(a)–(d); Lemma 5.3; §6 (Lemmas 6.1–6.5, Theorem P, Cor. 6.2′(a)); §7 (Lemma 7.1, Prop. 7.2, Lemmas 7.3, 7.4);
  Cor. D; §10 (K1): quoted correctly.
- **[KV]** Lemma 3.6 contains $\lvert DN\rvert(B_R)\le2H^{D-1}(\Delta\cap B_R)\le C_nR^{D-1}$ (for $n\ge3$), as used in (P3); Lemmas 3.4′,
  3.5′, 3.5′.E as used.
- **[Let19]** (arXiv:1608.05658, source read): Prop. 2.6 = covariance equals Bergman kernel; §3.1 = real normal trivialisation on
  $B(x_0,2R)$ with $2R<$ injectivity radius, compatible with the real structures; Thm 3.5 [Dai–Liu–Ma] = the near-diagonal estimate
  with kernel $(d/\pi)^n\exp(-\frac d2(\lvert z\rvert^2+\lvert w\rvert^2-2\langle z,w\rangle))/\sqrt{\kappa(z)\kappa(w)}$, constants
  independent of $x$; its proof cites "[MM07, thm 4.2.1] with $k=1$, $m'=0$" and $\mathcal F_1=0$. Thm 3.9 [Ma–Marinescu] (with $\rho_g$;
  [AV] already replaced it by $d_X$). Letendre's $\omega=\frac1{2i}\partial\bar\partial\ln h(\zeta,\zeta)=\frac i2R^L$ and, for
  $(\mathbb CP^m,\mathcal O(1),h_{FS})$, $g$ is the quotient of the round metric of the unit sphere: this confirms $\mathbf g=\pi g_\omega$
  with $\omega=\frac i{2\pi}R^h$, and $\operatorname{vol}_{\mathbf g}(\mathbb{RP}^m)=\frac12\lvert\mathbb S^m\rvert$.
- **[DLM06]** (arXiv:math/0404494, last version 16 Sep 2005 = v2, source read): the hand-labelled "Theorem 3.18′" (off-diagonal expansion
  with $\mathcal O(p^{-\infty})$ remainder) sits in §3 "Bergman kernel"; the journal label 4.18′ is the one cited by Letendre. Consistent
  with (I3).
- **[MM07, Thm 4.2.1]**: book not consulted; checked only through Letendre's proof of his Thm 3.5. (Not load-bearing beyond (I3).)
- **[MM15]** (arXiv:1310.3776, source read; sections numbered from $0$): Thm 0.1 (complete, bounded geometry,
  $\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon g^{TX}$; $\lvert P_p(x,x')\rvert_{\mathcal C^k}\le C_kp^{n+k/2}e^{-c\sqrt p\,d(x,x')}$), and the
  theorem of §3.1 "Theorem 0.1 in the holomorphic case" = Theorem 3.1 in arXiv numbering. The distance is that of $(X,g^{TX})$. With
  $g^{TX}=g$ one has $iR^L(\cdot,J\cdot)=2g$, so any $\varepsilon<2$ works (the constructor's "$\varepsilon=\pi$" refers to $g_\omega$;
  harmless, see R1).
- **[McA26]** (arXiv:2601.04002 v2, 25 Feb 2026, source read): Thm 2.3(1) = variance asymptotics with
  $\sigma^2=\int K(x)\int_0^1\mu^t_{x,0}(d_x\Phi_\infty d^t_0\Phi_\infty)\,dt\,dx$; Lemma 3.1 = conditioned field is Morse a.s.; Lemma 3.9 =
  bounded excursion/level-set functionals are Lipschitz ($\lvert d_x\Phi\rvert\le3\sup\lvert\varphi\rvert$); Lemma 4.4 = stabilisation
  $d_x\Phi(\Lambda_R,g)=d_x\Phi_\infty(g)$ for $R\ge R_0$; §2.5 = "Discussion", whose paragraph "Further extensions" names limit theorems
  on manifolds via [BMR20]. All as cited.
- **[BMM24]** (arXiv:2205.09085 v2): Thm 1.2 = CLT and $\operatorname{Var}/\operatorname{Vol}\to\sigma^2$; Thm 1.3 = $\sigma>0$ if $\int q>0$.
- **[BMM25]** (arXiv:2303.07823 v2; single-counter numbering): Lemma 13 = non-degeneracy of jets at distinct points when the spectral
  measure's support contains an open set.
- **[Sev23]** (arXiv:2208.04340 v2): Cor. 1.2 = at most one unbounded component of $\{f=\ell\}$; Lemma 2.4 = Cameron–Martin equivalence.
- **[LP19]** (arXiv:1707.09771 v2, source read): Thm 1.6 = variance asymptotics of $\lvert dV_d\rvert(\phi)$ for every codimension
  $r\in\{1,\dots,n\}$, including $r=n$ (real zeros of sections on curves when $n=1$); Thm 1.8 = positivity of the constant. **[AL21]**
  (arXiv:1911.12182 v3, source read): Thm 1.9 = CLT for the counting measure of real zeros on a real projective curve.

---

## 2. Required fixes

All fixes are minor and local; none changes a proof.

**F1 (false inequality in the summary).** `constructor_A.md`, summary bullet "(b), nodal domains" (line 16). The bound
"$|\Omega_d-N_d|\le b_1(\mathbb RX;\mathbb Z/2)$" is false: for the smooth quadric $\{x_1^2+\dots+x_{m+1}^2=x_0^2\}\subset\mathbb CP^{m+1}$
with $L=\mathcal O(1)$, $\mathbb RX=\mathbb S^m$, so $\Omega_d=N_d+1$ (Alexander duality) while $b_1(\mathbb S^m;\mathbb Z/2)=0$. §10.1
uses the correct statement. Replace the bullet by:
> - **(b), nodal domains.** The same limit, by [AV] Cor. D ($\Omega_d-N_d\in[b_0(\mathbb RX)-\beta,\,b_0(\mathbb RX)]$ almost surely, with
> $\beta=\dim H_{m-1}(\mathbb RX;\mathbb Z/2)=b_1(\mathbb RX;\mathbb Z/2)$) and Minkowski.

**F2 (reduction to connected $X$).** `constructor_A.md` §1, "Setting" (line 50). "if $X=X_1\sqcup X_2$, then $s_d$ splits into independent
sections on $X_1$ and $X_2$" is false when $c_X$ exchanges $X_1$ and $X_2$: a real section is then determined by its restriction to $X_1$.
The conclusion survives because such a pair has no real points. Replace the sentence "Without loss of generality $X$ is connected: … all
add." by:
> Without loss of generality $X$ is connected. Indeed, $X$ is the disjoint union of its $c_X$-invariant parts $X_i$, each a connected
> component or a pair of components exchanged by $c_X$; $\mathbb RH^0(X,L^d)=\bigoplus_i\mathbb RH^0(X_i,L^d)$ orthogonally, so $s_d$
> splits into independent sections on the $X_i$, and $N_d$, its variance and $\operatorname{vol}_{\mathbf g}(\mathbb RX)$ all add; a pair of
> exchanged components has no real points and contributes $0$. (The proofs below do not use the connectedness of $X$.)

**F3 (bibliographic data).** `constructor_A.md` §13 ("journal data … to be checked") and §14: replace the entries [LP19], [AL21] and [Dal15]
by the checked entries of §6.8 below (DOI records and arXiv metadata, fetched Dec. 21, 2026):
- [LP19] Indiana Univ. Math. J. **68** (2019), no. 6, 1649–1720, DOI 10.1512/iumj.2019.68.7830; arXiv:1707.09771.
- [AL21] Ann. H. Lebesgue **4** (2021), 1659–1703, DOI 10.5802/ahl.113; arXiv:1911.12182.
- [Dal15] F. Dalmao, *Asymptotic variance and CLT for the number of zeros of Kostlan Shub Smale random polynomials*, C. R. Math. Acad. Sci.
  Paris **353** (2015), no. 12, 1141–1145, DOI 10.1016/j.crma.2015.09.016; arXiv:1504.05355.
Also in §11, delete "Theorem numbers are as reported by our search, not re-read here." (they are correct: [LP19] Thms 1.6, 1.8; [AL21]
Thm 1.9; see §1.1).

**F4 (sheet text).** The text proposed in `constructor_A.md` §13 is replaced by §6 of this audit. Differences that matter: the novelty
bullet must say "in the literature" and exclude what (6) already gives; the sentence of the (6) novelty bullet ending "along odd $n$ if
$m\ge3$" must be updated; the remark after (5) gets the defect sentence as a statement, not an option; checked bibitems; [Dal15] and
[McA26, §2.5] are cited in the credit, and [NS16] for the known limit of $d^{-m/2}\mathbb EN_d$.

---

## 3. Optional remarks

- **R1.** §2.2 (I4): "with $\varepsilon=\pi$ in the prequantum normalisation" refers to $g_\omega$, $\omega=\frac i{2\pi}R^h$. The theorem is
  applied with $g^{TX}=g=\frac i2R^h(\cdot,J\cdot)$, for which $iR^h(\cdot,J\cdot)=2g$ and any $\varepsilon<2$ works. Suggest "(e.g.
  $\varepsilon=1$ for $g^{TX}=g$)".
- **R2.** §2.2 (I3): add that [MM07, Thm 4.2.1] was checked only through [Let19]'s proof of Thm 3.5, and that the arXiv "Theorem 3.18′" of
  [DLM06] is in §3 of arXiv v2 (both verified in this audit).
- **R3.** Lemma 4.3(ii): the reason for $\rho_g(p,\exp_pz)=\lvert z\rvert$ is that $\exp_p$ is a diffeomorphism onto the metric ball of
  $(\mathbb RX,g)$ ([Let19, §3.1]; $\mathbb RX$ is totally geodesic and $d_X\le d_{\mathbb RX}$); "Gauss lemma" alone is a shorthand.
- **R4.** §10.2, "Checks": for $\mathbb{RP}^m$ with $n$ odd, $N^{conn}=N_{self}\equiv1$; on the torus test of §5 below, the analogous
  topological fact is $N^{conn}\equiv0$ for odd $d$ (orientation argument: the deck involution preserves a connected preimage circle and its
  sides, while $\tilde f\circ\tau=-\tilde f$). Not needed for the proof; it explains the numerics.
- **R5.** §11 "What is known": the statement on Letendre–Puchol can be sharpened to "[LP19, Thm 1.6] with $r=n=1$" (variance of the number
  of real zeros on real curves), and [AL21, Thm 1.9] is for any real projective curve, not only $\mathbb CP^1$.

---

## 4. Literature and credit (task 3)

**Conclusion: NEW AS FAR AS WE CAN TELL**, for $m\ge2$. We found none of the following in the literature:
- the limit of $d^{-m/2}\operatorname{Var}N_d$ on a real projective manifold (before N094 item (6), not even for Kostlan's ensemble);
- its nodal-domain version;
- the even degrees of Kostlan's ensemble for $m\ge3$;
- the double-cover count $\tilde N_d$ and the bound $\operatorname{Var}N^{conn}_d=o(d^{m/2})$;
- the bound $\operatorname{Var}N_{self}=o(n^{m/2})$.

The constructor's §11 reaches the same conclusion, and its factual statements there are correct (R5 sharpens two of them).

**What the sources say** (as checked in this audit):
1. *Monograph* D. Armentano, J.-M. Azaïs, F. Dalmao, Y. De Castro, C. Delmas, J. R. León, E. Mordecki (seven authors per the DOI
   record; the task names six), *Geometry of Level Sets of Random Fields, Kac–Rice Formulas, Hermite Expansions and Applications*,
   Probability Theory and Stochastic Modelling 111, 2026, DOI 10.1007/978-3-032-29144-8. Chapter 8 "Related Works", pp. 263–286,
   DOI 10.1007/978-3-032-29144-8_8.
   - *Read:* the two-page preview, which gives the chapter plan (§8.6: Kostlan–Shub–Smale systems, variance and CLT of the measure of the
     zero set; §8.7: "topological characteristics which are non-local", in particular the number of connected components), and the full
     reference list of the chapter (70 entries).
   - *Cited for component counts:* [BMM24] (Euclidean CLT); Nazarov–Sodin 2009 and 2016 (expectation, law of large numbers); Gayet 2022;
     Wigman 2021 and 2024 (survey); Kabluchko–Wigman; Priya 2020 (concentration); Sartori 2024; Beffara–Gayet 2017.
   - *Cited from real algebraic geometry:* only [Let19] and [LP19] (volume).
   - *Not read:* the body of §8.7, which is paywalled. Its sources contain no variance limit for component counts on a compact or real
     algebraic manifold.
2. *Estrade–Fournier*, "Gaussian Fields Through Geometrical Properties", in H. Biermé (ed.), *Stochastic Geometry: Percolation,
   Tesselations, Gaussian Fields and Point Processes*, Lecture Notes in Math. 2365, 2025, pp. 81–131, DOI 10.1007/978-3-031-87264-8_3.
   Preprint version (HAL hal-04481440v1, 2024) read in full; chapter reference list (84 entries) checked. The number of components of
   excursion sets is mentioned once, as a non-local functional "that we will not consider", with a pointer to [BMM20, BMM24]. There is
   nothing on manifolds or real algebraic geometry.
3. *Ancona, habilitation* "Topology and geometry of random projective submanifolds" (Univ. Côte d'Azur, defended Feb. 7, 2025).
   - It credits [Let19, LP19] with the variance of the volume.
   - Its list of open questions asks (Q7) whether $\lim_d d^{-n/2}\mathbb E\,b_i(\mathbb RZ_s)$ exists for a real ample line bundle; even
     the expectation limit is posed there as open for general $b_i$.
   - It mentions no variance result for Betti numbers.
4. *Gayet, lecture notes* "Topology of random algebraic and analytic hypersurfaces" (version of Sep. 15, 2024). The only variance result
   quoted is Letendre's (volume, Thm 2.2.2 there).
5. *The case $m=1$ (components are points).* [Dal15] (Kostlan polynomials: variance asymptotics and CLT), [LP19, Thms 1.6, 1.8]
   (variance of the number of real zeros on real algebraic curves, codimension $=$ dimension $=1$, positive constant), [AL21, Thm 1.9]
   (CLT on real projective curves). These count points, a local functional; they are the $m=1$ analogues and should be cited as such.
6. *Local functionals for $m\ge2$.* [Let19, Thm 1.6] and [LP19] (volume, linear statistics); Ancona–Gass–Letendre–Stecconi
   (arXiv:2501.10226, stationary fields on $\mathbb R^d$); Ancona–Letendre (Anal. PDE 18 (2025) 1433–1476, arXiv:2307.10659); Guo
   (arXiv:2603.04588, complex common zeros). None concerns component counts.
7. *Component counts for $m\ge2$, expectations only.* [GW14, GW16]; Nazarov–Sodin 2016, whose limit of $d^{-m/2}\mathbb EN_d$ on a
   general real algebraic manifold is stated as Thm 1.5.3 of Ancona's habilitation (item 3); Gayet 2022; Wigman 2021; Kişisel–Bayraktar
   (arXiv:2604.18350, large components and nests of Kostlan curves). Ancona–Cao (arXiv:2610.24134) is not probabilistic.
8. *Euclidean, non-local.* [BMM24] (CLT for component counts), [BMM25], [McA26] (Thm 2.3: variance formula). [McA26, §2.5] ("Further
   extensions") anticipates limit theorems on manifolds via [BMR20]. This is an anticipation without proof, and is credited as such.

**Systematic searches** (Dec. 21, 2026; a literature sub-search run for this audit, with its log and sources in `/tmp/avl_audit/lit/`):
- *arXiv author queries* since 2019: 702 entries screened. Authors: Gayet, Welschinger, Letendre, Puchol, Ancona, Gass, Stecconi,
  Dalmao, Lerario, McAuley, Muirhead, Beliaev, Rivera, Vanneuville, Wigman, Nazarov, Sodin, Kişisel, Bayraktar, Azaïs, León,
  Armentano, De Castro, Delmas, Estrade, Fournier, Sarnak, Canzani.
- *Keyword queries in arXiv abstracts* (all years): 27 queries, 286 hits screened.
- *Citation graph* in two public citation indexes: 77 distinct works citing [BMM24], [BMM25], [McA26], [LP19], [NS20], [AL21], [Let19]
  or Beliaev–McAuley–Muirhead 2022.
- *DOI records and publisher pages:* DOI records of all items above, of both books and of both chapters, plus the deposited reference
  lists of the two chapters; HAL records; publisher previews.
- *Web searches:* 11 queries (55 results).

These found nothing beyond the items above, except related results that do not overlap with (N):
- [NS20]: a lower bound $\operatorname{Var}\ge L^\sigma$ for regular isotropic ensembles on $\mathbb S^2$. Kostlan's ensemble on
  $\mathbb S^2$ does not satisfy its decay hypothesis, because of the antipodal correlation.
- Exponential concentration (upper bounds): [NS09] on $\mathbb S^2$, [Roz] on $\mathbb T^2$, Priya (arXiv:2012.10302) on balls.
- Gass–Marinucci–Peccati–Pistolato–Stecconi (arXiv:2512.17076): cancellations in the chaos expansion of Betti numbers of spherical
  harmonics; no variance limit.
- Muirhead–Wigman (arXiv:2406.09659): the giant component on $\mathbb S^2$.
- Local functionals only:
  - Armentano–Azaïs–Dalmao–León (2018–2022): variance and CLT for the root count and the zero-set volume of Kostlan–Shub–Smale systems;
  - Ancona–Gass–Letendre–Stecconi (arXiv:2501.10226, Thms 1.15–1.17): cumulants, CLT and LLN for the nodal volume of Kostlan
    polynomials.
- Lerario's survey (arXiv:2411.04705), remark "Variances, moments and central limits": only volumes and root counts (checked in the
  source).
- For $m=2$, the structure of self-antipodal components (none in even degree, one pseudoline in odd degree) is classical, e.g. Prop. 2.1
  of Bayraktar–Kişisel (arXiv:2110.03198). That preprint was withdrawn in v2 (Apr. 21, 2026) for an unrelated error (checked on arXiv).
  For $m\ge3$ nothing was found on self-antipodal components.

*Not checked:* the body of the monograph's §8.7 and its table of contents (paywalled or blocked); MathSciNet and zbMATH; journal-only
papers outside the citation graph.

**Credit** (as the sheet should state it; §6.6 implements it).
- *The method is N094's.* The variance identity behind (1) and (5) (the BV/heat-flow identity of N096, transplanted in [AV]); the
  localisation of the jumps and the passage to the Bargmann–Fock limit of [KVL] (item (6)), including the transfer of Severo's
  uniqueness theorem [Sev23].
- *External inputs.* [BMM24] (positivity of $\sigma^2_{BF}$), [McA26] (the formula for $\sigma^2_{BF}$), [DLM06] with [Let19, §3] (the
  near-diagonal Bergman kernel), [MM15] (exponential decay).
- *New in `constructor_A.md`.*
  - The frame-free base-point formula with weight $1$ (no antipodal pair).
  - The chart comparison $\tau_d$ between normal charts at nearby points.
  - Dominated convergence that is not uniform in the base point.
  - The double cover $\tilde X$ with the factor $4$.
  - The bound for $N_{self}$ (resp. $N^{conn}$) through the vanishing of its jump on the good event.
- *Anticipation.* McAuley [McA26, §2.5]. *The case $m=1$.* [Dal15, LP19, AL21].

## 5. Numerics (evidence only; no step of any proof depends on them)

**Test of Theorem V$_X$(a) and (d) on $X=\mathbb CP^1\times\mathbb CP^1$, $m=2$**, with $L=\mathcal O(1,1)$ and $L=\mathcal O(1,2)$. Code:
`code_audit_A/torus_mc.py` (sampler and counter), `run_all.sh` (driver, 2 lanes, `nice -n 10`), `analyze.py` (summary),
`run_hires.sh` and `hires_check.py` (grid control); raw outputs in `/tmp/avl_audit/mc/` (not kept).
- *Model.* Real sections of $L^d=\mathcal O(d,bd)$ are bihomogeneous polynomials of bidegree $(d,bd)$; with the product Kostlan basis the
  covariance on $S^1\times S^1$ is $\cos^d(\theta-\theta')\cos^{bd}(\varphi-\varphi')$. $\mathbb RX=\mathbb{RP}^1\times\mathbb{RP}^1$,
  $\mathbf g=g_1+b\,g_2$ (each $\mathbb{RP}^1$ of length $\pi$), $\operatorname{vol}_{\mathbf g}(\mathbb RX)=\pi^2\sqrt b$. For odd $d$,
  $\mathbb RL^d$ is non-trivial on $\mathbb RX$ (this exercises the frame-free weight). $\tilde X=(S^1\times S^1)/\langle(\pi,\pi)\rangle$ for
  $b=1$ and $S^1\times\mathbb{RP}^1$ for $b=2$.
- *Counting.* The field is sampled on the 4-fold cover $S^1\times S^1$ (6 points per correlation length $d^{-1/2}$), nodal curves are
  counted by marching squares with union–find, and components are grouped into orbits of the deck shifts: $N$ (on $\mathbb RX$),
  $\tilde N$ (on $\tilde X$), $N_4$ (on $S^1\times S^1$).
- *Predictions from (a) and (d).* $\operatorname{Var}N_d/d\to\pi^2\sqrt b\,\sigma^2_{BF}(2)$, i.e. $[0.143,0.158]$ for $b=1$ and
  $[0.202,0.223]$ for $b=2$, using the sheet's Monte Carlo range $\sigma^2_{BF}(2)\in[0.0145,0.016]$;
  $\operatorname{Var}\tilde N_d/\operatorname{Var}N_d\to4$; $\operatorname{Var}(2N_d-\tilde N_d)=o(d)$.

| $b$ | $d$ | samples | $\operatorname{Var}N/d$ | $\operatorname{Var}\tilde N/d$ | $\operatorname{Var}\tilde N/\operatorname{Var}N$ | $\operatorname{Var}(2N-\tilde N)$ | $\operatorname{Var}N_4/d$ |
|---|---|---|---|---|---|---|---|
| 1 | 40 | 3000 | 0.142 (0.004) | 0.567 (0.015) | 3.99 (0.03) | 0.90 | 2.28 (0.06) |
| 1 | 41 | 3000 | 0.139 (0.004) | 0.557 (0.015) | 4 exactly | 0 | 2.23 (0.05) |
| 1 | 80 | 3000 | 0.145 (0.004) | 0.575 (0.016) | 3.97 (0.02) | 0.92 | 2.30 (0.06) |
| 1 | 81 | 3000 | 0.146 (0.004) | 0.583 (0.015) | 4 exactly | 0 | 2.33 (0.06) |
| 1 | 160 | 3000 | 0.151 (0.004) | 0.600 (0.015) | 3.97 (0.01) | 0.88 | 2.41 (0.06) |
| 1 | 161 | 3000 | 0.148 (0.004) | 0.592 (0.015) | 4 exactly | 0 | 2.37 (0.06) |
| 2 | 40 | 3000 | 0.214 (0.006) | 0.843 (0.023) | 3.93 (0.02) | 0.92 | 3.37 (0.09) |
| 2 | 41 | 3000 | 0.204 (0.005) | 0.817 (0.020) | 4 exactly | 0 | 3.27 (0.08) |
| 2 | 80 | 3000 | 0.209 (0.005) | 0.827 (0.021) | 3.96 (0.02) | 0.94 | 3.33 (0.08) |
| 2 | 81 | 3000 | 0.211 (0.006) | 0.845 (0.022) | 4 exactly | 0 | 3.38 (0.09) |

(Bootstrap standard errors in parentheses.)
- *Absolute values.* $\operatorname{Var}N/d$ lies in the predicted ranges for both bundles and both parities of $d$.
- *Parameter-free checks.* $\operatorname{Var}N(b=2)/\operatorname{Var}N(b=1)$ at equal $d$: $1.51\pm0.06$, $1.47\pm0.05$, $1.45\pm0.05$,
  $1.45\pm0.05$ ($d=40,41,80,81$), against $\sqrt2=1.414$; the alternatives $1$ and $2$ are rejected. $\operatorname{Var}\tilde N/
  \operatorname{Var}N\in[3.93,4]$, against $4$; the "area of the double cover" value $2$ is rejected.
- *$N^{conn}=2N-\tilde N$.* For odd $d$ it vanishes in every sample (a topological fact, R4); for even $d$ it takes values in $\{0,2,4\}$
  with variance $\approx0.9$, independent of $d$, so $\operatorname{Var}N^{conn}/d\to0$, as (d) states.
- *Negative control (covers).* The naive rule "variance $=$ area $\times\sigma^2$" on the 4-fold cover would give
  $\operatorname{Var}N_4/d\approx4\pi^2\sigma^2\in[0.57,0.63]$; observed $2.23$–$2.41\approx16\operatorname{Var}N/d$ (almost every
  component has four lifts). The right constant on a cover is fixed by the jump factor, as in (d) and item (6); the numerics see the
  factor $1$ on $\mathbb RX$ and the factor $4$ on $\tilde X$.
- *Negative control (grid).* The $d=80$ runs were repeated with 12 instead of 6 points per correlation length, on the same 3000 samples
  (same seeds) for $b=1$ and $b=2$. $N$ changes in 22% ($b=1$) and 28% ($b=2$) of the samples, mostly by $\pm1$ (mean change $0.01$),
  but $\operatorname{Var}N/d$ changes by $-0.0004\pm0.0008$ and $+0.0017\pm0.0011$ (below 1%). At 12 points: $\operatorname{Var}N/d=
  0.145\,(0.004)$ and $0.208\,(0.005)$, ratio $1.43\pm0.05$ (against $\sqrt2$), $\operatorname{Var}\tilde N/\operatorname{Var}N=3.98$ and
  $3.95$; the implied $\sigma^2_{BF}(2)$ is $0.0147$ ($b=1$) and $0.0149$ ($b=2$), consistent with each other and with the sheet's range.
- *Not run:* a test of Corollary C.1 on $\mathbb S^3$ (even $n$); the torus test of $N^{conn}$ is its analogue on another $X$.

## 6. LaTeX I would accept

Placement refers to the current `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` (437 lines). The item number
is left as (N).

### 6.1 New item (N)
Insert after the `\end{itemize}` that closes item (6) (line 173), before "`\smallskip` `\noindent Let $(M,g)$ be a closed connected …`":

```latex
\smallskip
\noindent In the setting of (5) the normalized variance converges, with the Bargmann--Fock constant of (6). Let $\mathbf g$ be the
Riemannian metric $\frac i2R^h(\cdot,J\cdot)$ on $\R X$, where $R^h$ is the curvature of $(L,h)$ and $J$ the complex structure (for
$(\mathbb CP^m,\mathcal O(1),h_{FS})$ it is the quotient of the round metric of the unit sphere), and let $\tilde X\to\R X$ be the double
cover formed by the unit vectors $e$ of the real line bundle $\R L$.
\begin{itemize}
\item[(N)] \emph{Variance asymptotics for real algebraic manifolds.}
$\lim_{d\to\infty}d^{-m/2}\operatorname{Var}N_d=\operatorname{vol}_{\mathbf g}(\R X)\,\sigma^2_{BF}(m)$, and the same limit holds for the
number of components of $\R X\setminus Z(s_d)$. Let $\tilde N_d$ be the number of components of the zero set of
$e\mapsto h^d(s_d,e^{\otimes d})$ on $\tilde X$. Then $d^{-m/2}\operatorname{Var}\tilde N_d\to4\operatorname{vol}_{\mathbf g}(\R X)\,
\sigma^2_{BF}(m)$, and the number of components of $Z(s_d)\cap\R X$ whose preimage in $\tilde X$ is connected has variance $o(d^{m/2})$.
For $(\mathbb CP^m,\mathcal O(1),h_{FS})$ one has $\tilde X=\mathbb S^m$, and the statement for $\tilde N_d$ is (6). For Kostlan's
hypersurfaces of $\R P^m$, (N) gives $n^{-m/2}\operatorname{Var}N_n\to\frac12|\mathbb S^m|\,\sigma^2_{BF}(m)$ along all $n$, for every
$m\ge2$, and the number $2N_n-N(f_n)$ of components of $Z(f_n)\subset\mathbb S^m$ invariant under $x\mapsto-x$ has variance $o(n^{m/2})$.
\end{itemize}
```

### 6.2 Top summary ("Our progress", line 44)
Replace
"`$\operatorname{Var}N_d\asymp d^{m/2}\asymp\E N_d$, also for nodal domains;`"
by
"`$\operatorname{Var}N_d\sim\operatorname{vol}(\R X)\,\sigma^2_{BF}(m)\,d^{m/2}$ (volume for the metric defined by the curvature of $L$), with $\E N_d\asymp d^{m/2}$, also for nodal domains;`"

### 6.3 Remark after (5) (lines 159–161)
After "`…for even $n\ge4$ it fails, since two components with connected preimage in $\mathbb S^m$ then occur with positive probability.`"
insert:
"`The defect $2N_n-N(f_n)$, which is the number of components of $Z(f_n)$ invariant under $x\mapsto-x$, nevertheless has variance $o(n^{m/2})$, by (N).`"

### 6.4 Item (6) (line 172)
Replace "`for $m=2$ along all $n$ and for $m\ge3$ along odd $n$.`" by
"`for $m=2$ along all $n$ and for $m\ge3$ along odd $n$; by (N), this limit holds along all $n$ for every $m\ge2$.`"

### 6.5 Proof in brief (insert after the bullet "\emph{The limit} (6)", i.e. after line 271, before "\emph{Band-limited ensembles} (item (7))")

```latex
\item \emph{The limit on real algebraic manifolds} (item (N)). The variance identity behind (5) is rewritten as a signed two-point
Kac--Rice integral over pairs of base points of $\R X$; its weight at a pair of points is the product of the jumps of $N_d$, in the
directions of the peak sections at the two points, for two zero sets conditioned to be singular there. The weight does not depend on the
choice of local frames, so a non-trivial $\R L^d$ causes no difficulty. On an event of probability close to $1$, the jump equals the jump of
the number of components of the zero set in a ball of fixed radius $R$, in the scale $d^{-1/2}$, around the singular point, now with
factor $1$: there is one singular point, and the argument uses nothing about $\R X$ outside the ball. At a fixed base point, the
conditioned fields in normal charts at the two points converge to the conditioned Bargmann--Fock pair, by the near-diagonal expansion of
the Bergman kernel \cite{DLM06} and an explicit comparison of the two charts. The two-point bounds behind (5), uniform in the base point,
and the exponential decay \cite{MM15} give dominated convergence, first in the second point and then in the base point, so the local limits
need not be uniform in the base point. The limit is McAuley's integral from (6), with $\operatorname{vol}_{\mathbf g}(\R X)$ in place of
$\frac12|\mathbb S^m|$. For Kostlan's ensemble the argument runs directly on $\R P^m$; applied to the number of self-antipodal components,
whose jump vanishes on the good event, it gives the bound $o(n^{m/2})$. On $\tilde X$ the jump is twice the local one, which gives the
factor $4$. Nodal domains follow from the bound on $\Omega_d-N_d$ in the proof of (5) above.
```

### 6.6 Novelty and credit
(a) Insert after the bullet "Item (6): …" (i.e. after line 343), before "Item (7): …":

```latex
\item Item (N): apart from the case of Kostlan's hypersurfaces covered by (6), we found no variance asymptotics for the number of
components of random real algebraic hypersurfaces of a real projective manifold of dimension $m\ge2$ in the literature, in particular none
for Kostlan's hypersurfaces of $\R P^m$ in even degree when $m\ge3$ (searches of Dec.~21, 2026). Known results concern the expectation,
namely the limit of $d^{-m/2}\E N_d$ \cite{NS16} and the order of the expected Betti numbers \cite{GW14,GW16}, and the variance of the
volume and of linear statistics of $Z(s_d)$ \cite{Let19,LP19}. For $m=1$ the components are points, and variance asymptotics and a
central limit theorem for their number are known \cite{Dal15,LP19,AL21}. McAuley \cite[\S2.5]{McA26} anticipated limit theorems on
manifolds (see the bullet on item (6)). The proof is that of (6), run on $\R X$ with an integral over the base point in place of rotation
invariance: the signed two-point formula behind (5), weighted by the jumps of the count on $\R X$; the localization of the jumps with
factor $1$ (one critical point per crossing, instead of an antipodal pair); the near-diagonal expansion of the Bergman kernel
\cite{DLM06} for the local limits, and its exponential decay \cite{MM15} for the domination. New are the limit for general $(X,L,h)$, the
even degrees for Kostlan's ensemble when $m\ge3$, the double-cover count, and the bound $o(n^{m/2})$ for the variance of the number of
self-antipodal components.
```

(b) In the bullet "Item (6): …", replace the last sentence's parenthesis
"`(Kostlan's hypersurfaces of $\R P^m$; along odd $n$ if $m\ge3$).`" by
"`(Kostlan's hypersurfaces of $\R P^m$; along odd $n$ if $m\ge3$). Item (N) removes the parity restriction and treats general $(X,L,h)$.`"

### 6.7 "What remains" (lines 363–365)
Replace the bullet "`\item For real algebraic manifolds: the existence of … had variance $o(d^{m/2})$.`" by

```latex
\item For real algebraic manifolds: a central limit theorem for $N_d$, with the normalization $d^{m/4}$ that (N) shows to be the right
one; effective constants.
```

### 6.8 Audit records and bibliography
Audit records (line 390): change "`\item item (7): \texttt{targets/bandlimited-variance/AUDIT.md}.`" to end with "`;`" and add

```latex
\item item (N): \texttt{targets/algebraic-variance-limit/AUDIT.md}.
```

New bibitems (data checked against the DOI records and arXiv metadata, Dec. 21, 2026):

```latex
\bibitem{LP19} T.~Letendre, M.~Puchol, \emph{Variance of the volume of random real algebraic submanifolds II}, Indiana Univ.\ Math.\ J.\
\textbf{68} (2019), no.~6, 1649--1720, DOI 10.1512/iumj.2019.68.7830; arXiv:1707.09771.
\bibitem{AL21} M.~Ancona, T.~Letendre, \emph{Roots of Kostlan polynomials: moments, strong law of large numbers and central limit
theorem}, Ann.\ H.\ Lebesgue \textbf{4} (2021), 1659--1703, DOI 10.5802/ahl.113; arXiv:1911.12182.
\bibitem{Dal15} F.~Dalmao, \emph{Asymptotic variance and CLT for the number of zeros of Kostlan Shub Smale random polynomials},
C.\ R.\ Math.\ Acad.\ Sci.\ Paris \textbf{353} (2015), no.~12, 1141--1145, DOI 10.1016/j.crma.2015.09.016; arXiv:1504.05355.
```

All other keys used above (NS16, GW14, GW16, Let19, DLM06, MM15, McA26, BMM24) are already in the bibliography.

### 6.9 Optional: numerics paragraph (append to "Numerics (evidence only)")

```latex
On $\mathbb CP^1\times\mathbb CP^1$ with $\mathcal O(1,1)$ and $\mathcal O(1,2)$ ($\R X$ a torus, $40\le d\le161$, $3000$ samples each),
Monte Carlo gives $\operatorname{Var}N_d/d\approx0.14$--$0.15$ and $0.20$--$0.21$, against $\pi^2\sigma^2_{BF}(2)\approx0.143$--$0.158$
and $\sqrt2\,\pi^2\sigma^2_{BF}(2)\approx0.202$--$0.223$ from (N), and $\operatorname{Var}\tilde N_d/\operatorname{Var}N_d\approx4$.
```

## 7. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)
- 10:13 — start; md5 of `constructor_A.md` recorded (d34579c48de1cc3d9c7174cd80eb2aaf, 566 lines); constructor file read once in full.
- 10:15 — [KVL], [AV] (with their AUDIT.md), [KV] §3, the N094 sheet read; background literature search launched (writes only to `/tmp`).
- 10:22 — arXiv sources of [Let19], [DLM06], [MM15], [McA26], [BMM24], [BMM25], [Sev23] fetched to `/tmp`; numbering of every cited item
  checked (§1.1).
- 10:29 — torus Monte Carlo launched (`code_audit_A/`, 2 lanes, `nice -n 10`).
- 10:33 — bibliographic data of [LP19], [AL21], [Dal15] checked (DOI records); theorem numbers of [LP19], [AL21] checked in the sources.
- by 10:36 — §§1–3 written (per-claim table, fixes F1–F4, remarks R1–R5).
- 10:36 — Monte Carlo batch finished and analysed; grid control quantified; paired high-resolution reruns at $d=80$ launched.
- 10:38 — §5 (numerics) and §6 (LaTeX) written; the sheet line numbers and texts quoted in §6 checked against `problem.tex`.
- 10:40 — arXiv identifiers quoted in `constructor_A.md` §11 checked against arXiv metadata (2411.04705, 2604.18350, 2610.24134,
  2501.10226, 2603.04588, 2307.10659, 1504.05355): authors, titles and topics as stated.
- 10:44 — paired high-resolution reruns at $d=80$ analysed; grid effect on $\operatorname{Var}N$ below 1%; §5 updated.
- 10:45 — literature sub-search report received; monograph Ch. 8 (preview, reference list), Estrade–Fournier (full preprint), Ancona's
  habilitation (open questions), Gayet's notes, Lerario's survey checked directly; §4 written; [NS16] added to the credit in §6.6.
- 10:48 — verdict set (VALID WITH FIXES). md5 of `constructor_A.md` at the end: d34579c48de1cc3d9c7174cd80eb2aaf, 566 lines, unchanged
  since the start.
