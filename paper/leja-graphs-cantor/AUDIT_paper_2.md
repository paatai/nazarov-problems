Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: paper/leja-graphs-cantor/main.tex, md5 12496bf448767ff1901c1f524d093f58 (commit 30a985a5f), and main.pdf, 30 pages; sheet N162, md5 1c8d9c47d98afe7827cef921ab504def. Auditor 2. Started 2026-12-30 04:29 PT, finished 2026-12-30 05:07 PT. Read from the last section to the first. The report of auditor 1 was not opened.

All theorems, propositions, corollaries and lemmas are true as printed, and the proofs are complete. No fatal and no major issue. In particular I derived Corollary 6 (Key Lemma) and all places that concern the curved edges myself (Section 4 below), and I tested them numerically; I found no gap. Paper: one minor issue (a missing credit) and one cosmetic issue. Sheet: one minor and two cosmetic issues, and two status lines that can be updated. All replacement texts are written out; each old text occurs exactly once, and paper and sheet compile with them (30 and 17 pages, no undefined references).

# N162, paper audit 2 of 2: "Polynomial Lebesgue constants for Leja points on plane graphs, smooth curves and Cantor sets"

## 1. Statements

| statement | verdict | what I did |
|---|---|---|
| Prop. 5.18 | VALID | V1 from e^x >= 1+x+min(x^2,abs x)/3; mean of V is 0; V2; far jumps q >= c rho; pi/alpha > 1 |
| Lemma 5.17, summation | VALID | balance for every m with 2^m t <= r_0; claim: steps, tails (also after re-entrances), attempts, disjoint good events; m+m_* <= N_y |
| Lemmas 5.14-5.16 | VALID | exit law with killing, (5.20)-(5.24), convexity, creeping nodes force y near x_i, T_{F_i} against T_{F_{i+1}}; arc length: Section 4 |
| Lemmas 5.12, 5.13 | VALID | crossings; the five cases cover everything, telescoping in (1) and (3), case (5) once for each vertex |
| Lemmas 5.9-5.11 | VALID | re-entrance = -G_U(z,infinity); density of e_z also at free ends (kappa = 1/2) |
| Lemma 5.8 | VALID | k_u from Lemma 5.3(c), J comparable to P~, sign (5.13), order eps, then rho_0 |
| Lemmas 5.6, 5.7 | VALID | Section 4; tested on a curved letter T |
| Lemmas 5.3-5.5 | VALID | Section 4; half-disc kernel derived again; (f) tested on an ellipse |
| Lemma 5.1, Prop. 5.2, Theorem 1 | VALID | faces, gaps in Omega_K; choice of delta, y', M'; exceptional nodes |
| Theorem 8, Theorem 3, Lemmas 4.14-4.16 | VALID | (4.8)-(4.10), induction with theta_1; Levy system; equilibrium potential; E T_b <= C |
| Lemmas 4.10-4.13 | VALID | the two small integrals have constants independent of s; martingale at the entrance time (bounded density) |
| Lemmas 4.6-4.9 | VALID | flux with exchange of A and its complement; L u_P = 1-eta_P; one jump estimate |
| Lemmas 4.1-4.5 | VALID | nested or disjoint fillings, Harnack chains, oscillation (C-1)/(C+1) |
| Theorem 7, Theorem 2, Lemmas 3.1-3.4 | VALID | (3.3) by t -> 1/t; h' in C^alpha at scale; sigma_h -> T_X; thin Jordan curves about arcs |
| Corollary 6 | VALID | Section 4; adversarial search |
| Prop. 2.6, Remark 2.7, Lemma 2.5, Theorem 4, Corollary 5, Lemmas 2.1-2.3 | VALID | constants C_0 = exp((1+log 3)/eps), packing (1+4C')^2, x_0 not on Gamma |
| Abstract, Sections 1.1-1.5 | VALID WITH FIX | issue 1 |

## 2. Issues of the paper (old text, new text)

**Issue 1. Minor (a missing credit).** Place: Section 1.4, line 120, and Section 2.6, line 320 (proof of Corollary 6).

Pouchol (arXiv:2607.01836v2, Section 3.1) gives the averaging argument of [AN] the following form: one builds a random vector of reference points that is an admissible chain almost surely, estimates "the cost of the kth term" E ln(|X_k-x_{k+1}|/|x_{k+1}|), and uses that E ln Q_tau(X) is an upper bound for ln I_tau. This is exactly the scheme of the proof of Corollary 6, and the notion of cost in Section 2.2. New here are the Markov process and the plane. The companion papers [PL] and [PS] name Pouchol for this; the present paper names him only for the exponents.

Old (1):
```latex
these are the reference points of \cite{AN}.
```
New (1):
```latex
these are the reference points of \cite{AN}. The probabilistic form of the averaging argument in \cite{AN}, with random reference points and the expected cost of a node, is due to Pouchol \cite[Section~3.1]{Po}.
```
Old (2):
```latex
We define $S\subset\{1,\dots,q-1\}$ and the sets $F_i$ as in the proof of Theorem~\ref{t:H}, for $N=q$, $y=x_0$ and $M=x_q$.
```
New (2):
```latex
We follow the probabilistic form of the argument in \cite{AN} that is due to Pouchol \cite[Section~3.1]{Po}. We define $S\subset\{1,\dots,q-1\}$ and the sets $F_i$ as in the proof of Theorem~\ref{t:H}, for $N=q$, $y=x_0$ and $M=x_q$.
```

**Issue 2. Cosmetic.** Section 2.6, line 310: in [AN, Lemma 2] the lower bound is not assumed for j = q ("we require no separation for x_q"), as in Corollary 6.

Old:
```latex
Their Key Lemma is a bound for $I_\tau$ by a power of $D/\Delta$, where $\Delta\le\abs{x_j-x_0}\le D$ for the points on the real line.
```
New:
```latex
Their Key Lemma is a bound for $I_\tau$ by a power of $D/\Delta$ for points on the real line with $\abs{x_j-x_0}\le D$ for $1\le j\le q$ and $\abs{x_j-x_0}\ge\Delta$ for $1\le j<q$.
```

## 3. The sheet N162

Result (it:hit), the outline of its proof, "Still open", the credits and the record of the checks agree with the paper and are correct, with these exceptions.

**Issue S1. Minor (a hypothesis is missing).** Head of the sheet, line 33. The theorem assumes a Hoelder continuous Green function (true for uniformly perfect K). For arbitrary K with outer boundary in a union of segments nothing is proved.

Old:
```latex
(\ref{it:hit})~polynomial growth of $\Lambda_n$ also for all sets whose outer boundary lies in a finite union of line segments,
```
New:
```latex
(\ref{it:hit})~polynomial growth of $\Lambda_n$ also for all uniformly perfect sets whose outer boundary lies in a finite union of line segments,
```

**Issue S2. Cosmetic.** Outline, "Reduction", line 361. The inequality for log||w_n|| needs the normalization (the term log||w_1|| is dropped).

Old: `\emph{Reduction.} Let $\Gamma=K$ in (3),`

New: `\emph{Reduction.} By a dilation we may assume that $\operatorname{diam}(K\cup\Gamma)\le1$. Let $\Gamma=K$ in (3),`

**Issue S3. Cosmetic (the same as issue 1).** Credit for (it:hit), line 386.

Old: `\emph{Credit.} The estimates for the heat kernels are from \cite{CK,BGHH}.`

New: `\emph{Credit.} Random reference points and the expected cost of a node were introduced on the line by Pouchol \cite[Section~3.1]{Po}, as a probabilistic form of the argument in \cite{AN}. The estimates for the heat kernels are from \cite{CK,BGHH}.`

*For the merger.* Statement (i) (curved edges, "hostile audit only") and statement (ii) (Key Lemma, "not independently checked") have now been derived again by me; if auditor 1 agrees, the warnings at (i), (ii), in "Still open" and in the notes on Problems 10.2 and 10.3 can be replaced by "checked in two paper audits; no blind reconstruction".


## 4. Own derivations of the points with only one earlier check

**4.1. Corollary 6.** Let D = 1, F_q = {x_q}, and for i = q-1, ..., 1 let F_i = F_{i+1} + {x_i} if c_i := E f_{x_i}(Z(T_{F_{i+1}})) - f_{x_i}(x_0) > 0, otherwise F_i = F_{i+1}; Z starts at x_0; S = set of the added i; R_j := Z(T_{F_{j+1}}), 0 <= j < q.
1. T_{F_i} = min(T_{F_{i+1}}, T_{x_i}) for i in S. So R_{i-1} is R_i or x_i, and R_{q-1} = x_q. For every path, R is constant on blocks [n_l, n_{l+1}) with the value x_{n_{l+1}}: an admissible chain with m <= 1+|S|.
2. Its value is tau^{-m} prod_{0<=j<q} |R_j-x_j| / prod_{1<=j<=q} |x_0-x_j|. I_tau is at most this for every path. Taking logarithms and means, log I_tau <= l(1+|S|) + E log(|R_0-x_0|/|x_q-x_0|) + sum_{1<=j<q} c_j. All means are finite, because R_j lies in the finite set F_{j+1}, which does not contain x_j.
3. c_j <= 0 off S. For j in S, (2.5) gives t_j < C_0 r_j, and (2.6) gives c_j <= C_0 + log^+(r_j/t_j). Lemma 2.3 applies with min_S t_j >= Delta: the only point that may be closer to x_0 than Delta is x_q, and q is not in S. No separation of the x_j from each other is used: if x_k is in F_{i+1}, then |x_i-x_k| >= r_i by definition.
4. First factor: at most log(1/Delta) if h = |x_q-x_0| >= Delta. Let h < Delta. Then x_q is the nearest point. Take X in Gamma with 0 < |X-x_0| <= h/2 (no isolated points). X is not in F_1, h/2 <= dist(X,F_1) <= 3h/2, and (2.6) for (F_1, X, x_0) gives E log|R_0-X| <= log(3h/2)+C_0; |R_0-x_0| <= |R_0-X|+h/2 <= 2|R_0-X|. So the mean is at most log 3 + C_0.
5. Sum: C(1+l) log(e/Delta). Degenerate cases checked: q = 1 (I_tau = 1/tau), D = Delta, clusters of points, x_q very close to x_0.

**4.2. Curved edges.**
- *Lemma 5.4.* For gamma(t) = t e^{i th}(1+O(t)) and u = t^k (k = pi/alpha) the derivative of gamma^k with respect to u is (gamma/t)^{k-1} gamma' =: E(t), Lipschitz in t, E(0) = e^{ik th}; as a function of u it is Hoelder with the exponent min(1,1/k). The two sides have the directions e^{ik th} and e^{ik(th+alpha)} = -e^{ik th}, so together they are a C^{1,beta} arc through 0. The arguments in W have a total variation alpha+O(r_0) < 2 alpha, so w^k is injective, also for alpha = 2 pi. Kellogg-Warschawski near an interior point of a C^{1,beta} boundary arc gives |phi'| comparable to 1, and the chain rule gives (5.3). Only C^2 is used.
- *Lemma 5.5(b).* After scaling by 1/r the derivatives of the arc of order k are O(r^{k-1}). u = 0 on a C^{3,beta} arc, so u is C^{3,beta} up to the arc, and d_n u = <grad u, n> has two derivatives along the arc, bounded by C sup u / r^{k+1}; Hopf and Harnack give d_n u(z) >= c sup u / r.
- *Lemma 5.5(f).* For the boundary function h of a map onto a half-plane, h'(s)h'(t)/(h(s)-h(t))^2 = (s-t)^{-2} + S_h/6 + o(1) (Schwarzian), so there is no term c/(s-t); size d^{-2} by scaling. The rest of D contributes products of two normal derivatives, each at most C/d. |z-w|^2 = (s-t)^2 (1 - K^2 (s-t)^2/12 + ...), so (s-t)^{-2} = |z-w|^{-2}+O(1). The principal value does not depend on the C^{1,alpha} coordinate.
- *Formula (5.5).* N(s,t) = log|int_0^1 gamma'(t+v(s-t))dv| is C^3 and finite, since gamma is injective and |gamma'| = 1; q_z(gamma(s_z+t)) = t^{-2} - N_ss.
- *Lemma 5.7.* (5.8): differentiate int log|X-gamma(s)| dmu(X) = log cap twice in s; the part of mu away from z gives -int chi_z q_z dmu, the part near z gives L. (5.9): the same for omega_{w'}, then the normal derivatives in w'; those of q_z cancel. L on 1, t, t^2 e(t): m_0/d, 0, -int(1-chi)e. So L[phi] = m_0 phi(0)/d + O(c_* d sup|phi''| + c_* d sup|phi|). With Lemma 5.5(b) for mu' and for P(w,.) this gives a_z between 1/(2c_*^2) and 5/c_*^2 and |A_0[chi_z q_z](w)| <= C P(w,z)/d. The behaviour of psi_z(w) at the vertices enters only through P(w,z), and this is why (d) holds up to V. (c): R_z + a_z/d^2 >= a_z chi_z/(2d^2) >= 0, with value 0 near z.
- *Section 5.7.* In arc length log|gamma(s+w)-gamma(s)| = log|w| + O(w^2), and the diffusion eps d(z) f'' (second derivative in arc length) has no drift. So exit probabilities from I are those of the line, up to killing with probability C(w+xi)(g-w)/d^2, and (5.20) follows with an error C c_3. Lemma 5.14 then needs only (5.20), and (5.22) needs Lemma 5.5(b).

## 5. Own computations (n162_AUDIT_paper_gc_2_code/)

| program | what | result |
|---|---|---|
| curved_T.py | Lemma 5.7 on a letter T with three circular arcs (explicit exterior map, Moebius image), all quantities from their definitions | d(z) = 0.05 ... 0.001, z on each edge: a_z c_*^2 = 1.8 in [0.5,5]; psi_z > 0 near z; sup over w of abs(psi_z) d/P = 40 ... 50, independent of d |
| curved_T_identity.py | Lemma 5.7(b) by double quadrature, 36 pairs (z,X) | relative errors 1e-4, at most 3e-3; (R_z-q_z)(X) <= 0 |
| ellipse_kernel.py | Lemma 5.5(f), non-constant curvature, both conformal maps | difference bounded, the same limit from both sides |
| key_lemma_adversary.py | Corollary 6: local search for large I_tau over points and order, D/Delta = 1000, q up to 96 | log I_tau saturates: at most 4.0 (tau = 1) and 11.1 (tau = 1/2) on ellipse, two circles, C^{1,1/2} curve, Cantor set; grows with q on the disc (7.9 and 20.2) |
| cantor_powers.py, cantor_levels.py, cantor_common_piece.py | Section 4 on exact finite models (conducting discs, up to 1024) | J_1 > 0; L^{1+s} f_X = k_X off X up to 1e-9; J > 0 for small s; constants saturate with the level |

They support the statements; no proof depends on them. My first model of a Cantor set (point charges) and the first version of the ellipse program were wrong and were replaced.

## 6. References and formal points

[AN] (3.1), Lemma 2, quotation: exact. [BGHH] Cor. 2.13(c): exact (every beta > 0, compact spaces, joint continuity). [CK] Theorem 1.1, [MM] Theorem 3, [BGPW] Theorem 3.1: exact. [Po] v2: issue 1. [PC] Problems 10.2, 10.3, [PL] Theorems 1, 2, [PS] Theorem 1, open question (a), re-entrant corners: described correctly; for two *nested* circles Problem 10.2 stays open, as the text implies. Bibliographic data: Crossref, correct; [CT], [DS], [FOT], [GM], [PomB], [Pom] not opened. No competing result found (one search). First page and pdfauthor, acknowledgments sentence, no other company or product names, no e-mail addresses, all labels and citations defined, 30 pages; my build gives the same text as main.pdf.

## 7. Optional improvements

1. *Theorem 1.* Edges of class C^{3,beta}, beta > 0, are enough: C^4 is used only in Lemma 5.5(b) (d_n u with two derivatives), in (f) (h in C^3) and for N in C^2.
2. *Lemma 4.10.* s can be very small: in the finite models J > 0 holds for s < 0.578 (middle thirds), 0.49, 0.14 (four corners, ratios 0.1, 0.2), and only for s of about 0.01 for the ratio 0.3. A remark would show that "s small" is not a technicality.
3. *Proposition 5.2.* "a strong Markov process Z on Gamma": better "with values in Gamma", since the state space is Gamma_delta.
4. *Section 1.3.* Say that Problem 10.2 of [PC] stays open for two nested circles.

## Log
- 04:29 PT: rules read before, checkout, STATUS.md read.
- 04:37 PT, Section 5 (graphs), from 5.9 back to 5.1, first derivation: Prop. 5.18 (V1, V2, far jumps, contradiction since pi/alpha > 1); Lemma 5.17 (regions, balance, claim, attempts); Lemmas 5.14-5.16 (excursions, arc length: log|w-X| = log|w| + O(w^2), T_{F_i} against T_{F_{i+1}}); Lemmas 5.12, 5.13 (all five cases, telescoping); Lemmas 5.9-5.11; Lemma 5.8 (k_u, J, sign); Lemmas 5.6, 5.7 (identities (id1), (id2), (Lest), a_z, signs); Lemmas 5.3-5.5 (curved sector: w^kappa turns C^2 rays into a C^{1,beta} arc; half-disc kernel; Schwarzian term O(d^-2)); Lemma 5.1, Prop. 5.2 => Theorem 1. No error found so far; second pass on the curved points still to come.
- 04:39 PT, Section 4 (Cantor sets), from Theorem 8 back to Lemma 4.1: (4.8)-(4.10) and the induction; Lemma 4.14 (Levy system, equilibrium potential, E T_b <= C); Lemmas 4.12, 4.13; Lemma 4.10 (constants of the two small terms do not depend on s, s <= beta/2); Lemma 4.7; Lemmas 4.8, 4.9; Lemma 4.6 (flux, exchange of A and K\A); Lemmas 4.4, 4.5; Lemmas 4.1-4.3: correct. To do: [BGHH, Cor. 2.13(c)] in the source.
- 04:41 PT, Section 3 (curves) and reduction of Theorem 2: (line) by t -> 1/t, h' estimate, odd terms, (c) with e^x-1 <= x+x^2(1+e^x), Lemma 3.3 (hitting), Lemma 3.4 (martingale), (2.8): correct. Section 2: Corollary 6 (own derivation: rho_{i-1} is rho_i or x_i; the path defines n_1<...<n_m; expectation = sum of the costs; case h < Delta with an auxiliary X), Remark 2.7, Prop. 2.6, Lemma 2.5 (x_0 not on Gamma lies in a bounded component), Theorem 4, Lemmas 2.1-2.3: correct.
- 04:43 PT, sources: [AN] arXiv 2111.04607: (3.1) is (2.10) of the paper, and Lemma 2 is quoted correctly; no separation of x_q in Lemma 2, as in Corollary 6. [BGHH] Cor. 2.13(c): exact, any beta > 0, compact case, joint continuity. [PC] Problems 10.2 (two disjoint circles, also nested ones), 10.3 (analytic curve or arc): the text says correctly "two circles that lie outside each other". [PL] Theorems 1, 2, [PS] Theorem 1, open question (a), section on re-entrant corners: described correctly.
- 04:50 PT, computation: curved letter T (three circular arcs): Lemma 5.7(a), (c), (d) with constants independent of d (d = 0.05 ... 0.001); identity (b).
- 04:58 PT: paper builds (30 pages, no undefined references, same text as main.pdf). Adversarial search for Corollary 6 (key_lemma_adversary.py): maximum of log I_tau saturates in q on ellipse, two circles, C^{1,1/2} curve, Cantor set; grows on the disc. Sheet read (diff of the commit).
- 05:02 PT, computation: exact finite models of Cantor sets (conducting discs, multipoles): J_1 > 0, L^{1+s} f_X = k_X off X up to 1e-9, k > 0, J > 0 for small s; constants saturate with the level (middle thirds: s < 0.578; ratio 0.1: s < 0.49; 0.2: s < 0.14; 0.3: s about 0.01, J_1 rho^2 up to about 1e4).
- 05:07 PT: Section 2 of the sheet, credits ([Po] v2, Section 3.1), ellipse test; replacement texts compiled; report finished.
