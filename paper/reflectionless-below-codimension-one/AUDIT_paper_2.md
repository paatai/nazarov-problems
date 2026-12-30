Curated by Paata Ivanisvili

# Paper audit 2: `paper/reflectionless-below-codimension-one` (N052, N047)

**VERDICT: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2 (both on the literature: a missing citation, a known case that is not mentioned). Cosmetic: 2. Formal: 1 (ten old draft files in the folder). The proofs of Theorems 1, 2 and 3 are complete and correct; every step was derived again. No new check is needed after the fixes.

Object: main.tex, md5 7be9fc73a92255816a0c5f6ca268e3ec (commit df0d7c180), 11 pages. Start: Wednesday 30 December 2026, 02:25 PT. End: Wednesday 30 December 2026, 02:36 PT. The report of auditor 1 was not opened.

## A. Table of statements

| Statement | Result | What I did |
|---|---|---|
| (1.1), (1.2), (2.1), (2.2) | VALID | div K = (d-1-s)|v|^{-s-1}; three shell estimates; optimal splitting radius |
| (2.3)-(2.5), existence of the limits, scaling | VALID | I_N(phi) = int phi K*(zeta_N mu) dmu; c_N; (1.2) with g = zeta_N gives -I_N |
| Lemma 2.1 (upper bound) | VALID | doubling radii 6^i, both cases; constant depends on d only |
| Lemma 2.2 (lower bound) | VALID | both sides of the divergence identity recomputed, also eps = 0 |
| Lemma 3.1 (no dust) | VALID | induction (3.1): 1/4 - 1/16 >= 1/8; C delta_0^{1/s} with s >= 3/2; covering number 6^{di} |
| Corollary 3.2 | VALID | inclusions of the balls for L >= 8 |
| Corollary 3.3 | VALID | divergence identity with F - F(x): mu(B(x,r)) = o(r^s) at Lebesgue points in G |
| Lemma 4.1 (limits) | VALID | uniform tails, diagonal parts C delta^{d-s}; second part by Lemma 3.1; derivatives bounded because the distance to G_j is bounded below |
| Lemma 5.1(i) | VALID | sum_j d_j(...) = F_i div F; averaged kernel: flux formula, |K_rho| <= |v|^{-s}, second order Taylor; use of <X.F> = 0; both ranges give C rho; case eps = 0 with Newton's theorem |
| Lemma 5.1(ii) | VALID | uniform bounds C tau for rho < tau and rho > 1/tau; kappa_tau = 1/|h| for |h| >= tau; odd cancellation for |h| < tau |
| (5.3)-(5.6), components | VALID | all entries of the tensor; both identities; trace N <= kg; q <= 1-F_e^2 <= 2q |
| Lemma 6.1 = **Theorem 3** | VALID | Step 1: monotone + subharmonic; Step 2: one-sided bound of omega.(y-z), means over spheres (Newton), blow-up on omega^perp, jump -2 e.omega, b = 0; Step 3: increments |v|^2/n; Step 4: |D^2 phi| <= phi, Gronwall |
| Section 7: attained supremum, limit, (7.1), (7.2) | VALID | normalization F_j(p) = e, dist = 1; position of the limit plane; Harnack with right side C eps rho^{-2}; chain estimate |
| Lemma 7.1 | VALID | (a) chain of C(1+log R_j) balls, exponent 1-2C_1 theta_0; h' = 0 from the scales tR_j; (b) translates (z-z_j)/T_j -> 0, 3 theta_0 log(1/eps_j), 0 in supp nu by Lemma 4.1 |
| Lemma 8.1 | VALID | (t^3 e^{lambda t})'' >= 2k t^3 e^{lambda t}; norm of the test fields; t_+^3 is C^2 |
| (8.1), definition of tau_j | VALID | r = max{1/2, |z-z_j|/100}; exp(C tau_j) = eps_j^{-o(1)} |
| Lemma 8.2(i), Steps 1-3 | VALID | chain up, across, down; e^{-2Y_j} = eps_j^8; Lemma 8.1 with H = 4 tau_j; Step 2: x' below x, (1-eta_j) rho; Step 3: both signs of d_h u_j, t = h_* -+ h(z) <= 5 tau_j/2 |
| Lemma 8.2(ii), Step 4 | VALID | distance >= ch, also from points with |y(z)| > 3Y_j; tau = 2 in Lemma 8.1 |
| Section 9 (a)-(c), (9.1)-(9.3) | VALID | curl and divergence of b_j; right side of (9.2) from Lemma 5.1(ii), sign checked; second derivative a measure, so no atom at h = 0; w_+ = w_-; d_a d_b(w_a w_b) = |Dw|^2 |
| Section 9, contradiction; **Theorem 1** | VALID | means of the subharmonic f; Green's formula gives -cR^2 against log R - C; Liouville with negative part C/R |
| Proof of **Theorem 2** | VALID | [MP, Theorem E] and [CI, Lemma 2.2] compared; (C/j)T^{s+1}; normalization c <= theta* <= C |
| Remark 10.1 (model) | VALID | r/eps -> -log|h|; S(X) recomputed |
| Sections 1.1-1.3, statements on the literature | VALID, see issues | table of sources in part C |

