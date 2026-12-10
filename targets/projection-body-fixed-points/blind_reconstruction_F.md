# Blind reconstruction F — projection-body-fixed-points (N108), sixth pass: type (𝒫_n) for every n (Lemma M)

Curated by Paata Ivanisvili.

- Date: 2026-12-10. Role: blind reconstructor, **level 1** (statements only: `blind_statements_F.md`, R1–R4).
- Read: `targets/ROLES.md`; `blind_statements_F.md`; `blind_statements_E.md` (for the N = 3 system it refers to); `NOTE.md`; `AUDIT.md` (see the
  disclosure below);
  `constructor_E.md`; `blind_reconstruction_E.md`; the paper `paper/projection-body-fixed-points/main.tex` (§2 Proposition `prop:wedge`,
  Lemma `lem:rules`; §4 Definition `def:decomp`, Lemmas `lem:nu`, `lem:linear`, Theorem `thm:structure`, §§ on (𝒫_n): Definition `def:Pn`,
  Lemma `lem:PiPn`, Proposition `prop:Pnsystem`, Theorems `thm:P3`, `thm:P4`, Lemma `lem:rescale`); `code_blind_E/system_E.py` (the fifth
  blind pass's builder, used only as an independent comparison for my own builder). As DATA only: `code_F/cert_P5_free_homog.json`
  and `code_F/cert_uniform.json` (their JSON keys and contents; no other file of `code_F/` was opened; a directory listing showed file names).
- **Independence statement.** I did not open `constructor_F.md`, any code or text file of `code_F/` other than the two JSON data files,
  `audit_hostile_F.md` or `code_hostile_F/`. **Disclosure:** when reading `AUDIT.md` I read the whole file in one go, and so also saw its last
  section "Sixth pass (constructor F …) — UNAUDITED" and the "Launched" note after it (about 15 lines: a summary of the claims of the sixth
  pass — θ treated as independent variables with a Z^(2+N) grading, a locality lemma with "≤ 4 indices" per residual monomial, an affine
  formula Q^(N)[M] = A_M + (N − k)B_M, and a check "Q^(7) ≥ 0, Q^(8) − Q^(7) ≥ 0 on monomials with ≤ 6 indices"). No proofs, polynomials or
  code are given there. Everything below is derived and computed by me; where my argument meets one of those summary claims I say so and
  check it independently (in particular, I derive the index bound and the finite range of N myself, from the data).
- No git writes. Files written: this report and `code_blind_F/` only. Heavy computations run with `nice -n 10`, at most 2 threads, with
  time limits.

## Summary

| Item | Verdict | Extra hypotheses | Constants / evidence |
|---|---|---|---|
| **R1** general system | **Proved** for every N ≥ 2; no step uses the value of N | (H) (automatic for type (𝒫_n)); linear normalization (c becomes \|det T\|·c) | κ-form: 6N+2 equations in 7N+4 unknowns and N+1 masses; all unknowns > 0, including κ_0, κ_l; identities checked exactly for N = 2..8; numerics on discretized bodies, n = 5, 6, 7 |
| **R2** (𝒫₅), θ and masses free | **Proved** (certificate verified exactly) | none | Q: 2208 monomials, coefficients 20..30720, total degrees 8–12, a single multidegree (8,2;−1,−1,−1,−1); 2701 multiplier terms; 25 of 26 equations used ((D_0) unused) |
| **R3** every n | **Proved** for every N ≥ 2: N = 2..8 computed directly; all N by hand (index bound, locality, affine law), reducing to finite checks at N ≤ 7 | the orbit representatives must be read as "each distinct S_N-image once"; the file does not say this, and "every injective relabelling" gives negative coefficients | in Q^(N) every coefficient is independent of N (B_M = 0 for all 3054 patterns), each nonzero one is in [8, 12288]; ≤ 6 line indices per monomial; #monomials = Σ_k C(N,k)·n_k, n = (3, 73, 332, 822, 1059, 630, 135) |
| **R4** Lemma M and consequence | **Proved**, given the paper's Theorem `thm:structure`, Proposition `prop:FPP2`, Corollary `cor:Cn` and Theorem B (verified in earlier passes; used here, not re-verified) | finitely many atoms; the classification is for ΠK = TK only; for Π²K = cK alone only exclusions | — |

**Differences and remarks.** No equation or claim differs or fails.
1. All seven equation families I derive coincide with `blind_statements_E.md` R2 with {1,2,3} replaced by {1,…,N}, and with the paper's
   Proposition `prop:Pnsystem` (whose d_l is e_l here and whose s_0 is s_q). My polynomial builder agrees with the independent builder of the
   fifth blind pass symbolically for N = 2, 3, 4 and at random integer points for N = 5..8.
2. Documentation gap in `cert_uniform.json`: its format does not say how an orbit representative is expanded. Only the reading "each
   distinct image under S_N once" works; "once per injective relabelling" (c times the stabilizer order) gives negative coefficients already for
   N = 2. This should be stated in the file and in any write-up.
3. R2: the multiplier of (D_0) is zero. Each of the other 25 multipliers is needed: dropping any one of them produces negative coefficients.
4. In both certificates every multiplier of (D_0) and (D_l) has only nonpositive coefficients (for the uniform one this holds for every N, since
   all 7 diffuse representatives are negative). So the exclusions survive if the diffuse equations are weakened to
   h_{W'}(e_3) ≤ c h_Z(e_3), h_{W'}(Jp_l) ≤ c h_Z(Jp_l). This is an observation only.
5. In R3 the affine law holds with B_M = 0 for every pattern, which is stronger than claimed: the coefficient of a monomial in Q^(N) does not
   depend on N at all.
6. The uniform certificate also gives new proofs of (𝒫₃) and (𝒫₄) (N = 2, 3).

---

## 0. Setting, notation, residuals

Normalized body (paper (Pnbody)): K = Z + C_0 + Σ_{l=1}^N D_l + s_q I_{e_3} + Σ_l s_l I_{p_l}, I_v = [−v, v], p_l ∈ E_3 = e_3^⊥ unit and pairwise
independent, θ_lm = |p_l × p_m| = |⟨Jp_l, p_m⟩| (J = rotation by 90° in E_3), m_l = span(e_3, p_l), whose pole is ±Jp_l. Generating measure
μ = μ_d + λ_0 + Σ_l λ_l + s_q δ_{e_3} + Σ_l s_l δ_{p_l}, where δ_p denotes the even unit atom ½(Dirac mass at p + Dirac mass at −p), so that
Z(t δ_p) = t I_p; μ_d (generating Z) charges no great circle,
λ_0 (generating C_0) lives on E = E_3 ∩ S², λ_l (generating D_l) on m_l ∩ S², and (H): λ_0, λ_l have no atoms.

Unknowns (notation of the statements; code names in brackets): a_0 = |C_0|, d_0 = |N_0| − a_0 with N_0 = (Z + C_0)|E_3, z_3 = h_Z(e_3),
x_l = h_{C_0}(Jp_l), y_l = h_Z(Jp_l), a_l = |D_l|, w_l = h_{D_l}(p_l), v_l = h_{D_l}(e_3), e_l = |N_l| − Σ_{m≠l} θ_lm a_m with N_l = (Z + Σ_{m≠l} D_m)|p_l^⊥,
κ_0, κ_l [k0, kl]; masses s_q, s_l [sq, sl]; θ_lm as a variable t_lm [tl_m]. Abbreviations exactly as in `blind_statements_E.md`:
ζ_0 = a_0 + d_0, ζ_l = Σ_{m≠l} θ_lm a_m + e_l, η_l = z_3 + Σ_{m≠l} v_m, ξ_l = y_l + Σ_{m≠l} θ_lm w_m, α_l = s_q + v_l, β_l = x_l + Σ_{m≠l} θ_lm s_m,
S_l = ζ_l + 4α_lξ_l + 4β_lη_l + 4α_lβ_l, A_0 = a_0 + 4Σ_l s_l x_l + 4Σ_{l<m} θ_lm s_l s_m, A_l = a_l + 4s_q w_l + 4s_l v_l + 4s_q s_l,
H_0 = z_3 + Σ_l v_l + s_q, H_l = y_l + x_l + Σ_{m≠l} θ_lm (w_m + s_m), γ_l = 4s_q(y_l + x_l), δ_l = 4s_l ξ_l,
h_3 = d_0 + 4Σ_m w_m(y_m + x_m) + 4Σ_{m<m'} θ_mm' w_m w_m', σ_0 = κ_0 + 4H_0, σ_l = κ_l + 4H_l.

**Residuals** (κ-form; left side minus right side; c replaced by 4A_0σ_0 in (At_0), (D_0) and by 4A_lσ_l in (At_l), (D_l)) — `code_blind_F/polysys.py`:

```
C_l  : A_0 σ_0 − A_l σ_l
At_0 : 4A_0σ_0 s_q − [16 s_q² ζ_0 + 16 s_q Σ_m A_m (y_m + x_m) + 4 Σ_{m<m'} θ A_m A_m']
At_l : 4A_lσ_l s_l − [16 s_l² ζ_l + 16 s_l (A_0 η_l + A_l ξ_l) + 4 A_0 A_l]
L0_l : σ_0 x_l − [S_l − Σ_{m≠l} θ_lm (A_m + 4 s_m η_m)]
Lp_l : σ_l w_l − [h_3 + 4 Σ_{m≠l} s_m ξ_m]
Le_l : σ_l v_l − [S_l − Σ_{m≠l} θ_lm A_m − 4 s_q (y_l + x_l)]
D_0  : 4A_0σ_0 z_3 − [σ_0² a_0 + 16 σ_0 Σ_m s_m η_m x_m + 64 Σ_{m<m'} θ s_m s_m' η_m η_m' − 16 s_q² ζ_0]
D_l  : 4A_lσ_l y_l − [σ_l² a_l + 4 σ_l (γ_l w_l + δ_l v_l) + 4 γ_l δ_l − 16 Σ_{m≠l} θ_lm s_m² ζ_m]
```

That is N + 1 + N + N + N + N + 1 + N = 6N + 2 = 6n − 4 equations in the 7N + 4 = 7n − 3 unknowns κ_0, κ_l, a_0, d_0, z_3, x_l, y_l, a_l, e_l, w_l, v_l,
with the n masses (and the θ's) as further variables.

---

## 1. R1 — the general system (proved for every N ≥ 2)

Tools from the paper (§2, all N-free): ΠZ(μ) = Z(μ∧μ) (Prop. `prop:wedge`), with μ∧μ' bilinear and symmetric, so a product of two different
components occurs twice; Lemma `lem:rules`: (a) μ carried by n^⊥ ⇒ μ∧μ = |Z(μ)| δ_n; (b) (aδ_p)∧μ' is carried by p^⊥, generates
2aR_p(Z(μ')|p^⊥), and has no atoms if μ' charges no great circle through p (so 2(aδ_p)∧μ' generates 4aR_p(Z(μ')|p^⊥)); (c) μ∧μ' charges no great
circle if μ charges none and μ' has no atoms, or if μ, μ' have no atoms and lie on two distinct great circles. Also: two atoms give
(aδ_p)∧(bδ_q) = 2ab|p×q| δ_{p×q/|p×q|}, and (aδ_p)∧(aδ_p) = 0.

### 1.1 Lemma 1 (structure of ΠK, every N)

ΠK = W + G_0 + Σ_l G_l + A_0 I_{e_3} + Σ_l A_l I_{Jp_l}, with G_0 = 4s_q J N_0 ⊂ E_3, G_l = 4s_l R_{p_l} N_l ⊂ p_l^⊥ = span(e_3, Jp_l), both
2-dimensional with non-atomic generating measures, and W ≠ 0 charging no great circle.

*Proof (pair table).* Expand μ∧μ over the components μ_d, λ_0, λ_l, s_qδ_{e_3}, s_lδ_{p_l}:

| product | rule | contribution to ΠK |
|---|---|---|
| atom ∧ same atom | — | 0 |
| 2 s_lδ_{p_l} ∧ s_mδ_{p_m} (l < m) | two atoms, p_l × p_m ∥ e_3 | atom 4θ_lm s_l s_m at e_3 |
| 2 s_qδ_{e_3} ∧ s_lδ_{p_l} | two atoms, e_3 × p_l = Jp_l | atom 4 s_q s_l at Jp_l |
| λ_0∧λ_0, λ_l∧λ_l | (a) | atoms a_0 at e_3, a_l at Jp_l |
| 2 s_lδ_{p_l} ∧ λ_0 | (b); E ∋ p_l, C_0\|p_l^⊥ = x_l I_{Jp_l}, R_{p_l}Jp_l = ±e_3 | atom 4 s_l x_l at e_3 |
| 2 s_lδ_{p_l} ∧ λ_l | (b); m_l ∋ p_l, D_l\|p_l^⊥ = v_l I_{e_3}, R_{p_l}e_3 = ±Jp_l | atom 4 s_l v_l at Jp_l |
| 2 s_qδ_{e_3} ∧ λ_l | (b); m_l ∋ e_3, D_l\|E_3 = w_l I_{p_l}, J p_l = Jp_l | atom 4 s_q w_l at Jp_l |
| 2 s_qδ_{e_3} ∧ (μ_d + λ_0) | (b); no great circle through e_3 is charged (a great circle through e_3 meets E in one antipodal pair, not charged by λ_0 by (H)) | non-atomic on E, generates 4 s_q J N_0 = G_0 |
| 2 s_lδ_{p_l} ∧ (μ_d + Σ_{m≠l} λ_m) | (b); p_l ∉ m_m for m ≠ l (m_m ∩ E_3 = ℝp_m), so a great circle through p_l meets m_m in one pair, not charged by λ_m | non-atomic on p_l^⊥, generates 4 s_l R_{p_l} N_l = G_l |
| μ_d∧μ_d, 2μ_d∧λ_0, 2μ_d∧λ_l, 2λ_0∧λ_l, 2λ_l∧λ_m (l ≠ m) | (c); E ≠ m_l, m_l ≠ m_m | charge no great circle; sum = generating measure of W |

The segments: C_0 ⊂ E_3 and E_3 ∩ p_l^⊥ = ℝJp_l; D_l ⊂ m_l and m_l ∩ p_l^⊥ = ℝe_3, m_l ∩ E_3 = ℝp_l. Collecting atoms gives A_0 and A_l as in §0.
W ≠ 0 because μ_d∧μ_d ≠ 0 (Lemma `lem:nu`(4)). G_0, G_l are 2-dimensional since N_0 ⊇ C_0 and N_l ⊇ Z|p_l^⊥. ∎

Consequently ΠK is again of the form (Pnbody) with (H), with (Z, C_0, D_l, s_q, s_l, p_l) replaced by (W, G_0, G_l, A_0, A_l, Jp_l) and the same θ
(|Jp_l × Jp_m| = |p_l × p_m|); the n atoms are e_3 and the Jp_l ∈ E_3. Numerically the pair table is confirmed generator by generator (§1.7).

### 1.2 Lemma 2 (first-level readings, every N)

For K as above:
1. |G_0| = 16 s_q² ζ_0 and |G_l| = 16 s_l² ζ_l (ζ_0 = |N_0| and ζ_l = |N_l| by the definitions of d_0, e_l).
2. h_{G_0}(e_3) = 0, h_{G_0}(p_l) = 4s_q h_{N_0}(Jp_l) = 4s_q(y_l + x_l) = γ_l.
3. h_{G_l}(Jp_l) = 4s_l h_{N_l}(e_3) = 4s_lη_l; h_{G_l}(e_3) = 4s_l h_{N_l}(Jp_l) = 4s_lξ_l = δ_l; h_{G_l}(p_l) = 0; for m ≠ l,
   h_{G_m}(p_l) = θ_lm h_{G_m}(Jp_m) = 4θ_lm s_m η_m (the projection of p_l to p_m^⊥ = span(e_3, Jp_m) is ⟨p_l, Jp_m⟩Jp_m).
   Here η_l = h_{N_l}(e_3) = z_3 + Σ_{m≠l} v_m and ξ_l = h_{N_l}(Jp_l) = y_l + Σ_{m≠l} θ_lm w_m, since h_{D_m}(Jp_l) = |⟨Jp_l, p_m⟩| w_m = θ_lm w_m.
4. |D_m|p_l^⊥| = θ_lm a_m (m ≠ l): the projection m_m → p_l^⊥ fixes e_3 and maps p_m to ⟨p_m, Jp_l⟩Jp_l.
5. K|E_3 = N_0 + Σ_m (w_m + s_m) I_{p_m} and K|p_l^⊥ = N_l + α_l I_{e_3} + β_l I_{Jp_l}. With the area rule
   |Q + Σ t_k I_{u_k}| = |Q| + 4Σ t_k h_Q(Ru_k) + 4Σ_{k<k'} t_k t_k' |u_k × u_k'| (paper (arearule)):
   |K|E_3| = ζ_0 + 4Σ_m (w_m + s_m)(y_m + x_m) + 4Σ_{m<k} θ_mk (w_m + s_m)(w_k + s_k) and |K|p_l^⊥| = S_l.
6. Since h_{ΠK}(u) = |K|u^⊥|, and the atoms contribute A_0|⟨u, e_3⟩| + Σ_m A_m|⟨u, Jp_m⟩|:
   h_W(e_3) = |K|E_3| − A_0 − Σ_m 4s_mξ_m = **h_3** (the mixed terms 4θ(s_m w_k + w_m s_k), 4s_m y_m, 4 s_m x_m, 4θ s_m s_k all cancel), and
   h_W(p_l) = S_l − γ_l − Σ_{m≠l} θ_lm (A_m + 4s_mη_m) (using ⟨p_l, Jp_l⟩ = 0, |⟨p_l, Jp_m⟩| = θ_lm).

Each item involves at most three line indices and uses only the incidences listed in §1.6.

### 1.3 Second level and the matching equations

Apply Lemma 1 to K' = ΠK. The data of K' are s'_q = A_0, s'_l = A_l, p'_l = Jp_l, θ' = θ, a'_0 = |G_0|, a'_l = |G_l|,
x'_l = h_{G_0}(J Jp_l) = γ_l, y'_l = h_W(p_l), z'_3 = h_W(e_3), w'_l = h_{G_l}(Jp_l) = 4s_lη_l, v'_l = h_{G_l}(e_3) = δ_l. So

Π²K = W' + 4A_0 J N'_0 + Σ_l 4A_l R_{Jp_l} N'_l + A'_0 I_{e_3} + Σ_l A'_l I_{p_l}, N'_0 = (W + G_0)|E_3, N'_l = (W + Σ_{m≠l} G_m)|m_l

(J Jp_l = −p_l, and (Jp_l)^⊥ = m_l), with A'_0 = a'_0 + 4Σ s'_l x'_l + 4Σ θ s'_l s'_m and A'_l = a'_l + 4s'_q w'_l + 4s'_l v'_l + 4s'_q s'_l.
If Π²K = cK, the generating measures agree (uniqueness), and so do their atoms, their non-atomic parts on each great circle, and their diffuse
parts (Definition `def:decomp`; on m_l no other piece has mass: E meets m_l in ±p_l and m_m meets m_l in ±e_3, both non-atomic there). Hence:

- **(At_0)** A'_0 = c s_q: c s_q = 16s_q²ζ_0 + 4Σ_m A_m γ_m + 4Σ θ A_m A_m' = 16s_q²ζ_0 + 16s_qΣ_m A_m(y_m + x_m) + 4Σ_{m<m'} θ A_m A_m'.
- **(At_l)** A'_l = c s_l: c s_l = 16s_l²ζ_l + 16A_0 s_l η_l + 16 A_l s_l ξ_l + 4A_0A_l.
- **Line on E:** 4A_0 J N'_0 = c C_0, i.e. N'_0 = σ_0 J C_0 with σ_0 = c/(4A_0). **Line on m_l:** N'_l = σ_l R_{Jp_l} D_l, σ_l = c/(4A_l).
- **(L0_l)** line on E read at p_l: h_W(p_l) + h_{G_0}(p_l) = S_l − Σ_{m≠l} θ_lm(A_m + 4s_mη_m) equals σ_0 h_{C_0}(Jp_l) = σ_0 x_l.
- **(Lp_l)** line on m_l read at e_3: h_W(e_3) + Σ_{m≠l} h_{G_m}(e_3) = h_3 + 4Σ_{m≠l} s_mξ_m equals σ_l h_{D_l}(p_l) = σ_l w_l.
- **(Le_l)** line on m_l read at p_l: h_W(p_l) + Σ_{m≠l} 4θ_lm s_mη_m = S_l − Σ_{m≠l} θ_lm A_m − 4s_q(y_l + x_l) equals σ_l h_{D_l}(e_3) = σ_l v_l.
- **(D_0)**, **(D_l)**: W' = cZ read at e_3 and Jp_l. Let M = W + G_0 + Σ_m G_m. In the generating measure of ΠM only the squares of the measures of
  G_0 and G_m are atomic (at e_3 and p_m), and nothing else charges a great circle (pair table), so
  h_{W'}(u) = |M|u^⊥| − |G_0||⟨u, e_3⟩| − Σ_m |G_m||⟨u, p_m⟩|. By the line identities,
  M|E_3 = σ_0 J C_0 + Σ_m 4s_mη_m I_{Jp_m} and M|m_l = σ_l R_{Jp_l} D_l + γ_l I_{p_l} + δ_l I_{e_3}, and the area rule gives
  c z_3 = σ_0²a_0 + 16σ_0Σ_m s_mη_m x_m + 64Σ_{m<m'} θ s_m s_m' η_m η_m' − 16s_q²ζ_0 and
  c y_l = σ_l²a_l + 4σ_l(γ_l w_l + δ_l v_l) + 4γ_lδ_l − 16Σ_{m≠l} θ_lm s_m² ζ_m.
- **(C_l)** c = 4A_0σ_0 = 4A_lσ_l.

Equivalently (this is how I checked it, §1.7): each second-level reading is the corresponding first-level formula of Lemmas 1–2 applied to the
data of K'. For example h_{W'}(e_3) = h'_3 = (|N'_0| − a'_0) + 4Σ w'_m(y'_m + x'_m) + 4Σ θ w'_m w'_m', and with |N'_0| = σ_0²a_0 and
y'_m + x'_m = h_{N'_0}(p_m) = σ_0 x_m this is (D_0).

### 1.4 Positivity and the κ-identities

x_l, y_l, z_3, a_0, a_l, w_l, v_l > 0 (Z is a convex body; C_0, D_l are 2-dimensional), d_0 ≥ |Z|E_3| > 0 and e_l ≥ |Z|p_l^⊥| > 0 (mixed areas are
≥ 0, and Lemma 2.4). With σ_0 = κ_0 + 4H_0, σ_l = κ_l + 4H_l, H_0 = h_K(e_3), H_l = h_K(Jp_l), the line equations become (hand computation, all N):

- from (L0_l), using H_0 = η_l + α_l, 4β_lη_l + 4α_lβ_l = 4β_lH_0 and H_0 − η_m = α_m:
  κ_0 x_l = e_l + 4s_q y_l + 4v_l ξ_l;
- from (Le_l), using H_l = ξ_l + β_l: κ_l v_l = e_l + 4x_l η_l + 4Σ_{m≠l} θ_lm s_m (z_3 + Σ_{k≠l,m} v_k);
- from (Lp_l), removing the terms of h_3 that contain w_l:
  κ_l w_l = d_0 + 4Σ_{m≠l} w_m(y_m + x_m) + 4Σ_{m<m', m,m'≠l} θ w_m w_m' + 4Σ_{m≠l} s_m (y_m + Σ_{k≠m,l} θ_mk w_k).

The right sides are > 0, hence κ_0, κ_l > 0; c > 0 is given. So all unknowns are strictly positive.

### 1.5 Normalization

Type (𝒫_n) and (P2) are invariant under T ∈ GL(3): Π(TK) = |det T| T^{−t}ΠK gives Π²(TK) = |det T| T Π²K, so c becomes |det T|·c. The generating
measure of a type (𝒫_n) body has μ_ℓ non-atomic by definition, so (H) holds automatically (it matters only for bodies written in the form (Pnbody)).

### 1.6 No step uses the value of N

Every step uses only: the bilinearity of ∧; products of at most two components (each carrying at most two line indices); and the incidences
p_l ∈ E, e_3 ∈ m_l, e_3 ∉ E, p_l ∉ m_m (m ≠ l), m_l ≠ m_m, m_l ≠ E, ±p_l ≠ ±p_m. Every reading is a sum over generating summands of terms with at most
three line indices; the matching step is the uniqueness of the decomposition. N enters only as the range of the sums. (The same holds for the
κ-identities, which are termwise cancellations.) For N = 2 the formulas reduce to the (𝒫₃) case.

### 1.7 Computer checks for R1

- `check_algebra_F.py` (θ and masses symbolic, |N'_0|, |N'_l| as extra symbols, exact): for **N = 2..8**, the second-level readings computed as
  first-level formulas on the data of K' coincide with the right sides of (At_0), (At_l), (L0_l), (Lp_l), (Le_l), (D_0), (D_l); the three κ-identities hold;
  every residual is homogeneous for the grading of §3.1. Output: `ALL ALGEBRA CHECKS PASSED`.
- `crosscheck_builder.py`: my residuals = those of the fifth blind pass's builder (`code_blind_E/system_E.py`), symbolically for N = 2, 3, 4
  (14/20/26 residuals in 22/32/43 variables) and at 3 random integer points for N = 5..8: `ALL IDENTICAL`.
- `numerics_R1.py` — **explicit discretized (𝒫_n) bodies, n = 5, 6, 7.** Z: M_Z random segments in generic directions; C_0: M segments in E_3;
  D_l: M segments in m_l; atoms with random masses; N lines at well-separated random angles. ΠK and Π²K are computed by brute force
  (generators 4 g_i × g_j), independently of R1.
  - Level 1 (exact up to rounding): the geometric classification of the generators of ΠK (parallel to e_3 or Jp_l; in E_3; in p_l^⊥; other) agrees
    with the pair table in every run (`pair table agrees: True`; W-generators are ≥ 9.8·10⁻⁶ away from the special sets, tolerance 10⁻⁹). All of
    A_0, A_l, |G_0|, |G_l|, h_{G_0}(p_l), h_{G_l}(e_3), h_{G_l}(Jp_l), h_{G_m}(p_l), |D_m|p_l^⊥| = θ_lm a_m, h_{ΠK}(e_3) = |K|E_3|, h_{ΠK}(p_l) = |K|p_l^⊥| = S_l,
    h_W(e_3) = h_3 and h_W(p_l) agree with Lemmas 1–2 to relative error ≤ 8.7·10⁻¹⁶.
  - Level 2: the atoms A'_0 = (At_0) right side and A'_l = (At_l) right side are exact (relative error ≤ 2.5·10⁻¹⁵). Write G''_0, G''_l, W'' for the sums of
    the non-atomic generators of Π²K lying in E_3, lying in m_l, and the rest. The pre-matching forms of the line
    and diffuse readings (h_{G''_0}(Jp_l) = 4A_0[S_l − Σθ(A_m + 4s_mη_m)], h_{G''_l}(p_l) = 4A_l[h_3 + 4Σ s_mξ_m], h_{G''_l}(e_3) = 4A_l[S_l − ΣθA_m − γ_l],
    |G''_0| = 16A_0²|N'_0|, |G''_l| = 16A_l²|N'_l|, and h_{W''}(e_3), h_{W''}(Jp_l) by the formulas above with |N'_0|, |N'_l|, h_{N'} computed from the pieces
    of ΠK) carry discretization artefacts: polygonal summands make ΠK charge finitely many great circles, which puts O(1/M) extra mass on E_3 and
    m_l. The errors decrease like 1/M (M·error stays constant, so there is no systematic offset):

| n | M = M_Z | level 1 | atoms (lvl 2) | L0 | Lp | Le | \|G''_0\| | \|G''_l\| | D_0 | D_l |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 6 | 4.6e-16 | 5.9e-16 | 4.5e-2 | 1.5e-1 | 1.4e-1 | 8.2e-2 | 2.5e-1 | 5.4e-2 | 4.8e-2 |
| 5 | 12 | 5.7e-16 | 8.3e-16 | 2.3e-2 | 6.8e-2 | 6.4e-2 | 4.1e-2 | 1.2e-1 | 2.7e-2 | 2.3e-2 |
| 5 | 18 | 7.1e-16 | 1.7e-15 | 1.6e-2 | 4.3e-2 | 4.5e-2 | 2.6e-2 | 8.2e-2 | 1.8e-2 | 1.4e-2 |
| 5 | 24 | 6.4e-16 | 2.5e-15 | 1.1e-2 | 2.9e-2 | 2.9e-2 | 2.0e-2 | 5.7e-2 | 1.4e-2 | 1.1e-2 |
| 6 | 6 | 6.9e-16 | 8.8e-16 | 3.5e-2 | 1.3e-1 | 9.8e-2 | 6.0e-2 | 2.0e-1 | 4.6e-2 | 4.3e-2 |
| 6 | 12 | 8.7e-16 | 1.1e-15 | 1.7e-2 | 6.1e-2 | 5.4e-2 | 3.0e-2 | 1.1e-1 | 2.5e-2 | 2.0e-2 |
| 6 | 18 | 5.9e-16 | 1.5e-15 | 1.1e-2 | 4.2e-2 | 3.5e-2 | 1.8e-2 | 7.4e-2 | 1.6e-2 | 1.3e-2 |
| 7 | 6 | 6.6e-16 | 7.3e-16 | 3.3e-2 | 1.6e-1 | 1.7e-1 | 4.9e-2 | 2.8e-1 | 4.1e-2 | 3.9e-2 |
| 7 | 10 | 7.9e-16 | 2.3e-15 | 1.9e-2 | 1.0e-1 | 7.2e-2 | 3.1e-2 | 1.6e-1 | 2.5e-2 | 2.4e-2 |

  (Maximum relative error over l and over two random bodies per row; for n = 5 the column L0 gives M·error ≈ 0.27, 0.28, 0.28, 0.26.) The main
  term of the E_3 line reading, 4A_0 h_{(W+G_0)|E_3}(p_l) computed from the generators of W and G_0, equals 4A_0[S_l − Σθ(A_m + 4s_mη_m)] to relative
  error ≤ 7.3·10⁻¹⁶ in every run.

**Verdict R1: proved** for every N ≥ 2 (extra hypothesis (H), automatic for type (𝒫_n)).

---

## 2. R2 — (𝒫₅) with free configuration (proved)

**System.** N = 4: the 26 residuals of §0, as integer polynomials in 43 variables: κ_0, κ_1..κ_4, a_0, d_0, z_3, x_l, y_l, a_l, e_l, w_l, v_l (l = 1..4),
the six t_lm and the five masses s_q, s_1..s_4. No grading or normalization is used for R2.

**Why free θ is legitimate.** The certificate is an identity Σ_r λ_r P_r = Q in the polynomial ring ℤ[κ, a, …, s, t]. Substituting t_lm = θ_lm(p) for an actual
configuration is a ring homomorphism, so the identity holds at every point, in particular at the data of a hypothetical solution body, where all P_r
vanish. The constraints that real θ's satisfy (0 < θ ≤ 1, Ptolemy's relation for four lines, …) are never used. So allowing all positive t only
enlarges the set on which nonexistence is proved.

**Conclusion from the identity.** At a positive solution of R1 (all 43 coordinates > 0) the left side is 0, while Q, a nonzero polynomial with
nonnegative coefficients, is > 0. So the (𝒫₅) system has no positive solution, whatever the θ's and masses.

**Verification** (`verify_P5_free.py`; exact integer arithmetic; variables and equations matched by name; all coefficients are integers, all exponents
are nonnegative):

```
multiplier terms: 2701; equations with nonzero multiplier: 25 of 26
unused equations: ['D0']
Q: 2208 monomials; min coefficient 20; max coefficient 30720; negative coefficients: 0
Q total degrees: {8: 80, 9: 344, 10: 704, 11: 684, 12: 396}
Q multidegrees (Lambda, T, rho_1..rho_4): {(8, 2, -1, -1, -1, -1): 2208}
multiplier sign counts per family (pos, neg): {'C': [264, 240], 'At0': [32, 13], 'At': [92, 52], 'L0': [252, 400], 'Lp': [280, 568], 'Le': [372, 120], 'D': [0, 16]}
residuals multi-homogeneous: True
identity re-checked at 4 random integer points with the independent builder: True
R2 CERTIFICATE VERIFIED
```

**Controls** (`controls_P5_free.py`): changing one multiplier coefficient by ±1 is rejected in 19 of 20 trials (the remaining perturbation is again a
valid certificate); dropping any one of the 25 used multipliers is rejected 25/25 times; perturbing the residuals (t_12 → t_12 + 1) breaks the
identity; on the prism family (Z = D_l = 0, κ_0 = 0; paper Remark `rem:prismsystem`) all 26 residuals and Q vanish at 5 exact rational points.

**Verdict R2: proved.**

---

## 3. R3 — every n (proved for every N ≥ 2)

### 3.1 Grading and normalization to masses 1 (derived)

Give the variables weights in ℤ^{2+N}, written (Λ, T; ρ_1..ρ_N):

| weight | variables |
|---|---|
| (0, 1; 0) | s_q, z_3, v_l, κ_0 |
| (1, 0; −e_l) | s_l, w_l |
| (1, 0; +e_l) | κ_l, x_l, y_l |
| (2, 0; 0) | a_0, d_0 |
| (1, 1; −e_l) | a_l |
| (1, 1; +e_l) | e_l |
| (0, 0; e_l + e_m) | t_lm |

Then A_0, ζ_0, h_3, δ_l: (2,0;0); A_l: (1,1;−e_l); H_0, σ_0, η_l, α_l: (0,1;0); H_l, σ_l, ξ_l, β_l: (1,0;e_l); ζ_l, S_l, γ_l: (1,1;e_l). For instance
θ_lm s_l s_m: (0,0;e_l+e_m) + (1,0;−e_l) + (1,0;−e_m) = (2,0;0), θ_lm a_m: (1,1;e_l), θ_lm s_m η_m: (1,1;e_l), θ_lm s_m² ζ_m: (3,1;e_l). Term by term,
every residual is homogeneous, with weights

C_l (2,1;0), At_0 (2,2;0), At_l (3,1;−e_l), L0_l (1,1;e_l), Lp_l (2,0;0), Le_l (1,1;e_l), D_0 (2,2;0), D_l (3,1;e_l).

(This is checked exactly for N = 2..8 in `check_algebra_F.py`, and the term shapes do not depend on N.) Hence the torus action
u ↦ Λ^{λ_u} T^{τ_u} Π ρ_l^{r_{u,l}} u multiplies each residual by a monomial in (Λ, T, ρ), and maps positive solutions to positive solutions. With
Λ = 1, T = 1/s_q, ρ_l = s_l, a positive solution goes to one with **s_q = s_l = 1** and t'_lm = s_l s_m θ_lm > 0 (all other variables stay positive). Since the
t's are free positive variables (§2), it suffices to exclude positive solutions of the masses-1 system with free t. (For N = 3, 4 this is the
paper's Lemma `lem:rescale` combined with the bigrading of diag(α, α, t).)

### 3.2 The orbit format and its convention

`cert_uniform.json` lists 143 representatives (equation, exponent vector over the 49 variables of N = 5 (masses are not variables), integer coefficient):
C 23, At_0 8, At 17, L0 36, Lp 25, Le 27, D_0 3, D 4 (signs (+,−): C 10/13, At_0 7/1, At 4/13, L0 13/23, Lp 0/25, Le 22/5, D_0 0/3, D 0/4); |coefficient|
≤ 1920; monomial degree ≤ 3; only the indices 1, 2, 3 occur; each representative involves at most 3 distinct indices (equation index together with the
monomial's indices); no two representatives lie in the same orbit (`inspect_uniform.py`).

Expansion (`uniform.py`): a representative (r_0, μ_0, c) with index set J_0 stands for the S_N-orbit {(φr_0, φμ_0) : φ : J_0 → {1..N} injective}. The
**working convention gives each distinct orbit element the coefficient c**. The other reading (c for every φ, i.e. c times the stabilizer order) fails:

```
N=2 distinct: Q 481 monomials, min 8, negatives 0     | all-maps: min -6144,  negatives 53
N=3 distinct: Q 2040 monomials, min 8, negatives 0    | all-maps: min -12288, negatives 384
N=4 distinct: Q 6634 monomials, min 8, negatives 0    | all-maps: min -12288, negatives 1473
N=5 distinct: Q 17833 monomials, min 8, negatives 0   | all-maps: min -12288, negatives 4175
```

### 3.3 Direct verification N = 2..8 (`verify_uniform.py`, exact)

```
N=2: 19 variables, 14 residuals, 257 multiplier terms; Q: 481 monomials, coefficients in [8, 10240], negative: 0, total degrees {2: 12, 3: 134, 4: 268, 5: 64, 6: 3}
N=3: 28 variables, 20 residuals, 623 multiplier terms; Q: 2040 monomials, coefficients in [8, 11264], negative: 0, total degrees {2: 27, 3: 433, 4: 1169, 5: 384, 6: 27}
N=4: 38 variables, 26 residuals, 1204 multiplier terms; Q: 6634 monomials, coefficients in [8, 12288], negative: 0, total degrees {2: 56, 3: 1178, 4: 3858, 5: 1452, 6: 90}
N=5: 49 variables, 32 residuals, 2042 multiplier terms; Q: 17833 monomials, coefficients in [8, 12288], negative: 0, total degrees {2: 105, 3: 2771, 4: 10537, 5: 4210, 6: 210}
N=6: 61 variables, 38 residuals, 3179 multiplier terms; Q: 41661 monomials, coefficients in [8, 12288], negative: 0, total degrees {2: 180, 3: 5797, 4: 25079, 5: 10200, 6: 405}
N=7: 74 variables, 44 residuals, 4657 multiplier terms; Q: 87496 monomials, coefficients in [8, 12288], negative: 0, total degrees {2: 287, 3: 11054, 4: 53748, 5: 21714, 6: 693}
N=8: 88 variables, 50 residuals, 6518 multiplier terms; Q: 169105 monomials, coefficients in [8, 12288], negative: 0, total degrees {2: 432, 3: 19583, 4: 106054, 5: 41944, 6: 1092}
```

The polynomials P^(N) are from my builder (`polysys.py`, masses = 1), which agrees with the fifth blind pass's builder (§1.7).

### 3.4 Proof for all N

Notation: for a monomial M, I(M) is the set of line indices of its variables (masses = 1, so only κ_l, x_l, y_l, a_l, e_l, w_l, v_l, t_lm carry indices);
I(r) = {l} for C_l, At_l, L0_l, Lp_l, Le_l, D_l and I(r) = ∅ for At_0, D_0. Let 𝒪_N be the set of orbit elements (r, μ) with coefficients c(r, μ). Then
Q^(N) = Σ_{(r,μ)∈𝒪_N} c(r,μ) μ P^(N)_r. S_N acts on indices, P^(N)_{πr} = π P^(N)_r (the formulas are symmetric and t_lm = t_ml), and λ^(N)_{πr} = π λ^(N)_r
(orbit sums), so Q^(N) is S_N-invariant.

**(a) Bounded number of indices.** Index patterns of the monomials of the derived quantities (masses = 1): A_0 ⊂ {l, m}; A_l ⊂ {l}; σ_0, η_l ⊂ {m};
σ_l, ζ_l, ξ_l, β_l, δ_l ⊂ {l, m}; α_l, γ_l ⊂ {l}; S_l ⊂ {l, m, k} (from β_lη_l); h_3 ⊂ {m, k}. Multiplying out the residual formulas gives, for every N, at most

| family | C | At_0 | At | L0 | Lp | Le | D_0 | D |
|---|---|---|---|---|---|---|---|---|
| indices in a residual monomial (from the formulas; measured at N = 8) | 3 (3) | 3 (3) | 3 (3) | 3 (2) | 2 (2) | 3 (3) | 4 (4) | 3 (3) |
| indices in a multiplier monomial (from the representatives, any N) | 3 | 2 | 2 | 3 | 3 | 3 | 2 | 1 |
| sum | 6 | 5 | 5 | 6 | 5 | 6 | 6 | 4 |

(In L0 the 3-index monomials t_lm v_k of S_l and of Σθ_lm·4η_m cancel; D_0 reaches 4 through θ_mm' η_m η_m'.) A monomial of λ_rP_r has index set inside
I(multiplier monomial) ∪ I(residual monomial), so **every monomial of Q^(N) has at most 6 indices, for every N** (attained for N ≥ 6). Multiplier
monomials have the same index count as their representative, because orbit maps are injective.

**(b) Locality and deletion.** After expanding the derived quantities, every summation index occurs as the index of a variable in every summand,
even with masses = 1: Σx_l and Σt_lm (A_0); Σv_m (σ_0, η_l); Σt_lm(w_m + 1) (σ_l); Σt_lm a_m (ζ_l); Σt_lm w_m (ξ_l); Σt_lm (β_l); Σw_m(y_m + x_m), Σt w w
(h_3); and the outer sums ΣA_m(y_m + x_m), Σt A A (At_0), Σt_lm(A_m + 4η_m) (L0), Σξ_m (Lp), Σt_lm A_m (Le), Ση_m x_m, Σt η η (D_0), Σt_lm ζ_m (D_l). Only the
equation index may be missing from a monomial (e.g. A_0σ_0 inside C_l). The constraints among summation indices (m ≠ l, m < m′, …) do not involve N.
Hence for a monomial m and an equation r, [m]P^(N)_r depends only on the relative position of I(m) ∪ I(r), not on N. In particular, **setting all
variables with index N to 0 maps P^(N)_r to P^(N−1)_r** when N ∉ I(r) (statement (b)). The same holds for λ^(N)_r with N ∉ I(r): the orbit elements
(r, μ) with N ∈ I(μ) are deleted, and the remaining ones are exactly those of 𝒪_{N−1}. Computer check: true for residuals and multipliers, N = 3..8.

**(c) Affine law.** Fix M with |I(M)| = k and N ≥ max(k, 2). A pair (r, μ) contributes c(r,μ)[M/μ]P^(N)_r only if μ | M, so I(μ) ⊂ I(M), and the only
index of (r, μ) that can lie outside I(M) is the equation index.
- Pairs with I(r) ⊂ I(M) are orbit elements inside the fixed set I(M), the same for all such N, and their residual coefficients do not depend on N by
  (b). Their total is a constant A'_M.
- Pairs with I(r) = {l}, l ∉ I(M): for any two such l, l′ the transposition (l l′) fixes M and μ, maps the pairs for l bijectively onto those for l′, and
  preserves c and the residual coefficient (equivariance). So all N − k fresh indices contribute the same amount B_M. By (b) applied to
  I(M) ∪ {l}, B_M does not depend on N.

Hence **[M]Q^(N) = A'_M + (N − k) B_M for all N ≥ max(k, 2).**

**(d) Finite checks.** By S_N-invariance it suffices to take I(M) = {1, …, k}, k ≤ 6. With N_1 = max(k, 2):
[M]Q^(N) = [M]Q^(N_1) + (N − N_1)([M]Q^(N_1+1) − [M]Q^(N_1)). So Q^(N) has nonnegative coefficients for **all** N ≥ 2 iff every such M satisfies
[M]Q^(N_1) ≥ 0 and [M]Q^(N_1+1) ≥ [M]Q^(N_1). Since N_1 + 1 ≤ 7, **Q^(2), …, Q^(7) suffice.** Result:

```
k=0: 3 monomials;    value at N=2 positive for 3;    B=0 for 3
k=1: 73 monomials;   value at N=2 positive for 73;   B=0 for 73
k=2: 332 monomials;  value at N=2 positive for 332;  B=0 for 332
k=3: 822 monomials;  value at N=3 positive for 822;  B=0 for 822
k=4: 1059 monomials; value at N=4 positive for 1059; B=0 for 1059
k=5: 630 monomials;  value at N=5 positive for 630;  B=0 for 630
k=6: 135 monomials;  value at N=6 positive for 135;  B=0 for 135
min A (value at N1) = 8, min B = 0, violations: 0
all monomials with I(M) in {1..6}: 41661; [M]Q7 - [M]Q6 < 0 for 0
affine prediction [M]Q8 = 2[M]Q7 - [M]Q6 on 41661 monomials with I(M) in {1..6}: 0 mismatches
affine law in N on all patterns (N = k, 6, 7, 8): 3054 tested, 0 violations
```

So B_M = 0 for every pattern: **every coefficient of Q^(N) equals its value at N = max(k, 2), and each nonzero one is in [8, 12288].** The three index-free
monomials keep their positive coefficients, so Q^(N) ≠ 0 for every N. As a consistency check, the number of monomials is
Σ_{k=0}^{6} C(N, k)·n_k with n = (3, 73, 332, 822, 1059, 630, 135), which gives 481, 2040, 6634, 17833, 41661, 87496, 169105 for N = 2..8, exactly as computed.
The S_N-invariance of Q^(N) and the equivariance of P and λ were also checked with random permutations for N = 3..8.

### 3.5 What is proved and what is computed

- **Proved by hand, for every N:** the grading and the reduction to masses 1 (§3.1); the index bound ≤ 6 (a); locality and deletion (b); equivariance;
  the affine law (c); the reduction of all N to Q^(2), …, Q^(7) (d).
- **Computed exactly:** Q^(N) for N = 2..8 (all coefficients ≥ 0, nonzero); the pattern values A_M, B_M from N ≤ 7; consistency checks of deletion,
  equivariance and the affine law at N = 8.
- **Statement proved:** for every N ≥ 2, Q^(N) = Σ_r λ^(N)_r P^(N)_r is a nonzero polynomial with nonnegative integer coefficients in the variables κ_0, κ_l,
  a_0, d_0, z_3, x_l, y_l, a_l, e_l, w_l, v_l, t_lm. Hence the masses-1 system with free positive t has no positive solution, and by §3.1 neither has the system
  with arbitrary positive masses and θ's.

My index bound and finite range agree with the summary I had seen (≤ 4 indices per residual monomial; ≤ 6 per monomial of Q). I use
N_1 = max(k, 2) instead of N_1 = 7, so my finite range is N ≤ 7, with N = 8 only as a check.

**Verdict R3: proved** for every N ≥ 2. The only extra condition is the orbit convention of §3.2.

---

## 4. R4 — Lemma M and its consequence (proved; scope)

**Lemma M.** For every n ≥ 3, no convex body K ⊂ ℝ³ of type (𝒫_n) satisfies Π²K = cK for any c > 0.

*Proof.* Normalize by a linear map (§1.5; (H) holds). By R1 the data and κ's form a positive solution of the κ-form with t_lm = θ_lm and positive masses.
By §3.1 (Λ = 1, T = 1/s_q, ρ_l = s_l) this gives a positive solution of the masses-1 system with t'_lm = s_l s_m θ_lm > 0. There all P^(N)_r vanish, so Q^(N) = 0.
But by R3, Q^(N) is a nonzero polynomial with nonnegative coefficients evaluated at a point with all coordinates positive, so Q^(N) > 0. Contradiction.
(For n = 5, R2 gives a second proof without the grading.) ∎

**Consequence.** Let K ⊂ ℝ³ satisfy ΠK = TK for some T ∈ GL(3), with a generating measure that has finitely many atoms (K is a zonoid). By the
paper's Theorem `thm:structure`, K is (i) strictly convex, or (ii) a linear image of a prism C × [−1, 1], or (iii) μ_d ≠ 0 with one atom, or of type
(𝒞_n), n ≥ 2, or of type (𝒫_n), n ≥ 3. In case (iii) the (𝒫_n) configuration satisfies Definition `def:Pn` (L_c(μ) = R(μ) is the set of n circles, and μ_ℓ is
non-atomic and charges each of them). By Proposition `prop:FPP2`, ΠK = TK implies Π²K = cK with c = |ΠK|/|K|. Corollary `cor:Cn` (and Theorem B for one atom)
excludes the first two configurations of (iii), and Lemma M excludes (𝒫_n). **So K is strictly convex or a linear image of a prism.**

**Exact scope.**
1. ℝ³ only; solutions of (FP) and (P2) are zonoids automatically.
2. The classification "strictly convex or linear image of a prism" is proved for **ΠK = TK with finitely many atoms**. Theorem `thm:structure` (and so
   the reduction to the listed configurations) uses (FP), through Lemma `lem:linear`.
3. For **Π²K = cK alone** only exclusions follow: no body of type (𝒫_n), n ≥ 3 (Lemma M), of type (𝒞_n), n ≥ 2, or with one atom as in Theorem B,
   satisfies (P2). (P2)-solutions in other configurations are not classified.
4. Generating measures with **infinitely many atoms** are not covered.
5. The **strictly convex** solutions are not classified (ellipsoids are expected; open).
6. The (𝒫_n)-exclusion uses only necessary conditions (readings at e_3, p_l, Jp_l). The θ's are treated as free positive variables, no realizability
   constraint is used, and the masses are normalized to 1 by the grading.
7. The exclusion is computer-assisted: exact integer identities for N ≤ 8, plus the pattern checks for N ≤ 7. The extension to all N is the hand proof
   of §3.4.
8. Remark (§ Differences 4): since the diffuse multipliers are ≤ 0, the exclusion also holds with (D_0), (D_l) weakened to h_{W'} ≤ c h_Z in the
   directions e_3, Jp_l.
9. R4 relies on the paper's Theorem `thm:structure`, Proposition `prop:FPP2`, Corollary `cor:Cn` and Theorem B as verified in earlier passes. I
   re-read them for this pass but did not re-verify them.

**Verdict R4: proved** within this scope.

---

## 5. Files and reproduction

All in `code_blind_F/`; run as `OMP_NUM_THREADS=2 nice -n 10 timeout … python3 <script>`. Logs and JSON outputs are < 20 kB each.

| file | content |
|---|---|
| `polysys.py` | my builder of the κ-form residuals for any N (masses as variables or = 1; t_lm variables) |
| `grading.py` | the ℤ^{2+N} weights and the homogeneity test |
| `crosscheck_builder.py` / `.log` | comparison with the fifth blind pass's builder, N = 2..8 |
| `check_algebra_F.py` / `.log` | R1 algebra: second level = first level on ΠK, κ-identities, homogeneity, N = 2..8 |
| `numerics_R1.py` / `.log` / `.json`, `numerics_R1_large.log` / `.json` | R1 numerics on discretized (𝒫_n) bodies, n = 5, 6, 7 |
| `verify_P5_free.py` / `.log` | R2 certificate check (exact) |
| `controls_P5_free.py` / `.log` | R2 negative controls and prism family |
| `inspect_uniform.py` / `.log` | R3 format of `cert_uniform.json` |
| `uniform.py`, `uniform_convention.log` | R3 orbit expansion; convention test |
| `verify_uniform.py` / `.log` | R3 direct checks N = 2..8, index bounds, deletion, symmetry, affine pattern checks |

Commands: `python3 crosscheck_builder.py`; `python3 check_algebra_F.py 8`; `python3 numerics_R1.py` and `python3 numerics_R1.py 4,24,24 5,18,18`;
`python3 verify_P5_free.py`; `python3 controls_P5_free.py`; `python3 inspect_uniform.py`; `python3 uniform.py`; `python3 verify_uniform.py 8`
(about 17 s). Total run time is under two minutes.
