# Paper audit 2 — `paper/boundary-doubling-cones`

- **Paper:** "The boundary doubling index at conical points of Lipschitz domains" (`main.tex`, `main.pdf`, 13 pp.),
  commit 29dad358; problem N099 (boundary doubling index in Lipschitz domains; [LMNN], GAFA 31 (2021); open for d ≥ 3).
- **md5 checked** (working copy byte-identical to commit 29dad358; the first two equal the values recorded in `STATUS.md`):
  `main.tex` 306c8c68d86b2753c0f0ac86295a2d9d, `main.pdf` 876896eea68214efafd912d762515f38,
  `STATUS.md` 66f44acc6d9420e86471e57aa0792a28, `code/constants_check.py` 35e6280ae780de647a356df71af5eafc,
  `code/constants_check_output.txt` 7f9aff7989f2554a7d965c3684b2569b.
- **Independent of paper audit 1 (not read).** No coordination with the first auditor.
- **Auditor:** paper auditor 2, 2026-12-08. Scratch files: `code_audit2/` (three small scripts and their `.txt` outputs).
  Builds and third-party sources in /tmp only; at most one core at `nice -n 10`; no git writes.
- **Status:** COMPLETE

## Verdict: PASS WITH FIXES (1 required fix, 7 optional suggestions)

Every main result is correct: Theorem A, Corollary B, Theorem C and Proposition D. I re-derived the whole paper
independently, including the two items that the earlier audits checked only once: Proposition D (with Lemma 8.1 and
Proposition 8.2) and Lemma 4.6. The one required fix is a gap in one sentence of the proof of Theorem C. The paper
claims absolute continuity of the reflected map on *every* vertical segment without an adequate reason. A standard
Fubini argument gives it on *almost every* vertical segment, which is all the ACL criterion needs (fix R1, §G). The
build, metadata, author line, acknowledgment, quotation, credits and bibliography are all in order, and `STATUS.md` is
accurate, with one cosmetic page-range slip.

---

## A. Build, metadata, author line, acknowledgment

- **Fresh build.** I built twice, each time in a new `mktemp -d` directory under /tmp; an older /tmp build directory
  holding unrelated files was not reused. The final build used four passes of
  `nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, each with exit status 0.
  - The final log has no warning: the only match for "warning" is the description line of the `infwarerr` package.
  - There are no undefined references or citations and no over- or underfull boxes, and `rerunfilecheck` reports
    `main.out` unchanged.
  - 13 pages.
- **Reproducibility of the PDF.** Both rebuilt PDFs have the same size as the committed `main.pdf` (442168 bytes) and
  are byte-identical to it after masking /CreationDate, /ModDate and /ID.
- **Metadata** (`pdfinfo`, committed PDF):
  - Title is the paper title and Author is "Curated by Paata Ivanisvili".
  - Subject, Keywords, Creator and Producer are empty, matching `\hypersetup` on l. 5.
  - The only custom key is the standard pdfTeX banner. The PDF is not encrypted and uses letter paper.
- **Author line** (l. 41): `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. It renders exactly as "Curated by
  Paata Ivanisvili", with no affiliation, address or e-mail.
- **Acknowledgment.** An unnumbered `\subsection*{Acknowledgments}` (l. 538) holds a single sentence (l. 539) in the
  required wording, directly before the bibliography (p. 13). By the scan in §E, it is the only mention of software
  agents in the source, the PDF text and the metadata.
- **`code/`.** I reran `constants_check.py` on a copy in /tmp (Python 3.12, one core, `nice -n 10`). The output has
  md5 7f9aff7989f2554a7d965c3684b2569b, byte-identical to `code/constants_check_output.txt`.

## B. Literature, quotation, credit

**Quotation (§1.1, l. 62–64).** `code_audit2/quote_check.py` compares the quotation programmatically with the LMNN
arXiv v1 TeX source (`data/src/P132/DnodalArxiv.tex`, l. 256–259). The two texts are identical after three
normalizations: deleting the footnote, printing `\eqref{eq:monLip}` as "(8)", and normalizing whitespace.

The source footnote reads "We refer the reader also to the preceding works [AEK] and [AE] for related results." The
sentence after the quotation describes it correctly. The citation [KN] is the same work as LMNN's [10] (Kukavica and
Nyström).

The paraphrase of [LMNN, Lemma 4] with (8) matches TeX l. 249–254. The passage is on p. 6 of arXiv:2104.09012v1, and
the arXiv source equals the v1 e-print.

**LMNN numbering.** I checked against the source order and the PDF text of v1:
- Definition 1 and Remarks 1–2 are on p. 3, (2) is on p. 4, and §3.1 with (3) and (4) is on p. 5.
- Lemma 1 is star-shapedness. Lemma 3 is Kukavica–Nyström with (7), on p. 5; its statement matches the paper's
  Lemma 4.2. (6) is the three-ball inequality. Lemma 4 with (8), the remark after it, and the auxiliary centre
  \(x_0+16\tau r e_d\) of its proof are on p. 6.
- §2.1 is the boundary-uniqueness discussion.

