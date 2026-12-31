Curated by Paata Ivanisvili

# AUDIT — target `pv-cauchy-measures-2` (N054; 22 December 2026, PT)

Second target on N054 (measures in ℂ whose principal-value Cauchy transform vanishes almost everywhere on the measure). First target: `targets/cauchy-pv-zero-density/AUDIT.md`, paper `paper/cauchy-pv-zero-density/`.

## Verdict (22 December 2026, 06:25 PT): VERIFIED — N054 stays PARTIAL (stronger)

ν is a finite complex Borel measure on ℂ, C(ν) the principal value of its Cauchy transform, C_*ν the maximal transform, Cν(z) = ∫dν(w)/(z−w). A *solution* is a ν with C(ν) = 0 |ν|-almost everywhere.
- **Theorem 1.** At |ν|-almost every point with C_*ν < ∞ (more generally at |ν|-almost every point where the truncations are bounded up to o(density)), ν has an atom or finite upper linear density.
- **Theorem 2.** So |ν| restricted to {C_*ν < ∞} = point masses + Σg_iH¹|_{Γ_i} on countably many rectifiable curves + a part of zero linear density. (The last part is a countable sum of measures of finite Menger curvature: supplement S1 of the audit, see check 3.)
- **Theorem 3.** Every solution is ν = Σm_jδ_{z_j} + Σg_iH¹|_{Γ_i} with complex m_j, g_i. (The same if C(ν) exists almost everywhere and takes only countably many values.)
- **Theorem 4.** ν without atoms is a solution if and only if ν = gH¹|_E, E countably 1-rectifiable, g ≠ 0 on E, and (Cν)² has an approximate limit H¹-almost everywhere on E.
- **Theorem 5.** A Borel set carries a non-zero complex solution without atoms if and only if it is not purely unrectifiable. Explicit solutions with Cauchy transform 2sinh(½∫_E dw/(z−w)) for bounded E of positive length on a line (there positive) or on a Lipschitz graph with small constant.
- **Corollary 6.** For E ⊂ ℝ compact, of positive length, without interior points, the positive solution of Theorem 5 has finite logarithmic energy and is not critical with respect to any compact polar set (negative answer to Problem 5.1 of the list of W. Van Assche, 2008, both forms).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | d82e5553463f90e923d39fe1827f0c04 at the audit; now 03b3be28294568f25b91277b023712a3 (new last section "Errata after the audit") | statements and proofs |
| `blind_statements_A.md` | d5eeecfa65686b321bf21e904fd8be98 | statements for the second reader |
| `blind_hints_A.md` | c190406e6ae7825704d87cb06c268e2c | hints for the second reader |
| `audit_hostile_A.md` | 594e53a61f3379c207df15be2fe5338a | hostile audit; code `code_audit_A/` |
| `blind_reconstruction_A.md` | 79f306b629d9e9f2deb96ca3962cf3a6 | blind reconstruction, code `code_blind_A/` |

The programs are numerical evidence; no proof uses them.

## Checks

1. *Hostile audit A* (05:00–05:35 PT, final before the blind report existed): all claims VALID, no error in a proof; five required fixes on credit, wording and citations (F1–F5), one simplification (O1), three small supplements (S1–S3). The T1 theorem was compared with the original (Acta Math. 190 (2003), Theorems 0.1 and 0.3, Sections 0.3.3 and 1.1). Attacked: the L² bound that does not depend on the number of scales (absorption with a constant that depends on δ only), the flatness lemma (clusters, atoms), the count of the energy near the stopped discs, the order of the constants, both directions of Theorem 4, exponential integrability in Theorem 5(ii).
2. *Blind reconstruction A, level 1* (statements only, hints not opened; 05:20–06:24 PT, final): all claims VALID as they stand, no correction, with complete own proofs. The proof of Theorems 1 and 2 is different and does not use a T1 theorem. The kernel is conj(x−y)/(|x−y|²+Φ(x)Φ(y)); the triple integrals of its symmetrization with the densities (1,1,1), (f,f,f) and (1,f,f̄), f = dν/d|ν|, are expressed through K1, Kf and Kf̄, and this gives ∫|K1|²d|ν| ≤ C∫|Kf|²d|ν| plus an error that is small with f−1 in the mean (Lemma 1). An additional stopping rule on the curvature controls this error; that the measure does not look like an atom at the stopped scales is proved directly (Lemma 4). Theorem 5(ii): Dahlberg's theorem in place of uniform integrability; Corollary 6: a sign argument on ℝ∖E. Numerical tests in `code_blind_A/`.
3. *Recorder*, who is also the hostile auditor: the audit was final (05:35 PT) before the blind report existed (first skeleton 06:12 PT). The blind proofs were then read line by line, in the version of 06:21 PT, and compared with the final version of 06:24 PT (small clarifications): correct. Its key identity and Lemma 1 were also tested numerically in 1200 cases (400 random discrete measures, three choices of f; `code_audit_A/recorder_identity_check.py`). So Theorems 1 and 2 have two independent proofs. The outline on the sheet follows the constructor's text and mentions the second proof. The proof of Lemma 6 in the blind report does not use that the upper density is positive; so it also proves the supplement S1 of the audit (the part of zero density in Theorem 2 is a countable sum of measures of finite Menger curvature), which therefore has two proofs and is on the sheet.

