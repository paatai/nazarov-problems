Curated by Paata Ivanisvili

# Blind reconstruction A: existence of operators that almost intertwine two unitary operators (N013)

- Level: 1 (statements only). Read before the proofs were saved: `blind_statements_A.md` and nothing else.
- Start: Tue Dec 29 2026, 09:30 PST (Pacific).
- End of the blind part: Tue Dec 29 2026, 09:36 PST (Pacific). The sections "Verdicts" and 0–5 were complete before `constructor_A.md` was opened.
- Program: `code_blind_A/check_formula_c.py`.

## Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (a) | VALID |
| Theorem 1 (b) | VALID (also with constants: m ≤ sup_t‖R_t‖ ≤ min(s, 2m)) |
| Theorem 1 (c) | VALID |
| Corollary 2 | VALID |

The constants 1 and 2 in m ≤ s ≤ 2m are both best possible (Remark 5.1). Wording: "weak limit point" has to be read as "cluster point" when the spaces are not separable (Remark 5.2).

## 0. Conventions and three general facts

Inner products are linear in the first variable. H₁, H₂ are arbitrary complex Hilbert spaces, separable or not. B(H₁,H₂) is the space of bounded operators, 𝔅_C = {Z ∈ B(H₁,H₂): ‖Z‖ ≤ C}. For linear A: ℂʳ → H₁ the adjoint A*: H₁ → ℂʳ is defined by ⟨A*h, x⟩ = (h, Ax); A is automatically bounded. The weak operator topology (WOT) on B(H₁,H₂) is given by the seminorms Z ↦ |(Zf,g)|, f ∈ H₁, g ∈ H₂. A **cluster point** of a sequence (Z_N) is a point X such that every WOT neighbourhood of X contains Z_N for infinitely many N. This is what "weak limit point" means below.

Put

  Φ(Z) = U₂^{−1} Z U₁, L = U₂^{−1}K.

