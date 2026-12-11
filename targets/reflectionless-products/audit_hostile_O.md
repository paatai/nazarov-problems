# Hostile audit O — constructor_O.md (fifteenth pass), reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile auditor O, 2026-12-11. Audited file: `targets/reflectionless-products/constructor_O.md`, md5
`84e5977348f6f59e6145ad65c75f6e0a` (checked before reading). Reference: the FINAL paper `paper/reflectionless-products/main.tex`
(version 12; Section 19 = `sec:nonperiodic`, Theorem 19.12 = `thm:densitywindow`). `blind_statements_O.md` and any blind
reconstruction of O were NOT opened. Scratch code: `code_hostile_O/`.

## Verdict (summary)

| Claim | Verdict |
|---|---|
| O.1 atom identities | **VALID** |
| O.2 one side suffices | **VALID WITH FIXES** (F1, F2: minor, in the "e.g." clause and the choice of η) |
| O.3 two-atom gap identity | **VALID** |
| O.4 one-sided empty intervals ⟹ (H1-loc) | **VALID** |
| O.5 semi-discrete window problem | **VALID** (cosmetic F3) |
| O.6 one-sided gap law | **VALID** (N.11a, N.11b re-checked in full here: VALID) |
| O.7 main theorem | **VALID** |
| O.8 corollary | **VALID** |
| O.9 edge case, no wall contact | **VALID** |
| O.10 | correctly tagged **[conditional on (E1′), (E2)]**; the implication is a sketch, not audited as a proof |

