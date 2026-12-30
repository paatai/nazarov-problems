Curated by Paata Ivanisvili

# N162, B7: hostile audit of `n162_B7_audit_version.md` (md5 43a177755d6ccec3049dfb1761fca4d4)

Started Wednesday 30 December 2026, 10:20 PT. STATUS: final version (seven cosmetic remarks, no fix needed for the validity).

## 0. Verdicts (final)

| Claim | Verdict |
|---|---|
| Proposition 1 (identities) | VALID |
| Theorem 1 (all infinite compact K) | VALID |
| Theorem 2 (uniformly perfect K) | VALID |

## 1. Table: step, what I checked, result

First pass, line by line. Every formula was recomputed by hand.

| Step | What I checked | Result |
|---|---|---|
| Setup | all x_i distinct (w_t(x_t) ≠ 0), k(i,l) ∈ [0,log 1/ε], also k(i,i); diam K ≤ 1 is used for the signs | ok |
| Lemma 1 | infimum attained on a circle \|z−x_i\| = 2ε or u constant; circle of radius 20ε meets no other open disc of radius 2ε; W(z_0) = −a log 10, W(x_i) = u[i]+m−a log 20; Harnack factor (20−2)/(20+2) = 9/11; log 10 = 2.3026 < (9/11)log 20 = 2.4511 | ok; the margin is small but strict |
| Lemma 2(a) | kernel of A trivial by Lemma 1 for ±u; π^z_i is the function with coefficient sum 0 and regularised values δ_il; c^S has coefficient sum −1 and regularised values 0; both have sum ≤ 0, so Lemma 1 applies | signs ok |
| Lemma 2(b) | G^S = log 1/\|z−y\| − (k_y,1)A^{-1}(k_z,1)^T, symmetric; coefficient sum 1−1 = 0; Lemma 1 with a small radius at y | ok |
| Lemma 3 | insertion in (2.1) at l ∈ S and at m; lower bound log 20 from G^S ≥ 0 on \|z−x_m\| = 20ε | ok |
| (2.2) | c_s ≤ log 1/ε from (2.1) with \|x_s−x_l\| ≤ 1; λ_s = log 1/ε + c_s − (sum ≥ 0) | ok |
| (2.4) | D(l,t) contains M_t−M_l, not log\|w_l(x_l)\|; the difference is h_l(x_l) ∈ [0,ℓ] | ok |
| Prop. 1(a) | induction on s with Lemma 3 for S = S_s, m = s | ok |
| (2.5)–(2.7), (b), (c) | recomputed; the jump at time l is −p_l(λ_l−c_l), the self-energy term at l = j is log 1/ε | ok |
| Lemma 4 | mean of h_t[l] over π^z, z = x_i, S = {0,…,t−1}; needs c^S ≥ 0 and h_0 = 0; h_t[l] = log(‖w_t‖/\|w_t′(x_l)\|)+log 1/ε | ok |
| 3.1 | dropped terms have the right sign; h_N(x_N) ≤ ℓ is counted as ℓp_j; p_tP_{ts} = P(both visited) | ok |
| (3.2) | s−t_0 < 2^{k_1+1} ≤ 2^{k_1−k_2+1}(N−s) | ok |
| (3.3) | pairs with equal [a]: p_{t_q}/p_{t_r} > 1/2; m = 1+[(2X′/Lam)^{1/2}]; Cauchy–Schwarz three times; rare nodes cost ≤ Lam/N ≤ Lam·I | ok |
| (3.4), (3.5) | definition of W_i covers the three comparisons used; concavity of log on the event; Σθlog(1/θ) ≤ kap(1+log₂kap) | ok |
| 3.4 | AM–GM steps, elimination of Q, L_0, Gam; self-bounding of Hmax | ok, see Section 3 |
| Section 4 | separation, Bernstein–Walsh, maximum principle | ok |

## 2. Issues (fatal / to be fixed / cosmetic) with fixes

