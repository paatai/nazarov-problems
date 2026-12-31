Curated by Paata Ivanisvili

# Blind reconstruction B12 and B13 (files n017_B13.md, n017_B12.md)

Input md5: B13 db53e1a10ab6448b96a84304b32aace5, B12 5b0d3b3e5c7cac57be43a82ef62d694d. Started 2026-12-30 15:54 PT.
Read: only the two statement files (level 1, they contain no lemmas). Used: my own reports on N017 and published literature.

## Verdict table (updated as I go)

| Statement | Verdict | Level |
|---|---|---|
| B13-S1: kernel \|x₁−y₁\|\|x−y\|^{−n−1}, all p | PROVED: yes, the tests decide (Steps 1, 2) | 1 |
| B13-S2: n = 2, finitely many zeros of any order, all p | PROVED: yes, the tests decide (Steps 1 to 3) | 1 |
| B12-S1: dyadic operator T₀, p = 2 | PROVED: yes, with C(n,M) (Steps 1, 2) | 1 |
| B12-S2: n ≥ 2, zeros of even order, p = 2 | PROVED: yes, N = n+2Σm_j over the lines (Step 3; uses the known criterion) | 1 |

## Log

- 2026-12-30 15:54 PT skeleton saved.

## Step 1 (2026-12-30 16:05 PT): Theorem P (positive dyadic operators with a weight) — PROVED

