# NOTE — five-conditions (P011-Q2): are the five NTV conditions independent?

Status of this note: written by the note-writer (2026-12-06). Locked statement in §2; ledger in §6.

## 1. Source

F. Nazarov, S. Treil, A. Volberg, *The Bellman functions and two-weight inequalities for Haar multipliers*,
J. Amer. Math. Soc. 12 (1999), no. 4, 909–928; arXiv:math/9711209 (v1 TeX in `data/src/P011/main.tex`).
§10 "Concluding remarks", item 2), p. 35 of the arXiv PDF (TeX lines 2445–2448):

> 2) One wonders whether the 5 conditions in our list in Section 1 are independent. This is most probably so, but
> the proof should be quite involved. At least it follows from [N] that (1.1) does not imply neither (1.2) nor (1.3).

[N] = F. Nazarov, *A counterexample to a problem of Sarason on boundedness of the product of two Toeplitz operators*,
preprint 1996.

## 2. Precise statement (interpretation fixed)

Dyadic grid on ℝ: 𝒟 = {[k2^j,(k+1)2^j) : j,k ∈ ℤ}; for I ∈ 𝒟, I_± are its left/right halves, ⟨f⟩_I = |I|^{-1}∫_I f,
Δ_I f := ⟨f⟩_{I_-} − ⟨f⟩_{I_+}. Weights: v, w ≥ 0 locally integrable with 0 < ⟨v⟩_I, ⟨w⟩_I < ∞ for all I ∈ 𝒟.
Put α_I = |Δ_I v/⟨v⟩_I| · |Δ_I w/⟨w⟩_I| · |I| (TeX l. 312) and T_0 f = Σ_I |I|^{-1}⟨f⟩_I χ_I α_I.
The five conditions (each: "there is C < ∞ such that for all J ∈ 𝒟"):

- (1.1) ⟨v⟩_J ⟨w⟩_J ≤ C  (joint A_2; TeX l. 434).
- (1.2) |J|^{-1} Σ_{I⊆J} |Δ_I w|² ⟨v⟩_I |I| ≤ C ⟨w⟩_J  (TeX l. 480; = item 3 of Thm 0.2).
- (1.3) |J|^{-1} Σ_{I⊆J} |Δ_I v|² ⟨w⟩_I |I| ≤ C ⟨v⟩_J  (TeX l. 486; = item 2 of Thm 0.2; numbering of Thm 0.2 is swapped).
- (T0-1) |J|^{-1} ∫_J ( Σ_{I⊆J} |I|^{-1} χ_I ⟨w⟩_I α_I )² v ≤ C ⟨w⟩_J  (Thm 0.3 item 1, TeX l. 362).
- (T0-2) |J|^{-1} ∫_J ( Σ_{I⊆J} |I|^{-1} χ_I ⟨v⟩_I α_I )² w ≤ C ⟨v⟩_J  (Thm 0.3 item 2).

Useful forms: |I|^{-1}⟨w⟩_Iα_I = |Δ_I v||Δ_I w|/⟨v⟩_I and |I|^{-1}⟨v⟩_Iα_I = |Δ_I v||Δ_I w|/⟨w⟩_I.
Theorem 0.2 + Theorem 0.3 of P011: all five together ⟺ sup_σ ‖T_σ‖_{L²(w^{-1})→L²(v)} < ∞ (T_σ Haar multipliers, σ_I = ±1);
(T0-1)+(T0-2) ⟺ T_0 bounded L²(w^{-1})→L²(v).

Interpretation choices (fixed):
- "the 5 conditions in our list in Section 1": Section 1 of the arXiv text displays only (1.1)–(1.3); the five are
  (1.1), (1.2), (1.3) and the two testing conditions of Thm 0.3 that replace item 4 of Thm 0.2 (catalogue reading).
- We use I ⊆ J (Thm 0.2 writes ⊆, Thm 0.3 writes ⊂). Every example below is checked so that it works for both readings.
- **Independence (main statement)**: for each of the five conditions there is a pair (v,w) satisfying the other four
  and violating it. **Scaling**: under (v,w) → (λv, μw) every one of the five best constants is multiplied by λμ, so the
  quantitative version "C_k is not bounded by any function of the other four constants" is equivalent to
  sup C_k / max_{j≠k} C_j = ∞ over admissible pairs; a gluing lemma (constructor_A §3) passes from quantitative to
  qualitative examples when blocks are normalized.
- **Strong independence (stretch)**: the full table: for every subset S of the five and k ∉ S, decide whether S ⇒ k.

Symmetry v ↔ w swaps (1.2)↔(1.3), (T0-1)↔(T0-2) and fixes (1.1). Hence independence ⟺ the three non-implications

