Curated by Paata Ivanisvili

# Blind reconstruction Q (target beurling-sharp): the largest level sets for an arbitrary sequence of degrees, Q1–Q4

22 December 2026, times in PT. Start 15:59. First version with all proofs 16:09; after it only the literature section, one remark in Section 3 and wording were added.

## 0. Verdicts

| Statement | Verdict | Level | Section |
|---|---|---|---|
| **Q1** | **VALID**, explicit recursion (1.1) and functions, complete proof; one function serves all j | 1 | 1 |
| **Q2** | **VALID**, direct consequence of Theorem 4 and (S1) | 1 | 2 |
| **Q3** | **VALID**, complete proof from Theorems 1 (1), 4 and Q1 | 1 | 3 |
| **Q4** | **CORRECT ONLY WITH A QUALIFICATION.** It is right for the two one-step functions. It is not right as a statement about M_j: the recursion of Q1 is one for the numbers ρ_j, not for M_j, and b_j is in general not comparable with a_j (proved in 4.2). Corrected wording in 4.4 | 1 | 4 |

**Files read.** The rules, `blind_statements_Q.md` (md5 8326f5702bc8599ca7b718118807af13), and of the sheet N148 only: the statement of the problem, the paragraph "Setting" (definitions), and the statements of Theorem 1 and Theorem 4. To find these places I printed the line numbers of the headings (cut to 150 characters); so I saw the first words of the statements of Theorems 2 and 3 and of the proofs. A search for the place of "What remains", which I wanted to avoid, showed me its first words, "Two-sided bounds", and nothing else of it. No other file of the target folder was opened and the folder was not listed. I had no earlier part in N148.

*Notation.* L_j(f) = {|f| ≤ e^{−βn_j}}; M_j is nonincreasing in j, because L_{j+1}(f) ⊂ L_j(f). In Q2–Q4 c ∈ (0,1) is one absolute constant that serves in Theorem 4 and in (S1).

---

## 1. Q1

**1.1. The recursion.** b_1 = 1 and, with ρ_j = e^{−b_j},

(1.1) b_{j+1} = min(R_jb_j, b_j+3+32βe^{b_j}) if R_j ≥ 80β/ρ_j; b_{j+1} = R_jb_j if R_j < 80β/ρ_j.

So b_j increases, ρ_j ≤ 1/e, and b_j depends only on β and R_1,…,R_{j−1}.

**1.2. A polynomial.** *Let 0 < ρ ≤ 1/e, k = ⌈2π/ρ⌉ and p ≥ 1. There is a trigonometric polynomial φ of degree 4pk with 0 ≤ φ ≤ 1,*
 (i) φ ≤ 4^{−p} *for ρ ≤ |x| ≤ π,* (ii) 1−φ(x) ≤ (8|x|/ρ)^{2p} *for all |x| ≤ π.*
*Proof.* Let D(x) = (2k+1)^{−1}Σ_{|l|≤k}cos lx = sin((k+½)x)/((2k+1)sin(x/2)) and u = D², 0 ≤ u ≤ 1. For ρ ≤ |x| ≤ π, |D| ≤ π/((2k+1)|x|) ≤ ¼, so u ≤ 1/16. Moreover 1−D(x) ≤ (2k+1)^{−1}Σ_{|l|≤k}l²x²/2 = k(k+1)x²/6 and 1−u ≤ 2(1−D) ≤ k(k+1)x²/3 ≤ 16x²/ρ², because k ≤ 6.66/ρ and k+1 ≤ 7.03/ρ. Let q(t) = Σ_{i=p}^{2p}C(2p,i)t^i(1−t)^{2p−i}. On [0,1]: 0 ≤ q ≤ 1, q(t) ≤ 4^pt^p, and 1−q(t) = Σ_{i<p}C(2p,i)t^i(1−t)^{2p−i} ≤ 4^p(1−t)^p. Then φ = q(u) has all properties. ∎

