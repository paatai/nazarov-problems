# Blind reconstruction D (level 1): "(T0-2) + V < ∞ ⇒ (T0-1)"

Date 2026-12-06. Level 1: I was given only the hypotheses and the claimed conclusion.
Read: `targets/ROLES.md`, `NOTE.md` §§1–3 only, and the source TeX `data/src/P011/main.tex` (definitions of α_I and T_0,
Theorems 0.2–0.3, §1). Not read: `constructor_A.md`, `constructor_B.md`, `audit_hostile*.md`, `blind_reconstruction*.md`, `AUDIT.md`,
`code_A/`, `code_B/`. Scratch code: `/tmp/bdrec/` (exact rational arithmetic; at most 2 cores). Not part of the repository.

## Verdict

**VALID** for the inclusive reading I ⊆ J fixed in NOTE §2. I reconstructed an independent complete proof, and it gives a
*sharper* constant:

  (T0-1) holds with constant **T'·(1 + V + √(V² + V))** ≤ T'(1 + √V + 2V) ≤ T'(1 + √(2V) + 4V).

The proof uses only the nonnegativity of one "charge" sequence D (§1). It does not use (1.1), (1.2), (1.3), doubling, or any regularity.

**Caveat (must go into the ledger).** Under the *strict* reading I ⊊ J of the testing sums (the literal "I ⊂ J" of
Thm 0.3 in the source), the Proposition is **false**. §4 gives an explicit two-level example with V = (1−ε)² < 1 (exactly the V
of the claim) and (T0-1)-constant / (T0-2)-constant = 1/ε. So any write-up must state the ⊆ convention explicitly.

I did not compare with the written proof, because the task forbids reading it. §6 says what to compare.

---

## 0. Notation

For I ∈ 𝒟: a_I = ⟨v⟩_I, b_I = ⟨w⟩_I, and x_I, y_I ∈ (−1,1) are defined by ⟨v⟩_{I∓} = a_I(1 ± x_I), ⟨w⟩_{I∓} = b_I(1 ± y_I). Then
Δ_I v = 2a_I x_I, Δ_I w = 2b_I y_I, α_I = 4|x_I y_I|·|I|. Put

  c_I := 4|x_I y_I|, so |I|^{-1}⟨w⟩_I α_I = c_I b_I and |I|^{-1}⟨v⟩_I α_I = c_I a_I,

  P^w_J := Σ_{I⊆J} c_I b_I χ_I,  P^v_J := Σ_{I⊆J} c_I a_I χ_I   (the two T_0-potentials).

(T0-1) with constant C ⟺ ∫_J (P^w_J)² v ≤ C·w(J) for all J; (T0-2) with constant C ⟺ ∫_J (P^v_J)² w ≤ C·v(J) for all J.

Walks: π_w(J→I) = w(I)/w(J) is the product of the factors (1 ± y)/2 along the path; π_v(J→I) = v(I)/v(J) is the same with x.
The ratio u_I := v(I)/w(I) = a_I/b_I is a martingale for the w-walk. Its relative jumps are ρ = (x−y)/(1+y) (to I_−) and
ρ = −(x−y)/(1−y) (to I_+), with conditional w-variance σ_I² := (x_I − y_I)²/(1 − y_I²). This equals the χ²-divergence of the v-step
from the w-step at I; I checked the task's description of these jumps and of σ_I². Put V(J) := Σ_{I⊆J} π_w(J→I) σ_I², so that V = sup_J V(J).

## 1. Normalised form: one charge, two walks [proved]

**Mutual energy:** M(I) := Σ_{I'⊆I} c_{I'} a_{I'} b_{I'} |I'| = Σ_{I'⊆I} |Δ_{I'}v||Δ_{I'}w||I'| = ∫_I P^w_I v = ∫_I P^v_I w ∈ [0,∞].
This is the T_0 bilinear form on (χ_I w, χ_I v); the two integrals agree because the kernel of T_0 is symmetric.

