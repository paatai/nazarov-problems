Curated by Paata Ivanisvili

# Confirmation of the merged paper — `paper/nodal-upper-tail-ensembles` (N095, part (b))

- **Version read:** `main.tex` md5 `93ec1e80b4999e30974cddf8b3883038`, `main.pdf` md5 `f28bbf3b4950a60b923cc465d0832bdb` (23 pages). Both agree with `STATUS.md`; so do the md5 values of the two audits. The md5 values of the six reports in `targets/natural-upper-tail-{kostlan,bandlimited}/` agree with the `AUDIT.md` of these targets.
- Read by an independent reader who did not write, audit or merge the paper. Monday 21 December 2026, 17:30–17:50 PT.

## Verdict: **CONFIRMED WITH CORRECTIONS** (one small correction, C1, in the list of open problems)

All theorems are correct as printed, also at the levels ℓ ≠ 0 for the torus and the sphere, which the verified reports do not contain. The new steps N1–N11 hold; I re-derived each of them. All demanded fixes are in the text, are correct in their context and damaged nothing. The correction does not concern a theorem or a proof.

### C1 (Section 9, problem (4)). The property that is open is not named.
"Other ensembles: …" can be read as if nothing were known. The sheet proves lower tails for these ensembles (item (15): speed d^{m/2} for sections of the d-th power; item (19): every closed manifold, every potential, windows whose width tends to infinity), and for the sections also the upper tail at the speed √d, hence two-sided exponential concentration (item (22)). Open is the upper tail at the natural speed; this is also what the sheet lists as open.

Old (occurs once):

```latex
\item[(4)] \emph{Other ensembles:} band-limited functions on other closed manifolds, with a potential, or with spectral windows of width $o(T)$; random real sections of positive line bundles over other real projective manifolds. The constants $c(\eps)$ are not explicit.
```

New:

```latex
\item[(4)] \emph{The upper tail at the natural speed for other ensembles, also for $m=2$:} band-limited functions on other closed manifolds, with a potential, or with spectral windows of width $o(T)$; random real sections of positive line bundles over other real projective manifolds. (Lower tails for these ensembles, and for the sections also the upper tail at a slower speed, are recorded in \cite{N095}.) The constants $c(\eps)$ are not explicit.
```

`code_confirm/corrections.diff` contains this change. It applies with `patch -p0` in the paper folder; the result (md5 `674249bff5cf9c809d5fb765f5cbcbfc`) compiles in three passes: 23 pages, 0 errors, 0 undefined references, 0 overfull boxes.

## 1. The demanded fixes

The audited version (md5 `7199db3f…`) was still available outside the repository. I compared it word by word with the final version: nothing was changed except the lines of this table, "in the proof of" before [KS26, Theorem 4.1], and "|f − ℓ|" in place of "small values" in §1.4 and §1.5 (both announced in `STATUS.md`, both correct).

| Fix | Where in the final text | In the text? | Correct in context, nothing damaged? |
|---|---|---|---|
| M1 = F1 (Gayet–Welschinger: other method) | §1.4, source (2) | yes (text of F1) | yes; the source confirms large deviations and weakly laminar currents |
| M2 = F5 (Proposition 1.5 at every level) | Proposition 1.5, the sentence after it, §8.2 | yes | yes: a₀ ≥ 1 may depend on ℓ; f + h − ℓ is used in all five places; the Cameron–Martin shift is that of f, so the weight e^{−⟨h,f⟩−‖h‖²/2} is unchanged |
| M3 = F7 (bounded L in Theorem 1.4) | §2.1; reference [Mil64] | yes (text of F7) | yes: {f = ℓ} is a real algebraic set of bounded degree in ℝ^{m+1} or ℝ^{2m}; no regularity of ℓ is needed |
| M4 (bounded T) | §1.2, after the examples | yes | yes: σ_k = 0 for \|k\| > Λ₀T stays required for every T, as (P4) needs |
| M5 = F2 (scope of LP26, RV19, McA26) | §1.4, first two sentences | yes | yes; Theorems 1.6, 1.9 of LP26 compared with the source |
| M6 = F4 (relation to the companion paper, KS26) | §1.4, second paragraph; reference [KS26] | yes, both sentences | yes; the function Φ(x)∏(x−x_i) is in the proof of Theorem 4.1 of the source |
| M7 (c as point and constant) | proof of Lemma 7.1(i) | yes | yes |
| M8 (K_i and 𝒦_i) | proof of Proposition 6.1, Step 2 | yes, M_i in all four places | yes; M_i = 2e^A𝗆_{*,i} gives (m+1)X_i in the exponent; no clash with M of §7.4 |
| M9 (no embedding of the graph) | proof of Lemma 7.4 | yes | yes: a map 𝒢 → X suffices for the inequality of Betti numbers |
| M10 (ε non-increasing) | proof of Lemma 8.1, (8.1) | yes | yes; used at s_L − 1 ≥ s − 1 |
| M11 (k, κ_i in the abstract; s in §1.5) | abstract, §1.5 | yes | yes; the new sentence is Theorem 1.4 for disjoint geodesic balls of radius ≤ R/L |
| F3 (work in dimension one) | §1.4; references [NZ24], [ANW25] | yes | yes; both theorems compared with the sources (Theorem 2.9 of ANW25 has a power of log n in the exponent) |
| F6 (abstract, "very small at most of …") | abstract | yes | yes, agrees with Lemma 4.2 |
| F8 (letter a used twice) | §7.4, last paragraph | yes, b ∈ 𝒩 | yes |
| F9 (reason for "open") | proof of Lemma 7.2 | yes | yes |
| F10 ((2.2), "the project") | (2.2), §1.4 | yes | yes; the deleted expression is used nowhere |