**I found no gap.** Theorem O.7 holds: (H1-loc) at every \(x\in A'\) with \(\inf S<x<\sup S\). Corollary O.8 holds: finite energy on
every compact set avoiding \(E_\nu=A'\cap\{\inf S,\sup S\}\), and so (H1) when \(S\) is unbounded on both sides. This is subject to the
protocol's second check, a blind reconstruction, which is still pending. Required fixes F1 and F2 are minor and fully specified below. F3–F6
are cosmetic or concern citations.

## 1. Cited results: status in the final paper (v12)

The constructor cites v11 labels and "N.x". Here is how they map onto v12; I checked each statement in the TeX.
* N.0 = `lem:goodwindow`, N.1′ = `lem:windowstraddle`, N.3 = `prop:windowdiscrete`, N.6′ = `thm:mergewindow` (with `thm:HMwindow`),
  N.12a = `lem:windoweq`, N.12 = `thm:densitywindow` (Theorem 19.12). All are unmarked in v12 and confirmed by both checks of the
  fourteenth pass (§`subsec:verification`, "Results added in version 12").
* Theorem IP\* = `thm:IPs`: unmarked, stated in §`subsec:seventhresults` "with no further assumption". So it is verified and holds
  **without (H1)**. Only its consequence in \(\mathbb R^d\) carries ‡, and O does not use that consequence.
* Prop FE = `prop:FE` and Theorem T\* = `thm:Ts`: unmarked, without (H1).
* Prop WI = `prop:WI` is † in full generality, but Section 19 uses it only for good windows, which is its case confirmed by both checks
  (`rem:blindroutes`(b)). Through N.1′, O uses only good windows. OK.
* `cor:atomsH1free` is †. O.1 re-proves part (a) of it (atoms are admissible and \(W_\nu=c\) there) from verified results only. Correct; see §2.
* **N.11a (line Riemann inequality) and N.11b (pinned comparison) are not in the paper.** The paper's `lem:riemann` is the periodic
  analogue. I re-checked both proofs line by line (§6). **F4:** any write-up of O.6 must include these two short proofs.
* About \(C_*\): Theorem 19.12 sets \(\mathcal U=[u_1/4,(u_2+3m_\Omega)/4]\), \(K_{\rm eq}=Q_{\rm eq}(\mathcal U)\), \(C_*=\max_{K_{\rm eq}}f_{\rm eq}\),
  with \(u_1=F_\Omega(a'-\delta)\) and \(u_2=F_\Omega(b'+\delta)\), and δ chosen inside the proof. O fixes δ in advance. This is the same
  constant once the proof of Theorem 19.12 uses the same δ. **F5:** say so explicitly.

## 2. O.1 (atom identities): VALID

* Theorem IP\* gives an \(\varepsilon\) with both one-sided punctured neighbourhoods ν-null. This is verified and holds without (H1), as above.
* Set identities, checked. Take \(p'\in(p-\varepsilon,p)\). A pair in \(\{y<p'<x\}\) but not in \(\{y<p\le x\}\) has \(x\in(p',p)\). A pair in the second set but not
  the first has \(y\in[p',p)\). Both sets are \(\nu\otimes\nu\)-null. So \(X_\Omega(p')=X^-_\Omega(p)\), and \(Z(p')=Z(p)\) because \([p',p)\) is null. Since
  `lem:windowstraddle`(ii) gives \(X_\Omega=Z\) a.e., one good \(p'\) is enough. This is what "the limits \(p'\uparrow p\)" means here: no limit
  is needed, because both sides are constant on \((p-\varepsilon,p)\). The right side, with \(x\in(p,p']\) and \(y\in(p,p')\), is the same.
* So \(X^\pm=Z\) with equality, which is stronger than `lem:windowstraddle`(iii) (an inequality at every point). (ii) splits off \(x=p\),
  resp. \(y=p\), correctly. \(Z\) is bounded, so \(L,R<\infty\), and admissibility follows.
* (iii): \(w(L-R)=Z(p)-Z(p+)=-w(W^\Omega(p)-c)\). From `eq:field` and `eq:WOmega`, \(W_\nu-W^\Omega=\int_\Omega k(\cdot-\tau)\,d\nu\) (using \(k(0)=0\)), so
  \(W_\nu(p)=c\). Checked.

## 3. O.2 (one side suffices): VALID WITH FIXES

* (a) \(C_\Omega=\sup_{[a,b]}|c-W^\Omega|<\infty\) by `lem:goodwindow`(b). The truncation error is \(\le(r/2)^{-\beta}\nu(\Omega)\) for \(p\in I'\). Correct.
* (b) The atom/atom, atom/non-atomic and non-atomic/non-atomic split is correct. So is \(L_I+R_I\le2\min+C_I\). The converse is immediate.
  The density bound near \(x\) is legitimate. `thm:densitywindow` needs only \(a<a'<b'<b\) with \(\nu((a,a'))>0\) and \(\nu((b',b])>0\). It does
  **not** need \(x\) to be charged on both sides; that restriction appears only in `thm:noSC` and `cor:H1atoms`. Since \(\inf S<x<\sup S\),
  support points beyond \(x\pm(r_0+2\delta)\) exist, so the bound covers one-sided points of \(A'\). This is exactly where \(\inf S<x<\sup S\) is used.
* \(C_*\) depends on \(r\) through \(u_1,u_2\). The constant for \(r_0\) bounds \(\nu_{\rm na}\) on \((x-r_0,x+r_0)\supset I\) for every \(r\le r_0\). Harmless.
* **F1 (required, minor).** In the "e.g." clause, \(R_I(p)=\int_{(p,x+r)}\) and \((p,x+r)\not\subset(p,p+r)\) when \(p<x\). Fix: \(R_I(p)\le C_\beta Kr^{1-\beta}+r^{-\beta}\nu(I)\),
  still bounded uniformly. Also, the dyadic shells are half-open; use \(\nu((p,p+s])\le\lim_{s'\downarrow s}\nu((p,p+s'))\le Ks\). The main chain does not use this clause.
* **F2 (required, minor).** In the proof, \(\eta\) must satisfy \(\eta<\delta\). Then \((y_--\eta,y_-+\eta)\subset(a,a'-\delta)\) and
  \((y_+-\eta,y_++\eta)\subset(b'+\delta,b]\) for all \(r\le r_0\).
* "Consequently": correct. (H1-loc) holds iff the min-sum is finite for some \(r\), using monotonicity in \(r\) and the converse with \(I=(x-\rho,x+\rho)\).

## 4. O.3 (two-atom gap identity): VALID

Re-derived from the field-difference formula and \(W_\nu(p)=W_\nu(p')=c\) (O.1). The atom terms give \(-(w+w')g^{-\beta}\). The integrands are
positive, the mean-value bounds are correct, and absolute convergence follows from admissibility and restricted growth. It is not used in O.7.

## 5. O.4 (packing): VALID

* \(E_p\) is open and ν-null, so \(E_p\cap S=\emptyset\). An atom \(q>p\) with \(\sigma_p=+\) therefore satisfies \(q\ge p+\kappa w_p\).
* For two facing atoms \(p<p'<q\), we have \(p'\notin E_p\), so \(E_p\subset(p,p')\) and \(E_{p'}\subset(p',q)\) are disjoint. All lie in \((x-r,q)\subset(q-2r,q)\).
* \(\kappa w_p(q-p)^{-\beta}\le\int_{E_p}(q-u)^{-\beta}du\), since \(q-u<q-p\). The sum is \(\le(2r)^{1-\beta}/(1-\beta)\); the factor 2 covers the two sides.
* Step 2: if \(\sigma_p=+\), every atom of \((p,x+r)\) is faced by \(p\). The non-atomic part is \(\le C_*(2r)^{1-\beta}/(1-\beta)\) because
  \((p,x+r)\subset I\). Tonelli is applied to a nonnegative double series. The constant is correct.
* O.2(b) is applied with the sum over \(A\cap I'\subset A\cap I\), which is legitimate.
* Adversarial checks. An atom crowded on both sides costs nothing itself; its neighbours pay for it, as stated. Tight pairs are allowed.
  Every quantifier ("every atom of \(I\)", "one side per atom") matches what O.6 delivers.

## 6. O.5 and O.6 (the new steps): VALID

**O.5(a).** Helly selection preserves "constant on every cell \(\ne J\)". \(V\) and \(U\) are bounded and continuous on compact ranges, so
dominated convergence applies. Strict convexity comes from \(U\) along \(R_s\), and the pair term is convex along \(R_s\) for monotone
\(R_0,R_1\). Correct.

**O.5(b) (density \(\mu_J\le C_*m_1\)).** Checked step by step.
1. \(\mathcal E(\hat R)\le\mathcal E(R_k)\le\mathcal E(\tilde R_k)\to\mathcal E(\hat R)\). Here \(\tilde R_k\) is monotone, including at \(\partial J\) (\(x_L\le\hat R\) on \(J\)), it is
   a step function on \(\mathcal P_{n,k}\), and it converges at the continuity points of \(\hat R\). Helly and uniqueness then give \(R_k\to\hat R\) a.e.
   along a subsequence.
2. Runs stretch. \(\mathcal P^0_k\) and \(\mathcal P_{n,k}\) share the sub-cells of \(J\). Merging happens only outside \(J\), and every step has
   \(N\ge3\). By `thm:mergewindow`, each gap between consecutive sub-cells of \(J\) is non-decreasing along the chain.
3. Every cell of \(\mathcal P^0_k\) is at most \(2h_k\), so \(|R_{q^{\mathcal P^0_k}}-Q_{\rm eq}|\le\varepsilon(2h_k)\) on \(\mathcal U\), by the definition in Step 1
   of 19.12. It needs \(J\subset\mathcal U\), which holds for \(n\ge n_0(j)\): \(J\subset(u_1-2m_n,u_2+2m_n)\subset[u_1/4,(u_2+3m)/4]\) once
   \(2m_n\le\frac34\min\{u_1,m-u_2\}\).
4. \(\hat R(s')-\hat R(s)\ge Q_{\rm eq}(s')-Q_{\rm eq}(s)\ge(s'-s)/C_*\) on a full-measure set. The last step uses \([Q_{\rm eq}(s),Q_{\rm eq}(s')]\subset K_{\rm eq}\),
   which holds because \(s,s'\in\mathcal U\) and \(Q_{\rm eq}\) is continuous and increasing, and also \(\mu_{\rm eq}([Q_{\rm eq}(s),Q_{\rm eq}(s')])=s'-s\).
5. Hence \(\mu_J(T)\le C_*|T|\), and the bound extends to open sets and then to \(m_1\) by outer regularity.

**Why it is the same \(C_*\) as in Theorem 19.12:** the proof uses only \(J\subset\mathcal U\), \(\varepsilon(\cdot)\) taken over \(\mathcal U\), and \(f_{\rm eq}\le C_*\) on
\(Q_{\rm eq}(\mathcal U)\). These are the same \(\mathcal U\), \(K_{\rm eq}\) and \(C_*\) as in 19.12 for the same \(\Omega,a',b',\delta\). I confirm it.

**O.5(c).** The reduction to \(\mathfrak E(\mu)\) on \([x_L,x_R]\) is correct; the cross terms produce \(\Phi\). The variational inequality comes from
\((1-s)\mu_J+sW\delta_y\). The cusp contradiction holds: \(V*\mu_J\) is Lipschitz by (b), \(U\) is Lipschitz, and the other cells are at positive
distance. The strict order of the other cells follows from the N.3(a) cusp argument. A group of equal cells cannot straddle \(J\). Moves at a
wall go inward. **F3 (cosmetic):** "exactly one nondecreasing \(R|_J\)" should read "unique up to a.e. equality".

**O.5(d).** Correct.

**N.11a (re-checked in full).** \(\varphi(t)=A(t)^{-1/\beta}-t\) satisfies \(\varphi(0)=\kappa_\beta\) and
\(\varphi'=\beta^{-1}A^{-1/\beta-1}(t^{-\beta}-(t+1)^{-\beta})-1\ge0\). This uses \(t^{-\beta}-(t+1)^{-\beta}=\beta\int z^{-1-\beta}\ge\beta A^{(1+\beta)/\beta}\), by
Jensen with \(s\mapsto s^{(1+\beta)/\beta}\). **VALID.** It is the reverse of Hermite–Hadamard for the convex decreasing \(z^{-\beta}\), and it is
consistent because \(\kappa_\beta\le e^{-1}<\frac12\). Numerics: `code_hostile_O/check_O6_ineqs.py` gives a minimum relative margin of
\(-2\times10^{-16}\) (equality at \(t=0\)) over \(\beta\in[0.02,0.98]\) and \(t\in[0,10^6]\).

**N.11b (re-checked in full).** It allows \(\rho\in\mathbb R^N\) with \(\rho\le b\) and no lower bound. At \(\max D=D_s>0\), \(s\ne A\) and
\(\rho_s\in(a,b]\), and the comparison of \(f_s\) uses only that the order is the same and that \(D_l\le D_s\). Entries of \(\rho\) below \(a\) are
harmless. This matters, because the left shift in O.6 Step 3 can push entries below \(a\). The mirror needs \(\rho\ge a\) and allows entries
above \(b\), which is what Case 2 has. **VALID.**

**O.6.**
* Step 1. The bathtub argument is correct: \(\mu_J-\mu^*\) changes sign once, at \(t_0\ge y_1\), by O.5(b). It gives
  \(y_1+W/2C_*\le\bar y\le y_2-W/2C_*\), and with \(\kappa_\beta<\frac12\) the chain \(x_L<y_1<\zeta_L<\bar y<\zeta_R<y_2<x_R\).
* Step 2. \(F_\sigma(\rho)-\hat F_\sigma\) equals the bracket exactly. Right of the block: bathtub plus N.11a, with \(t=u\) and \(L=W/C_*\), give
  \(\int(x_\sigma-y)^{-\beta}d\mu_J\le W(x_\sigma-\zeta_R)^{-\beta}\). Left of the block: Jensen and \(\bar y<\zeta_R\). So \(F_\sigma(\rho)\ge c\) wherever \(x_\sigma\in(a,b]\).
* Step 3. In Case 1 (\(s\le0\)): \(\rho^s_\sigma\in(a,b]\) implies \(x_\sigma\in(a,b]\) and \(W^\Omega(x_\sigma+s)\ge W^\Omega(x_\sigma)\). N.11b then gives
  \(q^*_{A+1}-\zeta^*\ge x_R-\zeta_R>\kappa_\beta W/C_*\). Case 2 is the mirror, with \(\rho'\ge a\) and entries above \(b\) allowed. Both checked.
* Independent numerics (`check_O6_ineqs.py`, 4000 random step densities with \(\mu_J\le C m_1\), \(\beta\in(0.02,0.98)\), 30 distances each): all four
  bracket inequalities hold, with minimum relative margin \(+2.5\times10^{-6}\).
* Step 4. \(e=\kappa_\beta w/C_*\le\kappa_\beta W_n/C_*\), with a constant independent of \(n\). `prop:windowdiscrete`(c) gives \(\zeta^*_n\to p\) and weak
  convergence; the standard partitions satisfy its uniform hypothesis. \(O_\eta\subset(\zeta^*_n,\zeta^*_n+e)\) and is relatively open, so the
  portmanteau theorem applies. The case \(p+e>b\) is excluded by \(\nu((b'+\delta,b])>0\).
* Why the atom keeps its empty side in the limit: for each \(n\) one side is empty in the discrete minimizer. One side recurs along a
  subsequence, and open-set lower semicontinuity transfers the emptiness to \(\nu\). There is no localisation issue, because only the side
  is kept, not \(\zeta^*\).
* Adversarial checks. (i) A cell next to \(J\) sits at a wall (\(x_R=b\) or \(x_L=a\)): handled by the KKT inequalities. (ii) \(J\)'s
  neighbours are other atom cells: the argument treats all cells alike. (iii) The comparison is semi-discrete against discrete. It does not
  need the semi-discrete minimizer to be a limit of the discrete ones, since only its KKT conditions and order are used. (iv) Consistency
  with known examples: the self-similar half-line atoms (gap/weight → ∞ at 0) and periodic measures (`thm:gaplawall` gives both sides) agree.

## 7. O.7 and O.8: VALID

* O.7: the same \(\Omega,\delta,r_0\) and \(C_*\) feed N.12 (density on \(I_0=(a',b')\)), O.6 (OSG with \(\kappa=\kappa_\beta/C_*\) for every atom of \(I_0\)) and
  O.4 (with \(r=r_0\)). The quantifiers match.
* O.8: by IP\*, \(A\cap A^d=\emptyset\), so \(A'=\bar A\setminus A=A^d\) is closed. Points of \(K\cap A'\) are interior to \((\inf S,\sup S)\) because \(x\notin E_\nu\)
  and \(A'\subset S\). Points of \(K\setminus A'\) get a closed neighbourhood avoiding \(A'\), and Prop FE applies. A Lebesgue number argument gives
  finitely many pieces plus \(\lambda^{-\beta}\nu(K)^2\). The equivalence with (H1) is correct.
* **(H1-loc) away from the ends of the support is established** (pending blind reconstruction): for every \(x\in A'\) with \(\inf S<x<\sup S\).
  Hence (H1) holds whenever \(E_\nu=\emptyset\), for instance when \(S\) is unbounded on both sides. What remains open is
  \(x\in A'\cap\{\inf S,\sup S\}\) (finite endpoints of \(S\) at which atoms accumulate).

## 8. O.9 (briefly) and O.10

* O.9: VALID. T\*(i) applies to \((-\infty,x)\) since \(x\notin A\). \(W_\nu\) is strictly decreasing left of \(S\). \(W^\Omega\ge W_\nu\) on \([a,x)\).
  The Hölder bound for \(V\) gives \(P(t)-P(x-1)\ge c_0d-m_\Omega d^{1-\beta}/(1-\beta)>0\) for \(d>M_0\). Strict convexity of \(P\) left of \(\alpha\) makes it
  strictly decreasing on \([a,\alpha]\).
* O.10: correctly tagged conditional on (E1′) and (E2), and not used in O.7/O.8. Its proof ("the hypothesis was used only to …") is a
  sketch. If (E1′) and (E2) are ever proved, it needs a full write-up, in particular N.12 Step 3 with \(a'=a\) and \(\mathcal U_0\) not compact.

## 9. Numerics (spot check) and novelty

* `code_O/exp_semidisc.py` was re-run in reduced form (`code_hostile_O/repro_semidisc.py`, 8 trials per β, same seed and solver
  `code_N/window_eq.py`). Minimum ratios were 1.66, 2.08 and 3.56 for β = 0.2, 0.5, 0.8, with both gaps above \(\kappa_\beta W/f\) in every
  accepted solve. This agrees with the reported 1.57, 1.95 and 3.46 over 40 trials. The reported "micro" and "macro" minima coincide because
  \(f_{\rm micro}\) and \(f_{\rm macro}\) agree to about 0.05% in every solve (printed in `repro_semidisc.log`): the fine block is nearly uniform at
  its densest part. This is not an artefact. The numerics are evidence only, and no proof uses them.
* Novelty: one web search (reflectionless measures, Riesz transform of codimension < 1, atoms, local energy) found nothing on this question.
  It is internal to the project's paper (open problem (H1-loc) in §`subsec:problems`). **NEW AS FAR AS WE CAN TELL.**

## 10. Fixes

* **F1 (required, minor):** O.2 "e.g." clause: \(R_I(p)\le C_\beta Kr^{1-\beta}+r^{-\beta}\nu(I)\); half-open shells.
* **F2 (required, minor):** O.2 proof: choose \(\eta<\delta\).
* F3 (cosmetic): O.5(c) "exactly one" should read "unique up to a.e. equality".
* F4 (citations): include the proofs of N.11a and N.11b, which are not in the paper. Cite N.0/N.1′/N.3/N.6′/N.12/N.12a by their v12 labels.
* F5 (citations): state that \(C_*\) is the constant of Theorem 19.12 for the same \(\Omega,a',b',\delta\), with δ fixed in advance.
* F6 (wording): §0 says "version 11"; the final paper is version 12, and the labels are unchanged.

STATUS: complete.
