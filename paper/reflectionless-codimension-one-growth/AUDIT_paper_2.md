Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 3 minor, 3 cosmetic. All theorems and all proofs are correct as printed; the minor issues concern the description of the literature.
Paper `paper/reflectionless-codimension-one-growth` (version 1.0, 18 pages), `main.tex` md5 7f04450f9572b70cfc7dd9add2f27a54, `main.pdf` md5 f6090f2b97cefea713d076381c7984ef, commit 089e8096a. Second auditor, 30 December 2026, 06:47 to 07:02 PT. The report of the first auditor was not opened. Numbers of equations are those of the PDF.

## 1. Statements

| Statement | Result |
|---|---|
| Theorem 1, Corollary 2 (reduction to Theorem 3) | VALID |
| Theorem 3 (Liouville), d = 2 and d >= 3 | VALID |
| Lemma 2.1 (limits), Lemma 2.2 with (2.3), (2.4), Lemma 2.3 with (2.5), (2.6), Lemma 2.4, case d = 2, reduction (2.7) | VALID |
| Lemma 2.5, Lemma 2.6 (no dust), Corollary 2.7 (i)-(iii), (2.12), components (2.13)-(2.17) | VALID |
| Proposition 3.1 (attained supremum) | VALID |
| (4.1)-(4.4), Lemma 4.1, Lemma 4.2 with (4.5), (4.6) | VALID |
| Lemma 5.1, Proposition 5.2 | VALID (one place to make precise: issue 4) |
| Proposition 6.1 | VALID (for every alpha > 0) |
| Lemma 7.1, Proposition 7.2 | VALID (cosmetic: issue 5) |
| Lemma 8.1, Section 8.2 (proof of (2.7)) | VALID |
| Remarks 9.1-9.3, Lemma 9.4 with (9.1), text after it | VALID |

## 2. Issues

**1 (minor). Section 1.3, main.tex line 104: partial results without a lower mass bound.** (a) Theorem 1.2 of Chen, Liu and Liu assumes that the density on the Lipschitz graph is bounded from above and from below (0 < c_0 <= a <= C_0 in their notation). The paper omits this hypothesis. Such a measure is Ahlfors regular, so this result does not belong to the case "without a lower mass bound"; only their Theorem 1.3 does. (b) "Three partial results were known in this case" also omits [3, Theorem 3], which needs no lower mass bound and assumes only that u attains its infimum over the support at a point of the support. Replace
`Three partial results were known in this case. Tolsa` by
`The following partial results were known without a lower mass bound. Tolsa`
and replace
`They prove that $\mu$ is flat if it coincides with a flat measure outside a ball, or if it is carried by a Lipschitz graph and certain integrability conditions at infinity hold.` by
`They prove that $\mu$ is flat if it coincides with a flat measure outside a ball, or if it is carried by a Lipschitz graph with a density that is bounded from above and from below, and the graph and the density satisfy certain integrability conditions at infinity; in the second case $\mu$ is Ahlfors regular. The measure is also flat if the potential $u$ of $\mu$ (Section~\ref{ss:toU}) attains its infimum over the support at a point of the support \cite[Theorem~3]{Flat}.`

**2 (minor). Bibliography [2] = [CW25], main.tex lines 108 and 805-806.** arXiv:2503.23318 was withdrawn by its author on 16 May 2025. The comment of version 2 is: "The main result of this paper has already been proved in [Tavares-Terracini, CVPDE, 2012] and [Tavares-Terracini-Verzini, CPAM, 2010]". It is cited as a normal preprint. In line 108 replace `for two-valued harmonic functions \cite{CW25,SW16}` by `for two-valued harmonic functions \cite{SW16}` and delete `\bibitem{CW25}` with its text. (If it is kept, the entry must say: `arXiv:2503.23318v1, 2025 (withdrawn by the authors, since the main result is contained in \cite{TT12} and in earlier work).`) The companion paper `flat-reflectionless-measures` cites the same preprint ("first version") without saying that it was withdrawn.

