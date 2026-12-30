Curated by Paata Ivanisvili

# Second audit of paper/zygmund-union-lambda-q (N132, draft version 1.0)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 4 (issues 1-4). Cosmetic: 4 (issues 5-8). No theorem, lemma or constant has to be changed.

Object: `main.tex` md5 32913abdc4b984f9ae57b7ac7c8b85f4, `main.pdf` md5 859c03ca5ef07ea01b25aadc05482e9a (commit 3a39aa522). Sheet: `problem.tex` md5 f86188ddfc0f6cbfc0954eb959fb962c. Read 30 December 2026, 06:35-06:50 PT. The report of the first auditor was not opened, and none of the audits or reconstructions in the target folder was used.

## A. Table of all statements

| Statement | Result | Remark |
|---|---|---|
| Theorem 1.1 | VALID | also for J > 2 and for sets of both kinds together |
| Corollary 1.2 | VALID | the sentence before it is too strong (issue 1) |
| Proposition 1.3 | VALID | exact computer check for p = 11, 13, 17, 19 |
| Theorem 1.4 | VALID | |
| Corollary 1.5 | VALID | |
| Lemma 2.1, Prop. 2.2, Lemma 2.3 | VALID | quotations; compared with the sources; I also checked the proofs in the sources |
| (2.1), (2.2), Proposition 2.4 | VALID | order of the constants is right |
| Proposition 3.1 | VALID | all four steps, all constants |
| Lemma 3.2(a), (b) | VALID | exponents and constants recomputed |
| Remark 4.1 | VALID WITH FIX | a hypothesis on A is missing (issue 2) |
| Remark 4.2 | VALID | |
| Section 5, paragraph after the proof | VALID WITH FIX | issue 3 |
| Corollaries 6.1, 6.2, iteration of Theorem 1.4 | VALID | |
| Section 7, three properties of a counterexample | VALID | the third one even with liminf > 0 |
| Abstract, Section 1.4 | VALID | |
| Section 1.3 | VALID WITH FIX | novelty of Corollary 1.2, line 112 (issue 1) |
| Sheet: Theorems D, E, item (xxviii), properties (6), (8), (9), "What is still missing" | VALID | agree with the paper; no error found |

The statements that only the writer had read (Theorem 1.1 for J > 2, Lemma 3.2(b), Remark 4.1, Corollary 6.2, Section 7) were derived again.

*Formal points.* First page, pdfauthor, acknowledgment sentence: as prescribed. No names of companies or products elsewhere, no e-mail addresses, no undefined references, all 12 references are cited. My build gives the same text as main.pdf, 9 pages, no warnings.

*Sheet.* After the audits three places have to be updated: "This paper is a draft; its two audits are pending" (after Theorem D), "the two audits of this paper are pending" (after Theorem E), and the entry "Eighth paper".

## B. Issues (line numbers of main.tex)

**1 (minor). Section 1.2, line 75; Section 1.3, line 112.** "The next example is not covered by the earlier results" is false for small beta. A relation x_1+x_2+x_3 = y_1+y_2+y_3 without a common element has at most 6 different elements, so the expected number of relations in A_n is at most C n^{6 beta-1}. For beta < 1/6 A_n is a B_3-set with probability tending to 1, and Corollary 1.2 is contained in [Iv7, Theorem 1.1]. This remains true for beta < 1/5: a connected chain of t relations, each with 1 to 5 new elements, has the expectation O(n^{6 beta-1+(t-1)(5 beta-1)}), which tends to 0 for large t; so the components of the relations are bounded, relations a+b = c+d do not occur (beta < 1/4), and A_n is a union of a bounded number of B_3-sets. For 1/5 < beta < 1/3 the sentence is right (see optional item 1). Replace in line 75 the two sentences "The next example ... \cite{Bo}." by

    The next example uses Bourgain's theorem on random $\Lambda(q)$-sets \cite{Bo}. For $\beta<\frac16$ the set $A_n$ in it is a $B_3$-set with probability tending to $1$, and the statement is contained in \cite{L7}; for $\beta$ near $\frac13$ it is not covered by the earlier results.

and in line 112 "Corollary~\ref{cor:random}," by "Corollary~\ref{cor:random} for $\beta$ near $\frac13$,".

