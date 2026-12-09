# Paper audit 2, version 2 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; the report of paper auditor 1 for version 2 and its scratch directory were not
read). Version audited: `main.tex` md5 6456fde1d20cd480114a2c12c71c446c, `main.pdf` md5 d084f751d2a1cbeeb4feeaec2c0e9480
(30 pp.; both checked at the start and at the end); source and code as in commit b6464f15. Version 1 (20 pp., source
commit dffa07a0) is final; the changes were read from the text diff `git diff dffa07a0 b6464f15 -- main.tex` only.
Scratch code: `paper/reflectionless-products/code_audit2_v2/`. Records read: `targets/ROLES.md`, `STATUS.md`,
`targets/reflectionless-products/AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md`,
`blind_statements_B.md`, the first-pass `blind_reconstruction.md` (§0, §5), and the source `data/src/P111/main.tex`.

Status: FINAL (2026-12-09).

## Verdict

**PASS WITH FIXES.** One required fix, wording only. The new §1.7 (Verification) says that both first-pass checks
confirmed Theorem D and Corollary E. However, the first-pass blind reconstruction proved only a dimension bound for the
equally spaced members in Theorem D(iii), and the precise formulation of Corollary E is the paper's own (Fix 1).

I found no error in any new statement, proof or constant, and no numerical claim that disagrees with the outputs. The
2.1·10⁻⁹ deviation in §9.3(i) is a quadrature error of the script, not an error of the Beta form. A quadrature-free
evaluation agrees with the Beta form to 10⁻⁴⁷ (§2.3). All 16 scripts reproduce their stored outputs byte for byte. The
fresh build is clean (30 pages), and the author line, metadata and acknowledgment are as required.

## Required fix

### Fix 1 (§1.7 Verification: what the first pass confirmed)
Location: `main.tex` l. 282 (PDF p. 7, §1.7), the second sentence of the paragraph.

Old text:

    In the first pass both checks confirmed Theorems~\ref{thm:A}, \ref{thm:C}, \ref{thm:D} and~\ref{thm:F}, Corollary~\ref{cor:E} and Propositions~\ref{prop:B}, \ref{prop:G} and~\ref{prop:H}.

New text:

    In the first pass both checks confirmed Theorems~\ref{thm:A}, \ref{thm:C}, \ref{thm:D} and~\ref{thm:F}, Corollary~\ref{cor:E} and Propositions~\ref{prop:B}, \ref{prop:G} and~\ref{prop:H}, with two qualifications: for the equally spaced members in Theorem~\ref{thm:D}(iii) the reconstruction proved only an upper bound on their dimension, and their exact description was confirmed by the audit only; and the precise formulation of Corollary~\ref{cor:E} is ours, made at the request of the audit.

Reason. Theorem D(iii) states that the equally spaced members are reflectionless if and only if w_{i+2} = w_i, a linear
subspace of dimension 3 or 2. The first-pass blind reconstruction (`blind_reconstruction.md` §5, H4, part (iv)) proves
only that these members form "a linear piece of dimension 1 + dim ker J_y ≤ N − 1". It shows λ^y_1 ≠ 0 but not
λ^y_j ≠ 0 for all j ≠ 0, N/2, which needs Lemma 4.2 and Proposition 4.3. The version-1 record agrees:

- `STATUS.md`, row "Prop. 4.3": "blind H4 gave only the dimension bound";
- flagged item 2, the same statement;
- row "Cor. E": "constructor Cor. 3.6; hostile F3 … formulation and Hausdorff-measure proof by the writer".

The first-pass audit asked for the precise statement (F3: "state 'no finite list' precisely"). The blind reconstruction
does not mention "finite list". The mathematics of D(iii) and E is correct and unchanged from version 1, where both paper
audits verified it line by line, so only the description of the verification is affected. Version 1 had no verification
paragraph, so this sentence is new text.

No other fix is required.

## 1. Mathematical correctness of the new proofs (focus 1)

Each item was re-derived by hand. Numerics are my own scripts, evidence only.

**Field of t_+^{β/2} (Theorem I, Lemma 8.3): correct.**

- Admissibility: every t ≠ 0 is admissible, and 0 is admissible if and only if γ > β−1.
- Scaling: W_γ(λt) = λ^p W_γ(t) + (λ^p − 1)/p with p = 1+γ−β, so W_γ is constant on (0,∞) if and only if A(γ) = 0, and
  then W_γ = −1/p there.