**1.3. The functions.** f_1(x) = sin^{2n_1}(x/2), of degree n_1. If b_{j+1} = R_jb_j in (1.1), let f_{j+1} = f_j (*step A*). Otherwise let f_{j+1} = f_j·(1−φ_{j+1}), where φ_{j+1} is the polynomial of 1.2 for ρ = ρ_j and p = ⌊n_{j+1}ρ_j/54⌋ (*step B*). All f_j satisfy 0 ≤ f_{j+1} ≤ f_j ≤ 1.

**Claim.** deg f_j ≤ n_j, ‖f_{j+1}−f_j‖ ≤ ¼e^{−βn_j}, and
(★_j) f_j(x) ≤ ¼|x|^{βn_j/b_j} for |x| ≤ ρ_j. *In particular f_j ≤ ¼e^{−βn_j} for |x| ≤ ρ_j.*

*Proof.* (★_1): f_1(x) ≤ (|x|/2)^{2n_1} ≤ ¼|x|^{2n_1}, and βn_1/b_1 = βn_1 ≤ 2n_1.
*Step A.* f_{j+1} = f_j, and βn_{j+1}/b_{j+1} = βn_j/b_j; so (★_{j+1}) is (★_j) on a smaller interval.
*Step B.* Here n_{j+1}ρ_j = R_jn_jρ_j ≥ 80βn_j ≥ 400, hence

(1.2) p ≥ n_{j+1}ρ_j/54−1 ≥ n_{j+1}ρ_j/63 ≥ 1.26βn_j.

*Degree.* k ≤ 6.66/ρ_j, so deg φ_{j+1} = 4pk ≤ 26.7p/ρ_j ≤ n_{j+1}/2, and deg f_j ≤ n_j ≤ n_{j+1}/2.
*Difference.* f_j−f_{j+1} = f_jφ_{j+1}. For |x| ≤ ρ_j this is ≤ f_j ≤ ¼e^{−βn_j}. For |x| ≥ ρ_j it is ≤ 4^{−p} ≤ e^{−1.74βn_j} ≤ ¼e^{−βn_j}, since βn_j ≥ 5.
*(★_{j+1}).* Let |x| ≤ ρ_{j+1} and y = log(1/|x|) ≥ b_{j+1}. By 1.2 (ii) f_{j+1}(x) ≤ f_j(x)(8|x|/ρ_j)^{2p} ≤ ¼exp(−2p(y−b_j−log 8)). We need 2p(y−b_j−log 8) ≥ βn_{j+1}y/b_{j+1} for y ≥ b_{j+1}. By (1.2) βn_{j+1}/(2p) ≤ 32βe^{b_j}, and so b_{j+1} ≥ b_j+log 8+βn_{j+1}/(2p). This is the inequality for y = b_{j+1}. It also shows 2p ≥ βn_{j+1}/b_{j+1}, so the difference of the two sides increases with y. ∎

**1.4. Conclusion.** Since βn_{l+1} ≥ 2βn_l and βn_l ≥ 5, Σ_{l≥i}¼e^{−βn_l} ≤ 0.26e^{−βn_i}. So f_j converges uniformly to a function f with 0 ≤ f ≤ f_j, ‖f−f_i‖ ≤ 0.26e^{−βn_i} for all i, and ‖f‖ ≥ 1−0.26e^{−5} ≥ 0.99. Let F = f/‖f‖. For n ≥ n_i, E_n(F) ≤ ‖f−f_i‖/‖f‖ ≤ e^{−βn_i}, so F ∈ 𝓕. For |x| ≤ ρ_j, 0 ≤ F ≤ f_j/0.99 ≤ e^{−βn_j}. Hence |L_j(F)| ≥ 2ρ_j and M_j ≥ 2ρ_j for all j. ∎

By (1.1) one of the inequalities b_{j+1} ≤ R_jb_j, b_{j+1} ≤ b_j+3+32βe^{b_j} holds (with equality), and the second one is used only if R_j ≥ 80β/ρ_j. This is Q1. Moreover

(1.3) a_j ≤ b_j ≤ n_j/n_1 for all j (as b_{j+1} ≤ R_jb_j always).

