Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_E.md` (five conditions, arbitrary coefficients)

Reader: blind reconstructor. Read only `blind_statements_E.md` and the rules file. No other file of the target and none of
the forbidden files was opened. Started 15:46 PT, 22 December 2026; first version before 15:59 PT; final version 16:06 PT (after the clarification of E3). E3 is
treated in the form clarified by the coordinator at 15:59 PT (full operator, square-function form). No literature search
was made. Code and outputs: `code_blind_E/` (floating point, all dyadic test intervals of [0,1)).

## Verdict table

| Statement | Answer found | Status |
|---|---|---|
| E1, (1) | does not follow from the other four | proved; brute force (§2) |
| E1, (2_w), (2_v) | do not follow from the other four | proved; brute force (§3) |
| E1, (S_w), (S_v) | do not follow from the other four | proved; brute force up to N = 20, chain model up to N = 8192 (§4) |
| E1, infinite constants | glue normalized copies (§5) | proved |
| E2 | yes, the answer changes: for a_J ≡ 1, (2_w) and (2_v) follow from the others (given), (1) still does not follow (example with a_J ≡ 1, §2) | proved |
| E2, (S_w) or (S_v) with a_J ≡ 1 | not decided | NOT RECONSTRUCTED |
| E2, families | (1)+(S_w) ⇒ (2_w) survives if 0 < inf a_J ≤ sup a_J < ∞; it fails for a_J = min(1,\|J\|)^{1/2} | proved (§6); exact characterization NOT RECONSTRUCTED |
| E3 (full operator, square-function form) | NO, for every p ∈ (1,∞), in particular p > 2 | proved; brute force for p = 3, 4 (§7) |
| E3 with testing uniform in σ (not the square function) | the two hypotheses are not equivalent (§7) | the implication itself NOT RECONSTRUCTED |

Nothing that I proved contradicts the statements; they are questions, and these are my answers.

## 1. Notation and a reduction to one chain

h_J = χ_{J₊} − χ_{J₋}, so T_σf = Σσ_Ja_J(Δ_Jf)h_J and T_σh_J = σ_Ja_Jh_J. Chain: I_k = [0,2^{-k}), G_k = I_k∖I_{k+1} = [2^{-k-1},2^{-k}).
If w, v are constant on every G_k (and on the bottom I_N of a finite chain), then Δ_Jw = Δ_Jv = 0 for every dyadic J other
than the I_k, so only the I_k enter (2_w), (2_v), (S_w), (S_v), and the coefficients off the chain enter only (1).
With masses g_k = w(G_k), W_k = w(I_k), h_k = v(G_k), V_k = v(I_k) and α_k = 2^ka_{I_k}: ⟨w⟩_{I_k} = 2^kW_k,
Δ_{I_k}w = 2^k(g_k − W_{k+1}), A^w_k = (g_k − W_{k+1})/W_k, and with t_k = α_k|A^w_kA^v_k| (j = N denotes the bottom):
 (1) α_k²W_kV_k;  (2_w) at I_m: Σ_{k≥m}α_k²(A^w_k)²W_k²V_k / W_m;  (2_v): Σ_{k≥m}α_k²(A^v_k)²V_k²W_k / V_m;
 (S_w) at I_m: Σ_{j≥m}h_j(Σ_{k=m}^{min(j,N−1)}t_kW_k)² / W_m;  (S_v) at I_m: Σ_{j≥m}g_j(Σ_{k=m}^{min(j,N−1)}t_kV_k)² / V_m.
All other test intervals give left sides 0. (`code_blind_E/five.py` computes the five constants over all dyadic test
intervals without this reduction.)

## 2. (1) fails alone (also with a_J ≡ 1)

(a) w = v ≡ 1: all Δ_J vanish, the other four constants are 0, and (1) has the constant sup a_J², arbitrary (one large
coefficient) or infinite (a_J unbounded). Brute force: M = 10, 100, 1000 gives (1) = M², the others 0.
(b) a_J ≡ 1. w = v = k on G_k (k ≥ 0), i.e. ⌊log₂(1/x)⌋ on (0,1), 0 elsewhere. Then ⟨w⟩_{I_k} = k+1 (from
Σ_{j≥k}j2^{-j-1} = (k+1)2^{-k}), Δ_{I_k}w = −1, A^w_k = −1/(k+1); so (1) is sup(k+1)² = ∞.
(2_w) at I_m: Σ_{k≥m}1·(k+1)2^{-k} = 2(m+2)2^{-m} ≤ 4(m+1)2^{-m} = 4w(I_m). (S_w) at I_m: τ_k = (k+1)^{-2}, the inner sum on G_j
is Σ_{k=m}^{j}1/(k+1) ≤ (j−m+1)/(m+1), and Σ_{j≥m}j2^{-j-1}(j−m+1)²/(m+1)² ≤ C(m+1)2^{-m}. By symmetry the same for (2_v),
(S_v). Brute force (truncated at depth L, bottom value L+1): (1) = (L+1)², (2_w) = (2_v) ≤ 4, (S_w) = (S_v) ≤ 4.16 for
L = 8, …, 20. (Outside [0,1) put w = v = 0 and a_J = |J|^{-1} for J ⊋ [0,1); these add at most Σ4^{-r} to (1), (2) and
Σ2^{-r} to the inner sums of (S).)

## 3. (2_w) fails alone ((2_v) by symmetry)

v ≡ 1, w = 2^n on [0,2^{-n}), 0 on the rest of [0,1); a_J² = 1/⟨w⟩_J if ⟨w⟩_J > 0, a_J = 1 otherwise. Then A^v ≡ 0, so
(S_w), (S_v), (2_v) vanish, and (1) holds with C = 1. On the chain ⟨w⟩_{I_k} = 2^k and |Δ_{I_k}w| = 2^k (k < n), so
Σ_{J⊂[0,1)}a_J²|Δ_Jw|²⟨v⟩_J|J| = Σ_{k<n}2^{-k}·4^k·2^{-k} = n against w([0,1)) = 1. Brute force: (2_w) = n exactly
(n = 4, …, 16), (1) = 1, the other three 0.

## 4. (S_w) fails alone ((S_v) by symmetry)

Chain of length N ≥ 4. w = 2^N on I_N (W_k = 1, A^w_k = −1). v = 2^{j+1}/N on G_j, j < N, 0 on I_N (h_j = 1/N, V_k = s/N
with s = N−k, A^v_k = (2−s)/s). α_k = N^{1/2}s^{-3/2} on the chain, a_J = 1 off the chain.
 (1): α_k²W_kV_k = s^{-2} ≤ 1.
 (2_w) at I_m: Σ_{s≤N−m}Ns^{-3}·(s/N) = Σs^{-2} < π²/6.
 (2_v) at I_m, x = N−m: (1/N)Σ_{s≤x}(s−2)²s^{-3} ≤ (1+log x)/N ≤ 2V_m.
 (S_v) at I_m: g_j = 0 for j < N, g_N = 1, and t_kV_k = N^{-1/2}|s−2|s^{-3/2} ≤ N^{-1/2}s^{-1/2}, so the left side is
 (Σ_{k≥m}t_kV_k)² ≤ (2N^{-1/2}x^{1/2})² = 4V_m.
 (S_w) at I_0: (1/N)Σ_{j<N}(Σ_{k≤j}t_k)², t_k = N^{1/2}|s−2|s^{-5/2} ≥ ½N^{1/2}s^{-3/2} for s ≥ 4. For y = N−j ∈ [4,N/4],
 Σ_{k≤j}t_k ≥ ½N^{1/2}∫_y^{N+1}s^{-3/2}ds ≥ N^{1/2}(y^{-1/2} − (2y)^{-1/2}) ≥ 0.29N^{1/2}y^{-1/2}, so the left side is
 ≥ 0.08Σ_{y=4}^{N/4}1/y ≥ c log N against W_0 = 1. (Also ≤ 4 log N + C, so the constant is of order log N.)
Brute force on all dyadic intervals (N = 8, 12, 16, 20): (1) = 1, (2_w) ≤ 1.60, (2_v) = 1, (S_v) ≤ 1.38, (S_w) = 1.96,
2.54, 3.04, 3.47. Chain model (N = 256, 2048, 8192): (S_w) = 10.7, 18.3, 23.6 while (S_v) = 2.98, 3.61, 3.80 (≤ 4),
(2_w) ≤ 1.645, (2_v) = 1, (1) = 1 (`e3_and_chain.txt`).

## 5. One example with an infinite constant

Put a normalized copy number m of the example on [m, m+1), m = 0, 1, 2, …, with a parameter that tends to infinity
(n = m in §3, N = 2^m+4 in §4), such that each unit interval carries w-mass 1 and v-mass 1 (in §3 take w = 2^n on
[m, m+2^{-n}), v ≡ 1). Then every dyadic J ⊂ [0,∞) with |J| ≥ 2 has ⟨w⟩_{J₊} = ⟨w⟩_{J₋} = 1 and ⟨v⟩_{J₊} = ⟨v⟩_{J₋} = 1, so
Δ_Jw = Δ_Jv = 0; take a_J = 1 there, so (1) = 1 on these J. The left sides of (2_w), (2_v), (S_w), (S_v) for a test interval
I are the sums of the left sides of the copies inside I, and w(I), v(I) are the sums of their masses; so the four
constants of the glued example are the suprema over the copies. On (−∞,0) put w = v ≡ 1 and a_J = 1. Hence the constant of
the failing condition is infinite and the other four are finite. (For (1) in §2(a) no gluing is needed; §2(b) is
already infinite.)

## 6. E2: a_J ≡ 1, and the families for which (1)+(S_w) ⇒ (2_w) survives

*a_J ≡ 1.* (2_w) and (2_v) follow from the other four (given: (1)+(S_w) ⇒ (2_w), and symmetrically). (1) still does not
follow (§2(b): all a_J = 1, infinite constant). Whether (S_w) follows from (1), (2_w), (2_v), (S_v) when a_J ≡ 1: NOT
RECONSTRUCTED. (In my example of §4 the coefficients a_{I_k} = 2^{-k}N^{1/2}(N−k)^{-3/2} are essential; a single chain with
a_J ≡ 1 seems unable to produce it, because (1) then forces geometric decay along the chain.)
*Families: sufficient.* If 0 < c ≤ a_J ≤ C' for all J: the left sides of (1) and (S_w) increase with a_J, so (1) and
(S_w) for (a_J) give (1) and (S_w) for a_J ≡ c, i.e. for a_J ≡ 1 with constants divided by c²; the known implication gives
(2_w) for a_J ≡ 1 with a constant F(C/c²), and then (2_w) for (a_J) with constant ≤ C'²F(C/c²). The conditions are
invariant under a ↦ λa, so only sup a/inf a < ∞ matters.
*Families: failure.* For a_J = min(1,|J|)^{1/2} (bounded above, inf = 0): v ≡ 1, w = 2^n on [0,2^{-n}) give
a_J²⟨w⟩_J⟨v⟩_J = w(J) ≤ 1, (S_w) = (S_v) = (2_v) = 0 (A^v ≡ 0), and (2_w) = Σ_{k<n}2^{-k}·4^k·2^{-k} = n against w([0,1)) = 1
(brute force: (2_w) = n, n = 4, …, 16); copies as in §5 give an infinite constant. The mechanism: a long chain of
nested intervals along which a_J² decreases geometrically (a_{J_k}² ≈ 2^{-k}a_{J_0}²). The exact class of families: NOT
RECONSTRUCTED (for instance, families that grow toward small intervals, a_J = |J|^{-1/2}, satisfy the case v ≡ 1
vacuously, because (1) then forces w = 0 a.e.; I did not settle them in general).

## 7. E3 with the full operator, square-function form

Hypothesis (coordinator, 15:59 PT): for all dyadic I,
 ∫(Σ_{all J}a_J²|Δ_J(wχ_I)|²χ_J)^{p/2}v ≤ C w(I) and ∫(Σ_{all J}a_J²|Δ_J(vχ_I)|²χ_J)^{p'/2}w ≤ C v(I).
**Answer: no, for every p ∈ (1,∞).** Example (N ≥ 3, on [0,1)): w = 2^N on I_N = [0,2^{-N}), v = 2^N on
G_{N−1} = [2^{-N},2^{1−N}), a_{I_k} = 2^{-k}N^{-1/2} for k = 0, …, N−1, other a_J arbitrary (say 1).
*Differences.* Δ_Jw ≠ 0 only for J = I_k, k ≤ N−1, with Δ_{I_k}w = −2^k; Δ_Jv ≠ 0 only for J = I_k, k ≤ N−1, with
|Δ_{I_k}v| = 2^k. So a_{I_k}²|Δ_{I_k}w|² = a_{I_k}²|Δ_{I_k}v|² = 1/N.
*Primal testing, constant 1.* If w(I) = 0, then wχ_I = 0. If I ⊇ I_N, then I = I_m and wχ_I = w; the square function is
(1/N)Σ_{k<N}χ_{I_k}, which equals 1 on supp v = G_{N−1} ⊂ I_{N−1}; the left side is v(G_{N−1}) = 1 = w(I). If I ⊊ I_N,
then wχ_I = 2^Nχ_I, Δ_J(wχ_I) = 0 unless J ⊋ I, and then |Δ_J(wχ_I)| = w(I)/|J|; on supp v only J = I_k, k ≤ N−1, are
present, so the square function there is (Σ_ka_{I_k}²(2^kw(I))²)^{1/2} = w(I), and the left side is w(I)^p ≤ w(I).
*Dual testing, constant 1:* the same computation with w and v exchanged and p' in place of p.
*The operator.* For σ ≡ +1 and f = χ_{[0,1)}: on G_{N−1}, h_{I_{N−1}} = +1 and h_{I_k} = −1 for k ≤ N−2, so
T_σ(fw) = Σ_ka_{I_k}Δ_{I_k}w·h_{I_k} = −N^{-1/2}(1 − (N−1)) = (N−2)N^{-1/2} there. Hence
‖T_σ(fw)‖_{L^p(v)} ≥ (N−2)N^{-1/2}·v(G_{N−1})^{1/p} = (N−2)N^{-1/2} while ‖f‖_{L^p(w)} = 1: the norm is ≥ (N−2)/√N → ∞.
Brute force (p = 3, 4; N = 4, 8, 12; all dyadic test intervals of [0,1), all J ⊂ [0,1) inside and containing I): both
testing constants equal 1.0000, the ratio equals (N−2)/√N exactly. *Infinite constant:* copies with N_m → ∞ on
[m, m+1) as in §5 (masses 1), a_J = 2^{-3r} for |J| = 2^r ≥ 2; the large intervals then add at most a bounded multiple
of w(I)^p resp. v(I)^{p'} to the testing integrals and less than 1/15 to T_σ(fw).
*Mechanism.* v sits on one cell, so ‖T_σ(fw)‖_{L^p(v)} sees the value Σ±a_{I_k}Δ_{I_k}w at one point (an ℓ¹ sum), the
square function only its ℓ² size.
*Remark.* The same example shows that testing uniformly in σ is not equivalent to the square-function form in weighted
spaces: sup_σ‖T_σ(wχ_{I_0})‖^p_{L^p(v)} ≥ ((N−2)/√N)^p, while the square-function form gives 1. Whether the testing
conditions uniform in σ (full operator, and the adjoint) imply the uniform bound for p > 2: NOT RECONSTRUCTED.
For the localized form (only J ⊂ I) the example w = v ≡ 1 with unbounded a_J already gives "no" (first version).

## 8. Points to attack

1. §4, the lower bound for (S_w) and the upper bounds for (S_v) and (2_v) (also at small s, where A^v_k = (2−s)/s changes
sign and vanishes at s = 2).
2. §5: that the cross terms vanish because every unit interval carries the same masses.
3. §6: the monotonicity argument uses that the left sides of (1) and (S_w) are nondecreasing in each a_J, and that (2_w)
is homogeneous of degree 2 in a.
4. §7: the interpretation of h_J (±1-valued, so that T_σh_J = σ_Ja_Jh_J) and of "all dyadic J".
