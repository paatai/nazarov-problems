Curated by Paata Ivanisvili

# Hostile audit A of `targets/bang-degree-2` (problems N144, N145)

Audited file: `constructor_A.md`. The task names md5 14fcf61551502bb235ccda064d22062f; during the audit the constructor replaced it by md5 8ff32f05178d4c7f34315c42a5600132, which is the version named in `MAIN_READY.txt`. The two versions differ only in one time of day in line 5 (checked with `diff`), so the audit is valid for both.
Read before: sheets N143, N144, N145; the source [NSV] = arXiv:math/0208233v2 (complete text); `targets/bang-degree/{NOTE,AUDIT}.md`; `catalog/recheck/sweep2_E2.md`, blocks N144, N145. No `blind_*` file was opened. Numbers and symbols are those of `constructor_A.md`.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Lemma 1, Theorem 1, Lemma 2, Theorem 2 | **VALID** |
| Lemma 3, Theorem 3, Theorem 4 | **VALID** |
| Theorem 5 (a), (b), (c) | **VALID** |
| Theorem 5 (d) | **VALID**; the part for arbitrary A needs one sentence (fix F2) |
| Lemma 5, Theorem 6 (a), (b) | **VALID**; a credit is missing (fix F4) |
| Theorem 11 | **VALID WITH FIXES**: the main inequality is proved; the sentence "Conversely, …" is true but it is not a converse, it is the same inequality rewritten, and the conclusion drawn from it in §10 is unsupported (fix F1) |
| Theorem 8 (both parts), Lemma 6, Lemma 7, Proposition 8, Theorem 9 (a), (b) | **VALID** |
| Lemma 9, Theorem 7 | **VALID** |
| (8.1), Theorem 10 (a), (b) | **VALID** |

No claim is INVALID. All fixes are changes of wording, credits or scope; no proof has to be changed.

**Honest status.** N144: *solved in the natural reading* (Section 5.1). N145: *solved in the natural reading*, with a finer classification open (Section 5.2). In both cases the source formulates a direction, not a statement, and the sheets must say so.

## 2. Line-by-line check

What follows records what was checked for each item, beyond "read and agreed".

