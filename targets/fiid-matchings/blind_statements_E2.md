Curated by Paata Ivanisvili.

# Blind reconstruction E, LEVEL 2 — key lemmas given (target `fiid-matchings`, problem N196, two-ended groups)

Level 1 (`blind_reconstruction_E.md`, md5 dc3885d4…, which you MAY read, with `code_blind_E/`) found X1(i), X1(iii), the "only if"
half of the gcd statement and X2 VALID. It found X1(ii), X3 and X4 NOT RECONSTRUCTED in exactly one case, B′: S ∩ Δ = ∅, and π(S)
has no even element coprime to an odd one. The missing step was Lemma O there.

At level 2 you are given the statements of the key lemmas of the constructor's argument for X1(ii), without proofs. Reconstruct
each lemma you use with your own proof, or show where it fails. Then decide X1(ii) in full (in particular in case B′), and with it
X3 and X4 in full. Record that this is a level-2 reconstruction.

**Allowed reading:** this file, `blind_statements_E.md` and everything it allows, and your own level-1 file and code.
**Forbidden:** everything `blind_statements_E.md` forbids. In particular: `constructor_E.md`, `code_E/`, `audit_hostile_E.md`,
`code_hostile_E/`, `AUDIT.md`, the other blind and audit files, `STATE.md`, `PROGRESS.md`, and the git history.
**Write only:** `targets/fiid-matchings/blind_reconstruction_E2.md`, and new code files in `targets/fiid-matchings/code_blind_E/`
whose names end in `_l2.py`. Do not edit your level-1 file.

## Notation (in addition to the level-1 brief)
- m := |Δ|, L_n := π^{-1}(n), G_I := the subgraph of G induced on π^{-1}(I), and Σ_ℓ := G_{[1,ℓ]}.
- S_k := {s ∈ S : π(s) = k}, S_0 = S ∩ Δ, and H := ⟨S_0⟩.
- Q := {k ≥ 1 : S_k ≠ ∅}, R := max Q, and σ_Q := Σ_{q∈Q} q. Fix integers (a_q)_{q∈Q} with Σ_q a_q q = 1 and Σ_q |a_q| minimal, and
  put C_Q := Σ_q |a_q| and M := Σ_q |a_q| q.
- Level graph Λ: the graph on ℤ with n ~ n′ iff |n − n′| ∈ Q.
- Loop group: for finite J ⊆ ℤ and n ∈ J,
  W(J,n) := {s_1⋯s_k : k ≥ 0, s_i ∈ S, π(s_1⋯s_k) = 0, and n + π(s_1⋯s_i) ∈ J for 1 ≤ i ≤ k} ⊆ Δ.
- Gallai–Edmonds sets (Lovász–Plummer, Thm 3.2.1) of a finite graph F:
  - D is the set of vertices missed by some maximum matching;
  - A := N(D) ∖ D;
  - C is the rest.
  def(F) := |V(F)| − 2ν(F) = c(F[D]) − |A|.

## Key lemmas (statements only)

**L1 (pairing).** (i) For q ∈ Q and k ≥ 1, 2qk ∈ P. (ii) P + P ⊆ P. (iii) P contains every sufficiently large even number.

**L2 (components over a set of levels).** Let J ⊆ ℤ be finite with Λ[J] connected, and n ∈ J.
- (a) W(J,n) is a subgroup of Δ containing H. Also W(J+k, n+k) = W(J,n), and W(J,n) ⊆ W(J′,n) if J ⊆ J′.
- (b) For every component K of G_J and every x ∈ K ∩ L_n, K ∩ L_n = x·W(J,n).
- (c) Every component of G_J meets every level L_{n′}, n′ ∈ J, in exactly h_J := |W(J,n)| vertices, and h_J does not depend on
  n ∈ J. G_J has exactly m/h_J components, and Δ permutes them transitively.

**L3 (Gallai–Edmonds decomposition of a slab).** Let I ⊆ ℤ be finite, and D, A, C the Gallai–Edmonds sets of G_I.
- (a) There is a partition I = I_D ⊔ I_A ⊔ I_C with D = π^{-1}(I_D), A = π^{-1}(I_A) and C = π^{-1}(I_C).
- (b) If n ∈ I_D, n′ ∈ I and |n − n′| ∈ Q, then n′ ∈ I_D ∪ I_A.
- (c) Call the components of Λ[I_D] the D-clusters, and let 𝒥 be their set. The components of G[D] are exactly the components of
  the graphs G_J, J ∈ 𝒥. For each J ∈ 𝒥, h_J and |J| are odd.