Every number the paper cites from [LMNN] is correct.

**Credits.** I checked each claim against the arXiv sources, kept in /tmp only.
- **[CZ]** arXiv:2403.00279v1, the latest version, with no journal reference. Lemma 2.3 is monotonicity of the
  doubling index in star-shaped Lipschitz domains. Lemma 4.1 is the uniform doubling bound for polytopes near points of
  local star-shapedness. The §1 remark on piecewise smooth/convex domains is there. The paper credits Theorem 6.3 to
  [CZ, Lemma 4.1] "in substance" and does not claim the polyhedral case.
- **[KL]** arXiv:2307.10517v1. Lemma 2.2 is vertex monotonicity for Lipschitz graph cones, called standard, with its
  proof in Appendix B. Theorem 1.3 is the existence of the limit, possibly infinite, of the spherical-average doubling
  index at a point whose tangent cone is a Lipschitz graph cone. §1 mentions [AEK]. The paper's statements agree.
- **[KZ]** arXiv:2402.08881v1. §3 conformally maps planar \(C^{1,\mathrm{Dini}}\) domains to the half-plane and
  reflects; Theorem 1.6 is as described.
- **[Vi]** arXiv:2405.04388v4 develops the conformal method for boundary unique continuation in planar domains. Its
  arXiv record carries the BLMS journal reference and DOI.