Φ is a linear isometric bijection of B(H₁,H₂) and Φ^k(Z) = U₂^{−k} Z U₁^k. Multiplying (1) by U₂^{−1} from the left we get

  (1) ⟺ Φ(X) − X = L.  (1')

Also U₂^{−k−1}KU₁^k = Φ^k(L), so

  S_n = Σ_{k=0}^{n−1} Φ^k(L), R_t = Σ_{k≥0} t^kΦ^k(L), S₁ = L.  (2)

The series for R_t converges in norm because ‖t^kΦ^k(L)‖ ≤ t^k‖K‖.

**Fact 0.1 (compactness, no separability needed).** 𝔅_C is WOT compact. Consequently every sequence in 𝔅_C has a cluster point, and the cluster points lie in 𝔅_C.

*Proof.* Let P = ∏_{(f,g)∈H₁×H₂} {z ∈ ℂ: |z| ≤ C‖f‖‖g‖}, a compact space by Tychonoff's theorem. The map j: 𝔅_C → P, j(Z) = ((Zf,g))_{(f,g)}, is injective and is a homeomorphism onto its image, by the definition of the two topologies. The image is the set of all φ ∈ P which are linear in f and conjugate linear in g: by the Riesz representation theorem such a φ with |φ(f,g)| ≤ C‖f‖‖g‖ is φ(f,g) = (Zf,g) for a unique Z with ‖Z‖ ≤ C. Each of the conditions φ(αf+βf′,g) = αφ(f,g)+βφ(f′,g), φ(f,αg+βg′) = ᾱφ(f,g)+β̄φ(f,g′) involves three coordinates only, so it defines a closed set. The image is an intersection of closed subsets of P, hence compact. If a sequence (Z_N) in 𝔅_C had no cluster point, every point of 𝔅_C would have a neighbourhood which contains Z_N only for finitely many N; finitely many of these neighbourhoods cover 𝔅_C, a contradiction. The condition |(Zf,g)| ≤ C‖f‖‖g‖ is WOT closed, so 𝔅_C is WOT closed in B(H₁,H₂) and contains the cluster points. ∎

**Fact 0.2.** Φ is WOT continuous, because (Φ(Z)f,g) = (Z U₁f, U₂g). So the set 𝒮 of the bounded solutions of (1) is WOT closed: 𝒮 = {Z: (ZU₁f,U₂g) − (Zf,g) = (Lf,g) for all f,g}.

**Fact 0.3 (approximate solutions).** Let Z_N ∈ 𝔅_C, N = 1,2,…, and ‖Φ(Z_N) − Z_N − L‖ → 0. Then every cluster point X of (Z_N) is a solution of (1) and ‖X‖ ≤ C; there is at least one cluster point.

*Proof.* Existence and ‖X‖ ≤ C are Fact 0.1. Fix f, g and ε > 0. The set of all Z with |((Z−X)f,g)| < ε and |((Φ(Z)−Φ(X))f,g)| < ε is a WOT neighbourhood of X by Fact 0.2, so it contains Z_N for infinitely many N. Among them choose N with ‖Φ(Z_N) − Z_N − L‖‖f‖‖g‖ < ε. Then |((Φ(X) − X − L)f,g)| < 3ε. As ε, f, g are arbitrary, Φ(X) − X = L. ∎

## 1. Theorem 1 (a)

m = inf{‖X‖: X ∈ 𝒮}, and m = ∞ if 𝒮 = ∅.

**Step 1: s ≤ 2m.** Let X ∈ 𝒮. By (1'), Φ^k(L) = Φ^{k+1}(X) − Φ^k(X). The sum (2) telescopes:

  S_n = Φ^n(X) − X = U₂^{−n}XU₁^n − X.  (3)

Hence ‖S_n‖ ≤ ‖Φ^n(X)‖ + ‖X‖ = 2‖X‖ for all n ≥ 1. Take the supremum over n and the infimum over X. (If 𝒮 = ∅ there is nothing to prove.) In particular s < ∞ if (1) has a bounded solution.

**Step 2: if s < ∞, then every cluster point of X_N = −(1/N)Σ_{n=1}^N S_n is a solution of norm ≤ s.** Clearly ‖X_N‖ ≤ s. From (2),

  Φ(S_n) − S_n = Σ_{k=1}^{n}Φ^k(L) − Σ_{k=0}^{n−1}Φ^k(L) = Φ^n(L) − L.  (4)

(In the original notation: S_nU₁ − U₂S_n = U₂^{−n}KU₁^n − K.) Therefore

  Φ(X_N) − X_N = L − (1/N)Σ_{n=1}^NΦ^n(L) = L − (1/N)(S_{N+1} − L),

and ‖(1/N)(S_{N+1} − L)‖ ≤ (1/N)(s + ‖S₁‖) ≤ 2s/N → 0. Fact 0.3 with C = s gives the claim, and it gives the existence of a cluster point. So (1) has a bounded solution and m ≤ s.

Steps 1 and 2 prove: (1) has a bounded solution ⟺ s < ∞, and m ≤ s ≤ 2m (also in the case s = m = ∞).

**Step 3: the infimum m is attained.** Let 𝒮 ≠ ∅, so m < ∞. The sets 𝒮 ∩ 𝔅_{m+1/j}, j = 1,2,…, are nonempty, decreasing, and WOT compact (a WOT closed subset of a WOT compact set, Facts 0.1 and 0.2). Their intersection 𝒮 ∩ 𝔅_m is nonempty. Its elements are solutions of norm exactly m. So "the least norm" is justified.

**Step 4: all solutions.** Let X ∈ 𝒮. Then X′ ∈ 𝒮 ⟺ (X′−X)U₁ − U₂(X′−X) = 0 ⟺ X′ = X + Y with YU₁ = U₂Y, Y bounded. ∎

## 2. Theorem 1 (b)

Let q = sup_{0<t<1}‖R_t‖. We prove m ≤ q ≤ 2m, which contains the claim.

**q ≤ 2m.** Let X ∈ 𝒮. Since Φ^k(L) = Φ^{k+1}(X) − Φ^k(X) and all series converge in norm,

  R_t = Σ_{k≥0}t^kΦ^{k+1}(X) − Σ_{k≥0}t^kΦ^k(X) = −X + (1−t)Σ_{k≥1}t^{k−1}Φ^k(X),

so ‖R_t‖ ≤ ‖X‖ + (1−t)Σ_{k≥1}t^{k−1}‖X‖ = 2‖X‖.

**m ≤ q.** Let q < ∞. From (2), Φ(R_t) = Σ_{k≥0}t^kΦ^{k+1}(L) = t^{−1}(R_t − L). So

  Φ(R_t) − R_t = −L + (t^{−1} − 1)(R_t − L).

Put Z_N = −R_t with t = 1 − 1/(N+1). Then ‖Z_N‖ ≤ q and ‖Φ(Z_N) − Z_N − L‖ ≤ (t^{−1}−1)(q + ‖L‖) = (q+‖L‖)/N → 0. By Fact 0.3 there is a solution X with ‖X‖ ≤ q. ∎

*Addition.* q ≤ s: by (2), (1−t)Σ_{n≥1}t^{n−1}S_n = Σ_{k≥0}Φ^k(L)(1−t)Σ_{n≥k+1}t^{n−1} = R_t (if s < ∞ the double series converges absolutely, since ‖S_n‖ ≤ s; in any case ‖S_n‖ ≤ n‖L‖ is enough). So m ≤ q ≤ min(s,2m).

## 3. Theorem 1 (c)

K = BA* with A: ℂʳ → H₁, B: ℂʳ → H₂ linear. (Every bounded operator of rank ≤ r has this form. r need not be the rank.)

**The measures.** M_A(E) = A*1_E(U₁)A is a nonnegative r×r matrix for every Borel set E ⊂ 𝕋, because 1_E(U₁) is an orthogonal projection: ⟨M_A(E)x,x⟩ = ‖1_E(U₁)Ax‖². It is countably additive, because the spectral measure is. For every integer j the spectral theorem gives

  ⟨A*U₁^jA x, y⟩ = (U₁^jAx, Ay) = ∫ζ^j d(1_{(·)}(U₁)Ax,Ay) = ⟨∫ζ^jdM_A(ζ) x, y⟩, i.e. A*U₁^jA = ∫ζ^jdM_A.  (5)

In the same way B*U₂^jB = ∫ζ^jdM_B.

**Factorization.** Write the vectors of ℂ^{nr} = (ℂʳ)ⁿ as x = (x₀,…,x_{n−1}), x_k ∈ ℂʳ, and define

  𝒜: ℂ^{nr} → H₁, 𝒜x = Σ_{k=0}^{n−1}U₁^{−k}Ax_k,  ℬ: ℂ^{nr} → H₂, ℬx = Σ_{k=0}^{n−1}U₂^{−k−1}Bx_k.

As (U₁^{−k})* = U₁^k, we have (𝒜x,h) = Σ_k⟨x_k,A*U₁^kh⟩, that is 𝒜*h = (A*U₁^kh)_{0≤k<n}. Hence

  ℬ𝒜*h = Σ_{k=0}^{n−1}U₂^{−k−1}BA*U₁^kh = S_nh, i.e. S_n = ℬ𝒜*.  (6)

In the same way ℬ*g = (B*U₂^{k+1}g)_{0≤k<n}.

**The Gram matrices.** The l-th component of 𝒜*𝒜x is A*U₁^lΣ_kU₁^{−k}Ax_k = Σ_kA*U₁^{l−k}A x_k. By (5) the block of 𝒜*𝒜 in the block row l and the block column k is ∫ζ^{l−k}dM_A. The l-th component of ℬ*ℬx is B*U₂^{l+1}Σ_kU₂^{−k−1}Bx_k = Σ_kB*U₂^{l−k}Bx_k; the extra factor U₂^{−1} cancels. So, with l = row and k = column,

  𝒜*𝒜 = T_n(M_A), ℬ*ℬ = T_n(M_B).  (7)

**The norm.** By (6), S_n*S_n = 𝒜ℬ*ℬ𝒜* is a bounded nonnegative operator on H₁, so its norm is its spectral radius. For bounded operators P: V → W, Q: W → V the operators PQ and QP have the same spectrum outside 0 (if λ ≠ 0 and QP − λ has the inverse R, then λ^{−1}(PRQ − 1) is the inverse of PQ − λ), so ρ(PQ) = ρ(QP). Apply this twice, first with P = 𝒜 and Q = ℬ*ℬ𝒜*, then with the two matrices T_n:

  ‖S_n‖² = ‖S_n*S_n‖ = ρ(𝒜·ℬ*ℬ𝒜*) = ρ(ℬ*ℬ𝒜*·𝒜) = ρ(T_n(M_B)T_n(M_A)) = ρ(T_n(M_A)T_n(M_B)).  (8)

This holds for every bounded K = BA*, whether or not (1) is solvable. From (8), sup_nρ(T_n(M_A)T_n(M_B)) = s², and (a) gives the criterion and m² ≤ s² ≤ 4m². ∎

*Check of the inverse formula.* (PQ−λ)·λ^{−1}(PRQ−1) = λ^{−1}(P(QP)RQ − PQ − λPRQ + λ) = λ^{−1}(P(QP−λ)RQ − PQ + λ) = λ^{−1}(PQ − PQ + λ) = 1, and the product in the other order is computed in the same way.

**Numerical check.** `code_blind_A/check_formula_c.py`: random unitary U₁, U₂ of sizes (4,5), (7,3), (9,9), random complex A, B, r = 1,2,3, n = 1,2,5,11. The left side is computed from the sum S_n, the right side from the eigenvectors of U₁, U₂ (atoms and masses of M_A, M_B). Largest relative error in the 36 cases: 6.2·10^{−15}. Negative controls: if in **one** of the two factors ζ^{l−k} is replaced by ζ^{k−l} (n ≥ 2), or the masses are transposed (r ≥ 2), the formula fails in every case, with a relative deviation between 2·10^{−3} and 2. So the check distinguishes the conventions. The identity (4), the identities of Section 2 and the inequalities 1 ≤ s/m ≤ 2, 1 ≤ q/m ≤ 2 were also checked on random examples.

## 4. Corollary 2

Take r = 1, Az = za, Bz = zb for z ∈ ℂ. Then ⟨A*h,z⟩ = (h,za) = (h,a)z̄, so A*h = (h,a) and BA* = (·,a)b. Moreover M_A(E) = A*1_E(U₁)a = (1_E(U₁)a,a) = μ(E), and M_B(E) = (1_E(U₂)b,b) = ν(E). The corollary is Theorem 1 (c) for r = 1. ∎

## 5. Remarks on the wording

**5.1. The constants in m ≤ s ≤ 2m are best possible.**

- *s = 2m:* H₁ = H₂ = ℂ, U₁ = 1, U₂ = −1, K = 1. The only solution is X = 1/2, and S_n = −1 for odd n, S_n = 0 for even n. So m = 1/2, s = 1.
- *s = m:* let 0 < a ≤ 1 and let ν_a be the Riesz product ∏_{j≥0}(1 + a Re ζ^{3^j}), a probability measure on 𝕋 with |ν̂_a(n)| ≤ a/2 for n ≠ 0 and equality for n = ±3^j. It is singular with respect to the Lebesgue measure because Σa² = ∞ (Zygmund). Let U₁e_k = e_{k+1} on ℓ²(ℤ), let U₂ be the multiplication by ζ on L²(ν_a), X_ah = (h,e₀)·1, K = X_aU₁ − U₂X_a (rank ≤ 2). The solution of (1) is unique: if YU₁ = U₂Y, then (U₂^kYh,Yh) = (U₁^kh,Y*Yh) for all k ∈ ℤ, so the spectral measure of Yh with respect to U₂ is absolutely continuous and singular, and Yh = 0. Hence m = ‖X_a‖ = 1. By (3), S_n = (·,e_{−n})ζ^{−n} − (·,e₀)1. Since e_{−n} ⊥ e₀, the norm of S_nS_n* = (·,ζ^{−n})ζ^{−n} + (·,1)1 is the norm of the Gram matrix of the unit vectors ζ^{−n} and 1, i.e. ‖S_n‖² = 1 + |ν̂_a(n)|. So s² = 1 + a/2, which tends to 1 as a → 0. The direct sum of the examples a = 1/j, j ≥ 1, with X_{1/j} multiplied by 1/s_j, has s = 1 and m = sup_j1/s_j = 1. So m = s ≠ 0 is possible (with K of infinite rank), and for K of rank ≤ 2 the ratio s/m can be arbitrarily close to 1.

**5.2. "Weak limit point".** If H₁, H₂ are separable, 𝔅_C is metrizable in the WOT, and the cluster points are the limits of weakly convergent subsequences. In general one has to say "cluster point" (or limit of a subnet): there may be no convergent subsequence at all. Example: let Γ be the set of all strictly increasing sequences γ = (n_i) of positive integers. For every γ choose d^γ: ℤ → {0,1} such that the averages (1/n_i)Σ_{k=1}^{n_i}d^γ(k) do not converge as i → ∞ (pass to a very sparse subsequence and let d^γ alternate between long blocks of zeros and ones). On H₁ = H₂ = ⊕_{γ∈Γ}ℓ²(ℤ) let U₁ = U₂ = U be the direct sum of the bilateral shifts, X₀ = ⊕diag(d^γ), K = X₀U − UX₀. Then s ≤ 2, and by (3) −(1/n)Σ_{k≤n}S_k = X₀ − (1/n)Σ_{k≤n}U^{−k}X₀U^k has the diagonal matrix entry d^γ(0) − (1/n)Σ_{k≤n}d^γ(k) at the vector e₀ of the summand γ. So this sequence does not converge along the subsequence γ, for any γ.

**5.3. "Least norm".** The word is justified, since the infimum is attained (Step 3). If s = ∞ there is no solution, and m has to be read as +∞.

**5.4. The index convention in (c).** In "(∫ζ^{l−k}dM)_{0≤l,k<n}" the first index l is the row. If k is taken as the row in **both** factors, the spectral radius does not change: this replaces T_n(M) by JT_n(M)J, where J is the flip x_k ↔ x_{n−1−k}. It is not allowed to use different conventions in the two factors (see the negative controls).

**5.5. The representation K = BA* is not unique.** This does no harm: by (8) the spectral radius equals ‖S_n‖², which depends only on K. For instance A′ = AC, B′ = BC*^{−1} with invertible C gives M_{A′} = C*M_AC, M_{B′} = C^{−1}M_BC*^{−1}, and T_n(M_{A′})T_n(M_{B′}) is similar to T_n(M_A)T_n(M_B).

**5.6. sup_n cannot be replaced by lim or liminf.** For U₁ = 1, U₂ = −1 the norms ‖S_n‖ alternate between ‖K‖ and 0. Moreover liminf‖S_n‖ < ∞ does not imply s < ∞: let U₁ = 1, U₂ = diag(e^{2πi/q_j}), and X = diag(j) (unbounded), K = diag(j(1 − e^{2πi/q_j})), where q_j is a multiple of q_{j−1} and q_j ≥ j²q_{j−1}. Then K is bounded, S_n = diag(j(e^{−2πin/q_j} − 1)), and for n = q_i the entries with j ≤ i vanish and the others are at most 2πjq_i/q_j ≤ 2π/j. So ‖S_{q_i}‖ → 0, but s = ∞.

**5.7.** The statements do not need unitary operators with a special spectral type, and no assumption on the kernels or on the multiplicity is used. The proof of (a) and (b) uses only that Φ is an isometric, linear, WOT continuous bijection.

## Comparison

(Written after the sections above were saved; then `constructor_A.md` was opened.)

**Result.** Both proofs establish the same statements, with the same constants. No error was found in the constructor's proof. I checked every displayed identity there: the telescoping sum, S_kU₁ − U₂S_k = U₂^{−k}KU₁^k − K, the formula U₂S_{n+1} = Σ_{k=0}^nU₂^{−k}KU₁^k, the Abel identity −(R_tU₁ − U₂R_t) = K − (1−t)R_tU₁, and the two Gram matrices.

**Same method.** (a) telescoping, Cesàro means, weak compactness; (b) Abel means; (c) the factorization S_n = ℬ𝒜* with 𝒜*𝒜 = T_n(M_A), ℬ*ℬ = T_n(M_B), and ρ(CD) = ρ(DC). So the blind reconstruction is not an independent *method*; it is an independent confirmation of the statements and of the index conventions.

**Differences.**

1. I write (1) as Φ(X) − X = L with the isometry Φ(Z) = U₂^{−1}ZU₁. Then (a) and (b) are statements about an arbitrary isometric, WOT continuous, linear bijection.
2. In (b) I use Φ(R_t) = t^{−1}(R_t − L). The constructor uses −(R_tU₁ − U₂R_t) = K − (1−t)R_tU₁. The two formulas are equivalent; the second one avoids the division by t. I also state the constants m ≤ sup_t‖R_t‖ ≤ min(s,2m), which are not stated in the constructor's file.
3. The constructor uses the weak compactness of balls and the attained infimum in one sentence each. Here they are proved for non-separable spaces (Fact 0.1, Step 3), and "weak limit point" is defined as a cluster point. Example 5.2 shows that this is necessary: in a non-separable space there may be no weakly convergent subsequence.
4. The sharpness of both constants in m ≤ s ≤ 2m (Remark 5.1) and the examples of Remark 5.6 are not in the constructor's file.

**Suggested changes of the wording of the theorem (optional).** Write "every cluster point in the weak operator topology" for "every weak limit point"; say that m = ∞ if there is no solution; say that l is the row index in T_n(M).

**On the constructor's Remark 1.** For rank ≥ 2 the question whether a testing condition on arcs is enough is not answered in that file. It is discussed in `testing_notes_A.md`.