(The condition n_1 ≥ 480 was not needed.)

## 2. Q2

Let M_j ≤ cβ², R_j ≥ 8 and f ∈ 𝓕 with m′ = |L_{j+1}(f)| > 0. Put n = n_j, n′ = n_{j+1}, ℓ = βn_j, ℓ′ = βn_{j+1}. Then 5 ≤ ℓ ≤ 2n, βn′ ≤ ℓ′ ≤ 2n′, ℓ′ = R_jℓ ≥ 8ℓ, E_{n′}(f) ≤ e^{−ℓ′}, and m = |L_j(f)| satisfies 0 < m′ ≤ m ≤ M_j ≤ cβ². So Theorem 4 and (S1) apply. The functions min(R_j,m^{−1/2})log(1/m) and min(R_j,1/m) do not increase with m on (0,1), so

 log(1/m′) ≥ cβ min(R_j,e^{a_j/2})a_j and log(1/m′) ≥ cβ min(R_j,e^{a_j}).

The right sides do not depend on f. Taking the supremum of m′ over f we get both bounds for a_{j+1}. For R_j ≤ e^{a_j/2} the first one is a_{j+1} ≥ cβR_ja_j. ∎

(2.1) *The same proof works for any two indices i < k with n_k ≥ 8n_i and M_i ≤ cβ²:* a_k ≥ cβ min(n_k/n_i,e^{a_i/2})a_i.

## 3. Q3

β and K are fixed; we may assume K ≥ 2. *Upper bound:* a_j ≤ n_j by (1.3).

**3.1.** *a_j → ∞, for every sequence:* log(C/M_j) ≥ exp(β(j−1)/(2C)−1). Every f ∈ 𝓕 is admissible for n_0 = n_1 and λ_n = βn_i, n_i ≤ n < n_{i+1}. As βn_i ≤ n,
 S(βn_j) ≥ Σ_{i<j}βn_iΣ_{n_i≤n<n_{i+1}}n^{−2} ≥ Σ_{i<j}βn_i(1/n_i−1/n_{i+1}) ≥ β(j−1)/2.
Theorem 1 (1) with Λ = βn_j and E = L_j(f) gives β(j−1)/2 ≤ C+C log log(C/|L_j(f)|) if |L_j(f)| > 0.

**3.2. Lower bound.** Let H ≥ 8 be a number with cβH ≥ 4K. Choose i_0 such that for all i ≥ i_0: M_i ≤ cβ², cβe^{a_i/2} ≥ 4K, a_i ≥ 1 and n_i ≥ H. Let i_{s+1} be the least index k with n_k ≥ Hn_{i_s}. Put N_s = n_{i_s}, A_s = a_{i_s}, Q_s = N_{s+1}/N_s ≥ H. The index i_{s+1}−1 has a degree < HN_s; so N_{s+1} ≤ (HN_s)^K ≤ N_s^{2K}.
By (2.1), A_{s+1} ≥ cβ min(H,e^{A_s/2})A_s ≥ 4KA_s, while log N_{s+1} ≤ 2K log N_s. So A_s/log N_s at least doubles in each step, and for s ≥ s_1 we have A_s ≥ 4K log N_s, that is e^{A_s/2} ≥ N_s^{2K} ≥ Q_s. For these s (2.1) gives A_{s+1} ≥ cβQ_sA_s. Hence

 A_s ≥ (cβ)^{s−s_1}N_s/N_{s_1} ≥ (N_s/N_{s_1})^{1−κ}, κ = log(1/(cβ))/log H,

because H^{s−s_1} ≤ N_s/N_{s_1}. If i_s ≤ j < i_{s+1}, then n_j < HN_s and a_j ≥ A_s. So liminf log a_j/log n_j ≥ 1−κ. H can be taken as large as we like, so liminf log a_j/log n_j ≥ 1. With the upper bound, a_j = n_j^{1+o(1)}. ∎