𝒟 dyadic system, M ≥ 0, for P ∈ 𝒟 let A_P, B_P ∈ 𝒟 be subcubes of P of side 2^{−M}ℓ(P) (any choice, A_P = B_P allowed); P is determined by A_P, and by B_P. e: ℝⁿ → ℝ linear, m ≥ 0, κ_P ≥ 0, d_P ∈ ℝ, b_P(y) := |e(y)−d_P|^m (:= 1 for m = 0), 1 < p < ∞,
Sf := Σ_Pκ_P1_{A_P}∫_{B_P}b_Pf dσ.
**Theorem P.** Assume for all Q ∈ 𝒟, c ∈ ℝ: (P1) ‖Σ_{A_P⊂Q}κ_Pw(A_P)1_{B_P}b_P‖_{L^{p'}(σ)} ≤ w(Q)^{1/p'}; (P2) ‖Σ_{B_P⊂Q}κ_P1_{A_P}∫_{B_P}b_Pφdσ‖_{L^p(w)} ≤ ‖φ‖_{L^p(σ)} for φ = 1_Q and φ = 1_Q|e−c|^{m(p'−1)}. Then ‖S‖_{L^p(σ)→L^p(w)} ≤ C(n,p,m,M).
**Median facts.** α a finite measure on ℝ, |α| its mass, c_α a median, B(α) := ∫|d−c_α|^mdα(d), I_α(s) := ∫|s−d|^mdα(d). Then (m1) I_α(s) ≤ C(|α||s−c|^m+I_α(c)) for all c; (m2) I_α(s) ≥ ½|α||s−c_α|^m (half of α lies on the other side of c_α); (m3) B(α) ≤ CI_α(s) for all s (from (m1), (m2)); (m4) α ≤ α' ⟹ B(α) ≤ CB(α').
*Proof of the theorem.* Finitely many P (monotone convergence). g ≥ 0 bounded, ‖g‖_{L^{p'}(w)} = 1.
*Principal cubes of g:* 𝒢: maximal cubes P; children of G: maximal G' ⊊ G with ⟨g⟩^w_{G'} > 2⟨g⟩^w_G. a_G := ⟨g⟩^w_G, π(A) := smallest G ⊃ A. Σ_Ga_G^{p'}w(G) ≤ C (maximal function), S*g ≤ 2h, h := Σ_Pa_{π(A_P)}κ_Pw(A_P)1_{B_P}b_P. Show ∫h^{p'}dσ ≤ C.
*Classes.* (I) π(A_P) ⊃ P; (II_i), 1 ≤ i ≤ M: P = G^{(i)} (i-th ancestor), G = π(A_P). Treat one class at a time. 𝒫_G := {P in the class : π(A_P) = G}, Ψ_G := Σ_{𝒫_G}κ_Pw(A_P)1_{B_P}b_P, h = Σ_Ga_GΨ_G, ‖Ψ_G‖_{p'} ≤ w(G)^{1/p'} by (P1). 𝒦_G := the M-th generation descendants of G in (I), 𝒦_G := {B_P}, P = G^{(i)}, in (II_i) (at most one P). Each K ∈ 𝒦 := ∪𝒦_G belongs to one G =: G(K). Facts: if P ∈ 𝒫_{G(K)} meets K with B_P, then B_P ⊂ K; if K' ⊋ K, P ∈ 𝒫_{G(K')} and B_P∩K ≠ ∅, then B_P ⊋ K. (In (I): otherwise P ⊂ G(K), so π(A_P) ⊂ G(K) ⊊ G(K').)
So for y ∈ K: φ_K(y) := Σ_{K'⊋K}a_{G(K')}Ψ_{G(K')}(y) = I_{α_K}(e(y)), α_K := Σ_{K'⊋K}Σ_{P∈𝒫_{G(K')},B_P⊃K}a_{G(K')}κ_Pw(A_P)δ_{d_P}, and α_{K_1} ≤ α_K for K ⊂ K_1. As (Σt_k)^{p'} ≤ p'Σt_k(Σ_{j≤k}t_j)^{p'−1},
(1.1) ∫h^{p'}dσ ≤ CΣ_Ga_G^{p'}∫Ψ_G^{p'} + CZ ≤ C+CZ, Z := Σ_Ka_{G(K)}∫_KΨ_{G(K)}φ_K^{p'−1}dσ.
*Stopping* (m > 0). A_K := |α_K|, B_K := B(α_K). ℋ_A: maximal K with A_K > 0; children of H: maximal K ⊊ H with A_K > 2A_H. ν_H := α_H−α_{H^-} (H^- the parent in ℋ_A; ν_H := α_H at the top), so |ν_H| ≥ ½A_H; c_H := median of ν_H. ℋ_B: the same with B_K. Let H(K), H'(K) be the smallest elements ⊃ K. If A_K = 0, then φ_K = 0; if B_K = 0, the term B_{H'} in (1.2) is absent.
(1.2) φ_K(y) ≤ C(A_H|e(y)−c_H|^m+B_{H'}) on K, H = H(K), H' = H'(K): by (m1) φ_K(y) ≤ C(A_K|e(y)−c_H|^m+B_K+A_K|c_K−c_H|^m), c_K := c_{α_K}; A_K ≤ 2A_H ≤ 4|ν_H|, and |ν_H||c_K−c_H|^m ≤ 2I_{ν_H}(c_K) ≤ 2I_{α_K}(c_K) = 2B_K by (m2).
(1.3) Σ_{H∈ℋ_A,H∋y}(A_H|e(y)−c_H|^m)^{p'} ≤ Ch(y)^{p'}: each term is ≤ (4I_{ν_H}(e(y)))^{p'} by (m2), and Σ_{H∋y}I_{ν_H}(e(y)) = φ_{H_last}(y) ≤ h(y). Σ_{H∈ℋ_B,H∋y}B_H^{p'} ≤ Ch(y)^{p'}: geometric growth and (m3).
*Sum.* For H ∈ ℋ_A let ψ_H := 1_H|e−c_H|^{m(p'−1)}, g_H := sup{a_{G(K)}1_{G(K)} : H(K) = H}. As a_{G(K)}w(A_P) ≤ ∫_{A_P}g_Hdw and B_P ⊂ K ⊂ H, (P2) gives Σ_{H(K)=H}a_{G(K)}∫_KΨ_{G(K)}ψ_Hdσ ≤ ‖ψ_H‖_{L^p(σ)}‖g_H‖_{L^{p'}(w)}. The same for ℋ_B with 1_H. By (1.2), Hölder, (p'−1)p = p', and Σ_H‖g_H‖_{p'}^{p'} ≤ C(M)Σ_Ga_G^{p'}w(G) ≤ C (each G has ≤ 2^{nM} cubes K):
Z ≤ C(Σ_HA_H^{p'}∫_H|e−c_H|^{mp'}dσ+Σ_{H'}B_{H'}^{p'}σ(H'))^{1/p} ≤ C(∫h^{p'}dσ)^{1/p} by (1.3). With (1.1) ∫h^{p'}dσ ≤ C (the integral is finite: h is a finite sum of bounded functions with bounded support). For m = 0, φ_K = |α_K| is constant, only the ℋ_B-part (B_K := |α_K|) and φ = 1_Q occur. ∎

## Step 2 (2026-12-30 16:05 PT): Theorem Q; B12-S1 and B13-S1 — PROVED

**B12-S1.** Theorem P with m = 0, p = 2: (P2) for φ = 1_Q holds since Σ_{B_P⊂Q}κ_P1_{A_P}σ(B_P) ≤ T₀1_Q, and (P1) since Σ_{A_P⊂Q}κ_Pw(A_P)1_{B_P} ≤ T₀*1_Q. So ‖T₀‖ ≤ C(n,M). **PROVED** (true for all 1 < p < ∞ with the tests ‖T₀1_Q‖_{L^p(w)} ≤ σ(Q)^{1/p}, ‖T₀*1_Q‖_{L^{p'}(σ)} ≤ w(Q)^{1/p'}, and A_P = B_P is allowed). For p = 2 this is also a case of the theorem of Nazarov, Treil and Volberg on well localized operators (Math. Res. Lett. 15 (2008)); it is not used here.

**Theorem Q.** 𝒟, A_P, B_P, e, κ_P as in Step 1, m > 0, T_♯f(x) := Σ_Pκ_P1_{A_P}(x)∫_{B_P}|e(x)−e(y)|^mf(y)dσ(y). If for all Q ∈ 𝒟, c ∈ ℝ
‖T_♯φ‖_{L^p(w)} ≤ ‖φ‖_{L^p(σ)} for φ = 1_Q, 1_Q|e−c|^{m(p'−1)}, and ‖T_♯*ψ‖_{L^{p'}(σ)} ≤ ‖ψ‖_{L^{p'}(w)} for ψ = 1_Q, 1_Q|e−c|^{m(p−1)}, then ‖T_♯‖_{L^p(σ)→L^p(w)} ≤ C(n,p,m,M).
*Proof.* Omit the P with w(A_P)σ(B_P) = 0. Let d_P be a median of e under w|_{A_P} and c_P a median of e under σ|_{B_P}. From |e(x)−e(y)|^m ≤ C(|e(x)−c_P|^m+|c_P−d_P|^m+|d_P−e(y)|^m):
T_♯ ≤ C(S_1+E+S_2), S_1f = Σκ_P1_{A_P}|e(x)−c_P|^m∫_{B_P}f dσ, Ef = Σκ_P|c_P−d_P|^m1_{A_P}∫_{B_P}f dσ, S_2f = Σκ_P1_{A_P}∫_{B_P}|e(y)−d_P|^mf dσ.
(2.1) *Half sets.* If β_P ≥ 0, A_P^♯ ⊂ A_P, w(A_P^♯) ≥ ½w(A_P), then ‖Σβ_P1_{A_P}‖_{L^p(w)} ≤ C_p‖Σβ_P1_{A_P^♯}‖_{L^p(w)}: test with h ≥ 0: Σβ_P∫_{A_P}h dw ≤ 2Σβ_Pw(A_P^♯)⟨h⟩^w_{A_P} ≤ 2∫(Σβ_P1_{A_P^♯})M^𝒟_wh dw. The same for B_P, σ, p'.
*S_2.* Let φ ≥ 0. One of the two sides of d_P carries at least half of ∫_{B_P}|e−d_P|^mφdσ; for x ∈ A_P on the other side (a half set for w, by the choice of d_P) |e(x)−e(y)| ≥ |e(y)−d_P| there. So by (2.1) ‖S_2φ‖_{L^p(w)} ≤ C‖T_♯φ‖_{L^p(w)} for every φ ≥ 0; this gives (P2). By (m2) T_♯*1_Q(y) ≥ ½Σ_{A_P⊂Q}κ_P1_{B_P}(y)w(A_P)|e(y)−d_P|^m; this gives (P1). Theorem P: S_2 is bounded.
*S_1.* S_1^* is the operator S_2 for T_♯* (exchange σ and w, A_P and B_P, p and p'), so it is bounded by the tests for ψ and for T_♯1_Q.
*E.* Theorem P with m = 0 and κ_P|c_P−d_P|^m. (P2): by (m2) T_♯1_Q(x) ≥ ½Σ_{B_P⊂Q}κ_P1_{A_P}(x)σ(B_P)|e(x)−c_P|^m, and |e(x)−c_P| ≥ |d_P−c_P| on a half set of A_P; use (2.1). (P1) is the same for T_♯*. ∎

**B13-S1.** *Necessity* is trivial (the test functions are bounded with bounded support). *Sufficiency.* There are 3ⁿ dyadic systems 𝒟^t such that all x ≠ y lie in some P ∈ 𝒟^t with ℓ(P) ≤ 6|x−y|. With M = 0 (A_P = B_P = P), κ_P = ℓ(P)^{−n−1}, m = 1, e(x) = x₁:
c T_♯^{(t)}f ≤ T⁺f ≤ CΣ_tT_♯^{(t)}f for f ≥ 0,
since Σ_{P∋x,y}ℓ(P)^{−n−1} ≤ C|x−y|^{−n−1} (both kernels vanish for x₁ = y₁, in particular for x = y, so common atoms play no role). The tests for T⁺ and T⁺* on the cubes of 𝒟^t with 1_R, 1_R|y₁−c|^{p'−1}, 1_R, 1_R|x₁−c|^{p−1} give the hypotheses of Theorem Q for each T_♯^{(t)}. So T⁺ is bounded, with norm ≤ C(n,p)·(constant of the tests). **PROVED.** (The same for |x₁−y₁|^m|x−y|^{−n−m}, m > 0, with exponents m(p'−1), m(p−1).)

## Step 3 (2026-12-30 16:06 PT): Kernels Ω((x−y)/|x−y|)|x−y|^{−n}; B13-S2 and B12-S2 — PROVED

K(v) := Ω(v/|v|)|v|^{−n}, K(0) := 0; Ω ≥ 0 is continuous on S^{n−1} with finitely many zeros. T is the positive operator with kernel K(x−y). Necessity is trivial in both statements.

**Lemma 3.1 (pieces of the kernel).** Let F ⊂ G ⊂ S^{n−1}, F closed, G open. There are M and c_1 > 0 (depending on n, F, G) and finitely many choices ω = (t,α,β) (dyadic system 𝒟^t, positions α, β of subcubes A_P, B_P of side 2^{−M}ℓ(P) in P ∈ 𝒟^t, the same for all P) such that
(i) for all P, x ∈ A_P, y ∈ B_P: (x−y)/|x−y| ∈ G and |x−y| ≥ c_1ℓ(P);
(ii) every pair x ≠ y with (x−y)/|x−y| ∈ F lies in A_P×B_P for some ω and some P with ℓ(P) ≤ 6|x−y|.
*Proof.* Take P ∋ x, y in one of the 3ⁿ systems with ℓ(P) ≤ 6|x−y|, and the subcubes A ∋ x, B ∋ y. For x' ∈ A, y' ∈ B: |(x'−y')−(x−y)| ≤ 2√n2^{−M}ℓ(P) ≤ 12√n2^{−M}|x−y|. For M large the direction of x'−y' is in G and |x'−y'| ≥ ½|x−y| ≥ ℓ(P)/(2√n). Take all positions that occur (finitely many). ∎
For given x, y and ω there are at most C(M) cubes P with (x,y) ∈ A_P×B_P, since c_1ℓ(P) ≤ |x−y| ≤ √nℓ(P).

**(R) Region where Ω is positive.** Let c_2 > 0, F := {Ω ≥ c_2}, G := {Ω > c_2/2}. By Lemma 3.1, K(x−y)1_F((x−y)/|x−y|) ≤ CΣ_ωΣ_Pℓ(P)^{−n}1_{A_P}(x)1_{B_P}(y), and each of the finitely many operators T₀^ω := Σ_Pℓ(P)^{−n}1_{A_P}∫_{B_P}·dσ satisfies T₀^ω ≤ CT. So if ‖T1_Q‖_{L^p(w)} ≤ σ(Q)^{1/p} and ‖T*1_Q‖_{L^{p'}(σ)} ≤ w(Q)^{1/p'} for all cubes, then all T₀^ω are bounded (Theorem P, m = 0), and so is the operator with kernel K1_{Ω≥c_2}.

**B13-S2** (n = 2). Put e_i(x) := x·θ_i^⊥. Choose ε > 0 such that the arcs I_i := {|θ−θ_i| < 2ε} are disjoint and Ω(θ) ≈ |θ−θ_i|^{m_i} on I_i; for directions in I_i this means K(v) ≈ |e_i(v)|^{m_i}|v|^{−2−m_i}. Lemma 3.1 with F := {|θ−θ_i| ≤ ε}, G := I_i: the part of K with directions in F is ≤ CΣ_ω of the kernels of T_♯^{i,ω} := Σ_Pℓ(P)^{−2−m_i}1_{A_P}(x)∫_{B_P}|e_i(x)−e_i(y)|^{m_i}·dσ(y), and T_♯^{i,ω} ≤ CT by (i). Hence the tests of the statement for T, T* (with 1_R, 1_R|e_i−c|^{m_i(p'−1)} and 1_R, 1_R|e_i−c|^{m_i(p−1)}) hold for T_♯^{i,ω}, and Theorem Q (e = e_i, m = m_i) shows that it is bounded. Outside of the arcs {|θ−θ_i| < ε} we have Ω ≥ c_2 > 0: use (R). So T is bounded. Only one-sided neighbourhoods of directions are used, so Ω(−θ_i) plays no role, and m_i > 0 may be any real numbers. **PROVED.**

**B12-S2.** Let L_1,…,L_s be the different lines ℝθ_i and m_j the order of the zeros on L_j (well defined by the hypothesis on −θ_i). Put μ := Σ_jm_j,
Ω_μ(v) := Π_{j=1}^{s}(|v|²−(v·θ_j)²)^{m_j/2}, a homogeneous polynomial of degree μ (m_j even), zero exactly on the lines L_j, and near ±θ_j on the sphere ≈ |θ∓θ_j|^{m_j}.
 On S^{n−1}: Ω_μ ≤ CΩ (near a zero θ_i both are ≈ |θ−θ_i|^{m_j}; elsewhere Ω ≥ c; at −θ_i with Ω(−θ_i) > 0 this is clear), and Ω ≤ C(Ω_μ+Ω1_{Ω≥c_2}) for small c_2.
 Let T_1 have the kernel Ω_μ(x−y)|x−y|^{−n−μ} (this is the class of the known criterion with Ω' = 1), N := n+2μ. If T passes the tests with |q|, deg q ≤ N, then |T_1(1_Rq)| ≤ T_1(1_R|q|) ≤ CT(1_R|q|), and the same for T_1^*. So T_1 passes the tests of the known criterion (also every truncation of T_1, as 0 ≤ truncated kernel ≤ kernel) and is bounded. By (R) (tests with q = 1) the operator with kernel K1_{Ω≥c_2} is bounded. T ≤ C(T_1+this operator). **PROVED,** N = n+2μ. (For n = 2, B13-S2 with p = 2 gives the smaller number N = max m_i, without any condition on −θ_i and without the known criterion.)

## Step 4 (2026-12-30 16:09 PT): Scope, sources, self-check

**One idea for all four statements.** A sum of positive kernels |e(y)−d|^m over many d is, up to constants, of the form A|e(y)−c|^m+B (median). So in the usual proof for positive dyadic operators the partial sums on a cube K are controlled by exactly two test functions, 1_K and 1_K|e−c|^{m(p'−1)}. The mass A and the deviation B are stopped separately; when the centre c moves, the error is absorbed by B.

**Quoted, not proved here.** Only the known criterion for Ω_mΩ'-kernels, which the statement of B12-S2 allows; B13-S1, B13-S2 and B12-S1 use no black box except the dyadic maximal function and the 3ⁿ adjacent dyadic systems. My earlier reports on N017 are not used. No unrefereed preprint. No hint was requested: level 1.

**Remarks.** All tests here are global (norms over ℝⁿ), as in the statements; local versions were not studied. Common point masses are allowed everywhere. The method for the weight needs one linear coordinate e, so it does not cover isolated zeros for n ≥ 3 when p ≠ 2 (not asked).

**Self-check.** Steps 1 and 2 were re-read in the saved file (two clarifications added), Step 3 was checked once. Numerical plausibility test of Theorem Q on nested chains of 4, 8, 12, 18 cubes (M = 0, m = 1, one atom of σ and one of w per shell, random search): norm/test constant ≤ 1.30 for p = 2 and ≤ 1.26 for p = 3, no clear growth. This proves nothing; the case A_P ≠ B_P was not tested. Nobody else has checked the proofs.
**To audit first:** in Step 1 the two facts on 𝒦_G (classes (I), (II_i)), (1.2), (1.3) and the multiplicity in Σ_H‖g_H‖^{p'}; in Step 2 the choice of the medians (d_P from w for S_2, c_P from σ for S_1) and the operator E.
