Curated by Paata Ivanisvili

# bandlimited-variance: hostile audit A of `constructor_A.md` (N094, band-limited ensembles on closed manifolds)

**Audited file:** `targets/bandlimited-variance/constructor_A.md`, version 1, md5 at start 54d47c94bda96d5125a1bc7f43e96bbb (747 lines),
and `code_A/` (`s2_band_checks.py`, `s2_band_checks_output.txt`). md5 at the end: see §8.

**Also audited, line by line (coordinator scope note of 09:25 PT):** the proof of Theorem C (the one-bump theorem) in
`targets/trig-variance-lower/constructor_A.md`, version 2, §§1.2–1.3 and §§2–3, together with the lemmas it imports from
`targets/kostlan-variance-lower/constructor_A.md` (Lemmas 3.2, 4.1, 5.2, 5.3, 6.1, 6.2 and the facts (R), (D) of §7) and the source of
the jump lemma, `targets/kostlan-variance/constructor_A.md` Lemma 3.5′ (both targets VERIFIED).

**Own code:** `targets/bandlimited-variance/code_audit_A/` (`torus_checks.py`, `s2_checks.py`, `lemma61_counts.py` and their outputs).

**Verdict: VALID WITH FIXES.**

Theorem 2(a) ($\operatorname{Var}N(f_T)\ge cT^m$), Lemma 6.1 and Theorem 2(b) ($\operatorname{Var}\Omega(f_T)\ge c'T^m$) are correct as proved. I found no
mathematical gap. The spectral inputs, the limit field, the verification of (H0)–(H5) (including the new far-decorrelation Proposition
4.3) and the assembly check out. The proof of Theorem C, read line by line, holds on a general closed manifold with bumps that are not
compactly supported: it uses only the chart-level hypotheses (H0)–(H5), and nowhere flatness, translation invariance, curvature or
injectivity-radius bounds, or an exact Gram matrix. The required fixes concern the proposed sheet text only: the band convention
(F1), the citation for the first-order law (F2), the three new bibliography entries (F3) and one sentence of the credit (F4).
Literature: NEW AS FAR AS WE CAN TELL for the volume order on a general closed $(M,g,V)$ and all $m\ge2$, and for any power of $T$
on a general manifold or for $m\ge3$; on the round $\mathbb S^2$ with $V=0$ a bound $T^\sigma$ of [NS20] appears to apply but is not
stated there.

---

## 1. Per-claim table

Numbering as in the constructor's ledger (§0); row TC is Theorem C, at the coordinator's request.

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Theorem 2(a): $\operatorname{Var}N(f_T)\ge cT^m$, $T\ge T_0$ | CORRECT | §5: Theorem C with $\mathcal L=[T_*,\infty)$, $M_L=M_T=(M,(4T)^2g)$, $f_L=\tilde f_T=(4T)^{-m/2}f_T$ (same zero set), $\operatorname{vol}M_T=(4T)^m\operatorname{vol}M$. A continuum $\mathcal L$ is allowed: Theorem C needs only an unbounded $\mathcal L\subset[1,\infty)$, and $\rho_*,L_*,c_*$ do not depend on $L$. Rests on rows TC and 4–9. |
| TC | Theorem C of [TV] v2 (one-bump theorem): its **proof**, in the setting of a general closed $(M,s^2T^2g)$ with potential and bumps with tails | CORRECT; no fix needed for this setting | §2 below, step by step. Every step works in the chart $E_p$ at a site or in finitely many covering charts, with constants from (H0)–(H5) only. The chart bookkeeping of Lemma 3.8 (the trig audit's F1, fixed in v2) uses only the lower bound $\lvert dE_q\eta\rvert\ge\frac12\lvert\eta\rvert$ and curve lifting. Bump tails enter only through (H5)(iii)–(iv). The Gram matrix enters only through $\lVert G\rVert_{op}\le C_G$. The imported [KVL] lemmas are Euclidean (6.1, 6.2, (R), (D)), abstract (3.2, 4.1), or stated and proved for any closed manifold (5.2 non-symmetric clause, 5.3). Two presentational remarks (R4, R5). |
| 2 | Lemma 6.1: $\Omega-1\le N\le\Omega-1+b_1(M;\mathbb F)$ | CORRECT | Mayer–Vietoris for $M=W\cup U$, $U=M\setminus Z$, with $W\cap U$ two copies of $Z$ (each $Z_i$ is two-sided since $\nabla f\ne0$): $N-\Omega+1=\dim\ker\big(H_0(W\cap U)\to H_0(W)\oplus H_0(U)\big)$, and this kernel is the image of the connecting map $H_1(M;\mathbb F)\to H_0(W\cap U)$. This kernel is the cycle space of the connected graph of nodal domains and nodal components, so its dimension is the same over every field. Hence the bound even holds with $b_1(M;\mathbb Q)$ (R1). Confirmed numerically on the torus and the Klein bottle (§6). |
| 3 | Theorem 2(b): $\operatorname{Var}\Omega\ge c'T^m$ | CORRECT | $\Omega\le\#\mathrm{Crit}(f_T)$ (each nodal domain contains an extremum of $f_T$), so $\Omega\in L^2$ by [GS]. Minkowski in $L^2$: $\operatorname{sd}\Omega\ge\operatorname{sd}N-b_1$. |
| 4 | Lemma 2.1 (finite propagation speed for $\cos(t\sqrt{P_c})$) | CORRECT | Energy identity with the Lipschitz weight; standard. The passage to $g(\sqrt{P_c}/T)$ with $\hat g$ supported in $[-S,S]$ is Fourier inversion for even $g$. |
| 5 | Lemmas 2.2–2.3 (from (S1), [BGV, Thm 2.30]) | CORRECT | (S1) checked against the text of [BGV]: Thm 2.30 (for every $N>n/2$, $\lVert\partial_t^k(p_t-k^N_t)\rVert_\ell=O(t^{N-n/2-\ell/2-k})$), Thm 2.26 ($\Phi_0$ is parallel transport) and the half-density normalization. $P_c$ is a generalized Laplacian on the trivial bundle with trivial connection, $\Theta_0=j^{-1/2}$ and $\Theta_0(x,x)=1$. Uniformity over the compact frame bundle $O(M)$ holds by smooth dependence on $(q,e)$. |
| 6 | Lemma 2.4 (local limits with derivatives, uniform on $M$: Gaussian, continuous and sharp windows; moving edges; window bound) | CORRECT | Stone–Weierstrass with error $\le\varepsilon e^{-s^2}$ makes the Cauchy–Schwarz domination (2.1) by the heat-kernel diagonal work. The window bound (c) is uniform over $\lvert h_T\rvert\le\mathbf 1_J$, which covers the moving edges $a_T/T$, $b_T/T$. For $V=0$ the statement is of local-Weyl-law type and known in substance ([SW, §2.1]; derivatives near the diagonal by Canzani–Hanin, cited there); see F4. |
| 7 | Lemma 2.5, Corollary 2.6 (localized kernels) | CORRECT | The kernel of $g_1(\sqrt{P_c}/T)$ vanishes on $\{d>S/T\}$ by Lemma 2.1; Schwartz tails of $g_2$, uniform in $S\ge1$; two-chart derivatives are uniform over $O(M)$. |
| 8 | Lemma 3.1 (limit field) | CORRECT | 1-jet covariance $\operatorname{diag}(\sigma_0,\sigma_1I_m)$; conditional 2-jet non-degenerate (the annulus measure charges no quadric); two-point non-degeneracy for $z\ne0$. My independent exact computation of the limit determinants (50 digits; §6) is positive at every distance tested. |
| 9 | Propositions 4.1–4.6: (H0)–(H5) | CORRECT | **4.1** from Lemmas 2.4 and 3.1 by uniform convergence. **4.2** (H0): charts (§1.3), regular value ([KVL] Lemma 6.1), $\mathbb EN^2<\infty$ by [GS, Thm 1.6] with $p=2$ (the full 2-jet is non-degenerate by (H1) and (H3) at $v=0$, paths $C^3$) and $N\le\Omega-1+b_1\le\#\mathrm{Crit}+b_1$. **4.3** (far decorrelation): the smooth-multiplier part is negligible at rescaled distance $\ge R_1$ by Corollary 2.6; each edge window of width $\delta$ is $O(\delta)$ by Cauchy–Schwarz against the diagonal window bound, uniformly in the pair of points. So antipodal or conjugate points need no separate argument, and $\alpha=0$ (left window at the bottom of the spectrum) is covered by the same bound. **4.4** near part: compactness and Lemma 3.1 in a chart of radius $R+4$. **4.5** combination. **4.6** (H5): positivity on $\bar B(0,2)$ with $\kappa=4$; the Gram matrix by the Schur test; (iii) both halves for every $x$; (iv) for $\rho\ge12$ by summing the decay of Corollary 2.6 over a $\rho$-separated set. |
| 10 | Remark 7.2 (round $\mathbb S^2$: exact antipodal value of the normalized band kernel) | CORRECT | Verified in exact rational arithmetic for all $0\le l_0\le l_1\le300$: 0 mismatches (§6). |
| 11 | §8 numerics | REPRODUCED | `code_A` rerun: identical output. My independent $\mathbb S^2$ and torus computations agree (§6). |
| 12 | Literature: no volume-order (or any power) lower bound on a general closed manifold | AGREE: NEW AS FAR AS WE CAN TELL | §5. The credit sentence on what is new needs F4. |
| 13 | Middle range via Fourier decay of the annulus measure: "[failed], not needed" | AGREE | Proposition 4.3 covers all distances $\ge R_1$; Proposition 4.4 covers $[r,R_1]$ by compactness. |

The constructor's attack list (§10) is answered by rows 5 (item 1), 6 (items 2–3), 4 (item 4), 7 (item 5), 9 (items 6–10), 2 (item 11)
and 1 (item 12).

---

## 2. Theorem C, read line by line, in the manifold setting

References are to `targets/trig-variance-lower/constructor_A.md` version 2 ([TV]); the constructor's §1.4 restates its §2 faithfully
(charts, $\lVert\cdot\rVert_{[x]}$, (H0)–(H5)(i)–(iv) and the conclusion agree word for word in content). The application is to
$M_T=(M,(4T)^2g)$ with the charts $E_p=\exp_{p,e(p)}(\cdot/(4T))$ on $B(0,4)$ of the constructor's §1.3.

**Charts, curvature, injectivity radius.** Theorem C's hypotheses contain no curvature or injectivity-radius condition. The geometry
of $M_L$ enters only through (a) the charts, smooth embeddings $E_p:B(0,4)\to M_L$ with $\frac12\lvert\eta\rvert\le\lvert dE_p(v)\eta\rvert\le2\lvert\eta\rvert$, and (b) the
distance $d_L$, through (H4), (H5) and two facts in §3.6. In the application, (a) holds for $T\ge1/r_0$ with $r_0$ fixed by
compactness of $O(M)$ and $4r_0<\operatorname{inj}(M,g)$. Rescaling leaves the bi-Lipschitz constants unchanged, so the injectivity radius $4T\operatorname{inj}(M,g)$
and the curvature $O(T^{-2})$ of $g_T$ need no further control. The constants in (H1)–(H4) are uniform in the base point because the
constructor proves them uniformly over $(q,e)\in O(M)$ (rows 5–9).

**§3.1 (Lemmas 3.1–3.3).**
- Lemma 3.1 uses only $\lVert\mathbf Y\mathbf Y^T\rVert=\lVert G\rVert\le C_G$, so that $\Gamma_1=I-\delta^2\mathbf Y\mathbf Y^T\ge\frac12I$. The Gram matrix is never computed, and
  Theorem C has no Gershgorin step. In the application $\lVert G\rVert$ is bounded by the Schur test from the decay of Corollary 2.6, and that
  bound already includes all tails, since $G_{ij}=\lambda^2(4T)^{-m}\mathcal K_T[\chi^2](p_i,p_j)$ exactly.
- Lemma 3.2 (inheritance of (H1)–(H4) by the background) is the matrix inequality (P).
- Lemma 3.3 is the abstract first-order Hoeffding bound ([KVL] Lemma 4.1) applied conditionally on $X_1$; it needs only
  $N\in L^2$, i.e. (H0).

**§3.2 (Lemmas 3.4–3.5).**
- Lemma 3.4 covers $M_L$ by finitely many $E_q(B(0,1))$ (compactness) and applies [KVL] Lemmas 6.1–6.2 to $J^{g_t}_q$, a Gaussian field on a
  Euclidean domain whose one-point densities are bounded by (H1) for $f_1$. The Jacobian factorization at a zero uses only $\nabla g=0$
  and the chart invariance of the Hessian at a critical point. Part (c) uses [KVL] Lemma 5.3 (Ehresmann; any closed $M$) and the
  non-symmetric clause of [KVL] Lemma 5.2. I checked that clause at its source ([KV] Lemma 3.5′, Steps 1–4: Morse lemma, Ehresmann with
  boundary 3.5′.E, gluing 3.5′.G, the one-ball cases ($\alpha$)–($\delta$)). Without symmetry it uses one ball per singular zero and nothing
  about the sphere, so it holds on any closed $M$.
- Lemma 3.5 (index 0) is the Morse lemma plus Ehresmann on any closed $M$, $m\ge2$.

**§3.3–3.4 (events, Lemma D).** Everything happens in the chart at the site, with (H1)–(H3) for $f_1$ at $\lvert v\rvert\le2$ and (H2) on $\bar B(0,3)$.
- The constant $c_H$ is a minimum over the compact set $\mathcal S$ of admissible 2-jet covariances, so it is uniform in sites and in $L$
  by construction.
- (D2) uses Sobolev on $B(0,3)$ with derivatives of order $\le3+\lfloor m/2\rfloor+1\le m+4$.
- (D3) is Taylor's formula in the chart.
- Measurability of $T^0$, $v^*$, $\tau^*$ (random compact sets) is chart-level.

**§3.5 (Lemmas 3.6–3.7).** This is chart calculus at the site. The other bumps enter only through $L_i$. On $L_i^c$,
$\lVert\delta\sum_{j\ne i}\zeta_j\varphi_j^p\rVert_{C^3(\bar B(0,3))}\le\delta/4$ by the triangle inequality over all $j\ne i$, so bumps with tails everywhere
are allowed. $P(L_i)\le4\varepsilon(\rho)$ follows from Markov and (H5)(iv) (§3.8 step 5).

**§3.6 (chart bookkeeping and Lemma 3.8; the trig audit's F1, fixed in v2).**
- The inclusion $B_{d_L}(q,\frac12)\subset E_q(B(0,1))$ follows from the lower bound $\lvert dE_q(v)\eta\rvert\ge\frac12\lvert\eta\rvert$ by curve lifting. A curve of length $<\frac12$
  from $q$ lifts, as long as it stays in the open set $E_q(B(0,4))$, to a curve of length $<1$, and a continuation argument shows it never
  leaves $E_q(B(0,1))$. This is valid on every Riemannian manifold; no injectivity radius is needed.
- $dw\le2^mdV$ follows from the same lower bound (Riemannian volume density $\ge2^{-m}$).
- The distance fact needs only minimizing geodesics, which exist since $M_L$ is compact.
- (E1) and (E2) are Kac–Rice estimates in the finitely many charts $q_\alpha$. The tails of all bumps enter only through (3.3), which
  is Minkowski over all $j$ with the first half of (H5)(iii), and through $\int\lvert\varphi_i\rvert dV\le C_s$, the second half. The two-point input
  is (H4) at distance $r/4$ only; no decay of the kernel is used. The block-diagonal Jacobian holds because the first $m+1$ components
  of $\tilde W_\alpha$ depend on $(v,s)$ only and the last $m+1$ on $(t,w)$ only.

**§3.7–3.8.** Probability bookkeeping; the constants are chosen in the stated order, and none depends on $L$, on the site, or on the
geometry beyond (H0)–(H5).

**Silent use of torus structure.** In [TV] the torus enters only in §4 (exact Poisson summation for the bumps and the Gram matrix,
translation invariance of the kernel) and in §6. Neither is used in §§2–3. The only translation-invariance convenience in §§2–3 is
that on the torus $x\mapsto\lVert h\rVert_{[x]}$ is continuous; with an arbitrary choice of frames $e(p)$ it need not be measurable, but
the proof uses it only as a pointwise majorant (R5).

**Conclusion on Theorem C.** The proof is complete and correct for a general closed manifold with tailed bumps, as stated. I list
no required fix for Theorem C; R4 and R5 are presentational.

---

## 3. Required fixes

None of the fixes touches a proof. F1–F3 make the proposed sheet text accurate; F4 corrects one credit sentence.

**F1 (band convention in the sheet text; §11 lines 638–640, also the header line 8).**
- *Problem.* With $V\ne0$, $P$ can have negative eigenvalues, for which $t_j=\sqrt{\mu_j}$ is not real, so "$P\varphi_j=t_j^2\varphi_j$, $\alpha T\le t_j\le T$"
  is not well defined.
- *What is proved.* The statement proved in §1.1 defines the band by $\mu_j$ and excludes the negative eigenvalues (Remark 7.4
  discusses the other convention).
- *Replace*
  `real orthonormal eigenbasis $P\varphi_j=t_j^2\varphi_j$, $\alpha\in[0,1)$, and $f_T=\sum_{\alpha T\le t_j\le T}\xi_j\varphi_j$ with $\xi_j$ i.i.d.\ $N(0,1)$ (for $V=0$ these are the band-limited ensembles of Sarnak--Wigman \cite{SW}).`
  *by*
  `real orthonormal eigenbasis $P\varphi_j=\mu_j\varphi_j$, $\alpha\in[0,1)$, and $f_T=\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$ with $\xi_j$ i.i.d.\ $N(0,1)$ (the finitely many negative eigenvalues are never in the band; for $V=0$ these are the band-limited ensembles of Sarnak--Wigman \cite{SW}).`
- Make the same change in the header (line 8).

**F2 (citation for the first-order law; §11 lines 647–648, also §1.5 line 138 and §9 lines 555–556).**
- *Problem.* [SW] work on $\mathcal M=(\mathbb S^n,g)$, "the $n$-sphere with a smooth Riemannian metric $g$" (their §1.1). Their (1.4), the law
  $\lvert\mathcal C(f)\rvert\sim\beta_{n,\alpha}\frac{\omega_n}{(2\pi)^n}\operatorname{vol}(\mathcal M)T^n$ with probability tending to $1$, is stated there and credited to Nazarov–Sodin.
  Their Remark 1.3 says that their main theorem holds on all closed manifolds.
- *Replace*
  `For $V=0$, $N(f_T)/T^m$ converges in probability to a positive constant \cite[(1.4)]{SW} (from \cite{NS16}), so (N) gives the volume order from below.`
  *by*
  `For $V=0$, $N(f_T)/T^m$ converges in probability to a positive constant: \cite[(1.4)]{SW} states this for spheres with an arbitrary smooth metric, as a consequence of \cite[Theorem~3]{NS16}, and \cite[Remark~1.3]{SW} extends their results to all closed manifolds. So (N) gives the volume order from below.`
- In §1.5 and §9, "band-limited ensembles on general $(M,g)$ … (1.4) there" should likewise say "on $(\mathbb S^n,g)$ with any smooth metric,
  and on all closed manifolds by their Remark 1.3".

**F3 (bibliography; §11 lines 689–696).**
- *Replace* the three entries and delete the caveat "(Volume and pages of [SW] are from memory …)" *by*
```latex
\bibitem{SW} P.~Sarnak, I.~Wigman, \emph{Topologies of nodal sets of random band-limited functions}, Comm.\ Pure Appl.\ Math.\
\textbf{72} (2019), no.~2, 275--342, DOI 10.1002/cpa.21794; arXiv:1510.08500.
\bibitem{BGV} N.~Berline, E.~Getzler, M.~Vergne, \emph{Heat Kernels and Dirac Operators}, Grundlehren Math.\ Wiss.\ \textbf{298},
Springer, Berlin, 1992.
\bibitem{GS} L.~Gass, M.~Stecconi, \emph{The number of critical points of a Gaussian field: finiteness of moments}, Probab.\ Theory
Related Fields \textbf{190} (2024), no.~3--4, 1167--1197, DOI 10.1007/s00440-024-01273-5; arXiv:2305.17586.
```
- *Checked.* [SW] against the registry record of its DOI and its arXiv source (numbering of (1.4), Remark 1.3, §2.1). [GS] against
  the journal record and the arXiv text (Theorem 1.6 is the same statement in both). [BGV] Theorem 2.30 and Theorem 2.26 against the
  book's text.

**F4 (credit: what is new; §11 credit item, lines 674–675).**
- *Problem.* [SW, §2.1] recalls the quantitative local Weyl law
  $\sum_{T'\le t_j\le T}\phi_j(x)\phi_j(y)=T^nB_{n,T'/T}(T\,d(x,y))+O(T^{n-1})$, uniformly for $x,y\in\mathcal M$. It notes that no condition on the
  geodesic flow is used.
- *Consequences for $V=0$.* This gives the local limit of the kernel and the decay of its values at large rescaled distance; the
  normalized error $O(1/T)$ is consistent with the antipodal value of exact order $1/T$ in Remark 7.2. Derivatives near the diagonal
  are due to Canzani–Hanin, cited there. So "the two-point non-degeneracy at all distances without hypotheses on the geodesic flow"
  should not be listed as new by itself. The constructor's derivation (with a potential, with derivatives, by the smooth/edge split)
  is its own, but the known input must be credited.
- *Replace*
  `New are the volume order, general $(M,g)$ and $V$, all $m\ge2$, and the two-point non-degeneracy at all distances without hypotheses on the geodesic flow.`
  *by*
  `The proof is the one-bump theorem of (4), used without change. Its inputs on the kernel are of local Weyl law type: for $V=0$ the local limit of the kernel and the decay of its values at large rescaled distance follow from the quantitative local Weyl law recalled in \cite[\S2.1]{SW}, which uses no hypothesis on the geodesic flow; here they are derived, with a potential and with derivatives uniformly on $M$, from the heat kernel expansion and finite propagation speed. New are the volume order, general $(M,g)$ and $V$, all $m\ge2$, and the verification of the hypotheses of the one-bump theorem on a general closed manifold.`

## 4. Optional remarks

- **R1 (Lemma 6.1 over $\mathbb Q$).**
  - $N-\Omega+1$ is the first Betti number of the connected graph whose vertices are the nodal domains and whose edges are the nodal
    components. This number does not depend on the field, so Lemma 6.1 gives $N\le\Omega-1+b_1(M;\mathbb Q)$, and
    $b_1(M;\mathbb Q)\le b_1(M;\mathbb F_2)$.
  - The inequality is strict for the Klein bottle: $1<2$. My counts on the Klein bottle never saw $N-\Omega+1=2$ (§6).
  - The constructor's Lemma 6.1 ("for every field") already contains this; the sheet can say $b_1(M;\mathbb Q)$ (done in §7).
- **R2 (relation to item (4)).**
  - For $M=\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, $V=0$, $\alpha=0$, the band $\{\mu_j\le T^2\}$ is $\{\lvert k\rvert\le T\}$, so $f_T$ is a constant multiple of the
    ball ensemble of (4) with $L=T$. So (N) contains the ball case of (4). It does not contain the cube case, which is not a spectral
    window of $-\Delta$.
  - On the torus, (4) has the sharper $N\le V\le N+1$; Lemma 6.1 gives $N\le\Omega-1+m$.
  - One sentence in the sheet is suggested (included in §7).
- **R3 ([NS20] on $\mathbb S^2$).** The hedge "appears to apply; this case is not stated there" (§9, §11) is right.
  - The normalized band kernel on the round $\mathbb S^2$ is bounded by $C(1+T\,d)^{-1}$: decay $(T\,d)^{-3/2}$ near the diagonal, and
    antipodal value of exact order $1/T$ by Remark 7.2.
  - I did not check every condition of [NS20]'s regular isotropic ensembles. Keep the hedge.
- **R4 (Theorem C, Lemma 3.8 (E2), presentational).**
  - Lemma 1.1(a) is applied on $\mathbb R\times B(0,2)$, citing Lemma 3.4(b), which applied [KVL] Lemma 6.2 on $[-1,2]\times\bar B(0,1)$.
  - Degenerate zeros on compact subsets of $\mathbb R\times B(0,2)$ are excluded by the same lemma (densities bounded for $\lvert v\rvert<2$ by (H1)).
    Alternatively take $U=(-1,2)\times B(0,2)$.
  - Not specific to manifolds; nothing to change in this target.
- **R5 (Theorem C, measurability of $\lVert\cdot\rVert_{[x]}$).**
  - With translation charts (torus), $x\mapsto\lVert h\rVert_{[x]}$ is continuous. With $E_p=\exp_{p,e(p)}(\cdot/(4T))$ and "any choice" of $e(p)$, it
    need not be Borel.
  - The proof uses it only as a pointwise majorant. In (E1) and (E2) one can use instead
    $m_\alpha(t,w):=\max_{\lvert\beta\rvert\le2}\lvert\partial^\beta\mu_t^{q_\alpha}(w)\rvert$ for $x=E_{q_\alpha}(w)$, $w\in B_\alpha\subset B(0,1)$. It is continuous in $(t,w)$, satisfies
    $m_\alpha\le\lVert\mu_t\rVert_{[x]}$, and obeys (3.3) by the same Minkowski argument, pointwise in $x$. Alternatively choose $e(p)$ measurably.
  - No statement changes.
- **R6 (§8, small-distance scaling).** The $D^{10}$ behaviour of the two-point 1-jet determinant as $D\to0$ ($m=2$) is confirmed by
  the exact limit computation: $4.262\cdot10^{-12}/4.198\cdot10^{-15}\approx1015\approx2^{10}$ between $D=1$ and $D=\frac12$ (§6).
- **R7 (§1.5).** Theorem 2(b) states $b_1(M;\mathbb F_2)$ where Lemma 6.1 proves the bound for every field; $\mathbb Q$ is the sharpest
  choice (R1).

## 5. Literature and credit

**Searches (Dec. 21, 2026).**
1. arXiv API, four batches of queries in titles and abstracts:
   - topic queries such as "variance" with "nodal domains" or "nodal components", "number of nodal domains" with "lower bound",
     "band-limited" with "nodal" or "zero set", "Betti numbers" with "variance" and "Gaussian", "excursion set components" with
     "variance", "random waves" with "fluctuations";
   - author queries: McAuley, Muirhead, Beliaev, Rivera, Wigman, Nazarov and Sodin, Gass, Stecconi, Canzani, Hanin, Letendre, Todino;
   - results screened newest first.
2. Abstracts read: arXiv:2512.17076, 2606.07842, 2601.04002 ([McA26]), 2607.09946, 2612.08914, 2512.17524, 2501.14707, 2511.02784,
   2604.22567, 2411.11429, 2104.05276.
3. OpenAlex: all works citing [NS20] (14) and all works citing [SW] (98), titles screened, abstracts where relevant.
4. Web searches: surveys on nodal domains of random waves; summaries of [BMM25]; variance results for band-limited ensembles. The
   last found results on the nodal volume only, not on component counts.
5. The arXiv sources of [SW] (1510.08500) and [NS16] (1507.02017), read for (1.4), Remark 1.3, §2.1 of [SW] and the examples and
   §1.5.2 of [NS16].

**What is known.**
- *First-order laws.* [NS16, Theorem 3] gives the law of large numbers on manifolds for tame ensembles; its worked examples are
  the trigonometric and Kostlan ensembles, not band-limited ones. [SW, (1.4)] states the law for band-limited ensembles on
  $(\mathbb S^n,g)$, and [SW, Remark 1.3] extends their results to closed manifolds. [SW] also gives limiting topology laws.
- *Kernel asymptotics.* For $V=0$ the local limits of the band kernel and the decay of its values follow from the quantitative
  local Weyl law recalled in [SW, §2.1], with no geodesic-flow condition. Derivatives near the diagonal are due to Canzani–Hanin,
  cited there.
- *Variance lower bounds for component counts.*
  - [NS20]: $L^\sigma$ for regular isotropic ensembles on $\mathbb S^2(L)$ and for spherical harmonics.
  - Item (4) of N094 (this project): trigonometric ensembles on $\mathbb T^m$.
  - [BMM24]: volume-order positivity on $\mathbb R^d$ with fast decay.
  - [BMM25], [McA26]: Euclidean variance asymptotics and limit theorems.
  - None of these covers band-limited ensembles on a general closed manifold, or any manifold when $m\ge3$.

**Conclusion: NEW AS FAR AS WE CAN TELL.**
- New: the volume order $T^m$ on a general closed $(M,g)$ with any smooth $V$, for every $m\ge2$; and any power of $T$ outside the round
  $\mathbb S^2$ with $V=0$.
- On the round $\mathbb S^2$ with $V=0$ and $\alpha<1$, [NS20] appears to give $T^\sigma$ but does not state it (R3).
- The constructor's §9 reaches the same conclusion; only the credit sentence F4 needs changing.

**Credit relative to item (4).**
- *Carried over from (4).* The engine is Theorem C, the one-bump theorem of item (4), used without change. Its mechanism credit carries
  over: the blinking ovals of [NS20, §13.6], the Hoeffding projection, and the decomposition of item (1)(b).
- *New relative to (4): hypotheses verified on a general closed manifold with potential.*
  - Local limits with derivatives, uniformly on $M$, from the heat-kernel expansion [BGV]. For $V=0$ these are known in substance
    ([SW, §2.1]; F4).
  - Bumps, Gram matrix and tails by finite propagation speed, replacing exact Poisson summation on the torus.
  - Far two-point non-degeneracy by the smooth/edge split.
  - Second moments by [GS], replacing Milnor's bound.
  - Transfer to nodal domains on any closed $M$ by Lemma 6.1. On $\mathbb T^m$ the sharper $N\le V\le N+1$ of (4) remains.
- *Overlap with (4).* (N) contains the ball case of (4) (R2).

## 6. Numerics

All runs used `nice -n 10`, at most 2 threads, and `python3 -B` (no bytecode files). This is evidence only; no step of the proof
depends on it.

**(a) `code_audit_A/torus_checks.py`: flat non-square torus $\mathbb R^2/(2\pi\mathbb Z\times2\pi\sqrt2\,\mathbb Z)$, $V=0$, $\kappa=4$.** All six 1-jet
cross-covariance entries are evaluated on the whole torus by FFT, so the maximum over all pairs of points is exhaustive on the grid.

- *Local limit.* $\max\lvert k_T-k\rvert$ on $D\le4$ is $0.0015$, $0.0007$, $0.0002$ ($\alpha=0$; $T=20,40,80$).
- *Far decorrelation (Proposition 4.3).* Largest 1-jet cross entry over all pairs at rescaled distance $D\ge R$, for $T=80$:

| $R$ | 10 | 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|---|
| $\alpha=0$ | 0.395 | 0.132 | 0.041 | 0.017 | 0.007 | 0.003 |
| $\alpha=0.5$ | 0.311 | 0.308 | 0.056 | 0.029 | 0.014 | 0.006 |

  At the half-period points the entries are $\le0.014$ for every $T$.
- *Two-point determinants at exact distances.* Direct sums in 3 directions were compared with the limit field, computed independently
  from Bessel functions to 50 digits. The relative deviation is about 7%, 3% and 1% for $T=20$, $40$, $80$ at $D=0.5$, $1$, $4$, $16$.
  The limit values (normalized by $\sigma_1^4$) are:

| $D$ | 0.5 | 1 | 4 | 16 |
|---|---|---|---|---|
| $\alpha=0$ | $4.198\cdot10^{-15}$ | $4.262\cdot10^{-12}$ | $3.758\cdot10^{-6}$ | $0.2878$ |
| $\alpha=0.5$ | $4.227\cdot10^{-15}$ | $4.289\cdot10^{-12}$ | $3.754\cdot10^{-6}$ | $0.2596$ |

- *Negative control.* The monochromatic band $\lvert\xi\rvert^2=n$ on the square torus ($n=65,325,1105,5525,27625$) has normalized kernel exactly
  $-1.000000$ at $(\pi,\pi)$, at rescaled distances up to $2954$. So decorrelation fails for $\alpha=1$, as the constructor says. The thick
  band $\alpha=0.5$ at the same point gives $0.0168$, $0.0053$, $0.0008$ ($T=20,40,80$).

**(b) `code_audit_A/s2_checks.py`: round $\mathbb S^2$.** Legendre recurrence, with derivatives by finite differences through the
exponential map.

- *Remark 7.2.* Exact rational check for all $0\le l_0\le l_1\le300$: 0 mismatches. Numerically, $T\lvert K(x,-x)\rvert/K(x,x)=1.000$ for $\alpha=0$, and
  $0.658$, $2.000$, $0.667$, $0.667$ for $\alpha=0.5$ and $T=25,50,100,200$, as the formula predicts for the parities of $l_0,l_1$.
- *Far decorrelation.* The largest 1-jet cross entry at $D\ge R$ decreases to the antipodal floor of order $1/T$. For $\alpha=0$, $T=200$ it is
  $0.375$, $0.132$, $0.040$, $0.016$, $0.006$, $0.005$ for $R=10,20,40,80,160,320$.
- *Two-point determinants.* At exact $D=4$ and $16$ they converge to the limit values ($T=200$: $3.83\cdot10^{-6}$ against $3.758\cdot10^{-6}$, and
  $0.2878$ against $0.2878$). At $D=2$ they agree within 10%. $D\le1$ is below the finite-difference accuracy and was not used.
- *Negative control.* A single degree $l$ gives $K(x,-x)/K(x,x)=\pm1.000000$ ($l=25,50,100,200,201$).

**(c) `code_audit_A/lemma61_counts.py`: Lemma 6.1.** Marching squares with one saddle rule for both $N$ and $\Omega$, and exact
identifications for the torus and the Klein bottle.

- *Positive controls.* Known counts are reproduced: torus $\cos x$ gives $(N,\Omega)=(2,2)$; $\cos x+\cos y+0.5$ gives $(1,2)$; Klein $\cos2x$ gives
  $(2,2)$; Klein $\cos2y+0.2$ gives $(2,3)$.
- *Negative control.* $\sin x\sin y$, for which $0$ is not a regular value, gives $N-\Omega+1=-2$, which violates $\Omega-1\le N$. So the
  regular-value hypothesis is needed, and the counter detects its failure.
- *Random band-limited fields* (200 samples each, $T=3,6,12$, $\alpha=0$ and $0.5$). $N-\Omega+1\in\{0,1\}$ in every sample:
  - on the torus ($b_1=2$), consistent with the sharper torus relation of item (4);
  - on the Klein bottle ($b_1(\mathbb Q)=1$, $b_1(\mathbb F_2)=2$), never $2$, consistent with R1.
  - Mean $N$ at $T=12$: about $20$–$25$ on the torus.

**(d) Rerun of `code_A/s2_band_checks.py`.** The output is identical to `code_A/s2_band_checks_output.txt` (empty diff).

## 7. Sheet text I would accept

This is the constructor's §11 with F1–F4 applied, $b_1(M;\mathbb Q)$ (R1) and the sentence of R2. The item is numbered (7), the next free
number on the sheet. Places refer to `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`.

**Answer box** (the "Our progress:" paragraph of the header, lines 37–45). Insert before "--- see the section \emph{Our progress} below.":
```latex
; for the band-limited ensembles $f_T=\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$ of $-\Delta_g+V$ on a closed Riemannian manifold
of dimension $m\ge2$ ($0\le\alpha<1$), $\operatorname{Var}N(f_T)\ge c\,T^m$, also for nodal domains
```

**First line of the section "Our progress"** (lines 108–109). Replace "two-sided bounds for trigonometric ensembles)." by
```latex
two-sided bounds for trigonometric ensembles; a volume-order lower bound for band-limited ensembles on every closed manifold).
```

**The item** (inside the quote, after the block of item (6), before `\end{quote}`):
```latex
\smallskip
\noindent Let $(M,g)$ be a closed connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$ real, and $P=-\Delta_g+V$ with a
real orthonormal eigenbasis $P\varphi_j=\mu_j\varphi_j$. For $\alpha\in[0,1)$ and $T\ge1$ let $f_T=\sum_{\alpha^2T^2\le\mu_j\le T^2}\xi_j\varphi_j$
with $\xi_j$ i.i.d.\ $N(0,1)$ (the finitely many negative eigenvalues are never in the band; for $V=0$ these are the band-limited
ensembles of Sarnak--Wigman \cite{SW}). Let $N(f_T)$ and $\Omega(f_T)$ be the numbers of components of $Z(f_T)$ and of $M\setminus Z(f_T)$.
\begin{itemize}
\item[(7)] \emph{Band-limited ensembles on compact manifolds.} $\operatorname{Var}N(f_T)\ge c\,T^m$ for every $T\ge T_0$, with constants
$c>0$ and $T_0$ that depend on $(M,g,V,\alpha)$ and are not effective. Almost surely $\Omega-1\le N\le\Omega-1+b_1(M;\mathbb Q)$, so
$\operatorname{Var}\Omega(f_T)\ge c'\,T^m$ for $T\ge T_0'$.
\end{itemize}
For $V=0$, $N(f_T)/T^m$ converges in probability to a positive constant: \cite[(1.4)]{SW} states this for spheres with an arbitrary
smooth metric, as a consequence of \cite[Theorem~3]{NS16}, and \cite[Remark~1.3]{SW} extends their results to all closed manifolds. So
(7) gives the volume order from below. For $M=\mathbb T^m$, $V=0$ and $\alpha=0$, $f_T$ is a multiple of the ball ensemble of (4) with
$L=T$, so (7) contains the ball case of (4). No upper bound of order $T^m$ is known for these ensembles; the normalized kernel decays
only like $(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal.
```

**Proof in brief** (new bullet after the bullet on the limit (6)):
```latex
\item \emph{Band-limited ensembles} (item (7)). The one-bump theorem behind (4) is applied on $(M,(4T)^2g)$, with bumps
$\chi(\sqrt{P+c}/T)(\cdot,p)$, $0\le\chi\in C^\infty_c((\alpha,1))$, $c$ a constant with $P+c\ge1$. Its hypotheses follow from two inputs:
the small-time heat kernel expansion of $P+c$ \cite[Theorem~2.30]{BGV}, and finite propagation speed for $\cos(t\sqrt{P+c})$. Gaussian
multipliers, then continuous ones (Stone--Weierstrass), then sharp windows give the local limit of the rescaled kernel with all
derivatives, uniformly on $M$: the stationary field on $\R^m$ whose spectral measure is uniform on an annulus. Finite propagation speed
gives $|\partial^\alpha_x\partial^\beta_y\chi(\sqrt{P+c}/T)(x,y)|\le C_NT^{m+|\alpha|+|\beta|}(1+T\,d(x,y))^{-N}$, which controls the Gram matrix and
the tails of the bumps. Two-point non-degeneracy at large distances, including points joined by many geodesics (antipodal points of the
round sphere, where the kernel is of order $T^{m-1}$), comes from splitting the band indicator into a smooth multiplier, negligible at
large rescaled distance, and two thin edge windows, small by Cauchy--Schwarz against the diagonal. Finite second moments follow from
Gass--Stecconi \cite[Theorem~1.6]{GS}, since $N,\Omega\le\#\mathrm{Crit}(f_T)+b_1(M;\mathbb Q)$. Nodal domains: by the Mayer--Vietoris
sequence for $M=W\cup(M\setminus Z)$, $W$ a collar of $Z$, the first Betti number $N-\Omega+1$ of the graph of nodal domains and nodal
components is the dimension of a quotient of $H_1(M;\mathbb Q)$.
```

**Novelty and credit** (new bullet after the bullet on item (6)):
```latex
\item Item (7): we found no lower bound of order $T^m$, or of any power of $T$, for the variance of the number of nodal components of
band-limited ensembles on a general closed manifold or for $m\ge3$ (searches of Dec.~21, 2026). On the round $\mathbb S^2$ with $V=0$ and
$\alpha<1$ the ensemble is isotropic and its correlations decay like a power of the distance (at antipodal points the normalized kernel
is of order $1/T$), so the bound $T^\sigma$ of \cite{NS20} for regular isotropic ensembles appears to apply; this case is not stated
there. The proof is the one-bump theorem of (4), used without change. Its inputs on the kernel are of local Weyl law type: for $V=0$
the local limit of the kernel and the decay of its values at large rescaled distance follow from the quantitative local Weyl law
recalled in \cite[\S2.1]{SW}, which uses no hypothesis on the geodesic flow; here they are derived, with a potential and with
derivatives uniformly on $M$, from the heat kernel expansion and finite propagation speed. New are the volume order, general $(M,g)$
and $V$, all $m\ge2$, and the verification of the hypotheses of the one-bump theorem on a general closed manifold.
```

**What remains** (new bullet at the end of the list; this is the sheet's "still open" list):
```latex
\item For band-limited ensembles on compact manifolds: an upper bound of order $T^m$ for $\operatorname{Var}N(f_T)$; monochromatic
windows ($\alpha=1$), where the proof of (7) fails (no smooth multiplier fits in the band, and antipodal-type correlations need not
decay); effective constants in (7).
```
The existing bullet "Lower bounds for long-range ensembles: the order of $\operatorname{Var}N$ for spherical harmonics …" stays as it is:
spherical harmonics are monochromatic and are not covered by (7).

**Audit records.** Change the last line to `\item item (6): \texttt{targets/kostlan-variance-limit/AUDIT.md};` and add
```latex
\item item (7): \texttt{targets/bandlimited-variance/AUDIT.md}.
```

**Bibliography** (new entries; [NS16] and [NS20] are already on the sheet):
```latex
\bibitem{SW} P.~Sarnak, I.~Wigman, \emph{Topologies of nodal sets of random band-limited functions}, Comm.\ Pure Appl.\ Math.\
\textbf{72} (2019), no.~2, 275--342, DOI 10.1002/cpa.21794; arXiv:1510.08500.
\bibitem{BGV} N.~Berline, E.~Getzler, M.~Vergne, \emph{Heat Kernels and Dirac Operators}, Grundlehren Math.\ Wiss.\ \textbf{298},
Springer, Berlin, 1992.
\bibitem{GS} L.~Gass, M.~Stecconi, \emph{The number of critical points of a Gaussian field: finiteness of moments}, Probab.\ Theory
Related Fields \textbf{190} (2024), no.~3--4, 1167--1197, DOI 10.1007/s00440-024-01273-5; arXiv:2305.17586.
```

## 8. Progress log (PT)

- 08:53 Start. md5 of `constructor_A.md` = 54d47c94bda96d5125a1bc7f43e96bbb, 747 lines. Read `targets/ROLES.md`, the constructor file,
  the N094 sheet, `targets/trig-variance-lower/constructor_A.md` version 2 (md5 d32cf67f…, 1010 lines; §§1–4) and its `AUDIT.md`
  (coordinator verdict VERIFIED, 07:16 PT; version 2 confirmed 07:38 PT), and [KVL] Lemmas 6.1–6.2 with `kostlan-variance-lower/AUDIT.md`
  (VERIFIED, 04:19 PT).
- 08:55 Skeleton saved.
- 08:55–09:20 Checked (S1) against the [BGV] text, Lemmas 2.1–2.5, Corollary 2.6, Lemma 3.1, Propositions 4.1–4.6, §5, Lemma 6.1,
  Theorem 2(b), Remark 7.2, and [GS, Thm 1.6]. Literature searches (§5). Wrote and ran `code_audit_A/` (§6); reran `code_A/`.
- 09:25 Coordinator scope note received: audit the proof of Theorem C line by line.
- 09:25–09:34 Read [TV] v2 §§1.2–1.3 and §§2–3, [KVL] Lemmas 3.2, 4.1, 5.2, 5.3, 6.1, 6.2, (R), (D), and [KV] Lemma 3.5′. Re-checked
  [SW] (1.4), Remark 1.3 and §2.1 in the arXiv source.
- 09:35 Saved verdict, per-claim table and §2 (Theorem C).
- 09:36 Saved §§3–4 (required fixes F1–F4, optional remarks R1–R7).
- 09:37 Saved §§5–6 (literature and credit, numerics).
- 09:38 Saved §7 (sheet text). md5 of `constructor_A.md` at the end: 54d47c94bda96d5125a1bc7f43e96bbb, 747 lines, **unchanged** since the
  start. `code_audit_A/` contains the three scripts and their outputs only (48 KB, no bytecode files).
- 09:38–09:39 Second pass on Propositions 4.1–4.6 and §5 against the table; one wording change in row 2. Done.
