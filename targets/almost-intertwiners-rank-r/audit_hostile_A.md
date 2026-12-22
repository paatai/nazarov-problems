Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N013, item (c): almost intertwiners with commutators of every rank)

Audited file: `targets/almost-intertwiners-rank-r/constructor_A.md`, md5 `726c8017fdecf4002d0a8dd0760f6063`. Started 00:13 PT, 22 December 2026. No `blind_*` file was opened. Third-party papers were kept outside the repository.

## 0. Verdicts

| Claim | Mathematics | Novelty |
|---|---|---|
| Theorem 1 (structure for compact \(K\)) | **VALID** | new as far as I can tell |
| Lemma 1, Theorem 3 (a) (formula for pairs, Clark pair) | **VALID** | known in substance; credits incomplete (F2) |
| Theorem 2 (criterion with one analytic function \(F\)) | **VALID** | **weaker than claimed**: for \(r=1\) and singular \(U_1\) it is equivalent to a combination of known theorems on embeddings of model spaces (§5.2, F1). The symmetric form, general unitary operators and \(r\ge2\): I found no source |
| Theorem 3 (b) (canonical form) | **VALID** (say \(1\le r<\infty\)) | new as far as I can tell |
| Corollary 4 (matrix \(A_2\), \(m_1+m_2\le r\)) | **VALID** | known for \(X=I\); in general new only as a consequence of Theorem 2 |
| Corollary 5 (Kapustin's conjecture fails with \(X=I\)) | **VALID** | new in the literature as far as I can tell; the project already had a remark in this direction (F8) |
| §12 sheet text | needs the changes F1–F10 | |

I found no error in a proof. All required changes concern wording, credits and one overclaim ("between arbitrary measures"). One strengthening is mine: for *every* compact \(K\) the operators \(W_1,W_2\) can be chosen singular if \(U_1,U_2\) are (§4.1). It needs a second check before it goes on the sheet.

**Match and status.** Item (c) of the sheet asks for "a description … beyond the criterion of [Ka15], for instance by testing conditions". The structural part is answered, by an if-and-only-if theorem for all compact commutators and by a parametrization for finite rank. The testing part is not answered for \(r\ge2\). Recommendation: N013 stays **partial**; item (c) is replaced by the testing question (§6).

## 1. Line-by-line check

**Theorem 1.**
- *Converse.* \(U_2J_2^*=J_2^*W_2\) is the adjoint of \(J_2U_2^*=W_2^*J_2\). Correct.
- *Step 0.* \(K=BA^*\) by the polar decomposition; \(A,B\) are injective, \(\operatorname{ran}A^*\) is dense, \(A,B\in S_{2p}\) iff \(K\in S_p\). Correct.
- *Step 1.* The form is \(\ge(1-\|X\|)(\|h_1\|^2+\|h_2\|^2)\). \(\langle Vh,Vh\rangle-\langle h,h\rangle=2\operatorname{Re}(Kh_1,U_2h_2)\), and \(\|u\|^2-\|w\|^2=2\operatorname{Re}(A^*h_1,B^*U_2h_2)\). So (3.1) is correct. Adjoints with respect to the new, equivalent inner product do not change Schatten classes.
- *Step 2.* The projection of \((0,k)\) to \(\mathcal D\) and \(R_u^*(0,k)=(I+uu^*)^{-1/2}k\) are correct, hence \(\mathcal D_0=\mathcal D_{00}+\omega E\). \((I\mp\mathcal D_{00})E^{-1}\) is the identity plus a compact operator, so its spectrum is countable. This is the only place where compactness of \(K\) is needed. For finite rank only finitely many \(\omega\) are excluded.
- *Step 3.* (3.2) has a unique solution because \(I\mp\mathcal D_0\) are invertible. Isometric by unitarity of \(\tilde{\mathcal V}\); onto by the same argument for \(\tilde{\mathcal V}^*\) (both sign computations checked). On \(J_1\mathcal H_1\) \(w=u\), on \(J_2\mathcal H_2\) \(w=-u\); this gives (1).
- *Step 4.* \(k_1-k_2=2(I+\mathcal D_0)^{-1}k_1\), (3.3), (3.4) are correct; \(J_2^*\mathfrak b=B\) uses the density of \(\operatorname{ran}A^*\). \(\mathcal C_0=w-\mathcal D_0u\) and \(\mathcal B_0^*=(u-\mathcal D_0^*w)V^{-1}\) are correct. For \(p<1\): \(s_{m+n+1}(ST)\le s_{m+1}(S)s_{n+1}(T)\) gives \(S_{2p}S_{2p}\subset S_p\) for all \(p>0\).
- *Step 5.* \(W_1-V=\mathcal B_0(k_1-u)\in S_1\). (Shorter: \(W_1-V=(W_1-W_2)J_2\pi_2\), \(\pi_2(h_1,h_2)=h_2\).) Pearson's theorem in the unitary form, as quoted in arXiv:1504.03820, allows a bounded identification operator \(Z\) that is not unitary. \(\Omega f=0\) contradicts \(\|U^{-n}ZW_1^nf\|\ge\|Z^{-1}\|^{-1}\|f\|\). Correct.

*Independent cross-check of the main point.* \(V\) is isometric on \(\{h:B^*U_2h_2=0\}\supset J_1\mathcal H_1\) and on \(\{h:A^*h_1=0\}\supset J_2\mathcal H_2\), by (3.1). For rank \(r\) these subspaces have codimension \(r\), so \(V\) extends from each of them to a unitary operator. This gives (1), (2) at once, but only \(\operatorname{rank}(W_1-W_2)\le2r\). The colligation is what makes the rank equal to \(r\).

**Lemma 1.** \(\Gamma+\Gamma^*=\Gamma^*N\Gamma=\Gamma N\Gamma^*\) (both orders needed, both true); \(\mathfrak a^*R\mathfrak b=F(F_0^*)^{-1}+I\); \((W_2-z)^{-1}\mathfrak b=-R\mathfrak bF_0^*F^{-1}\); the order of factors in (4.1) is right for \(r\ge2\). Converse: \(\operatorname{ran}\mathfrak c\subset\operatorname{ran}\mathfrak a\) uses that \(\mathfrak a^*\) is onto \(\mathbb C^r\); \(\Gamma\) is invertible since \(\mathfrak c\) is injective. Correct.

**Theorem 2.**
- *(ii)⟹(i).* \(\operatorname{Re}F(0)\ge A^*A>0\). \(\Sigma\ge M_A\) and \(\Sigma_2\ge M_B\) because \(P_{\varrho\zeta}[\Sigma-M_A]\,dm\to\Sigma-M_A\) weakly* as matrix measures. \(L_1,L_2\) are well defined contractions with \(L_1W_1=U_1L_1\), \(L_2W_2=U_2L_2\); the extension of \(L_2\) by zero is legitimate because the closed span of \(W_2^n\mathfrak b\mathbb C^r\) reduces \(W_2\). \(X=L_2L_1^*\) has the commutator \(L_2\mathfrak b\mathfrak a^*L_1^*=BA^*\). Correct.
- *(i)⟹(ii), \(\|X\|<1\).* \(J_iJ_i^*\) commutes with \(E_{W_i}\), since \(J_i\mathcal H_i\) reduces \(W_i\). Correct.
- *\(\|X\|=1\).* \(\|F_t(0)^{-1}\|\le1/\lambda_{\min}(A^*A)\), \(\|F_t(0)\|\le4/(t^2\lambda_{\min}(B^*B))\). With \(\operatorname{Re}F_t\ge0\), \(\operatorname{Re}F_t^{-1}\ge0\) the Herglotz representation bounds both families locally uniformly. \(FG=I\) in the limit. Correct.

**Theorem 3 (b).** \(\mathcal G_0\) contains \(\operatorname{ran}\mathfrak b\) because \(\mathfrak b=W_1\mathfrak a\Gamma\), and it reduces \(W_2\). \(YU_1=U_2Y\) uses \(W_1=W_2\) on \(\mathcal G_0^\perp\). The model on \(L^2(\Sigma)\) is right. Correct for \(1\le r<\infty\).

**Remark on Clark operators.** \(\operatorname{Re}F=P[\Sigma]\), \(F^{-1}=(I-\Phi)(I+\Phi)^{-1}\), so \(\Sigma\) and \(\frac14\Sigma_2\) are the Aleksandrov–Clark measures of \(\Phi\) at \(1\) and \(-1\). \(\Sigma\perp m\) gives \(I-\Phi^*\Phi=0\) a.e. (\(\det(I-\Phi)\ne0\) a.e.). Correct; I also checked numerically that both operators are rank \(r\) perturbations of one contraction with characteristic function \(\Phi\).

**Corollary 4.** (a) \(\operatorname{Re}F^{-1}=(R+SR^{-1}S)^{-1}\le R^{-1}\). Correct. (b) \(P_{\varrho\zeta}[\tau]\to\infty\) for \(\tau_s\)-a.e. \(\zeta\), and the entries of \(P[M_A]/P[\tau]\) converge \(\tau\)-a.e. to the densities (the entries are complex measures \(\ll\tau\), so the relative Fatou theorem applies). \(\operatorname{tr}(\dot M_A\dot M_B)=0\) gives \(\dot M_A\dot M_B=0\). Correct. *Second proof:* \(M_A\le\Sigma\), \(M_B\le\Sigma_2\), and \(\Sigma_s\), \((\Sigma_2)_s\) are vector mutually singular by Corollary 4.6 of arXiv:2005.02897 with \(\alpha=-I\).

**Corollary 5.** \(U_2^nXU_1^{-n}=cJ_2^*W_2^nW_1^{-n}J_1\) for all \(n\in\mathbb Z\). The verified examples of `targets/singular-almost-intertwiners/` have exact rank \(r\) for every \(r\ge3\). Finite rank is trace class, so \(W_1,W_2\) are singular. Correct.

## 2. Degenerate cases

- *Degenerate \(F\).* \(\operatorname{Re}F(z)\ge\frac{1-|z|}{1+|z|}A^*A>0\), so \(F(z)\) is invertible automatically and the words "with invertible values" are superfluous. No \(F\) with singular values can occur, also not in the limit \(t\to1\).
- *\(K=0\):* \(\mathcal K=0\), \(W_1=W_2\). *Infinite rank:* \(\mathcal K\) is infinite dimensional and all steps are written for this case.
- *Common atoms, \(r=1\).* If \(M_A\) and \(M_B\) have a common atom, no \(X\) exists (the diagonal entry of the commutator vanishes) and no \(F\) exists (\(|F|\) and \(|F|^{-1}\) would both be \(\ge c/(1-\varrho)\) on the radius). The criterion is consistent, but see F3.
- *Dimension one.* The example in §8.1 of the constructor is right; the constant 4 is exact.
- *\(c=\|X\|\)* is excluded in Theorem 1 and is not claimed.

## 3. Numerics (`code_audit_A/independent_checks.py`, finite matrices, written from the statements)

| Check | Result |
|---|---|
| T1 Lemma 1, (4.1), \(r\le4\) | error \(5\cdot10^{-15}\) |
| T2 (ii)⟹(i): 300 random \((F,M_A,M_B)\) | \(\max\|X\|=0.892\le1\); equals \(L_2L_1^*\) up to \(10^{-12}\) |
| T3 (i)⟹(ii), \(\|X\|=0.9,\ 0.99,\ 0.9999\) | both differences positive on the disc |
| T4 Theorem 1, 60 random cases | error \(8\cdot10^{-14}\), ranks equal |
| T5 Corollary 4 (a) | largest quotient found \(2.0000\): the constant 2 is attained |
| T6 Clark remark | singular values of the characteristic function and of \(\Phi\) agree up to \(2\cdot10^{-15}\) |
| T7, T8 dictionary of §5.2, \(r=1,2,3\) | \(2\cdot10^{-10}\) (quadrature), \(5\cdot10^{-15}\) |

In T4 the quotient \(\|W_1-W_2\|_1/\|K\|_1\) was between 1.3 and 51. So Theorem 1 gives equality of ranks and of Schatten classes, not of norms; the text claims nothing more. The constructor's `code_A/overlap_check.py` was re-run: identities up to \(10^{-12}\), minimal eigenvalues positive.

## 4. The attack points of the task

### 4.1 When are \(W_1,W_2\) purely singular?

*Trace class.* If \(K\in S_1\) and \(U_1,U_2\) are singular, every pair produced by the construction is singular (Step 5).

More generally, if \(K\in S_1\) and \(\mathcal G=J_1\mathcal H_1+J_2\mathcal H_2\), then every pair with (1)–(3) is singular, by the short form of Step 5 (the sum is direct and closed because \(\|X\|<c\)).

*Not automatically beyond \(S_1\).* Example. Let \(S\) be the bilateral shift on \(L=\ell^2(\mathbb Z)\) and \(D\) a diagonal unitary operator, \(Df_n=\delta_nf_n\), with \(S-D\in\bigcap_{p>1}S_p\) (Weyl, von Neumann, Kuroda). Let \(U_1e_n=-\delta_ne_n\) on \(\mathcal H_1\) with orthonormal basis \((e_n)_{n\ge1}\). Let \(T\) be the unitary operator on \(\mathcal G=\mathcal H_1\oplus L\) that rotates the plane of \(e_n,f_n\) by the angle \(t_n=1/(n+1)\). Put \(W_1=U_1\oplus S\), \(W_2=T(U_1\oplus D)T^*\), \(J_1\) = inclusion of \(\mathcal H_1\), \(U_2=D\), \(J_2=T|_L\), \(X=cJ_2^*J_1\). Then (1), (2) hold, \(Xe_n=c\sin t_n\,f_n\), \(Ke_n=-2c\,\delta_n\sin t_n\,f_n\). So \(K\in S_p\) iff \(p>1\), and the same is true for \(W_1-W_2\). Hence (3) holds, \(\mathcal G=J_1\mathcal H_1+J_2\mathcal H_2\), \(U_1,U_2\) are diagonal, and \(W_1\) is not singular. So (1)–(3) do not imply singularity.

*Strengthening (mine; needs a second check).*
> **(4′)** If \(U_1,U_2\) are singular, then for every compact \(K\) the operators \(W_1,W_2\) in Theorem 1 can be chosen singular, with (1), (2), (3) unchanged.

*Proof.* For \(K\in S_1\) this is (4). Let \(K\notin S_1\), so \(\operatorname{rank}K=\infty\), and take \(W_i,J_i\) from Theorem 1. Let \(\mathcal A_i\) be the absolutely continuous subspace of \(W_i\). Since \(J_i\mathcal H_i\) reduces \(W_i\) to a singular operator, \(\mathcal A_i\perp J_i\mathcal H_i\).
\(\mathcal A_i\) is separable: let \(\mathcal N\) be the closed span of \(W_1^n\operatorname{ran}\mathfrak a\), \(n\in\mathbb Z\); it is separable because \(\mathfrak a\) is compact. On \(\mathcal N^\perp\) \(\mathfrak a^*=0\), so \(W_2=W_1\) there, and \(\mathcal N\) reduces both operators. Let \(Q\) be the projection onto \(\mathcal N^\perp\). \(QJ_iU_i=W_iQJ_i\), so the vectors \(QJ_ih\) have singular spectral measures, and \(\mathcal N^\perp=QJ_1\mathcal H_1+QJ_2\mathcal H_2\) since \(\mathcal G=J_1\mathcal H_1+J_2\mathcal H_2\). So \(W_i|_{\mathcal N^\perp}\) is singular and \(\mathcal A_i\subset\mathcal N\).
By the theorem of Weyl, von Neumann and Kuroda (S. T. Kuroda, Proc. Japan Acad. 34 (1958), 11–15, for the unitarily invariant norm \(\sup_n\sum_{k\le n}s_k/\sum_{k\le n}k^{-1}\); for \(W=e^{iH}\) use \(e^{i(D+\Delta)}-e^{iD}=i\int_0^1e^{is(D+\Delta)}\Delta e^{i(1-s)D}ds\)) there are diagonal unitary operators \(D_i\) on \(\mathcal A_i\) with \(D_i-W_i|_{\mathcal A_i}\in\bigcap_{p>1}S_p\). Let \(\hat W_i=D_i\) on \(\mathcal A_i\) and \(\hat W_i=W_i\) on \(\mathcal A_i^\perp\). These are singular, \(\hat W_iJ_i=J_iU_i\), and (2) does not involve \(W_i\). \(\hat W_1-\hat W_2\) is compact, it is in \(S_p\) for \(p>1\) iff \(K\) is; for \(p\le1\) neither is, because \(K=cJ_2^*(\hat W_1-\hat W_2)J_1\notin S_1\). Both ranks are infinite. ∎

With (4′) Theorem 1 becomes an exact statement about the question of the source, where "almost" means "up to a compact operator": *\(Z\) almost intertwines two singular unitary operators iff \(Z\) is a multiple of the overlap of reducing subspaces of two singular unitary operators with compact difference.*

### 4.2 Measure theory for matrix measures

The proofs use only: uniqueness of the measure in a Poisson representation; weak* convergence of \(P_\varrho[M]\,dm\); density of trigonometric polynomials in \(L^2(\Sigma)\) (true for every finite matrix measure, with vectors of norm zero factored out); the relative Fatou theorem for scalar entries. No boundary values of \(F\) are used, except in the remark on inner functions, where they exist a.e. No gap.

### 4.3 Converse of the criterion, degenerate \(F\), counterexamples

See §1 and §2. No gap. For the counterexamples only "the averages do not tend weakly to 0" is claimed for \(X=I\). The finer statement of the sheet (one averaged wave operator exists, the other does not) does **not** follow for \(W_1,W_2\), because only the compressions \(J_2^*(\cdot)J_1\) are controlled. The sheet text must not suggest it; the present text does not.

### 4.4 What did the source ask, and is the answer complete?

The source asks "what can be said about \(Z\) if it almost intertwines two singular unitary operators?", with "almost" meaning "up to a compact operator". It adds that already the case "up to rank-one operator" is interesting, and that the question "leads again to two-weight Hilbert transform and to the [criteria] of its boundedness". It fixes no target.
- *Structure:* answered. Theorem 1 is an if-and-only-if description for all compact commutators, and Theorem 3 (b) parametrizes the case of finite rank by \((F,T_1,T_2,Y)\).
- *Boundedness:* for \(r=1\) testing conditions are known. For \(r\ge2\) Theorem 2 gives an exact criterion, but it asks for the existence of an analytic function, so it is not a condition that can be read off from the measures. For matrix measures I know testing theorems only for dyadic (well localized) operators: Bickel–Culiuc–Treil–Wick, Trans. AMS 371 (2019), arXiv:1611.06667.
- *Substitute for the wave operators:* not affected; items (a) and (b) of the sheet remain open.

Theorem 1 replaces the triple \((U_1,U_2,Z)\) by a pair \((W_1,W_2)\) and two reducing subspaces. It is a reduction and not a classification up to unitary equivalence. So "described", not "classified" or "solved".

## 5. Literature

### 5.1 Pairs of unitary operators and Clark theory

Operator-valued Clark measures and unitary perturbations: V. Kapustin, A. Poltoratski, J. Funct. Anal. 238 (2006), 313–326; R. T. W. Martin, Complex Anal. Oper. Theory 7 (2013), 765–799, arXiv:1107.3439 (all \(U(n)\) perturbations for a matrix-valued contractive \(\Theta\)); R. G. Douglas, C. Liaw, Indiana Univ. Math. J. 62 (2013), 333–354, arXiv:1110.4938; C. Liaw, S. Treil, Anal. PDE 12 (2019), arXiv:1706.01993; C. Liaw, R. T. W. Martin, S. Treil, J. Funct. Anal. 280 (2021), 108830, arXiv:2005.02897. Matrix Herglotz functions: F. Gesztesy, E. Tsekanovskii, Math. Nachr. 218 (2000), 61–138. So Lemma 1 and Theorem 3 (a) are known.

Vector mutual singularity and the matrix \(A_2\) condition: Liaw–Treil, J. Spectr. Theory 10 (2020), arXiv:1806.08856, Theorems 6.2 and 6.7 (self-adjoint case; the constructor's citation is right), and Liaw–Martin–Treil, Corollary 4.6 (unitary case).

Rank one: Kapustin 2005 (structure of \(X\), mutual singularity); Liaw–Treil, J. Funct. Anal. 257 (2009), arXiv:0810.2750, and arXiv:1506.00072, Theorem 2.2 ("rigidity": a bounded injective Cauchy-type operator \(L^2(\mu)\to L^2(\nu)\) is, up to a multiplier \(h\) with \(1/h\in L^\infty(\nu)\), the unitary operator of a rank one perturbation); Belov–Mengestie–Seip, J. Anal. Math. 112 (2010), arXiv:0911.0318 (unitary discrete case). None of them contains Theorem 1 or 3 (b).

### 5.2 Theorem 2 for \(r=1\) is close to known results on model spaces

This connection is not mentioned by the constructor, and a referee would raise it at once, because the source (Nazarov–Volberg) is about embeddings of model spaces.

Let \(\mu\perp m\), \(\nu\) be finite measures on \(\mathbb T\), \(A=1\in L^2(\mu)\), \(B=1\in L^2(\nu)\), and let \(\theta\) be the inner function with \(\frac{1+\theta(z)}{1-\theta(z)}=\int\frac{\zeta+z}{\zeta-z}d\mu(\zeta)\).
For singular \(\mu\) the existence of \(X\) forces \(\nu\perp\mu\) (Corollary 4 (b)), so \(X\) is unique; it is the Cauchy transform with angular boundary values [Ka05].
1. By Clark's theorem \(f\mapsto(1-\theta)\int\frac{f\,d\mu}{1-\bar\zeta z}\) maps \(L^2(\mu)\) unitarily onto \(K_\theta\). Therefore the Cauchy transform \(L^2(\mu)\to L^2(\nu)\) has the same norm as the embedding \(K_\theta\to L^2(\nu')\), \(\nu'=|1-\theta|^{-2}\nu\). This is in Lacey–Sawyer–Shen–Uriarte-Tuero, arXiv:1310.4820, Theorem 1.15 and the lines before it.
2. Aleksandrov (J. Math. Sci. 92 (1998), 3543–3549; I used the statement as quoted in arXiv:1205.3260, Theorem 1.1, and in arXiv:1607.03716; for meromorphic inner functions it is due to de Branges, *Hilbert spaces of entire functions*, pp. 90–92, as quoted by A. Baranov, J. Math. Sci. 105 (2001), 2319–2329): \(K_\theta\subset L^2(\sigma)\) isometrically iff \(P[\sigma]=\operatorname{Re}\frac{1+\theta\varphi}{1-\theta\varphi}\) for some \(\varphi\) in the unit ball of \(H^\infty\). Write \(\sigma=\sigma_{\theta\varphi}\).
3. Baranov–Bessonov–Kapustin (J. Funct. Anal. 261 (2011), 3437–3456, arXiv:1009.5123), Theorem 2.1 1): every nonnegative bounded truncated Toeplitz operator on \(K_\theta\) is given by a nonnegative measure. Apply this to \(I-A_{\nu'}\ge0\): the embedding \(K_\theta\subset L^2(\nu')\) is a contraction iff \(\nu'\le\sigma_{\theta\varphi}\) for some \(\varphi\).
4. *Dictionary.* \(\operatorname{Re}F\ge P[\mu]\) means \(F=\frac{1+\theta}{1-\theta}+\frac{1+\varphi}{1-\varphi}\) with \(\varphi\) in the unit ball of \(H^\infty\), \(\varphi\not\equiv1\). Then \(\frac1F=\frac{(1-\theta)(1-\varphi)}{2(1-\theta\varphi)}\) and \(4\operatorname{Re}\frac1F=P\bigl[|1-\theta|^2\sigma_{\theta\varphi}\bigr]\) (use \(|\theta|=1\) \(\sigma_{\theta\varphi}\)-a.e.). So \(4\operatorname{Re}F^{-1}\ge P[\nu]\) is the inequality \(\nu'\le\sigma_{\theta\varphi}\).

Hence for \(r=1\) and singular \(U_1\) Theorem 2 follows from 1–3. For matrices the same dictionary holds, with \(\Theta\) and \(\varphi\) matrix-valued and \(\sigma_{\Theta\varphi}=(I-\Theta)^{-*}\Sigma_2(I-\Theta)^{-1}\) (checked numerically in T7, T8). So for singular \(U_1\) Theorem 2 is the contractive, matrix-valued form of Aleksandrov's theorem. A matrix theory of isometric inclusions of de Branges spaces exists (Arov–Dym, *J-contractive matrix valued functions and related topics*, 2008, Chapters 5 and 7); I did not find the contractive statement or the application to commutators there, but I had no access to the full book.
What remains new in Theorem 2: the symmetric form that treats \(U_1\) and \(U_2\) equally and uses no boundary values, arbitrary unitary operators, and the application to almost intertwiners of rank \(r\).

The implication (i)⟹(ii) is an instance of the abstract interpolation problem of Katsnelson, Kheifets and Yuditskii (arXiv:0706.1896: a form \(D\) with \(D(x,y)-D(Tx,Ty)=(Ex,Ey)-(Mx,My)\); here \(D\) is the Gram form, \(T=V\), \(E=w\), \(M=u\)). The constructor credits this method correctly.

### 5.3 Theorem 1, Theorem 3 (b), Corollary 5

Searches on 22 December 2026. arXiv: "almost intertwin*" (2, unrelated); "wave operators" + "singular spectrum" (2); "finite rank" + unitary + commutator (6); "two weight" + "Clark" (1); "Clark measure" + matrix (3); "Aleksandrov-Clark" + matrix (2); "finite rank perturbation" + unitary (6); "unitary coupling" (unrelated); "two weight" + "model spaces" (1); "truncated Toeplitz" + "matrix valued" (13); "two weight" + matrix + "Hilbert transform" (1, unrelated). Web: almost intertwining operators and unitary couplings; Herglotz-type domination criteria for the two-weight Cauchy transform; Kapustin 2010; the equation \(BX-XA=Q\); isometric and contractive embeddings of model spaces. The regularization criterion [Ka15] has a precursor: M. Rosenblum, Proc. AMS 20 (1969), 115–120: for self-adjoint \(A,B\) and *every* bounded \(Q\), \(BX-XA=Q\) has a bounded solution iff explicit regularized solutions \(T_y\) are bounded uniformly in \(y>0\) (Theorem 1), and iff \(\bigl(\begin{smallmatrix}B&Q\\0&A\end{smallmatrix}\bigr)\) is similar to \(B\oplus A\) (Theorem 3). Nothing states Theorem 1, Theorem 3 (b) or Corollary 5.
Verdict: **new as far as I can tell**.

## 6. Required fixes

- **F1 (novelty and credit).** State that for \(r=1\) and singular \(U_1\) Theorem 2 is equivalent, by Clark's theorem, to the description of the contractive embeddings of \(K_\theta\) that follows from Aleksandrov 1998 and Baranov–Bessonov–Kapustin 2011. Replace "Theorem 2: new" by "new in this form and for \(r\ge2\), as far as we can tell".
- **F2 (credits).** Add for the matrix Clark theory Kapustin–Poltoratski 2006, Martin 2013 and Liaw–Martin–Treil 2021; the last one also for Corollary 4 (b) in the unitary case.
- **F3 (overclaim).** "For \(r=1\) this is a complex-analytic criterion for the two-weight Hilbert transform between arbitrary measures" (§9 and §12) must be changed. The measures are finite, on the circle. For a common atom neither \(X\) nor \(F\) exists, while Hytönen's theorem admits common atoms, because the diagonal is excluded in the integral. Accepted: "for finite measures on \(\mathbb T\) without common atoms".
- **F4.** Theorem 3 (b): \(1\le r<\infty\). The words "with invertible values" may be dropped.
- **F5.** Soften "the theory of almost intertwiners is the theory of pairs \((W_1,W_2)\) with \(Z=I\)": it is so up to compression to reducing subspaces, and \(W_1,W_2\) are not unique (they depend on \(c\) and \(\omega\)).
- **F6.** Say that singularity of \(W_1,W_2\) is proved for \(K\in S_1\). After a second check of (4′): "can be chosen singular".
- **F7.** Say that the criterion of Theorem 2 is not a testing condition, and that for \(r=1\) testing conditions are known.
- **F8.** Corollary 5: a text search in the folder `targets/singular-almost-intertwiners/` returned one line of its blind reconstruction (line 184, "The case X = Id also fails for finite-rank perturbations"). I did not open that file. The recorder should compare the ranks and mention the remark.
- **F9.** On the sheet replace the two sentences "They do not describe the operators \(Z\) for which … has rank two or more. For these operators we know only the criterion of [Ka15] …, and in this sense the question of the source remains open", and change open item (c).
- **F10 (recommended).** Add Rosenblum 1969 to the item "Any finite rank: a criterion for existence" in the section on previous results of the sheet.

No fix changes a statement of a theorem or a proof, except that F4 adds \(1\le r<\infty\).

## 7. Wording that I accept for the sheet

```latex
\medskip\noindent\textbf{A description for commutators of every rank.} Let $U_1,U_2$ be unitary operators on $\mathcal H_1,\mathcal H_2$, let
$X:\mathcal H_1\to\mathcal H_2$ be bounded, and let $K=XU_1-U_2X$. We write $S_p$ for the Schatten classes and $P[M]$ for the Poisson integral of a
matrix measure $M\ge0$ on $\mathbb T$.
\begin{quote}
\textbf{(i) Structure.} Let $K$ be compact and $c>\|X\|$. There are unitary operators $W_1,W_2$ on a Hilbert space $\mathcal G$ and isometries
$J_i:\mathcal H_i\to\mathcal G$ with
\[
J_1U_1=W_1J_1,\qquad J_2U_2=W_2J_2,\qquad X=c\,J_2^*J_1,
\]
such that $W_1-W_2$ is compact, $\operatorname{rank}(W_1-W_2)=\operatorname{rank}K$, and $W_1-W_2\in S_p$ if and only if $K\in S_p$, for all
$0<p<\infty$. If $U_1,U_2$ are singular and $K\in S_1$, then $W_1,W_2$ are singular. Conversely, these relations imply $K=c\,J_2^*(W_1-W_2)J_1$.

\smallskip
\textbf{(ii) Existence for finite rank.} Let $A:\C^r\to\mathcal H_1$ and $B:\C^r\to\mathcal H_2$ be injective, with the matrix spectral measures
$M_A(E)=A^*\mathbf 1_E(U_1)A$ and $M_B(E)=B^*\mathbf 1_E(U_2)B$. There is an $X$ with $\|X\|\le1$ and $XU_1-U_2X=BA^*$ if and only if there is an
analytic $r\times r$ matrix function $F$ in the unit disc $\mathbb D$ with
\[
\operatorname{Re}F\ge P[M_A]\quad\text{and}\quad4\operatorname{Re}(F^{-1})\ge P[M_B]\qquad\text{in }\mathbb D.
\]

\smallskip
\textbf{(iii) Canonical form.} Let $U_1,U_2$ be singular and $1\le r=\operatorname{rank}K<\infty$. Then $X=Y+c\,T_2^*T_1$, where $YU_1=U_2Y$, and
$T_1,T_2$ are contractions into the model space of an $r\times r$ matrix inner function $\Phi$ that intertwine $U_1,U_2$ exactly with two Clark unitary
operators of $\Phi$.
\end{quote}
So the almost intertwiners are, up to a factor, the overlaps of reducing subspaces of two unitary operators that are close in the same sense. The
criterion (ii) is not a testing condition. For $r=1$ and singular $U_1$ it is, by Clark's theorem, equivalent to the description of the measures $\nu$ for
which a model space $K_\theta$ is contained contractively in $L^2(\nu)$, which follows from theorems of Aleksandrov \cite{Al98} and of Baranov, Bessonov
and Kapustin \cite[Theorem~2.1]{BBK11}. From (ii) one gets the necessary condition $\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\|\le2\|X\|$, and on the singular part of
the spectrum the multiplicities of the parts of $U_1$ and $U_2$ generated by $\operatorname{ran}K^*$ and $\operatorname{ran}K$ satisfy $m_1+m_2\le r$. For
$r=1$ this is Kapustin's theorem on mutual singularity \cite{Ka05}; for $X=I$ such conditions are due to Liaw and Treil \cite{LT20} and to Liaw, Martin and
Treil \cite{LMT21}.

By (i), the counterexamples to Kapustin's conjecture can be taken with $X=I$: for every $r\ge3$ there are singular unitary operators $W_1,W_2$ with
$\operatorname{rank}(W_1-W_2)=r$ for which the averages of $W_2^nW_1^{-n}-W_2^{-n}W_1^n$ do not tend weakly to $0$.

\emph{Idea of the proof.} Let $\|X\|<1$, $K=BA^*$. Take on $\mathcal H_1\oplus\mathcal H_2$ the inner product with the Gram matrix
$\bigl(\begin{smallmatrix}I&X^*\\X&I\end{smallmatrix}\bigr)$ (the coupling space of Adamyan and Arov \cite{AA70}); then $X=J_2^*J_1$ for the natural
embeddings. The operator $V=U_1\oplus U_2$ satisfies $\|Vh\|^2-\|h\|^2=2\operatorname{Re}(A^*h_1,B^*U_2h_2)=\|u(h)\|^2-\|w(h)\|^2$ with
$\sqrt2\,u,\sqrt2\,w=A^*h_1\pm B^*U_2h_2$. So $(h,u(h))\mapsto(Vh,w(h))$ is isometric. Extend it to a unitary operator and close the loop by output $=$ input
and by output $=-$input, as in the abstract interpolation problem of Katsnelson, Kheifets and Yuditskii \cite{KKY}. This gives $W_1$ and $W_2$, because $w=u$ on
$\mathcal H_1$ and $w=-u$ on $\mathcal H_2$. Then $W_1-W_2=\mathfrak b\mathfrak a^*$ with $J_1^*\mathfrak a=A$, $J_2^*\mathfrak b=B$, and
$F(z)=iN_0+\mathfrak a^*(W_1+z)(W_1-z)^{-1}\mathfrak a$ with a suitable self-adjoint matrix $N_0$. A complete proof is in
\texttt{targets/almost-intertwiners-rank-r/constructor\_A.md}.
```

If (4′) passes a second check, the sentence on singularity in (i) becomes: "If $U_1,U_2$ are singular, then $W_1,W_2$ can be chosen singular."

*In "What this says about the question"*, instead of the sentences named in F9:
"These are negative results: they say which statements about $Z$ fail. A positive description is given below: for compact commutators the operators $Z$ are, up to a factor, the overlaps of reducing subspaces of two unitary operators with a compact difference of the same rank. What is missing for rank two or more is a criterion for the boundedness in terms of the measures, such as the testing conditions that are known for rank one."

*Open item (c)*: "Testing conditions for the existence of a bounded $X$ with $XU_1-U_2X=\sum_{j\le r}(\cdot,a_j)b_j$, for singular $U_1,U_2$ and $r\ge2$."

*Novelty sentence*: "As far as we can tell, (i), (iii), the case $r\ge2$ of (ii) and the consequence for $X=I$ are new."

*Status:* PARTIALLY SOLVED in the literature; our progress partial.

*New references* (Crossref data checked): A. B. Aleksandrov, *Isometric embeddings of coinvariant subspaces of the shift operator*, J. Math. Sci. (New York) 92 (1998), no. 1, 3543–3549, DOI 10.1007/BF02440138; A. Baranov, R. Bessonov, V. Kapustin, *Symbols of truncated Toeplitz operators*, J. Funct. Anal. 261 (2011), no. 12, 3437–3456, DOI 10.1016/j.jfa.2011.08.005, arXiv:1009.5123; V. Katsnelson, A. Kheifets, P. Yuditskii, *An abstract interpolation problem and the extension theory of isometric operators*, in: Topics in Interpolation Theory, Birkhäuser, 1997, 283–298, DOI 10.1007/978-3-0348-8944-5_13, arXiv:0706.1896; C. Liaw, R. T. W. Martin, S. Treil, *Matrix-valued Aleksandrov–Clark measures and Carathéodory angular derivatives*, J. Funct. Anal. 280 (2021), no. 3, 108830, DOI 10.1016/j.jfa.2020.108830, arXiv:2005.02897; V. Kapustin, A. Poltoratski, *Boundary convergence of vector-valued pseudocontinuable functions*, J. Funct. Anal. 238 (2006), no. 1, 313–326, DOI 10.1016/j.jfa.2006.04.006; R. T. W. Martin, *Unitary perturbations of compressed n-dimensional shifts*, Complex Anal. Oper. Theory 7 (2013), no. 4, 765–799, DOI 10.1007/s11785-012-0236-8, arXiv:1107.3439; S. T. Kuroda, *On a theorem of Weyl–von Neumann*, Proc. Japan Acad. 34 (1958), no. 1, 11–15, DOI 10.3792/pja/1195524841 (only for (4′)). The entries of the constructor's list (Adamyan–Arov, Liaw–Treil, Pearson, Doob) are right.

## 8. Files

`targets/almost-intertwiners-rank-r/audit_hostile_A.md` (this report), `targets/almost-intertwiners-rank-r/code_audit_A/independent_checks.py`.