- **(N1)** (1.2)+(1.3)+(T0-1)+(T0-2) ⇏ (1.1);
- **(N2)** (1.1)+(1.3)+(T0-1)+(T0-2) ⇏ (1.2);
- **(N3)** (1.1)+(1.2)+(1.3)+(T0-2) ⇏ (T0-1).

## 3. Known results (verified in the TeX unless stated)

- [N] (quoted in P011 §1, TeX l. 500, and §10): (1.1) ⇏ (1.2) and (1.1) ⇏ (1.3). (Proof not in P011; not checked.)
- One-weight case v = w^{-1}: (1.1) (= A_2) ⇒ (1.2), (1.3) (P011 l. 490–498, via [FKP], [B]); in fact A_2 ⇒ all five.
- Thm 3.1 (l. 767): (1.2) + (1.3) + (v ∈ A_∞ or w ∈ A_∞) ⇒ T_0 bounded (so ⇒ (T0-1), (T0-2)).
- Thm 3.2 (l. 836): w ∈ A_∞(v), v, w doubling ⇒ [T_0 bounded ⟺ (1.1)].
- Lemma 3.3 (l. 863): (1.1) with constant Q ⇒ Σ_{I⊆J} |Δ_I v||Δ_I w||I| ≤ c √Q |J| (⟨v⟩_J⟨w⟩_J)^{1/2}
  (the T_0 bilinear form on the pair (χ_J w, χ_J v) is controlled by (1.1) alone).
- Openness: `catalog/openness/A1_bellman.md` (2026-12-06): STILL OPEN, tractability medium-high; 273 citing works scanned,
  no later treatment; a rough unchecked sketch suggests v = w = log(e+|x|) for (N1).

## 4. Case split and tractability

- (N1): expected easy (v = w unbounded but slowly varying). Planned: dyadic step weight v = w = W, W = k+2 on [2^k,2^{k+1}).
- (N2): (1.2) must fail while (T0-1) holds. Since (T0-1) dominates Σ_I p_I²·[(1.2)-term at I] (p_I = Δ_Iv/⟨v⟩_I), the
  (1.2)-mass must sit at intervals where v barely oscillates, yet (1.1) must be kept along the w-concentration. Hard.
- (N3): Sawyer-type asymmetry of the positive operator T_0 inside the class (1.1)–(1.3). Needs v, w ∉ A_∞ (Thm 3.1)
  and products ⟨v⟩_I⟨w⟩_I ≪ C on the relevant intervals (Cauchy–Schwarz: T_0 form ≤ (1.2)^{1/2}(1.3)^{1/2}/inf √(⟨v⟩⟨w⟩)). Hard.
- Partial table entries (subsets) are tractable with "spine" weights (constant on [2^{-k-1},2^{-k})).

## 5. Forbidden / false routes

- (N3) with v ∈ A_∞ or w ∈ A_∞: impossible (Thm 3.1). With w ∈ A_∞(v) and both doubling: impossible (Thm 3.2).
- (N2), (N3) with one-weight pairs v = w^{-1}: impossible (A_2 ⇒ everything).
- (N2) with "separated oscillation" (Δ_Iv·Δ_Iw = 0 for all I, so T_0 = 0): impossible — then (1.1) with constant Q
  implies (1.2), (1.3) with constant 4Q (constructor_A, Bellman function 4b(Q−ab)).
- (N3) with weights comparable to constants (on all of J up to fixed factors): impossible, (1.2)+(1.3) ⇒ (T0-1),(T0-2).
- Spine weights (only the intervals [0,2^{-k}) split): (1.2) and (T0-1) are comparable there; cannot give (N2) or (N3).
- Level-uniform Riesz products (same Rademacher pattern, per-level parameters): cannot give (N2) or (N3) (constructor_A §8).

## 6. Claims ledger

| # | Claim | Tag | Pointer |
|---|---|---|---|
| C1 | (N1): v = w = W (dyadic log) satisfies (1.2),(1.3),(T0-1),(T0-2), fails (1.1) | [to prove] | constructor_A §2 |
| C2 | Gluing lemma: quantitative blocks ⇒ qualitative example | [to prove] | constructor_A §3 |
| C3 | Δ_Iv·Δ_Iw ≡ 0 ⇒ ((1.1) const Q ⇒ (1.2),(1.3) const 4Q) | [to prove] | constructor_A §4 |
| C4 | Identity: under (1.1), (1.2) ⟺ one-sided bound on Σ_{I⊆J}(−Δ_IvΔ_Iw)⟨w⟩_I|I| ≲ w(J) | [to prove] | constructor_A §5 |
| C5 | Spine example: (1.1),(1.3),(T0-2) hold, (1.2),(T0-1) fail | [to prove] | constructor_A §6 |
| C6 | (N2) | [to prove] / open | constructor_A |
| C7 | (N3) | [to prove] / open | constructor_A |
