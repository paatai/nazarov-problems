Curated by Paata Ivanisvili

# Blind reconstruction A2: `fiid-colouring-2`, second report on N193 (invariant colourings, coupled copies)

Statements file: `blind_statements_A2.md`, md5 2790e8882fb53b336957511571891ad5. Started 22 December 2026, 07:21 PT; final version 07:26 PT.
Only this file and the rules were opened: no other file of the target folder, no `paper/fiid-*`, not the sheet N193, no git history. The proofs and programs were finished before the one source (Section 5) was opened.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1, existence of the pair {a,b} | **VALID** (Section 2). Invariance is not needed for this part |
| Theorem 1, infinite component if k ≤ 1 + d/2 | **VALID** (Section 2) |
| Proposition 2, inequality for all s in (0,1], all 12 cases | **VALID** (Section 3), rigorous interval arithmetic, two independent programs. The factor 1/2 on the right side can be replaced by 1, and this is sharp |
| Proposition 2, positivity of the right side; continuity and limits of μ_s(x_1 = x_2) | **VALID** (Section 3) |
| Proposition 3, both inequalities, all eight d | **VALID** (Section 4) |

No correction is needed.

## 2. Theorem 1

**The pair.** For colours a ≠ b let N_{ab} = E[#{u ~ o : φ(u) = b}; φ(o) = a]. As φ is proper, a neighbour of o never has the colour of o. So for a pair {a,b}

E[#{u ~ o : φ(u) in {a,b}}; φ(o) in {a,b}] = N_{ab} + N_{ba} =: M_{ab}, and Σ_{pairs}M_{ab} = Σ_aΣ_{b≠a}N_{ab} = E #{u ~ o} = d.

With p_a = P(φ(o) = a), Σ_{pairs}(p_a + p_b) = (k−1)Σ_ap_a = k − 1. Hence

Σ_{pairs}[M_{ab} − (d/(k−1))(p_a + p_b)] = 0.

The pairs with p_a + p_b = 0 contribute 0. So there is a pair with p_a + p_b > 0 and M_{ab} ≥ (d/(k−1))(p_a + p_b). Division by p_a + p_b gives the claim. ∎
(Only properness at o was used. Equality for all pairs is possible, for example if all N_{ab} are equal.)

**The infinite component.** Let k ≤ 1 + d/2, let {a,b} be any pair with the inequality, S = {v : φ(v) in {a,b}}, and let deg_S(v) be the number of neighbours of v in S. Then P(o in S) > 0 and E[deg_S(o) | o in S] ≥ d/(k−1) ≥ 2. Suppose that almost surely all components of the subgraph induced by S are finite. Let C(v) be the component of v in S, and
F(u,v) = deg_S(u)/#C(u) if u, v in S and v in C(u), and F(u,v) = 0 otherwise.
F is a function of φ that commutes with the automorphisms. The mass transport principle gives E Σ_vF(o,v) = E Σ_vF(v,o). (If φ is invariant only under Γ, which acts simply transitively: Σ_vE F(o,v) = Σ_{g in Γ}E F(o,go) = Σ_gE F(g^{−1}o,o) = Σ_vE F(v,o).) The left side is E[deg_S(o); o in S]. A finite component is a tree with n vertices and n − 1 edges, so the right side is E[(2#C(o) − 2)/#C(o); o in S] < 2P(o in S). This contradicts E[deg_S(o); o in S] ≥ 2P(o in S). So with positive probability some component of S is infinite. ∎

## 3. Proposition 2

**Reduction.** Let E_1 = log k + (d/2)log(1 − 1/k) and F(s) = (d/2)H(ν_s) − (d−1)H(μ_s). The claim is F(s) ≥ E_1/2 > 0.
D(x) takes the values 0, 1 (m = 2) and 0, 2, 3 (m = 3). Let n_a be the number of x with D(x) = a. By the symmetry under permutations of the colours and of the coordinates, the number M_{ab} of x' with D(x') = b and x'_i ≠ x_i for all i depends on x only through a = D(x). With G_a(s) = Σ_bM_{ab}s^b, Z = Σ_an_as^aG_a and η(x) = −x log x, η(0) = 0:

(3.1) H(ν_s) = Σ_{a,b}n_aM_{ab}η(s^{a+b}/Z), H(μ_s) = Σ_an_aη(s^aG_a/Z).

| m | types a = D | n_a | M (rows a, columns b) |
|---|---|---|---|
| 2 | 0, 1 | k, k(k−1) | (k−1, (k−1)(k−2)); (k−2, k²−3k+3) |
| 3 | 0, 2, 3 | k, 3k(k−1), k(k−1)(k−2) | (k−1, 3(k−1)(k−2), (k−1)(k−2)(k−3)); (k−2, (k−1)²−(k−2)+2(k−2)², rest); (k−3, 3((k−1)(k−2)−(k−3)), rest), each row with sum (k−1)³ |

(3.1) shows that F extends continuously to s = 0, where ν_0 is uniform on the k(k−1) pairs of different constant vectors. So F(0) = (d/2)log(k(k−1)) − (d−1)log k = E_1. At s = 1 all G_a are (k−1)^m, and F(1) = mE_1.

**The computation.** `prop2_arb.py` computes M by enumeration and evaluates (3.1) in ball arithmetic (Arb, 80 bits, every operation returns a rigorous enclosure; η is enclosed with its monotonicity on [0,1/e] and [1/e,1], so that intervals containing 0 are allowed). It bisects [0,1] until F − E_1/2 > 0 is certified on every piece: 501 to 3771 intervals in each of the 12 cases, all certified. `prop2_iv.py` is a second program with another library (mpmath intervals), the closed formulas of the table, other formulas for the entropies, and an explicit estimate near 0: if z(s) = Σ_{a+b>0}n_aM_{ab}s^{a+b}/(k(k−1)), then the pairs that are not both constant have mass at most z, so abs(H(ν_s) − log k(k−1)) ≤ −z log z + z + z log(k^m(k−1)^m) and abs(H(μ_s) − log k) ≤ −z log z + z + z log k^m; this gives abs(F − E_1) < 0.002 < E_1/2 on (0, 2^{−20}]. It certifies all 12 cases, too. E_1 > 0 is certified: E_1 = 0.084949…, 0.235566…, 0.091725…, 0.382148…, 0.270576…, 0.159004… for the six pairs in the given order. ∎

**The other statements.** μ_s(x_1 = x_2) is a quotient of two polynomials in s, and Z(s) ≥ k(k−1) > 0 on [0,1], so it is continuous. At s = 1, ν_1 is uniform on the pairs with x_i ≠ x'_i for all i, so μ_1 is uniform on [k]^m and the value is 1/k. As s → 0 the mass of {D(x) = D(x') = 0} tends to 1 (this set is not empty because k ≥ 2), and there x_1 = x_2. ∎

**A stronger inequality.** *F(s) > E_1 for all s in (0,1], in all 12 cases.* As F(s) → E_1 for s → 0, the constant 1 instead of 1/2 is the best possible. So on the whole path the entropy expression for m copies is larger than the one for a single copy.

*Proof.* Let t = log s and ψ(x) = D(x) + E_{ν_s}[D(x') | x].
**Lemma 2.** dF/dt = abs(t)·Cov_{μ_s}(D,ψ) + (d−1)Cov_{μ_s}(log G,ψ), where G(x) = Σ_{x'}s^{D(x')} over the x' that are allowed for x.
(log ν_s = t(D+D') − log Z, so dH(ν_s)/dt = −Cov(log ν_s, D+D') = −t Var(D+D') = −2t Cov_{μ_s}(D,ψ), by the symmetry of ν_s. The density of μ_s is s^DG/Z, and dμ_s/dt = μ_s·(ψ − Eψ). So dH(μ_s)/dt = −Cov(log μ_s,ψ) = −t Cov(D,ψ) − Cov(log G,ψ).)
On [1/64,1] `prop2_arb.py` certifies F > E_1 by bisection. On (0,1/64] it certifies dF/dt > 0: all terms are divided by the smallest occurring power of s, so that the enclosures are valid up to s = 0. As F(0+) = E_1, F > E_1 there. ∎
For m = 2 the two covariances are explicit, and dF/dt has the sign of the polynomial ((k−2) + (k²−3k+3)s)^{d−1} − s((k−1)(1+(k−2)s))^{d−1}. `prop2_m2_exact.py` counts its zeros in (0,1) exactly (Sturm). There is no zero for (8,4), (11,5), (12,5), and one for (5,3), after which F decreases to F(1) = 2E_1. In these four cases F > E_1 follows without interval arithmetic. For (9,4) and (13,5) there are two zeros.
*Remark.* So F is **not** monotone in s in general: for m = 2 it has an interior maximum for (5,3), where d − 1 = (k−1)², and an interior local minimum for (9,4) (value about 1.98E_1) and for (13,5) (about 1.88E_1). A proof of Proposition 2 by monotonicity would be wrong.

## 4. Proposition 3

Let p = P(o in I). Adjacent vertices are never both in I, and by the invariance under Aut(T_d) all edges have the same law. So the edge law ν has the values p, p, 1 − 2p, 0, and p ≤ 1/2. The quoted inequality is

g_d(p) := (d/2)(2η(p) + η(1−2p)) − (d−1)(η(p) + η(1−p)) = η(p) + (d/2)η(1−2p) − (d−1)η(1−p) ≥ 0.

g_d is strictly concave on (0,1/2): g_d'' = −1/p − 2d/(1−2p) + (d−1)/(1−p) < 0, because 1/(1−2p) ≥ 1/(1−p). Also g_d(0) = 0. If g_d(β) < 0, then for p in [β,1/2] concavity gives g_d(β) ≥ (β/p)g_d(p), so g_d(p) < 0. Hence g_d(β_d) < 0 implies p < β_d.
Moreover E[#{u ~ o : u not in I} | o not in I] = d(1−2p)/(1−p) = d(2 − 1/(1−p)), which is strictly decreasing in p. So it is larger than d(1−2β_d)/(1−β_d).
It remains to check numbers. `prop3.py` certifies g_d(β_d) < 0 with Arb and with mpmath intervals, and the second column with fractions:

| d | 5 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| β_d | 0.38869 | 0.33944 | 0.32002 | 0.30310 | 0.28821 | 0.27497 | 0.26311 | 0.25241 |
| 10⁵·g_d(β_d) | −2.69 | −1.90 | −4.33 | −2.95 | −4.46 | −2.57 | −1.60 | −0.88 |
| zero of g_d | 0.388684 | 0.339436 | 0.320010 | 0.303093 | 0.288200 | 0.274964 | 0.263106 | 0.252408 |
| d(1−2β_d)/(1−β_d) | 1.820844 | 3.402931 | 4.234948 | 5.085665 | 5.950912 | 6.828214 | 7.715344 | 8.610789 |
| D_d | 1.820 | 3.402 | 4.234 | 5.085 | 5.950 | 6.828 | 7.715 | 8.610 |

∎ So β_d is the zero of g_d, rounded up; the table uses nothing beyond the quoted inequality for the process 1_I itself. (The process with I empty is included: then p = 0 and the expectation is d.)

## 5. Source, files, disclosures

- *Quoted inequality.* Á. Backhausz, B. Gerencsér, V. Harangi, *Entropy inequalities for factors of IID*, arXiv:1706.04937v2, inequality (1), read there: for d ≥ 3 and every factor of IID process on T_d with a finite state space, (d/2)H(edge) ≥ (d−1)H(vertex); in that paper these processes are invariant under Aut(T_d). It is used only in Proposition 3.
- The mass transport principle is used only in the second part of Theorem 1.
- `code_blind_A2/`: `prop2_arb.py`, `prop2_iv.py`, `prop3.py` (rigorous), `prop2_m2_exact.py` (exact), each with its output as `.txt`. Arb and mpmath are used only for enclosures of +, −, ·, /, log. The formula of Lemma 2 was compared with finite differences (relative deviation below 10^{−6}).
- No search for literature was made beyond the quoted source. No git command was used. One CPU process at a time.
