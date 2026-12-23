Curated by Paata Ivanisvili

# AUDIT — target `large-components-lower` (N091, lower bounds; 22 December 2026, PT)

**Question.** F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, ICM 2010, Question 6.2: estimate the mean number of nodal components of the Gaussian spherical harmonic f_n whose diameter is much bigger than 1/n, for instance comparable to n^(−α), 0 < α < 1. The upper bound is the subject of `targets/nodal-large-components/AUDIT.md`.

## Verdict (22 December 2026, 08:20 PT): VERIFIED — partial answer: lower bounds, one of them under a hypothesis that is not known
Notation: a *circuit* of {f_n > 0} in the annulus r ≤ d(x,·) ≤ r′ is a simple closed curve in both sets that separates the boundary circles; p_n(r, r′) is the probability that there is one; N_n[a, b] is the number of nodal components with diameter in [a, b]. C, c > 0 are absolute.
- **Theorem 1.** If p_n(r, Kr) ≥ η, K ≥ 2, r ≤ 1/(CK), nr ≥ C(K/η) log(2/η), then 𝔼N_n[ηr/(CK), 2Kr] ≥ (η/2K²) r^(−2), and this lower bound holds for the number itself with probability at least 1 − (C/η)(Kr + e^(−nr/C)). Before, η > 1/2 was needed.
- **Theorem 2.** p_n(r, (2K+1)r) ≥ (1 − m a)/(1 + m), m = ⌈2π(K+1)⌉, K > 3, a the probability that at least four nodal arcs cross 2r ≤ d(x,·) ≤ (K−1)r. So a ≤ (1−δ)/m gives the conclusion of Theorem 1 with η = δ/(1+m).
- **Theorem 3 (no hypothesis).** (a) A disc of radius λr meets a nodal component of diameter ≥ r with probability ≥ 1 − C(1/λ + e^(−nr/C)). (b) There is one with probability ≥ 1 − C(r + e^(−nr/C)); at least two if n is even. (c), (d) With the same probability the nodal components of diameter ≥ r contain ≥ cr^(−2) disjoint arcs whose end points have distance r; so their length is ≥ c/r.
- **Corollary 4.** (a) p_n(n^(−α), n^(−α+ε)) ≥ n^(−ε) for all ε > 0 and large n (or the four-arc condition) gives 𝔼N_n[n^(−α−δ), n^(−α+δ)] ≥ n^(2α−δ). (b) If 𝔼N_n[n^(−α), ∞) ≤ B, then p_n(r, Kr) ≤ CK max(BKr², n^(−α)/r).
- **Proposition 5 (no hypothesis).** 𝔼N_n[R/n, ∞) ≥ c(n/R)² e^(−CR), 1 ≤ R ≤ cn.
- **Proposition 6 (tools, not on the sheet).** (a) The mean over z of Var 𝔼[𝒪 | P_M^z f_n] is at most (2M+1)/(2n+1)·Var 𝒪. (b) Observables of M modes about o that are invariant under rotations about o have correlation ≤ C(M′/(nd))^(1/2) with every observable of M′ modes about z, d = d(o,z) ≥ C(M+M′)/n.

Both checks have passed, with two different proofs. N091 stays **partial**; literature status STILL OPEN.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 76758946e9a80b1babc001cdb2aa8118 (07:36 PT), 8a9228dd7fd2fdcf9482d2437a94de1d (07:56 PT, audited), ab18c7b91e54271f0566b2934352c804 (08:05 PT, two sentences changed, compared line by line), f658aad5baea5a6f0f261868e5907eee (now) | since 08:05 PT only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | c5009289be52f4c46a1479df57687110 | hostile audit, final 08:11 PT |
| `blind_statements_A.md`, `blind_hints_A.md` | 72336147b41758fe34811d7a1d7090f5, eae62772bdacc4eafe5f951b9b3b1a84 | the hints were not opened by the reconstructor |
| `blind_reconstruction_A.md` | bcc64d8f24a4f2d9f89b6173f8a72302 | blind reconstruction, level 1, final 08:05 PT |

`code_audit_A/`, `code_blind_A/`: numerical tests, not used in any proof.

## Checks
| Statement | Hostile audit A (07:40–08:11 PT) | Blind reconstruction A, level 1 (07:40–08:05 PT) | On the sheet |
|---|---|---|---|
| Theorem 1, Corollary 4 (a) | VALID | VALID, own complete proof | (4) |
| Theorem 2 | VALID | VALID, own complete proof | (4), with proof |
| Corollary 4 (b) | VALID | VALID | (5) |
| Theorem 3 (a)–(d) | VALID | VALID, own complete proof | (6) |
| Proposition 5 | VALID | VALID, own complete proof | (6), last sentence |
| Proposition 6 | VALID | VALID, own complete proof | no |

