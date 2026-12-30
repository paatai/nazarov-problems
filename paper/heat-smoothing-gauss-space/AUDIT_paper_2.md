Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 6, cosmetic 8. All theorems and proofs are correct; one statement needs a quantifier (issue 1: as printed, Theorem 1.2(c) for the torus and the sharpness in Corollary 1.3 are false for d = 1).
main.tex read: md5 `1aee0571cd15b8e3e5694af460f46137` (13 pages, compiled PDF read page by page). Start 30 December 2026, 08:46 PT; end 09:28 PT.
Not opened: `n213_W2_blind_reconstruction.md`, `n213_AUDIT_paper_1.md`. After my own reading of Section 7 I read `planned_v1_*.tex` of the writer (Section 5 below); they contain an argument of the blind reader.

## 1. Table of statements
| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1(a), (b) | VALID | |
| Theorem 1.1(c) | VALID | second proof checked (Section 5); citation: issue 12 |
| Theorem 1.2(a), (b) | VALID | |
| Theorem 1.2(c) | VALID WITH FIX | (b): valid; (a): "for all d" is missing, false for d = 1 (issue 1) |
| Corollary 1.3 | VALID WITH FIX | the inequalities are valid; sharpness only for all d together (issue 1) |
| Section 1.4: rate (q-1)d on R^n, (1.2), (1.3), no constant for q > 2 | VALID | wording: issues 3, 9 |
| Theorem 1.4 = Theorem 2.1, (1.6) | VALID | |
| (2.1) to (2.4), Lemma 2.2 | VALID | computer algebra |
| Lemma 3.1; Lemma 3.2, (3.1); Lemma 3.3, (3.2) | VALID | |
| Section 4.1; 4.2 (Hilbert space, all of L^p, R^n); 4.3; 4.4, (4.1) | VALID | |
| Lemma 5.1 | VALID | |
| Lemma 5.2, Steps 1 to 6 (new argument by Cauchy-Schwarz) | VALID | the constant is C = nC_1, independent of R |
| Remark 5.3 | VALID | |
| Section 6.1, (6.1); Lemma 6.1, (6.2), (6.3) | VALID | the reason for the positivity is missing (issue 6) |
| Section 6.2, (6.4), (6.5) | VALID | |
| Lemma 7.1, (7.1), (7.2) | VALID | |
| Lemma 7.2 | VALID | one word on Phragmen-Lindeloef (issue 8) |
| Remark 8.1 | VALID | |
| Remark 8.2 | VALID WITH FIX | order of the sentences (issue 11) |
| Section 1.6, last paragraph | FALSE as printed for "a fixed dimension" in Gauss space | issue 2 |

*Issues 1 to 4 of the hostile audit of W2:* 1 carried out (complete proof of m^q <= C D^(1/2) int|P|^q in Lemma 7.1; density in Section 4.2). 2 carried out in Theorem 1.1(c) and in Section 1.6, not in Corollary 1.3 and in the abstract (issue 1). 3 half carried out: continuity of F_R is there, the reason for the positivity is not (issue 6). 4 carried out (Fejer means, l_R = l on the torus). Its issue 7 (Janson) is not carried out (issue 5).

## 2. Issues (exact replacements; line numbers of main.tex)

**1. Minor, must be fixed. Theorem 1.2(c), line 77, and its proof, line 553; Corollary 1.3, line 96; abstract, line 42.** The quantifier over d is missing. Theorem 1.2 starts with "let d > 0 be real", and (c) says "for all n" only. For R^n this is harmless (dilations). For the torus it is false for d = 1: these are the functions with mean zero, and [HMO17, Theorem 1.17] (symmetric Markov semigroups with spectral gap 1; apply it to (Z/MZ)^n and let M -> infinity) gives the rate 2(p-1)/(p^2-2p+2), which is larger than 1/(p-1) for p > 2 (p = 4: 0.6 and 0.333), for all n (real f; values in H by the averaging of Section 4.2). The proof uses (a) with d replaced by L^2d_1, L -> infinity. In the same way 2/q' in Corollary 1.3 is not the best constant for d = 1. Theorem 1.1(c) is correct ("all d >= 1").
Line 77:
`\item[(c)] The constant $\frac1{p-1}$ is best possible for all $n$ and $d$ together: if $\lambda$ is a number such that \textup{(b)} holds for all $n\ge1$ and all real $d>0$, with $\lambda d$ in place of $\frac d{p-1}$, then $\lambda\le\frac1{p-1}$. The same is true for \textup{(a)}.`
Line 553: `If (a) holds for all $n$ and $d$ with $\lambda d$ in place of $\frac d{p-1}$, then so does (b), by the argument in Section~\ref{sec:bounds}.`
Line 96: `is best possible for all $d$ together, already for $n=1$.`
Line 42: `The constant $2/p$ is best possible for all $d$ together, already for functions of one variable.` and `here $1/(p-1)$ is the best constant for all dimensions and all $d$ together.`

