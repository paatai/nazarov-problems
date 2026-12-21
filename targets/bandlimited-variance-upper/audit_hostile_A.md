Curated by Paata Ivanisvili

# Hostile audit A — target `bandlimited-variance-upper` (N094, Theorem V)

**Audited file:** `targets/bandlimited-variance-upper/constructor_A.md`, md5 at start `86deabbe5dde72f9070e59c89287465e` (801 lines);
md5 at end `86deabbe5dde72f9070e59c89287465e` (801 lines): unchanged during the audit. Code `code_A/sphere_checks.py`
(md5 `92532e2b5fa9f851024e985906af1e78`), output `code_A/sphere_checks_output.txt` (md5 `fa9a6cdde9cd1b00b336e77ea1aecb75`).
Sheet: `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`, 491 lines, md5 `df9570619e75c01bb7a8a92e5bcb224c`
(it gained item (8) at 11:10 PT, after the constructor's final version of 10:58 PT; see F1, F2).
Read: `targets/ROLES.md`, this target's `AUDIT.md`, the constructor file in full, the N094 sheet, the VERIFIED targets
[BV] = `bandlimited-variance`, [TV] = `trig-variance`, [KV] = `kostlan-variance`, [NV] = `nodal-variance` (constructor files and
audit records, the parts cited). Not opened: `blind_statements_A.md`, any `blind_reconstruction_*` or `code_blind_*` of this target,
`*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, the folders `spike-lower-tail` and `algebraic-variance-limit`.
Third-party sources were downloaded to `/tmp/audbvu/` only.

**VERDICT: VALID WITH FIXES.** Every mathematical claim of Theorem V (C1–C8) checks out line by line; I found no gap. The required
fixes F1–F4 concern the proposed sheet text only:
- F1, F2: placement and the header sentence no longer match the sheet, which gained item (8) after the constructor finished.
- F3: the credit bullet lists the spherical Lebesgue-constant bound as new. It is classical: Gronwall 1914 for \(\mathbb S^2\), and
  Colzani–Travaglini 1991 for eigenfunction expansions on every compact manifold.
- F4: the "What remains" bullet presents the Lebesgue-constant bound on a general closed manifold as the missing step for
  \(T^{(3m-1)/2}\). Colzani–Travaglini 1991 states such bounds (per its zbMATH review and a 2008 survey; the primary source was not
  read).

If that reference is confirmed, the exponent \((3m-1)/2\) holds on every closed manifold (R3).

---

## 1. Per-claim table

| # | Claim (constructor's numbering) | Verdict | What I checked |
|---|---|---|---|
| C1 | Discriminant structure, area formula (★) with Jacobian \(|\det\operatorname{Hess}f(p)|(K(p,p)/\det A(p))^{1/2}\) (Lemmas 3.1–3.2, Cor. 3.3) | holds | \(\Delta\) is the image of a rank-\((D-m-1)\) bundle over \(M\), closed, Lebesgue-null, conic. The normal \(Y(p)/|Y(p)|\) and the identity \(P^\perp\mathsf B=-\mathcal M^TA^{-1}\binom0H\). Jacobi's complementary minor \(\det(A^{-1})_{\nabla\nabla}=A_{00}/\det A\). The connection term multiplies \(df(p)=0\). Reference measure \(dV_T\otimes dz\). On \(\mathbb T^m\) it reduces to TV Lemma 6.2. No flat structure is used. |
| C2 | \(|J|\le1\) across \(\Delta_{reg}\) on a general closed manifold (Lemma 3.5) | holds | This is TV Lemma 6.5 (one Morse ball) and KV Lemma 3.5′ (Morse chart, Ehresmann with boundary on \(M\setminus\operatorname{int}E\), gluing lemma). Each step is local or topological. Transversality at \(\partial E\) holds, and \(k_0=K(\cdot,p_0)/K(p_0,p_0)^{1/2}>0\) near \(p_0\) by (H1). Any Morse index works. No flat structure, no a.s. bound on \(N\), and \(V\) plays no role. |
| C3 | (FR) full two-point rank of \((f,\nabla f)(p),(f,\nabla f)(q)\), \(p\ne q\), \(T\ge T_0\) (Prop. 4.6, 4.7) | holds | **Near the diagonal:** third-order divided differences, with Taylor remainders of order \(\le4\) controlled by (H2) on \(\bar B(0,1)\). They converge uniformly in \(p\), frame and \(\hat w\) to a jet of the limit field. That jet's covariance is positive definite because a polynomial vanishing on the open annulus is zero. **Far range (\(d_T\ge r\)):** [BV] Prop. 4.5 (H4), which holds for every pair with \(d_T\ge r\) once \(T\ge L(r)\) (read in [BV] §4; VERIFIED). The quantifiers are in the right order. |
| C4 | \(\operatorname{Var}N\le\iint|\tilde K_T|\int_0^1p_t\,dt\) via \(N_K=\min(N,K)\) (Thm 3.7, (3.1)) | holds | \(N_K\) is bounded and locally constant off \(\Delta\), with jumps \(J_K\in\{-1,0,1\}\). The finite-dimensional heat identity (N096 §4) applies, and Mehler gives \(\Phi_K'\ge0\). Only \(|J_K|\le1\) is used. Then \(K\to\infty\). On the integrability needed, see §2 item 2 and R1. |
| C5 | \(\int_0^1p_t\,dt\le C\max(1,d_T^{1-m})\) (Lemma 4.1–Cor. 4.8, (3.2)) | holds | The time-integral lemma uses only \(\tilde\sigma_2=1-\rho_2^2\ge c\min(d_T,1)^2\), from Courant–Fischer and Taylor expansion near the diagonal and (H4) far away. Canonical correlations are invariant under invertible linear maps of either vector (frame-free). At \(q\) the chart is \(E_q\). Tonelli applies since all integrands in (3.2) are \(\ge0\). |
| C6 | (V1) \(\operatorname{Var}N\le CT^m(1+T^m\iint|\tilde K_T|)\) (Thm 5.1) | holds | Splitting at \(d_T=1\) gives \(\operatorname{vol}_T(M)\int_{B_T(1)}d_T^{1-m}\lesssim T^m\) plus \((\kappa T)^{2m}\iint|\tilde K_T|\,dV\,dV\). Uniform in \(T\ge T_0\) and in the base point. Both \(\alpha=0\) conventions are covered by [BV] Remark 7.4(a); the sheet's convention excludes negative eigenvalues. |
| C7 | (V2) \(\iint|\tilde K_T|\le CT^{-m/2}\); \(\operatorname{Var}N,\operatorname{Var}\Omega\le CT^{3m/2}\) (Thm 5.2, Cor. 5.3) | holds | Cauchy–Schwarz with \(\iint K_T^2=\int K_T(x,x)=D_T\) and \(K_T(x,x)\ge\frac12k_WT^m\) uniformly ([BV] Lemma 2.4(d)) give \(\iint|\tilde K_T|\le\operatorname{vol}^{3/2}(2/(k_WT^m))^{1/2}\). For \(\Omega\): \(|N-\Omega+1|\le b_1(M;\mathbb Q)\) a.s. Numerically the ratio sits far below the explicit constant (§6). |
| C8 | (V3) \(\iint|\tilde K_T|\le CT^{-(m+1)/2}\) on round \(S^m\) and flat \(\mathbb T^m\), constant \(V\), every \(\alpha<1\) (Lemmas 6.2, 6.4, Props. 6.3, 6.5) | holds | **Sphere:** \(K_T=\Pi_{l_1}-\Pi_{l_0-1}\) at both band ends, for every \(\alpha<1\) and constant \(V\); negative eigenvalues only remove low \(l\). Lemma 6.4 is checked term by term, including the reflection \(\phi=\pi-\theta\) with \((b,a)\), \(b=m/2-1\ge0\), and the four terms \(O(n^{-m/2}),O(n^{-1/2}),O(n^{-1/2}),O(n^{-m/2-1})\) times \(c_{m,n}\lesssim n^{m/2}\). **Torus:** annuli of real radii reduce to two lattice balls of real radius. TV Lemma 9.2 (Yudin) never uses integrality of \(L\), and radii \(<\sqrt m\) are harmless. The bound itself is classical (F3); the general-manifold case is R3. |
| C9 | Literature statements | holds, with the corrections in F3, F4 | BMM25 v2 source: Corollary 1 = `c:vf`, Theorem 4 = `t:vub`, the remark after it (\(\iint_{\Lambda_R\times\Lambda_R}|K(x-y)|\) with boundary faces), Corollary 2 = `c:vf2`. NS16 arXiv source: §1.5.2 = "decent estimate … remains an open problem", and §1.6 (third subsubsection) = "unable to prove the exponential concentration for other ensembles". GS v2 source: `thm4` is Theorem 1.6 (counter shared in §1), the manifold statement for \(\E\#Z(\nabla f,K)^p\). McA26 v2: "Further extensions" is in §2.5. Szegő: book not opened (see §2 item 3). |
| C10 | Numerics | reproduced | `code_A/sphere_checks.py`, rerun from a copy in `/tmp`, gives output identical to `code_A/sphere_checks_output.txt` (diff empty). |

---

## 2. Checks requested by the task

1. **Imported statements.** I checked each against the VERIFIED source files and their audit records.
   - [BV]: Props 4.1, 4.5 (H1)–(H4); Lemma 2.4 (local limit, uniform Weyl law); Remark 7.4(a) (\(\alpha=0\), negative eigenvalues);
     Prop. 4.2 (\(\E N^2<\infty\) via GS Thm 1.6 with \(p=2\)).
   - [TV]: Lemmas 6.2, 6.5, 7.1, 9.2.
   - [KV]: Lemmas 3.5′, 3.5′.E, 3.5′.G, 3.6.
   - [NV]: Lemma 3.6.

   Flat or round structure is used only in Lemmas 6.2 and 6.4, i.e. only in (V3), where it is part of the hypothesis. No a.s. bound on
   \(N\) is used anywhere, only \(|N_K|\le K\). \(V=0\) is never used: \(V\) enters only through [BV]'s inputs, which allow smooth \(V\).
   The literature statements are as in C9.
2. **(V1), (V2): integrability and uniformity.**
   - The truncation limit needs only \(N<\infty\) a.s., which holds off the null set \(\Delta\), together with the \(K\)-uniform bound
     \(\operatorname{Var}N_K\le B\). \(\E N^2<\infty\) then follows (R1), and the constructor's appeal to [BV] Prop. 4.2 / GS Thm 1.6
     is also valid.
   - Uniformity in \(T\) and in the base point holds: every constant in (3.2) comes from (H1)–(H4), which are uniform over \(M\) for
     \(T\ge T_0\).
   - Both \(\alpha=0\) conventions are fine.
   - The sheet clause "\(\iint|\tilde K_T|\ge cT^{-m}\)" is true but weak. In fact \(T^m\iint|\tilde K_T|\to\infty\) for every
     \((M,g,V,\alpha)\) (R2), so (V1) never gives \(T^m\).
3. **(V3).**
   - **Sphere:** checked at both band ends, every \(\alpha<1\), constant \(V\). The formulas [Sze (4.1.3), (4.5.3), (4.7.1), Thm
     7.32.2] are the standard ones: reflection \(P^{(a,b)}_n(-t)=(-1)^nP^{(b,a)}_n(t)\); the summation formula; the Gegenbauer–Jacobi
     relation; and \(P^{(a,b)}_n(\cos\theta)=O(n^{-1/2}\theta^{-a-1/2})\) on \([c/n,\pi/2]\), \(O(n^a)\) on \([0,c/n]\).
   - I did not open the book. The numbering agrees with the constructor and with common usage.
   - The identity for \(\Pi_n\) holds to \(10^{-14}\) (code_A (A)), and the two ranges of Thm 7.32.2 are bounded numerically for
     \((a,b)=(m/2,m/2-1)\) and the reflected pair, \(m=2..5\), \(n\le2560\) (`code_audit_A/jacobi_bounds.py`).
   - **Torus:** annular cutoffs with real radii are fine (C8).
4. **Literature and credit:** §5.
5. **Numerics:** §6.
6. **LaTeX:** §7.

---

## 3. Required fixes

**F1 (placement and numbering; the sheet changed at 11:10 PT).** Item (8) and its setting paragraph now follow the paragraph after
item (7). Adding (N) "after item (7) inside the same quote environment" would put the items out of order. Use §7(a) instead:
- Put the new item after the `\end{itemize}` that closes item (8), with its own lead-in sentence.
- Delete the last sentence of the paragraph after item (7) ("No upper bound of order \(T^m\) is known for these ensembles; the
  normalized kernel decays only like \((1+T\,d(x,y))^{-(m+1)/2}\) near the diagonal."). Its content moves to the paragraph after (N)
  in §7(a); the deletion itself is §7(b).
- Put the proof-in-brief and credit bullets after the bullets for item (8), and the audit-record line after the item-(8) line.

**F2 (header).** The constructor's instruction §10(e) ("add 'and a power-saving upper bound' after 'a volume-order lower bound for
band-limited ensembles on every closed manifold'") refers to a phrase that is not in the current header. The exact replacement is in
§7(e).

**F3 (credit: the Lebesgue-constant inputs are classical).** Delete the clause "and, on spheres, the Lebesgue-constant bound via
Szeg\H{o}'s formulas" from the list of new ingredients, and credit the inputs (text in §7(d)). The spherical Lebesgue constants are
of exact order \(n^{(m-1)/2}\), a classical fact:
- Gronwall 1914 for \(\mathbb S^2\), with asymptotics \(2^{3/2}\pi^{-1/2}n^{1/2}\approx1.596\,n^{1/2}\). The constructor's own
  numerics (B) approach this: \(L_n/(n+1)^{1/2}=1.578\) at \(n=512\).
- Sharp asymptotics on all compact rank-one symmetric spaces: Kushpel, arXiv:1505.00190.
- Two-sided bounds for Lebesgue constants of eigenfunction expansions of any positive second-order elliptic operator on a compact
  manifold: [CT91], per its zbMATH review and [AT08, Theorem 4.2], which quotes it.

Lemma 6.4 is a correct self-contained proof of a known bound.

**F4 ("What remains": do not present a known bound as the missing step).** The proposed sentence "An \(L^1\) bound
\(\iint|\tilde K_T|\lesssim T^{-(m+1)/2}\) (a Lebesgue-constant bound for the band projector) on a general manifold would give
\(T^{(3m-1)/2}\) there" suggests the bound is open.

According to the zbMATH review of [CT91], Theorems 1–2 there give sharp estimates for the \(L^1\) and \(L^\infty\) operator norms of
the Riesz means of every order \(\delta\ge0\). The setting is a positive elliptic second-order operator with smooth coefficients on a
compact manifold without boundary, self-adjoint for a smooth density. [AT08, Theorem 4.2] quotes the two-sided order
\(\Lambda^{(d-1)/2-\delta}\) for \(0\le\delta<(d-1)/2\).

At \(\delta=0\) and for \(P+c\) this gives \(\sup_x\int|K_T(x,y)|dV(y)\lesssim T^{(m-1)/2}\). With \(K_T(x,x)\ge cT^m\) this means
\(\iint|\tilde K_T|\lesssim T^{-(m+1)/2}\), hence \(\operatorname{Var}N,\operatorname{Var}\Omega\lesssim T^{(3m-1)/2}\) on every closed
manifold, for every smooth \(V\) and \(\alpha<1\).

I did not read [CT91] itself (paywalled), so F4 asks only for the neutral wording in §7(f). The upgrade is R3.

---

## 4. Optional remarks

**R1 (integrability).** Suppose \(\operatorname{Var}N_K\le B\) for all \(K\) and \(N<\infty\) a.s. Then \(\E N<\infty\): otherwise
\(\E N_K\to\infty\), and Chebyshev gives \(P(N\le x)\le P(N_K\le\E N_K/2)\le4B/(\E N_K)^2\to0\) for every \(x\), contradicting
\(N<\infty\) a.s. Hence \(\E N^2\le B+(\E N)^2\) by monotone convergence. So Theorem 3.7 needs no moment input at all. The appeal to
GS is harmless and can stay.

**R2 (why (V1) never gives \(T^m\)).** By the uniform local limit (2.2), for fixed \(R\),
\(\liminf_T T^m\iint|\tilde K_T|\ge\operatorname{vol}(M)\kappa^{-m}\int_{|u|\le R}|k(u)|\,du/k(0)\).

Here \(k\) is the Fourier transform of the uniform measure on the annulus \(\mathcal A\). It is not in \(L^1(\R^m)\), because the
Fourier transform of an integrable function is continuous and \(\mathbf 1_{\mathcal A}\) is not a.e. equal to a continuous function.
Hence \(T^m\iint|\tilde K_T|\to\infty\) for every \((M,g,V,\alpha)\). Numerically \(T^m\iint|\tilde K_T|\) grows like \(T^{1/2}\) on
\(S^2,S^3\) (§6). I propose this in place of "its \(L^1\) norm on \(M\times M\) is at least of order \(T^{-m}\)" (§7(a)).

**R3 (follow-up: (V3) on every closed manifold).** Once a reader confirms in the primary source that [CT91, Theorem 1] covers
\(\delta=0\) with the bound \(O(\Lambda^{(m-1)/2})\) for \(\sup_x\int|E_\Lambda(x,y)|\,dy\), item (N) can state \(T^{(3m-1)/2}\) on every
closed manifold, with one line of proof (F4). The hypotheses hold for \(P+c\) with \(c>-\min\operatorname{spec}P\), and the band
projector is a difference of two partial-sum projectors at frequencies \(\sqrt{T^2+c}\) and \(\sqrt{\alpha^2T^2+c}\).

A self-contained alternative is the standard argument:
1. Smooth \(\mathbf 1_{[0,\Lambda]}\) by a Schwartz function whose Fourier transform is supported in \(|t|<\varepsilon\).
2. The smoothed kernel is supported in \(d\le\varepsilon\) and is \(O(\Lambda^{(m-1)/2}d^{-(m+1)/2})\) for \(d\ge1/\Lambda\) (Hadamard
   parametrix), so its \(L^1\) norm is \(O(\Lambda^{(m-1)/2})\).
3. The remainder is a rapidly decreasing sum over unit spectral windows. It is bounded by Cauchy–Schwarz and the sharp local Weyl
   bound \(\sum_{\mu_j^{1/2}\in[\mu,\mu+1)}\varphi_j(x)^2\lesssim\mu^{m-1}\) [Hö68].

This would supersede Remark 6.5(c) and the torus and sphere restrictions. I recommend it as a short follow-up target rather than an
edit made now.

**R4 (numerics line, optional).** The sheet could add: "On \(\mathbb S^2\) (\(\alpha=0\), \(V=0\)), Monte Carlo gives
\(\operatorname{Var}N(f_T)/T^2\approx0.029\)–\(0.032\) for \(8\le T\le96\)" (§6(d)). It is evidence only.

**R5 (presentation).** The (V2) constant is explicit, \(\operatorname{vol}^{3/2}(8/k_W)^{1/2}\) (Thm 5.2), and numerically it is far
from sharp. No need to chase it.

---

## 5. Literature and credit

**Version numbering read.**
- BMM25: arXiv:2303.07823v2, the latest; v3 does not exist.
- NS16: arXiv:1507.02017 source.
- GS: arXiv:2305.17586v2.
- McA26: arXiv:2601.04002v2.
- BMR20: arXiv:1811.08169 source (file `updated.tex`), the post-publication corrected version; the journal version is Ann. Probab.
  48(6).

**Searches (Dec. 21, 2026).**
- **arXiv API:** 40 queries, 558 unique results, screened by title for variance, fluctuation, concentration, CLT and moments together
  with nodal, components, Betti or excursion. The queries combined phrases ("nodal components"/"nodal domains" + variance; "band-limited"
  + nodal; "number of nodal domains" + "upper bound"; "Riemannian random waves"; "covariance formula" + components; "Lebesgue constants"
  + manifold; ti:nodal AND ti:variance; and others) with authors (Muirhead, Priya, Stecconi, Wigman, Beliaev, Rivera, Nazarov, Canzani,
  Gayet, Letendre, Lerario).
- **Citation index (OpenAlex):** all citing works, screened by the same keywords.

  | Cited work | Citing works retrieved |
  |---|---|
  | BMM25 | 5 of 5 |
  | NS16 | 164 of 167 |
  | SW | 98 of 100 |
  | BMR20 | 23 of 23 |
  | NS20 | 14 of 15 |
  | BMM24 | 18 of 18 |

- **Web searches:** 4, on Lebesgue constants of eigenfunction expansions on manifolds.

**Abstracts or sources read.**

| Work | Content | Bounds Var N on a manifold? |
|---|---|---|
| Priya, arXiv:2012.10302 (AIHP 2026) | Exponential concentration for monochromatic ensembles on balls slightly larger than the wavelength | No |
| NS20, arXiv:2006.07730 | Variance lower bound \(n^\sigma\) on \(\mathbb S^2\) | No (lower bound) |
| BMR20 | Covariance formula and strong mixing for topological events on manifolds (Theorem `t:mix_gen`). Decorrelation of counts (needs a \(2+\delta\) moment) is Euclidean only; lower concentration is Euclidean or Kostlan | No |
| BMM22 (PMP), BMM24 | Euclidean | No |
| ST26, arXiv:2607.09946v3 | Nodal volume variance, of exact order \(1/N\) for non-monochromatic windows on every compact manifold | No (different functional) |
| arXiv:2511.02784 | Random matrices | No |
| arXiv:2501.10226 | Zeros and critical points, Euclidean or local limits | No |
| arXiv:2610.37240 | Unbounded component, Euclidean | No |
| Wig24 survey (arXiv:2206.10020) | Not re-read by me; the constructor reports no such bound there | Not checked here |

**Conclusion.**
- *Euclidean counterpart of (V1):* KNOWN, [BMM25, Theorem 4 and the remark after it] (arXiv v2 numbering). The annulus field satisfies
  [BMM25, Assumption 1] (\(C^3\); \(\partial^\alpha K\to0\) for \(|\alpha|\le2\); spectral support contains an open set). So Theorem 4
  gives \(R^{(3m-1)/2}\) for the local limit; [BMM25, Corollary 2] states only the regularly varying and monochromatic cases.
- *(V1) on a closed manifold, the power saving \(T^{3m/2}\) (V2), and \(T^{(3m-1)/2}\) on \(\mathbb S^m\):* NEW AS FAR AS WE CAN TELL.
  No upper bound \(o(T^{2m})\) with a rate for \(\operatorname{Var}N(f_T)\) on a closed manifold is in print or announced.
- *Without a rate*, \(o(T^{2m})\) on \(\mathbb S^m,\mathbb T^m\) with \(V=0\) follows from [NS16, Theorem 3] and an a.s. bound
  \(N\le C_mT^m\). The constructor says so; this is correct, and it is not stated in those papers.
- *Classical inputs:* the Lebesgue constants (Gronwall 1914; CT91; Liflyand and Yudin for lattice balls).

**How much is transplant.** (V1) is the closed-manifold analogue of BMM25 Theorem 4 in its remark form, proved along BMM's route.
The differences are:
- the finite-dimensional N096 identity with truncation, instead of the covariance formula of BMR20/BMM25;
- the manifold-specific parts: jump \(\le1\) for every Morse index, full rank near the diagonal, and two-point bounds uniform in \(T\)
  and the base point, from [BV].

(V2) is a two-line consequence of (V1) and the local Weyl law. (V3) is (V1) plus classical Lebesgue constants.

**Credit:** as the constructor proposes, except that the Lebesgue-constant inputs must be credited as classical (F3), and "What
remains" must not present the general-manifold bound as open (F4).

---

## 6. Numerics (evidence only; `code_audit_A/`, `nice -n 10`, 2 threads)

(a) **Rerun of `code_A/sphere_checks.py`** (copied to `/tmp`, 24 s): output identical to `code_A/sphere_checks_output.txt`.

(b) **`l1_band_kernels.py`** → `l1_band_kernels_output.txt` (1 s). This is an independent computation: direct addition-theorem sums
(Legendre recurrence on \(S^2\), \(\sin((l+1)\theta)/\sin\theta\) on \(S^3\)), not the Jacobi closed form of code_A. The band is
eigenvalue-based: \(l(l+m-1)+v_0\in[\alpha^2T^2,T^2]\), negative eigenvalues excluded. Here \(T=16,\dots,512\) and
\(I=\iint|\tilde K_T|\,dV\,dV\).

| Case | \(T^{(m+1)/2}I\) from \(T=16\) to \(T=512\) | Other columns |
|---|---|---|
| \(S^2\), \(\alpha=0\) | 228.9 → 247.9 | \(T^{m/2}I\) falls from 57.2 to 11.0, against the (V2) constant 446.6; \(T^mI\) grows from 916 to 5610, like \(T^{1/2}\) |
| \(S^2\), \(\alpha=0.5\) | 333 → 371 | |
| \(S^2\), \(\alpha=0.9\) | 1041 → 1576, bounded with fluctuations | |
| \(S^2\), \(v_0=-5\), \(\alpha=0\) | 238 → 248 | |
| \(S^3\), \(\alpha=0,0.5,0.9\) | → 945, 1150, 4185 | \(T^mI\) grows like \(T^{1/2}\) |
| \(S^3\), \(v_0=+7\), \(\alpha=0.5\) | → 1153 | |

The limits agree with code_A's (247.2, 369.9, 941.7, 1144.4), which use a slightly different band (\(l\le T\)).

**Negative control (monochromatic band \(\{l=l_1\}\)):** \(T^{(m-1)/2}I\to96.15\) (\(S^2\)) and \(315.83\) (\(S^3\)), so
\(T^{(m+1)/2}I\) grows linearly (1562 → 49230 on \(S^2\)). The hypothesis of (V3) fails there, and the test detects it.

(c) **`jacobi_bounds.py`** → `jacobi_bounds_output.txt`: the two ranges of Szegő Thm 7.32.2, as used in Lemma 6.4, stay bounded in
\(n\le2560\) for \((a,b)=(m/2,m/2-1)\) and the reflected pair, \(m=2..5\). For example, at \(m=3\) the far-range sup rises 3.08 → 3.93
and levels off, and the near-range sup falls 0.90 → 0.75.

(d) **`mc_var_s2.py`** → `mc_var_s2_output.txt` (about 1 min): Monte Carlo of \(\operatorname{Var}N\) on \(S^2\), \(\alpha=0\),
\(V=0\), with \((\theta,\phi)\) grid \(8T\times16T\).

| \(T\) | samples | \(\operatorname{Var}N/T^2\) | \(\operatorname{Var}N/T^{5/2}\) | \(\operatorname{Var}N/T^3\) |
|---|---|---|---|---|
| 8 | 4000 | 0.0315 ± 0.0007 | 0.0111 | 0.0039 |
| 16 | 4000 | 0.0308 ± 0.0007 | 0.0077 | 0.0019 |
| 32 | 3000 | 0.0319 ± 0.0009 | 0.0056 | 0.0010 |
| 64 | 1500 | 0.0287 ± 0.0010 | 0.0036 | 0.00045 |
| 96 | 800 | 0.0290 ± 0.0015 | 0.0030 | 0.00030 |

This is consistent with volume order and with both proved bounds (\(T^3\) from (V2), \(T^{5/2}\) from (V3)).

Controls for the counter:
- **Known harmonics:** exact counts for \(Y_{10}^0,Y_{11}^0,Y_{25}^0\) (11, 12, 26) and the sectoral \(Y_9^9,Y_{20}^{20}\) (18, 40).
  Tesseral harmonics were excluded: their crossing nodal lines are non-generic, and a first run miscounted them (25 instead of 48), as
  any grid count would.
- **Resolution doubling on the same samples:** the mean absolute difference in the count is 0.19, 0.50 and 1.3 at \(T=16,32,64\)
  (means 12, 41, 156), under 1%.

---

## 7. Sheet text I would accept (LaTeX, N094 style; item number left as (N))

**(a) New item. Insert after the `\end{itemize}` that closes item (8) (F1):**

```latex
\smallskip
\noindent In the setting of (7), let $K_T$ be the covariance kernel of $f_T$ and
$\tilde K_T(x,y)=K_T(x,y)/(K_T(x,x)K_T(y,y))^{1/2}$.
\begin{itemize}
\item[(N)] \emph{Band-limited ensembles: upper bounds.} For every $T\ge T_0$,
$\operatorname{Var}N(f_T)\le C\,T^m\big(1+T^m\iint_{M\times M}|\tilde K_T(x,y)|\,dV(x)\,dV(y)\big)$ and
$\iint_{M\times M}|\tilde K_T|\,dV\,dV\le C\,T^{-m/2}$; hence $\operatorname{Var}N(f_T)\le C\,T^{3m/2}$. On the round $\mathbb S^m$ and on
the flat $\mathbb T^m=\R^m/2\pi\Z^m$, with $V$ constant, $\iint|\tilde K_T|\le C\,T^{-(m+1)/2}$, hence
$\operatorname{Var}N(f_T)\le C\,T^{(3m-1)/2}$. The same bounds hold for $\operatorname{Var}\Omega(f_T)$. The constants $C$, $T_0$
depend on $(M,g,V,\alpha)$ and are not effective.
\end{itemize}
So $T^m\lesssim\operatorname{Var}N(f_T)\lesssim T^{3m/2}$ on every closed manifold, by (7) and (N), and
$\operatorname{Var}N(f_T)\lesssim T^{(3m-1)/2}$ on round spheres and flat tori. No upper bound of order $T^m$ is known for these
ensembles: the normalized kernel decays only like $(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal, and $T^m\iint|\tilde K_T|\to\infty$,
because the covariance of the local limit of (7) (spectral measure uniform on an annulus) is not integrable; so the first bound of (N)
never gives the order $T^m$.
```

**(b) In the paragraph after item (7)**, delete the final sentence "No upper bound of order $T^m$ is known for these ensembles; the
normalized kernel decays only like $(1+T\,d(x,y))^{-(m+1)/2}$ near the diagonal." The paragraph then ends with "... so (7) contains
the ball case of (4)."

**(c) Proof in brief. New bullet after the bullet for item (8):**

```latex
\item \emph{Upper bounds for band-limited ensembles} (item (N)). The variance identity of (3) is transplanted to a closed manifold.
On the regular part of the discriminant there is one singular zero and the jump is at most $1$ (one Morse ball). The singular part is
null because the two-point covariance of $(f_T,\nabla f_T)$ has full rank at every pair of distinct points, for $T\ge T_0$. The area
formula on the discriminant has Jacobian $|\det\operatorname{Hess}f(p)|\,(K(p,p)/\det A(p))^{1/2}$, where
$A(p)=\operatorname{Cov}(f,\nabla f)(p)$. For general $(g,V)$ there is no almost-sure bound on $N$, so the finite-dimensional identity
is applied to $\min(N,k)$, which is bounded with jumps at most $1$, and $k\to\infty$ by monotone convergence, since $\E N^2<\infty$
(as in (7)). The weight at a pair of singular points is $\tilde K_T(p,q)$, the cosine of the angle between the normals of the
discriminant. Two-point bounds, uniform in $T$ and in the base point, are proved in the metric $(4T)^2g$. The time integral of the
two-point critical-point density is at most $C\max(1,d_T^{1-m})$, by a time-integral lemma that uses only the second-smallest
gap $1-\rho_2^2$ in the canonical correlations of $(f,\nabla f)(p)$ and $(f,\nabla f)(q)$; these are frame-free. This gap is at least
$c\min(d_T,1)^2$: near the diagonal by Taylor's formula and the conditional non-degeneracy of the Hessian, at larger distances by the
two-point non-degeneracy of (7). For full rank near the diagonal, third-order divided differences converge, uniformly on $M$, to a jet
of the limit field (spectral measure uniform on an annulus). That jet has positive definite covariance, because a polynomial that
vanishes on an open set is zero. Splitting at $d_T=1$ gives the first bound. The second follows by Cauchy--Schwarz and
$\iint K_T^2=\int K_T(x,x)\,dV(x)$, with $K_T(x,x)\asymp T^m$ uniformly (the local limit used for (7)). On $\mathbb S^m$, Szeg\H{o}'s
summation formula \cite[(4.5.3)]{Sze} gives $\sum_{l\le n}Z_l(x,y)=c_{m,n}P_n^{(m/2,m/2-1)}(\cos d(x,y))$ with $c_{m,n}\lesssim n^{m/2}$,
where $Z_l$ is the reproducing kernel of the harmonics of degree $l$, and \cite[Theorem~7.32.2]{Sze} gives
$\int|\sum_{l\le n}Z_l(x,y)|\,dV(y)\lesssim n^{(m-1)/2}$ (for $m=2$ this is Gronwall's classical bound \cite{Gro14}). On
$\mathbb T^m$, the Lebesgue constants of lattice balls of real radius $R$ are $\lesssim R^{(m-1)/2}$, by Yudin's argument as in (3).
Nodal domains: as in (7).
```

**(d) Credit. New bullet after the bullet for item (8) (F3):**

```latex
\item Item (N): we found no upper bound $o(T^{2m})$ with a rate for $\operatorname{Var}N(f_T)$ of band-limited ensembles on a closed
manifold in the literature (searches of Dec.~21, 2026). \cite[\S1.5.2]{NS16} (arXiv numbering) calls a ``decent estimate'' for this
variance an open problem, and \cite[\S2.5]{McA26} lists manifold ensembles as a future direction. On $\mathbb S^m$ and $\mathbb T^m$ with
$V=0$, the bound $o(T^{2m})$ without rate follows from \cite[Theorem~3]{NS16} (see \cite[(1.4) and Remark~1.3]{SW}) and an almost-sure
bound $N(f_T)\le C_mT^m$ (refined B\'ezout \cite[Example~8.4.6]{Ful}, after stereographic projection on $\mathbb S^m$); this consequence is
not stated there. The first bound of (N) is the compact-manifold counterpart of \cite[Theorem~4]{BMM25} and of the remark after it, where
$R^d\int\widetilde K$ is replaced by $\iint|K(x-y)|$; it is proved along their route, with the pivotal intensity bounded by the
two-point critical-point intensity and near-diagonal integrability. \cite{BMM25} concerns one fixed stationary field on $\R^d$. Applied to
the local limit field (annulus spectral measure), \cite[Theorem~4]{BMM25} gives $R^{(3m-1)/2}$, the exponent of (N) on spheres; that case
is not stated there. The covariance formula of \cite{BMR20} is proved on manifolds, but the consequences drawn there on manifolds are
mixing bounds for topological events and, for Kostlan's ensemble, lower concentration; none bounds $\operatorname{Var}N$. New are the
identity on a general closed manifold with a potential (truncation in place of an almost-sure bound), the frame-free two-point bounds
uniform in $T$ and in the base point, full two-point rank near the diagonal, and the bound $T^{-m/2}$ for the $L^1$ norm of the
normalized kernel from the local Weyl law. The Lebesgue-constant bounds behind the last bound of (N) are classical (\cite{Gro14} on
$\mathbb S^2$, \cite[Theorem~1.1]{Lif} for lattice balls, and \cite{CT91} for eigenfunction expansions on compact manifolds); on
$\mathbb S^m$ we derive them from Szeg\H{o}'s formulas \cite{Sze}. For $\alpha=0$, $V=0$ on $\mathbb T^m$, (N) is the ball case of (3).
```

**(e) Header (F2).** In the "Our progress" paragraph of the header, replace

```latex
$\operatorname{Var}N(f_T)\ge c\,T^m$, also for nodal domains --- see the
```

by

```latex
$c\,T^m\le\operatorname{Var}N(f_T)\le C\,T^{3m/2}$, with $C\,T^{(3m-1)/2}$ on round spheres and flat tori, also for nodal
domains --- see the
```

**(f) "What remains" (F4).** Replace the bullet "For band-limited ensembles on compact manifolds: an upper bound of order $T^m$ for
$\operatorname{Var}N(f_T)$; monochromatic windows ... effective constants in (7)." by

```latex
\item For band-limited ensembles on compact manifolds: the order of $\operatorname{Var}N(f_T)$, which lies between $T^m$ (7) and
$T^{3m/2}$ (N), with $T^{(3m-1)/2}$ on round spheres and flat tori. On a general closed manifold the first bound of (N) gives
$T^{(3m-1)/2}$ as soon as $\sup_x\int_M|K_T(x,y)|\,dV(y)\lesssim T^{(m-1)/2}$; bounds of this order for the Lebesgue constants of
eigenfunction expansions on compact manifolds are in \cite{CT91}, and this step has not been checked. Reaching $T^m$ requires the
signs of $\tilde K_T$ and of the jumps, which the proof of (N) discards. Monochromatic windows ($\alpha=1$), where the proofs of (7)
and (N) fail (no smooth multiplier fits in the band, and antipodal-type correlations need not decay). Effective constants in (7)
and (N).
```

**(g) Audit records.** Change the final "." of the item-(8) line to ";" and add after it:

```latex
\item item (N): \texttt{targets/bandlimited-variance-upper/AUDIT.md}.
```

**(h) New bibitems** ([NS16], [BMM25], [BMR20], [McA26], [Ful], [SW], [Lif], [GS], [BGV] are already on the sheet):

```latex
\bibitem{Sze} G.~Szeg\H{o}, \emph{Orthogonal Polynomials}, 4th ed., Amer.\ Math.\ Soc.\ Colloq.\ Publ.\ \textbf{23},
Amer.\ Math.\ Soc., Providence, RI, 1975.
\bibitem{Gro14} T.~H.~Gronwall, \emph{On the degree of convergence of Laplace's series}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{15}
(1914), no.~1, 1--30, DOI 10.1090/S0002-9947-1914-1500962-6.
\bibitem{CT91} L.~Colzani, G.~Travaglini, \emph{Estimates for Riesz kernels of eigenfunction expansions of elliptic differential
operators on compact manifolds}, J.\ Funct.\ Anal.\ \textbf{96} (1991), no.~1, 1--30, DOI 10.1016/0022-1236(91)90070-L.
```

**Provenance of the bibliographic data.**
- Gronwall: from Crossref.
- CT91: from OpenAlex and the Milano-Bicocca repository record (volume 96, issue 1, pages 1–30); zbMATH 0726.58048.
- Szegő: standard data for the 4th edition; the book itself was not opened.
- [AT08], cited only in this audit (not for the sheet): L. Aizenberg, N. Tarkhanov, *Stable expansions in homogeneous polynomials*,
  Contemp. Math. 455, AMS, 2008, DOI 10.1090/conm/455/08843, §4, Theorem 4.2.
- Kushpel, arXiv:1505.00190, cited only here.

**Unchecked items:**
- the Szegő equation numbers in the book itself (formulas verified numerically);
- the statement of [CT91, Theorem 1] in the primary source (paywalled; known through its review and [AT08]).

---

## 8. Progress log (PT)

- 11:01 start; md5 of `constructor_A.md` recorded (86deabbe5dde72f9070e59c89287465e, 801 lines). Read ROLES.md, AUDIT.md, the
  constructor file and the N094 sheet.
- 11:03–11:09 line-by-line check of C1–C7 against [BV], [TV], [KV], [NV] (VERIFIED files). BMM25 v2 source: numbering and the remark
  after Theorem 4; versions v1, v2 only.
- 11:10 NS16 §1.5.2/§1.6 quotes and GS Theorem 1.6 (counter shared in §1) checked in the sources; McA26 §2.5 checked; arXiv API sweep
  launched.
- 11:12 numerics: code_A rerun (identical output); `l1_band_kernels.py` run (independent L¹ norms, negative control). 11:13 Monte Carlo
  launched.
- 11:15 arXiv sweep (40 queries, 558 results) screened; BMR20 source read (manifold statements are mixing and concentration, not
  variance).
- 11:17 first searches on Lebesgue constants of eigenfunction expansions on compact manifolds ([CT91] found).
- 11:18 re-read the sheet: item (8) was added at 11:10 PT, after the constructor's text. This leads to F1, F2. [BMM25, Assumption 1]
  checked for the annulus field.
- 11:20 OpenAlex citing-work sweeps (BMM25, NS16, SW, BMR20, NS20, BMM24) done; Monte Carlo finished (Var N/T² ≈ 0.029–0.032,
  T = 8..96).
- 11:21 remaining abstracts read (no rate-bearing manifold variance bound). [CT91] review, [AT08] Thm 4.2, Gronwall 1914 (Crossref),
  Kushpel found. This leads to F3, F4 and R3.
- 11:22 `jacobi_bounds.py` (Szegő Thm 7.32.2 ranges) run; md5 of `constructor_A.md` rechecked (unchanged).
- 11:24 audit file written (verdict, table, fixes, remarks, literature, numerics, LaTeX); 11:26 cross-references corrected.
