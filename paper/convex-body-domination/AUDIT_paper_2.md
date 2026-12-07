**Status: IN PROGRESS (started 2026-12-07 16:55 UTC; last saved 17:25 UTC). Duty 1 items 8–13 done; duties 2–5 in progress. Nothing below is final.**

# Paper audit 2 — paper/convex-body-domination

Audited files: `main.tex` md5 9911f92f6b88ab04ee54203afcdc9e80, `main.pdf` md5 39a9db92ba5c6c4783e2c431ae9208ff (these match `STATUS.md`).

## Duty 1. Blind checks of items 8–14 of "Statements beyond the verified list"

Protocol: for each item I read only the statement (and the statements of the lemmas it uses), wrote my own derivation in
`/tmp/cbdp_audit2/`, and only then read the paper's proof.

### Item 8. Theorems 1.8 and 1.9 (explicit constants, sparseness (2·3^d)^{-1}, globalization, remainder bound) — VALID

Inputs used (statements only): Lemma 5.6 (ℓ²_n local estimate, dyadic P_j, Σ|P_j| ≤ |P|/2, constant c_*), Lemma 5.7 (change of
frame), Lemma 2.7 (⟨|AF|⟩_Q = c_m^{-1}M*_V(AK), F ∈ V a.e.), Lemma 2.8 (M*_V(A^{-*}π_V L) ≤ (K·L)M_V(AK)), Lemma 2.4
(c_m^{-1} ≤ √(πm/2)), John, MM*-estimate.

My derivation.
- Pointwise local step. K = ⟨⟨f⟩⟩_{3P}, V = span K, m = dim V. If m = 0 then f = 0 a.e. on 3P and D_P = 0. Otherwise take A with
  B_V ⊂ AK ⊂ √m B_V; Lemma 2.7 on the cube 3P gives ⟨|Af|⟩_{3P} ≤ √m·c_m^{-1} ≤ √(π/2) m, Lemma 5.7 gives D_P ∈ V and
  |AD_P| ≤ √(π/2) c_* m a.e. on P, hence AD_P ∈ √(π/2)c_* m B_V ⊂ √(π/2)c_* m AK, i.e. D_P ∈ √(π/2) c_* n K (0 ∈ K, m ≤ n).
- Form local step. Same K, V, A in ℓ-position. D_P·g = AD_P·A^{-*}π_V g, so |∫_P D_P·g| ≤ c_* c_m^{-1}M*_V(AK)·|P|·c_m^{-1}
  M*_V(A^{-*}π_V⟨⟨g⟩⟩_P) ≤ c_* c_m^{-2} M_V(AK)M*_V(AK)|P|(K·⟨⟨g⟩⟩_P) ≤ (π/2)C_0 c_* m log(m+1)|P|(K·⟨⟨g⟩⟩_P), and
  ⟨⟨g⟩⟩_P = 3^d⟨⟨g1_P⟩⟩_{3P} ⊂ 3^d⟨⟨g⟩⟩_{3P} gives |P| K·⟨⟨g⟩⟩_P ≤ |3P| K·⟨⟨g⟩⟩_{3P}.
- Iteration: generations 𝒫_k with Σ_{𝒫_k}|P| ≤ 2^{-k}|R|; E_P = P∖∪_j P_j are pairwise disjoint (tree argument: a cube of a
  later generation lies in a child of every earlier-generation cube that meets it), |E_P| ≥ |P|/2 = (2·3^d)^{-1}|3P|; Q ↦ 3Q is
  injective, so {3P} is (2·3^d)^{-1}-sparse. A.e. x lies in finitely many generations, so T(f1_{3R}) = Σ_{P∋x} D_P(x) a.e. on R.
- Globalization: annuli 3^{k+1}Q_0∖3^kQ_0 split into the 3^d − 1 non-central subcubes R, each with 3R ⊃ 3^kQ_0 ⊃ supp f.
- Forms: the remainder after generation k is Σ_{𝒫_{k+1}} ∫_P T(f1_{3P})·g, bounded by Cauchy–Schwarz by
  ‖T‖‖f‖_∞‖g‖_∞ 3^{d/2} Σ_{𝒫_{k+1}}|P| ≤ 3^{d/2}‖T‖‖f‖_∞‖g‖_∞ 2^{-k-1}|R| → 0; finitely many R meet supp g.
- Constants: C/η = 2·3^d·√(π/2)c_* n and (π/2)C_0c_* n log(n+1)·2·3^d = π3^dC_0c_* n log(n+1), as stated.