Fatal: none. To be fixed: none. Cosmetic:
1. Section 4, first line: scaling K → aK multiplies ‖w_n‖/|w_n′(x_k)| by a and does not change Λ_n. Replace "up to a factor C^{log n}" by "up to a constant factor".
2. Idea paragraph: "p_s can hardly increase" is true only in the mean and on a logarithmic scale; write "the mean of log₂ of the largest increase of p along the path within a block, or from one visited block to the next, is O(log(L_N log N)), averaged over the blocks".
3. Theorem 1: the dependence on ℓ can be stated: C(ℓ) = C(1+ℓ)²log(2+ℓ), C absolute (Section 3.3 below).
4. Section 3.2: say that X, V, Q, Gam contain the rare nodes, and that leaving out the rare records makes X smaller; so (3.2) may be used for the remaining records.
5. Section 3.4, sentence "The same holds for D(l,t)": add "with t in place of N in the definitions of kap, B_k and rare; for t = 1 there is one block, and (3.5) holds because kap+1 ≤ 2kap".
6. Section 6: the fact "uniformly perfect ⇒ Hölder" is not in Pommerenke's paper in this form. Pommerenke (1979): cap(K ∩ D̄(a,r)) ≥ cr; from this the Hölder estimate follows by iteration of max_{D(a,r/2)}g ≤ (1−q)max_{D(a,r)}g. Reference used by Andrievskii–Nazarov: Carleson–Totik, Acta Sci. Math. 70 (2004), 562–563.
7. "Infinite" is not needed: K may be finite with more than N points.

## 3. The points that decide the validity, own derivations

### 3.1 Identity (c), derived in a different way

Fix t_0 and look at ONE function on the later nodes, f = h_{t_0}, f(x_i) = M_{t_0}+Σ_{l<t_0}log 1/|x_i−x_l|. The law of the position changes only at records: from ν_t to ν_{t+1} the mass p_t at x_t is replaced by p_tπ^t. For every l < t
 Σ_iπ^t_i log 1/|x_i−x_l| − log 1/|x_t−x_l| = c_t − G_t(t,l) (definition of G). (A1)
Hence Σν_{t_1}f = y_{t_0} + Σ_{t_0≤t<t_1}p_tΣ_{l<t_0}(c_t−G_t(t,l)). (A2)
This is trivial telescoping. Now h_t = f+const+Σ_{t_0≤l<t}log 1/|·−x_l|, so by (A1), summed over all l < t,
 Σ_iπ^t_ih_t(x_i) − h_t(x_t) = Σ_{l<t_0}(c_t−G_t(t,l)) + Σ_{t_0≤l<t}(c_t−G_t(t,l)). (A3)
Solve (A3) for the first sum and insert it in (A2): this is exactly (c). The constants M_t cancel; (c) holds for arbitrary numbers M_t.
*Meaning.* At a record t the level h_t(x_t) is ≤ ℓ (τ-Leja property) and after the jump it is ≥ 0. So the fixed function f grows in the mean by at least p_t(Σ_{t_0≤l<t}(G_t(t,l)−c_t)−ℓ) at the time t, and in total f stays ≤ Hmax. This gives the second line of 3.1, and it shows where the hypotheses enter: only h_t(x_t) ≤ ℓ, h ≥ 0, and Lemma 4.
The laws ν_t are laws at the stopping times "first record ≥ t" of one chain; no independence is used. P(t and s visited) = p_tP_{ts} is the Markov property at the deterministic state t.

### 3.2 Is the closing circular?

No. For fixed N the number Hmax = ℓ+max(0,max_{l<t≤N}(D(l,t)+log 1/ε)) is the maximum of finitely many finite numbers (the nodes are distinct). The estimate (3.9) is proved for every pair (l,t), t ≤ N, separately, always with this one Hmax, the same ε and Lam: in the chain from l to t the levels h_{t_0}(x_i) with t_0 < i ≤ t occur, and Lemma 4 bounds all of them by Hmax. Taking the maximum gives Hmax ≤ α+β·Hmax^{1/2}, hence Hmax ≤ 2α+β². There is no induction in N and no smallness condition. All D(l,t), l < t ≤ N, are bounded at the same time.

### 3.3 Counting of cells, and the dependence on ℓ (recomputed)