- **[ZZ]** arXiv:2303.02046v1. Quasiconvex Lipschitz domains are defined by
  \(\phi(x')\ge-|x'|\omega(|x'|)\) with \(\omega\to0\) after a rotation, equivalently
  \(\Omega\cap B_r(x_0)\subset\{(y-x_0)\cdot n\le r\omega(r)\}\). This class contains \(C^1\) and convex domains, as
  the paper says.
  - The complement \(\{y_d>a|y'|\}\), \(a<0\), of a closed convex circular cone is not quasiconvex at the vertex. For
    every unit vector \(n\), \(T\cap B_r\) contains points with \(y\cdot n\ge c\,r\), where
    \(c=\tfrac12\cos(\arctan(1/|a|))>0\) up to an arbitrarily small loss. So [ZZ] does not cover these cones.
- **[FF]** arXiv:1107.4518v1. Almgren-type monotonicity for asymptotics near a conical boundary point; the description
  is accurate.
- **[AE], [AEK], [KN].** The titles and records (\(C^{1,\alpha}\) domains; convex domains; Dini domains) agree with
  the attributions and with LMNN's own description in the quotation.
- **Book citations** (`STATUS.md` item 5). Each was confirmed through independent secondary sources.
  - [AIM, Theorem 3.5.3]: K-quasiconformal maps of ℂ are η-quasisymmetric with η depending only on K. Several
    independent papers cite this number for this statement.
  - [GT, Theorem 2.14 and (2.34)]: the classical Dirichlet problem in a bounded domain is solvable for continuous data
    iff all boundary points are regular, with the exterior-sphere barrier (2.34). Confirmed by a scanned page of the
    book's text.
  - [Po, Theorem 2.6]: Carathéodory's extension theorem, confirmed by several citing papers.
- **Bibliography.** `code_audit2/bib_check.py` queried Crossref for all 12 DOIs and the arXiv API for all 7 arXiv
  identifiers. Authors, titles, journals, volumes, issues, pages and article numbers agree with the 13 entries, and in
  every case the cited arXiv version is the latest one. [CZ] has no journal version. The [Vi] journal reference (BLMS
  58, no. 5, 2026, e70356) is confirmed by the arXiv record. The [AIM] imprint year 2009 against Crossref's 2008-12-31,
  and [KL]'s 2025 volume against its 2024 print date, are handled as `STATUS.md` says.
- **Own literature search** (web, arXiv and Crossref). I found no earlier result giving uniform boundary doubling
  bounds near the vertex of a nonconvex, non-polyhedral Lipschitz graph cone, or of the log-spiral cones of
  Proposition D.
  - The 2026 survey "Interior and Boundary Unique Continuation" by Kenig and Zhao (La Matematica,
    doi:10.1007/s44007-026-00218-9) does not contain such a result.
  - Z. Li, arXiv:2305.00612 ("Asymptotics of harmonic functions in the absence of monotonicity formulas"), concerns
    asymptotics at a single boundary point of rough domains. That is the same kind of statement as [KL, Theorem 1.3]
    and [FF], which the paper already says are single-point results.
  - The "new as far as we can tell" statements (Theorem A; Corollary B for nonconvex non-polyhedral cones;
    Proposition D) and "not found stated in this form" (Theorem C) are therefore appropriately hedged and, as far as I
    can tell, correct. The paper is honest that all of them are elementary combinations of known tools, and it
    discloses CZ's remark.

## C. Independent re-derivation

I re-derived every statement from the definitions, without using the target-folder proofs. Notes on the main
verification points follow.

**§2 (preliminaries).**
- **Lemma 2.1.** Positivity follows from unique continuation on the connected D, and continuity from
  \(|B(y,r)\triangle B(y',r')|\to0\).
- **Lemma 2.2.** A finite subcover of K, plus Lemma 2.1 on the remaining compact range of radii.
- **Lemma 2.3.** For \(s\le r/2\): \(H(y_1,2r)/H(y_1,r)\le H(y_2,4r)/H(y_2,r/2)\).
- **Lemma 2.4.** The extension by 0 is subharmonic; the sub-mean-value inequality on \(B(z,s)\subset B(y,2s)\).
- **Lemma 2.5(a)–(d).**
  - The cap \(\{\omega_d<-L|\omega'|\}\) misses \(\overline{\Sigma_T}\).
  - \(T+v=T\) for \(v\in V_T\), and \(V_T\subset\partial T\) is a linear subspace.
  - \(q-v\in\partial T\cap V_T^\perp\) for the projection v.
  - \(|p'|\ge\mu|p|\) on \(\partial T\).
- **Lemma 2.6.**
  - Normalize \(H_g(0,1)=1\); then \(H_g(0,32)\le e^{5A}\).
  - \(|g|\le c_A\) on \(T\cap B(0,24)\) follows from the sub-mean-value inequality on \(B(z,8)\subset B(0,32)\). This is
    the first part of Lemma 2.4, not its "Consequently" clause (O4).
  - Then Arzelà–Ascoli and dominated convergence. Positivity of \(H_{g_\infty}(z,r)\) comes from the connectedness of
    \(T\cap B(0,24)\). Only interior convergence is used, so the lemma holds for every open T as stated.

**§3.**
- **Proposition 3.1** works for every \(d\ge2\).
  - \(\lambda_1>0\) because \(S^{d-1}\setminus\overline\Sigma\) contains an open set.
  - The radial ODE gives \(a_k=A_kr^{\alpha_k}+B_kr^{-(d-2)-\alpha_k}\), and \(B_k=0\) by boundedness near 0.
  - Parseval gives \(H(0,\rho)=\sum A_k^2\rho^{2\alpha_k+d}/(2\alpha_k+d)\); Hölder gives convexity of
    \(\log H(0,e^t)\), hence monotonicity.
  - Step 1's wording (real analyticity on components) is correct.
- **Corollary 3.2** follows via Lemma 2.5(b).

**§4.**
- **Lemma 4.1.** The estimate
  \(|g(x_3')-(1-\theta)g(x_1')-\theta g(x_2')|\le2\tau\theta(1-\theta)|x_1'-x_2'|\) gives
  \(x_{3,d}-g(x_3')\ge(1-\theta)(x_{1,d}-g(x_1')-2\tau\sigma)>0\).
- **Proposition 4.3.** Every step checks:
  - \(a>a(\tau')\Leftrightarrow a>2\tau'(4-a)\), so the σ-window is nonempty.
  - \(a(1/64)=4/33<1/8\), and \(\overline{B(x_1,\sigma)}\subset B(0,5\rho)\).
  - \(f\le f_n\le f+2\tau'\varepsilon_n\).
  - \(U_n\subset B((0,8\rho),24\rho)\) and \(8\rho-f_n(0)>48\tau'\rho\), so \(U_n\) is star-shaped.
  - The exterior sphere condition gives Dirichlet solvability.
  - The approximation error is at most \(2M_0\delta_n|B|+M_0^2\,2\tau'\varepsilon_n|B^{d-1}(0,16\rho)|\).
  - \(x_{1,d}-f_n(0)>2\tau'\sigma\) for large n, and \(B(x_1,\sigma)\subset B(z_n,8\rho)\subset B(0,16\rho)\).
  - The three ball inclusions are exact: \(a\rho+(1-a)\rho=\rho\), \(a\rho+2\rho=r_2\), \(a\rho+r_3=4\rho\).
  - The constant chain (33/29, 33/128, 95/58, 97/128, 0.6012, 3.99, 31.92) checks in exact arithmetic.
  - κ is increasing on [0,1/8].
- **Remark 4.4.** \(\kappa'(0)=(9/4)/\log2\), so \((\kappa(a(\tau))-1)/\tau\to18/\log2\), and \(36/\log2\) for \(16\tau\).
- **Corollary 4.5.**
  - \(\tau_D(p,\cdot)\) is nondecreasing, since a Lip(τ) representation restricts to smaller concentric balls.
  - \(\prod(1+32\tau_j)\le\exp(32\sum\tau_j)\), and \(\tau_j\log2\le\int_{2^jr}^{2^{j+1}r}\tau_D\,dt/t\).
- **Lemma 4.6** (flagged item 2; hostile only before this audit). Re-proved line by line:
  - \(\partial_\zeta\tilde F=\nu\cdot\nabla F(y)\ge|\nabla F(x_0)|-\omega_1\ge3/4\).
  - The ξ-components are \((Qe_i)\cdot(\nabla F(y)-\nabla F(x_0))\), since \(Qe_i\perp\nu\parallel\nabla F(x_0)\); hence
    \(|\nabla_\xi\tilde F|\le\omega_1\).
  - \(Z\subset B(0,17\sqrt2\,t)\subset B(0,25t)\).
  - \(|\tilde F(\xi,0)|\le\omega_1|\xi|<\varrho/4\), so \(\tilde F(\xi,\cdot)\) changes sign on \((-\varrho,\varrho)\). The zero
    is unique, and the IFT gives \(|\nabla G|\le4\omega_1/3\) on the convex disc.
  - The graph representation holds in Z, hence in \(B(0,17t)\). \(4\omega_1/3\le1/3<1\), and \(\omega_1=0\) gives
    \(\tau=0\) through the infimum.
  - The "in particular" clause holds: \(B(x_0,25t)\subset B\) for \(|x_0|<R/4\), \(t\le3R/100\).
  - Correct. Numerical confirmation in §D.
- **Corollary 4.7** with the paragraph after it (\(\bar\tau=\frac43\omega(25t)\), \(47\cdot\frac43<63\)), and
  **Corollary 4.8**: correct, including measurability and the closed-form integrals.
- **Remark 4.9** (flagged item 3; a sketch). The steps are correct:
  - The tangent-plane step holds because every secant of a τ′-Lipschitz graph over \(e^\perp\) lies in the closed
    double cone, and at a differentiability point the tangent plane is a limit of secant directions (O3). No blow-up
    argument is needed.
  - \(|\nu-e|\le2\sin(\theta/2)\le\theta\le\arctan\tau'\le\tau'\).
  - \(\|D(\nu\mapsto-\nu'/\nu_d)\|\le1/\nu_d+|\nu'|/\nu_d^2\le2(1+L^2)\) on the convex set containing the chords.
  - With \(t=|y'-z'|/(16\mu)\), \(|x_0-x_1|\le16t<17t\).
  - Remark 4.9 is used only for credit statements.

**§5.**
- **Proposition 5.1.**
  - (5.2): Corollary 3.2 with ρ = 31, then Lemma 2.3 with s = 1, r = 4.
  - Case B: \(g\in\mathcal G_{3M}(T)\) since \(N_g(0,t)=N_h(v,st/4)\) with \(st/4\le4\).
  - (B1): Lemma 2.3 gives 9M.
  - (B2a): \(\mathcal K=4Z_T\times[c_1,8]\) is compact with \(B(z,2r')\subset B(0,20)\).
  - (B2b): \(B(q,17\rho_0)\subset B(0,2)\), \(\tau_D=\tau_T\le\bar\omega(t/s)\), the substitution \(u=t/s\), and
    \(2^kr\in(c_1s/4,c_1s/2]\) falls under (B2a).
- **Theorem A.**
  - Case (i): \(p+\lambda(\overline T\cap B(0,32))=\overline\Omega\cap B(p,R/2)\).
  - Case (ii): \(\operatorname{dist}(x_0,V_T)\ge s_p/2\), \(B(x_0,17\rho_0)\subset B\),
    \(\tau_T(x_0,t)\le\bar\omega(2t/s_p)\), and the integral is at most \(I_T\).
  - Then Lemma 2.2.
- **Remark 5.3.** Correct.
- **Corollary B.**
  - (a): \(\nabla g\) is 0-homogeneous, and the radial projection is \(4/\mu\)-Lipschitz on \(\{|y'|\ge\mu/2\}\) (2/μ
    would also do).
  - The argument \(100\rho/\mu\le2\) stays in the domain of \(\omega_0\), and
    \(\int_0^{c_1}\bar\omega\,du/u=\frac43\int_0^{100c_1/\mu}\omega_0\,dv/v\).
  - Lemma 4.6 applies since \(\omega_g(25\rho)<3/256\).
  - (b): the product cone, \(V_T=V_{T_0}\times\R^m\), and the reordered coordinates give
    \(\tau_T((p,z),\rho)\le\tau_{T_0}(p,\rho)\).
  - Circular cones: correct. For d = 2 the stated \(\omega_0\) is only specified on [0,2) (O1).

**§6.**
- **Lemma 6.1.** Chambers are connected convex cones, so \(\overline{\bigcup_JQ_j}\cap B=\overline E\cap B\), and the
  interior of the closed epigraph is the open epigraph. Then \(\partial C\subset\bigcup\mathcal A'\), and the
  homogeneity of \(\hat g\) follows from \(\lambda(C\cap B(0,\rho))=C\cap B(0,\lambda\rho)\).
- **Proposition 6.2** by strong induction.
  - Step 1: Corollary 3.2 with ρ = 31/32, then Lemma 2.3 with s = 1/32, r = 1/8.
  - (2a): 9M.
  - (2b): \(\tilde h\in\mathcal G_{3M}(T)\), and \(\hat z\in Z_{\mathcal A}\). With the cover by
    \(B(\zeta_l,\rho_l/128)\), \(\mathcal K\) is compact in B(0,9).
  - \(N_{h_l}(0,1/4)\le\Psi(3M)\), \(w\in\partial T_l\cap B(0,1/128)\), \(r/(\delta\rho_l)<1/128\), and
    \(|\mathcal A_{\zeta_l}|<|\mathcal A|\).
  - All doubling indices are computed in consistent domains.
- **Theorem 6.3.** Correct.

**§7 (Theorem C).**
- **The conformal map.** Carathéodory's theorem on the sphere and the normalization \(F(\infty)=\infty\) are fine.
- **Reflection R.** \(\mathcal R\) is a bi-Lipschitz involution fixing \(\partial G\), with \(|\det D\mathcal R|=1\) and
  \(\|D\mathcal R\|^2=(|f'|+\sqrt{1+f'^2})^2\).
- **The glued map.** \(\tilde F\) is an orientation-preserving homeomorphism. \(|D\tilde F|^2\le K_LJ_{\tilde F}\)
  holds a.e., and \(\int_{Q\setminus\R}J_{\tilde F}=|\tilde F(Q\setminus\R)|\) by the area formula for locally
  Lipschitz injective maps.
- **ACL step (gap).** The claim of absolute continuity on *every* vertical segment is not justified by "absolutely
  continuous on each side of ℝ and continuous across". That would need integrability of \(\partial_2\tilde F\) up to
  ℝ, which is not shown.
  - The claim is in fact true for every segment, for instance via the Gehring–Hayman inequality, which bounds the
    length of the image under F of a vertical segment ending on ℝ.
  - But the proof only needs almost every segment, which follows from the estimate in the next sentence and Fubini's
    theorem (R1).
- **Quasisymmetry.** \(\tilde F\) is \(K_L\)-quasiconformal and η-quasisymmetric [AIM, Theorem 3.5.3]. The inverse
  gauge \(\eta_1(t)=1/\eta^{-1}(1/t)\) is correct.
- **Reflection of u.** W is open: a disc \(D(t,\varepsilon)\subset g(B)\) around \(t\in E\) is symmetric. \(\tilde u\)
  is harmonic in W, and is not identically zero near E by unique continuation in the domain Ω.
- **(7.1).** True. The middle bound even carries a spare factor \(|B(0,\sigma)|/|B(0,2\sigma)|=1/4\); no change
  needed.
- **Transfer.**
  - \(D(t_0,a(\rho))\subset g(B(y,\rho))\subset D(t_0,b(\rho))\) and \(b(4\rho)\le\eta_1(4)a(\rho)\).
  - The comparison \(M_h(y,r/2)\ge M_{\tilde u}(t_0,a(r/2))\) uses oddness.
  - \(2^jb(2r)<S\) keeps all discs inside the S-neighbourhood of \(K_1\).
  - The final bound \(\log16+2jN_0\) is correct.

**§8 (Proposition D; flagged item 1, hostile only before this audit).**
- **Lemma 8.1(a).** \(\partial_rg=\psi-\beta\psi'\) and \(r^{-1}\partial_\theta g=\psi'\) are bounded. g is continuous
  at 0, hence Lipschitz. \(g(sR_{\beta\log s}y')=sg(y')\), so \(\Lambda_s(T)=T\).
- **Lemma 8.1(b).** \(s_0<1/(L+3)\) makes the c′-window nonempty. The spiral orbit stays in \(T\cap B(0,\rho)\). On the
  vertical segment \(|y_{1,3}|<s_0\rho<c'\) and \(c'>L|y_1'|\ge g(y_1')\). On the horizontal segment
  \(g(\lambda y_1')\le Ls_0\rho<c'\), and both stay in \(B(0,\rho)\) since \(s_0\rho+c'<\rho\).
- **Lemma 8.1(c).**
  - \(|p'|\ge\mu\) for \(|p|=1\), and \(B^2(p',25\rho)\) lies in \(\{\mu/2\le|y'|\le2\}\) for \(\rho\le c_1\).
  - \(\omega(25\rho)=25C_2\rho<75/6400\le1/4\), so Lemma 4.6 gives \(\tau_T(p,\rho)\le\frac{100}3C_2\rho\).
  - \(Cc_1<1/64\).
  - Scaling by \(\Lambda_{1/|p|}\) (a similarity preserving T) gives the general case.
- **Proposition 8.2.** The proof uses no dilation invariance, only \(\Lambda_s\).
  - \(2s\le r\): Lemma 2.3 at centre 0 gives 3M, using the hypothesis \(N_h(0,t)\le M\) for all \(t\le8\).
  - \(G=h\circ\Lambda_{s/4}\in\mathcal G_M(T)\), since \(N_G(0,t)=N_h(0,st/4)\) with \(st/4\le4\). Also
    \(\hat q\in\partial T\cap\partial B(0,4)\), and \(N_h(q,r)=N_G(\hat q,4r/s)\).
  - Lemma 2.6 applies to the non-conical T: T is open, \(0\in\overline T\), and \(T\cap B(0,24)\) is connected by (b).
    \(\mathcal K\) is compact with \(B(z,2r)\subset B(0,20)\).
  - \(r<c_1s/4\): \(B(q,17\rho_0)\subset B(0,31)\), \(\tau_D(q,t)\le Ct/s\), \(\int_r^{\rho_0}C\,dt/s\le Cc_1/2\le I\), and
    \(2^kr\in(c_1s/4,c_1s/2]\) is covered by the compact case. \(D=T\cap B(0,31)\) is a domain by (b).
- **Proof of Proposition D.**
  - Vertex step: \(M_0<\infty\) by Lemma 2.1 and the lim sup. \(\Lambda_\lambda\) with \(\lambda=R/64\) maps
    \(\overline T\cap B(0,32)\) onto \(\overline\Omega\cap B(0,R/2)\), and \(N_G(0,t)=N_h(0,\lambda t)\le M_0\) for
    \(t\le8\).
  - Points \(p\ne0\): for \(x_0\in B(p,s_p/2)\), \(\tau_\Omega(x_0,t)\le Ct/|x_0|\le2Ct/s_p\) for
    \(t\le\rho_0=c_1s_p/4\le c_1|x_0|\), and \(\int\le I/2\).
  - Then Lemma 2.2. Correct.

**§9.**
- Problems 1–4 are open questions and are labelled as such. The ML1 heuristic and the gyroscopic computation are
  labelled "heuristic" and "formal".
- The convex constraint holds. \(\Omega\cap B(x_0,3\rho/4)\) is convex, hence star-shaped about \(x_0\), and Lipschitz.
  [CZ, Lemma 2.3] applies with 2R = 3ρ/4, and the doubling indices agree with those in Ω for \(r<3\rho/8\).

## D. Own spot checks (`code_audit2/`)

All scripts are small, run on one core at `nice -n 10`, and nothing in the paper depends on them.

- `quote_check.py` → `quote_check_output.txt`: the quotation is verbatim (§B).
- `bib_check.py` → `bib_check_output.txt`: Crossref and arXiv API records for all DOIs and arXiv identifiers (§B).
- `spot_checks.py` → `spot_checks_output.txt` (numpy, mpmath; about 5 s). Results:
  1. **One-scale constant.** The analytic chain of Proposition 4.3 holds in exact rationals or interval arithmetic:
     \(\log2-\frac{97}{128}\cdot\frac4{33}\in[0.6012911,0.6012912]\), and \((95/58+97/128)/0.6012=3.98494<3.99\).
     - An independent monotone-bracketing proof covers \([10^{-7},1/64]\): \(\kappa(a(t_{i+1}))\le1+32t_i\) on all 5986
       geometric cells, with no violations. The analytic chain covers the rest.
     - The ratio \((\kappa(a(\tau))-1)/\tau\) increases from 25.9685 to 29.4441 at τ = 1/64.
     - The limits \(18/\log2=25.968511\) and \(36/\log2=51.937021\) check, and κ is increasing on [0,1/8].
  2. **Lemma 4.6 on circular cones** \(\{y_3>a|y'|\}\), \(a\in\{-4,-1,-0.25,0.5,3\}\), at \(x_0=(1,0,a)\) with
     \(\omega(25t)=0.2\). The modulus is \(\omega(s)=|a|\sqrt{2-2\sqrt{1-s^2}}\); its empirical sup over
     \(B(x_0,25t)\) is ≤ 0.1998.
     - The rotated implicit graph has Lipschitz constant 0.033–0.126, below \(\frac43\omega=0.2667\), by both the IFT
       formula and finite differences.
     - On \(10^5\) random points of \(B(0,17t)\), the sign of \(\tilde F\) matches the side of the graph G every time.
  3. **Spiral cone** with \(\psi=0.3+0.5\cos+0.2\sin2\cdot\), β = 1.5.
     - Invariance \(g(sR_{\beta\log s}y')=sg(y')\) holds to \(6\cdot10^{-14}\).
     - g is not 1-homogeneous: \(\max|g(2y')-2g(y')|=5.79\). It is invariant under dilation by \(e^{2\pi/\beta}\) (O2).
     - L = 1.963, μ = 0.454, \(C_2\) = 20.40 (1.1 × the maximal Frobenius norm of the Hessian on the annulus),
       \(c_1=2.3\cdot10^{-5}\), \(Cc_1=0.01547<1/64\).
     - At four boundary points with |p| = 1 and \(\rho\in\{c_1,c_1/8\}\), the Lipschitz constant of the implicit
       graph is at most \(1.5\cdot10^{-3}\), well below \(C\rho\) (Lemma 8.1(c)), with no sign mismatches.
  4. **Theorem C.** \(\|D\mathcal R\|^2=(|f'|+\sqrt{1+f'^2})^2\) and \(|\det D\mathcal R|=1\) to \(10^{-15}\).
     \(|D(\mathcal R\circ F\circ c)|^2\le K_LJ\) holds on 2000 random conformal Jacobians.
  5. **Corollary 4.8.** Quadrature reproduces the closed forms of the integrals in (i)–(iii) to 10 digits.
  6. **Ball inclusions and side conditions** for Lemma 4.6, Proposition 5.1, Theorem A, Proposition 4.3 and
     Lemma 8.1(c) all hold.

## E. Name scan

- **Files scanned:** `main.tex`, the text of the committed PDF and of my rebuild, the PDF metadata, `STATUS.md`,
  `code/`, `code_audit2/` and this report. `AUDIT_paper_1.md` was not opened.
- **Method:**
  - Regular expressions for e-mail addresses and URLs.
  - A list of about 95 technology-company, AI-lab and AI-product names, kept encoded inside a one-off shell command
    and never written to any file.
  - A dump of every distinct capitalized word.
  - A search for software-agent wording (agent, assistant, bot, AI, language model, automated, generated, software and
    similar).
- **Result:**
  - The only hits are the two names in the required acknowledgment sentence (`main.tex` l. 539; last text line of
    p. 13). It is also the only mention of software agents.
  - There is no e-mail address anywhere. The only URLs in `main.tex` are doi.org links.
  - All other capitalized words are mathematicians, journals, publishers and theorem labels.
  - `STATUS.md` refers to the acknowledgment only generically, and `code/` and `code_audit2/` are clean.
  - This report names no company, lab or product.

## F. `STATUS.md`, item by item

- **Source and quotation:** correct.
  - The LMNN passage is at TeX l. 256–259 with the footnote on l. 256, and starts at PDF-text l. 246.
  - The verbatim range, the [KN] label and the footnote description are as stated.
  - The paraphrase is at l. 249–254, p. 6.
  - The LMNN page and number list is correct (§B).
- **Answer and scope:** correct and consistent with the coordinator's verdict, **N099 PARTIAL (modest)**.
  - The "not answered" sentences are in the abstract (l. 46), §1.1 (l. 68), §1.5 (l. 144) and Problem 1 (l. 510–512).
  - The classification of results (new / folklore-level / known with credit) matches §§1.3–1.4, §3, §4 and §6 of the
    paper and my own literature search.
- **Paper facts:** all correct.
  - 13 pp., and both md5s.
  - The author line, pdfinfo (Creator and Producer empty), and the hyperref options `hidelinks` and
    `hypertexnames=false` (l. 4).
  - The four-pass clean build, and the second build identical after masking.
  - The acknowledgment, and third-party sources kept in /tmp only: the paper folder contains only `main.tex`,
    `main.pdf`, `STATUS.md`, `code/` and the audit files.
  - The numbering scheme.
- **Structure / page list:** correct, except that §6 ends two lines into p. 11. "§6 (pp. 9–10)" should read
  "pp. 9–11" (O7, cosmetic).
- **Target files:** all five md5s match (`AUDIT.md` 5618fb82…, `NOTE.md` 54fbb714…, `constructor_A.md` b2ed59bd…,
  `audit_hostile.md` 296fba6d…, `blind_reconstruction.md` bcd761cd…). Numbering map: spot-checked (item 6 below).
- **Hostile-audit fixes:** each is applied where `STATUS.md` says.
  - Proposition 3.1 Step 1 (l. 227).
  - Corollary 4.7 statement and proof (l. 326, l. 333); Corollary 4.8 (l. 338).
  - Lemma 4.6 (l. 317–323), used at l. 336, l. 404 and l. 493.
  - Theorem A δ_p, r_p (l. 390, l. 396).
  - Corollary B (l. 403–409).
  - The Proposition D vertex step (l. 505) and the hypothesis of Proposition 8.2 (l. 497).
  - Polyhedral non-novelty (l. 134, l. 139, l. 449), the CZ remark (l. 139) and the credits (l. 139–141).
  - Remark 4.9 as a sketch (l. 357–359).
  - The labels "heuristic" (l. 520) and "formal" (l. 526).
  - The items listed as not used (the Tao pointer, arXiv:2305.00612) do not appear.
- **Results table:** every status is consistent with my independent re-derivation, which also covers the "hostile only"
  rows.
- **Flagged items:**
  1. Proposition D, Lemma 8.1, Proposition 8.2: verified (§C, §D.3). Proposition 8.2 never uses dilation invariance,
     and the vertex step is correct.
  2. Lemma 4.6: verified (§C, §D.2).
  3. Remark 4.9: a correct sketch. The missing step is a one-line secant argument (O3), and nothing depends on it.
  4. Writer's additions: each one checked and correct.
     - Remark 5.3, the convex constraint (with log₂ in CZ irrelevant to monotonicity), Problem 4 and the Problem 2
       remark.
     - The numerics of Remark 4.4, the transfer details in Theorem C, and the 3M form of (5.2).
     - Lemma 2.6 for open T, the general Corollary B(a)/(b), and the hypothesis of Proposition 3.1.
     - Lemma 2.5.
  5. Citations checked only partly:
     - AIM 3.5.3, GT 2.14/(2.34) and Po 2.6 are now confirmed through independent secondary sources.
     - AEK, KN, CZ (no journal version), and KL/KZ (arXiv v1 numbering) are as stated.
     - The [Po] volume number (299) can be added (O5).
  6. LMNN numbering in the target files: confirmed. `constructor_A.md` l. 263 and `audit_hostile.md` l. 131 say
     "Lemma 2", `constructor_A.md` l. 170 says "(6)", and `NOTE.md` l. 91 and `blind_reconstruction.md` l. 277 say
     "Lemma 3". The paper uses the printed numbers.
  7. Constants 32, 47 and 63: verified (§C, §D.1). Neither 84 nor 122 appears.
  8. Literature statements: supported by my own search (§B).
- **References:** 13 items, all checked (§B).
- **Reproducibility:** confirmed (§A).
- **Status line** ("awaiting two independent paper audits"): consistent.

## G. Fixes

### Required

**R1 — Proof of Theorem C, paragraph "Quasiconformality" (`main.tex` l. 462, first sentence).**

The old text claims absolute continuity on every vertical segment with an insufficient reason; absolute continuity
on almost every vertical segment suffices for the ACL criterion. The rest of the sentence and paragraph stays as is.

Old:
```latex
and on every vertical segment (it is absolutely continuous on each side of $\R$ and continuous across).
```
New:
```latex
and on almost every vertical segment: $\tilde F$ is locally Lipschitz on $\C\setminus\R$ and continuous on $\C$, and by the next estimate and Fubini's theorem $\partial_2\tilde F$ is integrable on almost every vertical segment of a square $Q$; on such a segment $\tilde F$ is therefore absolutely continuous on the closed parts above and below $\R$, hence on the whole segment.
```
- "The next estimate" is the following sentence: \(\int_{Q\setminus\R}|D\tilde F|^2\le K_L|\tilde F(Q\setminus\R)|<\infty\).
  It uses only a.e. differentiability on \(Q\setminus\R\) and the area formula, not the ACL property, so the argument
  is not circular.
- After the change, "Hence \(\tilde F\in W^{1,2}_{\rm loc}(\C)\)" follows from the standard ACL characterization.

### Optional suggestions

- **O1.** Proof of Corollary B, last paragraph (l. 408). The d = 2 clause gives \(\omega_0\) only on [0,2), while (a)
  needs \(\omega_0(2)\ge2|a|\). The \(d\ge3\) formula already works for d = 2. Replace
  `For $g(y')=a|y'|$ and $d\ge3$, $\nabla g(\theta)=a\theta$ on $S^{d-2}$, so (a) applies with $\omega_0(u)=|a|u$; for $d=2$, (a) applies with $\omega_0=0$ on $[0,2)$.`
  by
  `For $g(y')=a|y'|$ and $d\ge2$, $\nabla g(\theta)=a\theta$ on $S^{d-2}$, so (a) applies with $\omega_0(u)=|a|u$.`
  Alternatively, keep the d = 2 clause and append "and $\omega_0(2)=2|a|$". `STATUS.md` (fix "Examples E-ex") could
  then be updated to match.
- **O2.** l. 132. Replace `it is not invariant under the dilations $y\mapsto sy$` by
  `it is not invariant under all dilations $y\mapsto sy$ (only under those with $\beta\log s\in2\pi\Z$)`.
  T is invariant under dilation by \(e^{2\pi/|\beta|}\), as §D.3 confirms numerically. This matches the formulation of
  Problem 3.
- **O3.** Remark 4.9 (l. 358). After `lie in the double cone of aperture $\arctan\tau'$ around $e^\perp$` insert
  ` (every secant of the graph lies in this closed double cone, and at a point of differentiability the tangent plane
  consists of limits of secant directions)`. This settles flagged item 3 without blow-up arguments.
- **O4.** Proof of Lemma 2.6 (l. 215). Replace `and by Lemma~\ref{lem:subh} (with $U=B(0,32)$), $|g|\le` by
  `and by the sub-mean-value inequality for the subharmonic function of Lemma~\ref{lem:subh} (with $U=B(0,32)$) on the balls $B(z,8)$, $|z|<24$, $|g|\le`.
  The text that follows (`c_A:=(e^{5A}/|B(0,8)|)^{1/2}$ on $T\cap B(0,24)$`) is unchanged. The "Consequently" clause
  of Lemma 2.4 with s = 8 would need \(B(z,16)\subset B(0,32)\).
- **O5.** Bibliography [Po]: add the series volume, "Grundlehren der mathematischen Wissenschaften, vol. 299". This is
  the standard number used by citing sources, although Crossref gives none.
- **O6.** §1.4, after the sentence on [FF]: optionally cite Z. Li, *Asymptotics of harmonic functions in the absence of
  monotonicity formulas*, arXiv:2305.00612, as another single-point result. Optionally also cite the survey of Kenig
  and Zhao, *Interior and Boundary Unique Continuation*, La Matematica (2026), doi:10.1007/s44007-026-00218-9, for
  context. Neither changes a credit statement.
- **O7.** `STATUS.md`, "Structure": replace "§6 (pp. 9–10)" by "§6 (pp. 9–11)". This is a writer's file, not the paper.

## Verdict

**PASS WITH FIXES** — 1 required fix (R1, one sentence in the proof of Theorem C), 7 optional suggestions (O1–O7).

All main results are correct and fully proved; the gap in R1 is a local justification, and its repair is a standard
Fubini argument. After R1 is applied (optionally with O1–O7) and the PDF is rebuilt, this audit's requirements are met.