**2. Minor. Section 1.6, line 147.** "It is also open which constants are best for a fixed dimension or a fixed d" contradicts Theorem 1.1(c): in Gauss space 2/p is the best constant for all d in every fixed dimension, since d-tails on R are d-tails on R^n.
`It is also open which constants are best in Gauss space for a fixed $d$, and in flat space for a fixed dimension. (In Gauss space $\frac2p$ is the best constant for all $d$ together in every dimension $n\ge1$, by Theorem~\ref{thm:gauss}(c).) For $d=1$ better constants than $\frac2p$ are known: \cite[Theorem~1.2]{HMO17} gives ...`

**3. Minor. Section 1.4, line 89.** "exponents q <= 2, where (1.1) is false": for q = 2 it is true.
`By duality Theorem~\ref{thm:gauss} is a statement on exponents $q\le2$, although \eqref{eq:HS} is false for $q<2$.`

**4. Minor. Section 1.3, line 86.** The result of Danchin is for frequencies in an annulus (so [Li13, (1.1), (1.2)], and Danchin himself in Rev. Mat. Iberoam. 21 (2005), p. 870), not for all functions as in Theorem 1.2(b). Planchon's abstract has "spectrum outside the unit ball", so for him the sentence is right.
`Bounds as in Theorem~\ref{thm:flat}(b), with a constant that may depend on $n$, are due to Planchon \cite{Pla00} for $p>2$, and, for functions with frequencies in an annulus, to Danchin \cite[Lemma~A.5]{Dan01} for $1<p<2$; see Li \cite{Li13} for further results and references.`

**5. Minor (credit, asked for by the hostile audit of W2, issue 7). Section 1.5, line 140** (line 134 says "a form of"). The first inequality in (1.6) is not only "related to" [Jan97], it is a special case of Theorem 2 there: G(x) -> (e^(-(p/2)tau N)G)(zeta) is the second quantization of x_j -> e^(-(p/2)tau)zeta_j, because E zeta_j^2 = A-B = 1, and Janson's condition (r-1)|Re Tx|^2+|Im Tx|^2 <= (r-1)|Re x|^2+|Im x|^2 becomes 1+(p/2)(Lambda-1) <= Lambda^(p/2), Bernoulli's inequality (own computation; the norm of the map is Lambda^((2-p)/4) <= 1; of [Jan97] I saw the first page and quotations of Theorem 2, not the proof. The general form goes back to Epperson, J. Funct. Anal. 87 (1989), 1-30).
`The first inequality in \eqref{eq:sandwich} is a special case of a theorem of Janson on complex hypercontractivity \cite[Theorem~2]{Jan97}, which extends a theorem of Weissler \cite{Wei79} and Epperson. In Lemma~\ref{lem:lower} we give a short direct proof, which also covers the torus.`

**6. Minor. Section 6.1, line 433.** "For large R and all tau in I it is positive; this will also follow from (6.2)": no reason is given, and m_R(tau) and the uniqueness of the extremal function are used before (6.2).
`It is positive for all $R\ge2$ and $\tau\in I$: the function $K(\zeta)=\overline{f(\bar\zeta)}$ is in $\cO(X)$ and bounded on $\Omega_R$, and $\ell_R(K)>0$.`

**7. Cosmetic. Line 150.** Sections 4.2 to 4.4 treat values in H and p = 2.
`In Sections~\ref{sec:notation}, \ref{sec:ends}, \ref{ss:scalar}, \ref{sec:second} and \ref{sec:conv} all functions are scalar, $1<r<2$ and $p=\frac r{r-1}$.`

**8. Cosmetic. Lemma 7.2, Step 1, line 537.** For a general nonnegative subharmonic function of polynomial growth the Poisson bound is false (Im z in the upper half plane); it is true here because log|F| grows like log|z|.
`We have $\log|F(z)|\le\nu\log|z|+O(1)$. So by the Phragm\'en--Lindel\"of principle for $\log|F|$ and by Jensen's inequality $|F|^q$ is at most the Poisson integral of its boundary values.`

