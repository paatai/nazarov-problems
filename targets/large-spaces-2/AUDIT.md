Curated by Paata Ivanisvili

# AUDIT — target `large-spaces-2` (N141, N142, N139; second pass; 21–22 December 2026, PT)

**Problems.** N141 (is largeness of a Banach space X ⊂ L² equivalent to the dual condition (D)?), N142 (does uniform largeness for all finite subsystems imply largeness?), N139 (is U(𝕋) large for Bessel systems with ∫|ψ_j| ≥ β?). Source: F. L. Nazarov, *The Bang solution of the coefficient problem*, Algebra i Analiz 9 (1997), no. 2, 272–287.
**Claims.** Theorems 1, 1', 2–7 and Corollary 1 of `constructor_A.md`; Theorem A of `audit_hostile_A.md`, Section 6 (second check and record: 22 December, 01:02–01:45 PT). First pass: `targets/large-spaces/AUDIT.md` (N141, N142), `targets/u-large-bang/AUDIT.md` (N139).

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 7917d7de2d61d227a11ff881c157e2e5 (audited version); 38afa9a17a31c8ae2d2bb3b6f9a86145 (now) | the only change is the appended section "Errata after the audit" |
| `blind_statements_A.md` | f03d43a140ecb6733f73fb3438299c02 | the statements given to the other readers |
| `audit_hostile_A.md` | 9754edd8842b541754f14767432975a6 | hostile audit |
| `blind_reconstruction_B.md` | b740d16df7fc597c5aeba6ea906b6812 | blind reconstruction, level 1 |
| `blind_reconstruction_A.md` | 5538f1d5acdcfc69cc50da1ffdf9b92b | further independent proofs; **not blind** (its author knew the statements and one proof) |
| `blind_reconstruction_C.md` | 87f528a582f4fc5f105c10a3952e1426 | Theorem A: blind reconstruction, level 1 |
| `audit_hostile_C.md` | eaa34d1ff933e4fa799440433be32aab | Theorem A: hostile audit; comparison with the theorem of `targets/coefficient-problem-u` |
| `extension_predual_of_Hinfty.md` | 4aeecdce3381df055edeb2dc6f69fb24 | Theorem B; **not checked by a second person, not on a sheet** (checked later by a second person, see item 4 of the remarks below) |
| `code_audit_A/` | | numerical tests of Theorem 1, Theorem 1' and Lemma C (evidence only) |

## Verdict: VERIFIED (partial results; the general questions N141 and N142 stay open)
N139 has been answered completely in the meantime, by a different method: `targets/coefficient-problem-u/AUDIT.md`.

- **Hostile audit A** (22 December, 00:06 PT): Lemmas A, B, B', C, Theorems 1, 1', 2–7 and Corollary 1 VALID; no gap. Fixes F1–F6 concern scope, credits and wording.
- **Blind reconstruction B, level 1** (bc-e88a2188; proofs complete at 00:21 PT, report 00:26 PT, 22 December): all statements VALID, no correction, complete own proofs. Its author had read only the rules and `blind_statements_A.md` and had not seen these problems before. Theorem 1 with the better constant kβ²/M (maximum principle for a subharmonic function in place of the mean value inequality); Theorems 4–7 by a convolution with one function of slowly decreasing Fourier coefficients (Lemma 7.1), different from Lemma C of the first proof.
- **Further independent proofs A** (bc-701124f4; proofs on file 21 December, 23:42 PT, report 23:57 PT): all statements VALID. Level 1 had been asked for and is *not* met: the author had read the block on these problems in `catalog/recheck/sweep2_E2.md` (statement and short proof of Theorem 1; statements close to Theorems 2, 3, 5) and had written the proof for the characters on the sheet N142; the author says so in Section 0. Therefore reconstruction B was ordered.
  It gives better constants in Theorems 2 and 3 and, independently of B, the same device for Theorems 4–6 (Lemmas K1, K2, Proposition K).
- **Reading by the recorder** (22 December, 00:35 PT; the recorder is the author of the hostile audit): both sets of proofs were checked line by line (`blind_reconstruction_B.md`, Sections 1–10; `blind_reconstruction_A.md`, Sections 2–7). No objection.
- **Theorem A** (a condition on the closed span Z of the ψ_j in X*; author: the auditor A). *Blind reconstruction C, level 1* (bc-e88a2188; 22 December, 01:02–01:08 PT, from the box with the statement and the consequences only): all parts VALID, complete own proof. *Hostile audit C* (same reader, after the reconstruction was closed; 01:08–01:31 PT): Lemma W, Theorem A (a) and (b), and the consequences VALID; no gap; fixes C1–C7, of which only C1 (a citation) has substance.
  The proof on the sheet N141 was condensed by the recorder (the reader C). Step 1 there is Lemma W in the form C4, with Goldstine's theorem in place of Helly's, as in reconstruction C; Step 2 is the audited proof with the citation C1. This condensed text has been read by its writer only.

