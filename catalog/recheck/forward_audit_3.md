Curated by Paata Ivanisvili

# Forward audit 3: N160, N219, N127

Tuesday 22 December 2026, started 15:26 PT, first version 15:38 PT. Rules: forward audit of the problems counted as "solved here". Exact replacements (old -> new text): `/tmp/coord/forward/3.md`. None of the three problems is own work.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N160 | **KEEP, TEXT** | yes, every d >= 2 and every p; d = 2 by Lai; near the critical exponent on unrefereed preprints of others | `audit_hostile_A1, _A, _B, _d3_A, _d3_B, _d3_C`; `blind_reconstruction_A` (level 2), `_d3_A`, `_d3_C` (level 2). **No blind reconstruction for d >= 4, p >= 2(d+1)/(d+3)** | focusing, plane wave, random signs: threshold exactly 2d/(d+1); counting lemma for d = 3 recomputed; the step without blind reconstruction re-derived; nothing found | T1, T3, T5, T6 |
| N219 | **KEEP, TEXT** | yes, every d >= 2, 2d/(d-1) < p < infinity; same provisos | the same files; W, Theorem 5 of B, Theorem D3(c), (d) | focusing at one point for all times and on all frequency scales: consistent, the constant blows up exactly at p = 2d/(d-1) | T2, T4, T7 |
| N127 | **KEEP, TEXT** | the printed conjecture: refuted for every p > 4. Not answered: one of its two implications for every p, and both for p <= 4 | `lambda-p-direction-two`: `audit_hostile_A`, `blind_reconstruction_A` (level 1); one set for all q > 4: `audit_hostile_S`, `blind_reconstruction_S` (level 2) | small-ball estimate, finite sets and lower bound for the Lambda(q) constant re-derived: correct | T8, T9 |

## N160 (Hypothesis Sph)
1. *Question.* Quoted correctly (arXiv:1001.2789, p. 2, opened). The source asks no question there; the conjectured range is that of Seeger's Problem 10 (arXiv:1701.06637, opened), where the function eta need not be radial. The theorem on the sheet is for radial psi; the general case follows by a dyadic decomposition in frequency.
2. *What rests on preprints of others.* d = 2: Lai, entirely (opened: Theorem C, (13.1); it uses refereed theorems only). d >= 3 and 2(d+1)/(d+3) <= p < 2d/(d+1): the manuscript of N158 and Temur, whose Theorem 1 is itself stated under the assumption of that manuscript. Below that range: refereed theorems only. All this is said in the first lines of the sheet, in `our_status`, in the paper (abstract, theorems, Section 1.3) and in AUDIT.md. The short title (README, REPORT) says only "in part based on unrefereed preprints": it does not say that d = 2 is not ours (T1).
3. *Checks.* README and REPORT define "verified" by hostile audit AND blind reconstruction. For d >= 4 and p >= 2(d+1)/(d+3) there was none; `our_status` says so, the sheet only says "checked by two readers" (T3). The missing part is short (the local estimate at the critical exponent, Proposition 3.1 of the paper); I re-derived it from the two hypotheses: correct.
4. *Credit.* For d >= 4 the proof of Lai's second preprint (fixed annulus) does not use the product form of the coefficients (his Section 8.2, Lemma 9.1). So the critical range for d >= 4 is close to his text. The project noted this itself (`second_check_N157_annulus_B.md`, Section 8), but not on the sheet (T5, T6).
5. *Priority.* No later text on Sph for d >= 3 found (preprint server and web, 15:32 PT). The preprints have no new version, no withdrawal.

## N219 (endpoint local smoothing)
1. *Question.* Both attributing texts opened (Roos-Seeger, formula (8.1) with epsilon = 0; Guth-Wang-Zhang, footnote 2); quoted correctly. The paper of 2011 prints the theorem for d >= 4 and "strengthen Sogge's conjecture", not a formal conjecture; the sheet says "attributed".
2. *Time interval.* The source has all L > 0 and times in [-L,L]; this follows from [1,2] by scaling because the number of derivatives is positive. Checked.
3. *d = 2.* Lai states the estimate for one frequency scale; the sum over the scales is Section 10 of the paper of 2011, used outside its hypothesis d >= 4. The sheet says it and names the two places where it is written out. Section 10 uses d >= 4 only through Lemma 6.2: confirmed.
4. Provisos, checks, credit as for N160 (T2, T4, T7). Without the two preprints the result for d >= 3 is p > 2(d+1)/(d-1); this fallback should be on the sheet.
5. *Status outside.* The manuscript of N158 is still not refereed, and a survey of November 2026 treats local smoothing as open for this reason. In the final count N157, N159, N160, N219 should carry the words "in part based on unrefereed preprints of others".

## N127 (Lambda(p)-sets and log-integrability)
1. *Is "disproved" right?* Yes, for the conjecture as printed: it asserts two implications for every 2 < p < infinity, and the second one fails for every p > 4 (epsilon < p-4). The example is robust: one set with property (c)_p for all p. The scan did not load for me; two earlier readers compared the quotation with it.
2. *Is the open half named?* Yes in the first lines of the sheet, in `our_status`, README and REPORT. **No in `OPEN_STATUS.md`** (table and block P004-Q3): "answered (disproved)" (T9). The words "for p <= 4 neither implication is decided" stand only inside the sheet (T8).
3. *Borderline entry.* The author asks for any implication between the two properties; none is known, and the natural half (from Lambda(p)-sets to log-integrability) is untouched. By the README definition of "partial" ("the question itself is still open") a strict reader could move it there. I keep it because a printed conjecture that is false is disproved; but it should be counted under "disproved" and never under "answered".
4. *Consistency.* No conflict with the theorems of Nazarov and Sartori (a difference set with the Lambda(p')-property makes the set itself Lambda(2p')) or with the necessary condition for progressions.
5. *Priority.* Search of 15:32 PT: nothing on this conjecture.