**9. Cosmetic. Section 1.4, end of line 113.** Meyer's inequality is only the first of the two inequalities.
`... by Meyer's inequality \cite{Mey84} and the moment inequality $\|N^{1/2}f\|\le C\|f\|^{1/2}\|Nf\|^{1/2}$ for generators of contraction semigroups.`

**10. Cosmetic. Line 621.** Wrong title (Crossref, publisher): `\emph{Sur une in\'egalit\'e de type Poincar\'e}`.

**11. Cosmetic. Remark 8.2, line 577.** "For these exponents" follows a sentence on p = 2 but means 1 < p < 2.
`By \cite{HI26} this cannot be repaired; for $1<p<2$ what remains true is the dual statement in Corollary~\ref{cor:dual}. For $p=2$, that is $r=2$, the same formulas hold with equality, and $\cN_\tau^*(f)=\|e^{-\tau N}f\|_2$ in both cases.`

**12. Cosmetic. Line 65.** Theorem 5 of [Cort26] is stated for the cube; the Gaussian statement is in its proof (and does not follow from the statement).
`Part (c) is due to Cortooms: it is contained in the proof of \cite[Theorem~5]{Cort26}, in a more precise form with an error term for each $d$.`

**13. Cosmetic. Line 507** (issue 1 of the audit of W2: density in the duality step).
`By density, see Section~\ref{sec:bounds}, it holds for all $f\in L^p(\gamma)$ without Hermite components of degree less than $d$, and as in the proof of Corollary~\ref{cor:dual} we get`

**14. Cosmetic. Line 48** ("Constants never depend on n or on H, unless we say so"). The constants C in Lemma 5.2 (C = nC_1), in (6.1) and after (2.2) depend on n, and this is not said there.
`The constants in the theorems do not depend on $n$ or on $\cH$; in the proofs they may depend on $n$.`

### Optional improvements
1. (5.4), (5.6), Step 3: write C^2(closure of Omega) in place of C^infinity; then [CS01, Prop. 4.3.1 and Lemma 4.3.2 with l = 2] apply literally.
2. Line 138: "The only essential difference" (in Lemma 6.1 the torus needs Fejer means instead of dilations).
3. Line 482: another name for the affine function l_0 (l and l_R are functionals).
4. Section 1.3: for the torus and d = 1 (mean zero) a bound with a constant depending only on p is known, [HMO17, Prop. 5.5], [Li13, Theorem 1.10].
5. Remark 8.1: for p > 2 one needs bounded moments of all orders; they follow from Newton's identities (the first power sum is sub-Gaussian, the others are bounded).

## 3. Own derivations and tests (written during the reading)
### 3.1 Section 5 (Lemmas 5.1, 5.2, Remark 5.3): VALID (08:53 PT)
Own derivation of every step, cases G and T.
- *Lemma 5.1.* Hoelder with exponents 2/r, 2/(2-r); second order in rho recomputed; the remainder is dominated by C rho^2(1+|q|^2) (product of the two first-order terms <= C rho^2|q|). OK.
- *Step 1.* u is in the closure of ran dbar^*; the part of beta^(k) orthogonal to ker dbar lies in (ran dbar)^perp = ker dbar^*, so its removal does not change dbar^*beta^(k). No closed range is needed. Density in graph norm: the domain is R', K_0 is holomorphic up to its boundary, so psi is smooth there; the functional is continuous in the graph norm. On T^n x B_R the vector fields d_j are global and charts, partition of unity, mollifiers are local. OK.
- *Step 2.* n = 1: beta = 0 on the boundary, |T^*beta|^2 = |T beta|^2 + int (d dbar psi)|beta|^2 e^(-psi). n >= 2: Levi form >= 0 (|zeta|^2, |eta|^2 have the complex Hessian Id/2 or Id). OK.
- *Step 3.* 2Re<a,b>-c|b|^2 = |a|^2/c - c|b'|^2 for b = a/c+b'; dbar_j alpha_j = kappa K_0; <K_0,h> = int chi|K_0|^2e^(-psi) is real and positive; Cauchy-Schwarz with weights (1,c) gives exactly (5.7). The denominator is not 0. OK.
- *Step 4.* Commutator [dbar_j,T_j^*] = +d_j dbar_j psi; eps|K|^2/(|K|^2+eps)^(3-r/2) <= |K|^(r-2); (3.2) gives d_j dbar_j Q^(r/2) >= (r^2/4)Q^(r/2-1)|d_jK|^2 because eps >= (r/2)eps. OK for all zero sets.
- *Step 5.* a^2/(2ca+9m)-(a/2c-9m/4c^2) = 81m^2/(4c^2(2ac+9m)) >= 0 (computer algebra). C_1 = sup_I(kappa^2/2c^2+9kappa^2/4c^3), so C = nC_1 depends on I, n and the case, not on R. a > 0 because chi = 1 on Omega_(R-1). OK.
- *Step 6.* diagonal choice R'_k, eps_k; lower bound of the weights on compact sets; monotonicity in eps for r < 2. OK.
- *Remark 5.3.* n kappa^2/2c^2 = n/(8 tau^2) in case T. OK.

