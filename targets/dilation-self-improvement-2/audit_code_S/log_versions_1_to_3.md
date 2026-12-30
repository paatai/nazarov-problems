Curated by Paata Ivanisvili

# N104, text S (dimension n >= 2): hostile audit

**IN PROGRESS** (started 30 December 2026, 00:58 PT). Text: n104_S_audit_version.md, md5 98c355e840e358d9e83a1de35a4f0213. No blind report is opened.

## Working log

### Log 01:04 PT: first derivation of Sections 0-5
- 0.2: class A = {A : C in A_delta}; A_0 in the class, (A_0)_delta = C, u^n|K|. OK. 0.3: (0.3) follows from (1.2), D' disjoint from P^(-1)(K\C) is needed and assumed. OK. 0.4: only weak duality is used. OK.
- (a): cores (-R,s] certified for all A in the class (cases t > 0, t <= 0); D' = (-R,0) is outside K; bound -> |B_0|. OK.
- (b) from Prop. 2 (f <= 1, support in K\C). OK. (c): limit of lines, monotonicity in w, T* minus finitely many lines, Lyapunov for f with 0 <= f <= 1 on K\(C u Z), measures without density carried by the null set Z. OK.
- Lemma 3, Lemma 4 (D(L_0), D' >= delta', z_0 in B, delta_1 <= delta'-c_4; cases l = 0, r = 0), Lemma 5 (limit set of theta, chord reached at 1-delta, strict convexity), Section 2 (null set of needles independent of A; b' = 0, 1), Lemma 6 (a)-(d) with (4.1), E(X), A_1, A_2, k: OK.
- Section 5: Markov, closedness of Sigma, portmanteau for T\L^w, Borell, disintegration (5.1), convex = strictly concave: OK.
- To be examined next: what Definition 0.3 does NOT cover (cores (A')_delta' that depend on A; instances chosen after A; derived sets such as A_eps as input), and the exception delta' -> 0, 1 in (b) against the words in the title, 0.1 and 6.2.

### Log: findings on the scope (derivations to be written out in the final report)
- F1 (delta' -> 0, 1). The formal statement (b) is right, because "w-degenerate" includes delta' outside [w,1-w]; the title, 0.1 and 6.2 omit this case. delta' -> 1 can be admitted (short proof found). For delta' -> 0 Lemma 6 is FALSE: N = 1, K' = (i_-,oo) on a ray, D' = (1,oo), core [c,oo), c = u+(1-u)/delta', density p(y) for y <= 1 (p log-concave, nondecreasing, p = 1 on (u,1)), then exp(-kappa delta' (y-1)): d/lambda(T) = O(delta') although p on T is arbitrary.
- F2 (cores that depend on A). Not covered. With the actual core of A_0 Proposition 2 is false: K' = {h nu+z v: h in U, z < (u^2-|h|^2)^(1/2)+l}, v not radial, density exp(kappa z). G = distance to the top in direction v is concave, K' minus A_0' = {G <= l}, (A_0')_delta' = {G >= l/delta'}, so mu'(A_0') = exp(-kappa l) = mu'(core)^delta': equality, not degenerate.
- F3 (added sets inside K\C, e.g. A u D). Not covered: P_*(mu' off D') is not log-concave.
- F4 (strengthening). For every w there is a ball S in T with nu(S) <= eta nu(T) for all measures that are not w-degenerate (compactness, Borell). So the single set A_1 = A_0\S satisfies (0.3) for ALL non-degenerate instances at once: no linear relaxation, no Lyapunov in (c).

