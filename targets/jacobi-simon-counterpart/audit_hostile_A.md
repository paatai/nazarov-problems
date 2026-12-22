Curated by Paata Ivanisvili

# Hostile audit A of `jacobi-simon-counterpart` (problem N149)

Audited file: `constructor_A.md`, md5 `07c879ecbf486530619fbbb2c9e431ed` (unchanged at the end of the audit). Work: 15:29–15:57 PT, Monday 21 December 2026.
[NPVY] = Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv:math/0311469v3 (TeX and PDF read; numbers of the PDF). Files of this audit: `code_audit_A/`.

## 0. Verdict

| Result | Verdict | Novelty (Section 6) |
|---|---|---|
| Lemma 3.1, Lemmas 4.1, 4.2, 5.1, Corollary 5.2, Lemmas 6.2, 6.3 | VALID (re-derived; numerics) | standard, except Lemma 4.2 |
| **Theorem 1** (dj ∈ ℓ⁴, every A ≥ 0) | **VALID** | PARTLY KNOWN (dj ∈ ℓ³: Safronov 2004) |
| Proposition 7.1, Proposition 8.1, **Theorem 2** | **VALID** | NEW AS FAR AS WE CAN TELL for general A; KNOWN for A = U_l² |
| Lemma 9.1, **Theorem 3 (a), (b)** | **VALID** (computer-algebra identity rerun and re-derived independently) | NEW AS FAR AS WE CAN TELL |
| **Theorem 4** (circle, all m_k = 1) | **VALID** | "⇐" KNOWN; "⇒" KNOWN for N ≤ 2, NEW AS FAR AS WE CAN TELL for N ≥ 3 |
| Lemma 11.2, Propositions 11.1, 11.3, **Theorem 5** | **VALID** (certificate rerun; second certificate in exact rational arithmetic) | NEW AS FAR AS WE CAN TELL; KNOWN for A = (4−x²)² |
| Claim "the case A = U_l² is Theorem 6.4 of the source" | **CORRECT** | — |
| Sections 14 and 16 of the report (literature table, proposed sheet text) | **VALID WITH FIXES** (Section 3) | — |

No step of a proof had to be repaired. All fixes concern credits, one wrong attribute of a cited theorem, and the sheet text. Recommended status: **partial progress** (Section 7).

## 1. The source and the sheet

**Theorem 6.4 of [NPVY]** (p. 15 of v3), verbatim: "Let A(z) = U_n²(z). Then Λ_A(J) < ∞ if and only if {Σ_{k=1}^n u_{j+k}} ∈ l², {Σ_{k=1}^n q_{j+k}} ∈ l², {u_j²} ∈ l², {q_j²} ∈ l², where u_j = p_j² − 1." There U_n(2cos φ) = sin nφ / sin φ (degree n − 1).
Since u = dp(2 + dp) and p > 0 is bounded, u ∈ ℓ⁴ iff dp ∈ ℓ⁴, and then Σu and Σ2dp differ by an ℓ² sequence. So the theorem says exactly: Λ_A(J) < ∞ iff (r2) and dj ∈ ℓ⁴. The report is right: the planned main claim is in the source. A later version of the
paper on an author's page (dated 1 July 2004, 22 pages) has the theorem under the same number and adds: "For n = 2 Theorem 6.4 was proved in [11]. For n > 2 it was proved in [11] under a certain extra assumption, which, as we can see, is superfluous" ([11] = Laptev–Naboko–Safronov 2003).
The quotation of the question on the sheet agrees with the source ((r2) is the label in the TeX file; the PDF prints (47); the passage is on pp. 17–18, right after Lemma 6.8).

**State of the sheet.** The sheet was corrected at 14:29 PT and now quotes Theorem 6.4 in "Previous results"; the report still describes the old text. What is still wrong or missing:
1. The *Problem* environment asks for all nonnegative A without saying that A = U_l² is done.
2. "Apart from the case A = U_l², none of these gives a characterization in terms of ⟨A(J_0)dj,dj⟩" and "No Jacobi characterization of the quadratic-form type has been found beyond A = U_l²" are **false**: Kupin, Proc. AMS 132 (2004), Theorem 0.1, is such a characterization for A = (4−x²)² (compact J − J_0; dj ∈ ℓ⁴ and
   second differences of p and q in ℓ²; this is (r2) and dj ∈ ℓ⁴, because b(z) = (z²−1)² up to a constant).
