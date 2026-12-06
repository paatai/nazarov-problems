# constructor_B — five-conditions (P011-Q2), round 2

Mechanism (different from constructor A's spine weights): a potential-theoretic / Bellman-function reformulation in which
only the product s = ⟨v⟩⟨w⟩, the relative jumps (x, y) and the Lebesgue potential X̄ of the T_0-charge enter; three exact
one-step identities along the w-random walk; one explicit Bellman function Ψ(s, X̄) = s − X̄/2 + X̄²/(4s).

**Headline.** (N2) is FALSE: the implication holds. In fact (1.1) and (T0-1) alone imply (1.2):

> **Theorem 1 [proved].** If (1.1) holds with constant Q and (T0-1) holds with constant T, then (1.2) holds with constant
> (16/3)Q + 3T. Symmetrically (v ↔ w), (1.1) with Q and (T0-2) with T' give (1.3) with constant (16/3)Q + 3T'.

Consequently the five conditions of NTV are **not independent**; the list reduces to (1.1), (T0-1), (T0-2), and these three
are mutually independent (by constructor A's examples). (N3) remains open; Section 3 reduces it.

Status of this file: v1 (Theorem 1 written and exactly checked); Sections 3–5 in progress.

---------------------------------------------------------------------------------------------------------------------------

## 0. Notation and normalized forms

Notation of NOTE.md §2. For I ∈ 𝒟 with left/right halves I_-, I_+ put a = ⟨v⟩_I, b = ⟨w⟩_I, s = s_I = ab, and define
x = x_I, y = y_I by

  ⟨v⟩_{I_-} = a(1+x), ⟨v⟩_{I_+} = a(1−x), ⟨w⟩_{I_-} = b(1+y), ⟨w⟩_{I_+} = b(1−y).

So Δ_I v = 2ax, Δ_I w = 2by, and |x|, |y| < 1 because all averages are positive. The children's products are
s_{I_-} = s(1+x)(1+y), s_{I_+} = s(1−x)(1−y). Further:

- X(I) := Σ_{I'⊆I} |Δ_{I'}v||Δ_{I'}w||I'| = Σ_{I'⊆I} 4|x_{I'}y_{I'}| s_{I'}|I'| ∈ [0,∞],  X̄(I) := X(I)/|I|;
  recursion X̄(I) = 4|xy|s + (X̄(I_-) + X̄(I_+))/2.
- m = m_I := (X̄(I_-) + X̄(I_+))/2; if m > 0 define d = d_I ∈ [−1,1] by X̄(I_-) = m(1+d), X̄(I_+) = m(1−d); if m = 0 put d = 0.
- ℓ = ℓ_I := 4|xy|(4|xy|s + X̄(I_-) + X̄(I_+)) = 16x²y²s + 8|xy|m  (the "T0-charge").
- G = G(I) := X̄(I)²/s_I;  D = D_I := (m²/s)(d−x)²/(1−x²) ≥ 0;  D' = D'_I := (m²/s)(d−y)²/(1−y²) ≥ 0.
- w-walk: from I go to I_± with probability w(I_±)/w(I) = (1±y)/2. For I ⊆ J, π_w(J→I) := w(I)/w(J) (the probability
  that the w-walk started at J visits I). For a function Φ on 𝒟: E_w[Φ(child) | I] := Σ_± (w(I_±)/w(I)) Φ(I_±).
  The v-walk, π_v, E_v are defined the same way with v.

### Lemma 0 (normalized forms) [proved]
For every J ∈ 𝒟 (sums of nonnegative terms, values in [0,∞]):
(a) LHS(1.2)(J)/⟨w⟩_J = Σ_{I⊆J} π_w(J→I)·4y_I²s_I;   LHS(1.3)(J)/⟨v⟩_J = Σ_{I⊆J} π_v(J→I)·4x_I²s_I.
(b) LHS(T0-1)(J)/⟨w⟩_J = Σ_{I⊆J} π_w(J→I) ℓ_I;   LHS(T0-2)(J)/⟨v⟩_J = Σ_{I⊆J} π_v(J→I) ℓ_I.
(c) G(J) = X̄(J)²/s_J ≤ LHS(T0-1)(J)/⟨w⟩_J and G(J) ≤ LHS(T0-2)(J)/⟨v⟩_J.

Proof. (a) (Δ_I w)²⟨v⟩_I|I| = 4y²b²a|I| = 4y²s_I·w(I), and w(I)/(|J|⟨w⟩_J) = π_w(J→I). Same for (1.3).
(b) f_I := |I|^{-1}⟨w⟩_Iα_I = |Δ_Iv||Δ_Iw|/⟨v⟩_I = 4|x_Iy_I|b_I and F_J := Σ_{I⊆J} f_Iχ_I. Two dyadic intervals are nested or
disjoint, so ∫_J F_J² v = Σ_I f_I² v(I) + 2Σ_I f_I Σ_{I'⊊I} f_{I'} v(I'). Since f_{I'}v(I') = 4|x'y'|s'|I'|, the inner sum is
X(I) − 4|x_Iy_I|s_I|I|. Hence ∫_J F_J²v = Σ_{I⊆J} f_I(2X(I) − 4|x_Iy_I|s_I|I|) = Σ_{I⊆J} 4|x_Iy_I| b_I|I|(2X̄(I) − 4|x_Iy_I|s_I)
= Σ_{I⊆J} w(I) ℓ_I, because 2X̄(I) − 4|xy|s = 4|xy|s + X̄(I_-) + X̄(I_+). Divide by w(J) = |J|⟨w⟩_J. (This is constructor A's
Lemma 1.1 rewritten.) (T0-2): g_I = 4|x_Iy_I|a_I, and the same computation gives Σ v(I)ℓ_I.
(c) ∫_J F_J v = Σ_{I⊆J} f_I v(I) = X(J). By Cauchy–Schwarz X(J)² ≤ (∫_J F_J² v)·v(J) = [LHS(T0-1)(J)/⟨w⟩_J]·w(J)v(J)
= [LHS(T0-1)(J)/⟨w⟩_J]·s_J|J|². Divide by |J|²s_J. Same with G_J = Σ g_Iχ_I and ∫_J G_J w = X(J). ∎

Remark (readings ⊆ / ⊊). The paper writes I ⊂ J in (T0-1),(T0-2). Under (1.1) the two readings are equivalent: the
term I = J contributes f_J²v(J) = 16x²y²s_J w(J) ≤ 16Q w(J), so (T0-1) with ⊊ and constant T' implies (T0-1) with ⊆ and
constant 2T' + 32Q (by (A+B)² ≤ 2A² + 2B²); similarly for (1.2) the term I = J is 4y²s_J ≤ 4Q. All conclusions below are
stated for the ⊆ reading and hence also hold for ⊊ (LHS only decreases).

## 1. Theorem 1: (1.1) + (T0-1) ⇒ (1.2)

### Lemma 1 (three exact one-step identities) [proved]
For every I with X̄(I_±) < ∞:
 (i)   E_w[s(child) | I] − s = s(y² + 2xy);
 (ii)  E_w[X̄(child) | I] − X̄(I) = y m d − 4|xy| s;
 (iii) E_w[G(child) | I] − G(I) = D − ℓ;   and (mirror) E_v[G(child) | I] − G(I) = D' − ℓ.

Proof. (i) Σ_±((1±y)/2)s(1±x)(1±y) = (s/2)[(1+y)²(1+x) + (1−y)²(1−x)] = (s/2)(2 + 2y² + 4xy).
(ii) ((1+y)/2)m(1+d) + ((1−y)/2)m(1−d) = m(1 + yd), and X̄(I) = m + 4|xy|s.
(iii) ((1+y)/2)·m²(1+d)²/(s(1+x)(1+y)) + ((1−y)/2)·m²(1−d)²/(s(1−x)(1−y)) = (m²/(2s))[(1+d)²/(1+x) + (1−d)²/(1−x)]
= (m²/(2s))(2 + 2d² − 4dx)/(1−x²) = (m²/s)[1 + (d−x)²/(1−x²)]  (note 1 + d² − 2dx − (1−x²) = (d−x)²).
On the other hand G(I) = (m + 4|xy|s)²/s = m²/s + 8|xy|m + 16x²y²s = m²/s + ℓ. Subtract. If m = 0 both children have X̄ = 0,
E_w[G(child)] = 0, G(I) = 16x²y²s = ℓ and D = 0, so (iii) holds. The mirror identity is the same computation with
(1±x)/2 in place of (1±y)/2 (the y-dependence cancels the other way). ∎

### Theorem 1 [proved]
Let sup_{I∈𝒟} s_I ≤ Q and Σ_{I⊆J} π_w(J→I)ℓ_I ≤ T for all J ∈ 𝒟 (i.e. (1.1) with constant Q, (T0-1) with constant T).
Then for all J ∈ 𝒟:  |J|^{-1} Σ_{I⊆J} |Δ_I w|²⟨v⟩_I|I| ≤ ((16/3)Q + 3T)⟨w⟩_J.

Proof. By Lemma 0(c), G(I) ≤ T for every I; in particular X̄(I) ≤ √(TQ) < ∞, so Lemma 1 applies everywhere. Put

  Ψ := s − X̄/2 + G/4 = (3/4)s + (X̄ − s)²/(4s).

Then 0 ≤ Ψ ≤ s + G/4 ≤ Q + T/4.

Step inequality: E_w[Ψ(child) | I] − Ψ(I) ≥ (3/4)y²s − (5/16)ℓ.  Indeed by Lemma 1,
 E_w[Ψ(child)] − Ψ = s(y² + 2xy) − ½(ymd − 4|xy|s) + ¼(D − ℓ) = y²s + 2s(xy + |xy|) − ½ymd + D/4 − ℓ/4.
Here xy + |xy| ≥ 0, and −½ymd = −½ym(d−x) − ½xym ≥ −½|y|m|d−x| − ½|xy|m. By the AM–GM inequality
 ½|y|m|d−x| = ½·[|y|(s(1−x²))^{1/2}]·[m|d−x|(s(1−x²))^{−1/2}] ≤ ¼y²s(1−x²) + ¼D,
and ½|xy|m ≤ ℓ/16 since ℓ ≥ 8|xy|m. Hence E_w[Ψ(child)] − Ψ ≥ y²s − ¼y²s(1−x²) − ℓ/16 − ℓ/4 ≥ ¾y²s − (5/16)ℓ.

Summation: fix J and N ≥ 1; let 𝒟_k(J) be the dyadic subintervals of J of length 2^{−k}|J|. Since π_w(J→I_±) =
π_w(J→I)·w(I_±)/w(I), multiplying the step inequality by π_w(J→I) and summing over I ∈ 𝒟_k(J), k < N, telescopes
(all quantities finite, 0 ≤ Ψ ≤ Q + T/4):
 ¾ Σ_{k<N} Σ_{I∈𝒟_k(J)} π_w(J→I) y_I²s_I ≤ Σ_{I∈𝒟_N(J)} π_w(J→I)Ψ(I) − Ψ(J) + (5/16) Σ_{k<N}Σ_{I∈𝒟_k(J)} π_w(J→I)ℓ_I
  ≤ (Q + T/4) − 0 + (5/16)T = Q + (9/16)T.
Multiply by 16/3: Σ_{k<N}Σ π_w(J→I)·4y_I²s_I ≤ (16/3)Q + 3T. Let N → ∞ and use Lemma 0(a). ∎

### Corollary 2 [proved]
(a) (1.1) + (T0-2) ⇒ (1.3) with constant (16/3)Q + 3T' (apply Theorem 1 to (w, v); the five conditions are permuted by
v ↔ w as in NOTE §2).
(b) (N2) fails in both orientations: {(1.1),(1.3),(T0-1),(T0-2)} ⇒ (1.2) and {(1.1),(1.2),(T0-1),(T0-2)} ⇒ (1.3).
**The five conditions are not independent.**
(c) In Theorems 0.2/0.3 of NTV the list can be shortened: sup_σ‖T_σ‖_{L²(w^{-1})→L²(v)} < ∞ ⟺ (1.1) + (T0-1) + (T0-2)
⟺ (1.1) + [T_0 bounded L²(w^{-1})→L²(v)] (the last by Thm 0.3). [proved, given NTV Thms 0.2, 0.3]
(d) The three remaining conditions (1.1), (T0-1), (T0-2) are mutually independent: (T0-1)+(T0-2) ⇏ (1.1) (constructor A,
Thm 2.1: there (1.2),(1.3),(T0-1),(T0-2) hold and (1.1) fails); (1.1)+(T0-2) ⇏ (T0-1) (constructor A, Prop. 4.1 + gluing
Lemma 3.1: (1.1),(1.3),(T0-2) hold, (1.2),(T0-1) fail) and the mirror (1.1)+(T0-1) ⇏ (T0-2). [proved, relying on
constructor A's C1, C2, C5, which are tagged proved in NOTE.md]

Sanity checks. [numerical, exact rational arithmetic] code_B/verify_identities.py checks Lemma 1 (i)–(iii), the step
inequality, Lemma 0(c) and Theorem 1 at every node of 630 random trees (depth ≤ 6, three random families including
heavy-tailed anticorrelated and sparse-spike weights), with all potentials also cross-checked against code_A/dyadic.py;
code_B/brute.py checks that the potentials of code_B/tree.py equal the five left-hand sides computed directly from the
definitions (75 random trees). All checks pass with exact equality / inequality. Largest observed ratio
sup(1.2) / ((16/3)Q + 3T): 0.565.
Consistency with known data: constructor A's spine blocks (Prop. 4.1) have (1.2) ≈ 8/η and (T0-1) ≳ 0.3/η — both fail
together, as Theorem 1 requires; the exact-spine bound (1.2) ≤ 8Q + 12(T0-1) of constructor A §5.5(a) is a special case
(with other constants); A's numerical plateau (1.2)/max(others) ≈ 5.56 is consistent with a bounded ratio.

Where the earlier heuristics went wrong: constructor A §5.4 expected that the (1.2)-mass could hide from (T0-1) at
intervals with small Lebesgue-future activity X̄ ≪ s. Lemma 1(ii) shows that the only way the w-walk can see more activity
than the Lebesgue potential X̄ predicts is through the covariation term ymd, and Lemma 1(iii) shows that (T0-1) pays for
(d − x)², which by AM–GM pays for ym(d − x) against y²s; the remaining part xym is directly a part of ℓ.
