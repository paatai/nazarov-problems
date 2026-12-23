Curated by Paata Ivanisvili

# Second check: N197 (limiting independence ratio of random d-regular graphs)

Independent second check of the match and of the short deduction, done Dec 21, 2026 (evening, Pacific time), read-only for git. Papers and scripts were kept in `/tmp`. Sections 1–6 were written before the first check (`sweep2_G.md`, block N197) was read; the comparison is in Section 7.

## 1. Verdict

**N197: PARTIALLY SOLVED.**

- A. Coja-Oghlan and W. Perkins (refereed, 2019) prove for **every** d ≥ 3 an exact identity: α*_d = lim_{λ→∞} λ(Φ_{d,λ+1} − Φ_{d,λ}), where Φ_{d,λ} is the minimum of an explicit functional over an infinite-dimensional set of invariant probability measures. Theorem, range of d, model and limit match the sheet. The deduction from the free energy is correct (Section 4).
- This is a formula, not a determination of the value. No number for any d follows from it; the authors say so themselves, and the later refereed literature on this very question still calls the determination of α*_d open (Section 3).
- So the sheet should say: solved for d ≥ d₀ (explicit formula, Ding–Sly–Sun), solved in the variational sense for all d ≥ 3 (Coja-Oghlan–Perkins), value and hierarchical form open for 3 ≤ d < d₀.

If the curator prefers to count an exact variational identity as an answer to "determine", the entry would be "SOLVED in the variational sense". I do not recommend this, for the reasons in Section 3.

## 2. Source

A. Coja-Oghlan, W. Perkins, *Spin systems on Bethe lattices*, Comm. Math. Phys. **372** (2019), no. 2, 441–523, DOI 10.1007/s00220-019-03544-y; refereed. arXiv:1808.03440 has only v1 (Aug 10, 2018). I read the **accepted manuscript** (56 pages, July 3, 2019), which is open in the NSF Public Access Repository, record 10137795. The publisher's typeset version was not accessible; no erratum is recorded in the publisher's metadata.

**Quoted (accepted manuscript).** Theorem 1.4: "For all d ≥ 3 and λ > 0 we have lim_{n→∞} (1/n) E[log Z(𝔾)] = Φ_{d,λ}, with Φ_{d,λ} = min_{π∈𝔇*_λ} E[ℬ(μ^π)]." Corollary 1.5: "For all d ≥ 3 we have lim_{n→∞} (1/n) E[α(𝔾)] = lim_{λ→∞} λ·(Φ_{d,λ+1} − Φ_{d,λ})."

Here 𝔾 = 𝔾(n,d) is the uniformly random simple d-regular graph and Z is the hard-core partition function with fugacity λ. 𝔎_λ is the compact space of measurable maps μ: [0,1]² → [0, λ/(1+λ)], (s,x) ↦ μ_{s,x}, modulo cut distance 0. With independent uniform x_{i,j},

ℬ(μ) = E[ log(1 + λ∫₀¹ ∏_{j≤d}(1−μ_{s,x_{1,j}}) ds) **−** (d/2) log(1 − ∫₀¹ μ_{s,x_{1,1}} μ_{s,x_{1,2}} ds) ].

𝔇*_λ is the set of laws π on 𝔎_λ such that μ^π keeps its law when s is re-weighted by ∏_{i≤N}(1+λ∏_{j≤d}(1−μ_{s,x_{i,j}})) · ∏_{i≤M}(1−μ_{s,x_{N+i,1}} μ_{s,x_{N+i,2}}), for all N, M ≥ 0.

**Warning for the citation.** arXiv v1 prints "**+** (d/2) log(…)" in the definition of ℬ. This is a misprint; the accepted version has the minus sign. The minus sign is the right one: for d = 2, λ = 1 it gives log((1+√5)/2) = 0.481212, the exact value for long cycles, and the plus sign gives 0.165802. A sheet that quotes the formula must quote the journal version.

## 3. Match with the sheet

| Item of the sheet | Paper | Match |
| --- | --- | --- |
| uniformly random d-regular graph on n vertices, nd even | 𝔾(n,d), simple, uniform (Section 1.2) | yes |
| every fixed d ≥ 3 | "for all d ≥ 3" | yes |
| α(G_{n,d})/n → α*_d in probability | lim (1/n) E[α(𝔾)] | yes: the limit in probability exists (Bayati–Gamarnik–Tetali) and α/n is bounded, so both limits agree |
| "determine" | exact variational identity | partly, see below |