**One check only (hostile audit):** Remarks 9.5(a) and (b) of `constructor_A.md` (all solutions on a line; no positive solution on the boundary of a convex set unless it is carried by a line); the supplements S2 (criterion for solutions with atoms) and S3 (Theorem 5(i) for unbounded E of finite length). On the sheet 9.5(a), (b) and S2 are marked so; S3 is not on the sheet. *Update (22 December 2026, 23:18 PT):* 9.5(b), 9.5(a) and S2 have been checked since then. They are Remarks 10.3, 10.4 and 10.2 of `paper/pv-cauchy-structure`; both paper audits found the proofs complete and correct, and the sheet says so. S3 is not in the paper and still has one check only.

## Fixes

F1 (Jones and Poltoratski: complex measures on a line), F2 (Nazarov, Treil and Volberg: finite upper density), F3 (Tolsa's Theorems 1.1 and 1.3), F4 (atoms): applied on the sheet; F5 (numbers of two citations). All are listed as errata at the end of `constructor_A.md`.

## Known and new

Known: Theorems 1 and 2 for positive measures (Tolsa, GAFA 2007), Theorem 1 for complex measures on a line (Jones and Poltoratski 2004), the part of finite upper density for complex measures in substance (Nazarov, Treil and Volberg; Léger); many positive solutions on subsets of ℝ (Melnikov, Poltoratski and Volberg 2008). Theorem 4 is an elementary consequence of Theorem 3 and of the jump relations; Theorem 5(i) is elementary. For Corollary 6 an unrefereed preprint of A. Koide (5 December 2026) has priority, with other measures.
New as far as we can tell: Theorem 1 for complex measures with infinite density, hence Theorem 3; both proofs (a T1 theorem with absorption; the trilinear identity of the blind reconstruction); Theorem 5(ii) and (iii).

## Recorded: N054 stays partial

Closed: the first item of "What remains" on the sheet (complex solutions without atoms and with infinite upper density). Also answered: which sets carry solutions without atoms, and so which conditions on the carrier force ν = 0 (pure unrectifiability, for measures without atoms).
Open: a description of all weights g for a given rectifiable set E (Theorem 4 only reformulates the condition), and of the sets that carry positive solutions.
The sheet was reorganized: item (2) contains the old items (2), (2′) and (4); item (3) contains the old item (3); item (4) is new; items (1) and (5) are unchanged.

## Sentences that become outdated (not changed)

- `paper/cauchy-pv-zero-density/main.tex` (md5 `53e35a025eb21bfa4fbf6594fbcc3894`): l. 141 ("We do not know whether Theorem 3 holds for all complex measures without atoms") and l. 771 (Section 11.2, "We do not know whether every complex solution without atoms is carried by countably many rectifiable curves"): answered, yes. Theorems 5 and 6 there (complex measures of finite upper density; locally holomorphic phase) are contained in Theorem 3 here. The abstract and l. 74 stay true. The paper needs a short note. *(Done on 22 December 2026, 19:35 PT: dated notes in the paper.)*
- `targets/cauchy-pv-zero-density/AUDIT.md`: "Open: complex solutions without atoms and with infinite upper density" is answered.

**Added on 2026-12-30, 15:27 PT.** All complex solutions are described now by a parametrization: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). It does not list the weights g on a given set E; for this question the state is that of `targets/pv-cauchy-measures-3/AUDIT.md`.

**Added on 2026-12-30, 22:55 PT.** N054 is solved since 30 December 2026, 22:17 PT, as an open-ended question, for all finite measures, positive or complex; the label with its limits and all votes are at the end of `targets/cauchy-transform-zero-12/AUDIT.md`. The statements on the label above describe the state at their time.

**Added on 2026-12-31, 06:30 PT.** N054 is partial again, see the end of `targets/cauchy-transform-zero-12/AUDIT.md`. No theorem has changed.
