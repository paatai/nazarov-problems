# Paper audit 2: `paper/nonsmooth-decay/`

**Paper.** *Failure of instantaneous smoothing for a degenerate evolution equation with Lipschitz nonlinearity*.
- `main.tex`: md5 `5c1e51d9b26d67d65365c1183d8d3792`, 832 lines.
- `main.pdf`: md5 `5976a98eb9970e0950ea60f8abe5f7ed`, 19 pages.
- `code/`: six scripts and five outputs.

**Auditor.** Paper Auditor 2, working independently; no other paper audit was read.
- Verification record consulted: `targets/nonsmooth-decay/AUDIT.md`.
- Scratch work and my own scripts are in `/tmp/aud2/`: `prof.py`, `own_thmA.py`, `own_power.py`, `own_92.py`, `own_thmB.py`. At most two cores were used.
- No git write command was run. This report is the only file written in the repository.

---

## 1. Summary

**What the paper does.** It asks how much of the instantaneous smoothing theorem of Nazarov and Zumbrun [NZ, Theorem 1.3] survives when the smooth nonlinearity is replaced by a Lipschitz one, (H_γ): 𝒢(0)=0, Lip 𝒢 ≤ γ. The main results are:

- **Theorem A** (A = diag(2⁻ⁿ)). For every γ > 0 there is a solution that:
  - satisfies ‖x(t)‖ ≤ εe^{−t} and ‖x‖_{H¹} ≤ ε;
  - is C^∞ except at t = 1, where it is neither differentiable nor Lipschitz;
  - has ‖x′(t)‖ ≍ (log 1/|t−1|)^{1/2}.
- **Theorem B.** The same phenomenon, with one singular time, holds for every bounded self-adjoint A with non-closed range and some positive spectrum. The construction uses spectral windows, with causal responses in case (P) and anti-causal ones in case (N).
- **Theorem C** (diag(2⁻ⁿ)). There is a solution whose non-Lipschitz times form a dense G_δ, uncountable, null subset of (1,2).
- **Proposition D and Corollary E.** For γ < 1, every bounded solution is Lipschitz if and only if Ran A is closed or A ≤ 0.
- **Further results:**
  - Theorem 8.3: W^{1,p}_loc regularity for γ ≤ γ_p, uniformly in A.
  - Theorem 9.1 and Corollary 9.2: power-law blow-up, and c/p ≤ γ_p^opt ≤ C/√p.
  - Corollary 10.3: Theorem A with 𝒢 ∈ C¹.
  - Remark 11.1: the spirals of the companion paper are C^{1,1} but not C².

**What I checked and found.**

1. **Numerics.**
   - I re-implemented the constructions of Theorem A, Theorem 9.1 (growing amplitudes) and Theorem B (cases P and N) independently of `code/`. My versions use a different quadrature, cancellation-free differences, more modes and all-pairs grids.
   - Every chord ratio is below the proved constant, and the decay and H¹ bounds hold.
   - The modulus at the singular time is visible in the components orthogonal to the clock: Theorem A's (log 1/h)^{1/2} growth, Theorem B's c·h·K(h)^{1/2} bound, and Theorem 9.1's power law with exponent 1−β.
   - The shipped scripts, rerun, reproduce their outputs byte for byte.
2. **Scope.** The scope statements are accurate.
   - The paper answers a Lipschitz analogue (its own *Question*) of the discussion in [NZ, §5].
   - It states explicitly and repeatedly that it does not solve the quoted NZ problem (smooth nonlinearities, bilinear model), and that that problem remains open.
   - It nowhere claims γ_p^opt ≍ p^{−1/2}; Remark 9.3(a) says the order is not known.
3. **Functional-analytic inputs.**
   - The Benedek–Calderón–Panzone theorem is stated in a correct standard form, and Lemma 8.2 verifies its hypotheses (L² bound, kernel off the support, Hörmander condition) with constants independent of A.
   - Johanis–Zajíček Theorem 34 (arXiv v2 numbering) is quoted faithfully, and its hypotheses hold for ℓ².
   - Kirszbraun–Valentine is stated correctly.
4. **Citations.**
   - All locators were checked against the sources, and the NZ quotation is verbatim.
   - **One bibliographic error:** [PZ2] is cited as a 2017 preprint, but it was published in J. Math. Anal. Appl. **475** (2019).
5. **Novelty.** I found no prior or later work that constructs non-smooth bounded solutions for Lipschitz nonlinearities in this equation. The novelty paragraph (§1.5) is suitably hedged and correctly separates new from known results.
6. **Compilation, metadata and writing rule.**
   - Three pdflatex runs give no errors and no warnings; the PDF has 19 pages.
   - The PDF author field is exactly "Curated by Paata Ivanisvili", and the creator and producer fields are empty.
   - The only company or lab names are in the mandated acknowledgment line, which occurs exactly once.

**I found no mathematical error.**

---

## 2. FINAL VERDICT

**PASS WITH MINOR REVISIONS.** One bibliographic correction is required (R1); everything else is optional.

---

## 3. Required changes

**R1. [PZ2] is a published paper, not a preprint** (`main.tex` l. 818–819).
- DOI registration metadata (doi 10.1016/j.jmaa.2019.02.030) gives J. Math. Anal. Appl. **475** (2019), no. 1, 190–202, with the same title and authors.
- Replace the entry with:

```latex
\bibitem{PZ2}
A.~Pogan and K.~Zumbrun, \emph{Reverse norms and $L^\infty$ exponential decay for a class of degenerate evolution systems arising in kinetic theory}, J. Math. Anal. Appl. \textbf{475} (2019), no.~1, 190--202; arXiv:1701.04443.
```

