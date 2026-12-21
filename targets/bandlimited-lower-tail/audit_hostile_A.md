Curated by Paata Ivanisvili

# bandlimited-lower-tail — Hostile audit of Constructor A

Role: hostile auditor (`targets/ROLES.md`). Audited file: `targets/bandlimited-lower-tail/constructor_A.md`
(988 lines), md5 at start of audit: `ca16b0caf681c4bde748f19167ca8fac`. Code audited: `targets/bandlimited-lower-tail/code_A/`.
Own code: `targets/bandlimited-lower-tail/code_audit_A/`. Third-party papers were downloaded to /tmp only.

**VERDICT: VALID WITH FIXES**

- The mathematics checks out: Theorem 3(a), (a′), (b), (c), Proposition I, and Corollaries 12.2 and 12.3 are correct as
  stated. No gap was found in any proof.
- The four required fixes concern scope and credit only:
  - F1: what [BMW, §2.1.3] actually leaves open;
  - F2: what [SW] and [BW18] already state for V = 0;
  - F3: the N092 sentence;
  - F4: the closest related work (Muirhead–Wigman, sign-balance, 2026), which is not cited.
- Literature: NEW AS FAR AS WE CAN TELL for the lower tail (§5).
- Numerics: reproduced (§6).

---

## 1. Per-claim table

"Verified" means I checked the argument line by line against the cited sources (quoted in §4).

| Claim | Constructor's tag | Audit finding | Status |
|---|---|---|---|
| C1 Lemma W (band and window kernels at scale 1/T, any V) | proved | The quotation of [Hö68, Theorem 5.1] is exact (clean scan, journal p. 215). Its hypotheses (p. 193: elliptic, C^∞ coefficients, formally positive) hold for P_V = −Δ_g + V + C_V. The diagonal remainder O(T^{m−1}) is uniform on M by (5.3). For V ≠ 0 this rests on pages I opened, not on memory (§4.1). Step 0 and parts (a), (b) are correct. The window estimate holds for **every** η → ∞, η = o(T), with relative error O(1/η + η/T). V enters only the remainder. | VERIFIED |
| Lemma D, Corollary W′, Lemma L | proved | Correct; uniform over x ∈ M by compactness of the finite atlas. | VERIFIED |
| C2 Lemma E, Lemma PP | proved | The constants in Evans' interior estimates depend only on the ellipticity constant and the C^{k+1} norms of the coefficients, which are uniform over the rescaled family. The index chain and the Sobolev threshold 2K > m/2 + 2 are right. C_PP is independent of R and of T. | VERIFIED |
| C3 Lemma CL | proved | Tightness in C¹ from second-moment C² bounds; identification of the limit by finite-dimensional distributions; no derivative local Weyl law needed. | VERIFIED |
| §5 cells; Lemmas 6.1–6.4; M1–M3 | proved | Disjointness, coverage and volume bounds are right; persistence in charts is right; the contradiction argument in M3 runs over arbitrary sequences T_k → ∞ (for windows, η(T_k) → ∞ along them). | VERIFIED |
| C4 Theorem 3(a) | proved | §8: the quantifier order is correct; reverse Markov plus Borell–Sudakov–Tsirelson isoperimetry in ℝ^{D_T}. | VERIFIED |
| C5 Theorem 3(a′) | proved | c = t²/8 does not depend on η; η enters only through T_0 (via Lemma W(b) and Lemma CL). | VERIFIED |
| C6 Theorem 3(b) (α = 0 optimality) | proved | The Gaussian correlation inequality is applied in ℝ^{D−1} to closed convex symmetric sets. φ_0 > 0 is in the band (α = 0 includes all λ_j ≤ T², negative ones too). The shift cost is right. | VERIFIED |
| C7 Theorem 3(c) (levels) | proved | ν_α(ℓ) finite via components ≤ critical points; the deterministic shift ℓ(1 − σ̃) is absorbed in the persistence margin. | VERIFIED |
| C8 Proposition I; constant of [SW, (1.4)] | proved | The tameness check against [NS16, §1.4, Theorem 3] is right (mixed C^{2,2} bounds follow from the diagonal ones by Cauchy–Schwarz). 𝔫 ≡ ν_α. β_{m,α}ω_m(2π)^{−m} = ν_α is correct ([SW, §4.1]: Σ_H c_{C;F}(H) = β_{n,α}ω_n(2π)^{−n}; m = 1 check). **Credit:** for V = 0 the statement is in print: in mean on any compact M in [BW18, (1.6)], and in probability in [SW, (1.4)] on (S^n, g), both attributed to Nazarov–Sodin. See F2. | VERIFIED; credit fix F2 |
| C9 Corollary 12.2 (BMW) | proved | The misprint reading of [BMW, Definition 1.7] (𝒩(Φ_L) for the printed 𝒩(F; R)) is right. The hypotheses of [BMW, Theorem 1.8] must be, and are, checked for the normalized Φ_T = f_T/s_T: (2.3) of [BMW] is unnormalized, but counts do not see the factor (§4.7). Every hypothesis holds. **But** "settles the question left open in [BMW, §2.1.3]" overstates: BMW's "not known" sentence is about the *limit field* F ([BMW, Definition 1.4]). Their belief covers both F and {Φ_T}, and only the {Φ_T} half is proved here. | VERIFIED; scope fix F1 |
| C10 Corollary 12.3 (N092, windows) | proved | Mehler–Heine with derivatives via Q_n(z²) is right; so are the tameness of spherical harmonics, λ = T², area 4π and a = 4πν_1. **Credit:** the identification a = 4πν_1 is already in print ([BW18, (1.2)]; [SW, end of §2.1]), so it is not new. | VERIFIED; credit fix F2 |
| C11 bounded windows not reached | failed | Correct as a limitation. Minor wording issue (R4). | ACCEPTED |
| C12 optimality for α > 0 and windows not obtained | failed | Correct as a limitation. | ACCEPTED |
| C13 literature: NEW AS FAR AS WE CAN TELL | — | Confirmed by independent searches (§5). For V = 0 the law of large numbers and the constant are in print (F2). The closest related work, which applies Gaussian isoperimetry to window ensembles on closed manifolds for a different functional, is not cited (F4). | ACCEPTED with F2, F4 |
| C14 numerics | numerical | Constructor's code rerun: byte-identical output. Independent checks on S², T² and S² with V ≠ 0 agree, with negative controls (§6). | REPRODUCED |
| Lemma 12.1 (domains vs components; BMW count) | proved | Regular value for T ≥ T_*; N + 1 − b_1(M;𝔽_2) ≤ 𝒩 ≤ N + 1; BMW's c_NS = ν_α. | VERIFIED |
| §16 N095 item text | — | Mathematically right. Needs F1 (BMW scope) and F2 (credit for V = 0 and for the constant). My version is in §7. | FIX |
| §16 N092 sentence | — | "windows wider than single clusters" and "already implicit in [SW19, (1.4)]" are inaccurate (F3). | FIX |

---

## 2. Required fixes

Each fix is a minor scope, credit or wording change; no proof changes.

**F1 (scope of the BMW consequence; C9, §2, §12.2, §13, §16).** [BMW, §2.1.3] reads, in full (arXiv:1901.09000v1, p. 13):
"For the limit random field F, it is not known whether the percolation probability P is positive, nor, in light of the
fact that the covariance function r_F of F decays too slowly, whether the nodal lower concentration property (1.11)
holds. We believe that the nodal lower concentration property should hold for both F and {Φ_T}_T for all α ∈ [0, 1], in
all dimensions d ≥ 2, ...". Here (1.11) is [BMW, Definition 1.4], a property of a stationary field on ℝ^d. The constructor's quotation
drops the subject "For the limit random field F", and the file then claims to settle the open question. It proves
[BMW, Definition 1.7] for the ensembles {Φ_T} (α ∈ [0,1), and windows with η → ∞), i.e. half of BMW's belief. It says
nothing about (1.11) for F_α. Replacements:
- §2, the quotation of [BMW, §2.1.3]: replace it by the full quotation above, followed by: "Here (1.11) is the property
  of a stationary field on ℝ^d ([BMW, Definition 1.4]); for ensembles the corresponding property is [BMW, Definition 1.7]."
- C9, last sentence: replace "This settles the question left open in [BMW, §2.1.3] for these ensembles (windows only for
  η → ∞)." by "This proves, for these ensembles (windows only for η → ∞), the half of the belief stated in
  [BMW, §2.1.3] that concerns {Φ_T}. The half that concerns the limit field F_α ([BMW, Definition 1.4]), the case that
  [BMW] state to be unknown, is not addressed."
- §13, Findings, first bullet: replace "state that nodal lower concentration is not known for the band-limited
  ensembles, and conjecture it." by "state that the nodal lower concentration property (1.11) is not known for the limit
  field F of the band-limited ensembles, and conjecture it for both F and the ensembles {Φ_T}."