**What does "determine" ask for?** The source (Lyons–Nazarov, p. 3) says: "An open question is to determine the limiting independence ratio … The existence of this limit, **but not its value**, has recently been established". The contrast is existence versus value, so the question asks for the value. Three readings:

1. *A formula in the exact variational sense.* Answered for every d ≥ 3 by Corollary 1.5.
2. *An explicit number, or a finite-dimensional formula from which the number can be computed.* Answered for d ≥ d₀, where d₀ is not explicit (Ding–Sly–Sun, Acta Math. 217 (2016), Theorem 1). Open for 3 ≤ d < d₀.
3. *The hierarchical (Mézard–Parisi) form*, inf over r of the r-step bounds. Only the upper bound is proved for every d (Lelarge–Oulamara, J. Stat. Phys. 173 (2018)). Corollary 1.5 does not give it: nothing in the paper shows that a minimizer in 𝔇*_λ is hierarchical.

Reasons for not calling reading 1 a solution of N197:
- The authors, after Corollary 1.5: "The formula in Corollary 1.5 may not be easy to evaluate; in particular, it may be difficult to obtain a numerical estimate for a given value of d."
- V. Harangi, J. Stat. Phys. 190 (2023) (refereed), knows the paper and writes: "Determining α*_d is a major challenge of the area", and about the hierarchical formula: "There is some progress towards this in [COP19] where a variational formula is obtained for α*_d."
- B. Gerencsér and V. Harangi, arXiv:2510.12600 (Oct 2025): "is it possible to determine the precise value of α*_d for a given d?", answered there only for very large d.
- The sheet asks "in particular α*_3". Its value is known only up to 0.4361 ≤ α*_3 ≤ 0.45078521.

## 4. The deduction of Corollary 1.5, checked line by line

Let G be a graph with n vertices, i_k the number of independent sets of size k, α = α(G), Z_λ = Σ i_k λ^k, and α_λ = λ(d/dλ) log Z_λ, the mean size under the hard-core measure.

| Step | Verdict | What was checked |
| --- | --- | --- |
| (7.38) α_λ = λ ∂_λ log Z_λ | VALID | direct |
| (7.39) α_λ/n → α/n uniformly in G ("well known", no proof given) | VALID, proof supplied | α log λ ≤ log Z_λ ≤ n log 2 + α log λ for λ ≥ 1; log Z is convex in log λ and log Z₁ ≤ n log 2, so α ≥ α_λ ≥ (log Z_λ − log Z₁)/log λ ≥ α − n log 2/log λ |
| (7.40) (1−ε)α ≤ (λ/(1+λ))α_λ ≤ λ(log Z_{λ+1} − log Z_λ) ≤ α | VALID WITH FIX | α_t is nondecreasing, so λ∫_λ^{λ+1} α_t dt/t lies between λα_λ/(λ+1) and α_{λ+1}. The text prints the upper bound α_λ; it must be α_{λ+1} ≤ α. The factor 1−ε uses α ≥ n/(d+1) |
| (7.41), (7.42): expectation, n → ∞ with Theorem 1.4, then λ → ∞ | VALID | gives (1−ε) limsup E α/n ≤ λ(Φ_{d,λ+1}−Φ_{d,λ}) ≤ liminf E α/n for λ ≥ λ₀(ε,d) |

**A simpler form.** The first bound in (7.39) gives directly |Φ_{d,λ}/log λ − α*_d| ≤ log 2/log λ for λ > 1, hence **α*_d = lim_{λ→∞} Φ_{d,λ}/log λ**, with an explicit rate.

**The step from soft to hard constraints (Section 7.4 of the paper).** The source is refereed, so its long proof was not re-checked. In the part on the hard-core model I noticed two imprecise sentences in the proof of Proposition 7.17; both are repaired in one line each.
- The text uses ℬ_{d,λ,β} ≥ ℬ_{d,λ,∞} on 𝔇_λ. This is false in general: for the constant kernel μ ≡ λ/(1+λ), d = 3, λ = 100, β = 5 the values are 5.457 and 5.891. It is not needed, because ℬ_{d,λ,β} → ℬ_{d,λ,∞} uniformly on 𝔎_λ (all logarithms have arguments bounded away from 0).
- The passage β → ∞ in the free energy itself is not mentioned. It is uniform in n: removing from σ one endpoint of each violated edge is an injective map σ ↦ (independent set, removed set), so Z_{λ,∞} ≤ Z_{λ,β} ≤ Z_{λ,∞}(1+λe^{−β})^n.

## 5. Consistency tests