- Value: for γ = β/2, −1/p = −2/(2−β), and directly W(0) = −∫_0^1 τ^{−β/2}dτ = −2/(2−β), so the value holds on [0,∞).
- (H1) holds for γ = β/2.
- Zeros of A: A(γ) = 0 on (−1, β) only at β/2−1 and β/2, because of the factor sin(π(β/2−γ))/sin(π(β−γ)) in the Gamma form
  (the pole is at β−1). This gives Theorem I(iii) together with Proposition G.
- Independent check (`beta_form_highprec.py`, (4)): W_{β/2}(1) = −2/(2−β) to 10⁻⁴⁹ for β ∈ {0.05, 0.3, 0.5, 0.8, 0.95}.
  W(1) is computed there by geometric series, without quadrature and without the paper's integration by parts.

**Screening identity (Lemma 8.5): correct.**

- The Mellin computation on the strip 0 < x < β/2 is right, and Fourier uniqueness applies.
- Independent check (`screening_balance_kappa.py`, (1)): the identity holds to 3·10⁻³¹ at 12 points, with
  β ∈ {0.25, 0.6, 0.9} and t ∈ {0.003, 0.3, 2.5, 17}. The singular point is integrated in the offset variable.

**Theorem J: correct.**

- Admissibility: −1 is admissible (the density is at distance 1, and k(0) = 0 removes the self-term), and so is every
  t ≥ 0. (H1) holds.
- On (0,∞) the field is constant by Theorem I and Lemma 8.5.
- Balance: W(−1) − W(t) = c_β B(1+β/2, β/2)(2βC/(2−β) − 1). It vanishes if and only if C = (2−β)/(2β), which gives both
  directions.
- Independent check (`screening_balance_kappa.py`, (2)): fields computed from the definition (1.3) for β ∈ {0.25, 0.6, 0.9}
  and C ∈ {½, 1, 3/2}·(2−β)/(2β) match the balance formula to 7·10⁻³¹. W(0.5) = W(3) to 1.4·10⁻³⁰.

**Theorem K (the rigidity argument under the (−β)-moment condition): correct.**

- Lemma 8.7: absolute convergence of Q_ν and Q_ν = 2ℓ_ν on mean-zero functions, under ∫(1+|τ|)^{−β}dν < ∞.
- (8.8): h_S = S − φ_S on [0,∞), and the sign argument gives Q_ν(h_S) = E(S) ≥ 0, so E(S) = ΛH(S).
- Lemma 8.9(a): the three regions give at most S^{1−β}N(S)², (2S)^{1−β}N(S)N(2S) and 2^βT(2S)H(S), and the factor 2 comes
  from symmetry.
- Lemma 8.9(b): N(S) = o(S^β).
- Lemma 8.9(c): see §2.4.
- The proof: Λ ≥ 0; Λ > 0 leads to N(2S)² ≥ cS^βN(S/2) with c = Λ/(8(1+2^{1−β})), contradicting (c); Λ = 0 forces ν×ν to
  be concentrated on the diagonal.
- The last statement (Abel summation), Remark 8.10(a)–(c), and the absence of (H1) are all correct.

**Theorem L (the IVT argument for κ\*, and admissibility at the atoms and at 0): correct.**

- Lemma 8.11: (H1) holds if and only if κ > β/2; each atom is admissible.
- The point 0 carries no mass, so constancy ν-almost everywhere concerns only the atoms. (Also, 0 is admissible exactly
  when κ > β, which is not needed.)
- Scaling: (D_λ)_*ν = λ^{−κ}ν gives W(λt) = λ^{κ−β}(W(t)+1). Here the only atom in (1/λ, 1] is 1, with mass 1.
- D(κ) = (λ^{κ−β}−1)W(1) + λ^{κ−β} is continuous on [β, 1+β), with D(β) = 1 and D → −∞ as κ → 1+β, since W(1) → −∞
  through the renormalised far atoms. The IVT gives κ ∈ (β, 1+β).