**2 (minor). Remark 4.1, line 261.** The text assumes only A, B in Z_R and concludes that ||g|| is small, "a contradiction". As printed this would answer Nazarov's question for all pairs. The step needs Theta -> 0, that is, property (i) or (ii) of A and Lemma 3.2. The third property in Section 7 uses the Remark just for sets A without this property. Moreover [Iv7, (4.1)] is stated there for a B_3-set A (its proof uses only A, B in Z_R). Replace "By \cite[(4.1)]{L7} $\int_E\br\,d\mu\ge" by

    By \cite[(4.1)]{L7}, whose proof uses only $A,B\in\cZ_R$, we have $\int_E\br\,d\mu\ge

and "So $S_\tau=\emptyset$, and $\|g\|$ is small by Proposition~\ref{prop:few}, a contradiction. In this way one gets the hypothesis" by

    So $S_\tau=\emptyset$. If $A$ has the property (i) or (ii), then $\Theta$ is small by Lemma~\ref{lem:Theta}, and $\|g\|$ is small by Proposition~\ref{prop:few}, a contradiction. In this way one gets, for these pairs, the hypothesis

**3 (minor). Section 5, paragraph after the proof, line 318.** (a) "at most two with a and b in different ones": the quadratic equation is for given (c,c'), and there are N(N-1) such pairs. One needs that r determines them. After "also if $c\ne c'$." insert

    If $r=a-b$ with $a\in A^{(i)}$, $b\in B^{(j)}$ and $i\ne j$, then $r$ determines $4^i-4^j$, because $2^8p^3<T$, and so it determines $i$ and $j$.

(b) The last sentence ("one has to use more than the arithmetic of the pair") is misleading: just before, the arithmetic of the pair alone gives the bound, by Theorem 1.4. Replace it by

    The proposition only shows that for $q=6$ the function $g$ cannot be estimated by means of the orthonormality of the $\gamma_l$ alone: one has to use that they are small on $E$, or more information on the pair.

**4 (minor, formal). Section 1.1, line 54.** The question is only paraphrased; the older papers quote it. Replace "whether there is such a bound if $\Lambda=\Lambda_1\cup\Lambda_2$ is a union of two sets of this kind." by

    ``whether the estimate of the constant $C(E,\Lambda)$ depending only on the measure of $E$ is possible if $\Lambda$ is a union of two spectra, each of them satisfying (3.1)'', that is, if $\Lambda=\Lambda_1\cup\Lambda_2$ with $\Lambda_1,\Lambda_2\in\cZ_R$ for some $R$.

**5 (cosmetic). Section 5, Step 5, line 311.** "with coordinates between $-p$ and $p$": the end points have to be excluded, otherwise a coordinate 0 has three representatives and "at most eight" is false. Replace by

    with coordinates strictly between $-p$ and $p$

**6 (cosmetic). Section 7, line 364.** "for them the $\Lambda(q)$-constants are unbounded for every $q>4$" excludes only property (i). (ii) fails too: a B_2-set with M >= c n^{1/2} elements in {1,...,n} has at least M^6/(3n)-18M^3 >= c'n^2 ordered 6-tuples that form a relation without a common element, for at most M^2 = O(n) pairs (a,a'); so H >= c''n. (For J sets apply this to the largest part. Dense examples with n up to 1806: H is about 0.11n to 0.17n.) Replace by

    for them the $\Lambda(q)$-constants are unbounded for every $q>4$, and so are the numbers of proper relations per pair

**7 (cosmetic). Section 3, Step 1, line 209.** The range of the sum is missing. Replace "$(X^*v)_k=\sum_b\ip{v_b}{v_{b+k}}=" by

    $(X^*v)_k=\sum_{b\in B:\,b+k\in A}\ip{v_b}{v_{b+k}}=

**8 (cosmetic). Section 1.2, line 91.** The family is uniform only for fixed parameters. Replace "and so is the family of all sets $\Lambda$ in Theorem~\ref{thm:main}." by

    and so is, for fixed $J,R,H,q,C$, the family of all sets $\Lambda$ in Theorem~\ref{thm:main}.

All replacements of issues 1-8 were applied to a private copy: it compiles without warnings, 9 pages.

## C. Optional improvements (not needed for acceptance)

