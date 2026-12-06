# Blind reconstruction B — five-conditions, claim (B1)/(B2)

Role: blind reconstructor, **level 2** (claimed statement + one key hint: the w-weighted walk and the Bellman-type
function Ψ(s, X̄) = s − X̄/2 + X̄²/(4s); no proof supplied).
Material read: `targets/ROLES.md`; `targets/five-conditions/NOTE.md`; NTV source `data/src/P011/main.tex`
(Introduction, §1, start of §3).
Material **not** read: `constructor_A.md`, `constructor_B.md`, `audit_hostile*.md`, `blind_reconstruction.md`,
`AUDIT.md`, `code_A/`, `code_B/`.

**Disclosure.** I read `NOTE.md` in one call, so I also saw §§4–6 (case split, false routes, claims ledger), which I was
not supposed to read. What I saw there that is relevant: the ledger still lists (N2) as OPEN; §5 says that for separated
oscillation (Δ_Iv·Δ_Iw ≡ 0) one has (1.1)_Q ⇒ (1.2) with 4Q, via the Bellman function 4b(Q−ab); C4 states an
identity "(1.2)-sum = 2Σ(−Δ_IvΔ_Iw)⟨w⟩_I|I| + O(Q w(J))"; C8 says (1.1) + K_{v|w} < ∞ ⇒ (1.2) with 4Q(1+√K)²; §5 says
(1.2) ≤ 8Q + 12·(T0-1) for degenerate spines; C12 reports numerics "best (1.2)/others ≈ 5.56 (flat)". None of
this contains the argument below, which follows only the level-2 hint. Phase 1 was written before any computation.

---

## Phase 1 — my own proof attempt (written first; kept unchanged)

### 1.0 Standing assumptions and the conditions as NTV state them

𝒟 = dyadic intervals of ℝ, I_± = left/right halves, ⟨f⟩_I = |I|^{-1}∫_I f, Δ_I f = ⟨f⟩_{I_-} − ⟨f⟩_{I_+}.
v, w ≥ 0 locally integrable with 0 < ⟨v⟩_I, ⟨w⟩_I < ∞ for every I ∈ 𝒟 (NOTE §2). Directly from the TeX:

- (1.1) (l. 434): ⟨v⟩_J⟨w⟩_J ≤ Q for all J.
- (1.2) (l. 480; Thm 0.2 item 3, l. 344): |J|^{-1} Σ_{I⊆J} |Δ_I w|² ⟨v⟩_I |I| ≤ C ⟨w⟩_J for all J.
- (T0-1) (Thm 0.3 item 1, l. 362): |J|^{-1} ∫_J ( Σ_{I⊆J} |I|^{-1} χ_I ⟨w⟩_I α_I )² v ≤ T ⟨w⟩_J for all J, where
  α_I = |Δ_I v/⟨v⟩_I| · |Δ_I w/⟨w⟩_I| · |I| (l. 312).

Inclusion: Thm 0.2 writes ⊆; l. 480 and Thm 0.3 write ⊂. I use ⊆ throughout (NOTE §2). Remark 1.6 below shows that
the strict reading changes only the constants, as long as (1.1) holds.

### 1.1 Notation

For I ∈ 𝒟 put a = a_I = ⟨v⟩_I, b = b_I = ⟨w⟩_I, s = s_I = ab, and define x = x_I, y = y_I by

  ⟨v⟩_{I_-} = a(1+x), ⟨v⟩_{I_+} = a(1−x), ⟨w⟩_{I_-} = b(1+y), ⟨w⟩_{I_+} = b(1−y).

This is consistent because a = (⟨v⟩_{I_-}+⟨v⟩_{I_+})/2. Then Δ_I v = 2ax and Δ_I w = 2by, and |x|, |y| < 1 because
the children's averages are positive. Put