- §16, novelty paragraph: use the credit text of §7 below.

**F2 (what is already in print: [SW], [BW18]; C8, C10, §1.4 Proposition I, §12.3, §16).**
- [SW]'s setting is the sphere S^n with an arbitrary smooth metric g ([SW, §1.1]: "Let M = (S^n, g) denote the n-sphere
  with a smooth Riemannian metric g"), with V = 0. The windows are η → ∞, η = o(T) in [SW, (1.3)], and §2.1 adds "in fact,
  that η(T) = T^β for some 0 < β < 1/2". (1.4) is an in-probability statement attributed to Nazarov and Sodin.
- [BW18, §1.2, (1.6)] states, for any compact Riemannian n-manifold, V = 0, α ∈ [0, 1] (windows with η → ∞, η = o(T)),
  that E|N_Ω(f)/T^n − c(n, α)Vol_n(M)| → 0, attributed to Nazarov–Sodin. Its footnote 1 notes the different
  normalization from [SW], and [BMW, (1.17)] repeats the statement.
- [BW18, (1.2)] states E|N(f_l)/l² − 4πc(2,1)| → 0 for random spherical harmonics, with c(2,1) the constant of the
  planar monochromatic wave, i.e. a = 4πν_1.
- So, for V = 0, Proposition I and the identification a = 4πν_1 are in print as statements resting on [NS16, Theorem 3],
  and the constructor's statement "New here are the exponential lower tail and the explicit identification of the
  constant with the constant a of NS09" is inaccurate.

Replacements:
- §12.3, the paragraph "*What is already in print here.*" (lines 690–693): replace it by:
  "*What is already in print here.* For V = 0 the law of large numbers is in print. In probability it is
  [SW, (1.4)] (setting of [SW]: the sphere S^n with any smooth metric, windows with η → ∞, η = o(T), and η = T^β,
  0 < β < 1/2, in [SW, §2.1]). In mean it is [BW18, (1.6)] (any compact (M, g), bands and windows), repeated as
  [BMW, (1.17)]. Both are attributed to Nazarov and Sodin, resting on [NS16, Theorem 3] and a local Weyl law with
  derivatives. The identification of the constant with a is [BW18, (1.2)] (see also [SW, end of §2.1], Mehler–Heine).
  New here are the exponential lower tail and, for V ≠ 0, the law of large numbers. Proposition I also gives it with
  only the zeroth-order local Weyl law, for every window width η → ∞, η = o(T)."
- §1.4, sentence after Proposition I (line 107): replace "which is [SW, (1.4)] with β_{m,α}ω_m(2π)^{−m} = ν_α." by
  "which for V = 0 is [SW, (1.4)] (stated there on (S^n, g)) with β_{m,α}ω_m(2π)^{−m} = ν_α; for V = 0 the convergence in
  mean is stated in [BW18, (1.6)]."
- C10, tag: replace "(identification a = 4πν_1 via NS16 Theorem 3 for spherical harmonics, §12)" by
  "(identification a = 4πν_1 via NS16 Theorem 3 for spherical harmonics, §12; this identification is also stated in
  [BW18, (1.2)])".

**F3 (the N092 "Our progress" sentence, §16).** Two inaccuracies.
- "for windows wider than single clusters": the result needs η → ∞. A window of bounded width containing several
  clusters is wider than a single cluster but is not covered.
- "the convergence in probability was already implicit in \cite[(1.4)]{SW19}": for V = 0 it is stated there, explicitly
  (on (S², g)); and the convergence in mean is stated in [BW18, (1.6)].

The N092 sheet's reading (i) is about clusters (bounded windows), which remain open, so the sentence must say that the
result is the growing-window reading. My replacement sentence is in §7.
- Also, the instruction "Add `SW19` … to the N092 bibliography" is void: the current N092 sheet already has `SW19` and
  `BW18` (with full data). There the BMW paper is keyed `BMW21`, and `MW26` is the *sign-balance* paper, whereas on N095
  `MW26` is the giant-component paper. The sentence in §7 uses the N092 keys.

**F4 (closest related work missing from the credit; §13, §16).** The constructor cites neither of the following.
- S. Muirhead, I. Wigman, *Sign-balance of random Laplace eigenfunctions*, arXiv:2604.22567v2 (May 2026).
  - Theorem 1.6 proves, for the window ensembles f_{T,η} (V = 0) on every closed manifold with η ∈ [C, T] (and on S^d
    with η ∈ [1, T]), exponential concentration of the volume bias of excursion sets in geodesic balls.
  - Their §2.3 says that "The proof of Theorem 1.6 appeals to Lévy's concentration of measure principle and the Gaussian
    isoperimetric inequality. It is inspired by the proof of the exponential concentration of the nodal domain count
    for random spherical harmonics [NS09]".
  - Their Proposition 3.1(i), K_{T,η}(x, x) = 1 + O(1/η) uniformly for η ∈ [C, T], is the diagonal case of
    Corollary W′ for V = 0.
  - So Gaussian isoperimetry in coefficient space has already been run for band-limited waves on general closed manifolds,
    for a different functional; the count needs the stable-component machinery of §§5–8, which that paper does not use.
- [EGK26, §1.4.2] (S. Eswarathasan, A. Greenleaf, B. Keeler, Forum Math. 2026; arXiv:2411.10401) calls exponential
  concentration of nodal domain counts beyond S² and the torus "an interesting question for further research".

Replacements:
- §13, Findings: add the bullet "Closest related work: [MW26b, Theorem 1.6 and §2.3] use Gaussian isoperimetry for window
  ensembles (V = 0, η ∈ [C, T]) on every closed manifold, for the volume bias of excursion sets in balls, not for the
  component count; [MW26b, Proposition 3.1(i)] is the diagonal case of Corollary W′ for V = 0. [EGK26, §1.4.2] list
  exponential concentration of nodal counts beyond S² and the torus as open."
- §16, novelty paragraph: use the credit text of §7, which includes both.

---

## 3. Optional remarks

**R1 (Hörmander: Theorem 4.4 versus Theorem 5.1).** [SW, §2.1], [CH15, §1.2] and [CH18, (4)–(5)] cite [Hö68, Theorem 4.4],
which is stated for first-order pseudo-differential operators (for V = 0 it applies to (−Δ_g)^{1/2}). The constructor
uses Theorem 5.1 (differential operators of order m, derived in [Hö68] from Theorem 4.4 via Seeley's P^{1/m}). That is
the right statement for P_V = −Δ_g + V + C_V and avoids the square root. No change needed; a footnote could say so.

**R2 (reason for dropping β < 1/2; §1.4 Remark (2)).** The constructor writes that the restriction η = T^β, β < 1/2,
"is not needed here, because only the zeroth-order kernel enters". The restriction in [SW] serves only to absorb the
term O(η²T^{n−2}) of [SW, (2.2)] into O(T^{n−1}), as in [SW, (2.3)]. For a local limit the relative error
O(1/η + η/T) → 0 suffices for every η = o(T), with or without derivatives. Suggested replacement: "is not needed here:
it serves in [SW] to absorb the O(η²T^{n−2}) term of [SW, (2.2)] into O(T^{n−1}), whereas a local limit needs only
relative error o(1), which Lemma W(b) gives for every η = o(T)."

**R3 (BMW index sets; Corollary 12.2).** [BMW, §1.5] takes ensembles {Φ_L}_{L∈𝓛} with 𝓛 ⊆ ℝ a *discrete* index set.
Corollary 12.2 should say "along any discrete set of T → ∞ (e.g. T ∈ ℕ)" when it invokes [BMW, Theorem 1.8]. The
direct derivation in §12.2 works along all real T anyway. Also note that BMW's Φ_T in (2.3) is unnormalized; nodal counts
do not see the factor 1/s_T.

**R4 (C11 wording).** "and fails on the round sphere for single clusters" is inaccurate. On the round sphere a single
cluster is an eigenspace, whose normalized kernel *does* have the local limit J_0 (Mehler–Heine), and [NS09] covers it.
What fails there for windows of width O(1) is the pointwise Weyl law with o(T^{m−1}) remainder (a window may contain no
eigenvalue at all). Suggested replacement: "... which in general requires hypotheses on the geodesic flow (CH15)."

**R5 (Corollary 12.2(3) bookkeeping).** The displayed chain uses Theorem 3(a) at level ε′ = εVol(M)/2, for T so large
that b_1(M;𝔽_2) ≤ εVol(M)T^m/2. Its middle term should read
(ν_αVol(M) − εVol(M)/2)T^m, not (ν_αVol(M) − εVol(M))T^m + b_1. As written the bound still holds, but the ε′ in the text is
not the ε of the display.

**R6 (Plancherel–Pólya on E_T).** For V = 0, the inequality Σ_cells sup_cell|h|² ≲ T^m‖h‖² on spectral subspaces is
standard. It follows from Carleson-measure characterizations of [OCP13] or Marcinkiewicz–Zygmund-type inequalities of
[FM10]. The elliptic-estimate proof in §4 is short and covers V ≠ 0; the sheet text should not present it as new (the
constructor does not).

**R7 (CH15 numbering).** In the arXiv versions of [CH15] (v1 and v3) the cited estimate is display (15) and the next,
unnumbered display in §1.2. The numbering (1.11)–(1.12) presumably refers to the journal version, which I did not see.
The content matches Lemma W(a) at α = 0 for V = 0 (see §4.2).

---

## 4. Detailed checks

### 4.1 Hörmander 1968 (clean copy)
Source: L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968), 193–218,
DOI 10.1007/BF02391913; a clean scan was read (pages rendered as images, since the text layer of (5.2) is garbled).
- §1 (p. 193): "Let Ω be a paracompact C^∞ manifold and let P be an elliptic differential operator in Ω with C^∞
  coefficients. We assume that P is formally positive, that is, (Pu, u) ≥ c(u, u), u ∈ C_0^∞(Ω), where c > 0 and
  (u, v) = ∫ u v̄ dx for some positive C^∞ density dx, kept fixed throughout. ... by a classical theorem of Friedrichs it
  has at least one self-adjoint extension P̂ with a positive lower bound c. Let {E_λ} be the spectral resolution of such an
  extension, and let e(x, y, λ) be the kernel of E_λ."
