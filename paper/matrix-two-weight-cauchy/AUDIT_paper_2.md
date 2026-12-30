Curated by Paata Ivanisvili

# N013, paper matrix-two-weight-cauchy ("A two-weight theorem for the Cauchy transform with matrix measures, and commutators of finite rank"): paper audit 2 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 6 minor, 3 cosmetic. Finished 2026-12-29 23:43 PT.
Read: main.tex, md5 f0b8bfeeb7510e6a809d64aba66c24d4; sheet problem.tex, md5 29615109a7a45318fd9c83dbb06c8975 (both in EX/integration/n013/).
Started 2026-12-29 22:52 PT. Not read: the report of paper auditor 1.

## Result

main.tex md5 f0b8bfeeb7510e6a809d64aba66c24d4 (1131 lines), main.pdf md5 f243d63c4632ab5b5b1188d3178bd041 (23 pages), problem.tex md5 29615109a7a45318fd9c83dbb06c8975.
All proofs were read line by line, and the explicit constants, exponents and index ranges were recomputed (details: Part B). The report of the other auditor was not opened. The records in the target
folder were opened only after my own reading; their points (a)-(f) are covered below.

### Decisions on the two statements that only the writer had read

1. **Tests on indicators times constant vectors (Theorem 1.1, and through it Theorem 1.2): VALID.** The estimate that I could not find in my blind attempt (A.5) is
   Lemma 6.2: only the ancestors of one arc Q occur, the second moment of w is taken about the centre of Q, and Hardy's inequality with matrix weights finishes. It is correct,
   and so are the two other new points: Lemma 5.1 (ii) under the weak hypothesis N_Q <= K M_Q, and Lemma 9.1 (comparison of M_P with the true Poisson average).
2. **Theorem 1.4 (with Proposition 11.1): VALID.** My blind attempt (A.3, A.4) had given another proof with the same mechanism. The only external input is (11.1). I read the published
   proof of Goldberg (3 pages) and checked it: (11.1) holds as stated, with m = r-1.

### Statements

| Statement | Decision | Remark |
|---|---|---|
| Theorem 1.1 (two-weight theorem, constant tests) | VALID | Sections 3-9; powers r^3 and r^{5/2} confirmed |
| Theorem 1.2 (commutators of finite rank) | VALID | Section 2, Remark 9.2, Prop. 1.3; r^{11/2} = r^3 r^2 r^{1/2} confirmed |
| Proposition 1.3 (A_2 from tests) | VALID | Section 10 |
| Theorem 1.4 (i), (ii) | VALID | Section 11; also the version for polynomials of a fixed degree |
| Lemma 2.1 | VALID | |
| Lemmas 3.1-3.4 | VALID | |
| Lemma 4.1, Proposition 4.2, Lemma 4.3 | VALID | Prop. 4.2: Sections 4-8 |
| Lemmas 5.1, 5.2 | VALID | |
| Lemma 6.1 (Hardy), Lemma 6.2 (chain) | VALID | Lemma 6.1 also follows from Chen, Prop. 5.2, with better constants |
| Lemma 7.1 (transport) | VALID | identities (8.6), (8.7) also confirmed numerically |
| Lemma 9.1, Remarks 9.2, 9.3 | VALID | |
| Proposition 11.1 | VALID | (11.1) verified at the source |
| Section 12.1, 12.2, 12.4 | VALID | the citations agree with the abstracts |
| Section 12.3 | remark without proof | not used anywhere; see optional improvement O3 |
| Quotations, bibliography (24 items) | VALID WITH FIX | all 18 DOIs and 13 arXiv numbers compared, and one zbMATH record; issues 1-5 |

### Issues

Fatal: none. Major: none. Minor: 1-6. Cosmetic: 7-9. The replacements were not compiled (no TeX on this machine).

