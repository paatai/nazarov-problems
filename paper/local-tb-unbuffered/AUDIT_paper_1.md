Curated by Paata Ivanisvili

# Paper audit 1: `paper/local-tb-unbuffered`, draft 1

"The local Tb theorem without buffer: the sharp range of exponents", 26 pages. Problem N049, target `local-tb-unbuffered`.

Audited file: `main.tex`, md5 a12033bbc04bead1b050fea041228a8f (1292 lines; the same md5 at the start, 03:32 PT, and at the end, 04:01 PT, 22 December 2026). The report `AUDIT_paper_2.md` and the file `blind_reconstruction_C.md` were not opened before this report was saved.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 6 (plus 3 optional additions).**

I read every proof line by line twice and re-derived every formula. I found no mistake and no gap in the mathematics. The six fixes are clarifications of one phrase or one sentence each. They are in `code_audit1/fixes.diff`.

| Statement | read before by | result of this audit |
|---|---|---|
| Theorem 1(a), Lemma 2.1, Proposition 2.2 | two readers | proof complete and correct |
| **Theorem 1(b)** (truncations), Remark 2.3 | one reader | **proof complete and correct**, given Theorems 2.10, 2.13 and Proposition 2.12 of Hytönen and Nazarov |
| Theorem 5 ((s,s)-systems, all cubes) | one reader | **proof complete and correct** |
| Theorem 2, dyadic cubes, p, q < 2 (Sections 3-6) | one reader | **proof complete and correct** |
| Theorem 2, dyadic cubes, all p, q (Section 7) | one reader | **proof complete and correct**; one sentence should be added in the proof of Lemma 7.2 (issue 3) |
| Theorem 2, all cubes, p, q < 2 (Section 8) | one reader | **proof complete and correct**; one phrase is imprecise (issue 2) |
| Corollary 3 (answer) | one reader | **complete and correct** |
| Corollary 4 (one operator) | one reader | **complete and correct** |
| Section 9.2 (truncations of the example) | one reader | correct |

## 2. Is the question answered as it was printed?

Yes, completely: for every pair p, q in (1, infinity) and every dimension.

*The question.* arXiv:1206.0907, version 1, Remark 2.10 (p. 3): "Whether one can remove the word 'buffered' from Theorem 2.9 for general exponents remains open." Version 2, Remark 2.11 (p. 4): "Our argument still requires the buffering for general exponents." Both sentences are quoted correctly in the paper, and Theorem 2.9 of version 1 is Theorem 2.10 of version 2, which is Theorem A of the paper.

*The setting.* In both versions of the source Definition 2.3 says that an accretive system is "a family of functions b_Q, indexed by all **dyadic** cubes Q" (emphasis added). The kernel is assumed to be bounded, but only qualitatively, and the bound for the norm depends only on the constants in the hypotheses. This is the setting of the paper. So a negative answer needs a sequence of bounded kernels with uniform constants and unbounded norms, and test functions on dyadic cubes. This is the first part of Theorem 2.

*The answer.*

| d | exponents | "buffered" can be removed? | where |
|---|---|---|---|
| 1, 2 | all p, q | yes | Theorem 1(a) |
| >= 3 | 1/p + 1/q <= d/(d-1) | yes, the endpoint included | Theorem 1(a) |
| >= 3 | 1/p + 1/q > d/(d-1) | no | Theorem 2, first part |

No pair is left out. At the endpoint the Hardy-Littlewood-Sobolev inequality is used with 1/u = 1/p - 1/(d-1), p > 1 and u = q' < infinity, so it holds. In the open range kappa and kappa' with kappa < (d-1)/p, kappa' < (d-1)/q, kappa + kappa' > d exist exactly if (d-1)(1/p + 1/q) > d.

*Not part of the printed question*, and stated as open in Section 1.5: (i) testing conditions for all truncations at once, (ii) antisymmetric kernels, (iii) max{p,q} >= 2 with test functions on all cubes, not only on the dyadic ones. Case (iii) occurs only for d >= 4 (issue 1). This list is complete and honest.

## 3. Issues