**Definitions, (R1)–(R5).** n_f = N_A(‖f‖) is literally (1.6) of [NSV]. "Regular with constant g" is equivalent to the definition of [NSV] (sup sA'(s)/A(s) ≤ g): one direction by integration, the other by interpolating log A linearly in log s. (R2) uses the integer part and is the point where the unrounded degree enters; correct.

**Lemma 1.** Ψ_j is continuous, Ψ_j(h_i) = e^{−(i−j)}, Ψ_j = Ψ_{j+1}/e on [0,h_{j+1}]. Start, case (i): x ≤ e^{x−1}. Case (ii): D is concave because its integrand is nonincreasing; D(1) ≥ 5δ/2 in both cases (0.943/L > 5/(12L); (1−δ)/2 ≥ 5/12); the three ranges x ≤ 1/3, [1/3,2/5], ≥ 2/5 recomputed (0.180 > 1/6; 0.148+5δ/6 ≥ δ). Step (α): needs A(j+2) ≤ LA(j+1), an instance
of the hypothesis; 1/6 ≤ 1/e. Step (β): the formula ex − ((e−1)²/2−1)r for G recomputed; (e−1)²/2 = 1.476 > 1; convexity in r and the end values are right. The lemma is sharp (N = k = 1).
**Theorem 1.** (3.1) holds for the sup over |x−y| ≤ h also near the ends of [0,1]. Correct.
**Lemma 2.** φ_j = 0 before τ_j; for u ≥ max(h,τ_j) the values v ≥ τ_j ≥ τ_{j+1} are in the range where φ_{j+1} is a genuine supremum. Correct; also for coinciding τ's.
**Theorem 2.** The path of (a) was checked for the cases N_1 = 0, N_2 = 0, Z_0 < P_{N_2−1}, Z_0 > P_{N_2−1}, x_0 an endpoint: the zeros are met in the order f, f′, …, f^{(N−1)}. (b) holds with S_A(l,N) < e|x_0−y|. (c): the shift of the second sum uses only that A is nondecreasing; if K ≥ N_1 or K ≥ N_2 the claim is immediate. The remark about the last inequality in [NSV], proof of
Theorem A (it replaces Σ_{K<j≤N_2} by Σ_{N_1<j≤N_1+N_2}) is right.

**Theorem 3.** Step 1: k = [l]+1 ≤ n+1 by (R2), h_{k−1} ≥ 1 by (R4); so the unrounded degree suffices. Claim 1: mean value comparison with a_j ≤ (j/i)^{g_1}a_i for i ≤ k < j, and t(1+log(1/t)) ≤ 1; correct. Claim 2: exponent log 2+1+2/e−4 = −1.571; X ≤ 0.237‖f‖_I. V. A. Markov at the centre: |S^{(k)}(0)| ≤ max(|T_D^{(k)}(0)|,|T_{D−1}^{(k)}(0)|) is the classical coefficient
inequality; the recursion T_D^{(k+2)}(0) = (k²−D²)T_D^{(k)}(0) gives D^k. Step 3: the halving keeps density, the parent is not short, p ≤ n_f+2+log 6+g log 2 ≤ n_f+C. Correct for n_f = 0 too (where the printed Theorem B of [NSV] fails).
*Remark.* The proof uses regularity only for indices ≤ 2p; so it gives, for every A, the same inequality with a local constant, as in [NSV] (their Γ(2n_f)).
**Theorem 4.** (3/4)^{2(n_f+C)} < 1; the two exceptional sets have total measure < 2/3. Correct.

**Lemma 4, Theorem 5.** (a): the ordering argument r_s ≤ s+1 for the k−m factors is right. (d): Σ_m b^{−m−1}binom(k′−1,m−1) = b^{−2}(1+1/b)^{k′−1}; geometric sum with ratio 2/b ≥ 2; k = 0 separately. For A^↑: A^↑ ≥ A, both monotonicities hold. (b): the case N ≤ l′ is trivial; constant 2+log 4 < 4. (c): all numbers recomputed (|q_t′(t/√3)| = 0.6495/t; Bang degree of h_t at most 22);
the class of all nondecreasing A′ is treated by (R3), so the bound holds in every class that contains q_t.
**Lemma 5, Theorem 6.** Constants 1/4 and 1/8 right; case p/K > 1/2 uses K < 2p. (a), (b): the shifted Bang sum is S_A(l′+1,N+1). Correct.
**Theorem 11.** Cofactor bound (m−1)!Π/M_j; E_i ≤ 2E_{i+1}+c_0 uses M_{i+2} with i+2 ≤ m only. Correct. For the "converse" see F1.

**Theorem 8.** First part: x_0 exists in all three cases; p maps [0,1] into [0,q]; the bound is assumed for all j, so T maps 𝒞 into C𝒞 and can be iterated; the fixed point may be an endpoint (one-sided derivatives). Second part: Σ|c_k| = 1; f ∈ C_A for i ≤ j and for i > j because A is nondecreasing; the j-th derivative at x_0 is exactly M_jj!κ^j/j^j.
**Lemma 6.** Jensen's formula for a polynomial with leading coefficient κ^l/l!; Cauchy radius t = 1/(κK) ≤ t_0; l! ≤ e√l(l/e)^l. The order of the constants (η, ε, K, C_1, j_1) is right and none depends on A, A′. Average over B′ ∈ [(1−ε)B,B]: the mean of log|B′−a| is least at the midpoint, log(εB/2)−1. The three errors are ≤ ηj/3 each. Correct.
**Lemma 7.** e^{−u} ≤ 1−ue^{−u}; Abel summation uses only D_j ≤ D and the monotonicity of A′; the maximum of (α+L log y)/y is (L/e)e^{α/L}. Correct.
**Proposition 8.** L exists and tends to ∞ by quasianalyticity; limit of the window sum (e+1/c)/q < e; after the window A′(N) ≥ c_1N_0Y^{(N−N_0)/N}. The final N_{A′}(e^{−L}) ≥ ZN_0, N_A(e^{−L}) < N_0. Correct. **Theorem 9:** (a) 1+(q−1)/e < q; (b) q = κ/e, D = 0. Correct.
**Lemma 9, Theorem 7.** A(n)^nM_n ≤ M_{2n}; Fekete; correct. The hypothesis is only the algebra inequality; no regularity is used.
**(8.1).** (f∘φ)^{(j)}(x) depends on the j-jet of f at φ(x) only. Correct.
**Theorem 10 (a).** (S1)–(S3); the admissibility for N_{i−1} < j < C_2α_i (factor 2^j from s′ = s/2 pays for E+t); the ranges (I), (II), (III) cover all integers; in (II) N = ⌈ρ(L+1)⌉−1 ≤ RL_i = N_i. The numbers S_A = 2 and 2.5 are < e. Correct, for every φ.
**Theorem 10 (b).** (8.4) is possible by continuity from (8.3); M′_j ≥ κ_2^jM_j because the partial geometric means of an increasing sequence are at most the total one; (2) uses u < λ; (3) uses log(1/λ) < Ce. m(2) = 2.6 and 1/2+e^{−e/2.6} = 0.8515. Correct.

**Numerics** (`code_audit_A/`, output `results.txt`; evidence only). Recursion of Lemma 1 with upper Riemann sums, 800 random weights: never above 1. Theorem 1, 2 on random polynomials: max e^k|f| = 0.999 on the flat interval, S_A(l,N)/((1+d)e) ≤ 0.61. Theorem 5 (a), (d), 6, 11: no violation on random functions; Remez-extremal polynomials satisfy Theorem 3 with room. Theorem 8, second part, on exact Taylor
coefficients; Lemma 6 for φ = (e^x−1)/(e−1), l ≤ 60; Lemma 7 on 3000 random pairs. Theorem 10 (a): (8.1) against M′_j for all j ≤ 1.2·10^6 in a two-block model. Theorem 10 (b): max N_{A′}/(N_A+1) = 19.8 for K/k = 30 and 300, while for A′ = κ_2A it grows (10.7, 98.0).

## 3. Required fixes

**F1 (Theorem 11, §10, sheet item (4)).** The file says: "So min‖Σc_if_i‖ ≥ c min(1,‖W‖)^{2^{m−1}}. Conversely, ‖W‖ ≤ C(min‖Σc_if_i‖)^{2^{1−m}}." Raise the second inequality to the power 2^{m−1}: it says min‖Σc_if_i‖ ≥ (‖W‖/C)^{2^{m−1}}, which is the first inequality again (‖W‖ is bounded by a constant). So there is no converse in the file, and the
sentence of §10 "it is the right one, by the converse inequality" has no proof. *Required:* delete the sentence "Conversely, …" in the theorem, the last paragraph of its proof, the quoted clause in §10, and "and ‖W‖ ≤ C min_c‖g‖^{2^{1−m}}" in the sheet text. What may be said instead without new work: *in a quasianalytic class W ≢ 0 if and only if f_1,…,f_m are linearly independent*
(proof: if W ≡ 0, take a maximal subfamily with Wronskian ≢ 0, say f_1,…,f_r, 0 ≤ r < m; if r = 0 some f_i is 0; otherwise on an interval where this Wronskian does not vanish every other f_k solves the linear differential equation of order r with the solutions f_1,…,f_r, so it is a linear combination of them there, and on [0,1] by quasianalyticity). So the theorem applies to every linearly independent system of a quasianalytic class;
in a non-quasianalytic class W ≡ 0 is possible for independent functions (disjoint supports).
*Repair (mine, optional; needs a second reader):* a true converse. (i) If A is quasianalytic, then ν := min‖Σc_if_i‖ tends to 0 as ‖W‖ → 0, uniformly for f_i ∈ C_A (C_A is compact in C^{m−1}; a limit with ν > 0 and W ≡ 0 contradicts the statement above). (ii) For m = 2 and A regular: log(1/‖W‖) ≤ 2(N_A(ν)+C)log(C/ν)+3log(1/ν)+C, C = C(g,A(1)).
Proof: let |f_1(x_1)| = ‖f_1‖ ≥ ν; on an interval J ∋ x_1 of length min(1,ν/(2M_1)), |f_1| ≥ ν/2, so with a = f_2(x_1)/f_1(x_1), |f_2−af_1| ≤ 4‖W‖/ν² on J; h = (f_2−af_1)/(1+|a|) is in C_A, ‖h‖ ≥ ν, n_h ≤ N_A(ν), and Theorem 3 gives ν ≤ ‖h‖ ≤ (C/|J|)^{2(N_A(ν)+C)}·4‖W‖/ν². ∎ (For constants that depend on m, A(1),…,A(m) only, the exponent 2^{m−1} is best possible for m = 2: f_1 = 1, f_2 = δ² sin(x/δ).)

**F2 (Theorem 5 (d) for arbitrary A; §10 "This settles the third item").** C_{λA^↑} can be non-quasianalytic although C_A is quasianalytic; then the bound may be +∞. Example: N_0 = 1, α_i = 4^iN_{i−1}, N_i = N_{i−1}+2α_i, A = α_i on (N_{i−1},N_i]: Σ1/A gains 2 on each block, but A^↑(j) ≥ c4^ij there, so Σ1/A^↑ < ∞. *Required:* add "(this is finite for all f only if Σ1/A^↑(j) = ∞, which does not follow from Σ1/A(j) = ∞)", and write
"settles the third item for all classes closed under division; for the others the quotient need not lie in a multiple of any C_{λA}".
The claim that these are *exactly* the classes closed under division: I could not open Siddiqi's paper (the publisher's site refuses automated access); the statement agrees with A. Klotz, arXiv:1201.2938, Theorem 16, and A. Rainer, G. Schindl, RACSAM 110 (2016), 17–32, arXiv:1407.6673, Theorem 1 (there with C^ω ⊂ class and closedness under derivation). For the classes used here I checked the necessity directly:
*if (M_k/k!)^{1/k} is not almost increasing, there is h ∈ C_A, h ≥ 3/8, with 1/h in no class const·C_{λA}.* Proof: let μ_k = M_k/k!. There are i_n < k_n, i_n ≥ n, μ_{i_n}^{1/i_n} ≥ nμ_{k_n}^{1/k_n}, and k_n ≥ 2i_n for large n (for k < 2i the quotient is at most 2e because M_k^{1/k} is nondecreasing). Put B_n = A(i_n), a_n = M_{i_n}B_n^{−i_n} ≤ 1, ε_n = 2^{−n−2}, u = Σε_na_ncos(B_nx), h = (1−u)/2; the functions a_ncos(B_nx) are in C_A.
1/(1−u) = Σu^m is a series of cosines with coefficients ≥ 0, so for even k the k-th derivative at 0 has modulus ≥ 2^{1−m}(ε_na_n)^m(mB_n)^k for every m, n. With m = 2[k_n/(2i_n)], k = mi_n this is 2(ε_n/2)^m(M_{i_n}m^{i_n})^m ≥ (ck_nμ_{i_n}^{1/i_n})^k, while it should be ≤ Kλ^kM_k ≤ (C k_nμ_{k_n}^{1/k_n})^k. ∎ So the sentence is correct; cite Siddiqi without a theorem number, or add this proof.