1. Sharp form of issue 1: "For $\beta<\frac15$ the set $A_n$ is, with probability tending to $1$, a union of a bounded number of $B_3$-sets, and the statement follows from \cite{L7}; for $\frac15<\beta<\frac13$ this is false \cite[Theorem~2.1]{DKLRS}." Source (opened): D. Dellamonica Jr., Y. Kohayakawa, S. J. Lee, V. Rodl, W. Samotij, *The number of B_3-sets of a given cardinality*, J. Combin. Theory Ser. A 142 (2016), 44-76; Theorem 2.1: for 1/5 <= beta <= 3/5 the largest B_3-subset of A_n has n^{1/5+o(1)} elements.
2. Line 75: B_h-sets with h >= 4 are also B_3-sets, so this example is contained in [Iv7]; only "more generally ..." is new.
3. Line 362: "does not tend to 0" can be replaced by a number: for N -> oo and tau -> 0 Proposition 3.1 with R = 1 gives liminf Theta >= (m'/2)^{12}, and the part with a common element is at most 2N^{-3/2}.
4. Line 318: for c not equal to c' the third coordinate even determines s (after the quadratic equation is used, the coefficient of s is (c^2-c'^2)/6), so there is at most one such representation and K = 4 is enough.
5. Line 246: E_j (matrices) next to E (sets); another letter would be better.
6. Line 54: [Iv7] cites also Zygmund's paper *On a theorem of Hadamard* (1948).

## 1. Quoted statements (sources opened in the repository, commit a5a157df3)

| Quotation in the paper | Source | Result |
|---|---|---|
| Lemma 2.1 = [Iv4, Lemma 2.2] with m_0 = 0, (i) by [Iv4, Lemma 2.1(b)] | few-scales, lem:red, lem:simple(b) | agrees; m = 1 follows from m < 1; Lemma 2.1(b) there is for sets contained in a union of J sets from Z_R, as used |
| Prop. 2.2 = [Iv6, Prop. 5.1] | transfer, prop:density | agrees word by word; there eta_0 = c m/128 with c = c_{Z_{J^2}}(m/2): it depends on J, m only. I read the proof: correct |
| Lemma 2.3(a) = first statement of [Iv7, Prop. 3.1] | three-sums, prop:few | the source assumes that A is a B_3-set; its proof of this statement uses only B in Z_R, as the paper says |
| Lemma 2.3(b) = [Iv7, Lemma 4.1] | three-sums, lem:mass | agrees (same constant pi/(2m^2)); I recomputed the integral of the sine: correct |
| [Iv7, (4.1)] in Remark 4.1 | three-sums, eq:large | the source has it for a B_3-set A; the proof uses only A, B in Z_R. The paper should say so (issue 2) |
| [Iv7, Section 4.1], [Iv7, Cor. 4.3], [Iv7, Thm 1.1] | three-sums | agree |
| [Iv6, Thm 1.7] = Thm 1.4 for D = 0; [Iv6, Cor. 1.3(a)] = one-point C_alpha | transfer, thm:clusters, cor:special | agree (for two spectra) |
| [IvR, Section 9.1], form of Bourgain's theorem | random-spectra, ss:bourgain | agrees: 2 < q < 2/p, probability >= 1-eta for n >= n_0, constant B(p,q,eta) |
| [IvR]: random sets alone, all beta < 1 | random-spectra, Thm 1.1 | agrees |