All replacements are in `code_audit1/fixes.diff` (unified diff; `patch -p1` inside the paper folder). Each old text occurs exactly once in `main.tex`. The patched file compiles in three runs without warnings and has 26 pages.

### FATAL
None.

### MAJOR
None.

### MINOR

**1. For d = 3 both exponents are smaller than 2; the paper does not say this.** If d = 3 and 1/p + 1/q > 3/2, then 1/p < 1 gives 1/q > 1/2. So in dimension 3 Theorem 2 always holds for all cubes, Section 7 is not needed, and the open case (iii) does not occur. This is of interest to the reader. Three places.

(a) After Theorem 2. Old: `can be given for \emph{every} cube $Q\subset\R^d$, not only for the dyadic ones.`
New: `can be given for \emph{every} cube $Q\subset\R^d$, not only for the dyadic ones. For $d=3$ the hypothesis implies that $p,q<2$.`

(b) Section 1.5. Old: `\item[(iii)] $\max\{p,q\}\ge2$, and the test functions are given on all cubes.`
New: `\item[(iii)] $\max\{p,q\}\ge2$, and the test functions are given on all cubes. This case occurs only for $d\ge4$.`

(c) Section 7. Old: `If both are, the first part of Theorem~\ref{thm:neg} is proved.`
New: `If both are, as is always the case for $d=3$, the first part of Theorem~\ref{thm:neg} is proved.`

**2. Section 8.4, irregular cells.** The text says that, apart from the zone kernels, all kernels of Z_I live on 2I x 2I. This is not true for the connecting kernels between two zones: they live on balls of the chain far away from 2I. They give zero, because f vanishes on these balls. The conclusion is right.
Old: `Then the zone kernels give zero, and the other kernels of $\aZ_I$ live on $2I\times2I$.`
New: `Then the zone kernels and the connecting kernels between two zones give zero, and the other kernels of $\aZ_I$ live on $2I\times2I$.`

**3. Proof of Lemma 7.2, part (b) of Lemma 4.2 for the new walk.** The proof of Lemma 4.2(b) uses that for l > L the value of S_l 1_{P_*} is the l-th increment of the position. In a reset move this is false: the position does not change, and S_l 1 = z. So the identity S 1_{P_*} = W_R - L + O(1) does not hold on all paths, and "Lemma 3.2 remains true" is not quite enough. It does hold on the paths that stop during the first visit, because this visit is plain, and these are the paths used in Lemma 3.2; they have the probability at least 1 - mu - 2 mu^2.
Old: `Lemma~\ref{lem:first} remains true, since the first visit is plain.`
New: `Lemma~\ref{lem:first} remains true, since the first visit is plain. In its proof the walk stops during this visit; on these paths there are no reset moves, so the proof of Lemma~\ref{lem:coarse}(b) applies to them.`

**4. Remark 2.4.** The sentence before the example speaks about all p, q with 1/p + 1/q > 1, but the functions of the example belong to L^p and L^q only for p, q < 2.
Old: `An example is the Hilbert transform`
New: `An example with $p,q<2$ is the Hilbert transform`

**5. Section 1.3.** The archive record of arXiv:1206.2861 says that the preprint was withdrawn by the first author; "by its authors" is not what is recorded.
Old: `was withdrawn by its authors \cite{LV}`
New: `was withdrawn \cite{LV}`

**6. Section 7.1, notation.** The letter Y is used for a uniform random variable in the definition of the law of z, and a few lines later for zeta/Lambda.
Old: `The law of $z$ is that of $\cos(2\pi Y)$, where $Y$ is uniformly distributed on`
New: `The law of $z$ is that of $\cos(2\pi\Theta)$, where $\Theta$ is uniformly distributed on`

### OPTIONAL

O1 and O2: `code_audit1/optional_1.diff`. O3: `code_audit1/optional_2.diff`. Both are to be applied after `fixes.diff`, in any order; all combinations give 26 pages without warnings.