- The two-directional induction is right.
- (iii): κ < β follows from Theorem K, and κ = β from a_{j−1} = a_j + 1.
- Independent check (`screening_balance_kappa.py`, (3)): W(1) is summed as a binomial series in n with closed-form
  geometric sums over j, a different method from `code/`. κ\* = 1.27094647737428118 (β = 0.5, λ = 2), 1.22643381551995099
  (β = 0.3, λ = 30) and 1.41243788264731878 (β = 0.8, λ = 1.25) agree with `check_geometric_hyperplanes.py` in all
  18 digits. At κ\*, direct sums over the atoms (renormalised bracket computed without cancellation) give the same field
  at λ^{−i}, |i| ≤ 3, to 2.4·10⁻³⁰. The value equals the fixed point r/(1−r), r = λ^{κ\*−β}.

**Proposition M, Fourier proof: correct.**

- For |τ| ≤ 1, |Lφ(τ)| ≤ (2 + β + β/(2−β))‖φ‖_* ≤ 4‖φ‖_*.
- The far bound and the η_R cut-off argument with ν([−R,R]) = o(R^{1+β}) are right.
- The symbol is m(ξ) = m(1)|ξ|^β, and ψ = 2πθ(−·)/m ∈ C_c^∞(ℝ∖{0}) gives Lφ = θ̂.
- ν is tempered, ν̂ is supported in {0}, ν is a polynomial times m_1, and restricted growth forces the polynomial to be a
  constant c ≥ 0.

**Fall's theorem (Remark 8.13(a)): exact hypotheses checked against the source.**

- Source: arXiv:1407.5934, Theorem 1.1 with the definitions of §2; Proc. Amer. Math. Soc. 144 (2016), no. 6, 2587–2592,
  doi:10.1090/proc/13021, confirmed by the DOI metadata.
- Fall: "Every s-harmonic function in ℝ^N is affine, and constant if s ∈ (0,1/2]". Here s-harmonic means u ∈ 𝓛¹_s
  (∫|u|(1+|x|^{N+2s})^{−1} < ∞) with ∫u(−Δ)^sφ = 0 for all φ ∈ C_c^∞. This matches the paper's paraphrase.
- The mollification argument is right: ν_ε ∈ 𝓛¹_{β/2} by restricted growth, and Fubini is justified by Lemma 8.2(a). The
  identity ρ̌_ε∗Lφ = L(ρ̌_ε∗φ) holds, and σ = β/2 < 1/2.
- The normalisation remark after Lemma 8.2, L = (β/C_{1,β/2})(−Δ)^{β/2}, agrees with Fall's (2.1).

**Also correct:** Remarks 8.4, 8.6(a)–(c) (the half-line Poisson kernel), 8.10 and 8.12(a)–(b), including the involution
q ↦ 1/q, V(λt) = λ^{−β/2}V(t), and the vague limit (log λ)ν_{λ,κ} → t_+^{κ−1}dt.

## 2. New write-ups not covered by the second-pass checks (focus 2)

All are verified. None needs a label or removal.

**2.1 Lemma 8.1 (local pointwise criterion).**

- Tonelli gives ∫_I|k(t−τ)|dν(τ) < ∞ for ν-almost every t ∈ I.
- Interior points are admissible, since |k(t−τ)| ≤ dist(t, ℝ∖I)^{−β} off I. Countable exhaustion of O finishes the first
  claim.
- The bound (farbound) on W^{(J)}_ε is ν-integrable over supp g by the hypothesis.
- Dominated convergence and Lemmas 3.2 and 3.1(a) then give ℓ_ν(g) = −∫g(W_ν + C_J)dν = −∫gW_νdν.

**2.2 Lemma 8.2 (derivative of the field).**

- (a): |Lφ| ≤ 2β(|τ|/2)^{−1−β}‖φ‖_{L¹} for |τ| > 2A.
- (b), Lebesgue-almost every point admissible: ∫_a^b∫_{|τ−t|<1}|t−τ|^{−β}dν dt ≤ (2/(1−β))ν([a−1,b+1]).
- (b), local integrability and Fubini: the near bound |t−τ|^{−β} + 1 holds for |τ| ≤ 2A+2. The far bound
  2^{1+β}βA|τ|^{−1−β} holds for |τ| > 2A+2, where every point between −τ and t−τ has modulus ≥ |τ|/2.
- (b), the formula: ∫k(−τ)𝟙φ′dt = 0. Then ∫k(t−τ)φ′(t)dt = ∫_0^∞u^{−β}ψ_τ′(u)du, and integration by parts with vanishing
  boundary terms gives −Lφ(τ).

**2.3 Lemma 8.3, Beta form, and the 2.1·10⁻⁹ deviation: resolved.**