**Charge:** D(I) := 2c_I M(I)/|I| − c_I² a_I b_I = c_I² a_I b_I + 2c_I (M(I_−) + M(I_+))/|I| ≥ 0 (and D(I) := 0 if c_I = 0).
The second form uses M(I) = c_I a_I b_I |I| + M(I_−) + M(I_+).
In the original notation, D(I) = (|Δ_I v Δ_I w| / (⟨v⟩_I⟨w⟩_I)) · (2m(I) − |Δ_I v Δ_I w|), where m(I) = |I|^{-1} Σ_{I'⊆I} |Δ_{I'}v||Δ_{I'}w||I'|.

**Lemma 1.** For every J ∈ 𝒟 (identities in [0,∞]):

  ∫_J (P^w_J)² v = Σ_{I⊆J} D(I) w(I),  ∫_J (P^v_J)² w = Σ_{I⊆J} D(I) v(I).

Equivalently, with S(J) := Σ_{I⊆J} π_w(J→I) D(I) = E_w^J Σ_{k≥0} D(I_k) and G(J) := Σ_{I⊆J} π_v(J→I) D(I) = E_v^J Σ_{k≥0} D(I_k):

  **best (T0-1) constant = sup_J S(J),  best (T0-2) constant = sup_J G(J).**

So (T0-1) and (T0-2) are the Carleson conditions of **the same** nonnegative sequence D, taken with respect to w (along the w-walk)
and with respect to v (along the v-walk) respectively. Nothing else distinguishes them.

*Proof.* For β_k ≥ 0 we have (Σ_k β_k)² = Σ_k β_k (2Σ_{l≥k} β_l − β_k), valid in [0,∞]. At a point t, apply this to the chain of
I ∋ t with I ⊆ J: (P^w_J)² = Σ_{I⊆J} c_I b_I χ_I (2P^w_I − c_I b_I), and every summand is ≥ c_I b_I χ_I P^w_I ≥ 0. Integrate against v
(Tonelli): Σ_I c_I b_I (2M(I) − c_I a_I b_I |I|) = Σ_I w(I)·D(I), since c_I b_I = c_I w(I)/|I|. Dividing by w(J) gives S(J). The second
identity follows from the same computation with a and b exchanged. ∎

If (T0-2) holds with T' < ∞, then G(I) ≤ T' for all I. Hence 0 ≤ D(I) ≤ G(I) ≤ T' (the term I' = I has π_v = 1), and M(I) < ∞
whenever c_I > 0.

## 2. Exact relation: a covariation term between the walks [proved]

For fixed J, the change of walk gives G(J) − S(J) = Σ_{I⊆J} (π_v(J→I) − π_w(J→I)) D(I) = Σ_{I⊆J} π_w(J→I)(u_I/u_J − 1) D(I). This is the
w-covariance of the normalised density with the charge. In step form:

**Lemma 2.** Assume G < ∞ on the subintervals of J. Put κ(I) := ((x_I − y_I)/2)·(G(I_−) − G(I_+)). Write ℓ(I) = log₂(|J|/|I|). Then for every n:

  Σ_{ℓ(I)<n} π_w(J→I) D(I) = G(J) − Σ_{ℓ(I)=n} π_w(J→I) G(I) − Σ_{ℓ(I)<n} π_w(J→I) κ(I).

Here κ(I) = E_w[ρ·(G(child) − E_w G(child)) | I] is the one-step covariation of the w-martingale u with the (T0-2)-potential G.
Moreover |κ(I)| = σ_I τ_I, where τ_I² := Var_w(G(child) | I) = ((1 − y_I²)/4)(G(I_−) − G(I_+))². The two step variables are
two-valued with mean 0, so they are perfectly correlated.

*Proof.* Splitting the sum defining G(I) at the first step gives G(I) = D(I) + ((1+x)/2)G(I_−) + ((1−x)/2)G(I_+). Hence
E_w[G(child) | I] = ((1+y)/2)G(I_−) + ((1−y)/2)G(I_+) = G(I) − D(I) − κ(I). Multiply by π_w(J→I) and sum over ℓ(I) < n; the G-terms
telescope. The covariation formula and |κ| = στ follow by direct computation with the two-point laws. ∎