**1 (minor, credit; line 153, Section 1.5).** The list of what is taken from [LSVW] is incomplete. For scalar measures, Section 3 of arXiv:2612.32079 also contains the sums M_Q
with their recursion (there m_Q, "m_C = sigma(C) + 2^{-2n} m_P"), the second tail estimate (their (3.10), for e_{S,Q}, which is b_{S,Q} here), and the estimate of the vectors V_{j,i}
of Section 8.1 (their Section 3.2). Also, their differences annihilate polynomials of degree at most n in R^n, so "degree at most one" is right only in dimension one.
Replace "We take the following from the paper ... the first tail estimate in Lemma~\ref{lem:tails}." by
```latex
We take the following from Section~3 of the paper of Li, Shen, Volberg and Wick \cite{LSVW}: the projections $\mathsf D[Q]$ and the operators $a_{P,Q}$ and $b_{S,Q}$ of Section~\ref{sec:main} (our $b_{S,Q}$ is denoted by $e_{S,Q}$ there), the way in which the sum over the large arcs is split and rearranged by means of $a_{P,Q}$, including the estimate of the vectors $V_{j,i}$ in Section~\ref{sec:proofmain}, the scalar form of the sums $M_Q$ below and of their recursion, and the scalar forms of both tail estimates in Lemma~\ref{lem:tails}.
```
and "In that paper the differences annihilate all polynomials of degree at most one, as" by
```latex
In dimension one the differences in that paper annihilate all polynomials of degree at most one, as
```

**2 (minor, credit; line 155).** Replace "In the scalar case one separates the arcs" by
```latex
In the scalar case Li, Shen, Volberg and Wick \cite{LSVW} separate the arcs
```

**3 (minor, novelty; last sentence of line 148).** "We know of no earlier two-weight theorem ... of size $r\ge2$." is too strong: sufficient conditions for two different matrix weights are known. Replace this sentence by
```latex
Sufficient conditions for the boundedness of the Hilbert transform, and of more general singular integrals, between $L^2$ spaces with two different matrix weights were given by Kerr \cite{Ke09} and by Cruz-Uribe, Isralowitz and Moen \cite{CIM18}. We know of no earlier characterization of the boundedness of the Hilbert or Cauchy transform for two matrix measures of size $r\ge2$.
```
and add to the bibliography
```latex
\bibitem{CIM18} D.~Cruz-Uribe, J.~Isralowitz and K.~Moen, \emph{Two weight bump conditions for matrix weights}, Integral Equations Operator Theory \textbf{90} (2018), no.~3, Paper No.~36; DOI 10.1007/s00020-018-2455-5; arXiv:1710.03397.
\bibitem{Ke09} R.~Kerr, \emph{Martingale transforms, the dyadic shift and the Hilbert transform: a sufficient condition for boundedness between matrix weighted spaces}, preprint (2009), arXiv:0906.4028.
```

**4 (minor, credit; lines 87 and 146).** The joint Poisson A_2 condition for two matrix measures, in the same form, and its derivation from uniform bounds of Cauchy transforms are in
Liaw-Treil, Section 6.2, (6.3) and Theorem 6.7. Line 87: replace "is the joint Poisson $A_2$ condition for matrix measures." by
```latex
is the joint Poisson $A_2$ condition for matrix measures; see Liaw and Treil \cite[Section~6.2]{LT20}.
```
Line 146: replace "see for example Liaw and Treil \cite{LT20}." by
```latex
see for example Liaw and Treil \cite{LT20}, who derive the joint Poisson $A_2$ condition for the spectral measures of a self-adjoint operator and of its perturbation of finite rank from uniform bounds of regularized Cauchy transforms.
```
**5 (minor, quotation; end of line 62).** The words are verbatim in the archived preprint (Section 7, p. 29), including the misprint "critirea"; the reference is to the journal version,
which I could not open. In print the misprint looks like an error of the present paper. Replace "and that ``it leads again to two-weight Hilbert transform and to the critirea of its boundedness''." by
```latex
and that it leads again to the two-weight Hilbert transform and to criteria for its boundedness (we quote the preprint version of the paper).
```

**6 (minor; line 139).** "The tests are necessary" is said for infinite rank, but Section 2 treats finite r only. Replace "the tests are necessary, but not sufficient." by
```latex
the tests are necessary (the argument in Section~\ref{sec:red} works with obvious changes for Hilbert--Schmidt operators $A$ and $B$ on $\ell^2$), but not sufficient.
```

**7 (cosmetic; line 148).** The upper bound of order log r is older (Goldberg credits it to Katz and to [NTV97]). Replace "the exact growth $\log r$ is due to Goldberg" by
```latex
the lower bound $c\log r$, which has the right order (see \cite{Go} for the upper bound), is due to Goldberg
```