- The derivation of both Beta forms (on (β−1, β) and on (−1, β−1)) and of the Gamma form is correct.
- Series evaluation (`beta_form_highprec.py`, 50 digits): W_γ(1) is computed with no quadrature. The parts are
  ∫_0^1 = B(γ+1, 1−β); ∫_1^2 is mapped by τ = 1/(1−v) to ∫_0^{1/2}(1−v)^{−p−1}(1−v^{−β})dv and summed as binomial series;
  ∫_2^∞ = −Σ_n (β)_n/n!·2^{p−n}/(n−p). All series converge geometrically.
- Result at γ = 0.2925, β = 0.3: W(1) + 1/p = −38.31313390914351568186254, equal to the Beta form to 8.6·10⁻⁵⁰ and to
  the Gamma form to 3.4·10⁻⁴⁹.
- Over the 21 points of `check_powerfield_beta_form.py`: maximum deviation 2.6·10⁻⁴⁸.
- At γ = β − 10⁻², β − 10⁻³, β − 10⁻⁵: at most 5·10⁻⁴⁶.
- On (−1, β−1), 15 points: 5·10⁻⁴⁹.
- Cause (`beta_form_quad_artifact.py`): at that point p = 0.9925, and the script's far integrand behaves like −βu^{−p}.
  After the substitution u = w⁴⁰/2 this is still a w^{−0.7} singularity. The quadrature's own error estimate there is
  1.0·10⁻⁹, and the observed deviation is 2.04·10⁻⁹. Subtracting −βu^{−p} analytically (its integral over (0,1/2) is
  −β2^{p−1}/(1−p)) and integrating the remainder with the same rule gives agreement to 6·10⁻³⁰.
- Conclusion: the Beta form is exact, and the paper's description in §9.3(i), "where the quadrature is hardest", is
  accurate.

**2.4 Lemma 8.9(c), scale selection.**

- With S_j = 4^jS_0 one has 2S_j = S_{j+1}/2, so the assumed inequality at S = S_j reads x_{j+1}² ≥ cS_0^β4^{jβ}x_j.
- With b = cS_0^β4^{−2β} and x_j = b4^{jβ}y_j, this is exactly y_{j+1}² ≥ y_j.
- By induction log y_j ≥ 2^{−j}min(log y_0, 0), so y_j ≥ ½ eventually.
- Then x_j(S_j/2)^{−β} = by_j(2/S_0)^β ≥ (b/2)(2/S_0)^β > 0, contradicting (b).
- The choice of S_0 with N(S_0/2) > 0 is needed for y_0 > 0 and is made.

**2.5 Remark 6.1(c).** Correct and consistent with Lemma 8.3: only the renormalised field exists for β−1 ≤ γ < β; there
the field is constant on (0,∞) only for γ = β/2, where (H1) holds. Since β/2−1 < β−1, 0 is not admissible for
Proposition G's measure.

## 3. Consistency (focus 3)

**Abstract and §1.1.** The new results are described accurately:

- the half-space power density, credited to the classical σ-harmonicity of x_+^σ;
- the hyperplane plus a half-space density, neither absolutely continuous nor singular;
- hyperplanes accumulating at a hyperplane;
- the half-space rigidity under a moment condition;
- constant field almost everywhere implies a multiple of the Lebesgue measure.

The list of open questions is updated: full support, growth rates on a half-space, gaps.

**§1.4–§1.6.** The statements of Theorems I–L and Proposition M agree with §8. The remark after Theorem L marks the
numerical uniqueness of κ\* as unproved. The relation between Theorems K and F is described correctly (Remark 8.10(a)).

**Problems and conjecture.**

- Problems 2 and 4 are marked "answered", with their numbers kept.
- Problem 1 now refers to Proposition M.
- The comment on Problem 3 covers Theorems J and L.
- New Problem 6 (growth on a half-line) is consistent with Theorem K (no O(R^a), a < β) and with the examples (R^{1+β/2};
  R^κ with κ ∈ (β, 1+β), numerically in (1+β/2, 1+β)).
- Conjecture 1 is stated as a conjecture, with sharpness by Theorem I. The stronger question is correctly called stronger.
- The Mellin heuristic is labelled as not rigorous and not used.

**Numbering and cross-references.** From the fresh build's `main.aux`:

- Lemmas 8.1, 8.2, 8.3; Remark 8.4; Lemma 8.5; Remark 8.6; Lemma 8.7; (8.8); Lemma 8.9; Remark 8.10; Lemma 8.11;
  Remarks 8.12, 8.13;
- §9.1–§9.3; Problems 1–6; Conjecture 1.

There are no undefined references, and the references checked in §8 and §9 point to the intended results.

**Credits.**

- The classical σ-harmonicity is credited in the abstract, §1.5 and Remark 8.4.
- I checked the locators against the sources. In arXiv:1710.11567, (2.15) is the half-space statement and cites "Section
  2.4 in [23]", the Bucur–Valdinoci book. The blow-up remark follows (2.19), and Difference 2.8 contains the statement
  about x_+^{s−1}.
- arXiv:1504.08292 §3.4 is "An s-harmonic function" (Theorem 3.4.1, x_+^s), consistent with the bibliography note
  "Section 2.4 of the book … is Section 3.4 of arXiv:1504.08292v10".
- The publisher's page of the [AV] book lists it as volume 33 of the series, which resolves the open item in `STATUS.md`.
- The half-line Poisson kernel is credited as classical, via [BGR].

**Verification paragraph (§1.7).** The first-pass sentence needs Fix 1. The second-pass sentences agree with
`AUDIT.md`, `audit_hostile_B.md` (no fatal finding; S1 attribution; m1 relation of K and F) and
`blind_reconstruction_B.md`. The blind reconstruction of the second pass worked from statements only
(`blind_statements_B.md`).

**Consistency with JNRT.** The paper's definition of "reflectionless" is that of JNRT (`data/src/P111/main.tex`
l. 420–427): diffuse, restricted growth at infinity, zero pairing, and no s-growth bound. All new examples have
restricted growth, and all violate the "nice" bound μ(B(x,r)) ≤ Λr^s:

- the measure of Theorem I at large r, since d + β/2 > s;
- those of Theorems J and L at small r, since they contain hyperplanes.

This agrees with [JN2, Proposition 3.3] as cited in §1.2.

**§9.3 (i)–(k).** Every number agrees with the stored and rerun outputs. Examples: 1.5146·10⁻²⁸ ≤ 1.6·10⁻²⁸;
2.21·10⁻²⁹; 2.8·10⁻¹⁶ and 2.04·10⁻⁹; 5.68·10⁻²⁹; ±0.467258 / 0.417313 / 0.319848; 5.76·10⁻¹⁶ and 2.53·10⁻¹⁵;
κ\* = 1.27094647737; 2.02·10⁻²²; the κ\* − 1 − β/2 table; −1.76·10⁻²³, −8.89·10⁻²⁴, 0.0253202647, 0.007086349324;
−7.48338444629, −2.31272456247; 8.75·10⁻¹² ≤ 8.8·10⁻¹².

## 4. Scripts (focus 4)

All 16 scripts in `code/` were rerun on a copy of the directory. Settings: `nice -n 10`, `timeout 600`, two jobs in
parallel, single-threaded BLAS. Every script exited with status 0, and every output is byte-identical to the stored
`*_output.txt`:

- `check_atom_and_density.py`, `check_atom_and_density_pairing.py`;
- `check_free_field.py`, `check_free_field_polynomials.py`;
- `check_geometric_hyperplanes.py`, `check_geometric_hyperplanes_boundary.py`, `check_geometric_hyperplanes_pairing.py`;
- `check_global_uniqueness.py`, `check_periodic_families.py`, `check_power_densities.py`, `check_powerfield_beta_form.py`;
- `check_reduction_halfline_fourier.py`, `check_three_periodic.py`;
- `periodic_tools.py`, `slab_atom.py`, `slab_atom_check.py`.

Scratch scripts in `code_audit2_v2/`, each with its output file:

- `beta_form_highprec.py`: the Beta form at 50 digits without quadrature;
- `beta_form_quad_artifact.py`: the origin of the 2.1·10⁻⁹;
- `screening_balance_kappa.py`: Lemma 8.5, Theorem J and κ\*, at β values not used in `code/`.

## 5. Author line, acknowledgment, hygiene (focus 5)

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 43) and `pdfauthor={Curated by Paata Ivanisvili}` (l. 5)
  are as required. Both PDFs report Author "Curated by Paata Ivanisvili".