**Third reading** (08:16–08:20 PT) by the recorder, who is the author of the hostile audit and opened the blind report only after his own verdict was final and sent. The report was read completely, line by line; no gap. The two proofs have the same plan (few modes in a disc; averages over positions have small variance; a circuit encloses a component) but differ in every step:

| Step | `constructor_A.md` | `blind_reconstruction_A.md` |
|---|---|---|
| Few modes | isotopy of the nodal set in an annulus | monotonicity of crossings under small perturbations, Kac–Rice for critical values near 0 |
| Averages | norm of the averaged projection over a disc, chaos kernels tested against Ψ | sums over separated points, conditional expectations (Lemma 3) |
| Both signs are seen | "only one sign" has probability ≤ 1/2 by duality | deterministic Lemma 7: if all components that meet a disc are small, one sign crosses all annuli |
| Long component | separates two sets of opposite sign | direct |
| Proposition 5 | Hilb's formula, Gaussian correlation inequality | Sturm comparison, inequality of Šidák |

## Fixes
F1 and F8 of the audit (sheet text): applied on the sheet. F2–F7: listed as errata at the end of `constructor_A.md`. Found while recording: the antipodal pairs for even n are in Eremenko–Jakobson–Nadirashvili 2007, Section 1 (credited on the sheet; the audit had called them elementary).

## Known and new
- **New as far as we can tell:** Theorem 1, the second part of Theorem 2, Theorem 3 (a), (c), (d), (b) for even n, Corollary 4, Proposition 6 (b). Searches: audit, Section 5 (07:49–08:06 PT); blind report, Section 12 (08:00–08:04 PT).
- **Known:** the first part of Theorem 2 is Theorem B of `targets/nodal-whole-plane` on the sphere; gluing by uniqueness is standard in static renormalization (Pisztora 1996). Theorem 3 (b) for odd n: Eremenko–Jakobson–Nadirashvili 2007. Proposition 5 for fixed R in substance: Beliaev–Wigman 2018, Theorem 1.1; the method is that of Nazarov–Sodin 2009.

## Statements with one proof and one reader (not on the sheet)
- **Exponentially small errors** (`blind_reconstruction_A.md`, Section 10; one author; read line by line by the recorder, no gap found). By a case of the geometric Brascamp–Lieb inequality (Lemma 8) averages of functionals of few modes have exponential moments like sums of independent variables. *Theorem 3⁺:* 1/λ and r can be replaced by e^(−λ/C) and e^(−1/(Cr)). *Theorem 1⁺:* if nr ≥ C log²(2/η), the lower end ηr/(CK) of the diameters can be replaced by r/(C log(2/η)). *Corollary 4⁺:* for C log²n/n ≤ r ≤ 1/(CK), without any hypothesis, 𝔼N_n[r/(C log n), 2Kr] ≥ (7/(8K²r²))(p_n(r, Kr) − n^(−10)); and if 𝔼N_n[n^(−α), ∞) ≤ B, then p_n(r, Kr) ≤ 2BK²r² for r ≥ Cn^(−α) log n.
  *Consequence (recorder):* a bound p_n(r, Kr) ≥ (nr)^(−x) with one fixed x, however large, would give growth of 𝔼N_n[n^(−α), ∞) for every α > x/(2+x). This contains Corollary A of the audit (Section 6.1), which had been proved by Gaussian isoperimetry with a worse range.
  *(Added on 22 December 2026, 22:33 PT.)* These statements are now Theorem 6 of `paper/large-nodal-components-lower` (Theorem 1⁺ with the general η, Theorem 3⁺, Corollary 4⁺). Both paper audits proved them again and found no gap, so there are three complete readings besides the author; there is still no second proof by another method. The sheet N091 now quotes Theorem 6 of the paper.
- **Levels that tend to zero** (audit, Section 6.2, Proposition B; one author, no reader yet): for the random plane wave the order R^(−2) is attained at levels ℓ_j → 0 along radii R_j → ∞.

## Open
An unconditional lower bound for the number of nodal components of diameter about n^(−α), α < 1, that tends to infinity; the order of M_α(n), conjecturally n^(2α+o(1)). The smallest missing statement: circuits have probability at least (nr)^(−x) for one fixed x.

## Record
Recorded on 22 December 2026, 08:20 PT: sheet N091 (summary, items (4)–(6) with proofs, credits, open questions; 7 pages), one line in `catalog/openness/C2_nodal.md` (block P067-Q18). No change was needed on the sheets N089, N093, N096, N225; they refer only to items (1), (2) of the sheet N091. No earlier paper contains a statement that is outdated by this record.