**F3 (scope of the quotient rule).** The source speaks of "(analytic) quotients", i.e. quotients whose denominator may have zeros that cancel; Novikov–Yakovenko (1997, Lemma 4) bound the Bernstein index of such quotients without a lower bound for the denominator. Theorem 5 treats only |h| ≥ b > 0 on [0,1]. *Required:* say so. Example 5 (c) shows that for Bang degrees some lower bound is unavoidable. The case of cancelling zeros reduces to Theorem 5
(mine, elementary): let h have the zeros a_1,…,a_N in [0,1] (with multiplicity, N ≤ 2n_h by Theorem 2), let f/h extend to a C^∞ function, Π = ∏(x−a_i), f = Πf_1, h = Πh_1. By the integral formula for divided differences |f_1^{(j)}| ≤ M_{N+j}j!/(N+j)!, so (N!/M_N)f_1 and (N!/M_N)h_1 lie in the class of the weight A_N(j) = A(N+j)j/(N+j), and f/h = f_1/h_1. If A(j)/j is nondecreasing, so is A_N(j)/j, and Theorem 5 (d) applies with
b = (N!/M_N)min|h_1|.

**F4 (credits for Theorem 6 and the comparison with the Bernstein degree).** A. Rainer, arXiv:2606.08183, Corollary 1.15 and Proposition 10.3 (inequality of Markov type): ‖f′‖ ≤ 2C_N(N+1)²‖f‖, where N is twice the (rounded) Bang degree of f′ in the shifted class and C_N is explicit, exponential in N for the standard weights. For these weights this gives, like Theorem 6 (a), log(1/‖f‖) ≤ C(n+1). Theorem 6 (a) is simpler, holds for every A, and has the
factor 2; but the direction "n_f in terms of n_{f′}" is not new in substance for regular classes. *Required:* add this reference to §11 and to the sheet. Also add that the analogues for the Bernstein index are D. Novikov, S. Yakovenko, J. London Math. Soc. 56 (1997), Theorem 4 (derivative: B(f) ≤ B(f′)+ρ), Corollary to Lemma 3 (products: B(fg) ≤ C(B(f)+B(g))), Lemma 4 (quotients), Theorem 4′ (h′g−hg′).
These statements were read; they confirm that Theorems 4, 5, 6, 11 are results "in that spirit". (The title of that paper is "A complex analogue …", not "analog".)