- The acknowledgment (l. 1194) is exactly the required sentence, checked in the source and on the rendered last page.
- There are no e-mail addresses, affiliations or addresses, and no company names outside the required acknowledgment
  sentence (source, rendered pages and code checked).
- The companion preprints [RG] and [SM] carry the required author line.

## 6. Build (focus 6)

- A copy of `main.tex` was built in `/tmp/audit2v2_build/` with pdflatex, four passes, each exiting with status 0.
- `main.log` contains no warning, overfull or underfull box, undefined reference or error.
- The output has 30 pages, the same page count and metadata (Title, Author) as the stored `main.pdf`.
- The new PDF's md5 (429153522509f58f5a059da3ccadb00b) differs from the stored one, as expected for a new build. The
  two PDFs were not compared, per the instructions.

## 7. Optional suggestions

1. §9.3(i), after "where the quadrature is hardest": add "; a quadrature-free series evaluation of $W_\gamma(1)$ agrees
   with the Beta form to $10^{-47}$ at all $21$ points". This records that the deviation is a quadrature error.
2. §1.4, l. 213: "Theorems~\ref{thm:I}, \ref{thm:J} and~\ref{thm:L} answer the first question negatively and the second
   positively." could read "Theorems~\ref{thm:I}, \ref{thm:J} and~\ref{thm:L} answer the first question negatively, and
   Theorem~\ref{thm:J} answers the second positively."
3. §1.7: "The audit found no mathematical error in the second pass;" could read "The audit found no fatal or serious
   mathematical error in the second pass;". Its minor findings included a missing condition, H(R) > 0, in the
   constructor's virial lemma, which the paper handles ("Since H(S) > 0 for large S").
4. `STATUS.md` (not the paper): flagged items 1 ([BV] section mapping) and 2 ([AV] series volume) can be closed (see §3).
   The docstrings in `code/` still use record names (B1, L2.1, …); this is harmless.

## Confirmation round (version 2, revision 1)

Checked 2026-12-09. Version checked:

- source commit cbdcf906;
- `main.tex` md5 03e358babd4e8695467d7a9a9c014223 (the working tree equals the commit);
- `main.pdf` md5 ecd5df847dd55a6c4de08101ce49f852 (working tree, not committed; 30 pp.).

**Verdict: PASS.**

**What changed.** The text-only diff `git diff b6464f15 cbdcf906 -- paper/reflectionless-products/main.tex` changes
exactly two lines: l. 282 (§1.7) and l. 1190 (§9.3(k)). Nothing else in `main.tex` changed, and the diff of `code/` is
empty. `REVISIONS.md`, "Version 2, revision 1", describes exactly these changes.

**Fix 1: resolved.** The first-pass sentence at l. 282 is now my replacement text, verbatim. It renders correctly on
p. 7 of the rebuilt PDF, with the references to Theorem D(iii) and Corollary E resolved.

**The other auditor's F1 (same paragraph): no error.**

- The new sentence is "The audit found no fatal and no serious mathematical issue in the second pass; …".
- `audit_hostile_B.md` §1 lists no fatal finding.
- Its one finding labelled serious, S1, concerns attribution, not mathematics, and the same sentence names it as
  required.
- It lists nine minor findings, m1–m9, which matches "among nine minor fixes". The first of them, m1, is the relation
  between Theorems K and F.

**The other auditor's F2 (§9.3(k)): no error.**

- `check_geometric_hyperplanes_output.txt` tabulates D(κ) at κ = fβ only for β ∈ {0.3, 0.8} and λ ∈ {1.25, 2, 30}.
- For all six pairs, |D(β/2)| ≤ 9.0·10⁻²⁶, and D < 0 at f ∈ {0.02, 0.1, 0.25}.
- The claims still stated for all twelve pairs are in the main lines of the same output: D(β) = 1, one sign change, the
  location of κ\*, the field spread 2.02·10⁻²², and D > 0 on (β/2, β] (sampled).

**Build.** A copy of the committed `main.tex` was built in `/tmp/audit2v2_r1_build/`:

- four pdflatex passes, each exiting with status 0;
- `main.log` contains no warning, overfull or underfull box, undefined reference or error;
- 30 pages, with Author "Curated by Paata Ivanisvili";
- the same page count and metadata as the working-tree `main.pdf` (the PDFs were not compared).

The author line, `pdfauthor` and the acknowledgment are not in the diff and are unchanged.

No further fixes.
