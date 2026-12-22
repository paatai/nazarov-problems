Curated by Paata Ivanisvili

# Confirmation — `paper/positivity-volume-analytic` (N084, N227; target `targets/positivity-volume-analytic`)

- **Read:** `main.tex`, md5 `4b3a24697769de1292bb3f8efb923412`, 785 lines, all of it. All md5 values in `STATUS.md` (`main.tex`, `main.pdf`, the two audits, the three reports of the target) agree with the files.
- **Times (PT, 21 December 2026):** start 17:30; first version 17:42; this version: see the last line.

## Verdict: CONFIRMED WITH CORRECTIONS

Theorems 1–5 and all lemmas and propositions are correct as printed, and I can justify every step of the proofs. All demanded fixes are in the text, in one of the forms proposed by the two audits, and none of them damaged anything.
The two corrections are small wording changes; no theorem, proof or number changes. They are in `code_confirm/corrections.diff` (`patch -p0` in the paper folder).

1. **P1.** Section 1.5, "Smooth metrics": "The proof in [Iv]" uses generalized analytic functions. The companion paper has two proofs, and the second one uses quasiregular maps instead.
2. **P2.** Abstract, last sentence: openness for smooth metrics is stated as a fact, although Section 1.3 says that we do not know whether the announced work of Logunov and Nazarov contains results for n ≥ 3.

The correction that this pair of papers really needs is in the other paper: its list of open problems contains what is proved here (`paper/local-asymmetry-sharp/CONFIRM.md`, C1).

## Corrections: exact texts

Every old text occurs exactly once.

**P1**, line 156. Old:

```latex
The proof in \cite{Iv} for smooth surfaces uses generalized analytic functions and is restricted to dimension two.
```

New:

```latex
The two proofs in \cite{Iv} for smooth surfaces use generalized analytic functions and quasiregular maps, respectively, and both are restricted to dimension two.
```

**P2**, line 46. Old:

```latex
For metrics that are smooth but not real-analytic the problem remains open.
```

New:

```latex
For metrics that are smooth but not real-analytic the problem remains open, as far as we know.
```

The corrected file has md5 `4c8b8b1e84ad0a6f42a653bd05bd97d3` and compiles in three passes: 17 pages, no error, no undefined reference, no overfull or underfull box.

## 1. The demanded fixes

I compared the final file with the audited one (md5 `702c0ccb…`) word by word. The changes are exactly the ones in this table.