**3 (minor). Abstract, line 50, and Section 1.2, line 82: "it was known", "the theorem is known".** The source is only the companion paper [3] of the same project (2026). The survey of July 2026 says that this case is not known, and the reader of the abstract cannot see where the result comes from. Replace `For Ahlfors--David regular measures it was known; here` by `For Ahlfors--David regular measures this was proved in a companion paper; here`, and `For Ahlfors regular measures the theorem is known \cite[Theorem~1]{Flat},` by `For Ahlfors regular measures the theorem was proved in the companion paper \cite[Theorem~1]{Flat},`.

**4 (cosmetic). Section 5, Step 4, line 513: "Lemma 5.1 for balls of radius tau/32".** Lemma 5.1 has the two radii s and 2s. With s = tau/32 the ball B(x_0,2s), |h(x_0)| >= tau/16, reaches the plane {h = 0} and may contain points of G_i; the step needs 2s = tau/32 (then |h| > tau/32 on B(x_0,2s), and Step 2 for tau/2 applies). Replace `Lemma~\ref{lem:off} for balls of radius $\frac\tau{32}$` by `Lemma~\ref{lem:off} with $2s=\frac\tau{32}$`.

**5 (cosmetic). Proof of Lemma 7.1, line 615.** `for every $i\ge1$ it fails with $\eta_0=\frac1i$`: the lemma asks for eta_0 in (0,1), so i = 1 is not allowed. Replace `$i\ge1$` by `$i\ge2$`.

**6 (cosmetic). Section 1.3, line 106.** The transform "vanishes almost everywhere on the support": the statement [8, Corollary 6.6] is about Lebesgue measure, and for the measures of Theorem 1 the support has Lebesgue measure zero. A reader may think of mu-almost every point. Replace `vanishes almost everywhere on the support` by `vanishes at Lebesgue almost every point of the support`.

## 3. Optional improvements

1. Chen-Liu-Liu, Theorem 1.1 (finite "orthogonal energy" puts the support into an n-plane, for all n) is also a result without a lower bound at small scales; it could be mentioned.
2. Section 1.1: say in one half-sentence that n = 1 is excluded in Tolsa's question because it is known; Theorem 1 covers n = 1 only for d = 2 (and, by Corollary 2, for supports in a 2-plane).
3. Section 9.2 and [3], [4]: "in the same repository" does not name the repository; give its address once, or delete the last sentence of Section 9.2.
4. Lemma 8.1: say that |grad V(0)| = lim b(0,t) holds for every choice of optimal pairs (by (4.3)); this is used in Section 8.2, Case B (iii), where another optimal pair is taken.
5. Section 8.2, Step 2: R_j > r_j needs kappa^1(z_j,r_j) < kappa_*, i.e. (8.5) with R = 1; add "by (8.5) with R = 1 and continuity".

## 4. Sheets