Call a pair (block k, integer v) a cell; a record s lies in the cell (k,[a(s)]). Inside one cell p varies by a factor < 2, so by (3.1) n records in a cell cost at least about n²/4 in X, i.e. a cell carries at most Lam+2(2LamX′)^{1/2} of Σλ. The number of cells on a path is ≤ Σ_i(2+osc_i a), and a goes from 0 to at most 2log₂N, so it is large only if a also goes down much, i.e. if p_s/p_t is large for some records t < s in the same block or in two consecutive visited blocks. "p can hardly increase" means precisely this: E max(p_s/p_t) ≤ (1/P(event))·(Hmax+ℓV+2^{k_1−k_2+1}Gam), so the mean of log₂ of this maximum is O(log(L_N log N)) per visited block, plus the terms with θ and k_1−k_2. The text uses only this mean statement (never a pointwise one), and Jensen's inequality is applied conditionally on the event that B_{k_1}, B_{k_2} are consecutive visited blocks; the loss Σθlog₂(1/θ) is computed correctly. The factor 2^{k_1−k_2} from jumps over blocks costs only Σθ(k_1−k_2) ≤ kap.

*Dependence on ℓ.* With b = 1+ℓ and a_0 = Lam·kap the steps of 3.4 give, C absolute: L_0 ≤ C log₂(2+b+kap+E_1+Hmax+Gam), E_1 ≤ Ca_0(Λ+log₂(1+Gam)) with Λ = log₂(2+b+a_0+Hmax), D+log 1/ε ≤ Cb²a_0Λ+Cb(a_0·kap·Hmax·Λ)^{1/2}, so Hmax ≤ Cb²a_0·kap·Λ and
 max_{l<t≤N}D(l,t) ≤ C(1+ℓ)²·Lam·kap²·log₂(2+ℓ+Lam·kap).
So one may take C(ℓ) = C(1+ℓ)²log(2+ℓ) with an absolute C. For fixed τ nothing depends on K except δ_N.

### 3.4 The points of the task, short answers

1. Lemma 1: correct; the condition is log 10 < (9/11)log 20 (2.3026 < 2.4511). The circles are 2ε (discs), 20ε (Harnack), 22ε (separation). See also Section 5: at 10ε the signs fail, at 22ε they are right.
2. Signs in Lemma 2: correct. For π one needs Σa = 0, for c one needs Σa = −1 ≤ 0; both are allowed in Lemma 1.
3. Identity (c), stopped laws: Section 3.1. 4. "p hardly increases": Section 3.3. 5. Closing: Section 3.2. 6. ℓ: Section 3.3.
7. Small capacity, close points: capacity is not used at all; the proof works for polar K (for instance countable K) and for finite sets with more than N points. δ_N enters only through Lam. Two close nodes alone do not make D large: a τ-Leja node is placed near x_j only when the level there is already low.
*Remark (is the factor L_N necessary? own observation, not needed for the claims).* For an ultrametric kernel k(x,y) ≥ min(k(x,z),k(z,y)), k ≥ 0 (the limit of hierarchical sets with scale ratio → 0), and τ = 1 one has D(l,t) ≤ 0 for all l < t. Proof: let S_i(l;y) = Σ_{q<i,q≠l}k(q,y). Claim: S_i(l;x_l) ≤ S_i(l;y) for all y not visited before i. For i = l+1 this is the choice of x_l. Step i → i+1: if k(x_i,y) ≥ k(x_i,x_l), clear. Otherwise k(x_l,y) = k(x_i,y), and the choice of x_i gives S_i(l;x_i)+k(x_l,x_i) ≤ S_i(l;y)+k(x_l,y); with S_i(l;x_l) ≤ S_i(l;x_i) the claim follows for i+1. Finally D(l,t) = S_t(l;x_l)−min_y[S_t(l;y)+k(x_l,y)] ≤ 0. (Checked on 1782 random trees: maximum exactly 0.) So sets with very different scales give no evidence that L_N is needed; this supports the author's expectation in his Remark 2, which is marked there as an expectation.

## 4. Consistency with known upper and lower bounds

- *Lower bound (Theorem 12 of the project, `AUDIT_U.md`):* there is a uniformly perfect K such that for every A one has min_k|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K for infinitely many n. The record gives no rate. Theorem 2 here allows n^{−C log²n loglog n}. No conflict; the gap between the two is large. A rate n^{c loglog n/…}, as mentioned in the task, would also be compatible: log n·loglog n is much smaller than log³n loglog n.
- *Polynomial bounds* (compact subsets of a line, circles, convex polygons, smooth curves): max D = O(log n), below the bound of Theorem 1. In the tests the ratio falls from N = 3 on.
- *Older general bounds of the project,* exp(C log⁸n) and exp(C log⁴n): Theorem 2 is stronger for large n.
- *General regular K:* with δ_N ≥ cτd, nG(d) ≤ 1, Theorem 1 gives C l³log l, l = log(en/d) (Remark 1): correct. For sets with δ_N < e^{−N} the bound is larger than N; then it says little, and it does not contradict Totik's subexponential growth.
- *External fields:* the only step that needs h_0 = 0 is Lemma 4, as the text says. With a field φ the mean over π^z contains Σπ^z_lφ(x_l)−φ(z), which has no sign.