Comparison with §5.3–5.4: the paper's proofs are the same argument, step for step, with the same constants. Two details the
paper leaves implicit, both routine and not requiring a change: (a) exchanging Σ_{P∈𝒫_i} with ∫_R in the identity for
∫_R Tf·g (justified because Σ_{P∈𝒫_i} 1_P T(f1_{3P}) converges in L²(R), the supports being disjoint and
Σ‖1_P T(f1_{3P})‖²_2 ≤ ‖T‖²‖f‖²_∞3^d|R|); (b) "a cube of 𝒯(R) strictly contained in P lies in one of the P_j" is proved by the
tree argument above (stated without proof in the paper; true).

### Item 9. Corollary 1.10, the (r,s) upper bound via γ^{r,s}_n ≤ γ^{1,1}_n — VALID

Lemma 2.1(1) gives ⟨⟨u⟩⟩_{L¹(Q)} ⊂ ⟨⟨u⟩⟩_{L^r(Q)}, so ⟨⟨f⟩⟩_Q·⟨⟨g⟩⟩_Q ≤ ⟨⟨f⟩⟩_{L^r(Q)}·⟨⟨g⟩⟩_{L^s(Q)} and
(F^{1,1}_n)(C,η) ⇒ (F^{r,s}_n)(C,η). With Theorem 1.9 for H (d = 1, ‖H‖ = 1, c_K = 1/π, ω(t) = 4t/π, ‖ω‖_Dini = 2/π) this gives
the upper bounds; the lower bounds are Theorem 1.6/1.7 with κ_H(n) ≥ 0.21 (0.21/4.27 = 0.04918 ≥ 0.049, 0.21/4.07 = 0.0516 ≥
0.051). The constant C is absolute because c_* and C_0 are.

### Item 10. Remark 5.8 (comparison; where NPTV lose a factor n) — VALID

Checked against `data/src/P114/main.tex`, lines 741–828 (NPTV Lemma 3.2 and its proof): the scalar hypothesis is applied with
ε = δd^{-1} to the d coordinate functions f_k (constant Cε^{-1} = Cd/δ: the factor n of the remark), ⟨|f_k|⟩ ≤ √d α_k and
P ⊂ √d 𝓔 give the other factor d, total Cd² (last display). The remark's statement that combining Theorem 1.8 with
Proposition 1.5(2) gives only n² is correct (n·n).

### Item 11. Proposition 6.2, (ML)(ε_0,c) ⇒ (PW_n)(√(π/2)cn, 3^{-d}ε_0) — VALID

My derivation: the change of frame (Lemma 5.7) uses only linearity of T, (ML) in dimension m = dim V (allowed: (ML) is assumed
for every n), and 3P_j ⊂ 3P, which holds for any cube P_j ⊂ P (not only dyadic ones). The iteration needs only (a) the cubes of
one generation are pairwise disjoint and (b) each child is strictly inside its parent (Σ|P_j| ≤ (1−ε_0)|P| < |P|); then the
tree argument gives disjoint E_P with |E_P| ≥ ε_0|P| = 3^{-d}ε_0|3P|, the k-th generation has measure ≤ (1−ε_0)^k|R|
(summable), and the rest is as in Theorem 1.8. C/η = √(π/2)3^dε_0^{-1}cn. The paper's short proof says exactly this. The
sentence "By Lemma 5.6, Dini CZOs satisfy (ML)(1/2, c_*)" is correct.

### Item 12. Remark 6.3 (hypotheses of [NPTV, Lemma 3.2]; order n²) — VALID

Compared with `data/src/P114/main.tex` lines 741–770 (statement) and 776–828 (proof): hypotheses (i)–(iii) are stated
correctly (including the covering hypothesis (iii) and "C = C(T,N) does not depend on f", which the remark renders as
"independent of f and ε" — correct since C = C(T,N)); the use of (iii) (maximal cubes of ∪_k 𝒢_k cover each 𝒢_k) is described
correctly; the order n² for fixed δ is the factor Cd² (with C ∝ δ^{-1}). F3 is applied.

### Item 13. Remark 6.4 (cube example; Hadamard and Urysohn) — VALID

My derivation (rows of A^{-1}): AK = {x : |a^i·x| ≤ 1}, r(AK) = min_i 1/|a^i| ≤ |det A^{-1}|^{-1/n} = |det A|^{1/n} by
Hadamard; |AK| = 2^n|det A|; Urysohn gives M*(AK) ≥ 2|det A|^{1/n}|B|^{-1/n} ≥ 2|B|^{-1/n} r(AK). The paper's version
(ellipsoid E = r A^{-1}B = SB ⊂ K, |Se_i| ≤ 1, Hadamard for S) is equivalent and correct; c_n^{-1} = √(π/2)E|G| follows
from the proof of Lemma 2.4. Asymptotics 2c_n^{-1}|B|^{-1/n} ~ 2√(πn/2)√(n/(2πe)) = n/√e: correct (numerical check below).

### Item 14. Remark 4.13 — (pending)