**F5 (small corrections).** (a) J. Bruna's paper is Studia Math. 69 (1981), no. 1, 59–68 (not (1980), 61–67). (b) §9, third bullet: the remark on Theorem 8 with φ(x) = x² belongs to another bullet. (c) §10, N144: "every operation named there has a rule, with natural and necessary additional data": necessity is shown by examples for the denominators (5 (c)), for the oscillation (f = ½+εx) and for sums (f = x, −x+εx²); keep to these examples.

**F6 (N145, "What remains").** The remaining question is not only about irregular weights. *Remark (mine, needs a second reader):* Theorem 10 (b) holds also for a *regular* weight. Replace the jump at k_i by A(j) = min(Ck_i(j/k_i)^g, CK_i), k_i < j ≤ K_i, g > 1. Then A(j) ≤ (j/i)^gA(i), A(j) ≥ Cj, and with k_i^+ = k_i(K_i/k_i)^{1/g} the additional Bang sum over (k_i,k_i^+] is at most 1/(C(g−1)). Steps (1), (2) and the admissible class do not change;
(3) works if log(1/λ)+1/(g−1) < Ce, and this is compatible with (8.4) for large g by (8.3) (g ≥ 5 for φ = x+x(1−x)/10). sup_k(M_k/k!)^{1/k} = ∞ because K_i/k_i^+ → ∞. So even within the regular classes of [NSV] there is no criterion in terms of sup A(j)/j.