- N051 ("The lower mass bound is not needed", remark after Theorem A; item on measures without a lower bound) and N052 (status line, Theorem 1', remark on supports in an (n+1)-plane, equivalent statement for Lipschitz functions, "What remains open"): they agree with Theorem 1, Corollary 2 and Theorem 3, including d = 2, the missing L^2 assumption, and the open range 2 <= n <= d-2. The tensor on N052 is 2T[u]; this is the same condition.
- N052 describes both proofs correctly. Neither sheet names the paper yet; add the reference after the paper audits.
- N047 uses nothing from this paper; for s = d-1 its maximum principle is classical. No change needed.

## 5. What was checked, step by step (all by hand, constants recomputed)

- **2.1-2.3.** (2.1), (2.2); scaling t^{-k}mu(z+tA); strong convergence of the gradients from the energy identity; (2.3): sign, factor 1/2, limit delta -> 0; (2.5): difference of the brackets O(1/N); I_N = -(first integral of (1.2)); (2.6); T[w] = (1/2)(p,q;q,-p) for d = 2 and the Cauchy-Riemann equations for p-iq.
- **2.4.** Lemma 2.5: C, C log R, C for the three parts. Lemma 2.6: B_0 in B(z,r), B_{i+1} = B(z',t_i/2); t_j^{-k}M_j <= C6^{-(d+1)j}delta_0; first Lambda, then delta_0; 2/t_i = (1/2)(4/t_i); C6^{di} balls times 6^{-2di}. Corollary 2.7: B(z,Lambda r) in B(x,3Lambda rho) for r = 2rho, B(z,3r) in B(x,7rho).
- **3.** Spherical means of K; omega.(y-z) >= -|y-z|^2/(2rho); a = -2e.omega > 0; rho constant on segments; |g_phi''| <= C g_phi.
- **4.** (4.1) exponent d+1; the trace needs d >= 3; Lemma 4.1 uses Corollary 2.7(iii) twice (0 in G; limits of points of G_j); trT+(k-1)T_ee = -(k-1)|F_perp|^2.
- **5.** Lemma 5.1: exponent -d-1, factor 3, 3eps_1 <= 2^{-d-2}. Proposition 5.2: (5.4), (5.5); covering 5tau/16 < tau/2; tau^{-(d-1)}tau^{d-alpha}; P_i/kappa_i -> 0 (first i -> infinity, then tau -> 0); Delta m independent of h; |f_i| <= 1+o(kappa_i) and the constraint b <= 1; 5/8 > 1/2.
- **6.** (6.1), (6.2); B(y+lambda e,lambda/2) in B(0,2lambda); (6.3); pi has a continuous density; lambda^d <= lambda^{d-p}.
- **7.** Lemma 7.1: 16^beta, (d_z/t)^beta because gamma <= 1, (7.3), 2^{beta+1}, 2+2R (here alpha = 1/2). Proposition 7.2: sum of the steps = 2.42(eps_0/eps)^{1/2} <= 4(eps_0/eps)^{1/2}; |z| < 7/16 on D; (7.6); 4/3+2 < 4 in (b); Step 2 with eps = 0.
- **8.** Lemma 8.1: 1/75 <= 1/50; 1/50+1/20 <= 1/10; Lipschitz constant 0.1005 <= 1/9; |z| <= 0.252t_1; |x-z| <= 1.002sigma; 0.45t_1 <= t_1/2; (8.4) with 4/3 <= 2; 5/8(0.98)-0.02 > 0; C^1 and the two boundary integrals. Section 8.2: Cases A, B.
- **9.** Remark 9.1 (jump, density 3rho^{1/2}, square (9/4)z, mass r^{d-1/2}); Lemma 9.4; for the text after it: W' = rho^{-d}[2 int Y^2+(2/rho)M] and W(0+) = 0 if u >= u(z) on G.
- Huovinen's kernel z^3|z|^{-4}: on three lines with angles pi/3 the sum over the points at distance r is 0 (the two other lines give -i and i).

## 6. Quotations

*Opened and compared (arXiv texts and the papers of the repository):* Tolsa's survey (Question 4.10 is verbatim and has this number; definitions and quoted half-sentences), Tolsa 2512.14534 (Corollary 1.4 and the remark before it), Jaye-Nazarov I (Corollaries 6.5, 6.6, 7.2, 8.5; their function is -F_mu), II (Section 2.3, Question 1.2(b), Proposition 3.1), 2014 (Proposition 8.5, Lemma 9.2), Chen-Liu-Liu (issue 1), Rodiac (Theorem 1.1), Melnikov-Poltoratski-Volberg (Theorem 2.2), Dabrowski-Tolsa (Theorem 1.2), Nazarov-Tolsa-Volberg 1212.5431 (Theorem 1.1), Prat-Puliatti-Tolsa (abstract), [3] (Theorems 1-3, Sections 5, 8.2), [4] (Lemma 2.1, Section 3, Theorem 3). All agree, except issues 1 and 2.
*Bibliographic data:* Crossref and arXiv, all entries agree. *Not opened:* Mattila 1995, Mattila-Preiss, Huovinen, Tavares-Terracini, Weiss, Nazarov-Tolsa-Volberg (Acta); Simon-Wickramasekera only the introduction.

## 7. Programs and formal points

`n051_X_audit2_code/check_nonflat.py` (output in `out_check_nonflat.txt`): (4.5) and (9.1) for u = |x_1^2-x_2^2| in R^3 (mu != 0, not flat), three choices of z, e, rho, one with int u~ dmu != 0: both sides agree to 5 digits. The program of the paper runs and gives its printed output.
First line, pdfauthor, acknowledgments sentence: correct. No e-mail addresses, no company names outside this sentence. The PDF agrees with main.tex and has no undefined references. LaTeX is not installed here, so I did not rebuild it.