**8 (cosmetic; line 1000).** z = 0 is the case t = 1. Replace "for all $z\ne0$, and by continuity also for $z=0$." by
```latex
for all $z$ with $|z|<1$.
```

**9 (cosmetic; proof of Lemma 6.2, main term).** The letter m ("let $m=N-1-n$") is already the number of generations in Section 4.2 and the least norm in Theorem 1.2; use $N'$ in this
paragraph (m occurs there also in F'_m, in the two sums up to m, and in "0 <= i < m"). The macro \rank and the environment corollary are not used.

### Optional improvements

**O1 (better power of r: r^4 instead of r^{11/2}).** (6.5) bounds the trace tr(V_k W_k), but Lemma 6.1 uses only the norm. Chen's Proposition 5.2 is in fact ||H|| <= 2 tau with
tau = sup_t tr (B(t)^{1/2}C(t)B(t)^{1/2})^{1/2}; I checked its proof (one page). It gives, for matrices as in Lemma 6.1,
```latex
\tr(W_kV_k)\le1\quad(0\le k\le m)\qquad\Longrightarrow\qquad\sum_{k=0}^m\ip{w_kx_k}{x_k}\le4d\sum_{k=0}^m|h_k|^2 .
```
Proof: on [0,2m+2) let, for j = 0,...,m and k = m-j, A = Z_k^{1/2}, g = h_k, V = 0 on [2j,2j+1) and A = 0, V = w_k^{1/2} on [2j+1,2j+2). Then ||Hg||^2 is the left side, and
B(t) <= V_k, C(t) <= W_k on [2j,2j+2), so tau^2 <= d max_k tr(V_k W_k) <= d. With this lemma d^4 A_0^2 becomes d A_0^2 in Lemma 6.2, d^2 A_0 becomes d^{1/2} A_0 in Prop. 4.2 and in (8.2), (8.4),
r^2 A_0 becomes r^{1/2} A_0 in (9.3) and in Remark 9.2, and the results become
||T_rho|| <= C r^3 (r A + t_rho + t_rho^*) and m <= C r^4 sup_rho (t_rho + t_rho^*). (Numerical control of the lemma: hardy_trace.py, ratio at most 1.81.)

**O2 (Section 11 without an external theorem).** In (11.1) one can take Goldberg's example explicitly: m = r-1, r_j(x) = (-1)^{floor(2^j x)}, f = r^{-1/2} sum_{j<=m} r_j e_j,
phi_I = sum_{j<=i} (i+1-j)^{-1} r_j(I) e_j and A_I = c|I| phi_I phi_I^* for |I| = 2^{-i}. Then <A_I f_I, f_I> = c|I| H_{i+1}^2 / r with H_i = 1+1/2+...+1/i, and the Carleson condition is Hilbert's
inequality. This takes about six lines.

**O3 (Section 12.3).** Add "This remark is not used in the paper."  **O4 (Section 12.2).** One can add that, by Theorem 1.1, the testing constants in the examples of [DKPTV] are at least c A^3 for large A (after transfer to the circle).
**O5.** arXiv:2612.37913 (Li, Sawyer, Shen, Wick, 22 December 2026; quadratic tests, scalar measures) could be named next to [LSVW].

### Sheet problem.tex

No error found in Part D as a statement of the earlier version. To be updated after the audits: line 48 and Part D (constant vectors suffice), line 52, comment (3) last sentence, comment (5) (the paper
does not contain "the second proof" but a third one, with constant vectors), Open (a) (for trace class K the tests are not sufficient) and (a') (answered: yes), line 377.
Issues 3 and 4 also concern the paragraph "Known and new" of Part D.

### Not checked

The LaTeX source was not compiled. The journal version of [NV02], [NPTV], [CS79], [Ro69], [LS83], [Ka05], [Ka15] and the texts of [LSSUT], [L], [Hy], [TV97], [DPTV], [DKPTV] beyond the abstracts were not read;
no proof in the paper depends on them.

## Part A. Blind attempt (written before reading Section 11 and the proof of the main estimate)

Read before the attempt: STATUS.md, abstract, Sections 1.1-1.3 (definitions and statements only).

### A.1 Theorem 1.4, reduction (own)
Rank one atoms: sigma = sum_j delta_{zeta_j} a_j a_j^*, w = sum_k delta_{xi_k} b_k b_k^* (disjoint finite supports). L^2(sigma) = l^2 by x_j = <f(zeta_j),a_j>, and for rho -> 1
T becomes the matrix M_{kj} = <a_j,b_k>/(xi_k-zeta_j). A test 1_I e gives the vectors x_j = <e,a_j>, zeta_j in I.
Put all points on one side of 1, at distances d_1 >> d'_1 >> d_2 >> d'_2 >> ... (zeta_j at d_j, xi_k at d'_k), a_j = d_j alpha_j, b_k = beta_k. Then
M_{kj} -> -<alpha_j,beta_k> for j <= k and -> 0 for j > k: T is the triangular truncation of the Gram matrix (<alpha_j,beta_k>).
If the alpha_j are independent, the tests see every x, so they see the whole norm. So one needs more points than the rank, or a different use of the weights d_j.

### A.2 Theorem 1.4, blocking atoms (own)
*Tests for T.* Let alpha_j = e_j (j = 1..r). Between the atoms j and j+1 insert sigma-atoms in all directions e_i at distances D, d_j >> D >> d_{j+1}, with amplitude sqrt(D d_{j+1}). Their columns in M are
negligible (amplitude/D -> 0), but they dominate all later values x_l = d_l<e,e_l>. So a test 1_I e sees only one column of M at a time: harmless.
*A_2 condition.* It becomes: (A) all lower left blocks {k >= k_0} x {s <= k_0} of M have norm <= C.
*Tests for T^*.* In the same way w-atoms in the directions e_i, i > k, can be inserted near the k-th place. Then only e in span(e_1..e_{k_1}) matter for I = [k_1,k_2], and the condition is
(B) |M_I^* y| <= C|y| for all y in the range of the block I x [1,k_1]. (M_I: the part of M on I x I.)
So Theorem 1.4 (i) follows if there is a lower triangular r x r matrix M with (A), (B) and |M| >= c log r.
*First example.* M = sum_Q u_Q (x) v_Q over dyadic intervals Q of {1..r}, v_Q = normalized indicator of the left half, u_Q orthonormal functions on the right halves (Haar type). (A) holds (geometric decay along the chain of k_0),
(B) is plausible because u_Q is orthogonal to the u_{Q'} with Q' inside Q_+. The norm is that of sum c_Q v_Q, about sqrt(log r). This gives growth sqrt(log r), not yet log r.

### A.3 Theorem 1.4 (i), blind proof (own, modulo one quoted theorem)
*Quoted (E):* (Nazarov-Pisier-Treil-Volberg 2002) there are rank one matrices A_J = beta_J beta_J^* >= 0 of size r on a finite dyadic tree with sum_{J in I} A_J <= |I| Id for all I, such that
sum_J |<<f>_J,beta_J>|^2 <= C||f||^2 needs C >= c(log r)^2.
*Geometry.* Leaves = points zeta, sigma = (1/N) Id on each leaf. Realize the tree on the circle so that a node J has a region of diameter << D_J << distance to the other nodes of its generation, with super-exponential decay of D_J down the tree.
Put one w-atom xi_J at distance D_J from the region of J, w({xi_J}) = b_J b_J^*, b_J = D_J beta_J/|J|. Then T f(xi_J) paired with b_J is <<f>_J,beta_J>(1+o(1)) + o(1)||f||: the limit of T is the embedding operator of (E). Norm >= c log r.
*Tests for T.* By the Carleson condition: nodes inside the arc give sum <= |I||e|^2, ancestors give sum (|I|/|J|)^2 |J| |e|^2 <= 2|I||e|^2.
*Tests for T^*.* Add at every node J w-atoms gamma e_i (i = 1..r) at a distance between D_J and the D of the children, D_child/|child| << gamma << D'_J/|J|: their rows in T are negligible, but they dominate ||1_I e||_w for all deeper nodes.
So in 1_I e only maximal nodes J_i in I matter; they are disjoint and |beta_J|^2 <= |J| gives the bound 1.
*A_2.* sigma is scalar, so A^2 = sup ||P_z sigma|| ||P_z w||; at scale delta near J: (|J|/delta)(D_J^2 |beta_J|^2/|J|^2)/delta <= 1 for delta >= D_J, ancestors give sum |J|/|J'| <= 2.
*rho < 1.* The kernel 1/(xi-rho zeta) multiplies the row of J by a factor of modulus <= C; the tests stay bounded uniformly in rho. Normalize by a constant: (i) holds.
### A.4 Theorem 1.4 (ii), blind proof
Direct sum of examples with r_n -> infinity on orthogonal blocks. Tests split orthogonally, so they are uniformly bounded; the norm is >= c log r_n for all n. Replacing (sigma_n,w_n) by (s sigma_n, w_n/s) changes nothing;
since tr w_n can be made as small as we like (it is a sum of D_J^2-terms), the traces can be made summable: A, B are Hilbert-Schmidt. By the lemma "X exists iff sup_rho ||T_rho|| < infinity" there is no X. So (ii) holds.
**Blind verdict on Theorem 1.4: true.** Compare later with Section 11.

### A.5 Tests on constants (Theorem 1.1 and, through it, Theorem 1.2), blind attempt
1. *Algebra of the kernel.* rho zeta/(xi-rho zeta) = -1 + xi/(xi-rho zeta), so rho T(1_I zeta e) = xi T(1_I e) - sigma(I)e. Hence for c in I, |I| >= 1-rho, on 3I:
 ||1_{3I} T(1_I(zeta-c)e)||_w <= C|I|(t+A)||1_I e||_sigma, because <w(3I)sigma(I)e,sigma(I)e> <= CA^2|I|^2<sigma(I)e,e>. So T is controlled on 1_I times polynomials in terms of the separate coefficients.
2. *Why this is not enough.* For p = e_0+e_1(zeta-c)/|I| the norm ||1_I p||_sigma can be much smaller than ||1_I e_0||_sigma+||1_I e_1||_sigma (sigma concentrated near a zero of p; for matrices this happens in some directions only).
 So tests on constants do not give the tests on degree one polynomials by algebra alone; for r = 1 this is exactly the depth of the Lacey-Sawyer-Shen-Uriarte-Tuero theorem.

3. *Positivity.* For c, zeta on T: 1/(c-zeta)^2 = -(c zeta)^{-1}/|c-zeta|^2. So the derivative of T f at c_S is, up to unimodular factors, a positive (Poisson type) average of sigma f' with f' = conj(zeta) f.
4. *Strategy obtained.* g = sum_S g_S (martingale differences for w), F_S = the martingale of f stopped at scale ~|S|, constant = <f>_R on the arc R around S. Put Pi_S = int d sigma |S|/(|S|^2+|zeta-c_S|^2) (matrix) and
 e_S = Pi_S^{-1} int d sigma F_S |S|/(...): the average of f with respect to a matrix of Poisson type. Then <T F_S,g_S> = <T(1)e_S,g_S> + <T(1_R(<f>_R-e_S)),g_S> + <T(1_{R^c}(F_S-e_S)),g_S>, and in the last term the first order part vanishes by the choice of e_S.
 (i) Last term: second order remainder, controlled by A_2 with decay 2^{-k} over the distance 2^k|S|.
 (ii) Middle term: tests on constant vectors, if sum_S ||1_R(<f>_R-e_S)||_sigma^2 <= C_r||f||^2. With sigma(R) <= C|S|Pi_S, 2^{-2k}sigma(R^(k)) <= C|S|Pi_S one gets, over the 2^k arcs R in R^(k), a sum of traces <= r 2^{-k}: summable.
 (iii) First term: matrix Carleson embedding for the averages e_S. The Carleson condition holds with |I|Pi_I instead of sigma(I) (tests for 1_I e, A_2 for the rest), because Pi_I sees the tails. This is where constants cost powers of r.
5. *Not done (blind):* the embedding theorem in (iii) (the measure |I|Pi_I is not additive: a "transport" between scales is needed), good/bad arcs, rho < 1, the exact power of r.
**Blind verdict on Theorems 1.1 and 1.2 (tests on constants): plausible, with a complete strategy; three estimates open.** Part A was written between 22:52 and 23:19 PT.


## Part B. Reading of the text (notes section by section)

**Section 2.** Lemma 2.1 and the deduction of the commutator theorem: VALID. Re-derived: X_rho = B T_rho A^*, X_rho = -X+(1-rho)sum rho^{k-1}a_k, V_2X-XV_1, A <= 2m, U_2X_rho = K+rho X_rho U_1, weak limits, invariance under R.
The step from r^{5/2}A to r^2*sqrt(tr) is correct if Remark rem:trace holds (to be checked).
**Section 3.** VALID: Lemma 3.1, (3.1)-(3.6), Lemma 3.2 (A_0), Lemma 3.3 (28, 56 recomputed), Lemma 3.4 (Bernstein, 2n^2 b).
**Section 4.** Lemma 4.1, setting, (4.9), Lemma 4.3: VALID. Checked: exponent |J||P|/t^3 = 8|P|^{-1}(|J|/|P|)^{5/8}, chain sum over W (2^l arcs, factor 2^{-l/2}), exponent 2-4gamma-2gamma = 5/4 >= 1 in (ii), use of (4.6) for P = S.
**Section 5, Lemma 5.1.** VALID. Re-derived (5.2)-(5.8), the case Q = S, the passage lambda -> 0 (n = 2d, b = K||f||^2, 2n^2b = 8Kd^2||f||^2). The hypothesis N_Q <= KM_Q is used only for L_Q != 0, as stated.
**Section 5, Lemma 5.2.** VALID. The three terms, 7/3, 7/48, 7/12 and the counting l + 7/12 + l^2 recomputed.
**Section 6, Lemma 6.1 (Hardy).** VALID. Both steps re-derived, end index k = m, approximation Z_m+eps, constant 8d^2*8d^2.
**Section 6, Lemma 6.2 (chain; the new step for constant tests).** VALID. Re-derived line by line:
alpha_k (tests, orthogonal ranges); beta_k (exponent 2-4gamma, omega >= 1/4 on G_k, 4^{-k} <= 4 omega_Q, 16/3);
nu_k: D_J kills the constant c_k, (6.5) with 4A_0^2, remainder (sum of |P_k|^2 is geometric), main term: second moment
about x_Q, shift k = i+n (0 <= n <= N-1, 0 <= i <= N-1-n), F_{k+1} in F_k, y_i in ran Z_i^{1/2}, W_k = w(P_k) <= w(P_{k+n}),
Lemma 6.1 for w_i/(4A_0^2), sum |h_i|^2 <= C|Q|^{-2}<M~_Q e,e>. This is the estimate left open in A.5 of my blind attempt.
**Section 7, Lemma 7.1 (Carleson embedding with transport).** VALID. (7.1), the recursion f_Q - z_Q = J_Q v_Q, (7.4)-(7.6),
the telescoping sum and the passage lambda -> 0 re-derived. J_T = 0 is consistent with v_T = f_T.
**Section 8 (proof of Prop. 4.2).** VALID. Re-derived: splitting (8.1), V_{j,i} (Lemma 3.3(ii), decay 2^{-(1-gamma)(s+j-i)}),
v - zeta_Q = J_Q(v - zeta_{Q^}), the four term identity (8.6) with zeta'_P, the case R = S, K = C_s Lambda (t+d^2A_0)^2 in
Lemma 5.1(ii), final identity (8.7) and Q = T. Power: 8d^2 * C_s Lambda d^2(..)^2 = C_s Lambda d^4(..)^2. Prop. 4.2 VALID.
**Section 9 (Theorem 1.1).** VALID. Lemma 9.1 re-derived (n >= omega_P/4, set B, Fubini, Markov, eta = 8 Lambda^{-1}2^{-2 gamma i};
4*sqrt8*11.05 = 125 <= 200). 1/16+1/16 = 1/8 gives sum of norms <= 1/2. (I): hypotheses (4.5), (4.6) follow from (9.1), (9.2)
(also for P = T); sqrt(C_s Lambda d^4) = C r^3. (II) second kernel. (III): at most 3*2^s+2 <= 5*2^s near arcs. Remarks 9.2, 9.3 correct.
**Tests on constants:** arcs include T (line 88), so the tests used in Section 9 are allowed.
**Section 10 (Prop. 1.3).** VALID. Step 1: 6.78 <= 7, 1/(196|I|), choice of H gives tr = tr(..)^{1/2} <= r^{1/2}(..)^{1/2}.
Step 2: sum_{l>=1}(pi/16)^l = 0.2443 < 1/4, N <= 4t/3, trace <= (16/9) r t^2 <= 2 r t^2. Step 3: |i-j| <= 4 and |i-j| >= 5, |I| <= 1/16, dist >= 8|I|.
(t = 1 is z = 0, so the last remark "by continuity" is not needed; harmless.)
**Section 11 (Prop. 11.1 and Theorem 1.4).** VALID, conditional only on the quoted lower bound (11.1) (Goldberg; Nazarov-Pisier-Treil-Volberg),
which is verified below. Re-derived:
- (11.1) reductions: at most 2^{m+1}|I|-1 intervals of T_m in I, so A_I/2 + 4^{-m-1} keeps the first inequality; A_I <= |I|, sum ||A_I|| <= r.
- (11.2): L in I: 0 <= t_L - t_I <= eps d_I(1+2 eps^2); L not in I: eps(1-2eps^2-eps) >= eps/2 for eps <= 1/8. All points different.
- Step 3: 2*(1/4) + 2 eps^2 4^m, scalar Carleson constant 4, total 3(D+1).
- Step 4: c_{I_k}, w_{I_k} depend only on d_1..d_k (longer intervals first); positive definite form needs A_I > 0 (arranged);
  order of choices eps (from m, r), then d_1 (from h), d_2, ... is consistent. With D = 0 this gives the tests for T^* on constants with constant 2.
- Step 5: |r_I| <= C eps 2^m, Minkowski, sum <A_I r_I, r_I> <= C^2 eps^2 4^m r.
- Theorem 1.4(i): reduction of A to scalar pairs (sigma_0, w_e) and Prop. 1.3 with r = 1; scaling of w by a constant: A, t, t^*, ||T|| all scale by its square root.
- Theorem 1.4(ii): ||A_n||_2^2 = 4^{-n} (sigma_n(T) = 1), ||B_n||_2^2 <= 4^{-n}; scaling eta^2, eta^{-2} keeps (1.3); the unique solution of the
  finite dimensional equation is -T_1 (checked by direct computation), norm >= c log r_n.
Comparison with my blind proof (A.3): same mechanism (matrix Carleson embedding, sparse geometry). For the tests of T^* I used extra blocking
atoms; the paper uses very fast decreasing d_k. The argument of the paper is simpler and also covers polynomials of degree <= D.
**Section 12.** 12.1 VALID (trace of a product of positive matrices; compression by the eigenprojections). 12.2 VALID (unitary h -> Wh recomputed; the citations
still to be compared). 12.3 remark without proof (see issues). 12.4 correct: m >= ||T_rho||/2 >= c log r, so the lower bound applies to both theorems.
**Sources (opened by me).** arXiv:2612.22148 (Chen): Prop. 5.2 gives ||H|| <= 2dM; Theorem 1.2 says sup N_2/M_2 = 2d. A step function argument
(blocks Z_k, w_k on consecutive intervals) turns Prop. 5.2 into Lemma 6.1 with 4d^2. The sentence before Lemma 6.1 is correct.
Metadata of 2612.32079, 2612.22148, 2402.06961, 2605.19637 and of Goldberg (Crossref) agree with the bibliography.
Consequence (optional): with 4d^2 instead of 64d^4 in Lemma 6.1 the bounds become C r^3(r^{3/2}A + t + t^*) and C r^{9/2} sup.
arXiv:2612.32079 (Li-Shen-Volberg-Wick), Sections 3.1-3.4 read. ISSUE (credit): besides D[Q], a_{P,Q} and the first tail estimate, that paper
contains, for scalar measures, (a) m_Q = sum_{A in chain} (l(Q)/l(A))^{2n} sigma(A) with m_C = sigma(C) + 2^{-2n} m_P, i.e. the scalar M_Q and (5.2);
(b) the second tail estimate (3.10) for e_{S,Q} = sum_{P > S} a_{P,Q}, i.e. the scalar Lemma 4.3(ii) (their e_{S,Q} is b_{S,Q} here);
(c) the estimate of the vectors V_{j,k} (their Section 3.2), i.e. the first part of Section 8.1; (d) the separation "regular cubes" described in
Section 1.5 as "in the scalar case one separates" without a citation. Section 1.5 must name these four items.
LSVW Section 3.5 read: regular cubes, summation by parts, scalar Carleson embedding. The devices (1)-(4) of the paper (averages z_Q, the lambda argument,
Hardy along chains, transport) do not occur there. Their cancellation is of degree <= n in R^n, so "degree at most one" in Section 1.5 is right only for n = 1.
All 18 DOIs of the bibliography were compared with Crossref: titles, authors, volumes, pages agree. The quotation from Nazarov-Volberg is verbatim in the
archived preprint (Section 7, p. 29), including "critirea".
**(11.1) verified at the source.** Goldberg, Proc. AMS 130 (2002), 529-531 (published version, all 3 pages read). Theorem 1 there is exactly (11.1), for every
dimension. I checked its proof: dimension n+1, f = sum_{j<=n} r_j e_j (Rademacher functions), W_I = |I| phi_I (x) phi_I, phi_I = sum_{j<=i} (i+1-j)^{-1} r_j(I) e_j
for |I| = 2^{-i}; sum <W_I f_I, f_I> = sum_{i<=n} H_{i+1}^2 >= c n log^2 n while ||f||^2 = n+1; the Carleson condition holds with constant pi^2 + pi^2/6
(Hilbert matrix 1/(a+b-1), and sum 1/k^2). So m = r-1 works in (11.1), and r = 2 is trivial since H_{i+1} >= 1. Hence Theorem 1.4 is VALID without reservation.
The upper bound (log)^2 for the square is credited there to Katz and to Nazarov-Treil-Volberg (relevant for the words "the exact growth" in Section 1.4).
**Numerical tests (n013_paper_audit2_code/).** test11.py: the measures of Section 11 with Goldberg's matrices, r = 2, 3, 4, D = 0, geometry in high precision,
all arcs, about 25 values of rho (and rho = 1). Norm of T_1 >= (embedding norm)/(2 pi) in all three cases; tests t <= sqrt3, t^* <= 2 (much smaller);
norm/max(t,t^*) = 1.01, 1.05, 1.11. test8.py: identities (8.6), (8.7) and Lemmas 5.1(i), 7.1 for random matrix data (d <= 4, also with degenerate
sigma(Q)): identities hold up to rounding, ratios 0.999 <= 1 and 0.65 <= 8d^2. These tests only support the reading; they are not part of a proof.
**Novelty sentence (line 148, "We know of no earlier two-weight theorem ... with two matrix measures").** Too strong as printed. Two earlier papers give
SUFFICIENT conditions for two different matrix weights: R. Kerr, arXiv:0906.4028 (martingale transforms, dyadic shifts and the Hilbert transform from L^2(V) to
L^2(U)), and D. Cruz-Uribe, J. Isralowitz, K. Moen, arXiv:1710.03397 (bump conditions, singular integrals). Neither is a characterization. The sentence must say
"no earlier characterization", and the two papers must be cited.
Data for the references to add: D. Cruz-Uribe OFS, J. Isralowitz, K. Moen, "Two weight bump conditions for matrix weights", Integral Equations Operator Theory 90 (2018),
no. 3, Paper No. 36, DOI 10.1007/s00020-018-2455-5 (Crossref); R. Kerr, arXiv:0906.4028 (preprint).
BCTW, Theorem 4.1 (text read): tests on 1_Q e and on f_Q in D_Q^{W,r} (combinations of indicators of descendants times vectors). The sentence in Section 1.4 follows their abstract; acceptable.
**Liaw-Treil [LT20], Section 6 (text read).** They define "the joint Poisson matrix A_2 condition" for a pair of matrix measures (their (6.3), the same expression as the
paper's A^2) and show it for the pair M, Gamma M^Gamma Gamma from uniform bounds of regularized Cauchy transforms (Theorem 6.7); their "vector mutual singularity" (Def. 6.1)
is the general form of the statement on atoms in Section 12.1. The paper cites [LT20] only as "a standard tool". ISSUE (credit).
**Sheet problem.tex, Part D (md5 29615109...).** States the earlier version (tests on polynomials of degree <= 1). Nothing in it is contradicted by the paper, but after this
audit these places are out of date: line 48 (degree at most one), line 52 ("does not decide whether constant vectors p suffice"; "their true growth"), Part D (i)-(iii),
comment (3) last sentence, comment (5) ("the paper on Part D contains the second proof": NOT true for the present paper, which contains a different proof, with constant
vectors and the power r^{11/2}), Open (a) (add: the tests are not sufficient for trace class K) and (a') (answered: yes), line 377 ("draft, paper audit pending").