**F7 (N145, a general positive statement; mine, needs a second reader; recommended for the sheet).** *For every quasianalytic A and every φ there is an admissible quasianalytic A′; hence n_{f∘φ} ≤ Φ(n_f) < ∞ with Φ(n) = N_{A′}(e^{−(n+1)}) depending on A and φ only.* Proof: let Ã(j) = max(A(j),j). In (8.1) M_l/l! ≤ ∏_{i≤l}max(A(i)/i,1), which is nondecreasing in l, so Γ_j ≤ s^{−j}(1+m)^j∏_{i≤j}Ã(i), i.e. A′ = KÃ, K = (1+m)/s, is admissible.
By Cauchy's condensation test Σ2^k/A(2^k) = ∞, hence Σmin(2^k/A(2^k),1) = ∞, hence Σ1/Ã(j) = ∞. ∎ This is the weakest form of the invariance expected in the source, and it holds without exception; the theorems of the file say when Φ can be taken linear.

## 4. Novelty

Searches (21 December 2026, 23:35–24:00 PT): arXiv full text all:"Bang degree" (2 papers, both by Rainer, read for products, quotients, combinations, compositions: none, except the Markov inequality in F4 and, in arXiv:2610.21725, (5.5), a lower bound for polynomial combinations p(x,f(x)) by a determinant of values, a relative of Theorem 11); "Bernstein index" 2; "inverse-closed" with "Carleman" 1; "Dales-Davie" 4; "norm-controlled inversion" 8;
Jaffard with "norm-controlled" 1; Denjoy–Carleman with division 8, with composition 3; quasianalytic with Wronskian 0, with diffeomorphism 7; Carleman classes with composition 4; two web searches. Read: Novikov–Yakovenko 1997 and their survey arXiv:2302.03513, §3; Klotz; Gröchenig–Klotz, Theorem 2.14; Rainer–Schindl 2016, Theorem 1; Feinstein–Kamowitz 2004, Theorem 1.2.