**O1. The systems of Theorem 5 are buffered.** This makes Theorem 5 stronger, and it shows that the *dual* exponents in Theorem A cannot be replaced by (s,s), with or without a buffer. By Hardy's inequality (source, Remark 2.11, valid for every u in (1, infinity)) every (p,u)-system with u <= p is buffered.
Old: `So $(s,s)$-accretive systems for $T$ and $T^*$ do not imply boundedness if $s<2$.`
New: the same, then `A buffer does not help here: by Hardy's inequality \cite[Remark~2.11]{HN} all $(s,s)$-accretive systems are buffered.`

**O2. Dimension of the dyadic theorem.** Auscher, Hofmann, Muscalu, Tao and Thiele write "we shall simplify matters and only work in one dimension". The paper could add after the citation of Theorem 6.8: `, which they write down in dimension one`.

**O3. A stronger form of Theorem 2 that the proof gives at once.** In (6.1) and (8.11) one may take any finite u >= max{p',q'} instead of u = max{p',q'}. Outside X_Q the functions T f^1_Q and T^* f^2_Q are bounded by C, on X_Q by CG, and |X_Q| G^u <= C|Q|. So for every given u < infinity the counterexamples have 1_Q T b^1_Q and 1_Q T^* b^2_Q bounded in the normalized L^u(Q), with C = C(d,p,q,u). This holds for the dyadic cubes and all p, q (Section 7), and for all cubes if p, q < 2. In words: a stronger testing condition on Q does not replace the buffer. The diff adds two sentences after Theorem 2 and changes the definition of u in Sections 6.1 and 8.4. (I did not examine u = infinity.)

## 4. Theorem 1(b): the points that were checked