- L_I := |Δ_I v||Δ_I w| = 4 s_I |x_I y_I| (local term);
- φ_I := |I|^{-1}⟨w⟩_I α_I = |Δ_I v||Δ_I w| / ⟨v⟩_I = 4 b_I |x_I y_I|, so that φ_I a_I = L_I;
- X̄(I) := |I|^{-1} Σ_{I'⊆I} L_{I'} |I'| ∈ [0, ∞];
- F_J := Σ_{I⊆J} φ_I χ_I (the function in (T0-1)).

**w-walk.** Fix J. Let I_0 = J and, given I_k = I, let I_{k+1} = I_- or I_+ with probabilities w(I_±)/w(I) = (1 ± y_I)/2
(w(I_-) = b(1+y)|I|/2). By induction P(I_k = I) = w(I)/w(J) for every I ⊆ J with |I| = 2^{-k}|J|. Hence, for g ≥ 0,

  E_J Σ_{k≥0} g(I_k) = Σ_{I⊆J} g(I) w(I)/w(J).                                                    (W)

### 1.2 Exact normalised forms (no constants lost)

**(1.2).** |Δ_I w|²⟨v⟩_I|I| = 4b²y²a|I| = 4 s_I y_I² w(I). Dividing the (1.2) inequality by ⟨w⟩_J, i.e. multiplying by
|J|/w(J), and using (W) gives

  (1.2) with constant C ⟺ R_{12}(J) := E_J Σ_k 4 s_{I_k} y_{I_k}² ≤ C for all J.

So the best constant is C_{12} = sup_J R_{12}(J), exactly.