### 3.2 Section 6: VALID
- (6.1): the unit ball around x lies in Omega_R iff |x|+1 <= R; |x| <= R/2 and R >= 2 suffice; the factor e^(1/2B) is bounded on I. rA > 1.
- Dilations (case G): w(zeta/s) <= w(zeta), so N(K_s)^r <= s^(-2n); s^2/A < 1/A' for tau' near tau gives the majorant; K(sx) -> K(x) with the majorant C exp((|x|+1)^2/2rA). Case T: Fejer means in y are finite sums of e^(im.zeta), N(K_s) <= N(K) because w does not depend on y. OK.
- No mass near the boundary: a subsequence with m >= delta gives N(K)^r <= 1-delta and N^*(f) <= (1-delta)^(1/r)N^*(f), and 0 < N^*(f) <= |f|_p < infinity. Compactness of I gives the uniform statement. OK.
- 6.2: Phi(z) finite, l_R(H) finite because {|x| <= R/2} is compact in Omega_R; mean of G_R: -C m rho^2/r + b_R rho^2/2 = rho^2/2R. Convexity criterion OK.
- Positivity of N^*_(tau,R)(f) before Lemma 6.1: issue 6.

### 3.3 Quoted results, opened by me (08:56 PT)
| Citation in the paper | Source text | Result |
|---|---|---|
| [MN14, Remark 5.5, Lemma 5.4] | questions (106), (107) improve Lemma 5.4, which is for p in [2,infinity); rate min{t,t^2} | OK, "for p >= 2" is right |
| [HMO17, Conj. 1.1, Thm 1.2, Prop. 5.5] | 1 < p < infinity; rate (2p-2)/(p^2-2p+2) for d = 1; symmetric Markov semigroups with spectral gap | OK; larger than 2/p for p > 2 |
| [CGR10, Thm 1.4] | K_p = 1, p > 2 | OK (Thm 1.5 there has a factor K_p > 1, so 1.4 is the right number) |
| [EI23, Sect. 1.1, Thm 1, Cor. 2, Thm 3, Sect. 2.2] | c_pF(n,p') <= J(n,p) <= C_pF(n,p'), 1 < p < infinity, all n; Freud for n = 1 | OK for (iii) of Section 1.4 |
| [HI26, Thm 1.2] | |Nf|_p < eps d|f|_p, 1 <= p <= q < 2, arbitrarily large d, polynomials | OK as used for q > 2 |
| [Cort26, Thm 1, Thm 5] | rate (p-1)d/(256p^2(1+[log_2 d])^2) on the cube, Hilbert values; A_p(d) <= 2/p+O((log(d+1)/d)^(1/2)), constructed first on the Gaussian line | OK |
| [AIM, Problems 2.3, 2.4] | "fix d >= 1 and 1 < p < infinity", with the correction to Hermite polynomials | OK, answered for all 1 < p < infinity together with [HI26] |
| [Li13, (1.5)] | |e^(t Laplace)P_N f|_q <= exp(-c(q-1)tN^2/q^2)|P_N f|_q, c absolute; the proof is Remark 1.4: interpolation of (1.7) between L^2 and L^1, L^infinity on the functions P_N f | description in Section 1.3 is correct and fair |
| [Pla00], [Dan01, Lemma A.5] | not opened; Planchon's abstract: spectrum outside the unit ball, q >= 2; Danchin: spectrum in an annulus (from [Li13, (1.1)] and from Danchin's paper of 2005) | right for Planchon, the annulus is missing for Danchin (issue 4) |
| [HSG], [IA] (repository) | absolute constant for 2 <= p <= 4 on the cube; c_p d/log(ed) for all p >= 2 in Gauss space | OK |