1. Lemma 2.1 and Proposition 2.2 use only the size of the kernel, so they apply to the kernel of T_eps, which is not smooth.
2. For t >= 2 eps the t-truncation of the smooth operator T^eps is T_t. For t < t_1 = 16 sqrt(d) eps the difference to T_{t_1} is an integral over eps <= |x_0-y| <= t_1, hence at most C Mf(x_0).
3. The cube R: diam R <= t/4 < diam Q/4 and x_0 in both cubes, so R is contained in Q. The points of 2R have distance at most (3/2) diam R <= 3t/8 from x_0. For x in R and y outside 2R, |x-y| >= diam R/(2 sqrt d) > t/(16 sqrt d) >= eps. So T_eps(f 1_{(2R)^c}) is given by the kernel K without truncation, and the smoothness of K can be used, because |x-x_0| <= t/4 < |x_0-y|/2.
4. Fubini's theorem for the integral over 2R x R: the kernel is bounded, both functions are integrable.
5. The buffer of the system for (T_eps)^* is used once, on 2R. It is available, since Proposition 2.2 has been applied before. This is the only place where the range of exponents enters.
6. Weak type (p,p) of M_p and (q',q') of M_{q'}, and Kolmogorov's inequality for u < min{p,q'}. For Theorem B one needs the same p_0 and u for both systems: p_0 = min{p,q}, 1 < u < min{p,q,p',q'}. The source allows every p_0 in (1, infinity) and every u in [0, infinity).
7. T^eps - T_eps is controlled by C M.
8. Remark 2.3 (qualitative boundedness on L^2): the truncations of T^(n) are averages of T_t - T_{ns}, so (T^(n))_# <= 2 T_#; Theorem B gives a bound that does not depend on n. This applies also to T^eps in place of T.

Proposition 2.2 was checked with the same care: lower semicontinuity of m; (2.2) also if xi or t is close to 0 or 1; phi_1 constant on the closure of each component of O; the components that meet [-1/2,3/2] have both endpoints in [-1,2] because |O| <= 1/8; Young's inequality for d = 2; the choice of p_1 for p >= d-1.

## 5. The negative part: the points that were checked

*Section 3.* Table 2: (V2) v_1 = w/mu - v, w_1 = 2v; (V3) v_1 = -v, w_1 = 2v, probability at most (1-mu)(mu/(1-mu))^2 <= 2 mu^2; (V1), (V4). The contraction inequality for Phi with all four terms. Step 2: |w| <= 2, |v| <= 3. Step 3: Delta_{i+1} = (delta_i/delta_{i+1}) Delta_i/mu = Delta_i/2, because r = 4/mu; without a toward move the visit cannot end by a stop. The constant does not depend on N.

*Section 4.* The children of a cube reproduce the law of the walk exactly (mu 2^{nu d} is an integer); the dead part is at most C_d eta k_*; the errors in Lemma 4.1(c) are at most k_* C G 2^{m_l-n_l} <= C. The start values A_0(P) lie in [-1,1] because S_k 1_Q is bounded by one. The kernel estimate uses only that the m_k are different integers. The cube P_* has the size 2^{-n_L}, and |S 1_{P_*}| >= L - C on at least half of it.

*Section 5.* Lemma 5.1. Lemma 5.2 (general position; d >= 3 is used for the cone over Y). All nine compatibility conditions in Lemma 5.3, and the sizes with F_3 = a_J |V|. In Lemma 5.4(c): cells outside Q; exit links of other cubes act on f_Q like ordinary links; the telescoping sum (5.17); the link K_0 with periodic functions; X_Q. A chain of a cell outside Q may pass through Q; then f_Q = 0 on its balls, as the text says.

*Section 6.* Every constant that depends on N (G, D_S, k_*) is multiplied by a parameter that is chosen later (eta, 2^{m_k-n_k}, l, 2^{n_*-m_*}, and finally J). The cubes that contain Q_0 properly. Remark 6.1.

*Section 7.* Existence of theta, k_1, k_2; (7.2): e is the same in all reset moves of one visit, and B = 0 at the end; the data after the resets (7.4); the powers of mu for one period, both exponents positive by (7.1); a start in the middle of a reset visit. The kernel in case (E): S 1 = z, S^* 1 = 0, S^* z = 1/2, and the mean of z over the children is zero. The correction alpha_Q that gives (7.9) is bounded because the integral of h Sg equals the integral of g S^*h. The compatibility condition (3,3) in Lemma 7.3 is F_l - F_{l-1} = |I|(hA - gB). The terms on Pi_Q cancel in Z f^1_Q, and there are no such terms in Z^* f^2_Q. Other cubes do not see Pi_Q.

*Section 8.* Lemma 8.1 for every choice of iota. The arcs (8.4): speed of the coordinates between 1/(2 sqrt d) and 3/(2 sqrt d); disjointness by the projection along omega. (8.5) with C_5 = 6 sqrt d, (8.6), (8.7). The zone kernel telescopes: a cut after B_c gives only the term on B_{c+2}. The numbers in the cases (1), (2), (3) of the connecting kernels are +, +, - the same bilinear form, which is invariant under rotations. Lemma 8.3: the cases (i)-(v) are complete; the case c(I,Q) = J is contained in (iv) with l = k_*+1. Regular cells, irregular cells, the set X_Q and points of Q outside Q_0.

*Section 9.* The three cases of Corollary 4: Q' is dyadic since y_j is in 2^{lambda_j} Z^d; the removed part has at most the measure (3/4)^3 + 2/512 < 1/2 of |Q|. The truncation at eps = 2^{-m_{L+1}}.

## 6. Numerical tests

Own programs in `code_audit1/`, one process, low priority.

1. **The walk** (`walk.py`, `walk.txt`): exact recursion, no simulation, over *all* reachable start states and A_0 = -1, 1, for N = 1,...,13 (L up to 8192), at three exponents s of the range for d = 3. The maximum of E(|g|^s + |A|^s) becomes constant from N = 10 or 11 on: 1683.606 (s = 1.10), 3919.795 (s = 1.20), 35034.701 (s = 1.323). So C(s) exists and does not depend on N; the extremal start is in the middle of a visit with j = 1, which is Step 3. For the pair that starts at the first node with A = 0 the value stays between 1.4 and 8.5, while g = 1 gives growth like L^s (up to 1.5e5). The probability of |W_end| <= 1 is at least the bound of Lemma 3.2.
2. **Size of the chains in dimension 3** (`chains.py`, `chains.txt`): exact integrals for a finite model with the kernels of Sections 5.3-5.5. rho^3 sup|K| does not grow with J (J = 4, 8, 16, 32) or with (g,A): for (p,q) = (1.1,1.1), (1.2,1.2), (1.05,1.6) it is at most 4.0e5 for ordinary links and at most 9.8e5 for exit links (with c_0 and the bump function of the test). The L^p and L^q mass on the balls of the arc tends to zero, although a_J and a'_J tend to infinity. The integral of |xi|^{q'} outside Q explodes, as Remark 6.1 says. For three nested cubes and one chain, with random and non-parallel pairs, the error of Z f_R = -A_R chi_I inside R is at most 1.2e-14 relative to the parcel, for Z and Z^*, and outside R only the first ball after the exit carries something.
3. **Exchange links in dimension 4** (`exchange_zones.py`, part C): q < 2 and (p,q) = (1.1,2.2), up to 9 cells, random pairs (g,A), (h,B) with zero flux: error at most 1.5e-11 inside Q and at most 6.2e-12 on the new balls.
4. **Zone and connecting kernels in dimension 3** (part D): 2, 3 and 4 zones, all cuts allowed in Lemma 8.2: error at most 1.3e-13. Control: a cut in the wrong zone gives errors between 43 and 220, so the zones are really needed.
5. **Reset visits** (`resets.py`, `resets.txt`): the growth factors for one period decrease with mu for (p,q) = (1.2,2.2), (1.1,2.6), (1.3,2.05), at least as fast as the exponents in the proof of Lemma 7.1. Without reset visits the q-th moment grows if mu decreases.

## 7. Citations (checked in the originals)

- Hytönen and Nazarov, both arXiv versions: Definition 2.3, Theorems 2.10 and 2.13 (called "main theorem" there), Proposition 2.12, Remarks 2.10/2.11, Lemma 3.2, Remark 3.3, p. 2. Correct.
- Auscher and Routin, version 2: the quotation on p. 2 is verbatim; Theorem 3.1 has the buffered conditions and two further conditions. Correct.
- Martikainen, Mourgoglou and Tolsa: Theorems 3.1 and 4.6, the range (1.7), all truncations, antisymmetric kernels with p = q. Correct.
- Merlo, Mourgoglou and Puliatti, version 2: Corollary 1.5 and the statement on p. 10. Correct.
- Auscher, Hofmann, Muscalu, Tao and Thiele: Theorem 6.8 (p = q = 2), the remarks after its proof (all p, q; the dual exponents "are necessary to control such expressions as" the pairing of T b^1 and b^2). Correct; dimension one, see O2.
- Lacey and Vähäkangas: Theorem 1.3 of version 1 is the claim for (u,u)-systems, 1 < u < infinity, as the paper says. The record says "withdrawn by Michael T. Lacey" and gives the reason: "The argument fails, due to a casual use of the classical Cotlar inequality". See issue 5. By Theorem 5 of the paper the claim itself is false for u < 2.
- The bibliographic data of all references were compared with publisher records. Correct.
- Not opened: Hofmann (2010), Nazarov-Treil-Volberg (2002), Christ (1990), Auscher-Yang (2009). What the paper says about them agrees with what Hytönen and Nazarov say.
- A search on 22 December 2026 found no earlier counterexample and no earlier theorem without buffer in the range of Theorem 1.

## 8. House style

Author line and PDF author: "Curated by Paata Ivanisvili". The disclosure sentence occurs exactly once, verbatim. No other product, company, model or assistant names, no e-mail addresses, no names of project members. The first line of `STATUS.md` is right. The PDF has 26 pages, no warnings. Figures and tables are readable.

## 9. Files

`code_audit1/fixes.diff` (md5 ba8e4a3aca4e3a68071c5069f9114fe6), `code_audit1/optional_1.diff` (md5 ca4b856fc557c8dc8992af7ffc5ea013), `code_audit1/optional_2.diff` (md5 f278c5fd55931ab54561612bc5e4f81b), `walk.py`, `walk.txt`, `chains.py`, `chains.txt`, `exchange_zones.py`, `exchange_zones.txt`, `resets.py`, `resets.txt`.