## VERSION 2 (n104_S_audit_version_2.md, md5 0002dbcb06c5caa88975459ba645f0dc) - log 01:27 PT
First full derivation of the new text (all sections are rewritten, the old results are not reused):
- 0.2, 0.3: beta with M'; K'\A' = M' + (K' over K\A), disjoint because D' does not meet P^(-1)(K\C). OK. n = 1 remark: M' empty, beta = nu(B_0). OK.
- Lemma 1, (1.4), (1.6): OK (q = oo: k(q-) = 0). Lemma 2: (i) factor (1-e^(-t1))(e^(-(t0-t1))-e^(tau_p)); (1.7); tau_q <= 1-t0 because (1-e^(-1/2))^2 = 0.1548 > 1/10; (ii) g <= 3.2 eps int_W k; (iii). OK.
- Lemma 3 (E of dimension 0 or 1): pencil argument, martingales, dim Z_oo <= 1, densities on the fibres. OK.
- Lemma 4: limit set Theta, chord touched at 1-delta, strict convexity. OK.
- Lemma 5 (a)-(d): Delta <= d_k with M_J; (c) D' <= -delta'; Case 1, 2, 3; delta' >= w is used in (c), in C = 4/(wh) and in Case 3. OK.
- Prop. 6: Markov, Sigma closed, portmanteau, (5.1). OK. (b): atoms excluded by Borell, eps depends on eta, w, T only. OK. (a) OK.
- Theorem 2: 6.1, 6.2 (R = E = 0, one gap, r = 0), 6.3 (at most 2m points on the sphere), 6.4 (E = Re, plane G, 0 in P_j(G), y e^(-V)). OK.
Points to be decided next: closed M' in Theorem 2 against Borel D' in 0.3; the list 7.5 (cores that depend on A, derived sets, sets added or removed over K\C, projective liftings, tensor powers m -> oo).

### Log 01:39 PT: scope of version 2 (facts found, to be written out below)
- S1. Closed M' in 0.4 against Borel D' in 0.3: if nothing is added outside of K, M' = K'\P^(-1)(K) is open. For m = 1 and M' outside P^(-1)(K) closedness is not needed (P^(-1)(Omega) is open and disjoint from Q(B_0); y_1 not in U because U is open and Q(B_0) contains almost all of (y_1,i_+)). In general mu'(cl M' \ M') = 0 is enough.
- S2. Cores that depend on A: not in the list 7.5. Example checked by brute force (n104_S_audit_code/core_depending_on_A.py): equality for A_0 with a fat instance; the core contains points of radius 0.50 > s = 0.30.
- S3. Sets added over K\C: not covered, not in 7.5. The proof of Theorem 2 works with an added relatively closed set D (proof done).
- S4. Maps that are not affine: "cut and insert" (this is the derivation for n = 1 on the sheet!) is piecewise affine; cones P(y,t) = y/t. The proof of Theorem 2 can be extended to continuous piecewise affine maps, and for one copy to projective maps (proofs done).
- S5. Tensor powers: for products K_1' x ... x K_m' with product measures the conclusion follows from the m single instances, for all m; so Theorem 1(b) covers them.
- S6. Derived sets as input (A_eps in the place of A): not covered; 7.5(beta) should name them. delta' < w: excluded in (b), named in 7.5(alpha), but not in 0.1, 7.2, 7.5(gamma), title.

## VERSION 3 (n104_S_audit_version_3.md, md5 9b5556031afbf7728d8e6db292ab3e6d) - log 01:43 PT
Only the difference to version 2 was audited (word diff: 0.4, Lemma 2(ii), order of sentences in Lemma 5(a), Lemma 6, Proposition 7 second case, 7.3-7.6; Section 6 is unchanged).
- Lemma 2(ii): g <= 4 eps int_W k was already contained in the old proof. OK.
- Lemma 6: ball test gives delta'|t-x| >= eps_0 (min cannot be |t-x|, because delta' < 1); full: B = I cut [u_k,e_k]; left case: z_0 <= u_k impossible, z_0 > u_k gives (L); right case gives (R). OK, no use of degeneracy.
- (5.2): core condition for A_0 in K' for points of C', Fatou for the open set int B_0. OK. Type (R): needs only one point of K' over T outside of L_k^w, i.e. nu_k(T\L_k^w) > 0. OK. Type (L): two good needles with different limit directions, v = (u+l_2)omega_2, r_2 > l_2, symmetric. OK.
- Numerics (n104_S_audit_code/small_delta.py): full strips |h| < h_0 parallel to e_1, delta' from 0.3 to 0.0003: (beta-nu(B_0))/nu(T) tends to a positive limit for fixed h_0 (0.0011, 0.0048, 0.0128 for h_0 = 0.05, 0.10, 0.15) and to 0 only for h_0 -> 0. With the true core of A_0 and the top of K' parallel to the sphere |x| = u the quotient is 0 for every h_0 (this is F2).