### 3.4 Section 7 (lower bounds): VALID (09:16 PT)
- *Lemma 7.1.* The period of the primitive is 2 pi i D, so g is single valued; both sides of the slit have the derivative x/q and agree at a, so g = x^2/2q there; g = D log|zeta|+O(1). d_eta g = -Im G' = (Im root - eta)/q. |omega| <= x^2+a^2+eta^2 because |omega|^2 = (x^2+a^2+eta^2)^2-4x^2a^2: this gives (Im root)^2 <= a^2+eta^2 for all x. a rho = (2q)^(1/2), |x^2-x_0^2| <= C on |x-x_0| <= 2 rho. eps_D = C D^(1/2)e^(-c'D). OK. Numerics (random and Hermite zeros, D <= 144): (7.1) holds, m^q/(D^(1/2) int|P|^q) <= 0.83.
- *Theorem 1.1(c).* |e_b|_q = e^((q-1)b^2/2), mean qb; P has degree < d, D = d; S as in the lemma; order of the limits d, then t, then delta: OK. The passage to complex d-tails and then to the annihilator (density, Section 4.2) is correct.
- *Lemma 7.2.* Step 1: |F| <= |G|_inf |z|^nu, so log|F| = O(log|z|), Phragmen-Lindeloef for log|F| and Jensen give the Poisson bound (one should say that log|F| is used, a general subharmonic function of polynomial growth is not enough). C = (4e^q/pi)e^(2q), independent of n. Step 2: V(x) = -nu log|x| on E, V = |Im z|-nu log|z|+O(1), W' = (nu^2-x^2)^(1/2)/x checked, q nu = n-1. The bound for U is first qualitative, then the maximum principle gives the constant of E. OK. Numerics (powers of Bessel functions, n <= 80): both steps hold.
- *Theorem 1.2(c).* |e^(t Laplace)G_s|_q = (s/s')^(n/2p)|G_s|_q; variance 2s'/q; |x| ~ (1-delta)^2(n-1)/q < (1-delta)(n-1)/q; n/(2p s') -> q/(p(1-delta)^4); q/p = 1/(p-1). The annihilator of P^q consists of f with Fourier transform 0 in the open ball, the hypothesis of (b). Means over rotations: OK.

### 3.5 Sections 3 and 4, Corollary 1.3, Section 1.4: VALID
- *Lemma 2.2, (2.1) to (2.4), bracket of Lemma 3.3:* computer algebra, all differences are 0, cases G and T.
- *Lemma 3.2.* conj(zeta_j)w = -(A d_y - iB d_eta)w; acts as Lambda d_j on K and as conj(d_j G) on conj(G); (3.1) OK. Case T: E e^(-r m.eta) = e^(r^2|m|^2 tau/2), so theta = r/2. OK.
- *Lemma 3.3.* D_j w = -omega zeta_j w, D_jF = d_jF, D_j conj(F) = Lambda conj(d_jF); J' = r int Q^(r/2-2)|dK|^2{Lambda(..) - (p/2)[Lambda(..)-(1-r/2)|K|^2]}w; coefficient of |K|^2: -(p-r)(Lambda-1)/4. OK. Numerics n = 1, cases G and T: J decreases for a = p/2 (24+24 functions), and not for a = 0.8 p/2.
- *Numerics, case T, n = 1* (24 random f; p = 2.5, 3, 4, 8; d = 1, 4, 9): log N^* convex in all cases, |e^(-(p/2)tau N)f|_p <= N^* <= e^(-r d tau/2)|f|_p.
- *4.2.* Complex Gaussian averaging; density (projection bounded on L^p); Poisson sums f_L: coefficients (2 pi L)^(-n) f^(m/L), |m|^2 >= L^2d_1, real d is needed and allowed; f_eps is a Schwartz function with compact spectrum in |xi| >= d^(1/2)-eps. OK.
- *4.3, 4.4.* OK. For the statement on R^n: the annihilator of {spectrum in |xi|^2 <= d} is contained in {f^ = 0 for |xi|^2 < d} and invariant under the semigroup; rate d/(q'-1) = (q-1)d. OK.
- *(1.2).* Re<Nf,|f|^(p-2)f> = int|f|^(p-2)|grad f|^2+(p-2)int|f|^(p-4) sum(Re<d_jf,f>)^2 <= (p-1)int|f|^(p-2)|grad f|^2. OK. *(1.3)* for 1 < q <= 2 and its failure for q > 2: OK (Meyer for the gradient, the moment inequality for N^(1/2)).

### 3.6 Whole text read in the compiled PDF, further tests (09:22 PT)
- *Key lemma, case T, whole cylinder, n = 1* (minimisation over H by weighted least squares, 10 random K_0 for each p): quotient of the two sides of (5.2) with m_0 = 0: at most 1 for p = 2.5, 3, 6, 30; equal to 1 for p = 2 and for a single wave; up to 1.044 for the control p = 1.6. As it must be.
- Bibliography: data of the 14 published articles compared with Crossref; one wrong title ([Pla00]).
- Two short searches (30 December 2026) for the rates 2d/p and d/(p-1): no earlier source found. Citation indexes were not checked.
- *Quantifiers.* Theorem 1.2(c) for the torus and the sharpness in Corollary 1.3 are wrong for a fixed d (d = 1: [HMO17] gives the larger constant 2(p-1)/(p^2-2p+2)); "for all d" has to be added. See issue 1.

## 4. Sheet and formal points
- *Sheet in the repository* (`problems/N213-*/problem.tex`, md5 `02db01be...`, also at the branch head 6063bcad3): item (xii) has the older constant 1/(p-1) in Gauss space and "the best constant lies between 1/(p-1) and 2/p". True, but superseded by the paper.
- *Prepared sheet S2* (md5 `57c6d3cf...`, not released): item (xii) agrees with the paper; I compared all formulas (statement, dual form, main tool, steps (1) to (4)) and checked the functions H_d(x/a^(1/2))e^((1-1/a)x^2/2). To change: "best possible for all dimensions together" (torus) and "the constant 2/q' is best possible" need "for all $d$" (issue 1); "Known before": Li's bound for one dyadic annulus is stated with a constant that depends only on p, not on the dimension (so Section 1.3 of the paper); the comment "CHECKS (S2)" is still there.
- *Formal points:* first page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgments sentence as prescribed; no e-mail address; no company or product names elsewhere; no undefined reference in the PDF; all 20 references are cited. OK.
- *Sources that I did not open:* [Hor65], [JPR87, Section 9] (the statement is clear: K(e^z zeta) and the three lines theorem), [Mey84], [Wei79], [Dan01] and [Pla00] (only abstract and quotations), [Jan97] (first page and statement of Theorem 2). [CS01]: Proposition 4.3.1 and Lemma 4.3.2 seen in an online copy, numbers and hypotheses correct. [Ber09], [BP08]: arXiv versions seen; the weight |u|^(2/m-2)e^(-phi/m) is in Section 4 of [BP08]. OK.

## 5. The planned text for version 1.0 (`planned_v1_section71.tex`, `planned_v1_remark81.tex`)
- *Section 7.1 with the functions f_(a,d):* correct. Checked: f_(a,d) in L^p for a < r; e^(-tN)f_(a,d) = e^(-dt)f_(a_t,d); lower bound (d/(e(r-a)))^(d/2) with s^2 = d/(r-a); exponent -p kappa u^2/2, kappa = 1-a/r; Cauchy's formula, maximum at |c| = 1 because 1/(2 kappa') > 1, rho^2 = d kappa'/(1-kappa'), limit (r-a)^(-1/2); at a = r/2, t = 0 both sides are r/2, derivative r(lambda-1) <= -(2-r), so lambda <= 2/p.
  If it is used: (i) the first paragraph of Section 7 ("Both proofs use duality ...") has to be changed; (ii) the proof of Theorem 1.2(c) says "as in the proof for Gauss space"; this argument would disappear and must be written there: `Indeed, for radial $P\in\cP^q$ we have $\|G_{s'}-P\|_q\ge\|G_{s'}\|_{L^q(S)}-\|P\|_{L^q(S)}\ge(1-o(1))\|G_{s'}\|_q-o(1)\|P\|_q$ and $\|P\|_q\le\|G_{s'}-P\|_q+\|G_{s'}\|_q$.`
- *Remark 8.1 (case G from case T by the central limit theorem):* consistent. The variances of 2^(1/2)cos(theta+i eta) are A and B, uncorrelated; int f_M K dmu = sum_alpha c_alpha e^(-2|alpha|tau) int K conj((H_alpha)_M) w_tau goes over into (3.1). I checked the outline, not all details of the weak limits. Written out in full, this would be a second proof of Theorem 1.4 and of the constant 2/p, from the torus.
