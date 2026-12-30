Curated by Paata Ivanisvili

# AUDIT — target `union-two-spectra-2` (problem N132; 22 December 2026, PT)

**Subject.** Nazarov (Algebra i Analiz 5 (1993), §3.4) asked whether ‖f‖² ≤ C(E,Λ)∫_E|f|² holds with a constant that depends only on μ(E) and R, if the spectrum of f lies in a union of two sets with R(Λ_i) ≤ R. Known in this project: yes for μ(E) > 1/2 (`targets/zygmund-union-2`), and for all E for special unions (`targets/zygmund-union`). This target treats all sets E of positive measure. It shows that the method of bounded clusters, which gives the special unions, does not reach all unions, and it proves the uniform estimate for a new class of spectra, sums with few digits, which contains examples of unions that this method does not reach.

## Verdict (09:04 PT): VERIFIED — N132 stays PARTIAL
Notation: R(Λ) = sup_{r≠0} #{(λ,λ′) ∈ Λ² : λ−λ′ = r}; Σ_{d,D}(N) = {Σk_jN_j : |k_j| ≤ D, at most d of the k_j are nonzero}. The numbers are those of `constructor_A.md`; S1–S7 are those of `blind_statements_A.md`.
1. **Theorem 1 (S1).** For a finite simple graph without 4-cycles, of average degree A, and integers r_v growing by factors ≥ 10, the sets Λ_1 = {r_u+r_v : uv an edge}, Λ_2 = {r_v} are disjoint with R(Λ_i) ≤ 1. (a) A partition of the union into sets with R ≤ R′ and at most K representations of each difference between different sets has R′+2K ≥ A. (b), (c) Anchoring maps and coverings by few translates are excluded in the same way.
2. **Theorem 2 (S2).** For f = Σc_kz^k on 𝕋ⁿ with Σ|c_k|² = 1, at most d nonzero coordinates in every k, |k_j| ≤ D: P(|f| ≤ ε) ≤ Cε^c, with C, c > 0 depending only on d and D.
3. **Theorem 3 (S3).** For every m there are Q, F, depending only on d, D, m, with C(E,Λ) ≤ F for μ(E) ≥ m, N_{j+1} ≥ QN_j, Λ ⊂ s+Σ_{d,D}(N). No hypothesis on R(Λ).
4. **Theorem 4, Proposition 7 (S4, S7).** One sequence for all m, if log(N_{j+1}/N_j)/j^d → ∞; if log(N_{j+1}/N_j) ≥ κ_0j^{d+κ}, then C(E,Λ) ≤ (2/μ(E))exp(C log^{(d+κ)/κ}(C/μ(E))).
5. **Corollary 5 (S5).** One pair with R(Λ_1) = R(Λ_2) = 1, Λ_2 lacunary, without any partition, anchoring or covering as in Theorem 1 with finite parameters, for which sup{C(E,Λ_1∪Λ_2) : μ(E) ≥ m} < ∞ for every m > 0.
6. **Corollary 6 (S6), in the wording of F3.** Cube model, for fixed n and a fixed level of P(E): the constants are bounded on Hamming balls of bounded radius.

**Comparison with the question.** The question asks for all unions of two spectra. These results do not settle it for μ(E) ≤ 1/2: partial, as before. Literature status: STILL OPEN (unchanged).

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 0a53cba2602eeeda95ed7537b8cf1761 (audited); 960b1874c4623c195f3ed8aa7cfcd75d (now) | claims and proofs. Since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 534a00539708405fc4730636632dd2f1 | hostile audit, fixes F1–F4, accepted wording, supplements S1–S3 of the auditor (not to be confused with S1–S7 of the blind statements) |
| `blind_statements_A.md` | 498d9e71bfc54e8707a013c8de986143 | statements given to the blind reader |
| `blind_hints_A.md` | e42a060c9074a24fd02ded308e610a52 | hints for level 2; not opened by the blind reader |
| `blind_reconstruction_A.md` | 91634f405bee357b9e143297c7131704 | blind reconstruction |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical checks. No proof depends on them. `SKETCH.md`: ideas and failed attempts of the constructor; not audited.

## Checks
- **Hostile audit A** (08:01–08:31 PT): all claims VALID; F1–F3 minor (credit, "simple graph", quantifiers), F4 optional. Second proof of the coupling lemma by characters.
- **Blind reconstruction A** (level 1, from the statements only; 08:01–08:20 PT): S1–S7 VALID with own complete proofs, no correction of a statement.
- **Third reading** (recorder, 08:54–09:04 PT): `blind_reconstruction_A.md` read completely and every step checked; no error found. The recorder is the author of the hostile audit; the blind files were opened only after that report was final.
- **Text of the sheet.** Complete on the sheet: the proof of (x), which is the count of both reports, and the step from (xii) to (xi)(a), which is Proposition 7 of the blind reconstruction with J = 0. The rest is given as ideas. The recorder wrote this text; it has had no separate reader.

**The two proofs.**
| | constructor | blind reader |
|---|---|---|
| Theorem 1 | count of the pairs (r_u+r_v, r_u) | the same count |
| Theorem 2 | induction on d; decoupling with 2^d copies (Cauchy–Schwarz), conditioning on one block after another, Gaussian projection, \|E e^{itu}\| ≤ (1+bt²‖u‖²)^{−1/(8D)} | induction on d; random classes of variables, rotated by common phases, repeated about log(1/ε) times; hypercontractivity on a finite set of values |
| from 𝕋ⁿ to 𝕋 | exact coupling of x with independent phases | translations of x that imitate the rotations of the phases |
| low digits (Theorem 4) | Nazarov's form of Turán's lemma (quoted) | the same lemma, with an own proof as a negative moment |
| imported results | Nazarov 1993, Theorem 1.4 | textbook facts only |