3. Safronov 2004 (every A with A(±2) ≠ 0, under J − J_0 ∈ 𝔖₃) and Golinskii–Zlatoš 2007 are missing; "U_l the Chebyshev polynomial of the second kind" needs its degree l − 1; Laptev–Naboko–Safronov is quoted for the weights (4−x²)^{m−1/2}, which it does not treat.

**Exact replacement for the statement of the problem** (block (B) of `code_audit_A/n149_text.tex`):

> Let A ≥ 0 be a polynomial, and let J be a half-line Jacobi matrix whose spectrum is [−2,2] ∪ X, where X accumulates at most at ±2. Put dj_j = 0 for j ≤ 0 and understand (r2) as b(S)dj ∈ ℓ²(ℤ), where (Sx)_j = x_{j+1} and A(2cos φ) = |b(e^{iφ})|², b a real polynomial. For A = U_l², where U_l(2cos φ) = sin lφ/sin φ, one has:
> Λ_A(J) < ∞ ⟺ (r2) holds and dj ∈ ℓ⁴, by [NPVY, Theorem 6.4]. Find the counterpart for the other polynomials A: characterize Λ_A(J) < ∞ by (r2) and ℓ^p conditions on dj, with exponents given by the multiplicities of the zeros of A in [−2,2] (these zeros play the role of the critical points θ_k), or, where this is impossible, find the condition that has to replace them.

Blocks (A), (C1)–(C5), (D), (E) replace the header lines, the wrong items of "Previous results", the section "Our progress", and add the bibliography entries. The sheet with all blocks compiles (7 pages, no overfull box, no undefined reference); the script `assemble.py` makes this copy in /tmp.

## 2. Line-by-line check, in the order of the requested attack points

**2.1 Lemma 3.1 and one-sided versus two-sided matrices.** Re-derived: the determinant formula with y_{M+1}, the limit (∏p_n)α, expansion (3.3), the Wronskian identity |α|² = 1 + |β|², Jensen's formula with the factors b_j, and dG/dη = 4 sinh²η·A(±2cosh η). The formula Φ = −½Σ(s_k/k)T_k + const agrees with (9) of [NPVY].
Numerically: Λ_A(J(n)) computed from the spectral measure by definition (5) of [NPVY] equals the coefficient series to 8 digits for 5 random A of degree 4 with eigenvalues present (`audit_spectral`), and the two-sided identity of Lemma 3.1 holds to 8 digits for 6 random perturbations with 2–3 eigenvalues (`audit_two_sided`).
Lemma 6.2: the two sums over k have equal terms for k ≥ n_0 + K, and the finitely many others are bounded because inf p_n > 0; "⇒" uses only that the partial sums of a convergent series are bounded, "⇐" only (N2), (N3). In a test the difference of the two functionals was the same constant for n = 50, …, 1900. No boundary term is lost.

**2.2 Lemma 4.2.** Every step of the residue computation was redone: (4.4); signs and the value 1/8 at u = 0; the six ordered pairs in (4.5); evenness of B; the residues ∓4∏/sin φ_b; ρ_b; the comparison function P; growth O(e^{|Im τ|}), so that the entire even remainder is c_1 + c_2 cos τ; ℓ_A kills (1±ζ)/(1∓ζ) because 4sin²φ·a vanishes at 0 and π.
The excluded triples are nowhere dense in {Σ ≡ σ}, so continuity is legitimate. An independent program (multilinear algebra with nilpotent variables, `audit_forms`) confirms Lemmas 4.1 and 4.2 with error 2·10⁻¹⁴ for 40 random A of degree ≤ 5 and random frequencies, both values of σ.

