Curated by Paata Ivanisvili

# AUDIT — target `nodal-small-components-clt` (N088, local version; 22 December 2026, PT)

**Subject.** The number N_ρ(f_n) of nodal components of diameter at most ρ/n of the random spherical harmonic f_n of degree n, for a fixed ρ > 2j (j = 2.404… the first positive zero of J₀): exact asymptotics of the variance, and a central limit theorem.

## Verdict (22 December 2026, 02:40 PT): VERIFIED — partial result on N088
Let h_n = n(n+1)∫(f_n⁴ − 6f_n² + 3)dσ over the unit sphere, g the random plane wave, φ a uniform phase, ν_ρ(T) the mean number per unit area of the components of diameter ≤ ρ of {g(y) + T cos(y₁+φ) = 0}.

**Theorem 1.**
(a) b_ρ = (8/3) lim_{T→0} T⁻⁴(ν_ρ(T) − ν_ρ(0)) exists and is finite; more precisely ν_ρ(T) = ν_ρ(0) + (3/8)b_ρT⁴ + O(T⁶ log³(1/|T|)).
(b) N_ρ(f_n) = 𝔼N_ρ(f_n) + b_ρh_n + R_n with 𝔼R_n² ≤ Cn² for all n ≥ 2.
(c) |Var N_ρ(f_n) − 576 b_ρ² n² log n| ≤ Cn² for all n ≥ 2.
(d) If b_ρ ≠ 0: the normalized N_ρ(f_n) is asymptotically normal, with Wasserstein distance ≤ C/√(log n) for n ≥ n₁(ρ), and its correlation with h_n tends to sgn b_ρ.

**Proposition N** (added 03:02 PT). There is δ > 0 such that b_ρ < 0 for all ρ ∈ (2j, 2j+δ). More precisely, for ρ = 2j+D and D ↓ 0:
b_ρ = −(7/48 + o(1)) K² ν_ρ(0) with K = log(1/D)/log log(1/D).
So for these ρ the order n² log n is exact, (d) holds without a condition, and the correlation with h_n tends to −1. In terms of the definition of b_ρ: a weak plane wave, added to g, lowers the density of the small components. The proof gives no explicit δ. Proof: Section 4 of `audit_hostile_A.md`; confirmed in `second_check_proposition_N.md`.

The constants depend on ρ. **Not proved:** b_ρ ≠ 0 for the other ρ > 2j (simulations give b_ρ < 0). **Nothing follows for the number N(f_n) of all components**; statements (a), (b) of the sheet N088 stay open.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | eaa2fe8ebb028fcdac57694df817c58f (audited); 61dc71e27cb36dc28ad887379ee37ee8 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 783bb588ddb0d0432e3efe800834d721 | hostile audit |
| `blind_statements_A.md`, `blind_reconstruction_A.md` | 2314b349f85306564b16e86b2afad2c7, 937b3dd103ff70b3db04bc818bb862fb | blind reconstruction, level 1 |
| `second_check_proposition_N.md` | 500338c1e7b8557c03e798efda158de5 | second check of Proposition N |

`code_A/`, `code_audit_A/`, `code_blind_A/`, `code_check_N/`: numerical tests; no proof depends on them.

## Checks
- **Hostile audit A** (01:00–02:15 PT). All lemmas and Theorem 1 (a)–(d) VALID; no gap. Fixes F1–F5 concern the range of n in (d), one credit, numbers in a table, and wording. The fourth chaos was tested exactly for three functionals with a known constant b.
- **Blind reconstruction A** (level 1, statements only; 01:06–02:19 PT). (a)–(d) VALID with a complete proof of its own; no correction. Same structure (local functional, few modes, vanishing of the second chaos, one resonant number in the fourth chaos). Different: asymptotics of the correlations of the modes from the two-point kernel by geodesic geometry instead of recurrences; a truncation at log D modes at distance D for the orders ≥ 6 instead of a dyadic sum; a direct proof of the central limit theorem for h_n with the rate 1/log n in the Wasserstein distance; 𝔼[h_nR_n] = O(n²). The hypothesis ρ > 2j is not used (for ρ < 2j everything is trivial with b_ρ = 0). Test: for the nodal length the same scheme gives the known constant 1/32.
- **Third reading** by the recorder, who is the author of the audit and opened the reconstruction only after the verdict: read completely, no gap.
- **Second check of Proposition N** (02:13–02:51 PT) by a reader who had no part in the audit (he is also the recorder of Proposition N). Knowing only the statement and the idea, he derived the formula for b_ρ, the constant and the frozen modes himself; then he read the proof line by line: CONFIRMED, no gap, no wrong constant. Tests: with all critical points in place of the small components the same formula gives exactly the constant 1/(27π²) of Cammarota and Wigman; a direct count of components of g + T cos(y₁+φ) agrees with it for T = 0.5 to 1.1; the model law of the modes was simulated down to D = 10⁻⁸⁰. **Level of verification:** the proof was found by the auditor and has one independent line-by-line check; there is no blind reconstruction of Proposition N.
- **A second proof of the sign in Proposition N** (added on 22 December 2026, 21:29 PT): `targets/nodal-small-diameter-components/constructor_A.md` (04:50 PT) proves b_ρ ≤ −cK²ν_ρ(0) for ρ slightly above 2j. It was written without knowledge of Proposition N and does not give the constant. The hostile audit there found it VALID after a complete line-by-line check and was then stopped, because the result is contained in Proposition N; its blind reconstruction was stopped before any proof was written. So the sign has two independent proofs, each read by a second person; the constant has the proof and the check named above.
- **Leading term of the variance, a third derivation:** Proposition M (c) in Section 3 of `targets/nodal-variance-lower/audit_hostile_C.md` (there b₄ = 24b_ρ), confirmed by a second reader (`second_reading_proposition_M.md` in that folder).
- **Numerical values of b_ρ** (evidence only; three independent programs, different methods): about −1.3·10⁻³, −2.9·10⁻³, −4.1·10⁻³, −4.5·10⁻³ for ρ = 5.5, 6, 7, 12. On the sphere (n = 20, 40, 80) 𝔼[N_ρh_n]/n² grows like 576b_ρ log n with the same b_ρ for ρ ≥ 6.