## 2. The levels ℓ ≠ 0 (N2) and the other new steps

**All places where ℓ enters**, for (T), (S) and (K):

1. (P4): (h − ℓ)∏(1+t_j²)^{n₁}, resp. (h − ℓ)(1+|t|²)^g, is a real polynomial of the same degree 2mn₁, resp. 2g, as for ℓ = 0; h ≢ ℓ holds almost surely.
2. Peaks are maxima of |f − ℓ| in the components of {f ≠ ℓ}; ∇(f − ℓ) = ∇f, and two peaks are separated by a zero of f − ℓ.
3. Lemma 4.2 uses u = f∘χ_c − ℓ only through its holomorphy, the bound (4.1), ∇u(y) = 0 and u(y) ≠ 0. The weight e^{−A|Im s|^q} is ≤ 1, so the constant ℓ costs at most |ℓ| in (4.1). Both signs of u are treated.
4. Lemmas 5.2, 5.3 concern f; a level translates the density. The Hessian of u is that of f∘χ_c.
5. Proposition 6.1, Step 3: 𝗆_i ≤ |ℓ| + (1+ρ_i)^m 𝔢^{1/2}; for X_i ≥ C₀^{1/m} large (C₀ depends on ℓ) the energy is still ≥ e^{X_i}.
6. (K) with ℓ ≠ 0: f − ℓ has no antipodal symmetry. The paper never uses one: 𝖡(x,r) is the union of two caps, each cap has its own chart χ_{±c}, the choice of the cap costs 2 per ball ((6.4), §6.3), and the tiles cover the sphere, not the projective space.
7. Lemmas 7.1, 7.5: the density of (u, ∇u) and the tail of 𝗄 have constants that depend on ℓ; Lemma 7.1(iii) uses only zeros of u between two points. Isoperimetry is applied to a ∈ H with counts of a − ℓ.
8. Theorem 1.2 needs E N² ≤ CV² at level ℓ; this is Theorem 1.4 at level ℓ. Means are needed only for Corollary 1.3; for (T), (S) the corollary is stated at level 0 only.

So Theorems 1.1, 1.2, 1.4 hold at every level for (T) and (S). Constants depend on ℓ, as stated.

| Step | Result | What decides it |
|---|---|---|
| N1 one framework | holds | the growth e^{A\|Im s\|^q} is uniform in Re s, so one supremum serves all centres; the constants of (P1), (P3)–(P5) do not depend on A |
| N3 local energies | holds | (3.4) for q = 2: −2A\|y\|²+2A\|y₀\|²+2A\|y−y₀\|² = −4Ay₀·(y−y₀); 2A ≥ 4A₁; packing in the pseudo-metric d; Step 3 of Proposition 6.1 needs distances > 2, and (5.4) gives ≥ 480 |
| N4 tube inequality for (K) | holds | exponent ½+½+π²/2 = 5.94 < 7; Schur's test with 14 − A₁ = −1; the two integrals give n^{−m} |
| N5 gnomonic windows | holds | degrees within 3(α₂−α₁)T/16 of j₀, both parities needed and assumed; \|Im θ\| ≤ \|β\|; 0.164 − 0.005 ≥ 0.1; 0.81/(2π²) > 1/25 for (K) |
| N6 one text for q = 1, 2 | holds | (eη)^q ≤ e^{q−2}e^{−λ}; (q−½) log 2 > 1/3; conjugation with ϑ = 3C′, C′ independent of ϑ |
| N7 bulk for (K) | holds | only (P2), (P5) enter |
| N8 Lemmas 7.1(iii), 7.2 | hold | exponent of τ is exactly ½; radius ≤ 0.71 < ¾; Alexander duality and both inclusions |
| N9 lower tail, general coefficients | holds | p′ ≥ η²/C₁₂, also when E N < ηV (then p′ = 1); four losses, total 6ηV |
| N10 means for (K), every level | holds | ν < ∞ from E κ_j ≤ Cs^m with C independent of s; no circle |
| N11 joint tails without separation | holds | the family of balls is deterministic, so no union bound; overlap costs k₀ once; Ĉ₀ r̂_i^{qm} ≤ 𝒦̂_i and r̂_i ≤ c₀L checked |

## 3. Statements