**2.3 Frequency decomposition, resonances.** (5.2)–(5.4) hold with constants independent of κ. Lemma 5.1: in Case 2 the function g vanishes for ξ_3 = −ξ_2 because a is even and κ_σ is odd on the circle (also about π), and division by ξ_2 + ξ_3 lowers the order by exactly one; in Case 3 the germ has order ≥ 2m−2 and the only monomial of that order not divisible by
ξ_2^m or ξ_3^m is (ξ_2ξ_3)^{m−1}, which lies in the ideal. All resonances at special angles (π/2, π/3, 2π/3, π/4, 3π/4, sums and differences of several θ_k) are included, because L_4, b_ω and Ω are defined by congruences and not by a generic list. Tested separately at these angles.

**2.4 Proposition 7.1.** Step 1: all coefficients re-derived; in particular 3T_3(X,X,V) = −ε³Σa|b_ω|²∫χ⁴, the order-ε term of T_3(X,X,X) is proportional to ∫χ'χ² = 0, and Q(V) gives +½. Step 2: (7.3) re-derived; only ω = θ_k survives in the off-diagonal sum, nothing in the diagonal one. Step 3: the Riccati equation, |r_±| = 1, |r(0)| < 1 with r(0) independent of R, rate
(|w|²−λ²/4)^{1/2}. Step 4: both uses of Fatou's lemma are for nonnegative functions and in the right direction; ∫s²√(1−s²) = π/8 gives D_k|ζ_k|⁴/(4 sin²θ_k). *Independent confirmation:* F computed algebraically from ĉ_4 and b_ω **equals** the lower bound up to 10⁻¹¹ for 2 and 3 frequencies, generic and resonant (`audit_identity`). So the
bound is true for a second reason, and it seems to be an identity also for several frequencies (the report claims equality only for one).

**2.5 Proposition 8.1.** There is no localization in space that could fail: the resonant part is treated by Poisson summation, which is exact for band-limited functions, and F(z(t)) is bounded below pointwise in t. The term linear in v is matched with the constant of (7.1) ((3/2)·(−1/12) = −1/8). The order of choices is right: C does not depend on κ, η, δ; first κ = η, then δ (C_κ enters only
multiplied by δ). The inequality is global for ‖x‖_∞ ≤ δ. Minimization over 22 variables with sup norm 0.3 and 0.1 gives H_A/(Q+‖x‖_4⁴) ≥ 0.40 and ≥ 0.36 for nine sets of double zeros, including resonant ones and zeros at ±2 (`audit_spectral`).