## B. Issues of the paper, with old and new text

No theorem, lemma, constant or proof changes.

**1 (minor, missing credit). Section 1.1, after Theorem 3 (line 92).** The preprint of Chen, Liu and Liu, arXiv:2609.32179 (26 September 2026), treats exactly the quoted Question 4.10 of Tolsa for measures without AD-regularity (only a lower bound for the mass of large balls about one point is assumed), for all 1 <= n < d. I opened it: Theorem 1.3 (flat outside a ball) and Theorem 1.2 (Lipschitz graphs with finite energy). It is cited on the sheet N052 and in the companion paper [Flat], but not here, where Theorem 3 is called "a partial answer". Neither result contains the other.
*Old:* `Theorem~\ref{thm:max} is a partial answer for $n=d-1$.`
*New:*
```latex
Theorem~\ref{thm:max} is a partial answer for $n=d-1$. Another partial answer, for all $1\le n<d$, is due to Chen, Liu and Liu \cite[Theorems~1.2 and~1.3]{CLL26} (unrefereed preprint): suppose in addition that $\mu(B(x_0,r))\ge cr^n$ for one point $x_0$ and all large $r$; then $\mu$ is flat if it coincides with a multiple of $\cH^n$ on an $n$-plane outside a ball, or if it is carried by a Lipschitz graph and the graph and the density satisfy certain integrability conditions at infinity.
```
*and in the bibliography, before* `\bibitem{EN18}`*:*
```latex
\bibitem{CLL26}
L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, 2026, arXiv:2609.32179.

```

**2 (minor, known case not mentioned). Section 1.2 "What was known" (line 95).** For measures with a lower bound for the density the question has been answered for all non-integer s; the section does not say so (the sheet N052 and the companion paper [Z] do).
*Old:* `and for $d-1<s<d$ \cite[Proposition~3.3]{JN19}. So for $d=3$ and $s>1$ it is open now only for`
*New:*
```latex
and for $d-1<s<d$ \cite[Proposition~3.3]{JN19}. If one assumes in addition that $\mu(B(x,r))\ge cr^s$ for $x\in\supp\mu$ and $r>0$, then it is positive for all non-integer $s\in(0,d)$: the truncated Riesz transforms are bounded \cite[Lemma~7.1]{JN18}, and a theorem of Vihtil\"a \cite[Theorem~5]{Vih96} excludes $\mu\ne0$. Without this assumption it is open now, for $d=3$ and $s>1$, only for
```

**3 (cosmetic). Theorem 3 (line 89).** F is defined almost everywhere; on G it has no values in general.
*Old:* `If $|F|$ attains its supremum over $\R^d$ at a point of $\R^d\setminus\supp\mu$,` *New:* `If $|F|$ attains its essential supremum over $\R^d$ at a point of $\R^d\setminus\supp\mu$,`

**4 (cosmetic). Remark 10.2 (line 458).** The first claim has no reason, the second one is not proved.
*Old:* `The strong maximum principle for $|F|$ fails, and there is no analogue of Theorem~\ref{thm:max}.`
*New:* `The strong maximum principle for $|F|$ fails for every $s<d-1$ by \cite[Theorem~B]{MP}, and we have no analogue of Theorem~\ref{thm:max}.`
(Theorem B gives C*(d,s) >= rho_{d-1}(s) > 1. So there are fields of continuous densities whose length has its maximum off the support without being constant.)

**5 (formal). The folder of the paper contains p1.tex to p10.tex.** They are fragments of an older draft; main.tex does not read them. The second line of p1.tex says "NOTHING IN THIS PAPER HAS PASSED THE CHECKS YET". Delete the ten files.

All replacements were built together: 11 pages, no undefined references, no overfull boxes.