(All numbers in this proof, i_0, s_1 and N_{s_1}, are bounded in terms of β, K, H and n_1. So the o(1) depends only on β, K, n_1 and n_j, not on the sequence. The factor cβ is lost once in each step. For this reason one must pass to a subsequence with large ratios: with R_j ≥ 2 only, a loss in every step would cost a power of n_j.)

## 4. Q4

**4.1. What is right: the two one-step functions.** For x > 0, R ≥ 2 let U(x) = min(Rx, x+3+32βe^x) if R ≥ 80βe^x and U(x) = Rx otherwise, and let V(x) be the larger one of cβ min(R,e^{x/2})x and cβ min(R,e^x). Then b_{j+1} = U(b_j), and a_{j+1} ≥ V(a_j) if M_j ≤ cβ², R_j ≥ 8. For e^{−x} ≤ cβ² and R ≥ 8:
- R ≤ e^{x/2}: U ≤ Rx and V ≥ cβRx; so U/V ≤ 1/(cβ).
- e^{x/2} < R < 80βe^x: V ≥ cβ min(R,e^x) ≥ cβR/80 and x < 2log R; so U/V ≤ 160 log R/(cβ).
- R ≥ 80βe^x, R > e^{x/2}: U ≤ (4+32β)e^x and V ≥ cβ min(1,80β)e^x; so U/V ≤ C/β².

So for the same argument the functions agree up to a factor that depends only on β, except in the window e^{x/2} ≤ R ≤ 80βe^x, where a factor C log R/β remains. For 2 ≤ R_j < 8 Q2 says nothing, but a_{j+1} ≥ a_j is trivial, and U(x) ≤ 8x. In this sense the summary is correct. The factors concern log(1/M), not M.

**4.2. What is not right: a statement about M_j.** Q1 gives a_{j+1} ≤ b_{j+1} = U(b_j), and not a_{j+1} ≤ C_βU(a_j). To get the latter, one would have to start from a nearly extremal function for M_j, and it is not known (to me) whether its level set contains an interval of comparable length. Nothing in Q1 or Q2 does this. And b_j cannot be replaced by a_j:

**Proposition.** *Let β ≤ 1/30, j_0 = ⌊1/(15β)⌋ (so j_0 ≥ 2), and let R_j ≥ 80e^{b_j} for all j, so that b_{j+1} = b_j+3+32βe^{b_j}. Then a_j ≤ b_{j−j_0+1} for all j ≥ j_0. In particular, for large j, a_j > 0 (by 3.1) and b_j/a_j ≥ b_j/b_{j−1} → ∞.*
*Proof.* Use Theorem 1 (2) for λ′_n = βn_i+2 (n_i ≤ n < n_{i+1}) and Λ′ = βn_{j_0}+2. As βn_i ≥ 5 and Σ_{n≥N}n^{−2} ≤ 1.003/N for N ≥ 480, S(Λ′) ≤ Σ_{i≤j_0}1.4βn_i·1.003/n_i ≤ 1.405βj_0 ≤ 1/10. So there is g_0 with ‖g_0‖ = 1, E_n(g_0) ≤ e^{−2}e^{−βn_i} for n ≥ n_i, and |g_0| ≤ e^{−2}e^{−βn_{j_0}} on the arc |x−π| ≤ π/2. We may assume that g_0 is real (multiply by a constant such that g_0 = 1 at some point, and take the real part). Let g be its best approximation in 𝒯_{n_{j_0}}; |g| ≤ 0.271e^{−βn_{j_0}} on the arc. Now make the steps B of 1.3 at the point π, starting with g at the index j_0 and with b′_{j_0} = 1, that is b′_j = b_{j−j_0+1} (they are allowed, because b′_j ≤ b_j): g_{j_0} = g, g_{j+1} = g_j(1−φ_{j+1}(·−π)). As in 1.3, |g_j| ≤ 0.271e^{−βn_j} for |x−π| ≤ e^{−b′_j}, and ‖g_{j+1}−g_j‖ ≤ 0.271e^{−βn_j}. So for j ≥ j_0: ‖g_j‖ ≥ 0.99; E_{n_i}(g_j) ≤ 0.28e^{−βn_i} for i ≥ j_0; and E_{n_i}(g_j) ≤ ‖g_j−g‖+‖g−g_0‖+E_{n_i}(g_0) ≤ 0.15e^{−βn_i} for i < j_0. Hence g_j/‖g_j‖ ∈ 𝓕 and M_j ≥ 2e^{−b′_j}. ∎