**2.6 Denisov's theorem.** Hypotheses (checked in the source): J bounded, σ_ess(J) = [−2,2], σ' > 0 a.e. on [−2,2]; no condition on the number of eigenvalues. All follow: J is bounded by assumption; the spectrum is [−2,2] ∪ X with X discrete away from ±2; and Λ_A(J) < ∞ makes A√(4−x²)·log⁺(√(4−x²)/(2πσ'_ac)) integrable (the negative part is always integrable, F_A ≥ 0),
so σ'_ac = 0 on a set of positive measure is impossible, since A√(4−x²) > 0 a.e. [NPVY] use the theorem in the same way.

**2.7 Lemma 9.1, Theorem 3.** `quartic_symbolic.py` rerun: identity proved. The formula for H_{A_1}, the averaging over the phase (valid also at θ = π/2, π/4, …, where different phases stay orthogonal) and S(θ) were re-derived; check at θ = π/2: 11/8 = 1 + ½·¾. The step "average = 1 and value ≥ 1, hence value = 1" is right, and so is the extension from A_1 = (x−x_0)² by
0 ≤ 𝓕(A) ≤ C𝓕(A_1); positivity is needed only for A ≥ 0 near [−2,2], since the eigenvalues of J_0 + x^ε tend to [−2,2]. The independent program gives F = ½A''(x_0)|ζ|⁴ at nine angles for multiplicities 2, 4, 6.
(a): b_0, b_π, b_{±2θ}, b_{±2θ+π} recomputed; no cancellation when frequencies coincide; for x_0 = 0 the phase π/4 is needed and works. (b): the coefficients ½ − 1 + ½L_4 give F(ζ)s_n + O(1). Own computation with n up to 10⁶ (`audit_theorem3`): for multiplicity 4 at five angles, for (x−x_0)⁴(x−0.3)² and for (x−x_0)⁶ the pure wave
grows linearly in log n and the corrected sequence stays bounded; for multiplicity 2 the corrected sequence grows, as it must. A second construction of examples as in (b) is in Section 5.

**2.8 Lemma 11.2.** Homogeneity (7 for γ, 8 for f_c), γ ∈ C¹, integrability of γ_uu' and γ_pu'', the formulas for γ_up and γ_p on ρ = 1, and the passage from f_0 > 0 to f_c ≥ cρ⁸ are right. `kdv_certificate.py` rerun: f_0 ≥ 1/25, 632 intervals. Second certificate with rational endpoints and integer square roots only (`audit_kdv_exact`): f_0 ≥ 1/25, 577 boxes.

**2.9 Theorem 5.** (11.1) holds (max |ĉ_3| ≤ 3·10⁻¹² in tests). Proposition 11.1: Step 2 (shift λ → λ + 2ν_k), (3a) (Dirichlet sines on blocks, counting eigenvalues), (3b) (cone argument, C independent of R and k), ∫_0^1k⁶√(1−k²)dk = 5π/256, value (5/8)B_0U⁴; again the algebraic F equals the bound numerically, in the presence of all variables (`audit_endpoints`).
Proposition 11.3 (b): the constants −4D_kν_k and −(5/2)B_0 were re-derived and confirmed numerically, including the orders 3 at (0,π,π), (π,0,0) and 2 at (0,ω,π−ω) (`audit_cubic_edges`); the square |z_k'−2iν_kz_k|² closes exactly.

**2.10 Theorem 4.** (10.1)–(10.3), Q, the invariance (no odd terms), w = ζ_k in the limit system, and L(ζ) ≥ ΣD_k|ζ_k|⁴ re-derived. Local formula and integral agree to 12 digits for N = 3, 4, 5; long waves give L/ΣD_k|ζ_k|⁴ = 1.00 ± 0.01, also for the roots of unity of order 3 and 4; minimization of H/(Q+‖α‖_4⁴) gives ≥ 0.87 (`audit_circle`). The lower semicontinuity argument in "⇐" is right.

**2.11 Section 12, case N = 0.** The comparison principle is right; for A > 0 on [−2,2] the statement is the Killip–Simon theorem, because then (r2) means dj ∈ ℓ².

## 3. Fixes (all minor; none touches a proof)

- **F1** (Section 16, first text). Kupin assumes that J − J_0 is compact. Replace "For $A=(4-x^2)^2$ Kupin \cite{Ku04} proved without a priori assumption that" by "For $A=(4-x^2)^2$ and compact $J-J_0$ Kupin \cite{Ku04} proved that".
- **F2** (Section 14, row Theorem 1). Add: "A. Laptev, S. Naboko, O. Safronov, CMP 241 (2003), Theorem 1.1: the same equivalence for A = U_m² if J − J_0 ∈ 𝔖₃, and for J − J_0 ∈ 𝔖₄ if p_n = 1 for all but finitely many n."
- **F3** (Section 14, row Theorem 2). Add: "If all zeros of A in [−2,2] are interior, double and of the form 2cos πr, r rational, then Λ_A(J) < ∞ ⇒ dj ∈ ℓ⁴ follows from [NPVY, Theorem 6.4] and the comparison principle of Section 12, since U_l² ≤ CA near [−2,2] for a common denominator l; with Theorem 1 this gives Theorem 2 for such A."
- **F4** (Section 14, credit for the method). Add: "The idea to determine a coefficient of a sum rule by evaluating it on test sequences is used by Lukić, Constr. Approx. 44 (2016), Section 1, for one critical point on the circle; he suggests Wigner–von Neumann type test sequences for several critical points."
- **F5** (Section 2 and Section 16). The sheet already quotes Theorem 6.4; the proposed correction no longer fits, and the environment `theorem*` is not defined in the sheet. Use `code_audit_A/n149_text.tex` instead.
- **F6** (cosmetic). Section 10: "at most 2N+1 bounded terms" is 2N. `kdv_certificate.py`: "Lemma 8.2" in the first comment is Lemma 11.2.

## 4. Theorem 4 against the literature

- *Known positive cases.* N = 1: Simon (OPUC, Part 1, Theorem 2.8.1); N = 2: Simon–Zlatoš, Theorem 1.3; both agree with Theorem 4. Golinskii–Zlatoš, Theorem 1.4: equivalence for all multiplicities if α ∈ ℓ⁴ is assumed; they write that Simon's conjecture "remains open for N ≥ 3".
- *Lukić's counterexample* has multiplicities (2,1) and does not touch Theorem 4; for all m_k = 1 his modified conjecture and Simon's coincide. The method of the report reproduces it: for α_n = (1+(−1)ⁿ)/(3(n+1)^{1/4}) and the weight (2,1) the functional grows by 0.1319 per doubling of n at n = 4000, predicted limit 0.1369 (`audit_lukic`). Yan's counterexample to the modified conjecture
  (arXiv:2607.26419) has multiplicities (3,3).
- *Is N ≥ 3 in print?* **No, as far as we can tell.** Breuer–Simon–Zeitouni (Duke 2018) treat the roots of unity with all m_j = 1 in Section 7: they prove only that α ∈ ℓ⁴ and α_{n+k} − α_n ∈ ℓ² imply the integral condition, call this the simpler half and "not new"; Theorem 7.1 is an equivalence under α ∈ ℓ⁴. Du (arXiv:2312.01323), Theorems 4.12, 4.14: cube roots of unity, assuming α ∈ ℓ⁴ or
  (S−1)α ∈ ℓ². Yan (Constr. Approx. 2018, Theorem 4) and Piao (2026): one critical point. The surveys of known cases in Yan (2018; 2026) and Piao (2026) mention nothing else. Damanik–Killip–Simon (Section 15) treat periodic backgrounds on the circle only with generic open gaps. A preprint claiming the full conjecture (arXiv:2601.12332) was withdrawn by its author ("The proofs of Theorem 3.9 and
  Lemma 4.1 are incorrect"), and the claim is false in general by Yan's example. Not accessible: Simon's books.

## 5. A remark found in this audit: the correction in Theorem 3(b) is the quadratic term of the Geronimus relations

Let σ be supported on [−2,2] and let α be the (real) Verblunsky coefficients of the corresponding measure on the circle, α_{−1} = −1: p_{k+1}² = (1−α_{2k−1})(1−α_{2k}²)(1+α_{2k+1}), q_k = (1−α_{2k−1})α_{2k} − (1+α_{2k−1})α_{2k−2}. Expanding, for all j ≥ 3,

  dj_j = α_{j−1} − α_{j−3} + N_j(α) + O(|α|³),  N_j = −α_{j−2}(α_{j−1}+α_{j−3}) (j odd),  N_j = −α_{j−2}² − ¼(α_{j−1}+α_{j−3})² (j even).

**Claim.** If α_j = Σ_lη_le^{iφ_lj} (real) and ζ_l = η_l(e^{−iφ_l} − e^{−3iφ_l}) are the amplitudes of the linear part, then N_j(α) = −Σ_ωb_ω(ζ)e^{iωj}. *Proof.* Compare the coefficients of η_1η_2. On the left: −2e^{i(φ_1+φ_2)(j−2)}(cos φ_1+cos φ_2) for odd j and −2e^{i(φ_1+φ_2)(j−2)}(1+cos φ_1cos φ_2) for even j. On the right, ζ_1ζ_2 = −4η_1η_2e^{−2i(φ_1+φ_2)}sin φ_1sin φ_2,
sin φ cot(φ/2) = 1+cos φ, sin φ tan(φ/2) = 1−cos φ, so one gets −e^{i(φ_1+φ_2)(j−2)}[(1+cos φ_1)(1+cos φ_2) + (−1)^j(1−cos φ_1)(1−cos φ_2)], which is the same. ∎ (Numerically confirmed for three random frequencies, `audit_geronimus`.)

Consequences. (i) An independent check of the numbers b_ω and of Theorem 3(b): with α_j = c(j+1)^{−1/4}cos θj and A = (x−x_0)⁴, H_A of the truncations is bounded up to n = 10⁶, while Σ|b(S)dj|² grows like log n. (ii) For such J the condition Λ_A(J) < ∞ is the circle condition with the weight a(θ)sin²θ. If A has only double interior zeros and A(±2) ≠ 0, all multiplicities on the circle are 1, and
Theorem 4 gives the implication "⇒" of Theorem 2 for these J: a consistency check of the two theorems. (iii) It explains why (r2) is not the right condition for higher multiplicities and indicates the variables in which to look for it. One sentence about this is in block (D), "What remains (i)"; it can be dropped.

## 6. Novelty

Searches: works citing [NPVY] (39), Laptev–Naboko–Safronov 2003 (50), Safronov 2004 (9), Kupin 2004 (28), Golinskii–Zlatoš (53), Simon–Zlatoš (46), Lukić 2013, 2016 (16 each), Breuer–Simon–Zeitouni, Yan 2018 (5), in one citation index; web searches for each theorem; the papers named here were opened at the statements used.

| Theorem | Verdict | Credit the sheet must give |
|---|---|---|
| 1 | PARTLY KNOWN | Safronov, Ark. Mat. 42 (2004), Theorem 0.1 (𝔖₃, A(±2) ≠ 0) and Remarks 1, 2 (zeros at ±2; suggestion to use 𝔖₄ and J_0 ± Q); Laptev–Naboko–Safronov, Theorem 1.1; on the circle Golinskii–Zlatoš, Theorem 1.4 |
| 2 | NEW AS FAR AS WE CAN TELL; KNOWN for A = U_l² ([NPVY], Theorem 6.4; A = x²: Laptev–Naboko–Safronov, Theorem 1.2); for rational angles see F3 | the same; Denisov 2004. Yuditskii (arXiv:1505.00972, Introduction) writes in 2015 that only for the family related to Chebyshev polynomials explicit relations on the coefficients were obtained |
| 3 | NEW AS FAR AS WE CAN TELL | mechanism: Lukić 2013 (Section 1 and Corollary 1.4) |
| 4 | "⇐" KNOWN (Golinskii–Zlatoš); "⇒" KNOWN for N ≤ 2; NEW AS FAR AS WE CAN TELL for N ≥ 3 | Simon; Simon–Zlatoš; Golinskii–Zlatoš; Breuer–Simon–Zeitouni, Section 7; Du |
| 5 | NEW AS FAR AS WE CAN TELL; KNOWN for A = (4−x²)² | Kupin 2004, Theorem 0.1 and Main Lemma (compact J − J_0) |

## 7. Recommended status

**Partial progress.** Not "known": beyond A = U_l² and A = (4−x²)² nothing without a priori assumptions is in print. Not "answered": the source formulates no conjecture, and the positive characterization for zeros of multiplicity ≥ 4 is missing. What is achieved: the expected form "(r2) and an ℓ^p condition" is proved, with exponent 4, for every A whose zeros in [−2,2] are double (all positions, ±2 included),
and it is refuted, for every exponent, when A has an interior zero of multiplicity ≥ 4 (up to the exceptional configuration A(±2) = A(±(x_0²−2)) = 0). For the literature status I recommend PARTIALLY SOLVED instead of UNCLEAR. Open: the condition for interior multiplicity ≥ 4; multiplicity ≥ 4 only at ±2; the exceptional configuration.

## 8. What was not checked

The proofs inside the cited papers ([NPVY] Theorem 1.4 and Corollary 2.3 were read, Denisov's and Rakhmanov's theorems only at the level of statements); Section 2.8 of Simon's book and the final journal version of [NPVY] (not accessible; Theorem 6.4 has the same number in arXiv v3 and in the version of July 2004). Numerics are evidence only; the two certificates (Lemma 9.1, Lemma 11.2) are proofs.