| Fix | Line | Result |
|---|---|---|
| Audit 1, #1 (radii in the proof of Theorem 3(a)) | 476–480 | in, with the radii 0.6 and 0.65 of audit 2; correct |
| #2 (definition of β) | 68–70 | in, correct for open and closed balls |
| #3 (ε_0 in Theorem 5) | 436 | in, correct |
| #4 (uniform analyticity, Lemma 7.1) | 511 | in, correct |
| #5 (additive constant in (D)) | 541 | in, correct |
| #6 (a), (b) ("complete") | 46, 142 | in, own neutral wording; correct |
| #7 (a) (N_u and β) | 138 | in, with the condition that u is continuous on the closed ball; correct |
| #7 (b) (proofs of [Wa] not checked) | 138 | not used, by the decision recorded in `STATUS.md`; nothing false remains |
| #8 (a) (layers for n = 2) | 142 | in; agrees with [NPS, proof of Theorem 2.3 and Lemma 2.6] |
| #8 (b) (Lemma 4.3 and [DF, Proposition 5.1]) | 144 | in, correct |
| #9 (Appendix A of [Wa]) | 144 | in; "alternative proof" is the heading used there |
| #10 (who asked about the wavelength scale) | 158 | in, correct |
| #11 (C in the abstract) | 46 | in |
| #12 (inner radius) | 132 | in, as reference [Ch] |
| #13 (λ ≥ 3 in [NPS, Theorem 1.4]) | 60 | in |
| #14 (a) (form of [Iv]) | 751 | in, "companion paper, 2026" |
| #14 (b) (version of [Lo]) | 754 | in |
| Audit 2, issue 1 (radii) | 476–480 | in, word for word |
| Issue 2 ([DF, p. 182]) | 60 | in; Corollary 7.10 is about the whole manifold, as the text says (I looked at the page) |
| Issue 3 (a), (b) (lines in [DF]) | 142, 144 | in, correct |
| Issue 4 (a), (b) (Logunov and Nazarov, [MW]) | 130, 771 | in; agrees with [MW, §1.1] and with the companion paper |
| Issue 5 ([NPS, §7.2]) | 158 | in, in the form of audit 1, #10 |
| Issue 6 (a), (b) | 46, 142 | in, see audit 1, #6 |
| Issue 7 (additive constant) | 541 | in, in the form of audit 1, #5 |
| Issue 8 (β for the open ball) | 68–70 | in, covered by audit 1, #2 |
| Issue 9 (Harnack's inequality in [GT]) | 184 | in, correct |
| Issue 10 (unused environment) | — | removed |

## 2. Statements compared with the sheets and the verified reports

| Statement | Compared with | Result |
|---|---|---|
| Theorem 1 | N084, Theorem 1; constructor A, Theorem 1 | the same |
| Theorem 2 | N084, last part of Theorem 1; constructor A, Theorem 4 | the same; the radii are not controlled, as the text says |
| Theorem 3(a) | N084, Theorem 2; N227, (∗); constructor A, Theorem 2 | the same |
| Theorem 3(b) | N084, converse part of Theorem 2 | the same content, for every β ≥ 3 instead of every degree N ≥ 2; the short derivation in Section 8.2 is correct |
| Theorem 4 | N227, theorem, and its version for n ≥ 3 | the same |
| Theorem 5 | constructor A, Theorem 0 | the same |
| Abstract and introduction | the theorems | nothing stronger than the theorems; see P2 |

## 3. Proofs

I derived everything again from the printed text, including all constants and radii (these also by a script). The points where a referee would look first:

- **Theorem 3(a), new radii.** Lemma 3.1 for u(x/6) gives monotonicity of 𝒩_u on (0, 2/3]; 𝒩_u(1/4) ≤ 𝒩_u(0.6) ≤ C log(H_u(0.65)/H_u(0.6)); (3.3) with r = 3, r′ = 3.6 ≤ 4 bounds H_u(0.6) from below. Correct.
- **Lemma 3.1.** 𝒟_t = 𝒫 − (n−2)𝒟 + ℛ and the identity for 𝒫 − ℛ; the error stays O(ε)𝒟 because ℰ_t ≥ 0 and ε(t) increases. So C_0 does not depend on the frequency.
- **Lemma 4.2.** The weak-∗ limit suffices, since harmonic measure of the rectangle has an integrable density; a zero of α would have even order, against |S| ≤ μ(Q)/ϵ + C; v = c_0 at every point of (−1, 1). A bounded sequence K_k is covered.
- **Lemmas 4.3, 5.1, Proposition 5.2.** (4.2) with all constants; order of the choices ε′ → L → T′, K_0 and ϱ, η → c_*, κ′ → A → T → c_2 → K_0; no circle. Harnack's inequality for m⁺ − v covers both signs of v(x).
- **Theorem 5.** (6.1) is used only inside J_j (τ + η ≤ 4.01 < 5); (6.2) absorbs (n/2) log(1/(ηδ)) + C; thin layers δ_j ≤ C_4(j+2)2^(−j); in Case 1 the radius 1.24 lies in the initial interval; Hölder's inequality in the right direction.
- **Theorem 1.** Lemma 7.1: c_1, then Λ = 40/c_1, then η_g; the two-constants step uses |x + ζy/|y|| < 30 < 40; div(φ_1²∇(F/φ_1)) = 0 and ψ^(n−2) = φ_1² (n ≥ 3). Proposition 7.2: four doublings, 4r ≤ 0.77 η_g < r_g. Section 7.3 covers every R < inj(M) and every λ ≥ 3.
- **Theorems 2, 3(b), 4.** Lemma 8.1: the three sides, also for n = 3 (recomputed numerically for n = 3, …, 9); Proposition 8.2: 1 + e² < 9, e^(9R) = N^(9/10); degree exactly N in Theorem 4; the lift (8.3) checked symbolically in 26 cases.
- **Appendix A.** Factor 4 = max (1 − 1/m)^(−m), absorbed coefficient, the three sums, radius c_1 = 1/(2√n Λ_0).

No step is open. Taken as quoted and not proved again: the doubling estimate (D), the textbook facts from [GT], the inequality (5.4) of [BG], and the function E of [NPS, §6.1]. The preprint [Wa] was compared with the statements quoted from it; its proofs were not checked, and none of them is used.

## 4. The companion papers

- The three quotations of `local-asymmetry-sharp` are: Section 1.1, the bound a/log λ for all closed surfaces with a smooth metric (Theorem A there; correct); Section 1.5, the question about radii comparable to λ^(−1/2) on 𝕊² (Corollary D there; correct); Section 1.5, the method (P1). The title in [Iv] is exact.
- What the two papers say about [NPS], [MW], [Wa], [Ma] and the announced work of Logunov and Nazarov is compatible. They differ on [DF, p. 182]; the text here is the right one (correction C2 of the other paper).
- `local-asymmetry-sharp` does not quote this paper, and its Section 1.7 still calls the case n ≥ 3 unknown. The replacement text is C1 in `paper/local-asymmetry-sharp/CONFIRM.md`; it was compared with Theorems 1, 2 and 3 here.
- The open problems in Section 1.5 agree with the sheet N084 ("Still open": smooth metrics; the order on each single manifold; balls of radius comparable to λ^(−1/2)). Nothing in the list is proved in the paper, in the companion paper or on the sheets.
- Credits agree with the sheets: priority of Wang for both parts of Theorem 3; "new as far as we know" for Theorems 1 and 2 only.

## 5. Form

Author line exact; the prescribed sentence about the proofs occurs exactly once (line 716); no other mention of tools, no e-mail address; PDF metadata clean. A copy compiled in three passes: 17 pages, 0 errors, 0 undefined references, 0 overfull boxes; its text is identical with the text of `main.pdf`.

Last revision: 17:47 PT, 21 December 2026.