- §5 (p. 214): "As in the introduction we shall consider a positive self-adjoint extension P of an elliptic differential
  operator with C^∞ coefficients on a paracompact manifold Ω of dimension n. In a local coordinate patch ω where the
  Lebesgue measure agrees with the given density in Ω we choose a function ψ(x, y, ξ) for x and y close to each other
  so that ψ is homogeneous of degree 1 with respect to ξ ∈ ℝ^n and
  p(x, grad_x ψ) = p(y, ξ), ψ(x, y, ξ) = ⟨x − y, ξ⟩ + O(|x − y|²|ξ|) as x → y. (5.1) Here p is the principal symbol of P."
- **Theorem 5.1** (p. 215): "For x and y in a compact subset of ω and sufficiently close we have uniformly
  |e(x, y, λ) − (2π)^{−n} ∫_{p(y,ξ)<λ} e^{iψ(x,y,ξ)} dξ| ≤ C(1 + |λ|)^{(n−1)/m} (5.2)
  if ψ is homogeneous in ξ of degree 1 and satisfies (5.1)."
- The constructor's quotation (§2.H) agrees with this. Hypotheses for P_V = −Δ_g + V + C_V, C_V = 1 + max(0, −min V),
  dx = dvol_g:
  - (P_Vu, u) = ‖∇u‖² + ∫(V + C_V)|u|² ≥ ‖u‖², so c = 1;
  - order m = 2, principal symbol g^{ij}(x)ξ_iξ_j, so V is invisible in the main term;
  - on a closed manifold the self-adjoint extension is unique.
- Volume-normalized coordinates exist (replace x_1 by ∫_0^{x_1}|g|^{1/2}(s, x′)ds). Adapted phases exist: [Hö68, §3,
  (3.5)″–(3.6)″] pose exactly the eikonal Cauchy problem p^{1/2}(x, grad_x ψ) = p^{1/2}(y, ξ), ψ = 0 on ⟨x − y, ξ⟩ = 0,
  grad_x ψ = ξ at x = y.
- With λ = μ², the remainder is O(μ^{n−1}).