So the constant factors in the exponent are not harmless: at a step with b_{j+1} ≈ 32βe^{b_j} a factor in b_j becomes a power in e^{b_j}. For very large gaps the quotient of the upper and the lower bound for a_j that follow from Q1 and Q2 is unbounded as j → ∞, for every β.

I neither proved nor refuted a_{j+1} ≤ C_βU(a_j) for the true numbers a_j.

**4.3. What does follow about M_j.** (a) For moderate gaps, Q3. (b) For very large gaps M_j is known up to a bounded shift of the index: *if R_j ≥ 80e^{b_j} for all j, there is s = s(β) with* b_{j−s} ≤ a_j ≤ b_j *for j > s.* Proof: let D = D(β) satisfy cβe^D ≥ 36+D and e^{−D} ≤ cβ². By 3.1 there is s = s(β) with a_j ≥ 1+D for j ≥ 1+s. Then a_{j+s} ≥ b_j+D for all j ≥ 1: this holds for j = 1, and since e^{a_{j+s}} ≤ e^{b_{j+s}} ≤ R_{j+s}, Q2 gives a_{j+s+1} ≥ cβe^{a_{j+s}} ≥ cβe^De^{b_j} ≥ (36+D)e^{b_j} ≥ b_j+3+32βe^{b_j}+D = b_{j+1}+D. ∎

**4.4. Corrected wording.** "The upper bounds b_j of Q1 and the numbers a_j = log(1/M_j) satisfy b_{j+1} = U_j(b_j) and (if M_j ≤ cβ², R_j ≥ 8) a_{j+1} ≥ V_j(a_j), where the explicit functions U_j and V_j agree up to a factor that depends on β only, except for arguments x with e^{x/2} ≤ R_j ≤ Ce^x, where they agree up to a factor C_βlog R_j. This does not determine a_j up to a factor, since a_j ≤ b_j is the only relation between the two sequences that Q1 and Q2 give, and errors are exponentiated in the steps with R_j ≥ Ce^{a_j}; it gives a_j = n_j^{1+o(1)} for moderate gaps, and a_j up to a bounded shift of the index for very large gaps."

## 5. Tests (evidence only, `code_blind_Q/check_Q.py`, output `check_Q.txt`)

- *1.2, 1.3:* six steps B with β = 1, 0.5, 0.05 (one of them a second step, R = 16909, b from 8.3 to 6775), in 60 digits on 120 points each: (i), (ii), the bound for the difference and (★) hold, with much room.
- *4.1* with c = 1, 40000 random (β,x,R): β²U/V ≤ 35 outside the window, βU/(V log R) ≤ 59 in it.

## 6. Literature (searched 16:10–16:12, after the first version was on file; six arXiv queries, one web search; no result came from a copy of this repository)

- A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic functions*, arXiv:math/0301217 (Math. Scand.), the source of the sheet; read in the extracts of the search result. Theorem A there: if R_j → ∞, the quotient of log|{|f| ≤ E*_{n_{j+1}}}| and log|{|f| ≤ E*_{n_j}}| tends to ∞. This is a qualitative form of Q2 for one function. Theorem B there: for given φ, ψ → 0 there are a function *and a sequence* (n_j) with E_{n_j}(f) ≤ ψ(n_j) and |f| ≤ e^{−n_j} for |x| ≤ φ(n_j). In Q1 the sequence is given, and the size of the level set depends on it.
- Polynomials as in 1.2 are standard ("fast decreasing polynomials", Ivanov and Totik; the search gave only later papers on them).
- I found nothing on the largest level sets M_j for a given sequence, and no two-sided bound for them. *Verdict:* Q1–Q3 are new as far as this very short search can tell.
