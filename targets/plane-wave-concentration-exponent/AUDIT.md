Curated by Paata Ivanisvili

# AUDIT — target `plane-wave-concentration-exponent` (N225, item (1): the power of ε in the exponential concentration of the nodal count of the random plane wave)

**Problem.** N225 (catalog id ATT-nazarov-sodin-nodal-component-questions). Item (1) of the sheet, a partial result of this project around Question 2, had P{|N(R) − m_R| > εR²} ≤ C_γ exp(−c_γ ε^(3+γ) R); the literature has ε^16 (Priya 2026). Asked: the best power of ε. N(R) is the number of nodal components of the random plane wave F (covariance J₀(|x−y|)) in the disc of radius R, κ = lim E N(R)/(πR²) (ν₀ on the sheet), P the law of F.

**Files** (md5 at the time of the record, 22 December 2026, 05:13 PT)
- `constructor_A.md` 792116a7232f1eab82ce9f09a02405b7 (with the section "Errata after the audit"; the audited version was 24a40f92a803c3733c156f41523bb26a, 03:52 PT; nothing else was changed)
- `audit_hostile_A.md` c94b34564c5affc19bca2936cb0337b2, code and output in `code_audit_A/`
- `blind_statements_A.md` 224d1624bad95a7d46a20289a85baef3, `blind_hints_A.md` 5dfbf717c37a8287ea347cd3fba1fb2b (not opened by the reconstructor)
- `blind_reconstruction_A.md` 320d845fdd13fca909197ec10aa6bf8c (final version, 05:01 PT), code in `code_blind_A/`
- Quoted: `targets/nodal-concentration-exponent/constructor_A.md` (Sections 3 and 4) and `targets/nodal-variance-cubic/constructor_A.md` (Lemmas 3.2, 4.2–4.4, Corollaries 3.3, 4.5); both have their own hostile audits and blind reconstructions (VALID).

## Claims
- **Theorem 1.** There are absolute constants c, ε₀ > 0 with P{|N(R)/(πR²) − κ| > ε} ≤ 2 exp(−cεR/log^(5/2)(1/ε)) for 0 < ε ≤ ε₀ and R ≥ R₀(ε).
- **Theorem 2.** P{N(R)/(πR²) < κ − ε} ≥ exp(−CεR) for 0 < ε ≤ ε₀ and R ≥ R₀(ε), C absolute.
- **Corollary 3.** The bound C(ε)exp(−c₀ε^p R), R ≥ 1, holds for every p > 1 and for no p < 1: p_* = 1.
- **Theorem 4.** If a law Q has a bounded density with respect to P and relative entropy at most ηR, then |E_Q N(R) − E N(R)| ≤ Cη log^(5/2)(1/η) R² for 0 < η ≤ η₀, R ≥ R₁(η).
- **Theorems 1′ and 4′** (from the blind reconstruction, not claimed by the constructor). In Theorems 1 and 4 the factor log^(5/2) can be replaced by log. *These two are the versions on the sheet.*

## Verdict (22 December 2026, 05:13 PT): VERIFIED
| Statement | Hostile audit A (final 04:15 PT) | Blind reconstruction A, level 1 (03:54–05:01 PT) |
|---|---|---|
| Theorem 1 | VALID | VALID, own complete proof, with the better factor log(1/ε) (Theorem 1′) |
| Theorem 2 | VALID; second, complete proof in Section 6 (S1) | VALID, own complete proof (shift by a Gaussian beam) |
| Corollary 3 | VALID | VALID |
| Theorem 4 | VALID | not among the statements given to it; its estimate (4.10) is Theorem 4′ for conditional laws, and the proof uses only a bounded density |
| Theorems 1′, 4′ | – | proved there (Section 4); read and checked line by line by the hostile auditor after his own verdict (from 04:57 PT; the differences to the final version of 05:01 PT at 05:12 PT): VALID |

- No fix of substance was needed. Editorial corrections F1–F3 and simplifications S1–S3 are in the errata of `constructor_A.md`.
- *The proof of the lower bound that is printed on the sheet* is S1 of the hostile audit (a deterministic shift of the field by a flat-topped plane wave in a strip; bound for the mean, Markov's inequality, Cameron–Martin formula). It does not use the other targets. In the text of the audit the cut-off c₀ must satisfy 0 ≤ c₀ ≤ 1; the sheet has this condition. The proof was written by the auditor and checked by him line by line; the blind reconstruction contains, independently, a complete proof with the same idea (shift by a Gaussian beam along the strip), carried out differently (stability of the nodal lines and a law of large numbers in strips).
- **Third reading** by the recorder, who is the hostile auditor and opened the reconstruction only after his verdict was saved: Sections 1–4 read line by line, no error found. Checked in particular: the two Hardy inequalities (4.6), the bound (4.8) for the law of ω − ω′, the estimate of the second derivative at the start (trace 0), the order of the limits in Proposition 4.3 (first the time cut-off, then R), the window sizes 4 log(1/ρ)·2^k.
- *Where the logarithms go.* The constructor loses √log in the time integral ∫(1−t+s₀)^(−1)dt and a full log because every size L = 1, 2, 4, … is cut at the height Aℓ/L and described by C(L+ℓ) modes. The reconstruction uses Hardy's inequality in time and one first window of size 4 log(1/ρ).
- *Numerics* (`code_audit_A/`; evidence only): the constant of the averaging lemma, the second derivative at time 0, the packets of Section 6, and simulations of both strategies in a disc of radius 360: a strip of half-width 90 loses 0.3 to 1.1 times its mean number of components when the relative entropy goes from 0.2R to 3.6R.

## Known and new
- Known: exponent 16, for all R, and P{N(R) ≤ κ'πR²} ≥ e^(−C(κ')R) for small κ' (Priya 2026, Theorems 1.6 and 1.8); 15 on the sphere (Nazarov–Sodin 2009). Exponent 3 + γ for all R ≥ 1: this project, `targets/plane-wave-variance/`. Exponent 1 on the sphere: this project, `targets/nodal-concentration-exponent/` (N087). Lower concentration for fields with fast decay of the covariance (Rivera–Vanneuville; Beliaev–Muirhead–Rivera) does not cover the plane wave. Tools: Föllmer drift, local entropies (Lehec), inequality of Agmon and Hörmander (in this context: Priya).
- New as far as we can tell: Theorems 1, 1′, 2, 4 and 4′ for the plane wave; averages over a disc in place of a group; the second-order term at time 0, which does not vanish here; the strategy for the lower bound.
- Searches: Section 7 of the hostile audit; Section 6 of the blind reconstruction (five queries).

## What stays open; status of N225
- The logarithm; a lower bound with a definite power of ε for the upper tail; bounds for all R ≥ 1 (for R < R₀(ε) item (1) with 3 + γ is still the best bound). The auditor (alone) checked that R₀(ε) = ε^(−5) suffices in Theorem 1, the version with log^(5/2); in the proof of Theorem 1′ R₀(ε) is not effective. No bound for the variance follows.
- **N225 stays partial.** The power of ε is not one of the source questions. Question 2 at the nodal level (order of the variance, between cR and CR^(5/2)) and Question 5 (no unbounded nodal line) are open; Question 6 was solved in the literature (Muirhead–Rivera–Vanneuville 2023). Items (5)–(7) of the sheet (levels ℓ ≠ 0) are not touched: the proof uses that the count is even in F and invariant under multiplication by constants.

Recorded on the sheet N225 as items (17) and (18). Items (1) and (2) stay, because (1) holds for all R ≥ 1.