**The case V ≠ 0 rests on a source I opened, not on memory** (coordinator's question). I read every statement below
on the rendered journal pages of the clean scan (Acta Math. 121, pp. 193–194, 204–205, 212, 214–215):
- *Hypotheses* (p. 193): P is an elliptic differential operator with C^∞ coefficients, formally positive, i.e.
  (Pu, u) ≥ c(u, u) with c > 0 for a positive C^∞ density dx; P̂ is a self-adjoint extension with lower bound c.
  - Nothing else is assumed: no condition on lower-order terms, no symmetry beyond formal positivity, and no condition
    on the geodesic flow.
  - P_V = −Δ_g + V + C_V with dx = dvol_g qualifies, with c = 1; on a closed M, P̂ is its unique self-adjoint extension.
- *Theorem 1.1* (p. 194): "On every compact subset of Ω we have R(x, λ) = O(λ^{−1/m}) uniformly when λ → ∞", where
  R(x, λ) = λ^{−n/m}e(x, x, λ) − (2π)^{−n}∫_{B_x}dξ and B_x = {ξ ∈ T*_x : p(ξ) < 1} (1.1).
- *Theorem 5.1* (p. 215) has (5.2) off the diagonal, with an adapted phase, and on the diagonal: "In particular,
  |e(x, x, λ) − (2π)^{−n}∫_{p(x,ξ)<λ}dξ| ≤ C(1 + |λ|)^{(n−1)/m} (5.3) uniformly in compact subsets of Ω."
  - Here Ω = M is compact, so the bound is uniform in x ∈ M.
  - With m = 2, λ = T² + C_V and volume-normalized coordinates (√|g| = 1), the main term is
    (2π)^{−n}ω_n(T² + C_V)^{n/2} = (2π)^{−n}ω_nT^n + O(T^{n−2}). So B_T(x, x) and D_T have remainder O(T^{n−1}),
    uniformly on the diagonal, for every V. V is invisible in the main term, since p = g^{ij}ξ_iξ_j.
- *Proof of Theorem 5.1* (p. 215): "Set A = P̂^{1/m}, which is a pseudo-differential operator of order 1 whose symbol
  a(x, ξ) is asymptotically the sum of p(x, ξ)^{1/m} and homogeneous functions of order 0, −1, −2, … (Seeley [14]). Since
  ψ and p^{1/m} are adapted to A the theorem now follows from Theorem 4.4."
  - For m = 2 this is exactly the route "(P + c)^{1/2}" with c = C_V.
- *Theorem 4.4* (p. 212) is the first-order form, with diagonal estimate (4.10), "uniformly in Ω". Its standing
  hypotheses (§3, p. 204): "Let Ω be a compact C^∞ manifold with a given positive C^∞ density dx, and let A be a formally
  self-adjoint semibounded elliptic pseudo-differential operator of order 1 (and type 1, 0) in Ω", with principal symbol
  a⁰(x, ξ) > 0 for ξ ≠ 0 (3.1)–(3.2).
- The only facts used for V ≠ 0 that are not printed in [Hö68] are elementary:
  - formal positivity of −Δ_g + V + C_V;
  - essential self-adjointness on a closed manifold;
  - existence of volume-normalized coordinates;
  - existence of the adapted phase, which is the eikonal construction of [Hö68, §3, (3.5)ff].
- Seeley's theorem on complex powers enters only inside Hörmander's proof.

### 4.2 Lemma W, Step 0, (a), (b); cross-check with Canzani–Hanin
- Step 0: on d(x, y) ≤ 2r_1/μ, |ψ_l − ⟨x − y, ξ⟩| ≤ C|x − y|²|ξ| ≤ C′/μ on {p(y, ξ) < μ²}. The phase error therefore
  contributes O(μ^{m−1}) after integration over a set of measure O(μ^m). The substitution ξ = G(y)^{1/2}ζ (det G = 1 in
  volume-normalized coordinates) and Lemma D turn ⟨x − y, ξ⟩ into the geodesic distance up to O(μ^{−1}) relative to
  scale 1/μ. The one-sided limits e versus e^− are handled by applying the theorem at μ ± 0; the remainder is uniform.
- (a): band = difference of two low-pass kernels at T and αT; the main terms subtract to (2π)^{−m}T^mΨ_α(Td).
- (b): window = K_T − K^-_{T−η}. The main-term difference is (2π)^{−m}∫_{T−η≤|ξ|≤T}e^{i d ξ_1}dξ, and equals
  (2π)^{−m}ηT^{m−1}J(Td) + O(η²T^{m−2}) (Taylor in the radius; |∂_r(r^{m−1}J(rd))| ≲ T^{m−2}(1 + Td) on the shell, and
  Td ≤ r_0). Remainders O(T^{m−1}). Relative error O(1/η + η/T). No condition on β: **valid for every η → ∞, η = o(T)**.
- [CH15] (arXiv:1411.0658, §1.2, display (15) and the next display): E_λ(x, y) = λ^n(2π)^{−n}∫_{|ξ|_{g_y}<1}
  e^{iλψ(x,y,ξ)}dξ/√|g_y| + O(λ^{n−1}) for d(x, y) < ε, and with exp_y^{−1} in place of ψ on d(x, y) < r_0/λ.
  [CH18] (arXiv:1602.00730, (4)–(5)): E_{[0,λ]}(x, y) = (2π)^{−n}∫_{|ξ|_{g_y}<λ}e^{i⟨exp_y^{−1}(x),ξ⟩}dξ/√|g_y| + R, with
  sup_{d<ε}|∇_x^j∇_y^k R| = O(λ^{n−1+j+k}). With √|g_y| = 1 in volume-normalized coordinates these are Step 0 for V = 0
  (here λ is the frequency); the normalizations agree with (2π)^{−m}T^mΨ_0(Td).
- [SW, §2.1] as literally written, K_T(x, y) = T^nB_n(Td) + O(T^{n−1}) with B_n(w) = ∫_{|ξ|≤1}e(⟨w, ξ⟩)dξ, gives
  K_T(x, x) = ω_nT^n + O(T^{n−1}). Weyl's law gives (2π)^{−n}ω_nT^n, so a factor (2π)^{−n} is missing whatever e(·)
  is. With e(y) = e^{2πiy} (the notation fixed in [SW, §5]) the oscillation scale is also off by 2π. The constructor's
  remark is correct; it is a harmless slip in [SW].

### 4.3 Lemma E, Lemma PP
- Lemma E: the operator T^{−2}P in the rescaled variable z = T(x − x_0) has coefficients a^{ij}(x_0 + z/T) (with
  lower-order terms O(T^{−1}), O(T^{−2})). Their C^k norms on the unit ball are bounded uniformly in x_0 ∈ B̄(0, 2r_i) and
  T ≥ 1, and the ellipticity constant is θ > 0. [Ev10, §6.3.1, Theorem 2] gives ‖u‖_{H^{k+2}(V)} ≤ C(‖Lu‖_{H^k(W)} +
  ‖u‖_{L²(W)}) with C depending only on k, the domains, θ and the C^{k+1} norms. The K-step chain with
  (T^{−2}P)^j u, j ≤ K, and eigenvalues λ_i/T² ≤ 1 gives ‖u‖_{H^{2K}(B_1)} ≲ ‖u‖_{L²(B_2)}. Sobolev
  ([Ev10, §5.6.3]) with 2K > m/2 + 2 gives C². Indices checked.
- Lemma PP: tiles p ∈ T^{−1}ℤ^m ∩ B̄(0, 2r_i); each cell (side R/T, R ∈ ℕ) lies in the union of the R^m unit tiles
  it contains. Distinct cells have disjoint tile sets; each ball B(p, 2/T) meets at most N_m tile balls. Summing Lemma E
  gives Σ_cells sup_cell|h|² ≤ Σ_tiles sup_tile|h|² ≤ C N_m T^m‖h‖²_{L²(M)}, with no dependence on R. Measures in charts
  are comparable with constants of the atlas.

### 4.4 §8 quantifiers; η only in T_0
- Order of choices: δ = ε/(9Vol(M)) → (R, M_0, μ) [Lemma M1] → θ_1 [Lemma M2, with (1 + θ_1)^{−m/2} ≥ 1 − δ/(ν + 1)]
  → atlas → C_PP [Lemma PP] → p_0 = δ(1 − θ_1)^{m/2}R^m/M_0, t² = δμ²/(M_0C_PP), a_0 = −Φ_N^{−1}(p_0) → T_0.
- Dependencies: R, M_0 and μ do not depend on the atlas, and C_PP depends on the atlas but not on R. Since
  M_0 ≥ (ν − 3δ)R^m > 6δR^m, p_0 < 1/6 and a_0 > 0.
- Mean: E Φ ≥ n_T(ν − 5δ)R^m ≥ (ν − 7δ)Vol(M)T^m, using (ν − 5δ)(1 − δ/(ν + 1))² ≥ ν − 7δ.
- Reverse Markov: with A = {Φ ≥ (ν − 8δ)Vol(M)T^m} (open: Φ is integer-valued and lower semicontinuous),
  γ_D(A) ≥ δVol(M)T^m/(M_0n_T) ≥ p_0, by the upper cell count n_T ≤ Vol(M)T^m/((1 − θ_1)^{m/2}R^m).
- Deterministic step: for |ζ − a| ≤ r = t√D_T, Lemma PP and s_T² = D_T/Vol(M) give
  Σ_c sup_c|h|² ≤ C_PPt²Vol(M)T^m. So #𝒞_bad ≤ C_PPt²Vol(M)T^m/μ² = δVol(M)T^m/M_0, and
  N(f[ζ]) ≥ Φ(a) − M_0#𝒞_bad ≥ (ν − 9δ)Vol(M)T^m.
- Isoperimetry (Borell / Sudakov–Tsirelson): γ_D(A + rB̄) ≥ Φ_N(r − a_0). With t²D_T ≥ 4a_0² (T ≥ T_0),
  P{N < (νVol(M) − ε)T^m} ≤ 1 − Φ_N(r/2) ≤ e^{−r²/8} = exp(−t²D_T/8).
- For windows: Lemma PP holds on every subspace of E_T, so C_PP does not depend on η. The ratio |ζ − a|²/s_T² = t²Vol(M)
  does not depend on D_T. R, M_0, μ, θ_1 and t do not depend on η either. η enters only through T_0, via Lemma M3
  (Corollary W′, error O(1/η + η/T)) and Lemma CL along sequences T_k → ∞. Checked.

### 4.5 §9(b): GCI and φ_0
- Write f_T = ξ_0φ_0 + R_T with φ_0 > 0 the ground state (simple, §2.G), m_0 = min φ_0. For α = 0 the band
  {λ_j ≤ T²} contains φ_0, including when λ_0 < 0. The law of f_T does not depend on the choice of orthonormal basis.
- Each of the ≤ C_𝒯T^m tiles: Lemma E applies to R_T, a sub-sum of the band with |λ_j|/T² ≤ 1 for T large, and
  Lemma Mo(ii) gives B_T ≤ 2s_T². Hence E sup_tile|R_T|² ≤ a_1²s_T²/2, and by Chebyshev
  P{sup_tile|R_T| ≤ a_1s_T} ≥ 1/2.
- Correlation: in ζ′ ∈ ℝ^{D−1}, each set {sup_tile|R_T[ζ′]| ≤ a_1s_T} is an intersection of symmetric slabs, so it is
  closed, convex and symmetric. Royen's inequality [Roy14, LM17], iterated, gives
  P{sup_M|R_T| ≤ a_1s_T} ≥ 2^{−#𝒯}.
- Shift: on {ξ_0 ≥ 2a_1s_T/m_0} ∩ {sup_M|R_T| ≤ a_1s_T} we have f_T ≥ a_1s_T > 0, so N = 0. By Mills' ratio,
  P{ξ_0 ≥ x} ≥ e^{−x²} for x ≥ 2 (at x = 2: 0.160 ≥ 0.135). This gives
  P{N = 0} ≥ exp(−4a_1²s_T²/m_0² − C_𝒯T^m log 2) ≥ exp(−CD_T), since D_T ≍ T^m for α = 0. Checked.

### 4.6 Proposition I, the constant of [SW, (1.4)]
- NS16 tameness ([NS16, §1.4, Definitions 1–6, Theorem 3]): normalization by B_T(x, x)^{1/2}, the scaled C^{2,2} bound
  in every chart (mixed derivatives by Cauchy–Schwarz from the diagonal ones), non-degeneracy uniformly on compacts (by
  contradiction via Lemma CL), translation-invariant limits at every point, no atoms. With φ ≡ 1 on closed M, Theorem 3
  gives E|N/T^m − n_∞(M)| → 0, with n_∞ = 𝔫 dvol and 𝔫 ≡ ν_α (ν(F∘A) = |det A|ν(F), compensated by the chart density).
- [SW, §4.1] (after Theorem 4.2): "part (2) is equivalent to Σ_{H∈H(n−1)} c_{C;F}(H) = β_{n,α}ω_n(2π)^{−n}", i.e.
  β_{n,α}ω_n(2π)^{−n} is the Nazarov–Sodin constant of g_{n,α}. With the e^{i⟨·,·⟩} convention this is ν_α. The value
  β_{1,α} = 3^{−1/2}(1 + α + α²)^{1/2} quoted in [SW, (1.4)] fixes the convention: Kac–Rice gives π^{−1}((1 + α + α²)/3)^{1/2}
  zeros per unit length, which is β_{1,α}·2/(2π). Checked.

### 4.7 Corollary 12.2 against BMW
- [BMW] = D. Beliaev, S. Muirhead, I. Wigman, *Mean conservation of nodal volume and connectivity measures for Gaussian
  ensembles*, Adv. Math. 378 (2021), 107521, DOI 10.1016/j.aim.2020.107521; arXiv:1901.09000 (v1 is the only version).
  Quotations from arXiv v1.
- Definition 1.6: "We say that {Φ_L}_{L∈𝓛} possesses a translation invariant local limit as L → ∞, if, for almost all
  x ∈ M, there exists a continuous covariance kernel K_x : ℝ^d → ℝ of a stationary Gaussian field on ℝ^d, so that for all
  R > 0, lim_{L→∞} sup_{|u|,|v|<R}|r_{x;L}(u, v) − K_x(u − v)| = 0 (1.16)", with r_{x;L}(u, v) =
  E[Φ_L(exp_x(u/L))Φ_L(exp_x(v/L))] (1.15), and 𝓛 ⊆ ℝ a discrete index set (§1.5).
- Definition 1.7: "... We say that {Φ_L}_{L∈𝓛} satisfies the nodal lower concentration property if, for every ε > 0,
  Pr(𝒩(F; R)/(L^d Vol(M)) < c_NS(ρ) − ε) = o_{L→∞}(1/L^d)." Here 𝒩(F; R) does not depend on L, so the definition is
  meaningless as written. Its use in Theorem 1.8 and in (1.19)–(1.20) shows that 𝒩(Φ_L) is meant. **Misprint reading
  confirmed.**
- Theorem 1.8: "Let {Φ_L}_{L∈𝓛} be a Gaussian ensemble on M possessing a translation invariant local limit K as L → ∞
  that is independent of x. Assume further that the spectral measure ρ of the Gaussian field F corresponding to the
  limit covariance K satisfies (ρ1)–(ρ4), and also that {Φ_L}_{L∈𝓛} satisfies the nodal lower concentration property in
  Definition 1.7. Then L^d Vol(M)/𝒩(Φ_L) → 1/c_NS(ρ) in mean. (1.20)"
- §2.1.3: see F1 for the full quotation; (2.3) defines Φ_T unnormalized, with windows T − η(T) ≤ √λ_j ≤ T,
  η = o(T), √T·η(T) → ∞.
- Hypotheses checked:
  - local limit K = k_α for every x (Corollary W′ and Lemma D in normal coordinates);
  - (ρ1)–(ρ4) for ρ_α: no atoms, compact support, not on a hyperplane, c_NS(ρ_α) = ν_α > 0 by Lemma 12.1(b) and NS16
    positivity;
  - Definition 1.7 at exponential speed (Theorem 3(a), (a′) and Lemma 12.1(a), D_T ≫ log T);
  - (1.17) from Proposition I and |𝒩 − N| ≤ max(1, b_1).
- The direct derivation E|1/X_T − 1/c| ≤ (2/c²)E|X_T − c| + (T^mVol + 1/c)P{X_T < c − ε} → 0 is correct (on
  {X_T ≥ c − ε ≥ c/2}, |1/X − 1/c| ≤ 2|X − c|/c²; elsewhere 1/X_T ≤ T^mVol(M) since 𝒩 ≥ 1).
- *Misprint and normalization* (coordinator's questions).
  - Misprint: the printed 𝒩(F; R) in Definition 1.7 must read 𝒩(Φ_L), the number of nodal domains of the ensemble
    member. As printed, 𝒩(F; R) does not depend on L, so 𝒩(F; R)/(L^dVol(M)) → 0 a.s. The probability then tends to 1,
    and the property could never hold. Theorem 1.8, (1.17) and (1.19)–(1.20) are all about 𝒩(Φ_L).
  - Normalization: [BMW, (2.3)] defines Φ_T = Σ a_jφ_j *without* normalization. Definition 1.6 / (1.16) asks for
    r_{x;L}(u, v) → K_x(u − v), a bounded covariance kernel, which fails for the raw Φ_T because r_{x;T}(0, 0) = B_T(x, x)
    ≍ s_T² → ∞. So the hypotheses of [BMW, Theorem 1.8] must be verified for the normalized ensemble Φ_T := f_T/s_T,
    s_T² = D_T/Vol(M).
  - The constructor does exactly this (Corollary 12.2, first line: "Let Φ_T := f_T/s_T"). Its local limit is
    K = k_α, with K(0) = 1, uniformly in x. This uses Corollary W′ plus Lemma D, and sup_x|B_T(x, x)/s_T² − 1| → 0 by
    Lemma W.
  - Nothing is lost: 𝒩(f_T/s_T) = 𝒩(f_T) and N(f_T/s_T) = N(f_T), since a positive constant does not move the zero
    set. So Definition 1.7 (with 𝒩(Φ_L)), (1.17) and (1.20) are the same statements for f_T and for f_T/s_T.
    Normalizing pointwise by B_T(x, x)^{1/2} would also work.
  - c_NS(ρ) is the nodal-domain density of the field with covariance K = k_α, i.e. of F_α; it is convention-free and
    equals ν_α (Lemma 12.1(b)).

### 4.8 Corollary 12.3
- Mehler–Heine [Sz75, Theorem 8.1.1]: lim n^{−α}P_n^{(α,β)}(cos(z/n)) = (z/2)^{−α}J_α(z), uniformly on bounded sets of ℂ.
  For α = β = 0 this is P_n(cos(z/n)) → J_0(z). P_n(cos(z/n)) and J_0(z) are even entire functions, so they are
  Q_n(z²) and Q(z²) with Q_n, Q entire. Uniform convergence on compacts gives convergence with all derivatives (Cauchy), and
  n²d(exp_x(u/n), exp_x(v/n))² is C^∞ near the diagonal with limit |u − v|². So the rescaled kernels converge in C^∞
  on compacts to J_0(|u − v|), and tameness follows (non-degeneracy from the limit σ_1²I = I/2).
- Normalization: area 4π gives Weyl #{λ_j ≤ λ} ~ λ, D_T ~ 2ηT, and a = lim N(f_n)/n² = 4πν_1 (NS16 Theorem 3 in mean
  for spherical harmonics, and NS09 in probability). Checked. As noted in F2, this identification is [BW18, (1.2)].

---

## 5. Literature and credit

**Conclusion: NEW AS FAR AS WE CAN TELL**, for the lower tail of N(f_T) for band-limited (α ∈ [0,1)) and growing-window
(η → ∞, η = o(T)) ensembles on a general closed manifold: Theorem 3(a), (a′), (c), and hence [BMW, Definition 1.7]
for {Φ_T}. The same holds for the optimality statement (b) outside the flat torus. No lower-concentration bound for these ensembles was
found at any speed: not exponential, not polynomial, not o(T^{−m}), and not even o(1) with a rate. For V = 0 the
law of large numbers without rate is known. The constructor's verdict C13 stands, subject to F1 and F2.

**What is known (exact citations).**
- *General closed manifolds, V = 0.* Only the law of large numbers, with no rate:
  - [NS16, Theorem 3] (J. Math. Phys. Anal. Geom. 12 (2016), 205–278);
  - stated for band-limited ensembles in probability in [SW, (1.4)] (on (S^n, g)) and in mean in [BW18, (1.6)] (any
    compact (M, g)), repeated as [BMW, (1.17)].
  - [BMW, §2.1.3] (Adv. Math. 378 (2021) 107521) state that the nodal lower concentration property (1.11) is not known
    for the limit field F, because r_F decays too slowly. They conjecture it for both F and {Φ_T}.
  - McAuley [McA26, §2, "Further extensions"] (arXiv:2601.04002v2, 2026) lists limit theorems for "ensembles of Gaussian
    fields on manifolds with suitable stationary local limits" as a possible future direction, citing only [NS16]
    for the law of large numbers there.
  - Muirhead–Wigman, *Sign-balance of random Laplace eigenfunctions*, arXiv:2604.22567v2 (May 2026), Theorem 1.6, prove
    exponential concentration via Gaussian isoperimetry for band-limited waves on any closed manifold (η ∈ [C, T]).
    Their quantity is the *volume bias* (the fraction of a ball where f > u), not the component count. Their
    Proposition 3.1(i), K_{T,η}(x, x) = 1 + O(1/η) for η ∈ [C, T], is the diagonal case of Corollary W′ for V = 0.
- *Round sphere.*
  - Random spherical harmonics (single eigenspaces): exponential two-sided concentration [NS09, Theorem 1.1]
    (Amer. J. Math. 131 (2009), 1337–1357).
  - Exponential concentration on geodesic balls slightly larger than the wavelength: [Pri26] (Ann. Inst. Henri Poincaré
    Probab. Stat. 62 (2026), 1926–1968).
  - For band-limited sums of spherical harmonics, the only concentration result found is for the volume of the giant
    component of excursion sets ([MW26, Theorem 1.4], stretched-exponential), not for the count. The volume-bias bounds of
    arXiv:2604.22567 also apply there.
- *Flat tori.*
  - Arithmetic random waves (single eigenspaces): exponential concentration (Rozenshein, IMRN 2017; d ≥ 3, and d = 2
    for generic n); on balls in T², [Pri26].
  - The ball band (α = 0) is N095 item (13) (this project). Annular bands (0 < α < 1) and growing windows on tori: nothing
    found; they are covered by Theorem 3(a), (a′).
- *Euclidean decay-based results* ([RV19, BMR20, McA26]) need covariance decay that k_α (O(|x|^{−(m+1)/2})) and k_1
  (O(|x|^{−(m−1)/2})) do not have. [BMW, §1.4] note that r_F(x) ≤ |x|^{−3d−δ} suffices for [RV19, BMR20].
- *Statements of openness after 2021:*
  - Eswarathasan–Greenleaf–Keeler [EGK26, §1.4.2] (Forum Math. 2026; arXiv:2411.10401, read by me): "We believe
    that QCI systems are a setting in which the exponential concentration of nodal domain counting functions might be
    possible; […] see [NS09, Roz17] for the integrable cases of S² and the torus. This an interesting question for further
    research."
  - Wigman's survey (arXiv:2206.10020v3; J. Appl. Comput. Topol. 2023), §3.7 "Band-limited functions — general case",
    discusses only nodal volume; it has nothing on concentration of component counts.
- *The other papers named in the task* concern different quantities:
  - Gass (arXiv:2005.06389; Bernoulli 2023): almost sure asymptotics of nodal volumes for Riemannian random waves.
  - Gayet (arXiv:2104.05276; J. Reine Angew. Math. 2022): expected topology at high levels.
  - Rivera (arXiv:1602.08324): hole probability for the cut-off Gaussian free field.
  - Beliaev–McAuley–Muirhead (arXiv:2205.09085; Ann. Probab. 52 (2024)): a CLT on ℝ^d under integrable decay.
  - Nazarov–Sodin, *Fluctuations in the number of nodal domains* (J. Math. Phys. 61 (2020), 123302): a variance lower
    bound for spherical ensembles.

**Searches done (2026-12-21, by me, independently of the constructor's).**
1. arXiv API (https, sorted by date, 60 results each): 22 queries combining "band-limited"/"band limited", nodal,
   "lower concentration", "lower tail", "large deviation", "Riemannian random waves", "spectral window",
   "local Weyl law", Nazarov–Sodin + concentration, "nodal components" + concentration, "excursion sets" + manifold,
   isoperimetric + nodal, "monochromatic random waves" + concentration, "number of nodal components", "exponential
   concentration" + nodal, "Schrodinger operator" + nodal domains, "Gaussian ensembles" + nodal + manifold. Every
   relevant hit is listed above.
2. OpenAlex citation graph:
   - all 98 works citing [SW], 164 citing [NS16], 28 citing [BW18], 5 citing [Pri26], and the 2 that OpenAlex lists for
     [BMW] (199 distinct works);
   - title screen for concentration, deviation, tail, fluctuation, variance, count, components, band, window,
     percolation, giant, Betti, topology;
   - abstracts read for the 5 unclear hits.
3. Web search (three queries on lower concentration / exponential concentration of nodal counts for band-limited
   ensembles, manifolds, spheres, 2024–2026): only the papers above.
4. Read in full text for the relevant passages: [SW, §§1–2, §4.1], [BMW, §§1.4–1.5, §2.1.2–2.1.3], [BW18, §1], [NS16,
   §1.6.3, §2], [CH15, §1.2], [CH18, §1], [McA26, §§1–2], [MW26, §1], arXiv:2604.22567 §§1–3, [Pri26, §1], [Riv16],
   [BMM24], and `catalog/recheck/second_check_N092.md`.

**Credit.**
- No new method. The proof is the lower-deviation step of [NS09] (stable counts on cells, persistence under sup-small
  perturbations, a reverse Markov bound for the good set, Gaussian isoperimetry in ℝ^{D_T}), exactly as in N095 items
  (13) and (15).
- The analytic inputs are standard: Hörmander's pointwise Weyl law [Hö68, Theorem 5.1] at order zero; the
  Plancherel–Pólya inequality on spectral subspaces from interior elliptic estimates (R6); tightness from the same
  estimates.
- The optimality at α = 0 is the ground-state shift plus the Gaussian correlation inequality, as in (13).
- New, as far as we can tell, are the statements:
  - the lower tail at speed D_T for every closed (M, g), every V, every α ∈ [0,1) and every window η → ∞, η = o(T);
  - its level version;
  - optimality at α = 0;
  - [BMW, Definition 1.7] for {Φ_T}, hence [BMW, Theorem 1.8] for these ensembles.
- For V ≠ 0, the law of large numbers itself is not stated in the literature we found, but it follows routinely from
  [NS16, Theorem 3]; claim no novelty for it beyond the statement.
- Not new: the law of large numbers for V = 0 ([SW, (1.4)], [BW18, (1.6)]), the identification β_{m,α}ω_m(2π)^{−m} = ν_α
  (implicit in [SW, §4.1]; [BW18, footnote 1] only says "Note the different normalization as compared to [8]"), and
  a = 4πν_1 ([BW18, (1.2)]).

---

## 6. Numerics

All runs used `nice -n 10` on one core (OMP/OPENBLAS threads = 1), under 15 s each, with `python3 -B` (no bytecode
files). The outputs are the `.txt` files next to the scripts in `code_audit_A/`.

**6.1 Rerun of the constructor's code.** `code_A/window_kernel_s2.py` ran in 0.8 s, and its output is byte-identical to
`code_A/window_kernel_s2.txt` (checked with `diff`). The §14 table is reproduced exactly.

**6.2 Round S², V = 0 (`s2_windows.py`, independent computation).** The window sums are computed through the
Christoffel–Darboux closed form Σ_{n≤N}(2n+1)P_n(x) = (N+1)(P_N(x) − P_{N+1}(x))/(1 − x), not by term-by-term summation.
Errors are maxima over 0 < Tθ ≤ 10; selected rows:

| T | η | err vs J_0(Tθ) | err vs exact annulus kernel κ_{1−η/T} | D_T / Weyl |
|---|---|---|---|---|
| 200 | T^0.5 | 0.0823 | 0.00085 | 0.990 |
| 12800 | T^0.5 | 0.0104 | 0.00001 | 0.999 |
| 51200 | T^0.5 | 0.0052 | 0.00001 | 0.999 |
| 51200 | T^0.7 | 0.0455 | 0.00001 | 1.000 |
| 51200 | T^0.9 | 0.308 | 0.00000 | 1.000 |
| 51200 | T^0.95 | 0.386 | 0.00000 | 1.000 |
| 51200 | T/4 (control) | 0.261 | 0.00000 | 1.000 |
| 51200 | T/2 (control) | 0.374 | 0.00000 | 1.000 |

- The err-vs-J_0 column agrees with the constructor's table to every printed digit (T ≤ 12800), so the two computations
  confirm each other.
- For η = T^β the error against J_0 decreases for every β < 1, including β ≥ 1/2 (slowly for β near 1, as η/T = T^{β−1}
  predicts).
- The error against the exact annulus main term (2π)^{−m}∫_{T−η≤|ξ|≤T}e^{idξ_1}dξ is tiny for every η, which isolates the
  η²T^{m−2} term of Lemma W(b) as pure Taylor expansion of the main term.
- **Negative controls:**
  - η = T/4 and T/2: the error against J_0 stalls at 0.261 and 0.374, which are |κ_{3/4} − J_0| and |κ_{1/2} − J_0|,
    while the error against the annulus kernel → 0.
  - [SW, §2.1] read literally (e(y) = e^{2πiy}, i.e. J_0(2πTθ)): error ≈ 1.31–1.35 at every T.
  - Weyl count without (2π)^{−2}: off by the factor 1/(4π²).
  - Bounded window η = 1/2: at integer T the window is empty; at T = n + 1/2 it is one eigenspace, with D_T/Weyl → 2.
    There the normalized kernel P_n(cos θ) does tend to J_0 (Mehler–Heine), which supports R4.
- Bands α = 0, 1/2, 0.9: error ≤ 6·10^{−5} at T = 200 and ≤ 1.4·10^{−6} at T = 12800; D_T/Weyl = 1.00000.

**6.3 Flat torus ℝ²/2πℤ², V = 0 (`torus_windows.py`).** Lattice sums over T − η ≤ |k| ≤ T, five directions,
0.25 ≤ T|w| ≤ 10.
- At T = 800: err vs J_0 = 0.0122, 0.0418, 0.155, 0.376 for β = 0.3, 0.5, 0.7, 0.9, all decreasing in T.
- Err vs the annulus kernel ≤ 0.0022, anisotropy (spread over directions) ≤ 0.0045, D_T/Weyl = 1.000 ± 0.002.
- **Negative control:** single circles |k|² = p, p prime ≡ 1 (mod 4) (8 lattice points, η → 0): err vs J_0 ≈ 1.1 and
  anisotropy ≈ 1.8 at every p up to 4·10^7.

**6.4 S² with a non-constant potential (`s2_potential.py`).** P = −Δ + c z² on the round S² with c = 40, by exact
Galerkin in the basis Y_n^k (z is tridiagonal in n for fixed k; validated against quadrature to 6·10^{−14}, and the
Legendre recurrence against scipy to 2·10^{−15}). The top edge of the window is put at the centre of a cluster
(T² = n(n+1) + c/4), so about T eigenfunctions with a latitude-dependent profile are included. This is the worst case
for the claim that V enters only the remainder.

| n (T ≈ n) | η | max_x \|B_T(x,x)/s_T² − 1\| | η × that | off-diagonal err vs J_0 (meridian / parallel) |
|---|---|---|---|---|
| 40 | 6.6 (T^0.5) | 0.0513 | 0.34 | 0.181 / 0.166 |
| 80 | 9.6 | 0.0341 | 0.33 | 0.134 / 0.124 |
| 160 | 13.5 | 0.0230 | 0.31 | 0.095 / 0.089 |
| 320 | 18.5 | 0.0165 | 0.31 | 0.065 / 0.061 |
| 320 | 57.5 (T^0.7) | 0.0056 | 0.32 | 0.201 / 0.197 |
| 320 | 0.52 (half a cluster; control) | 1.000 | — | 0.999 / 0.924 |

- The non-uniformity caused by V is about 0.32/η, i.e. relative O(1/η), exactly the size of the remainder in Lemma W(b);
  the off-diagonal error decreases with T.
- Controls:
  - c = 0: zero non-uniformity, by rotation invariance.
  - c = 40 with the edge between clusters: zero non-uniformity, with off-diagonal errors equal to the c = 0 ones.
  - A bounded window (half a cluster) gives order-one errors that do not decay, consistent with C11.

**Conclusion.** Lemma W and Corollary W′ are confirmed on three test cases: the round S², the flat torus, and S² with
V ≠ 0. This covers bands and windows, η = T^β with β up to 0.95, and the predicted failures. As the constructor says of
its own check, numerics prove nothing.

---

## 7. The LaTeX I would accept

Notes on the text:
- It matches the N095 sheet's conventions: `\operatorname{vol}` in lower case, as in items (13)–(15); `\R`, `\E`, `\P`
  are defined on both sheets.
- It is the constructor's §16 text with F1, F2 and F4 applied and the item number set to (16).
- On N095 the key `MW26` is the giant-component paper, so the sign-balance paper gets the new key `MW26b`.

**7.1 N095, Answer box.** Append to the bold Answer sentence, after "the lower tail holds at the optimal speed $L^m$ and
the upper tail at speed $L$.", inside the closing brace:

```latex
On every closed Riemannian manifold the band-limited ensembles of $-\Delta_g+V$, and their spectral windows of growing
width, satisfy the lower tail at the speed given by their dimension, which is optimal for the low-pass ensembles.
```

**7.2 N095, new item after (15).**

```latex
\item[(16)] \emph{Part (b): the lower tail for band-limited ensembles on closed manifolds.} Let $(M,g)$ be a closed
connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$ real, and $(\varphi_j)$ a real orthonormal
eigenbasis of $-\Delta_g+V$ with eigenvalues $\lambda_j$. For $0\le\alpha<1$ let $f_T=\sum\xi_j\varphi_j$, the sum over
$\alpha^2T^2\le\lambda_j\le T^2$ (over all $\lambda_j\le T^2$ if $\alpha=0$); for windows let the sum run over
$(T-\eta)^2\le\lambda_j\le T^2$, where $\eta=\eta(T)\to\infty$ and $\eta=o(T)$, and put $\alpha:=1$. The $\xi_j$ are
i.i.d.\ $N(0,1)$ and $D_T$ is the number of terms, so $D_T\asymp T^m$ for $\alpha<1$ and $D_T\asymp\eta T^{m-1}$ for
windows. Let $\nu_\alpha$ be the Nazarov--Sodin constant (components per unit volume) of the stationary field on $\R^m$
with covariance $\int e^{i\langle x,\xi\rangle}\,d\hat\rho_\alpha(\xi)$, where $\hat\rho_\alpha$ is the normalized
Lebesgue measure on $\{\alpha\le|\xi|\le1\}$ (the normalized surface measure on $\{|\xi|=1\}$ if $\alpha=1$). Then
$\E|N(f_T)/T^m-\nu_\alpha\operatorname{vol}_g(M)|\to0$ (for $V=0$ this is stated in \cite[(1.6)]{BW18}, and in
probability in \cite[(1.4)]{SW19}, as a consequence of \cite[Theorem~3]{NS16}), and for every $\varepsilon>0$ there are
$c>0$ (for windows independent of $\eta$) and $T_0$ with
\[
\P\{N(f_T)<(\nu_\alpha\operatorname{vol}_g(M)-\varepsilon)T^m\}\le e^{-cD_T}\qquad(T\ge T_0).
\]
The same holds for the components of $\{f_T=\ell(D_T/\operatorname{vol}_g(M))^{1/2}\}$, $\ell\in\R$, with the level-$\ell$
constant of the limit field in place of $\nu_\alpha$. For $\alpha=0$ the speed is optimal: $\P\{N(f_T)=0\}\ge e^{-CD_T}$
for $T\ge T_0$. For $V=0$ these ensembles therefore have the nodal lower concentration property of
\cite[Definition~1.7]{BMW19} (read with the count for $\Phi_L$ in place of $\mathcal N(F;R)$), and
$T^m\operatorname{vol}_g(M)/\mathcal N(f_T)\to1/\nu_\alpha$ in mean along every sequence $T\to\infty$, where
$\mathcal N$ is the number of nodal domains \cite[Theorem~1.8]{BMW19}. The constant in \cite[(1.4)]{SW19} is
$\beta_{m,\alpha}=(2\pi)^m\nu_\alpha/\omega_m$, with $\omega_m$ the volume of the unit ball (cf.\ \cite[\S4.1]{SW19}).
```

**7.3 N095, proof in brief** (after the paragraph for (15), before "\emph{Credit.}"):

```latex
(16): the proof is the lower-deviation step of \cite{NS09}, as for (13) and (15). The only input on the covariance is
H\"ormander's pointwise Weyl law \cite[Theorem~5.1]{Hor68} for the positive operator $-\Delta_g+V+C$,
$C=1+\max(0,-\min V)$, with remainder $O(T^{m-1})$. Used only at order zero, it gives in normal coordinates at scale
$1/T$, uniformly over $M$, the limit covariance of the bands, and that of the windows with relative error
$O(1/\eta+\eta/T)$ for every $\eta\to\infty$, $\eta=o(T)$; $V$ enters only the remainder. Interior elliptic estimates for
$T^{-2}(-\Delta_g+V)$ at scale $1/T$ give a Plancherel--P\'olya inequality
$\sum_{\rm cells}\sup_{\rm cell}|h|^2\le CT^m\|h\|_{L^2(M)}^2$ for $h$ in the span of the $\varphi_j$ with $\lambda_j\le T^2$,
for the cells of side $R/T$ of a finite atlas, with $C$ independent of $R$, $T$ and $\eta$. The same estimates give
tightness in $C^1$, hence local convergence in law uniformly over $M$, which bounds below the means of the truncated
counts of stable components in the cells. A perturbation of the coefficient vector of norm $t\sqrt{D_T}$ is not small on
at most $Ct^2T^m$ cells, and Gaussian isoperimetry in $\R^{D_T}$ gives $e^{-cD_T}$, with $c$ independent of $\eta$. The
law of large numbers is \cite[Theorem~3]{NS16}, whose hypotheses follow from the same two inputs. For nodal domains,
$N+1-b_1(M;\mathbb F_2)\le\mathcal N\le N+1$ almost surely for large $T$. Optimality for $\alpha=0$: the band contains
the positive ground state $\varphi_0$; by the Gaussian correlation inequality \cite{Roy14,LM17} over $O(T^m)$ tiles,
the rest of $f_T$ is at most a constant times $D_T^{1/2}$ in sup norm with probability at least $e^{-O(T^m)}$, and
shifting the coefficient of $\varphi_0$ by a constant times $D_T^{1/2}$ costs $e^{-O(D_T)}$ and makes $f_T>0$.
```

**7.4 N095, credit** (after the paragraph for (15)):

```latex
(16) is new as far as we can tell. No lower-tail bound for the number of nodal components, at any speed, was found for
band-limited or window ensembles on a closed manifold, apart from the eigenspaces of the round sphere \cite{NS09,Pri26}
and of flat tori \cite{Roz,Pri26}, and the ball ensemble on the flat torus, which is (13). Beliaev, Muirhead and
Wigman \cite[\S2.1.3]{BMW19} state that the nodal lower concentration property is not known for the limit field of the
band-limited ensembles, and believe that it holds both for the limit field and for the ensembles; (16) proves the part
about the ensembles, at exponential speed, and says nothing about the limit field. Eswarathasan, Greenleaf and Keeler
\cite[\S1.4.2]{EGK26} list exponential concentration of nodal counts beyond $\mathbb S^2$ and the torus as a question
for further research. The decay-based results on $\R^m$ \cite{RV19,BMR20,McA26} do not apply: the limit covariance
decays only like $|x|^{-(m+1)/2}$ (like $|x|^{-(m-1)/2}$ for windows). For $V=0$ the law of large numbers is not new
(\cite[(1.4)]{SW19}, \cite[(1.6)]{BW18}, both from \cite[Theorem~3]{NS16}). No new method is claimed: the proof is the
lower-deviation step of \cite{NS09}, as in (13). Gaussian isoperimetry was used for window ensembles on closed
manifolds by Muirhead and Wigman \cite[Theorem~1.6]{MW26b}, for the volume of excursion sets in balls rather than for
the count. The analytic inputs (H\"ormander's pointwise Weyl law at order zero, a Plancherel--P\'olya inequality from
interior elliptic estimates, and local convergence in law) are standard. Because no derivative version of the local Weyl
law is used, every window width $\eta\to\infty$, $\eta=o(T)$, and every potential $V$ are allowed. The optimality for
$\alpha=0$ uses the positive ground state and the Gaussian correlation inequality \cite{Roy14,LM17}, as in (13).
```

**7.5 N095, "Still open".** Insert after "the upper tail at speed $d^{m/2}$ for the real algebraic ensembles of (15);":

```latex
for the band-limited ensembles of (16): the upper tail, the optimality of the speed $D_T$ for $0<\alpha<1$ and for
windows (every function in these ensembles changes sign, so the shift along the ground state is not available), windows
of bounded width $\eta=O(1)$, including single eigenvalue clusters, where even the local limit needs hypotheses on the
geodesic flow \cite{CH15}, and the nodal lower concentration property of the limit fields themselves
\cite[\S2.1.3]{BMW19};
```

**7.6 N095, audit record and proof disclosure.** In the "Audit record" line, replace
"item (15): \texttt{targets/kodaira-lower-tail/AUDIT.md}.\\" by

```latex
item (15): \texttt{targets/kodaira-lower-tail/AUDIT.md}; item (16): \texttt{targets/bandlimited-lower-tail/AUDIT.md}.\\
```

The proof-disclosure line already on the sheet stays as it is.

**7.7 N095, bibliography.** Volume, issue, pages and DOIs were checked against Crossref on 2026-12-21; the arXiv
numbers against the PDFs I downloaded. Replace the existing `BMW19` entry by the first entry below, and add the others:

```latex
\bibitem{BMW19} D.~Beliaev, S.~Muirhead, I.~Wigman, \emph{Mean conservation of nodal volume and connectivity measures for Gaussian
ensembles}, Adv.\ Math.\ \textbf{378} (2021), 107521, DOI 10.1016/j.aim.2020.107521; arXiv:1901.09000.
\bibitem{Hor68} L.~H\"ormander, \emph{The spectral function of an elliptic operator}, Acta Math.\ \textbf{121} (1968),
193--218, DOI 10.1007/BF02391913.
\bibitem{SW19} P.~Sarnak, I.~Wigman, \emph{Topologies of nodal sets of random band-limited functions}, Comm.\ Pure
Appl.\ Math.\ \textbf{72} (2019), no.~2, 275--342, DOI 10.1002/cpa.21794; arXiv:1510.08500.
\bibitem{BW18} D.~Beliaev, I.~Wigman, \emph{Volume distribution of nodal domains of random band-limited functions},
Probab.\ Theory Related Fields \textbf{172} (2018), no.~1--2, 453--492, DOI 10.1007/s00440-017-0813-x; arXiv:1606.05766.
\bibitem{CH15} Y.~Canzani, B.~Hanin, \emph{Scaling limit for the kernel of the spectral projector and remainder
estimates in the pointwise Weyl law}, Anal.\ PDE \textbf{8} (2015), no.~7, 1707--1731, DOI 10.2140/apde.2015.8.1707;
arXiv:1411.0658.
\bibitem{EGK26} S.~Eswarathasan, A.~Greenleaf, B.~Keeler, \emph{Pointwise Weyl laws for quantum completely integrable
systems}, Forum Math.\ (2026), DOI 10.1515/forum-2025-0485; arXiv:2411.10401.
\bibitem{MW26b} S.~Muirhead, I.~Wigman, \emph{Sign-balance of random Laplace eigenfunctions}, arXiv:2604.22567 (2026).
```

(The constructor's `SW19` entry lacked issue, pages and DOI. `Roz`, `Pri26`, `RV19`, `BMR20`, `McA26`, `NS09`, `NS16`,
`Roy14` and `LM17` are already on the sheet.)

**7.8 N092, "Our progress" (one sentence, replacing "No progress yet." in the section).** It uses the N092 keys:
`SW19` and `BW18` are already in its bibliography, so no new entry is needed.

```latex
Reading (i) holds for windows of growing width, with an exponential lower tail and for every potential: for every
smooth metric $g$ on $\mathbb S^2$ of area $4\pi$ and every real $V\in C^\infty(\mathbb S^2)$, if $f=\sum\xi_j\varphi_j$
over the eigenvalues $\lambda_j$ of $-\Delta_g+V$ in $[(\sqrt\lambda-\eta)^2,\lambda]$, with $\eta=\eta(\lambda)\to\infty$
and $\eta=o(\sqrt\lambda)$, then $\E|N(f)/\lambda-a|\to0$ and, for every $\varepsilon>0$,
$\P\{N(f)<(a-\varepsilon)\lambda\}\le e^{-c\eta\sqrt\lambda}$ for all large $\lambda$, with $c>0$ independent of $\eta$
(N095, item (16)); for $V=0$ the law of large numbers was known \cite[(1.4)]{SW19}, \cite[(1.6)]{BW18}, while windows of
bounded width, in particular single clusters, and the upper tail remain open.
```

If the N092 header line "\textbf{Our progress:} No progress yet." is updated too, the natural text is "partial result
(reading (i) for windows of growing width, with an exponential lower tail; see \emph{Our progress})".

---

## 8. Progress log (PT)

- 2026-12-21 08:53 PST — started; md5 of constructor_A.md recorded (ca16b0caf681c4bde748f19167ca8fac, 988 lines); skeleton written.
- 2026-12-21 09:10 PST — Hörmander (clean scan), Lemma W, Lemmas E/PP, §§5–10, Proposition I, BMW and Mehler–Heine checked;
  SW, CH15, CH18, BW18 read. Sections 1–4 written (verdict provisional VALID WITH FIXES; F1–F3, R1–R7).
- 2026-12-21 09:21 PST — numerics done: constructor's code rerun (identical output); own checks on S² (closed form, with
  negative controls), flat T², and S² with V = 40z² (Galerkin). Section 6 written.
- 2026-12-21 09:27 PST — literature section (§5) written: arXiv API (22 queries), OpenAlex citing works of SW, NS16,
  BW18, Pri26, BMW (199 works), web search; MW26, McAuley, the sign-balance paper and BW18 re-read.
- 2026-12-21 09:32 PST — EGK26 §1.4.2 and Wigman's survey checked; F4 added (sign-balance paper, EGK26); §4.4–4.5
  rewritten with the exact formulas of §8–§9 (re-derived); C13 and C14 rows closed. md5 of constructor_A.md unchanged.
- 2026-12-21 09:34 PST — §7 (LaTeX) written; bibliographic data checked against Crossref (Hö68, SW19, BW18, BMW, CH15,
  EGK26).
- 2026-12-21 09:37 PST — coordinator's note handled.
  - Hörmander re-read on the rendered journal pages: pp. 193–194 (hypotheses, Theorem 1.1), 204–205 (§3 hypotheses on
    A), 212 (Theorem 4.4), 214–215 (§5, Theorem 5.1 with the diagonal bound (5.3), and the proof via A = P̂^{1/m}).
    The V ≠ 0 case is covered by text I opened (§4.1).
  - BMW: the misprint 𝒩(F; R) → 𝒩(Φ_L) is confirmed, and the hypotheses are verified for Φ_T = f_T/s_T, as in the
    constructor's Corollary 12.2 (§4.7).
- 2026-12-21 09:38 PST — audit finished. Verdict VALID WITH FIXES (F1–F4, R1–R7). md5 of constructor_A.md at the end:
  `ca16b0caf681c4bde748f19167ca8fac` (988 lines), **unchanged** since the start. code_audit_A/ has 6 small files and no
  bytecode. Nothing was left unchecked among the task's items 1–11. The constructor's R ↔ atlas order and the Galerkin
  numerics were re-derived rather than trusted.