## C. References and credits

| Source | Used for | Result |
|---|---|---|
| [JN19], arXiv:1507.08329 | Question 1.2(a), Section 2.3, Proposition 3.3 | opened; correct |
| [JN18], arXiv:1409.8556 | Corollary 7.2, Proposition 6.1 with the non-degeneracy property, Lemma 7.1, Section 8 | opened; correct; Lemma 2.1 and Section 3 are credited correctly |
| [JN14], arXiv:1307.1156 | resolvent identity (Lemma 9.2 there), balls that touch the support (Lemma 10.1 there) | opened; correct |
| [EN18], arXiv:1701.04500 | Conjecture 1.1, Section 1 (s = d-1), Section 2 (reduction) | opened; correct |
| [ENV14], arXiv:1109.2260 | maximum principle for d-1 < s < d | opened (Section 17); proved there for smooth densities, see optional item 1 |
| [PT15], arXiv:1502.01483 | 0 < s < 1, with boundedness on L^2 | opened; correct |
| [Tol26], arXiv:2607.16457 | Question 4.10 | opened; correct; journal data agree with arXiv |
| [Ser24], arXiv:2407.21194 | stress-energy tensor, Section 6.1 | opened; correct |
| [CI], [Z], [Flat], [MP] (same commit) | Theorem 1 and Lemma 2.2; Theorem 1; Theorem 1; Theorems B, E, F | opened; quoted correctly, hypotheses of Theorem E and Lemma 2.2 are satisfied in Section 10 |
| Chen-Liu-Liu, arXiv:2609.32179 | not cited | issue 1 |
| [Vih96], [NTV] | touching balls; T(1) theorem | not opened (access refused; book-length source); bibliographic data checked |

Bibliographic data of all journal references agree with Crossref. A short search on arXiv (30 December 2026) found no other work on non-integer s in (1,d-1) and no earlier result like Theorems 1 to 3. The claims of novelty in Remark 10.3 are justified as far as I can tell.

## D. The sheets N052 and N047 (same commit)

- Read: all sentences about this paper. N052: header, Theorem V, its outline, the statement for s = d-1, novelty and credit, the list of what is open, the list of papers. N047: header, item on 0 < s < 1, fourth Theorem with proof, what remains open, audit records, list of papers. All are correct and agree with the paper; the lists of open exponents agree with Section 1.2 (also d = 3, 4 <= d <= 11, d >= 12). Chen-Liu-Liu and Vihtila are cited on N052.
- After both audits, on both sheets. *Old:* `11~pp.; draft, paper audit pending)` *New:* `11~pp.; paper final, passed two independent paper audits)`.
- Not about this paper, but out of date at this commit on both sheets: `9~pp.; draft, paper audit pending)` for `reflectionless-near-integers`; its STATUS.md says FINAL (version 1.1, 9 pages).

## E. Optional improvements

1. Section 1.2: for d-1 < s < d the maximum principle is proved in [ENV14] for smooth densities; for continuous ones add "(for continuous densities see also \cite[Section~2]{MP})".
2. Remark 10.3: exact places in [JN14]: "\cite[Lemma~9.2]{JN14}" for the resolvent identity and "\cite[Lemma~10.1]{JN14}" for the balls that touch the support.
3. Proof of Lemma 7.1(b): the radius r_j has the same name as the function r_j = (1-|F_j|^2)/2 of Section 8; call the radius t_j.

## F. Notes

- Points 1 to 6 of STATUS.md ("points that a paper auditor should attack") were treated first. Lemma 5.1(i): the only place where all small scales are used; the identity <X.F> = 0 enters with the same constants c_N for K and for the averaged kernel, so they cancel. Lemma 8.2: the losses exp(C tau_j) and (Y_j+tau_j)^C are eps_j^{-o(1)} for every rate eta_j -> 0, because tau_j = 2+C_2 eta_j Y_j. Section 9(b): the second derivative of g_phi + c log|h| is a measure, so the sum is continuous and g has no mass on h = 0.
- Numerical checks (`n052_AUDIT_paper_below_2_code/`, one second): |K_rho(v)| <= |v|^{-s} and the bound C rho^2|v|^{-s-2} for d = 3, 4, 6 and four values of eps; |D^2 phi| <= phi.
- Formal points: first page and PDF author "Curated by Paata Ivanisvili"; acknowledgment sentence present; no other product names, no e-mail addresses; no undefined labels, no uncited entries; 11 pages, no overfull boxes.