On a finite tree, G vanishes below the finest level, and so S(J) = G(J) − Σ_{I⊆J} π_w(J→I) κ(I) exactly. I checked this in exact
arithmetic at every node of every test tree (§5).

## 3. The Proposition, with a sharper constant [proved]

**Theorem.** Let G(I) ≤ T' for all I ⊆ J and V(J) < ∞. Then

  S(J) ≤ T'·(1 + V(J) + √(V(J)² + V(J))).

Consequently, if (T0-2) holds with constant T' and V < ∞, then (T0-1) holds with constant T'(1 + V + √(V² + V)) ≤ T'(1 + √(2V) + 4V).
The last inequality holds because √(V² + V) ≤ V + √V.

*Proof.* Let I_0 = J, I_1, … be the w-walk, with E = E_w^J. Write G_k = G(I_k) ∈ [0,T'], and D_k, κ_k, σ_k, τ_k for the values at I_k.
Fix n. For each fixed n, all sums below are finite sums of bounded terms.

(a) By Lemma 2, using G_n ≥ 0 and G_0 ≤ T':
  S_n := E Σ_{k<n} D_k = G_0 − E G_n − E Σ_{k<n} κ_k ≤ T' + R_n, where R_n := E Σ_{k<n} |κ_k|.

(b) By Lemma 2 and Cauchy–Schwarz (for the finite measure π_w on the levels < n):
  R_n = E Σ σ_k τ_k ≤ (E Σ σ_k²)^{1/2} (E Σ τ_k²)^{1/2} ≤ √V(J)·√Q_n, where Q_n := E Σ_{k<n} τ_k².

(c) **Energy bound: Q_n ≤ T'² + 2T' R_n.** We have E[G_{k+1}² | 𝓕_k] = (G_k − D_k − κ_k)² + τ_k² and (G − A)² ≥ G² − 2GA. Therefore
  τ_k² ≤ E[G_{k+1}² | 𝓕_k] − G_k² + 2G_k D_k + 2G_k κ_k.
Sum over k < n and take expectations. Bound Σ E[G_k D_k] by T'·S_n = T'(G_0 − E G_n − Σ E κ_k), which uses D ≥ 0 and G ≤ T'. This gives
  Q_n ≤ E[G_n(G_n − 2T')] + G_0(2T' − G_0) + 2 Σ E[(G_k − T') κ_k] ≤ 0 + T'² + 2T' R_n,
because 0 ≤ G ≤ T'.

(d) Combining (b) and (c): Q_n ≤ T'² + 2T'√V(J)·√Q_n, so √Q_n ≤ T'(√V(J) + √(V(J) + 1)). Then R_n ≤ T'(V(J) + √(V(J)² + V(J))),
and by (a), S_n ≤ T'(1 + V(J) + √(V(J)² + V(J))).

(e) As n → ∞, S_n increases to S(J) (monotone convergence). Take the sup over J. ∎

**Remarks.**
1. The bound is local: only V at the starting interval J and sup_{I⊆J} G(I) are needed.
2. By the symmetry v ↔ w, (T0-1) + V* < ∞ implies (T0-2) with the same constant, where V* := sup_J Σ π_v(J→I)(x−y)²/(1−x²).
3. Only D ≥ 0 and G ≤ T' were used. So the Theorem is really an abstract transfer statement: "a sequence that is v-Carleson with
   constant T' is w-Carleson with constant T'·Φ(V), where Φ(V) = 1 + V + √(V² + V)".

## 4. Under the strict reading I ⊊ J, the Proposition is false [proved; verified exactly]

Take 0 < ε < 1 and J = [0,1), K = [0,1/2). Define the weights by:

| set | v | w |
|---|---|---|
| [0,1/4) | 3ε/2 | 3/2 |
| [1/4,1/2) | ε/2 | 1/2 |
| [1/2,1) | 2 − ε | 1 |
| outside [0,1) | 1 | 1 |

Then x_J = −1 + ε, y_J = 0, x_K = y_K = 1/2, and x = y = 0 at every other dyadic interval. This includes the ancestors [0,2^k),
whose halves have equal averages. Hence α_I ≠ 0 only for I = K (since c_J = 0), with c_K = 1, a_K = ε, b_K = 1.

- Strict (T0-1): at J the sum is c_K b_K χ_K = χ_K, so the quantity is v(K)/w(J) = ε/2. At [0,2^k) it is 2^{−k}ε/2, and 0 elsewhere.
  So C_1^strict = ε/2.
- Strict (T0-2): at J the sum is ε χ_K, so the quantity is ε² w(K)/v(J) = ε²/2. At [0,2^k) it is 2^{−k}ε²/2, and 0 elsewhere.
  So T'_strict = ε²/2.
- The claim's V: the only nonzero term is at I = J, namely (y_J − x_J)²/(1 − y_J²) = (1−ε)². Thus **V = (1−ε)² < 1**. If V is defined
  with ⊊ instead, it is ≤ (1−ε)²/2.

Hence C_1^strict / T'_strict = 1/ε → ∞ with V < 1, and no constant depending only on V can exist. The mechanism is that the strict
conditions drop the diagonal charge D(K) at the interval K itself. That charge is seen from J with weight π_w(J→K) = 1/2 by the
w-walk, but only with weight π_v(J→K) = ε/2 by the v-walk.

In the inclusive reading, the same weights give C_1 = T' = ε (attained at K), with ratio 1, consistent with §3.
The script `strict_example.py` checks this for ε = 1/2, …, 10^{−6}, and `strict_direct.py` evaluates the integrals directly from the definition.

## 5. Exact-arithmetic tests [numerical]

**Model.** v and w are piecewise constant on the 2^N dyadic cells of [0,1) (rational values) and equal to the constants ⟨v⟩_{[0,1)},
⟨w⟩_{[0,1)} outside. Then every interval not contained in [0,1) has x = y = 0. So the sups over 𝒟 of S, G, and V(·) are maxima over
J ⊆ [0,1): ancestors carry π-weight < 1 and other intervals contribute 0. I computed T' = max G, C_1 = max S, and V = max V(·) with
`fractions.Fraction`.

**Checks run exactly at every node of every tree:**
- Lemma 1 against direct evaluation of both testing integrals from the definitions (depth ≤ 5 or ≤ 4, depending on the batch).
- The covariation identity of §2.
- The intermediate inequalities Q ≤ T'² + 2T'R, R² ≤ V(J)·Q, and S ≤ T' + R.
- Both final bounds, compared exactly by squaring.

Zero failures.

**Random trees.** 10,947 trees with depth 1–7, drawn from five families: integer weights, 2^{±8}, 2^{±20}, v = w·(1 ± 10%), and v ≈ 1/w.

| V range | trees | max C_1/(T'(1+√(2V)+4V)) | max C_1/(T'(1+V+√(V²+V))) | max C_1/T' |
|---|---|---|---|---|
| V = 0 | 16 | **1** (exactly) | 1 | 1 |
| (0, 0.01] | 1021 | 0.99931 | 0.99951 | 1.0295 |
| (0.01, 1] | 308 | 0.84868 | 0.90310 | 1.2649 |
| (1, 100] | 1179 | 0.18379 | 0.34882 | 2.0194 |
| > 100 | 2430 | 0.00358 | 0.00737 | 2.1957 |

The bins above come from the binned batch of 4,954 trees. The other 5,993 trees (unbinned) also gave a maximum ratio of exactly 1,
attained only at V = 0; their largest C_1/T' was 2.32 (at V ≈ 509).

**Largest observed ratio of the (T0-1) constant to T'(1+√(2V)+4V): exactly 1.** It is attained only when V = 0, that is x ≡ y, where
the two walks coincide and C_1 = T'. For V > 0 the ratio stays below 1, and it tends to 1 only as V → 0. This matches the theory:
Φ(V)/(1+√(2V)+4V) < 1 for V > 0.

**Adversarial hill-climbing.** I searched in log-weights (depth ≤ 6) and re-verified each best point exactly; all satisfy both bounds.
- max (C_1/T' − 1)/√V ≈ 0.501 (at V = 0.26). This is consistent with the abstract one-step example (charge at J and one child),
  where C_1/T' − 1 = (√V/2)·√(1−y²).
- max C_1/T' = 2.588 (at V = 11.7).
- max (C_1/T' − 1)/V ≈ 0.15 at V ≈ 10.
- Shallow weight trees show growth of about 0.46√V. They cannot decide between √V and linear growth for large V.

**Linear growth in V is necessary for the abstract transfer (Remark 3).** Script: `abstract_chain.py`, exact. The tree is generated by a
Markov chain on lattice states j ∈ {−K_A, …, K_U}, with u = r^j relative to the stage start:
- Interior steps have y = (1−r)/(1+r) = −x and cost σ² = (r−1)²/r.
- The state −K_A carries a unit charge, costs nothing (x = y = 0), and restarts the stage at state 0.
- The state K_U is dead.

By optional stopping, C_1/T' = U := r^{K_U} exactly (confirmed in exact arithmetic), while V grows only linearly in U:

| r | K_U | C_1/T' | V | (C_1/T')/V |
|---|---|---|---|---|
| 2 | 8 | 256 | 753 | 0.340 |
| 5/4 | 20 | 86.74 | 183.9 | 0.472 |
| 17/16 | 60 | 38.00 | 69.02 | 0.551 |

For fixed r, the exact values of V grow linearly in U. For r = 2 and K_U = 2, 4, …, 14 they are V = 6, 39, 180, 753, 3054, 12267,
49128 against U = 4, 16, …, 16384, so (C_1/T')/V = 0.3335 at K_U = 14. A simple count explains the slope (with K_A = 1): there are
about U·r/(r−1) stages, each of expected length (1+r)/(r−1) steps at cost (r−1)²/r per step. That gives V ≈ (1+r)U, so
(C_1/T')/V → 1/(1+r). This matches 1/3 for r = 2; for r = 17/16 the exact values are 0.551, 0.508, 0.493 at K_U = 60, 80, 100,
against the limit 16/33 ≈ 0.485. As r → 1 the slope tends to 1/2. Hence no argument that uses only "D ≥ 0, v-Carleson ≤ T', and V"
can give a bound of order o(V). The linear term in the claimed constant (and in mine) is therefore natural for this method. Whether this example can be
realised by an actual T_0 charge D (§1) is **not decided** here. The charge in this chain is placed freely, while the true D has the rigid
form of §1.

## 6. Notes for the coordinator's comparison

- My route: Lemma 1 (same charge, two walks), then the covariation identity (Lemma 2), then Cauchy–Schwarz against the square function
  V, then the energy bound Q ≤ T'² + 2T'R for the bounded potential G.
- The claimed constant 1 + √(2V) + 4V is exactly what this argument yields with the cruder energy bound Q ≤ 2T'² + 4T'R. That bound
  gives S ≤ T'(1 + 2V + √(4V² + 2V)) ≤ T'(1 + √(2V) + 4V). So a written proof along these lines is plausible. This is a guess; I did not see it.
- Points to check in the written proof:
  1. It must use the inclusive sums (§4).
  2. It must keep the diagonal term c_I² a_I b_I in the charge.
  3. It must not use (1.1) or (1.2) anywhere.
  4. Any passage to the limit must go through finite truncations, as in step (e).

**Summary of claims in this file.** Lemma 1, Lemma 2, and the Theorem with constant T'(1 + V + √(V² + V)) are [proved here].
The failure under the strict reading is [proved here, verified exactly]. The abstract-chain identity C_1/T' = U is [proved by optional
stopping, verified exactly]; the linear growth of V in U along that family, with slope (C_1/T')/V → 1/(1+r), is [numerical, exact values
plus a heuristic count]. The sharp order for the actual T_0 charge is OPEN.