| Paper | Compared with | Result |
|---|---|---|
| Ensembles (K), (T), (S), natural speed | (8), (13), (14), (19), (27), (28) | same hypotheses (ball of frequencies; every integer degree of the band, both parities) |
| Theorem 1.1 | (27) every level; (28) level 0 | (K), and (T), (S) at ℓ = 0 as verified; ℓ ≠ 0 is N2 |
| Theorem 1.2 | (8), (17); (13); (19) | verified for (K) at every level, for the flat cube and ball at level 0, for flat bands on the torus and the sphere at every level; general coefficients, and the cube at ℓ ≠ 0, are N9 |
| Corollary 1.3(a), (b) | (8), (17), (27); (13), (19), (28) | same; two-sided for m = 2 |
| Theorem 1.4 | (27) (separated discs, level 0), (28) (disjoint sets, level 0) | the rest (levels, no separation, overlap k₀) is N2, N11 |
| Proposition 1.5 | (27), level 0 | every level: added by both audits, correct |
| Abstract, §§1.1–1.5 | the theorems | nothing stronger; the text says that n, T² are not the natural speeds for m ≥ 3; novelty only "as far as we can tell" |
| Section 9 | sheet, "Still open" | (1)–(3) are open there; (4): see C1 |

## 4. Proofs

I read Sections 2–8 completely. Besides Section 2 of this report I checked with special care: (4.1) and ρ_i ≤ ϱ − 1 through A ≥ C₃^{1/m}(8/c₁)^q; the identity (5.1) and the bound 2^{−j} per term in Lemma 5.1; the cancellation of Σ_i in Proposition 6.1, where only k_iX_i ≤ 4Y_i/(c₃ log C₀) needs log C₀ large; the union bound for m = 2 (entropy CV e^{−c₅C₀}/c₅ against c₅ηV/C₉, with C, C₉ independent of C₀) and for m ≥ 3 (Σp_l < 0.7; exponent S^{2/m}2^{c|l−l_*|}); the count of the losses in §7.4 (6ηV) and §7.5 (6ηV); (8.2) and its use; the planted pattern of §8.2 (0.6·½ > ¼). No step was found that I cannot justify.

Own numerical check (evidence only, no step depends on it): (3.14) for 180 000 random pairs, m = 2, 3, 5, |β|, |β′| up to 10: no violation; the chain of constants of Lemma 4.2 for m ≤ 8, q = 1, 2, A ≤ 1000, n up to 10¹⁵: no violation; the sum of the p_l in Proposition 6.2 stays below 0.57.

## 5. Quotations between the papers

- [Pla] is `paper/nodal-upper-tail-plane`; title exact. "The averaging argument, and density bounds for stationary fields, are also in the companion paper": Lemma 4.1 and Proposition 5.1 there. Correct.
- [N095] is the problem sheet: items (17), (13), (19) for the lower tails and (10), (14), (24) for the speeds √n and T. Correct.
- The earlier paper `paper/nodal-concentration-bf` is not cited here, and no statement of it is used.

## 6. Credit and form

- Credits agree with the sheet (items (8), (10), (14), (27), (28)).
- Sources opened by me (arXiv versions): the quotation from Nazarov–Sodin 2016, §1.6.3; Lakshmi Priya Theorems 1.6, 1.9; Rivera–Vanneuville Theorem 1.4 and the quoted remark; Beliaev–Muirhead–Rivera Corollaries 1.6, 2.18; McAuley Corollary 2.5; Aguirre–Nguyen–Wang Theorem 2.9; Nguyen–Zeitouni Theorem 1.4; Karvonen–Suzuki Theorem 4.1; Gayet–Welschinger (method). All are used correctly. For the other citations I rely on the two paper audits.
- Author line as required; the prescribed acknowledgment sentence occurs exactly once; no other mention of tools, companies or addresses; Creator and Producer empty.
- Own build of a copy, three passes: 23 pages, 0 errors, 0 undefined references, 0 overfull, 0 underfull boxes; its text is identical to that of `main.pdf`. No double labels, every item of the bibliography is cited, alphabetical order correct.

## 7. Observations (no change of the paper needed)

- The sheet still lists the upper tail "at non-zero levels" as open for the band-limited ensembles of item (19). For V = 0 on the torus and the round sphere this is now proved by this paper; the sheet can be updated once the separate reconstruction of these levels has passed.
- `STATUS.md` lists the joint tails for (K) as verified for separated balls. At levels ℓ ≠ 0 the report has only the tail for one ball (Proposition 12.5(ii) there), and item (27) states the joint bound at level 0. So Theorem 1.4 for (K), ℓ ≠ 0 and several sets is new in the text as well. Its proof is the one of Section 2 above (one cap per ball), and it is correct.
- The part of item (28) on stationary fields with a bounded, compactly supported spectral density (Theorem 3 of the band-limited report, speed R²) is in neither of the two papers. Neither paper says that this case is open.
- If the bounds for σ_k², σ_j² hold only for T ≥ T₀ (allowed in §1.2), the constants of Theorems 1.1, 1.2 and 1.4 depend also on T₀. This is implicit in "constants of the ensemble".