## Where the statements on the sheets are proved
| Sheet | Statement | First proof (`constructor_A.md`; hostile audit VALID) | Blind reconstruction B | Proofs A |
|---|---|---|---|---|
| N141 (iv) | Theorems 1, 1', Corollary 1 | Section 4, constant kβ²/(2M) | Section 2, constant kβ²/M (this proof is on the sheet) | Section 3 |
| N141 (v) | Theorem 2, constant 32c⁻³; remark on Sidon sets | Section 5 | Section 3; Section 9, item 5 | Section 4.1 |
| N141 (vi) | Theorem 3, constant C₁c⁻³s⁻²log(2/s) | Section 6 | Section 4 (C₁ = 2000) | Section 4.2 |
| N141 (vi), last sentence | complex scalars, C₁c⁻¹s⁻¹log(2/(cs)) | – | – | Section 4.3 (Theorem 3⁺), read by the recorder |
| N141 (vii) | FD-Q3 ⟹ N141 for homogeneous spaces on 𝕋 | `audit_hostile_A.md`, Section 4 (Theorem 6 with Proposition 3.5 of `paper/large-spaces`) | Theorem 6 (Section 7) with the same proposition | Section 6 |
| N141 (viii) | spaces that approximate the bounded functions, U(𝕋) | `targets/coefficient-problem-u` | – | – |
| N141 (ix) | Theorem A | `audit_hostile_A.md`, Section 6 (hostile audit C: VALID) | – (reconstruction **C**: all sections) | – |
| N142 (vi), general statement | stable finite largeness suffices | – | Section 10, second item (Lemma 7.2) | Section 5 (Proposition K) |
| N142 (vi), (a) and (b) | Theorems 5 and 6 | Section 8 | Section 7 | Section 6 |
| N142 (vii) | Theorem A, consequence for finite subsystems; the criterion | `audit_hostile_A.md`, Section 6, Lemma W and Theorem A (hostile audit C: VALID) | – (reconstruction **C**: Sections 5 and 7, Proposition 1) | – |
| N142, characters, constant C' > C | Theorem 4 | Section 7 | Section 6 | Section 6 |
| N139, reduction to finite systems | Theorems 5 and 7 | Section 8 | Sections 7 and 8 | Sections 6 and 7 |
| N139, the space of bounded partial sums | – | `audit_hostile_A.md`, Section 2 (Theorem 7) | Section 10, third item | Section 7, end |

## Fixes
| Fix | Content | Applied |
|---|---|---|
| F1 | "X ≅ Y*" requires (f,ψ_j) = ⟨Jf,x_j⟩ with x_j ∈ Y | errata; sheet |
| F2 | Theorem 1 is for complex scalars and complex-valued F; for real scalars only Theorem 1' | errata; sheet |
| F3 | credits: Nazarov; Ball 2001 (complex plank theorem) and Handbook, Theorem 12; Davis–Garling–Tomczak-Jaegermann; Bourgain–Davis; Ball–Carlen–Lieb; Lust-Piquard, Theorem 5. (D) is used only through inf_j‖ψ_j‖_{X*} > 0 | errata; sheet |
| F4 | the hypothesis of Theorem 2 is strong (it fails for L^∞(𝕋) with all characters) | errata; sheet |
| F5 | Theorem 4 (characters) was already on the sheet N142 under "Previous results"; only the constant is added | errata; sheet |
| F6 | general compact groups and the quotation from Maurey are not used | errata |
| C1 | Theorem A, L¹ case: Theorem 16 of Ball's chapter is stated for unit vectors and without a constant; the little Grothendieck theorem for operators is needed (Pisier's survey, Theorem 5.2), so that C does not depend on β except through β⁻² | sheet |
| C2, C3 | functions vanish on {φ = 0}; differentiation under the integral; C₂ = 4L+1 | sheet, where needed |
| C4 | one argument for real and complex scalars, with the invariant measure on the scalars of modulus 1 | sheet |
| C5 | "isomorphic to a complex Banach lattice of cotype 2"; references for the convexity | sheet |
| C6 | K(ℓ²) with all matrix units is not an instance of the theorem | not on the sheet |
| C7 | the side remark on N139 is superseded | not on the sheet |