## Fixes of the audit
| Fix | Content | Status |
|---|---|---|
| F1 | (d) for n ≥ n₁(ρ) only | on the sheet N088; errata 1 |
| F2 | credit: Cammarota–Marinucci 2022 (number of critical points) | on the sheet N088; errata 2 |
| F3 | the regression values in 9.1 are not approximations of b_ρ | other numbers on the sheet N088; errata 3 |
| F4 | constants locally bounded in ρ | errata 4 |
| F5 | rate in the theorem of Marinucci and Wigman | errata 5 |

## Known and new
- *Known:* the variance of ∫H₄(f_n), asymptotic to 576 n⁻² log n, and its central limit theorem (D. Marinucci, I. Wigman, Comm. Math. Phys. 327 (2014), Lemma 3.2 and Proposition 3.4); that a geometric functional is asymptotically a multiple of ∫H₄(f_n), for the nodal length (D. Marinucci, M. Rossi, I. Wigman, Ann. Inst. Henri Poincaré Probab. Stat. 56 (2020)) and for the number of critical points (V. Cammarota, D. Marinucci, J. Theoret. Probab. 35 (2022)); the vanishing of the second chaos for invariant functionals (L. Gass, D. Marinucci, G. Peccati, F. Pistolato, M. Stecconi, arXiv:2512.17076).
- *New as far as we can tell:* Theorem 1, that is, exact variance asymptotics and a limit theorem for a number of nodal components of random spherical harmonics. Searches of 22 December 2026 (18 arXiv queries, full texts of the closest papers of 2025–2026; independently six searches in the reconstruction) found nothing of this kind.

## Proposition N: what else the second check says
- No further ρ and no explicit δ follow from the argument. The sign is not automatic: for a similar event the coefficient is positive.
- Also proved, not on the sheet: for every fixed θ > 1 and all small D the number of components with diameter in (2j+D, 2j+θD] (unit 1/n) has a negative coefficient too, so the variance asymptotics and the central limit theorem hold for it.
- Sketched only, not on the sheet: the same for components of length slightly above 2πj/n or enclosed area slightly above πj²/n².
  *Added 22 December 2026, 04:45 PT:* the case of the length is now proved, with hostile audit and blind reconstruction: `targets/nodal-short-components/AUDIT.md`; on the sheet N088 it is Proposition 2, and Proposition N is Proposition 1. The case of the area is still a sketch.

## What stays open
(a) and (b) of N088 for the number of all components; whether b_ρ ≠ 0 for every ρ > 2j (proved only for ρ slightly larger than 2j); the behaviour of b_ρ as ρ → ∞; uniformity in ρ.

## Record (22 December 2026)
Sheets: N088 (new theorem, previous results, head line, what remains open), N096 (one sentence in the idea of the proof of Theorem 2), N094 (one sentence in "What remains"). `catalog/openness/C2_nodal.md`, block P040-Q2 / P067-Q16. One line in `targets/nodal-variance-lower/AUDIT.md`, part C, "What stays open". Index entry N088 by the coordinator.
Proposition N, 03:02 PT: sheet N088 (proposition, ideas of the proof, head line, what remains open); `catalog/openness/C2_nodal.md`, same block; `/tmp/coord/yaml/N088.yaml`, `/tmp/coord/log/N088.md`, `/tmp/coord/progress/N088.md`.