- *One-step ansatz.* Put Poisson–Dirichlet weights with parameter m = log λ₀/log λ on countably many states and independent messages in {0, λ/(1+λ)}, equal to λ/(1+λ) with probability q. This law is in 𝔇*_λ (invariance of Poisson–Dirichlet weights under independent factors). For λ → ∞ the formula gives α*_d log λ₀ ≤ log(1+(λ₀−1)(1−q)^d) − (d/2) log(1−(1−1/λ₀)q²). This is exactly the known one-step bound; its minimum for d = 3 is 0.450859654, in agreement with the literature (0.45085966). So the sign, the factor d/2 and the normalization of the accepted formula are right.
- *Finite graphs.* On 20 random cubic graphs with 12 vertices: Z_{λ,β} ≤ Z_{λ,∞}(1+λe^{−β})^n, the inequalities (7.40) in the corrected form, and |log Z_λ/log λ − α| ≤ n log 2/log λ all hold (exact enumeration).

## 6. What stays open (precise list)

1. The value of α*_d for each 3 ≤ d < d₀, in particular α*_3, where 0.4361 ≤ α*_3 ≤ 0.45078521 (the lower bound 0.4453 is marked in the literature as depending on a simulation).
2. Whether α*_d equals the infimum of the r-step replica bounds over all r (Mézard–Parisi form) for d < d₀. "≤" is known.
3. Whether the one-step formula is exact for 20 ≤ d < d₀ (conjectured), and an explicit d₀.
4. An algorithm with error bounds that evaluates Φ_{d,λ} or α*_d from the variational formula.

Item 2 is claimed in the unrefereed text cited as [Goe26] on the sheet. I did not check that text; if it is confirmed, item 2 (not items 1 and 4) is settled.

## 7. Comparison with the first check

First check: `sweep2_G.md`, block N197 (proposal: partial, new refereed result). Read after Sections 1–6 were written.

- *Verdict:* the same. The first check leaves the choice between PARTIALLY SOLVED and SOLVED in the variational sense to the coordinator and recommends the former; I recommend the former as well.
- *Same findings:* statement, range d ≥ 3, accepted manuscript, wrong sign in arXiv v1.
- *Added here:* the reading of "determine" against the source sentence ("but not its value"); the refereed later paper of Harangi, which knows the formula and still calls the determination open; a proof of the uniform limit (7.39) and the correction in (7.40); the simpler form α*_d = lim Φ_{d,λ}/log λ with rate log 2/log λ; repairs of two sentences in the soft-to-hard limit; the recovery of the one-step bound from the formula.
- *Added by the first check, not re-checked here:* α*_d can be approximated from below with an explicit error (Salez, Combin. Probab. Comput. 25 (2016)), and the recent proofs of the Mézard–Parisi formula for models with Poisson degrees, which do not cover regular graphs.
- *Differences:* none that affect the status.

## 8. Proposed text for the sheet

*Literature status: PARTIALLY SOLVED.* For every d ≥ 3 an exact variational formula is known: Coja-Oghlan–Perkins [CP, Theorem 1.4, Corollary 1.5] (refereed) prove α*_d = lim_{λ→∞} λ(Φ_{d,λ+1}−Φ_{d,λ}) (equivalently lim Φ_{d,λ}/log λ), where Φ_{d,λ} is the free energy density of the hard-core model, given as the minimum of E[log(1+λ∫∏_{j≤d}(1−μ_{s,x_j})ds) − (d/2) log(1−∫μ_{s,x_1}μ_{s,x_2}ds)] over laws of random kernels μ: [0,1]²→[0,λ/(1+λ)] that are invariant under the re-weightings caused by adding vertices and edges. (The sign of the second term is misprinted in arXiv v1.) The formula gives no numerical value; its authors say it "may be difficult to obtain a numerical estimate for a given value of d". An explicit formula is proved only for d ≥ d₀ (Ding–Sly–Sun). *Open:* the value of α*_d for 3 ≤ d < d₀, in particular α*_3 ∈ [0.4361, 0.45078521], and whether α*_d is the infimum of the r-step replica bounds.

- [CP] A. Coja-Oghlan, W. Perkins, *Spin systems on Bethe lattices*, Comm. Math. Phys. **372** (2019), no. 2, 441–523, DOI 10.1007/s00220-019-03544-y; arXiv:1808.03440.
- [LO] M. Lelarge, M. Oulamara, *Replica bounds by combinatorial interpolation for diluted spin systems*, J. Stat. Phys. **173** (2018), no. 3–4, 917–940; arXiv:1708.02457.