## 5. Numerical tests

Own programs in `code_n162_B7_hostile/` (the constructor's program was not opened). Evidence only.

- `test_B7.py`, `run_many.py`: Leja and τ-Leja sequences (τ = 1; 0.5 and 0.05 with random admissible choices; 0.05 with the admissible point nearest to a target) on a circle, a segment, two Cantor dusts (ratios 3 and 20), random points, and a set that accumulates geometrically at one point (L_N up to 18, max\|w_t\| extremely small). Runs: 4800 each for N = 2 and N = 3, 1440 for N = 12, 384 for N = 60, 48 for N = 130.
  Proposition 1(a), (b), (c): errors ≤ 1.3e-15, 6.3e-13, 4.9e-13. All π > 0, all c > 0, λ_s ∈ [3.46, Lam]. Lemma 4: h_t(x_i) ≤ 0.82·Hmax.
  Explicit inequalities with the constants of the text, left side/right side: (3.2) ≤ 0.41, (3.3) ≤ 0.16, (3.5) ≤ 0.018; (3.4) no violation on simulated paths; (3.6), (3.7), (3.8): right minus left ≥ 0 always (smallest value of (3.6): 4e-16 at N = 2, equality case).
  Final bound: (max D + log 1/ε)/(Lam·kap²·log₂(2+Lam·kap)) ≤ 0.047; the largest values are 0.040, 0.047, 0.013, 0.0055, 0.0022 for N = 2, 3, 12, 60, 130.
- `attack_lemma12.py`, `attack_lemma12_digits.py`: signs of π, c, G^S at the critical separation, hexagonal, linear, random and two-scale clusters, z on the circles \|z−x_i\| = 2ε. At separation 22ε all signs are right (60 digits: smallest π = 6.5e-5 for a hexagonal cluster of 37 points), G(m,m) ≥ 3.57 > log 20. At separation 10ε the signs are *wrong* (π = −0.0024). So Lemma 1 needs a separation constant of this kind; 22 is sufficient, with room (13 and 11.5 still work in the tests).

## 6. Does it answer the question; novelty and credit

(1) The question on the sheet (polynomial growth of Λ_n for all uniformly perfect plane sets) has the answer "no" by Theorem 12. B7 is an upper bound for the remaining problem 2 of `AUDIT_U.md`: the largest growth for uniformly perfect plane sets lies between "faster than every power, infinitely often" and exp(C log³n loglog n) (before: exp(C log⁴n)). New in kind is Theorem 1: a bound for every infinite compact set, also without regularity and also of capacity 0, that depends on K only through the smallest distance of the nodes. Still open: the true order, polynomial growth for connected sets, whether the factor L_N is needed.

(2) Two web searches on 30 December 2026 (Leja sequences, quasi-polynomial bounds, discrete harmonic measure, derivative of nodal polynomials). Found: Taylor–Totik 2010, Andrievskii 2017, Totik 2023 (subexponential, no rate), Andrievskii–Nazarov 2022, Pouchol arXiv:2607.01836 (real line; lower bound for all K). No bound of the form of Theorem 1 or 2. (One automatically generated search summary mentions "exp(C log³n) for planar sets", but none of the pages it links contains this.) New as far as I can tell. The representation of the depth by harmonic measure of later nodes and ΣG_j-type sums were in the earlier project texts; new are the Markov chain of records as exact bookkeeping, identity (c), and the counting of cells.

## 7. Not checked, log

Not checked: Remarks 2 and 4 of Section 5 (individual radii; external fields, `constructor_B5.md`), the constructor's program; that exp(C log⁴n) was the previous bound is taken from `AUDIT_U.md`. No explicit constant was computed.
- 10:19 PT start; 10:22 first pass complete; until 10:34 numerical tests and own derivations; 10:36 final version.