- The only locator used, [PZ2, §1], is the Introduction, which states the L^p boundedness (1<p<∞) and the L¹/L^∞ unboundedness (arXiv source l. 489–491). So no locator changes.
- After the change, recompile and update the md5 sums in `STATUS.md`.

---

## 4. Optional suggestions

**O1. Remark 3.4(a)** (l. 384). For 0 < t₀ < 1/2 the left increments in Theorem A(iv) at t₀ are defined only for h ≤ t₀. Suggested wording:

> For $0<t_0<1$, the function $t\mapsto x(t+1-t_0)$ is a solution with singular time $t_0$ and the same properties, with (iv) restricted to $0<h\le\min\{\frac12,t_0\}$.

**O2. "Lemma 8.2 is known".** The phrase appears at l. 150 ("The uniform $L^p$ bound is known \cite{PZ1,PZ2,Z1}"), l. 568 ("This is known: …") and l. 172 ("Lemma~\ref{lem:multiplier} is known \cite{PZ1,PZ2,Z1}").
- [PZ1, §4], [PZ2, §1] and [Z1, Lemma 1.3] give L^p boundedness for each fixed A, via the Mikhlin–Hörmander theorem.
- They do not state uniformity in A or the dependence C₀ max{p,(p−1)^{−1}}.
- Suggest "known in substance", as is already done for Proposition D, plus a short clause:

> (uniformity in $A$ and the dependence on $p$ are not stated there; they follow from the proof below, and also from the Mikhlin theorem for operator-valued symbols on Hilbert spaces, whose hypotheses $\|m_A\|\le1$, $\|\omega m_A'\|\le\frac12$ are uniform in $A$)

- In Hilbert spaces, uniformly bounded families of operators are R-bounded, which is why the Mikhlin route of [PZ1] is legitimate. The paper's remark that these bounds "are not the hypotheses of Theorem 8.1" is correct.

**O3. §12 "Smooth nonlinearities"** (l. 772). "small first derivative" should be made precise, and the status of [NZ, Remark 1.4] noted: it is a one-line remark ("by the same argument") with no separate proof. Suggested wording:

> By \cite[Remark~1.4]{NZ} (stated there without a separate proof), a nonlinearity of class $C^2$ with bounded derivatives, $\cG(0)=0$ and $\sup\|D\cG\|\le\frac14$ gives $C^1$ solutions, …

The use of Remark 1.4 with r = 1 in §1.3 and Remark 10.4(a) needs no caveat, because the H¹_loc statement is proved in the paper (Lemma 2.9, from NZ Steps 1–2).

**O4. `code/check_thmB.py`** (l. 98) prints the size check as "(proved bound eps = 2a = 1.0)". Section 7 compares the same number with the sharper bound (8/7)a = 0.5714 of Lemma 4.2. Consider aligning the script label with Section 7 and regenerating its output.

**O5. NZ Remark 1.2.** After Lemma 2.9, one sentence could recall [NZ, Remark 1.2]: the constant 1/4 can be replaced by any γ < 1, as sketched in a footnote there. Say that the paper uses only γ ≤ 1/4. The paper is correct as it stands.

**O6. Corollary 10.3.** One sentence could explain why the paper relies on [JZ]. JZ give a new proof because the proof of the earlier C¹ extension theorem of M. Jiménez-Sevilla and L. Sánchez-González (Math. Ann. **355** (2013), 1201–1219) "contains a serious flaw" ([JZ], Introduction; arXiv v2 source l. 131). The paper does not cite the 2013 paper, which is appropriate.

---

## 5. Verification record

### 5.1 Shipped scripts

- I copied `code/` to `/tmp/aud2/shipped/` and reran every script on two cores.
- All five outputs are byte-identical (`cmp`) to the shipped ones: `check_thmA_output.txt`, `check_thmB_output.txt`, `check_thmC_output.txt`, `check_power_output.txt`, `constants_output.txt`.
- Every number quoted in Section 7 and Remark 9.3(b) appears in these outputs.

### 5.2 Own numerics, independent of `code/`

**Implementation.**
- Profile ψ(v) = exp(−1/(v(1−v))) on (0,1).
- Z_ρ(τ) = ρe^{−ρτ}F_ρ(min{τ,1}) with F_ρ(u) = ∫₀^u e^{ρv}ψ(v)dv. F_ρ is computed by composite 24-point Gauss–Legendre quadrature on 4000 panels, with no trapezoid table and no interpolation.
- All differences x(s)−x(t) and g(s)−g(t) are computed in cancellation-free form (Gauss–Legendre on [s,t], `expm1`).
- Times are measured from the singular time, so that scales down to 2⁻⁵⁵ are resolved.
- Reproduced constants: m₁ = 0.07757846043434, J = 0.01170153391984, ∫ψ = 0.00702985840661, q* = 5.150·10⁻⁴. The profile ODE residual is about 10⁻¹².

**(a) Theorem A.** N = 60 modes, a = ε/2 = 0.5, Λ = γ₀a/(e m₁).

| test | γ₀ = 1/4 | γ₀ = 1 |
|---|---|---|
| sup ‖g′‖/‖x′‖, 474,001 points (uniform grid plus 4000 points per bump, n ≤ 56) | 0.249915 | 0.995462 (at t = 1 − 3.18·10⁻⁴) |
| max chord ratio over all 3,347,578 pairs of a 2588-point grid | 0.248902 | 0.991556 |
| close pairs, relative gaps 10⁻⁹ … 2 | 0.249915 | 0.995462 |
| pairs (s, ∞) | 0.013995 | 0.055976 |
| max ‖x(t)‖e^t (bound (1+1/(2√3))a = 0.644338) | 0.500005 | 0.500088 |
| ‖x‖_{H¹} (bound ε = 1) | 0.500028 | 0.500443 |
| (iv): min of full increment / (c·h·⌊log₂ 1/h⌋^{1/2}), 20,001 values h ∈ [2⁻⁵⁵, ½] | 41.8 | 10.56 |
| (iv), component orthogonal to e₀: left / (ΛJe⁻²hK^{1/2}); right / (c·h·K^{1/2}) | 1.0137; 1.2695 | 1.0137; 1.2695 |
| (v): min of shell ‖x′‖ / (c₁√log₂); max of ‖x′‖ / (c₂√log₂) | 1.509; 0.606 | 1.509; 0.603 |

How to read these results:
- My chord maxima agree with §7 (0.24992 and 0.99546), and so do the decay maxima (§7: 0.50009).
- **Non-Lipschitz modulus at t = 1** (γ₀ = 1):
  - The full increments are dominated by the clock: ‖x(1−h)−x(1)‖/h stays between 0.184 and 0.187 for h ≤ 2⁻⁸.
  - The component orthogonal to e₀, divided by h, grows from 6.81·10⁻³ at h = ½ to 2.82·10⁻² at h = 2⁻⁵⁵.
  - Divided by h(log₂ 1/h)^{1/2}, it levels off at 3.8–3.9·10⁻³. This is the predicted h(log 1/h)^{1/2} modulus.
  - The paper reports 6.8·10⁻³ → 2.36·10⁻² up to h = 2⁻³⁶ with 40 modes.
- Lemma 3.3 is nearly sharp in the free regime (ratio 1.0137), as its proof suggests.

**(b) Theorem 9.1** (amplitudes Λₙ = Λκⁿ, Λ = γa/(2^{11/4}e m₁), N = 60 modes).

For each case I computed:
- sup ‖g′‖/‖x′‖ on 200,001 points plus 3000 per bump;
- the chord ratio on all 2,396,955 pairs of a grid, on close pairs, and on pairs (s,∞);
- inequalities (9.2) and (9.3) on all 2,256,770 grid pairs with s < 1, with M = ⌊ν⌋ − 2 as in the proof.

| case | max chord ratio / γ | (9.2): min ratio (≥ 1) | (9.3): max ratio (≤ 1) | other |
|---|---|---|---|---|
| actual γ = 1 (κ−1 = 4.604·10⁻⁶) | 0.1487 | 1.0000908 | 0.4999 | max ‖x‖e^t = 0.500002 (bound (1+2^{−15/4})a = 0.537163) |
| actual γ = 1/4 (κ−1 = 2.878·10⁻⁷) | 0.1487 | 1.0000068 | 0.4999 | max ‖x‖e^t = 0.500000 |
| κ = 1.05, γ_κ = 100.48 | 0.1291 | 1.2193 | 0.4707 | slopes 0.9295 / −0.0698 (1−β = 0.9296, −β = −0.0704) |
| κ = 1.10, γ_κ = 137.29 | 0.1195 | 1.4244 | 0.4444 | 0.8623 / −0.1368 (0.8625 / −0.1375) |
| κ = 1.15, γ_κ = 162.74 | 0.1164 | 1.5313 | 0.4207 | 0.7981 / −0.2009 (0.7984 / −0.2016) |
| κ = 2^{1/4}, γ_κ = 178.35 | 0.1157 | 1.5542 | 0.4037 | 0.7497 / −0.2492 (0.7500 / −0.2500) |

Notes:
- The slopes are least-squares fits of log‖x(1−h)−x(1)‖ and log‖x′(1−h)‖ against log h on [2⁻⁴⁸, 2⁻²⁰].
- In the moderate cases, over h ∈ [2⁻⁵², ½]: min increment/(c·h^{1−β}) ≥ 4.95 and min ‖x′‖/(c·h^{−β}) ≥ 3.31, so (9.1) holds.
- At the actual parameters, the minimum in (9.2) occurs as s, t → 1. There the clock bound e^{−s} − e^{−t̃} ≥ e^{−1}(t̃ − s) is asymptotically sharp. The minimum is strictly above 1, as the mean value argument predicts.
- These results agree with Remark 9.3(b), which reports at most 0.14 γ_κ for moderate κ and slope 0.7500 for κ = 2^{1/4}.

**(c) Theorem B** (my own diagonal model, built independently of `check_thmB.py`).
- λ₀ = 1, λ_k = 4^{−k}, b_k = (4/3)λ_k, k ≤ 20.
- Each window W_k, and W₀, carries three atoms (both endpoints and one random interior point) with random positive weights, so e_k is not an eigenvector.

| | (P), γ₀ = 1/4 | (P), γ₀ = 1 | (N), γ₀ = 1/4 | (N), γ₀ = 1 |
|---|---|---|---|---|
| max chord ratio / γ₀ (≈ 7.3·10⁵ grid pairs, close pairs, pairs (s,∞)) | 0.5665 | 0.5823 | 0.2795 | 0.2926 |
| max ‖x(t)‖/(a e^{−t/d₀}) (bound 8/7 from Lemma 4.2) | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| min full increment / (c·h·K(h)^{1/2}) | 375.7 | 91.2 | 1225.7 | 310.9 |
| min increment orthogonal to the clock / (c·h·K(h)^{1/2}) | 4.07 | 3.93 | 3.96 | 3.49 |

Notes:
- I verified α∂_tF_k + F_k = g_k by central differences, to 6·10⁻¹⁰ relative to Λb_kM₀, for both signs of α.
- The responses are causal in case (P) (support u ≥ −2b_k, with u = t − t₀) and anti-causal in case (N) (support u ≤ 2b_k), as stated after (4.2).
- The increment orthogonal to the clock, divided by h, grows by a factor of 3–6 from K(h) = 1 to K(h) = 20 (√20 ≈ 4.5).

**(d) Theorem C.** I did not re-implement it. The shipped `check_thmC.py` reproduces, and the proof was checked by hand (§5.3).

### 5.3 Proof check (by hand)

All arguments below were re-derived; none has a gap.

- **§2.**
  - Lemma 2.2 (reduction): the point 0 = x(∞) is added to the set before extending, and the extension uses Kirszbraun–Valentine with the same constant.
  - Lemmas 2.4–2.7: orthogonal series, disjoint shells, profile facts (a)–(d), and the spectral facts, including "Ran A closed ⇔ 0 is not an accumulation point of σ(A)".
  - Lemma 2.8: the energy identity, i.e. [NZ, Lemma 2.3].
  - Lemma 2.9: [NZ] Steps 1–2 (source l. 662–725) use only |𝒢(x)| ≤ |x|/4 and |Δ_τ𝒢(x)| ≤ ¼|Δ_τx|.
- **§3, Theorem A.**
  - Λ = γ₀a/(e m₁) together with the clock bound ae^{−1}|s̃−t̃| and the Λm₁-Lipschitz forcing gives Lemma 3.2.
  - Lemma 3.3 holds: free responses on the modes n ≤ N(s).
  - The size bound (1 + 1/(2√3))a ≤ ε and the H¹ bound hold.
  - (iv) and (v) hold with the stated constants.
  - Remark 3.4 (other singular times, bounded 𝒢) is correct; see O1 for the range of h.
- **§4, Theorem B.**
  - The windows are disjoint (b₁ < c₀ and b_{k+1} < b_k/2), and ρ = b_k/|α| ∈ [1,2].
  - (4.2) holds for both signs; in case (N), α∂_tF_k = Λb_k(ψ − Z_ρ)(σ).
  - Lemma 4.1: smoothness off t₀ in both cases.
  - Lemma 4.2: the chord bound via the projection π and the W₀ clock bound a e^{−T/c₀}/d₀; the size bound 8/7.
  - (iv) follows from ρJ_ρe^{−2ρ} ≥ q* and the reflection F_k(t,α) = F_k^P(2t₀ − t, |α|).
- **§5, Theorem C.**
  - The Lipschitz constant is ≤ γ₀/√3 because the g^{(j)} are orthogonal and Σ_j 4^{−j} = 1/3.
  - Size (1+1/6)a; H¹ via L²-convergence of the derivative series; increments at t_j.
  - The sets U_M are open and dense. L_∞ = ∩U_M is a dense G_δ, uncountable by Baire, and null by Lebesgue differentiation for Bochner integrals [DU, Ch. II].
- **§6.**
  - Proposition D(a): fixed-point decomposition, with Lip φ ≤ γ/(1−γ) and Lip Φ ≤ ‖A_R^{−1}‖/(1−γ).
  - Proposition D(b): the energy argument.
  - Corollary E: correct, including the injective case.
  - Example 6.1: recomputed; the jump of x₃″ is 2λ²e^{−t_k}.
- **§8.**
  - Lemma 8.2: kernel k_α, ‖K(t)‖ ≤ (e|t|)⁻¹, ‖K(t)−K(t′)‖ ≤ 4e⁻²|t−t′| min{|t|,|t′|}⁻² for t, t′ of the same sign, Hörmander constant 16e⁻², duality T_A* = T_{−A}. The Mikhlin bounds hold too, since |s|/(1+s²) ≤ ½.
  - Theorem 8.3:
    - Difference quotients give (𝒢∘x)′ = w with ‖w‖ ≤ γ‖x′‖ a.e., by weak lower semicontinuity.
    - B(t) is a rank-one measurable family.
    - The Neumann series converges in L² ∩ L^p, and z = z̃ by injectivity on L².
- **§9.**
  - Theorem 9.1, both branches of the ratio bound:
    - If κ^{2M} ≥ 2, the ratio is ≤ C*(1−κ^{−2})^{1/2} = γ, using κ⁵ < 2^{5/4}.
    - Otherwise κ^{ν+2} < 2^{7/4} and the clock gives ratio < γ.
  - The case analysis (a)/(b) for (9.3) is complete, including n′ > ν + 2.
  - Blow-up constant: c = ΛJe⁻³κ⁻¹.
  - Corollary 9.2: A = 0, 𝒢 = Id for γ ≥ 1; c*^{−1/2} = (2 ln 2)^{1/2}C* ≈ 388.0.
- **§10.** Lemma 10.1; Lemma 10.2 (S compact via the homeomorphism [0,∞] → S; continuity of D at x(1) from the N(t)^{−1/2} bound; strict derivatives at every point); Corollary 10.3 (see §5.5).
- **§11, Remark 11.1.** Re-derived from the definitions in [Iv1, §3] and the formula in [Iv1, Lemma 4.1(b)]:
  - x″(t_n⁺) − x″(t_n⁻) = εe^{−(n+1)L}q^{−2(n+1)}(kπ/L)(e_{n+2} − e_n).
  - ‖x″‖ ≤ Cεe^{−nL}q^{−2n} on each piece, which is uniform because e^{−L} ≤ e^{−2π²} < q².

### 5.4 Scope

- **The quotation** is verbatim from the second paragraph of [NZ, §5]: `data/src/P134/main.tex` l. 1782–1784, which is identical to arXiv:2203.14862v1. It is on p. 18 of the v1 PDF, which I downloaded to /tmp and checked.
- **Separation from the NZ problem.** The paper poses its own *Question*: in the Lipschitz class, which A admit bounded decaying solutions that are not Lipschitz near some time. It then says, at l. 78, in the abstract and in §12:
  - that it does not solve the quoted problem;
  - that for smooth 𝒢 all bounded solutions are smooth;
  - that its solutions are O(ε) in H¹;
  - that smallness has no intrinsic meaning in the Lipschitz class (scaling);
  - that the smooth/bilinear problem remains open.

  This is accurate and sufficiently emphasized.
- **"We answer this question completely for every γ ∈ (0,1)"** is correct (Theorem B together with Corollary E).
- **No claim γ_p^opt ≍ p^{−1/2}.**
  - The abstract and Corollary 9.2 give only c/p ≤ γ_p^opt ≤ C/√p.
  - Remark 9.3(a) says the order is unknown, and that the growth of C_p has not been determined.
  - The C_p ≍ √p of a blind reconstruction mentioned in the verification record is neither used nor claimed.
- **NZ statements used**, all checked against the source:
  - Theorem 1.3 and hypothesis (1.2);
  - Remark 1.1 (bilinear case for small sup|x|);
  - Remark 1.4 (C^r ⇒ H^r_loc/C^{r−1}_loc; see O3);
  - Lemma 2.3 (energy identity) and Appendix A (difference quotients in L²_loc);
  - from §5: the multiplier (iωA + Id)^{−1} is bounded on L^p for 1 < p < ∞ but not for p = 1 or ∞ (source l. 1779), and the forward-uniqueness remark.

### 5.5 Functional-analytic inputs

- **Benedek–Calderón–Panzone (Theorem 8.1).** The hypotheses are:
  - E is a Hilbert space and T is bounded on L²(ℝ;E) with norm ≤ A₀;
  - the kernel K is continuous in operator norm off 0;
  - T is given by the kernel off the support, for bounded compactly supported u;
  - the Hörmander condition holds with constant B.

  The conclusion is weak type (1,1) with constant ≲ A₀ + B, and ‖T‖_{p→p} ≤ C(A₀+B)(p−1)⁻¹ for 1 < p ≤ 2.
  - This is the standard vector-valued Calderón–Zygmund theorem ([BCP]; [RRT]; [Gr, §§5.3, 5.6]).
  - The (p−1)⁻¹ dependence comes from Marcinkiewicz interpolation (sublinear operator u ↦ ‖Tu‖_E) near p = 1, and Riesz–Thorin between p = 3/2 and p = 2.
  - The paper correctly stresses that no symbol condition is used.
  - In Lemma 8.2 the kernel is K(t) = ∫k_α(t)dE(α), obtained from the multiplication form of the spectral theorem. All hypotheses hold with A₀ = 1 and B = 16e⁻², independently of A.
- **Johanis–Zajíček, arXiv:2403.14317v2.**
  - Shared counter: Definition 16 = (LA_k), Example 20, Definition 22 = strict derivative, Definition 24 = condition (W), Theorem 33 = basic C¹ Whitney theorem, Theorem 34 = Lipschitz version (source l. 1016).
  - Theorem 34 says: suppose (X,Y) has (LE) and (LA1) with the same C ≥ 1, Ω is open and connected, A ⊂ Ω is relatively closed, and f is L-Lipschitz on A and satisfies (W) with G, sup‖G‖ ≤ L. Then there is a 16C³L-Lipschitz g ∈ C¹(Ω;Y) with g|_A = f and Dg = G on A.
  - For ℓ², (LE) holds with C = 1 by Kirszbraun–Valentine, and (LA1) holds by Example 20(b) (unconditional basis and a C^∞ Lipschitz bump).
  - The paper's application (X = Y = Ω = H, compact S, L = γ₀, γ₀ = min{1, γ/(16C³)}) is correct.
  - Its paraphrase of Definitions 22 and 24 is faithful, and it says that C is not explicit.
- **Kirszbraun–Valentine (Theorem 2.1).** Stated for arbitrary real Hilbert spaces, arbitrary S and the same constant, which is correct (Kirszbraun 1934 for finite dimensions, Valentine 1945 for Hilbert spaces; [BL, Ch. 1]).

### 5.6 Citations and bibliographic data

| entry | finding |
|---|---|
| [BCP] | Correct: PNAS 48 (1962), no. 3, 356–365. |
| [BL] | Correct: Colloquium Publications 48, 2000. |
| [DU] | Correct: Mathematical Surveys 15, 1977. Used for Lebesgue differentiation of Bochner integrals (Ch. II). |
| [Gr] | Correct: 3rd ed., GTM 249, 2014 (§5.3 Calderón–Zygmund decomposition; §5.6 vector-valued singular integrals). |
| [Iv1], [Iv2] | Titles match `paper/backward-uniqueness/main.tex` and `paper/smooth-backward-uniqueness/main.tex`; author "Curated by Paata Ivanisvili". Locators checked in Iv1: Theorem 1.1 (spiral, C¹), Theorem 1.2 (C¹), Lemma 2.2 (reduction), Section 3 notation (as recalled in §11), Lemma 4.1(b) (formula for x′), Proposition 6.1 (closed range), Proposition 6.2 (A ≤ 0). The one-line description of Iv2 matches its abstract. |
| [JZ] | Correct: J. Funct. Anal. 289 (2025), no. 9, Paper No. 111061; arXiv:2403.14317. Numbering cited as in arXiv v2. |
| [Ki], [Va] | Correct: Fund. Math. 22 (1934), 77–108; Amer. J. Math. 67 (1945), 83–93. |
| [MZ] | Correct: KRM 2 (2009), no. 4, 667–705. |
| [NZ] | Correct: KRM 15 (2022), no. 4, 729–752 (doi 10.3934/krm.2022012); arXiv:2203.14862. |
| [PZ1] | Correct: KRM 12 (2019), no. 1, 1–36 (doi 10.3934/krm.2019001). The title follows the journal ("singular"; the arXiv title says "degenerate"). In arXiv v2, §4 is "Solutions of general steady relaxation systems" and uses the Mikhlin–Hörmander theorem for L^p boundedness. Example 4.7 is the 7th statement of §4: Γ = diag(−e^{−n}), E = −I, forcings χ_{[e^{−(n+1)},e^{−n})} with disjoint supports give an unbounded L^∞ response. This matches the paper's description. |
| [PZ2] | **Incorrect: published, see R1.** The locator §1 is correct. |
| [RRT] | Correct: Adv. Math. 62 (1986), no. 1, 7–48. |
| [Z1] | Correct: proceedings *Theory, Numerics and Applications of Hyperbolic Problems II* (Aachen 2016), Proc. Math. Stat. 237, 2018, 691–714; arXiv:1612.06489. Volume number confirmed. Lemma 1.3 states "$\|(\Gamma_0\partial_x+\mathrm{Id})^{-1}\|_{L^p}<\infty$ for $1<p<\infty$, but not for $p=1,\infty$". |
| Jiménez-Sevilla–Sánchez-González 2013 | Not cited, which is appropriate (see O6). |

### 5.7 Novelty

**Searches.**
- Works citing [NZ]: none are listed in an open scholarly citation index.
- Works citing [PZ1]: ten, namely kinetic shock profiles for Boltzmann/Landau and binary mixtures, BGK decay, and the PZ/Z sequels and [NZ].
- Works citing [PZ2]: none listed.
- Web and arXiv searches on: degenerate Hilbert-space evolution equations with Lipschitz nonlinearities; non-differentiable or non-Lipschitz bounded solutions; Kirszbraun-based constructions of nonlinearities; follow-ups of [NZ], 2022–2026.

**Outcome.**
- Nothing found anticipates Theorems A–C, Theorem 9.1 or Corollary 9.2.
- The closest items are the companion preprints [Iv1, Iv2] (backward uniqueness) and the linear, discontinuous example [PZ1, Example 4.7]. The paper cites both and correctly distinguishes its results from them.
- §1.5 claims novelty only for A, B, C, 9.1 and 9.2, hedged ("As far as we can tell"), and classifies the remaining statements as known or elementary. I agree with this classification, subject to O2.

### 5.8 Compilation, metadata, writing rule

- **Compilation.** I compiled `main.tex` in `/tmp/aud2/build` (pdflatex, three runs).
  - No errors, warnings, overfull or underfull boxes, or undefined references; 19 pages.
  - Statement numbers match the cross-references used in this report (Lemma 3.3, Remark 3.4, Lemma 8.2, Theorem 9.1, (9.1)–(9.3), Corollary 10.3, Remark 11.1).
  - The text of the rebuilt PDF is identical to that of the shipped PDF.
  - The md5 sums of the shipped `main.tex` and `main.pdf` match `STATUS.md`.
- **PDF metadata.**
  - Title as in the paper; Author `Curated by Paata Ivanisvili`.
  - Creator, Producer, Subject and Keywords are empty.
  - The only other entry is the standard TeX engine banner.
- **Author line.**
  - The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no `\address`, `\email`, `\thanks`, `\curraddr` or `\urladdr`.
  - The first page and the running heads read "Curated by Paata Ivanisvili".
  - The companion entries [Iv1] and [Iv2] use the same form.
- **Writing rule.** I scanned `main.tex`, the PDF text, every file in `code/` and `STATUS.md`, case-insensitively, for names of technology companies, AI labs or their products, and for e-mail addresses and domains.
  - The only genuine hit is the mandated acknowledgment line: `main.tex` l. 781, once, as the last line before the bibliography, and once in the PDF text.
  - All other hits are false positives ("Mathematical").
  - The code and its outputs contain no such names.

## Re-review

**What was re-checked.**
- The revised `main.tex` (832 lines, md5 68ca4122fd25ad3848c0b86faa0cfdbf), the revised `main.pdf` (19 pages, md5 1e74e85c9ec6d5caf5ae2647f231c9cd), `REVISIONS.md` and `code/`.
- I compared the source word by word with the version audited above (md5 5c1e51d9…). There are 22 changed passages, and I checked each one in context.
- `REVISIONS.md` also lists changes made at the request of the other audit. I checked those passages on their merits, without reading that audit.
- Line numbers below refer to the revised `main.tex`.

### Re-review verdict: **PASS**

The required change is made exactly as requested. Each optional item I raised is either resolved or declined for an acceptable reason. None of the changed passages introduces an error. One optional wording point remains (S1 below); it affects no statement or proof.

### R.1 Required change R1 ([PZ2])

- The entry (l. 818–819) now ends: "J. Math. Anal. Appl. **475** (2019), no. 1, 190–202; arXiv:1701.04443."
- The title is unchanged and matches the published one. The arXiv number is kept.
- The locator [PZ2, §1] (l. 170 and l. 570) is unchanged and correct.
- The md5 sums in `STATUS.md` are updated.

**Resolved.**

### R.2 My optional items

- **O1, Remark 3.4(a) (l. 386).**
  - The text now reads: "…the same properties, with the times in (iv) and (v) restricted to $[0,\infty)$, that is, with $0<h\le\min\{\frac12,t_0\}$ in (iv) and $t\ge0$ in (v)."
  - This is what was needed. The shifted curve $x(\cdot+1-t_0)$ is a solution on $[0,\infty)$, and the increment and derivative estimates are unchanged by the shift. **Resolved.**
- **O2, "known in substance" (l. 150, 172, 570).**
  - Adopted at all three places:
    - l. 150 separates the bound for fixed $A$ [PZ1, PZ2, Z1] from its uniformity in $A$, which comes from the proof of Lemma 8.2;
    - l. 172 says "known in substance";
    - l. 570 begins "Lemma 8.2 is known in substance" and adds "The uniformity in $A$ and the dependence of the bound on $p$ are not stated there; they follow from the proof below."
  - My clause about the operator-valued Mikhlin theorem was not added, because the paper neither states nor cites that theorem. That is a reasonable choice, and the text is accurate without it. **Resolved.**
- **O3, "small first derivative" (§12, l. 776; also l. 154).**
  - The vague phrase is gone. The item "Intermediate regularity" now:
    - states the hypotheses of [NZ, Remark 1.4] for $r=2$ precisely ($\mathcal G\in C^2$, $\mathcal G(0)=0$, $\sup\|D\mathcal G\|\le\frac14$, $\sup\|D^2\mathcal G\|<\infty$);
    - says that the remark is stated without a separate proof;
    - makes the conclusion conditional ("granting it").
  - The question itself is now well posed and consistent. A $C^2$ map with $\sup\|D\mathcal G\|\le\frac14$ and bounded $D^2\mathcal G$ has $D\mathcal G$ globally $\alpha$-Hölder for every $\alpha\in(0,1]$. So these maps belong to the class the question asks about, and they are exactly the maps for which the answer is negative, granting Remark 1.4.
  - "For $\mathcal G\in C^1$ such solutions exist" is Corollary 10.3.
  - At l. 154, "a $C^1$ nonlinearity with $\mathcal G(0)=0$ and $\sup\|D\mathcal G\|\le\frac14$ gives $H^1_{\mathrm{loc}}$ solutions (Lemma 2.9)" is correct, because such a $\mathcal G$ is $\frac14$-Lipschitz by the mean value inequality. **Resolved.**
- **O4, `code/check_thmB.py`.**
  - Two lines changed:
    - the docstring now has $\|x(t)\|\le\frac87a\,e^{-3t/4}\le\varepsilon\,e^{-3t/4}$;
    - the printed label is "(proved bound (8/7) a = 0.5714)".
  - Both agree with Lemma 4.2 and Theorem B(ii), since $\frac87a=\frac47\varepsilon$, and with §7.
  - I reran the script on one core in `/tmp`.
    - The output is byte-identical to the new `check_thmB_output.txt`.
    - It differs from my first-audit rerun only in the four label lines.
  - The numbers still match §7:
    - chord ratios 0.132612 and 0.528668 in case (P), and 0.074829 and 0.308259 in case (N);
    - residual at most $2.45\cdot10^{-9}$ (the paper says "at most $2.5\cdot10^{-9}$");
    - $\max_t\|x(t)\|e^{3t/4}=0.500000<0.5714$.
  - I also reran the unchanged `check_thmA.py`, `check_thmC.py`, `check_power.py` and `constants.py`. Their outputs are byte-identical to the shipped ones. **Resolved.**
- **O5, [NZ, Remark 1.2] (l. 289, with a pointer at l. 127).**
  - I checked this against the NZ source (`data/src/P134/main.tex` l. 466–476). The remark says that the bound $\frac14$ on $\sup\|D_x\mathcal G\|$ can be weakened to $\gamma$ "for $\gamma<1$, with essentially no change in the arguments". Its footnote only sketches the change.
  - The paper's paraphrase is accurate, and the paper keeps Lemma 2.9 at $\gamma\le\frac14$. The pointer at l. 127 claims nothing new. **Resolved.**
- **O6, why [JZ] is used.** Not adopted. The writer's reason is acceptable: the paper uses [JZ, Theorem 34] as stated, and nothing in the argument depends on the history of the earlier proof. No change is needed.

### R.3 The other changed passages

I checked each passage for correctness; none introduces an error.

- **Abstract (l. 44) and MSC (l. 40).**
  - The question of [NZ] asks for backward extensions of the [PZ1] manifold, which consists of solutions of the bilinear model. So the new last sentence of the abstract is accurate, including the attribution of the model to Pogan and Zumbrun.
  - 42A45 (multipliers in one variable) fits multipliers on $\mathbb R$ better than 42B15 did.
- **§1.1, l. 62 and l. 68.**
  - For $\mathcal G(x)=B(x,x)$ we have $\mathcal G(0)=0$, and $D^2\mathcal G(z)(h,k)=B(h,k)+B(k,h)$ does not depend on $z$. Also $D^l\mathcal G=0$ for $l\ge3$, and $\|D\mathcal G(z)\|\le2\|B\|\|z\|$. So only the bound on $D\mathcal G$ in (1.2) is local, as l. 62 now says.
  - l. 68: the map $z\mapsto D\mathcal G(z)$ is linear, so $\sup_z\|D\mathcal G(z)\|\le\frac14$ forces $D\mathcal G\equiv0$, and hence $\mathcal G(x)=\frac12D\mathcal G(x)x\equiv0$.
  - The stated consequence is correct: [NZ, Theorem 1.3] covers the solutions of small supremum norm (by cut-off, [NZ, Remark 1.1]), not all bounded solutions.
- **§1.1, l. 78.**
  - "Not small in $H^1$" now matches the quotation.
  - The scaling $\mathcal G_\lambda(u)=\lambda\mathcal G(u/\lambda)$ has $D\mathcal G_\lambda(u)=D\mathcal G(u/\lambda)$ and $D^l\mathcal G_\lambda(u)=\lambda^{1-l}D^l\mathcal G(u/\lambda)$, so it preserves (1.2).
  - For $\mathcal G=B(x,x)$ the scaling replaces $B$ by $B/\lambda$, so $1/\|B\|$ is indeed the natural scale.
- **§1.2, l. 127, and §1.5, l. 172: attribution of Proposition D.** This matches [Iv1]:
  - the proof of [Iv1, Proposition 6.1] uses the decomposition $\ker A\oplus\operatorname{Ran}A$ with the contraction $\psi$ (`paper/backward-uniqueness/main.tex` l. 657–665);
  - the proof of [Iv1, Proposition 6.2] uses the energy $\langle Ae,e\rangle$ through [NZ, Lemma 2.3] (l. 672–682).
- **§1.5, l. 170: [Iv2].** This matches [Iv2, Theorem A] (`paper/smooth-backward-uniqueness/main.tex` l. 88–101) exactly:
  - $\mathcal G\in C^\infty$ satisfies (1.2);
  - there is a closed ball that contains $x(t)$ for almost every $t>0$;
  - the Cauchy estimates hold on that ball for $l\ge2$;
  - the conclusion is real-analyticity on $(0,\infty)$.
- **§1.5, l. 170: $L^p$ statement.**
  - "In general not for $p=1$ or $p=\infty$" is correct.
  - [PZ1, Example 4.7] gives the failure for $p=\infty$: it uses $\Gamma=-\operatorname{diag}(e^{-n})$ on $\ell^2$ and shows that $L^2\cap L^\infty$ is not mapped into $L^\infty$ (PZ1 v2 source l. 1570–1600).
  - The duality step for $p=1$ is correct:
    - if $T_A$ were bounded on $L^1$, then $T_A^*=T_{-A}$ would be bounded on $L^\infty$, since $L^1\cap L^2$ is norming for $L^\infty$;
    - $T_{-A}=RT_AR$ with $Ru(t)=u(-t)$, because $m_A(-\omega)=m_{-A}(\omega)$;
    - so $T_A$ would be bounded on $L^\infty$, a contradiction.
- **After Lemma 2.2, l. 204: "$g(t)\to0$ is automatic".** I re-derived this.
  - By the chord condition and $x(t)\to0$, $(g(t))$ is Cauchy, so $g(t)\to g_\infty$.
  - Then $(Ax)'(t)\to g_\infty$, so $\langle Ax(t),g_\infty\rangle\ge\frac12\|g_\infty\|^2t-C$ for large $t$.
  - Since $Ax(t)\to0$, this gives $g_\infty=0$. Correct.
- **§8, l. 556, 561, 564 and 588.**
  - The $L^2$ bound of Theorem 8.1 is renamed $N_0$ everywhere: in the statement, in its conclusion, in the paragraph after it, and as $N_0=1$ in the proof of Lemma 8.2.
  - $A_0$ now occurs only in §4, as the restriction of $A$. Consistent.
- **§8, l. 570.** Correct, apart from the scoping point in S1.
- **§12, "The bilinear model" (l. 774).**
  - With $\mathcal G\equiv0$ and $A$ as in Theorem A, $x(t)=Me^{-t}e_0$ solves $(Ax)'=-x$, and $\|x\|_{H^1(0,\infty)}=(M^2/2+M^2/2)^{1/2}=M$.
  - Together with scale invariance, this shows that the question for the class (1.2) as a whole is trivial, as the item says.
  - The former item "Large solutions" is merged into this one, and no reference to it remains.

### R.4 Compilation, metadata, writing rule

- **Compilation.**
  - I ran pdflatex three times in `/tmp/aud2/build2`. The log has no errors, warnings, overfull or underfull boxes, or undefined references. The PDF has 19 pages.
  - The text of my PDF is identical to that of the shipped `main.pdf`.
  - The md5 sums of `main.tex`, `main.pdf`, `code/check_thmB.py` and `code/check_thmB_output.txt` match `STATUS.md` and `REVISIONS.md`.
- **Numbering.** All 65 labels carry the same numbers as in the audited version, so the statement numbers used in this report remain valid.
- **Metadata and author line.**
  - The title is as in the paper and the Author is `Curated by Paata Ivanisvili`. Creator, Producer, Subject and Keywords are empty.
  - The author line is unchanged and has no address, e-mail or thanks macros.
- **Writing rule.**
  - I rescanned `main.tex`, the PDF text, `code/`, `REVISIONS.md` and `STATUS.md`.
  - The only occurrence of names is the mandated acknowledgment line: once in `main.tex` (l. 781, the last line before the bibliography) and once in the PDF text.
  - `REVISIONS.md` and `STATUS.md` contain only the generic phrase "software agents", in their description of this check.

### R.5 Optional suggestion

- **S1 (l. 570).**
  - The sentence "For each fixed $A$, the $L^p$ boundedness of $T_A$ for $1<p<\infty$ is shown in [PZ1, §4] …, and its failure for $p=\infty$ in [PZ1, Example 4.7]" can be read as saying that $T_A$ is unbounded on $L^\infty$ for every $A$.
  - That is false. For $A=0$, $T_A$ is the identity. For $A$ with closed range, the kernel is integrable, since $\|K(t)\|\le c^{-1}e^{-|t|/\|A\|}$ when $\sigma(A)\setminus\{0\}$ stays at distance $c$ from $0$. §1.5 correctly says "in general".
  - Suggested wording: "…, and its failure for $p=\infty$, for the particular operator $A=-\diag(e^{-n})$ on $\ell^2$, in \cite[Example~4.7]{PZ1}; this gives the failure for $p=1$ for the same $A$, since …".