## Known, new, open
- **Known:** Theorem 1 for Y = L^q, 1 ≤ q ≤ 2 (Nazarov, for real scalars), for preduals of finite von Neumann algebras with the Bessel condition in L²(τ) (Lust-Piquard), and in a stronger form for complex Hilbert spaces (Ball); the convexity of the examples; Theorem 4 in substance; Theorem 7(a).
- **New as far as we can tell** (three separate searches): Theorems 1 and 1' in general, Theorems 2, 3, 5, 6, 7(b), and the statement on stable finite largeness. The proofs are short. Theorem A in general (a fourth search, `audit_hostile_C.md`, Section 6); for X = L^p, 2 ≤ p ≤ ∞, and C(T) it is Nazarov's theorem, for X = L^∞ and x_j ∈ L¹ see Theorem 12 of Ball's chapter, and the passage from X** to X is Nazarov's device for C(T).
- **Relation to the theorem of `coefficient-problem-u`** (N141 (viii); `audit_hostile_C.md`, Section 4): neither contains the other. Theorem A does not apply to U(𝕋) with all characters; the other theorem gives nothing for a non-commutative C*-algebra such as the infinite tensor product of M₂. The case of subspaces of L¹ does follow from the other theorem by a change of density, with β^{−3−ε} in place of β⁻².
- **Open:** the finite-dimensional core FD-Q3 (real and complex), N142, hence N141. In a counterexample the closed span Z of the ψ_j in X* is not isomorphic to a 2-uniformly PL-convex space (complex scalars), respectively neither to a subspace of L¹ nor to a 2-uniformly convex space (real scalars). Natural open case: Z of cotype 2 outside this class.

## Remarks of the recorder
1. *The disc algebra is not a test case any more.* For X = A (disc algebra) and a Bessel system (ψ_j) in L²(𝕋), finite C-largeness gives ‖ψ_j‖_{A*} ≥ 1/C (one-point subsystems). By the answer to N140 (`targets/hinf-large/AUDIT.md`; `paper/hinf-large`, Theorems 1.3 and 1.8(b): Bessel inequality and ‖P₊ψ̄_j‖_* ≥ β imply largeness of A) A is large. So the answer to N142 is yes for A and all Bessel systems, and (D) implies largeness for H^∞ and A. The sheets N141 and N142 had not been adapted to the answer to N140; this is done now.
2. *L¹/H¹₀ has no equivalent 2-uniformly PL-convex norm* (known, see Davis–Garling–Tomczak-Jaegermann; here is a short proof). Suppose |||·||| is such a norm with constant k, C₀⁻¹‖·‖ ≤ |||·||| ≤ C₀‖·‖. Let f be analytic in 𝔻 with values in this space, u = |||f|||², |z| < 1, 0 < ρ < 1−|z|, g(w) = f(z+w). As 1+cos s ≥ 0 and g(0)+½ρe^{it}g'(0) = (1/2π)∫g(ρe^{i(t−s)})(1+cos s)ds, convexity and an average over t give
   (1/2π)∫u(z+ρe^{iτ})dτ ≥ (1/2π)∫|||g(0)+½ρe^{it}g'(0)|||²dt ≥ u(z)+(k/4)ρ²|||f'(z)|||².
   Hence Δu ≥ k|||f'|||² in the sense of distributions, and Green's formula for the discs |z| < r with the weight r²−|z|² gives k∫_𝔻(1−|z|²)|||f'(z)|||²dA ≤ 4π sup u. For f(z) = the class of (1−zζ̄)⁻¹, that is, the functional F ↦ F(z) on H^∞, we have ‖f(z)‖ = 1 and ‖f'(z)‖ = sup_{‖F‖_∞≤1}|F'(z)| = (1−|z|²)⁻¹, so the integral is infinite, a contradiction.
3. *Theorem A is recorded now* (N141 (ix), N142 (vii)). It contains item (iv) of the sheet N141 except for the explicit constant, and Nazarov's theorems for L^p and C(T).
4. *Not recorded: Theorem B.* `extension_predual_of_Hinfty.md` (author: the auditor; complete proof) answers Ball's question positively for Y = L¹/H¹₀, the predual of H^∞, that is, for the standard space of cotype 2 to which item (iv) of the sheet N141 does not apply. It uses Bourgain's theorem on 2-summing operators on the disc algebra and the method of `paper/hinf-large` with a suitable weight. It has not been read by a second person either. *(Added on 31 December 2026: it has been read since then. `catalog/recheck/second_readings_small_A.md`, Section 6.1, 22 December 2026, 02:35 PT: all six steps derived again; valid, no correction. There is no blind reconstruction, so it is not on the sheet N141. Section 6.2 there has a proof for the dual of the disc algebra; no second reader of that proof is recorded.)*

Recorded on the sheets N141, N142 and N139 (partial) at 00:17 PT, 22 December 2026, with the remark that the second check was not blind; final wording after the blind reconstruction B at 00:36 PT.
Theorem A recorded on the sheets N141 and N142 at 01:33 PT, 22 December 2026, together with the changes that follow from the answer to N139 (prepared by the recorder of N139, checked by the recorder of this target).