* Theorem 1 (gain of a factor e over Bang's lemma), Lemma 2, Theorem 2 with the unrounded degree: new as far as I can tell; small. N ≤ 2n for the rounded degree is known (Rainer 2023; 2026, Proposition 10.1).
* Theorem 3 is [NSV], Theorem B, with the argument of the source; new is only the normalization. Theorem 4: new as far as I can tell for the Bang degree; for the Bernstein index see F4.
* Theorem 5: the class-level statement is classical (Malliavin, Rudin, Bruna, Siddiqi; Klotz in Banach algebras), and for A(j)/j ↑ ∞ the norm control is Gröchenig–Klotz. The algebras of Jaffard type (off-diagonal decay) are the other main application of that theory; they give nothing for Bang degrees. New: the statement for Bang degrees, which is a corollary.
* Theorem 6 (b), Theorem 11: new as far as I can tell; elementary. Theorem 6 (a): see F4.
* Theorem 8, first part, for algebra weights: Feinstein–Kamowitz 2004, Theorem 1.2 (by scaling). The rest of Theorem 8, Lemmas 6, 7, Theorems 7, 9, 10: new as far as I can tell. Theorem 7 follows from the project's earlier results (weights with A(j)/j bounded or → ∞) and Fekete's lemma; the new substance is in Theorems 9 and 10.

## 5. Is the question answered?

**5.1. N144.** The source: "… obtained useful estimates for the Bernstein degree of linear combinations, products, (analytic) quotients and derivatives of given functions. It seems to be interesting to get results in that spirit for the Bang degree." This asks for results, not for a particular statement. Of the two works cited there I could read Novikov–Yakovenko (Roytvarf's thesis was not accessible); its results are: subadditivity up to a constant for products, a one-sided Rolle inequality for derivatives,
a bound for quotients, and a bound for h′g−hg′. Theorems 4, 6, 5, 11 are the counterparts, with n_f exactly as defined in the source, and examples show that lower bounds for the denominator, the oscillation and some measure of independence are needed. So "solved in the natural reading" is honest, provided the sheet says that the source fixes no statement. *What remains (not part of the question as posed):* constants; products with constants independent of the regularity constant; quotients in classes that are not closed under division; Theorem A of
[NSV] for an interior maximum.

**5.2. N145.** The source: "it looks probable, that Bang's degree has a certain invariance under real analytic diffeomorphisms". The reading of the sheet (a linear bound in some admissible class) is now decided for all algebra weights (Theorem 7) and for all weights with A(j)/j bounded or → ∞ (earlier result); this includes every weight with A(j)/j monotone. The answer is: yes if and only if A(j)/j is bounded; if A(j)/j → ∞ the exact law is the change of the threshold e ↦ κe (earlier result).
For the remaining weights both answers occur, for every φ ∉ {x,1−x}. So the expectation is decided in the natural cases, and there is no uniform answer in the others. I accept "solved in the natural reading", with the sentence that a criterion for weights with oscillating A(j)/j is open. If the word "solved" is to be reserved for a complete classification, the honest alternative is "partial: complete for algebra weights"; I recommend the first form, in line with N143.

## 6. Accepted wording

The text below contains only claims of `constructor_A.md` (after F1–F5). Sentences marked `% [audit]` contain an addition from Section 3 of this report; use them only after a second reader has checked the few lines of proof given there.

### 6.1. Sheet N144

Head:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved in the natural reading (the source
asks for ``results in that spirit'' and fixes no statement): rules for the Bang degree of products (regular classes), quotients
(classes closed under division, denominators bounded away from $0$), derivatives (in both directions) and linear combinations
(through the Wronskian). Examples show that lower bounds for the denominator and for the oscillation, and some measure of
linear independence, cannot be omitted.
```

Section "Our progress":

```latex
\noindent Notation: $A(j)=M_j/M_{j-1}$; $N_A^{(\kappa)}(\varepsilon)$ is the largest $N$ with
$\sum_{\log(1/\varepsilon)<j\le N}1/A(j)<\kappa$ and $N_A=N_A^{(e)}$, so $\mathfrak n_f=N_A(\|f\|_{[0,1]})$; $\mathcal C_{\lambda A}$ is the
class with $\lambda^jM_j$ in place of $M_j$; the class is regular if $\gamma=\sup_{s\ge1}sA'(s)/A(s)<\infty$. All norms are sup norms on
$[0,1]$. The Bang degree depends on $\|f\|$ and on the class only; so each rule consists of a class for the new function and a lower bound for its norm.
\begin{itemize}
\item[(1)] \emph{Products.} Let $\mathcal C_A$ be regular. There is $C=C(\gamma)$ such that for all nonzero $f,g\in\mathcal C_A$ with
finite Bang degrees, $fg\in\mathcal C_{2A}$,
\[
\log\frac1{\|fg\|}\le C(\mathfrak n_f+\mathfrak n_g+1),\qquad
\mathfrak n^{(2A)}_{fg}\le N_A^{(2e)}\bigl(e^{-C(\mathfrak n_f+\mathfrak n_g+1)}\bigr).
\]
In the Cauchy classes $M_j=j!\,r^{-j}$, $r\le1$, this bound is linear in $\mathfrak n_f+\mathfrak n_g$. The proof uses the inequality
$\|f\|_I\le(C|I|/|E|)^{2(\mathfrak n_f+C)}\|f\|_E$ for intervals $I\subset[0,1]$ and measurable $E\subset I$, $|E|>0$, which is
\cite[Theorem~B]{NSV} in a normalization that holds for all $f$.
\item[(2)] \emph{Quotients.} Let $(M_i/i!)^{1/i}\le H(M_k/k!)^{1/k}$ for $1\le i\le k$; these are the classes closed under division by
functions bounded away from $0$ (Rudin, Siddiqi \cite{Sid}; see also \cite{RS16}). If $f,g\in\mathcal C_A$, $f\not\equiv0$ and $|g|\ge b>0$ on
$[0,1]$, then $\frac b2f/g\in\mathcal C_{\lambda A}$ with $\lambda=2H/b$, and its Bang degree there is at most
$N_A^{(\lambda e)}(\frac b2e^{-(\mathfrak n_f+1)})$. The bound $b$ cannot be omitted: for $M_j=j!$, $f=\frac12$, $g=\frac14(x^2+t^2)$ the Bang degrees of
$f,g$ stay bounded as $t\to0$, but in every normalized class that contains it the function $t^2/(x^2+t^2)$ has Bang degree at least $e^{c/t}$.
% [audit] If g has zeros in [0,1] but f/g is smooth, divide f and g by the monic polynomial with the zeros of g; this replaces A by A(N+j)j/(N+j), N the number of zeros.
\item[(3)] \emph{Derivatives.} Let $f\in\mathcal C_A$, $\omega=\max f-\min f>0$. Then $f'/A(1)$ lies in the class of the shifted weight
$A(\cdot+1)$, and its Bang degree $n$ there satisfies
\[
n\le N_A(e^{-l})-1,\quad l=1+\log^+A(1)+\log^+\tfrac1\omega .
\]
Conversely, if $n<\infty$, then $\mathfrak n_f\le N_A(e^{-l'})$ with
$l'=\max\{0,\,2(n+1)+\log\frac{4A(2)}{A(1)},\,n+1+\log\frac8{A(1)}\}$. If $f$ has a zero in $[0,1]$, then $\log\frac1\omega<\mathfrak n_f+1$.
\item[(4)] \emph{Linear combinations.} Let $W$ be the Wronskian of $f_1,\dots,f_m\in\mathcal C_A$, $W\not\equiv0$ (in a quasianalytic
class this means that $f_1,\dots,f_m$ are linearly independent). There is $C=C(m,A(1),\dots,A(m))$ such that for all $c_i$ with
$\sum|c_i|=1$ the function $g=\sum c_if_i\in\mathcal C_A$ satisfies
\[
\log\frac1{\|g\|}\le2^{m-1}\Bigl(\log^+\frac1{\|W\|}+C\Bigr),\qquad\text{hence}\quad
\mathfrak n_g\le N_A\bigl(e^{-2^{m-1}(\log^+(1/\|W\|)+C)}\bigr).
\]
Without such information no bound is possible (Section~\ref{sec:prev}).
\item[(5)] \emph{Zeros.} The multiplicity of each zero of $f$ in $[0,1]$ is at most $\mathfrak n_f$. The number of all zeros is at most
$\mathfrak n_f$ if $|f|$ attains its maximum at an end-point, and at most $2\mathfrak n_f$ in general.
\end{itemize}

\noindent\emph{Proofs in brief.} The basis is a sharper form of Bang's lemma \cite{Ban53}: if $f\in\mathcal C_A$ vanishes at $y$ with all derivatives of
order $<N$, then $|f|\le e^{-k}$ at distance at most $\frac1e\sum_{k\le j\le N}1/A(j)$ from $y$ (one factor $e$ better than in \cite{NSV}). This removes the rounding of
$\log\|f\|^{-1}$ in the proofs of \cite{NSV}. (1) then follows as in \cite[\S4]{NSV}: $|f|$ and $|g|$ are not too small outside a set of measure $<\frac23$.
(2) Fa\`a di Bruno's formula for $1/g$, and $\|f/g\|\ge\|f\|$. (3) The mean value theorem and the shift rule \cite[Lemma~2.8]{Rai1}; Landau's inequality.
(4) Cramer's rule at a maximum point of $|W|$ bounds some derivative $g^{(j)}$, $j<m$, from below; Landau's inequality passes from $g^{(j)}$ to $g$.
(5) Rolle's theorem and a path that meets zeros of $f,f',f'',\dots$ in this order.

\noindent\emph{Novelty and credit.} For the Bernstein degree Novikov and Yakovenko \cite{NYa} prove
$\mathfrak B_{fg}\le C(\mathfrak B_f+\mathfrak B_g)$, a Rolle-type bound of $\mathfrak B_f$ by $\mathfrak B_{f'}$, and bounds for quotients and for $f'g-fg'$; the rules above are the counterparts.
The class part of (2) is classical, and for $A(j)/j\uparrow\infty$ the rule follows from \cite[Theorem~2.14]{GK14}. In regular classes a bound of $\mathfrak n_f$ by the Bang degree
of $f'$ also follows from Rainer's inequality of Markov type \cite[Corollary~1.15]{Rai1}. The bound $2n$ for the number of zeros, with a rounded degree, is \cite[Proposition~10.1]{Rai1}. As far as we can tell the other statements are new.

\noindent\emph{What remains open} (beyond the question of the source). Constants; products with constants that do not depend on $\gamma$; quotients in classes that are not closed under division,
where $f/g$ need not lie in a multiple of any $\mathcal C_{\lambda A}$; the bound $\mathfrak n_f$ for the number of zeros when $|f|$ has its maximum inside $(0,1)$.
```

New references: `\bibitem{Sid} J.~A.~Siddiqi, \emph{Inverse-closed Carleman algebras of infinitely differentiable functions}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{109} (1990), no.~2, 357--367, DOI 10.1090/S0002-9939-1990-1007512-4.` and `\bibitem{RS16} A.~Rainer, G.~Schindl, \emph{Equivalence of stability properties for ultradifferentiable function classes}, RACSAM \textbf{110} (2016), no.~1, 17--32, DOI 10.1007/s13398-014-0216-0, arXiv:1407.6673.` In `\bibitem{NYa}`: "A complex analogue …".
In "Previous results" shorten the item on quotients (it is now contained in (2)); the reasons for UNCLEAR stay. Index: `literature_status: UNCLEAR`, `progress: full`, `result: solved`.

### 6.2. Sheet N145

Head:

```latex
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved in the natural reading (the source states
an expectation without a precise form). For all weights with $\frac{M_{i+j}}{(i+j)!}\ge\frac{M_i}{i!}\frac{M_j}{j!}$, and for all weights for which $A(j)/j$ is bounded or tends to
$\infty$ (so whenever $A(j)/j$ is monotone), a linear bound $\mathfrak n_{f\circ\varphi}\le C\mathfrak n_f+C'$ holds in some admissible class iff $\sup_jA(j)/j<\infty$; if $A(j)/j\to\infty$, the exact law is the change of threshold
$e\mapsto\kappa e$, $\kappa=\max|\varphi'|$. For the other logarithmically convex weights both cases occur, for every $\varphi\notin\{x,1-x\}$; a criterion for them is open.
```

Additional items after (1)–(4) of the present sheet (items (1)–(4) stay; in (3) replace "Dichotomy" by "Dichotomy for bounded or divergent $A(j)/j$"):

```latex
\item[(5)] \emph{Algebra weights.} Let $\sum1/A(j)=\infty$, $\varphi\notin\{x,1-x\}$ and $\frac{M_{i+j}}{(i+j)!}\ge\frac{M_i}{i!}\frac{M_j}{j!}$ for all $i,j$.
Then a linear bound holds in some admissible class iff $\sup_jA(j)/j<\infty$, iff $\sup_k(M_k/k!)^{1/k}<\infty$. (By Fekete's lemma $A(j)/j$ is bounded or tends to $\infty$.)
\item[(6)] \emph{Large weights.} For $\varphi\notin\{x,1-x\}$ there is $C_1(\varphi)$ such that no admissible class has a linear bound if $\sum1/A(j)=\infty$, $\sup_jA(j)/j=\infty$ and
$A(j)\ge C_1(\varphi)j$ for all large $j$. The same holds if $A(j)\ge cj$ for all large $j$, $c>0$, and $\kappa>e+1/c$.
\item[(7)] \emph{No dichotomy in general.} For every $\varphi\notin\{x,1-x\}$ there is a quasianalytic logarithmically convex class with
$\sup_k(M_k/k!)^{1/k}=\infty$ for which some admissible class has a linear bound. For $\varphi(x)=x+x(1-x)/10$ there is such a class with $0<\liminf_jA(j)/j<\infty$.
So $\sup_jA(j)/j=\infty$ does not decide the question.
\item[(8)] \emph{Lower bound for every weight.} For every positive sequence $(M_j)$, every $C^\infty$ diffeomorphism $\varphi\notin\{x,1-x\}$, every $q<\kappa$ and every $C$ there is $j$ with
$\sup\{\|(f\circ\varphi)^{(j)}\|:\|f^{(i)}\|\le M_i\ \forall i\}>Cq^jM_j$; if $(M_j)$ is logarithmically convex, the supremum is at least $(\kappa/e)^jM_j$ for every $j$.
% [audit] \item[(9)] \emph{A bound in every class.} For every quasianalytic $\mathcal C_A$ the class with $A'(j)=K\max(A(j),j)$, $K=K(\varphi)$, is admissible and quasianalytic; so $\mathfrak n_{f\circ\varphi}\le\Phi_{A,\varphi}(\mathfrak n_f)<\infty$.
```

Replace "What remains" by:

```latex
\noindent\emph{What remains open.} A criterion for the linear bound for logarithmically convex weights with $\sup_jA(j)/j=\infty$ and $\liminf_jA(j)/j<C_1(\varphi)$. By (6) and (7)
it cannot depend on $\sup_jA(j)/j$ or $\sup_k(M_k/k!)^{1/k}$ alone.
```

Proofs in brief (to be added): "(5) combines (1), (2) with Fekete's lemma. (6): Jensen's formula for the coefficients of $e^{iB(\varphi(x_0+z)-\varphi(x_0))}$ as polynomials in $B$ gives $M'_j\ge q^jM_j$ as soon as $A(j)\ge C_1j$; the window lemma, with an explicit error term, and one spurt of $A$ after a critical window finish the proof. (7): composition costs only the factor $j!\,s^{-j}$ when $M_j$ is
much smaller than $j!$ before a long critical window. (8): iteration of a map with a repelling fixed point (as in \cite{FK04}), and powers of a sine." Credit for (8), first part, for algebra weights: \cite[Theorem~1.2]{FK04}, already on the sheet. Index: `literature_status: UNCLEAR`, `progress: full`, `result: solved` (see 5.2 for the alternative `partial`).

### 6.3. Consequences for other sheets

* N143, "Previous results": "Whether Theorem B holds as stated when n_f ≥ 1 and log‖f‖^{−1} ∉ ℤ is not settled here" can be completed by: "with 2(n_f+C(γ)) in place of 2n_f it holds in every regular class (N144)".
* N145, remark on Theorem A in the restatement: the bound 2n holds with the unrounded n_f, and n_f is right when |f| has its maximum at an end-point (N144, (5)).
