# five-conditions — hostile audit B with literature duty (P011-Q2, round 2)

Role: hostile auditor (with literature check), round 2. Date 2026-12-06.
Version audited: `constructor_B.md` at commit 97fd27e (md5 5e48d4ce…, 322 lines, §0–§6), read in full. Consulted for definitions
and cited results: `NOTE.md`, `constructor_A.md`, `audit_hostile.md` (round 1), `AUDIT.md`, `data/src/P011/main.tex`.
`code_B/` was not used; every number below comes from my own code.
Scratch code (outside the repository, evidence only): `/tmp/hb/` — `sym_check.py` (sympy identities), `tree_exact.py` (exact
rational dyadic trees; the four sums computed from NTV's definitions, T_0 integrals cell by cell), `run_checks.py` (all exact
assertions of §7), `adv_opt.py` (adversarial search for Theorem 1), `extra_checks.py` (block E1, constructor A's blocks, exact
re-check of the maximisers), `lit/` (downloaded sources).
Notation as in constructor_B §0 (a, b, s, x, y, X̄, m, d, ℓ, G, D, D', π_w, E_w, τ₁, τ₂, P2); "T1", "T2" abbreviate (T0-1), (T0-2).

## 0. Verdicts

| claim (constructor's tag) | verdict | novelty |
|---|---|---|
| Lemma 0 (a)–(c) [proved] | **VALID** | routine |
| Remark "readings ⊆ / ⊊" | **VALID WITH FIXES** (F1: state the ⊊ constant of Theorem 1) | — |
| Lemma 1 (i)–(iii) and mirror [proved] | **VALID** | elementary |
| **Theorem 1**: (1.1)+(T0-1) ⇒ (1.2) with constant (16/3)Q + 3T; mirror [proved] | **VALID** | **NEW AS FAR AS WE CAN TELL** |
| Cor 2 (a)–(c) [proved] | **VALID** ((c) given NTV Thms 0.2, 0.3) | **NEW AS FAR AS WE CAN TELL** |
| Cor 2 (d) [proved, via constructor A] | **VALID** (can be strengthened, F4) | new (round 1) |
| §2: the 7 excluded fail-sets [proved] | **VALID** | new (consequence of Thm 1) |
| §2: "8 of 32 realised, 7 impossible, 17 open" | **VALID WITH FIXES** (F2): five cells marked open are realised by an elementary block; correct tally 13 / 7 / 12 | — |
| §2: answer "no" to P011 §10 item 2 | **VALID** | **NEW AS FAR AS WE CAN TELL** |
| (3.0), truncation, Lemma 3.1 (a), (b) [proved] | **VALID** | routine |
| Prop 3.2 [proved] | **VALID** (also in local form) | not found in the sources searched |
| Prop 3.3 (i)–(iii), M ≤ min(Γ, T'K/4) [proved] | **VALID** (F5: wording of the comparison with A's Lemma 5.2) | routine |
| Cor 3.4 [proved] | **VALID** ((1.1) is not used) | — |
| Remark 3.5 [identity proved; conclusion heuristic], §4 [heuristic] | identities **VALID**; heuristics correctly tagged | — |
| §1 "Sanity checks / Consistency" paragraph, §5 [numerical] | **VALID WITH FIXES** (F3, cosmetic: constructor A's block constants) | — |
| (N3) [OPEN] | agree: **OPEN** | — |

Additional findings:
- **(A)** Corrected fail-set table (§5): five more cells realised; the 12 open cells reduce to (N3) and to a weaker statement (N3').
- **(B)** Literature side finding: P011 Lemma 3.3 for α = 1 (whose published proof round 1 found gapped) has a correct published
  proof with C(1) ≤ 16 (Vasyunin–Volberg 2007, §8).

## 1. Lemma 0, the readings, the setting

Checked against P011: (1.1) l. 434–436; (1.2), (1.3) l. 479–489 (sums over I ⊂ J, v_I = ⟨v⟩_I); Thm 0.2 l. 332–352 (sums over
I ⊆ J); Thm 0.3 l. 358–372 ((T0-1), (T0-2): sums over I ⊂ J, integral over J). Only averages occur, so no Haar normalisation enters.
All averages are positive in NTV's setting (α_I has ⟨v⟩_I⟨w⟩_I in its denominator), so s > 0 and |x|, |y| < 1 everywhere.

(a) (Δ_Iw)²⟨v⟩_I|I| = 4y²s_I·w(I) and w(I)/w(J) = π_w(J→I). (b) Nested-or-disjoint expansion of ∫_J F_J²v, f_{I'}v(I') =
4|x'y'|s'|I'|, and 2X̄(I) − 4|xy|s = 4|xy|s + X̄(I_-) + X̄(I_+): every step re-derived. (c) Cauchy–Schwarz with weight v on J; also
correct when X(J) = ∞ (then LHS(T0-1)(J) = ∞). Exact check: at every node of 800 random exact-rational trees, the four left-hand
sides computed from NTV's definitions coincide with (a), (b), and (c) holds.

Readings. (i) ⊆ versus ⊊. Exactly, τ₁^⊆(J) = ℓ_J + τ₁^⊊(J) and τ₁^⊊(J) = E_w[τ₁^⊆(child) | J] (intervals strictly inside J lie in
J_- or J_+). The Remark's bound τ₁^⊆ ≤ 2τ₁^⊊ + 32Q is correct, but its last sentence ("hence also hold for ⊊ (LHS only
decreases)") covers only the conclusion side. In Theorem 1 the hypothesis changes too, and with it the constant (F1).
(ii) Which T_0 test. Thm 0.3 states the relaxed local test (only I ⊂ J). The journal's local full-operator test
∫_J |T_0(wχ_J)|²v ≤ C w(J) and Sawyer's global test ∫_ℝ |T_0(wχ_J)|²v ≤ C w(J) have pointwise larger integrands (all terms are
nonnegative). The relaxed test is therefore the weakest hypothesis, and Theorem 1 holds verbatim with any of the three. The answer
to P011's question does not depend on the reading.

## 2. Lemma 1

(i)–(iii) re-derived by hand and checked with sympy (residuals 0), including the mirror E_v[G(child)] − G = D' − ℓ (probabilities
(1±x)/2 give (m²/s)[1 + (d−y)²/(1−y²)]) and the case m = 0. The pairing convention (sign + ↔ I_-) is used consistently. VALID.

## 3. Theorem 1, line by line

1. Lemma 0(c) gives G(I) ≤ τ₁(I) ≤ T at every I, so X̄(I) ≤ √(T s_I) ≤ √(TQ) < ∞ and Lemma 1 applies at every node. ✓
2. Ψ = s − X̄/2 + X̄²/(4s) = (3/4)s + (X̄ − s)²/(4s); 0 ≤ Ψ ≤ s + G/4 ≤ Q + T/4. ✓
3. Step inequality. E_wΨ(child) − Ψ = y²s + 2s(xy + |xy|) − ½ymd + D/4 − ℓ/4 ✓; −½ymd = −½ym(d−x) − ½xym ✓; AM–GM with the
   factors |y|√(s(1−x²)) and m|d−x|/√(s(1−x²)) (finite since s > 0, |x| < 1) ✓; ½|xy|m ≤ ℓ/16 ✓. In fact the slack is an exact
   sum of nonnegative terms (sympy, both signs of xy; for m = 0 take d = 0):

   E_wΨ(child) − Ψ − (¾y²s − (5/16)ℓ) = ¼(y√(s(1−x²)) − m(d−x)/√(s(1−x²)))² + (5/4)x²y²s + 2s(xy + |xy|) + ½m(|xy| − xy).

4. Summation. π_w(J→I_±) = π_w(J→I)·w(I_±)/w(I); the sums are finite and the telescoping is exact. Σ_{I∈𝒟_N(J)} π_w(J→I) = 1, so
   the boundary term is ≤ Q + T/4; −Ψ(J) ≤ 0; the ℓ-sum is a truncation of τ₁(J) ≤ T. Arithmetic: Q + T/4 + 5T/16 = Q + 9T/16, and
   ×16/3 gives (16/3)Q + 3T. N → ∞ by monotone convergence and Lemma 0(a). ✓ Exact finite-depth identity (checked on all trees):
   (3/16)·P2^N(J) − (5/16)·τ₁^N(J) + E_N[slack] = Σ_{I∈𝒟_N(J)} π_w(J→I)Ψ(I) − Ψ(J).
5. Boundary cases. X̄ = ∞ cannot occur under the hypotheses (step 1). Small s along a path is harmless: only Ψ ≥ 0 and
   sup Ψ ≤ Q + T/4 are used, and G ≤ T holds at every node whatever s is. As |x|, |y| → 1 the probabilities (1±y)/2 stay in (0,1);
   1/(1−x²) occurs only inside D ≥ 0 and inside the AM–GM pair, whose product does not contain it. Infinite sums occur only in
   the monotone limit N → ∞. No uniformity in x, y is needed.

Numerics for the constant (ratio = [LHS(1.2)(J)/⟨w⟩_J] / ((16/3)Q_J + 3T_J), with Q_J, T_J the suprema over subintervals of J):
- 800 random exact trees (five families, depths 1–6): max 0.709.
- Adversarial search (float L-BFGS-B on the log-weights of full depth-N trees, log-sum-exp smoothing, one thread per run): maxima
  0.6948, 0.7444, 0.7690, 0.7798, 0.7868, 0.7848, 0.7479 for N = 3, …, 9 (N = 9 had fewer restarts). Each maximiser was converted
  to rationals and re-checked exactly: ratio reproduced to six digits, all identities and inequalities exact. This matches
  constructor B's plateau of ≈ 0.79.
- Constructor A's Prop 4.1 blocks, exact, (L, η) ∈ {(4, 1/4), (6, 1/6), (8, 1/8), (6, 1/2), (8, 1/20)}: ratios 0.13–0.20.

No counterexample. Theorem 1 is **VALID**; on the configurations found, its constant is within a factor ≈ 1.27 of optimal.

## 4. Corollary 2

(a) Theorem 1 applied to (w, v): the swap exchanges (1.2) ↔ (1.3), (T0-1) ↔ (T0-2) and fixes (1.1) and α. ✓ (b) ✓.
(c) ✓ given Thm 0.2 (four conditions ⟺ sup_σ‖T_σ‖ < ∞) and Thm 0.3 (T_0 bounded ⟺ (T0-1) + (T0-2)); for the ⊊ reading use F1.
(d) ✓ (constructor A's Thm 2.1, Prop 4.1 and Lemma 3.1, all verified in round 1). F4: in fact all eight truth patterns of
((1.1), (T0-1), (T0-2)) occur, via the fail-sets ∅, {1.2,T1}, {1.3,T2}, {1.2,1.3,T1,T2}, {1.1}, {1.1,1.2,T1}, {1.1,1.3,T2} and
all five.

## 5. Section 2: five cells marked "open" are realised

The 7 excluded fail-sets are correct: with (1.1) true, each of the pairs ((1.2), T1) and ((1.3), T2) has 3 admissible states, so
9 fail-sets are admissible and 7 are excluded. The half of the table with (1.1) true is correct (4 realised, 5 open). The half
with (1.1) false is not:

**Block E1.** On [0,1): v ≡ 1, w(x) = (3/4)x^{-1/4}, so ⟨v⟩ = ⟨w⟩ = 1 (a normalized block in the sense of constructor A's
Lemma 3.1). Δ_Iv = 0 for every I, so α ≡ 0 and the left-hand sides of (1.3), (T0-1), (T0-2) vanish. At J = [0,h),
⟨v⟩_J⟨w⟩_J = h^{-1/4} → ∞. By Parseval, Σ_{I⊆J}|Δ_Iw|²|I| = 4∫_J(w − ⟨w⟩_J)² (because (w, h_I) = |I|^{1/2}Δ_Iw/2), and
∫_J w² = (9/8)h^{1/2}, so LHS(1.2)(J)/⟨w⟩_J = 4·(1/8)h^{1/2}/(h·h^{-1/4}) = ½h^{-1/4} → ∞. The fail-set is exactly {1.1, 1.2}.
(Float check of the unnormalised w = x^{-1/4} at depth 22: the predicted (2/3)·2^{k/4} is reproduced at J = [0, 2^{-k}),
k = 0, 4, 8.)

**Block E1'.** The mirror (v = (3/4)x^{-1/4}, w ≡ 1) has fail-set {1.1, 1.3}.

By A's Lemma 3.1 (the glued pair's constants are the sup over the blocks, ∞ allowed), gluing gives {1.1,1.2,1.3} (E1 with E1'),
{1.1,1.2,1.3,T1} (E1' with A's Prop 4.1 blocks) and {1.1,1.2,1.3,T2} (E1 with the mirrored blocks).

Corrected tally: **13 realised, 7 impossible, 12 open.**

| (1.1) | realised | open |
|---|---|---|
| holds | ∅, {1.2,T1}, {1.3,T2}, {1.2,1.3,T1,T2} | {T1}, {T2}, {T1,T2}, {1.2,T1,T2}, {1.3,T1,T2} |
| fails | {1.1}, {1.1,1.2}, {1.1,1.3}, {1.1,1.2,1.3}, {1.1,1.2,T1}, {1.1,1.3,T2}, {1.1,1.2,1.3,T1}, {1.1,1.2,1.3,T2}, all five | {1.1,T1}, {1.1,T2}, {1.1,T1,T2}, {1.1,1.2,T2}, {1.1,1.3,T1}, {1.1,1.2,T1,T2}, {1.1,1.3,T1,T2} |

Structure (all by unions with realised cells):
- Among the 25 fail-sets not excluded by Theorem 1, F is realised so far exactly when (T1 ∈ F ⇒ 1.2 ∈ F) and (T2 ∈ F ⇒ 1.3 ∈ F).
- (N3) (the cell {T1}) and its mirror would realise all 12 open cells.
- The seven open cells with (1.1) failing already follow from the weaker statement **(N3')**: (1.2) + (1.3) + (T0-2) ⇏ (T0-1),
  with (1.1) not assumed (plus its mirror). A witness has fail-set {T1} or {1.1,T1}; its union with {1.1} gives {1.1,T1}.
- {1.3,T1,T2} is realised iff (1.1) + (1.2) ⇏ (T0-1) (glue a witness with A's {1.3,T2} blocks); mirror for {1.2,T1,T2}.

The other statements of §2 (the (M3') equivalence, the conditional reading of P011's remark at l. 500–502, and the answer to
§10 item 2) are correct.

## 6. Section 3

- (3.0): ((1+y)/2 − (1+x)/2)f(I_-) + ((1−y)/2 − (1−x)/2)f(I_+) = ((y−x)/2)Δf(I). ✓ The truncation properties hold. ✓
- Lemma 3.1. (a) ℓ_I = τ₂^N(I) − E_v[τ₂^N(child)] = τ₂^N(I) − E_w[τ₂^N(child)] + γ_I, telescoped with τ₂^N = 0 on 𝒟_N(J). ✓
  (b) is Lemma 1(iii) summed. ✓ Both identities hold exactly on all trees.
- Prop 3.2. Step (1) ✓. Step (2): β = ℓ − γ, E_w[τ(child)²] − τ² = ((1−y²)/4)(Δτ)² − β(τ + E_wτ(child)) ✓;
  0 ≤ τ + E_wτ(child) ≤ 2T' ✓ (τ^N ≤ τ₂ ≤ T' at I and at its children); max(β, 0) ≤ ℓ + |γ| ✓. Step (3): Cauchy–Schwarz and the
  quadratic, A ≤ 2VT' + √(4V²T'² + 2VT'²) ≤ (4V + √(2V))T' ✓. The proof uses V and T' only over I ⊆ J, so the local form
  τ₁(J) ≤ T'_J(1 + √(2V_J) + 4V_J) also holds. Exact check of the local form on all trees: max ratio 1, attained in equality cases
  with V_J = 0 (there γ ≡ 0 and τ₁(J) = τ₂(J)). The meaning of V (jumps (x−y)/(1+y) and −(x−y)/(1−y) of v(I)/w(I), with
  w-variance (x−y)²/(1−y²)) was checked with sympy. The comparison with P011 Thm 3.2 is fair.
- Prop 3.3. ℓ ≤ 8|xy|X̄ ≤ 8|y|X̄ ✓; (i)–(iii) by Cauchy–Schwarz, constants checked ✓; M ≤ Γ and M ≤ T'K/4 ✓. All three hold
  exactly on all trees. F5 concerns only the sentence comparing (iii) with A's Lemma 5.2.
- Cor 3.4. M(J) ≥ τ₁²/(64·P2) when τ₁ ≥ 8·P2 ✓; K ≥ 4M/T' and Γ ≥ M ✓; √(2V) ≤ ½ + V, hence V ≥ (τ₁/T' − 3/2)/5 ✓. (1.1) is
  never used, and V = ∞ needs only (T0-2) together with the failure of (T0-1). VALID.
- Remark 3.5: at y_I = 0, γ_I = −(x_I/2)Δτ₂(I) with |Δτ₂| ≤ T', and E_w log(s(child)/s) = ½log(1−x²) ✓; the conclusion is tagged
  heuristic. §4: budget computations, tagged heuristic; max_x E_w log(s(child)/s) = (1+y)log(1+y) + (1−y)log(1−y), attained at
  x = y ✓.

## 7. Independent numerics (summary)

- sympy (`sym_check.py`): Lemma 1 (i)–(iii) and mirror; the forms of ℓ and Ψ; the slack decomposition of §3 item 3 (both signs
  of xy); (3.0); the jumps and variance of v(I)/w(I); Lemma 0(a); f_I = 4|xy|b. All residuals are 0.
- Exact rational trees (`run_checks.py`, two runs of 400 trees; families: log-uniform, anticorrelated heavy-tailed, sparse
  spikes, w-spines, tiny products; depths 1–6). Checked at every node: Lemma 0 (a)–(c) against brute-force definitions; the
  ⊆/⊊ identities; Theorem 1 in local form; step slack ≥ 0; the finite-depth identity of §3 item 4; Lemma 3.1 (a), (b);
  Prop 3.2 in local form; Prop 3.3 (i)–(iii) and the M bounds. All exact assertions passed.
- Not re-run: constructor B's own §5 optimisation for (N3). It is evidence only and is presented as such.

## 8. Literature

Question: is it known that (1.2) follows from (1.1) + (T0-1) (and (1.3) from (1.1) + (T0-2)), or more generally that NTV's list
is redundant?

Searches (2026-12-06):
- Primary sources. P011 (arXiv math/9711209 = `data/src/P011`), §10 item 2, l. 2445–2448: "One wonders whether the 5 conditions
  … are independent. This is most probably so". The journal version (J. Amer. Math. Soc. 12 (1999), 909–928) says the authors do
  not know whether the five conditions are independent (quoted in round 1, `audit_hostile.md` §5).
- arXiv full texts: 23 sources downloaded to /tmp/hb/lit and grepped for independen*, redundan*, "four/five conditions",
  superfluous, "follows from (1.1)". NTV 2008 (math/0702758); Lacey–Sawyer–Uriarte-Tuero (0911.3437);
  Hytönen–Pérez–Treil–Volberg (1010.0755); Treil (1105.2252, 1201.1455); Moraes–Pereyra (1108.3109);
  Nazarov–Reznikov–Treil–Volberg (1202.2931); Beznosova–Moraes–Pereyra (1212.3749); Hytönen (1212.3840); Bickel–Sawyer–Wick
  (1402.5523); Vuorinen (1412.2127, 1504.05759); Beznosova–Chung–Moraes–Pereyra (1602.02084); Hytönen–Vuorinen (1608.07199);
  Bickel–Culiuc–Treil–Wick (1611.06667); Domelevo–Ivanisvili–Petermichl–Treil–Volberg (1705.08376); Kakaroumpas (1711.07114);
  Benge (1711.08086); Pereyra's survey (1812.00850); Bickel–Korhonen–Wick (1906.03372); Chung–Huang–Moraes–Pereyra–Wick
  (2303.14556); Chung–Moraes–Pereyra–Wick (2501.16272); Chung (2611.20497, 2026). Thiele–Treil–Volberg (1411.5345): abstract
  only, one-weight.
- OpenAlex: all 272 works citing the journal version (titles and abstracts).
- zbMATH Open: the review of the journal version (Zbl 0951.42007) and documents citing it. Coverage of the citation query was
  poor (9 items).
- Crossref title and phrase searches; general web search.

Findings. Every restatement found lists all four conditions of Thm 0.2, with no remark that (1.2) or (1.3) is redundant. Examples:
the theorem labelled NTVSq in 1602.02084, the theorem "Nazarov, Treil, Volberg 1999" in Pereyra's survey, 2303.14556 and
2501.16272. The two closest passages say something different:
- 2303.14556, §"Reduction to the one weight case u = v": for u = v and t = 0, A_2 implies the two Carleson conditions. This is the
  classical one-weight fact.
- 2501.16272 restates the case w ≡ 1 as two square-function bounds plus T_0; each square-function bound is (1.1) plus a Carleson
  condition by P011 Thm 9.1. A commented-out draft note in its arXiv source says the A_2-type condition "should be a consequence
  of" the two square-function conditions. That is the opposite direction, and it is already contained in P011 Thm 9.1.

Nothing found states or implies Theorem 1, Corollary 2, or a negative answer to §10 item 2. Verdict: Theorem 1 and Corollary 2
are **NEW AS FAR AS WE CAN TELL**, and so are the corrected (elementary) table entries.

Side finding (affects the round-1 ledger, not constructor B). V. Vasyunin, A. Volberg, "The Bellman functions for a certain
two-weight inequality: a case study", St. Petersburg Math. J. 18 (2007), no. 2, 201–222 (translation of Algebra i Analiz 18
(2006), no. 2, 24–56), DOI 10.1090/S1061-0022-07-00953-3, Zbl 1125.47025. I could not access the paper itself; the following is
from the zbMATH review.
- They find the exact Bellman function B(x₁, x₂; m, M) = 4M√(x₁x₂) − x₁x₂ + m² − 4mM for
  sup |J|^{-1}Σ_I |(u,h_I)||(v,h_I)|, taken over all (not necessarily dyadic) splittings of J under m² ≤ ⟨u⟩_I⟨v⟩_I ≤ M².
- They deduce |J|^{-1}Σ|(u,h_I)||(v,h_I)| ≤ 4M√(⟨u⟩_J⟨v⟩_J).
- The review prints the Haar functions without square roots. That cannot be right, because such functions would not have mean
  zero for unequal splittings. With L²-normalised h_I, |(u,h_I)| = |I|^{1/2}|Δ_Iu|/2 in the dyadic case, and the corollary becomes
  P011 Lemma 3.3 for α = 1 with C(1) ≤ 16 in P011's normalisation.

So the statement whose published proof round 1 found gapped (finding (C) of `audit_hostile.md`) is KNOWN with a correct proof.
The constant 16 is slightly better than round 1's repair (12√2 ≈ 16.97). Round 1's dyadic numerics (≈ 8) are consistent with this,
since the Vasyunin–Volberg supremum runs over more general splittings. Ledger: C9 / A's Lemma 5.2 can cite this paper instead of
the round-1 repair.

## 9. Required fixes (all minor, fully specified)

- **F1** (§0, Remark on readings; clarification). Add: "Under the ⊊ reading of (T0-1) with constant T', Theorem 1 gives (1.2)
  (in either reading) with constant (304/3)Q + 6T'. Cauchy–Schwarz for F_J^⊊ = F_{J_-} + F_{J_+} (∫_J F_J^⊊ v = |J|m_J) gives
  m_J ≤ √(T's_J), hence ℓ_J ≤ 16Q + 8√(QT'), which improves the constant to (160/3)Q + 3T' + 24√(QT'). Theorem 1 holds verbatim
  for the stronger full-operator forms (local or global) of the T_0 test." The same applies to the mirror.
- **F2** (§2; substantive for the table, not for Theorem 1). Replace "With (1.1) ∈ F, constructor A realises {1.1},
  {1.1,1.2,T0-1}, {1.1,1.3,T0-2} and all five; the other 12 are open (Theorem 1 uses (1.1) and says nothing there). Total: 8 of 32
  fail-sets realised, 7 impossible, 17 open." with the table of §5 above (blocks E1, E1' and the three unions) and "Total: 13
  realised, 7 impossible, 12 open". Add the reduction of the open cells to (N3) and (N3'). NOTE ledger C11 (currently "8 of 32")
  needs the same update.
- **F3** (§1, "Consistency with known data"; cosmetic). Replace "(1.2) ≈ 8/η and (T0-1) ≳ 0.3/η" with "sup (1.2) =
  8(1−η)²(1 − (1−η/2)^L)/η (≈ 8/η only when L ≫ 1/η; equality confirmed exactly in five cases) and (T0-1) ≥
  16(1−η)⁴(3−2η)(2−η)^{-3}(1 − (1−η/2)^L)/η (round-1 F1; ≈ 6/η for small η and L ≫ 1/η)". Nothing depends on this.
- **F4** (Cor 2(d); optional strengthening). "Mutually independent" can be upgraded to "all eight truth patterns of
  ((1.1), (T0-1), (T0-2)) occur", by the eight fail-sets listed in §4.
- **F5** (after Prop 3.3; wording). Replace "(iii) is constructor A's Lemma 5.2 without its hypothesis (P011 Lemma 3.3)" with
  "(iii) replaces the inputs (1.1) + P011 Lemma 3.3 of constructor A's Lemma 5.2 by (T0-2); in the (N3) setting both are
  available". Optionally add to Cor 3.4: "(1.1) is not used; V = ∞ uses only (T0-2) and the failure of (T0-1)."

## 10. Conclusion

Theorem 1 survives every attack I tried:
- the proof is correct line by line;
- the step inequality has an exact nonnegative slack decomposition;
- exact and adversarial numerics stay below 0.79 of the stated constant;
- with F1 it holds under every reading of the conditions.

The answer to P011 §10 item 2 is therefore **no**: (1.2) and (1.3) are redundant given (1.1), (T0-1), (T0-2), and those three are
independent. Novelty: **NEW AS FAR AS WE CAN TELL**. Section 3 is correct, and (N3) remains open. The §2 table needs F2. Under
ROLES.md, "proved" status still requires the blind reconstruction; the coordinator should record this audit in `AUDIT.md`.