**(T0-1).** (T0-1) with constant T is equivalent to ∫_J F_J² v ≤ T w(J). Pointwise, the intervals I ⊆ J containing t
form a chain J = K_0 ⊋ K_1 ⊋ …, and (Σ_k φ_{K_k})² = Σ_k φ_{K_k}(2Σ_{j≥k} φ_{K_j} − φ_{K_k}). All terms are ≥ 0, so
this holds in [0,∞]. Hence F_J² = Σ_{I⊆J} φ_I χ_I (2F_I − φ_I). Integrating against v (Tonelli):

  ∫_J F_J² v = Σ_{I⊆J} φ_I ( 2∫_I F_I v − φ_I v(I) ),  with ∫_I F_I v = Σ_{I'⊆I} φ_{I'} a_{I'} |I'| = |I| X̄(I)
  and φ_I v(I) = L_I |I|.

Since φ_I|I| = 4|x_Iy_I| w(I), this gives ∫_J F_J² v = Σ_{I⊆J} w(I)·τ_I with

  τ_I := 4|x_I y_I| (2X̄(I) − L_I) ≥ 0,

and by (W)

  (T0-1) with constant T ⟺ R_T(J) := E_J Σ_k τ_{I_k} ≤ T for all J (best T = sup_J R_T(J), exactly).

**(1.1)** is s_I ≤ Q for all I, verbatim.

**Recursion.** Splitting the sum defining X̄(I) into the term I' = I and the two subtrees gives (|I_±| = |I|/2)

  X̄(I) = L_I + m_I,  m_I := (X̄(I_-) + X̄(I_+))/2;  put d_I := (X̄(I_-) − X̄(I_+))/2,

so X̄(I_∓) = m ± d, 2X̄ − L = L + 2m, and τ_I = 16 s x²y² + 8 m |xy|.

### 1.3 Lemma A (a priori bound for X̄)

If (T0-1) holds at I with constant T, then X̄(I)² ≤ T s_I. In particular X̄ < ∞ everywhere.

*Proof.* |I| X̄(I) = ∫_I F_I v ≤ (∫_I F_I² v)^{1/2} v(I)^{1/2} ≤ (T w(I) v(I))^{1/2} = |I| (T s_I)^{1/2}. ∎

### 1.4 Lemma B (exact one-step identity)

Let Ψ(s, X) = s − X/2 + X²/(4s) for s > 0, X ≥ 0. For a fixed I with X̄(I) < ∞, let E_I denote the expectation over
the first step of the walk from I (child I_∓ with probability (1 ± y)/2). Then

  E_I[Ψ(s_{child}, X̄(child))] − Ψ(s, X̄(I))
   = (3/4) s y² + 2s(xy + |xy|) − (15/4) s x²y² − m(xy/2 + 2|xy|) + (d − xm − s y(1−x²))² / (4s(1−x²)).      (B)

*Proof.* The children have s_∓ = s(1±x)(1±y) and X̄_∓ = m ± d. Then:

- E_I[s_child] = (s/2)[(1+x)(1+y)² + (1−x)(1−y)²] = s(1 + y² + 2xy);
- E_I[X̄_child] = ((1+y)/2)(m+d) + ((1−y)/2)(m−d) = m + yd;
- E_I[X̄_child²/(4 s_child)] = (m+d)²/(8s(1+x)) + (m−d)²/(8s(1−x)), because the factor (1±y) cancels;
  = (m² + d² − 2xmd)/(4s(1−x²)) = m²/(4s) + (d − xm)²/(4s(1−x²)).

The last step uses m² + d² − 2xmd = m²(1−x²) + (d−xm)². With X̄ = L + m and Ψ(I) = s − (L+m)/2 + (L+m)²/(4s):

  difference = s y² + 2sxy + L/2 − yd/2 + (d−xm)²/(4s(1−x²)) − (2mL + L²)/(4s).

Insert L = 4s|xy| (so L/2 = 2s|xy|, L²/(4s) = 4s x²y², 2mL/(4s) = 2m|xy|), write d = e + xm with e := d − xm
(so −yd/2 = −ye/2 − xym/2), and complete the square,

  e²/(4s(1−x²)) − ye/2 = (e − sy(1−x²))²/(4s(1−x²)) − s y²(1−x²)/4.

Collect terms: s y² − s y²(1−x²)/4 = (3/4)s y² + (1/4)s x²y², and (1/4 − 4) s x²y² = −(15/4) s x²y². This is (B). ∎

**Corollary B′.** The difference in (B) is ≥ (3/4) s y² − (5/16) τ_I.

*Proof.* We have 2s(xy+|xy|) ≥ 0 and the square term is ≥ 0. Since m ≥ 0, m(xy/2 + 2|xy|) ≤ (5/2) m|xy| = (5/16)·8m|xy|.
Also (15/4) s x²y² = (15/64)·16 s x²y² ≤ (5/16)·16 s x²y². Sum: the subtracted terms are ≤ (5/16)(16 s x²y² + 8m|xy|)
= (5/16) τ_I. ∎

### 1.5 Lemma C (range of Ψ)

If 0 < s ≤ Q and 0 ≤ X ≤ (Ts)^{1/2}, then (3/4)s ≤ Ψ(s, X) ≤ s + T/4 ≤ Q + T/4.

*Proof.* With u = X/s, Ψ = s(1 − u/2 + u²/4) ≥ s·min_u(1 − u/2 + u²/4) = (3/4)s (minimum at u = 1). For the upper bound,
drop −X/2 ≤ 0 and use X²/(4s) ≤ T/4. ∎

### 1.6 Theorem (B1)

If (1.1) holds with Q and (T0-1) holds with T, then for every J

  R_{12}(J) = E_J Σ_k 4 s_{I_k} y_{I_k}² ≤ (16/3) Q + 3T − 4 s_J,

so (1.2) holds with constant (16/3)Q + 3T.

*Proof.* By Lemma A, every X̄(I) is finite, so the recursion and (B) hold at every I ⊆ J. Fix n ≥ 1. Level k of J
contains finitely many intervals, so E_J Ψ(I_{k+1}) − E_J Ψ(I_k) = Σ_{|I|=2^{-k}|J|} (w(I)/w(J)) [E_I Ψ(child) − Ψ(I)].
By Corollary B′,

  (3/4) E_J Σ_{k<n} s_{I_k} y_{I_k}² ≤ E_J Ψ(I_n) − Ψ(J) + (5/16) E_J Σ_{k<n} τ_{I_k}.

Lemma C (with Lemma A for the hypothesis X̄ ≤ (Ts)^{1/2}) gives E_J Ψ(I_n) ≤ Q + T/4 and Ψ(J) ≥ (3/4)s_J. The normalised
(T0-1) gives E_J Σ_{k<n} τ_{I_k} ≤ R_T(J) ≤ T. Hence

  E_J Σ_{k<n} 4 s y² ≤ (16/3)[Q + T/4 + 5T/16] − 4 s_J = (16/3)Q + (4/3)T + (5/3)T − 4s_J = (16/3)Q + 3T − 4 s_J.

Let n → ∞ (monotone convergence). Since R_{12}(J) is exactly the normalised (1.2) quantity (§1.2), the claim
follows. ∎

**Only local hypotheses are used.** The bound at J uses (1.1) and (T0-1) only on intervals I ⊆ J: Lemma A at every
I ⊆ J, and R_T at J itself. Put Q_J = max_{I⊆J} s_I and T_J := max_{I⊆J} R_T(I). Then
R_{12}(J) ≤ (16/3)Q_J + 3T_J − 4s_J. This is the form tested numerically below.

**Symmetric statement.** The swap v ↔ w fixes α_I and (1.1). It turns |I|^{-1}⟨w⟩_Iα_I into |I|^{-1}⟨v⟩_Iα_I, so it
maps (T0-1) to (T0-2) and (1.2) to (1.3). Hence (1.1)_Q + (T0-2)_{T′} ⇒ (1.3) with (16/3)Q + 3T′. The proof uses the
v-walk and x, y swapped.

**Remark 1.6 (strict inclusion I ⊊ J).** Let T_s and C_s be the best constants of (T0-1) and (1.2) with I ⊊ J.

- (1.2): the extra term at I = J is 4 s_J y_J² ≤ 4Q in normalised form, so C_s ≤ C_{12} ≤ C_s + 4Q.
- (T0-1): F_J = φ_J χ_J + F̃_J with F̃_J the strict sum. By Cauchy–Schwarz, ∫_J F̃_J v ≤ |J| (T_s s_J)^{1/2}, and
  φ_J² v(J) = 16 s_J x²y² w(J) ≤ 16Q w(J). Therefore

  ∫_J F_J² v ≤ w(J)[16Q + 8(T_s Q)^{1/2} + T_s] ≤ (T_s^{1/2} + 4Q^{1/2})² w(J),

  so T ≤ (T_s^{1/2} + 4Q^{1/2})². Conversely, T_s ≤ T: the strict sum at J splits into the two children with disjoint
  supports, and w(J_-) + w(J_+) = w(J).

Under the strict reading, (B1) therefore holds with C_s ≤ (16/3)Q + 3(T_s^{1/2} + 4Q^{1/2})². The qualitative
statement is the same.

### 1.7 (B2)

Theorem (B1) and its mirror image give (1.1) ∧ (T0-1) ∧ (T0-2) ⇒ (1.2) ∧ (1.3). So the five conditions together are
equivalent to (1.1) ∧ (T0-1) ∧ (T0-2).

In particular no pair (v,w) satisfies (1.1), (1.3), (T0-1), (T0-2) and violates (1.2). Thus (N2) of NOTE §2 is false,
and by symmetry so is its mirror for (1.3). The five conditions are therefore **not** independent in the sense fixed in
NOTE §2: for each condition, a pair satisfying the other four and violating it.

The proof uses only (1.1) and (T0-1), so (1.2) is already implied by those two conditions. The same conclusion holds
if "the five conditions" are read with the full boundedness of T_0 instead of the two testing conditions: T_0
bounded L²(w^{-1}) → L²(v) implies (T0-1) and (T0-2), by testing on χ_J w and χ_J v, restricting to J and dropping
the terms with I ⊋ J (all terms are ≥ 0). Combined with NTV Thms 0.2 + 0.3 (taken from the paper, not re-verified
here), the uniform boundedness of all T_σ is equivalent to (1.1) plus boundedness of T_0.

Whether (1.1), (T0-1), (T0-2) are themselves mutually independent is not part of the claim. It is not decided here.

*(End of Phase 1.)*
