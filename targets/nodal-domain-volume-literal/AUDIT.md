Curated by Paata Ivanisvili

# AUDIT — target `nodal-domain-volume-literal` (problem N093; 29 December 2026, PT)

**Subject.** Nazarov and Sodin (J. Math. Phys. Anal. Geom. 12 (2016), Section 1.1.3, p. 208) write that P{vol(G₀) < ∞} > 0, "but we still do not even know how to prove that this probability is 1, not mentioning any efficient tail estimate for its distribution". G₀ is the nodal domain of the origin of a stationary Gaussian field F on ℝ^m. The hypotheses in force are (ρ1)–(ρ4) of their Theorem 1, for every m. The target treats the sentence in this generality.

## Verdict: VERIFIED (hostile audit and blind reconstruction passed)

1. **Theorem 1.** For all m ≥ 2, ε > 0 and every ω(t) → 0 there is a field with (ρ1)–(ρ4), spt ρ = ℝ^m, real-analytic paths and |k(x)| ≤ k(0)e^{−x₁²} such that (A) P{vol(G₀) = ∞} ≥ 1 − ε and (B) P{t < vol(G₀) < ∞} ≥ ω(t) for all large t.
2. **Theorem 2.** For every ω(t) → 0 there is an isotropic field on ℝ² with C^∞ paths, k ≥ 0, k(x) → 0 and an absolutely continuous ρ with support ℝ² such that vol(G₀) < ∞ almost surely and P{vol(G₀) > t} ≥ ω(t) for all large t.
3. **Theorem 3** (consequence of a theorem of Duminil-Copin, Rivera, Rodriguez and Vanneuville). For m ≥ 3 and k(x) = e^{−|x|²/2} we have P{vol(G₀) = ∞} > 0.

Numbers elsewhere: Theorems C, D, E of the sheet N093; Theorems 1.1, 1.2, 1.3 of `paper/nodal-domains-infinite-volume`.

**Not covered:** planar fields with k → 0 and a covariance that changes sign (the random plane wave), planar fields whose spectral measure charges no line, the monochromatic wave in moderate dimensions m ≥ 3, and tail bounds for given fields.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S.md` (version 2, 20:38) | 820257ece4978c0ed4fad9898e5ee92d | statements, proofs, proposed text |
| `blind_statements_S.md` | 3aec7144861b5455d84d0fad67dd7608 | statements given to the blind reader |
| `audit_hostile_S.md` (EX: `n093_audit_hostile.md`, 21:00) and its code folder | 815db96c1dfb16a387316d1fee936880 | hostile audit |
| `blind_reconstruction_S.md` (EX: `n093_blind_reconstruction.md`, 20:39 to 20:50) | c880b7fb1e493de65c42518beb336791 | blind reconstruction, level 1 |

## Checks, claim by claim

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem 1 (A), (B), all properties of F | VALID, every step derived again | PROVED, own proof |
| Theorem 2, tail | VALID (multi-scale Peierls argument, Lemmas 1–4) | PROVED, own proof (two scales) |
| Theorem 2, vol(G₀) < ∞ a.s. | VALID; the law is isotropic, so Alexander's Theorem 3.4 applies; second route: Theorem 4 of `paper/nodal-domains-bounded` | PROVED, with Alexander's theorem as quoted |
| Theorem 3 | VALID (mass transport) | PROVED (gradient bound on balls) |
| Headline, table, proposed text | VALID WITH FIXES (issues 1–8) | "answered, negatively, in the generality in which it is printed"; lists the same open cases |

## Fixes and where they were carried out

| Issue | Correction | Place |
|---|---|---|
| 1 | Alexander's Theorem 3.4: the printed proof needs the invariance under reflections | sheet, Section 2 and end of Section 3.1, credit of (1); paper, Sections 1.4 and 8; `nodal-domains-bounded` version 1.1; problems.yaml |
| 2 | a planar example with k → 0 contradicts Conjecture 3.11 only under the hypotheses of Theorem 3.10 there | sheet, Section 3.1; paper, Section 1.4, problem (1) |
| 3 | scope: m ≥ 3 for natural fields is due to others; the example for m = 2 has mass on lines; k → 0 is open | sheet, first page, Sections 3.1 and 3.6; paper, abstract and Section 1.4 |
| 4 | polynomial tails for β > 2 (Muirhead, Vanneuville); box crossings alone give no rate | sheet, Section 2; paper, Section 1.4 |
| 5 | credit to Muirhead and Severo for slow decay | sheet, Sections 2 and 3.1; paper, Section 1.4 |
| 6 | "form fixed in advance" replaced by a statement with quantifiers | sheet, after Theorem C; paper, after Theorem 1.2 |
| 7 | normalization k(0) = 1 | one sentence in Section 1 of the sheet |
| 8 | k → 0 cannot be weakened to all directions but one | sheet, comments to Theorem C; paper, Section 1.4 |

**One correction to the audit itself.** It said that the numerical evidence of Barnett and Jin for giant nodal domains in dimension m ≥ 3 is in the paper of Sarnak and Wigman (arXiv:1510.08500). The text of that paper mentions their experiments for m = 2 only. The statement on m ≥ 3 is in Beliaev, Muirhead and Wigman (Adv. Math. 378 (2021), Section 1.2). Sheet and paper cite the latter.

## Which proofs were used

The paper and the sheet follow the **blind reconstruction** for all three theorems. Its proofs are shorter: ω is arbitrary, the paths are entire, the amplitudes are fixed before the frequencies, and one lemma on two scales replaces the multi-scale argument. The hostile audit read the constructor's proofs. So the printed proof of the two-scale lemma (Lemma 5.1 of the paper) was checked by its author, by the integrator and, line by line, by both auditors of the paper. In fact (i) before Lemma 2.3 the integrator replaced a citation by a short proof.

## Side result (three readers)

Theorem 2.2 of K. S. Alexander (Ann. Probab. 24 (1996), p. 1656) is false as printed. Its proof uses the theorem of Gandolfi, Keane and Russo (1988), which assumes the invariance under the two axis reflections. Counterexample: rotate F₀(s,y) = g₀(s) + ½(g₁(s)cos y + g₂(s)sin y) by 45°. Found in the hostile audit (Section 3 there, with the field of Theorem 1); this simpler example is by the integrator, who is the same person. Both auditors of the paper compared it with the text of the journal and confirmed it. A simpler counterexample is g(t_1−t_2) with one stationary Gaussian process g. Theorems 1–3 do not depend on it.

## Independence

The integrator (sheet, paper, this record) was the hostile auditor of the target. Constructor, hostile auditor and blind reader were three different readers. All checks were made by automated readers. The paper is final (two independent paper audits: ACCEPT WITH FIXES, all fixes applied). The status of N093 is decided by a status panel and not by this record.

## Decision on the status (29 December 2026, 9:46 PM PT)

A panel of three readers voted: A "disproved as printed" (60 to 40), B "stays partial" (65 to 35), C "stays partial" (70 to 30); `catalog/recheck/panel_N093_A.md`, `_B.md`, `_C.md`. A change needs three votes, so the label stays "partial". What would change it: the random plane wave, or a planar field with k(x) → 0 for which the probability is smaller than 1. The published sheet has one more quotation (Sodin, Lectures on random nodal portraits, Question 5); md5 of `problem.tex`: c978954d07d66f9c9aff8843e75d2ee9.