## Fixes of the audit
All are listed in `constructor_A.md`, "Errata after the audit", and applied on the sheet.
- F1 (credit): sheet, paragraph "Credit" of the new subsection. A logarithmic small-ball bound follows from Carbery and Wright; the analogue for Gaussian angles (Zelenov 2020, 2021). Added by the recorder after comparison with the texts: Ullrich 1988, Favorov 1998 (from the literature section of the blind reconstruction).
- F2: "finite simple graph".
- F3: the second condition in the cube model is stated for fixed n and p, with the radius d.
- F4 (optional): in the errata only.

## Known and new
- *Known.* The estimate of Theorem 2 with C(log 1/ε)^{−c} in place of Cε^c (from Carbery–Wright; a few lines, audit, Section 4, item 2). Theorem 2 for linear sums Σa_jz_j, also for vectors and with negative moments (Ullrich, Favorov), and its logarithmic form for sums over several independent sequences (Ullrich). C(E,Λ) < ∞ for each fixed E (Mikheev; for Λ(p)-sets, p > 2). For d = 1 the uniform estimate is a case of Nazarov's theorem, because then R(Σ_{1,D}(N)) is bounded in terms of D. The link between graphs without 4-cycles and Sidon sets.
- *Credit for fixed E, added on 22 December 2026, 22:40 PT.* For sums of d different terms with coefficients ±1, Λ = {±N_{j_1} ± … ± N_{j_d} : j_1 > … > j_d} with N_{j+1} ≥ 3N_j, the finiteness of C(E,Λ) for each fixed E with μ(E) > 0 is due to A. Bonami, Ann. Inst. Fourier 20 (1970), no. 2, 335–402, Chapter IV, Theorem 5 (she writes that this chapter owes much to Y. Meyer); the Λ(p) property for N_{j+1} ≥ 2N_j is in Chapter II, Corollary 4. For the other sets it follows from Mikheev's theorem, as said above. For one spectrum with finite R, thickened on the line, a uniform estimate is due to O. Kovrizhkin, arXiv:math/0212129, Theorem 2. The sheet N132 and `paper/zygmund-union-large-sets` give these credits. The verified statements do not change: their point is that the bound depends on E only through μ(E).
- *New as far as the searches can tell* (constructor; auditor: eight web searches and the sources named in the audit, Section 4; blind reader: seven searches after the proofs were written): the use of these graphs for clusters; Theorem 2 with a power of ε in this generality; Theorems 3, 4, Proposition 7, Corollaries 5, 6.

## What stays open
- Nazarov's question for μ(E) ≤ 1/2, in both forms, already for two Sidon sets.
- Verified proofs for a fixed ratio N_{j+1}/N_j ≥ Q and all levels m (but see the remark in the next section), and for unions of a lacunary sequence and an arbitrary Sidon set. (30 December 2026: the second part (unions of a lacunary sequence and an arbitrary Sidon set) is settled, with a positive answer; see `targets/union-two-spectra-6/AUDIT.md`, Theorem 5.)

## Checked by one person only (not verified)
- **Remark S3 of the audit (Section 6), checked by nobody else.** If N_j | N_{j+1} and N_{j+1} ≥ (2D+2)N_j, then C(E,Λ) is bounded by a function of d, D and μ(E) for all E and all Λ ⊂ s+Σ_{d,D}(N); for example N_j = 10^j, D ≤ 4. Proof by compactness, no explicit bound; it uses K. E. Hare's extension of Mikheev's theorem (Colloq. Math. 56 (1988), Theorem B). On the sheet it stands under "What remains open" in one sentence with exactly this reservation. It is not in the index. A blind reconstruction and a hostile reading would be needed.
- Supplement S1 of the audit: Theorem 2 for other laws of the angles; Σ_{d,D}(N) is a Λ(p)-set for all p < ∞ as soon as N_{j+1} ≥ (2D+2)N_j.
- The remark after Proposition 7 of `constructor_A.md` (Λ(p) property if the ratios tend to ∞): checked by the auditor, not among the blind statements.

## Not entered
The optional item (8) for sheet N127 (Σ_{d,D}(N) with fast growth is a Λ(p)-set for all p < ∞ and satisfies (c)_p for all p > 2, although R = ∞ for d ≥ 2). The part on (c)_p is S7(iii), checked twice; the Λ(p) part has one check.

## Paper
The results are in no paper. `paper/zygmund-union` (final, 22 pages) contains only the special unions; no sentence of it is false now. The remarks of `targets/zygmund-union-2/AUDIT.md` on its lines 51, 75, 158, 637 and 750 still hold. The recommendation there, a new short paper on μ(E) > 1/2, could be extended by this target.

## Record
09:04 PT. Sheet N132 (9 pages): progress partial (before and after), literature status STILL OPEN (unchanged). New: items (x)–(xii) with proofs or ideas, the second condition in the cube model, credits, "What remains open", four references. Openness file `catalog/openness/E1_uncertainty.md` (P005-Q3), index entry N132.