- (d) def(G_I) = m·(Σ_{J∈𝒥} 1/h_J − |I_A|).

**L4 (window).** There is ℓ₁ ≥ 1 with W([0, ℓ₁−1], 0) = Δ. Consequently, if m is even, no D-cluster of any slab contains ℓ₁
consecutive integers.

**L5 (splitting).** If ℓ ∉ P, then the set I_C of the slab Σ_ℓ contains no R consecutive integers.

**L6 (counting identity).** Let ℓ ≥ 1, use the notation of L3 for I = [1,ℓ], and define:
- for n ∈ [1,ℓ], λ(n) := 2|Q| − (the degree of n in Λ[[1,ℓ]]);
- for J ∈ 𝒥 and q ∈ Q, c_q(J) := #{n ∈ J : n+q ∉ J}, and ε_J := Σ_{q∈Q} (c_q(J) − 1) ≥ 0;
- for a ∈ I_A, β(a) := 2|Q| − #{n ∈ I_D : |n − a| ∈ Q} ≥ 0.

Then:
- (C1) 2|Q|·(|𝒥| − |I_A|) + 2Σ_{J∈𝒥} ε_J + Σ_{a∈I_A} β(a) = Σ_{n∈I_D} λ(n) ≤ 2σ_Q;
- (C3) 2|Q|·Σ_{J∈𝒥} (1 − 1/h_J) + 2|Q|·def(Σ_ℓ)/m + 2Σ_{J∈𝒥} ε_J + Σ_{a∈I_A} β(a) ≤ 2σ_Q, all four terms being ≥ 0.

**L7 (runs).** Let J ⊆ ℤ be finite and non-empty, and r(J) the number of maximal runs of consecutive integers in J. Then
r(J) ≤ C_Q · max_{q∈Q} c_q(J) ≤ C_Q (1 + ε_J).

**L8 (Λ on intervals).**
- (a) Λ[W] is connected for every interval W of at least M integers.
- (b) If Q contains an even number, then Λ[W] contains a closed walk of odd length for every interval W of at least 2R integers.

## The assembly for X1(ii) (statements of the steps; prove each)
Assume m is even, some π(s) is even, and |H| is odd (otherwise X1(i) applies). Let ℓ ∉ P, and call a D-cluster J of Σ_ℓ *bad* if
h_J ≥ 3 or |J| ≥ 2.
- **Step 1.**
  - At most 3σ_Q/2 clusters have h_J ≥ 3.
  - A bad cluster with h_J = 1 forces S_0 = ∅ and |Q| ≥ 2, and has ε_J ≥ 1; so there are at most σ_Q such clusters.
  - Every J ∈ 𝒥 has |J| ≤ C_Q (1+σ_Q)(ℓ₁−1).
  - At most 2σ_Q levels a ∈ I_A have β(a) ≥ 1.
- **Step 2.** Put N := 3σ_Q C_Q (1+σ_Q)(ℓ₁−1) + 2σ_Q and ℓ* := N + (N+1)·max(M, 2R). If ℓ ≥ ℓ*, then [1,ℓ] contains an
  interval W with |W| ≥ max(M, 2R) that meets no bad cluster and no a ∈ I_A with β(a) ≥ 1.
- **Step 3.** W contains no C-level. (Otherwise W ⊆ I_C by L8(a) and the definitions, contradicting L5.)
- **Step 4.** Every edge of Λ[W] joins W ∩ I_D to W ∩ I_A. If S_0 = ∅, this contradicts L8(b). If S_0 ≠ ∅, every D-cluster is bad,
  so W ⊆ I_A, which contradicts β(min W) = 0.
- **Conclusion.** [ℓ*, ∞) ⊆ P.

## What to deliver
- For each of L1–L8 and Steps 1–4: VALID (your own proof; you may reuse your level-1 proofs where they already cover the
  statement, citing your own section), INVALID (a failing step or a counterexample), or NOT RECONSTRUCTED (the precise missing step).
- Then give verdicts for X1(ii) in full, X3 in full and X4 in full, and say explicitly whether case B′ is now covered.
- Priority: L6 (C1)/(C3), L5, L7, L8(b) and Step 1, which are the parts your level-1 file does not already contain.
- Numerics are evidence only; the level-1 rules apply (at most 2 cores, `nice -n 10`, files < 1 MB).
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands.
- Aim to finish within about 75 minutes. When done, send the coordinator (SendToAgent "parent") the verdicts and the md5 of
  `blind_reconstruction_E2.md`, then end your turn.