*External sources.* Opened: Rudin [Ru], Theorem 3.5: alpha_E(N) <= 4B^2 N^{2/q} for Lambda(q)-sets, q > 2, with constant B: agrees with the use in Section 1.2 (C' = 4C^2) and in Section 7. Bourgain [Bo], Theorem 1: the estimate "holds for a generic set S of size [n^{2/p}]": agrees. Hare [Ha], introduction: Mikheev proved that every Lambda(p)-set in Z, p > 2, is strictly 2-associated with every set of positive measure (this is C(E,Lambda) < oo), "this improves upon Zygmund's result (Trigonometric Series, V.6)"; Hare's Theorem B is for compact abelian groups: agrees with Section 1.3. Not opened: Mikheev [Mi] and Zygmund [Zy] (only through Hare), Nazarov [Na] (only the verbatim quotation in the sheet and in the older papers).

## 2. Own derivation of the proofs (every step recomputed by hand)

*Section 2.* (2.1), (2.2) correct. |w(k)|^2 <= s_k correct. Prop. 2.4: order of the choices eta_0(J,m), eta, tau, L, N is right (eta_0 does not depend on L); (JR/N)^{1/2} <= eta_0/4 and J(J-1)eta^{1/2} <= J^2 eta^{1/2} = eta_0/4; #S <= J(J-1)(ceil(2/tau)-1) <= L; the contradiction eta_0^2 <= eta_0^2/4 is correct. J = 1 is Nazarov's theorem (no pairs, S empty).

*Prop. 3.1.* Step 1: XX*/N = D+W, (X*v)_k = N conj(w(k)), x <= 1/N+kappa; tr W^2 <= R^2 by (F2), then (F1); kappa^3 <= tr W^3+R^2/N: correct. Step 2: the trace formula with the pairs (p_2,q_1), (p_3,q_2), (p_1,q_3) is correct; sum of Pi = tr h^3 <= R^3. Step 3: with k_1 = k_2 I get q_1 = p_2 and the two bounds R^2 tau/2; three classes give 3R^2 tau: correct. Step 4: x_i-y_i = k_{i+1}-k_i is not 0, a term of Theta has at most R triangles, Cauchy-Schwarz gives R^2 Theta^{1/2}: correct.

*Lemma 3.2.* (a) Phi is a sum of squares, int G^3 = Theta exactly, ||G||_{q/2} <= C^2+1 <= 2C^2, theta = q/(3(q-4)), 1-theta = 2(q-6)/(3(q-4)); exponents (q-6)/(q-4) and q/(q-4): correct. (b) two cyclic permutations, N^{-3/2} each; other terms 4H * (1/N) * (1/N): correct.

*Section 4.* Theorem 1.1 follows as printed. Remark 4.1: I checked eps = c m^16 R^-4 and N polynomial in CRH'/m (the condition is 3 tau, Theta^{1/2} <= c m^6 R^-2): correct if A has property (i) or (ii), which is not said. Remark 4.2: correct (proper triangles give at most (H/N) tr W^2; triangles in T_0 are never proper, since q_1 = p_2). Corollary 1.2: five edges in a union of paths contain three disjoint ones; n^{4+6(beta-1)} = n^{6 beta-2} -> 0: correct.

*Section 5 (q = 6).* Every identity recomputed: the surface z = xy+x^3; the quadratic for s with discriminant 4(c^2-6y-9x^2); the character sums (N-1, N, 2N representations); z/x+x^2/2 = (c^2-y^2/x^2)/6; for c-c' = 6x: z = x(c+c')s-c'x^2-2x^3; s = x+c/6 gives -3x^2+c^2/12 and -2x^3+(c^2/6)x+c^3/54; the sextic for lambda; injectivity of psi on sums (3(p-1)+24p(p-1) < 64p^2); 3*2^7 p^3 < T; 36 < 2^6; m(k) <= 2N; ||g||^2 >= (1-1/N)^2/32 >= 1/64 for N >= 5: all correct. The claims in the paragraph after the proof are correct (Z_6, K = 6), but one reason is missing (issue 3).

*Section 6.* rho_1: integral >= c; |h^(k)|^2 <= o(k) 2 tau, since the not assigned elements of the pairs with a-b = k are different points of the two sets of mass <= tau; sum o(k) <= D; Hall's condition is (a); tau <= pi eps_1^{1/2}/m^2; eps >= c/2 > eps_1: correct. The passage to all families M' with c_{M'} >= c_M gives the dependence on c_M only: correct. Corollaries 1.5, 6.1, 6.2 and the iteration: correct (K = 2R+2T; Z_{2R+2T'}).

*Section 7.* (1+R)^{1/4} correct. The three properties follow from Thm 1.1 (with J+1 sets), Cor. 1.5, and Lemma 2.1 + Remark 4.1 + Lemma 3.2(b): correct; in the third one even liminf > 0.

## 3. Own computer tests (own programs, a few seconds; no program of the project was used)
* Prop. 3.1 with all intermediate steps (trace formula against the eigenvalues of W, sum of Pi <= R^3, 3R^2 tau, multiplicity <= R, R^2 Theta^{1/2}) and Lemma 3.2(a) (q = 8), (b): 260 random systems, 18216 terms of Step 4, H = 0,...,3: no violation.
* Section 5: p = 11, 13, 17, 19 exact: k in S has N-1..2N representations; A, B are B_2-sets; at most 18, 24, 24, 30 ordered representations as a sum of three (bound 36); max |g^| = 1/p; ||g||^2 = 0.116, 0.108, 0.099, 0.097 (bound 1/64). Steps 2 and 3 for p = 11, 13, 17: "at most six" is attained.
* Theorem 1.4: ||rho_2|| <= 2(2D tau)^{1/2}, |h^(k)|^2 <= 2 tau o(k) and Lemma 2.3(b): 400 random systems, no violation.
* Build: three runs of pdflatex, 9 pages, no warnings; the text of main.pdf is that of main.tex.

