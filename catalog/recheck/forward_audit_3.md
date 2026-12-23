Curated by Paata Ivanisvili

# Forward audit 3: N160, N219, N127

Tuesday 22 December 2026, started 15:26 PT, first version about 15:35 PT, final version 15:38 PT. Rules: forward audit of the problems counted as "solved here". Exact replacements (old -> new text): `/tmp/coord/forward/3.md`. I was not constructor, auditor, blind reader or recorder of any of the three; I once proposed an additional item for the sheet N127, which was not entered.

| Problem | Verdict | Question fully answered? | Hostile audit / blind reconstruction | Own attack, one line | Text changes |
|---|---|---|---|---|---|
| N160 | **KEEP, TEXT** | yes, every d >= 2 and every p; d = 2 by Lai; near the critical exponent on unrefereed preprints of others | `audit_hostile_A1, _A, _B, _d3_A, _d3_B, _d3_C`; `blind_reconstruction_A` (level 2), `_d3_A`, `_d3_C` (level 2). **No blind reconstruction for d >= 4, p >= 2(d+1)/(d+3)** | focusing, plane wave, random signs: consistent, threshold exactly 2d/(d+1); the part without blind reconstruction (d >= 4) read once in the paper, the counting lemma for d = 3 recomputed; nothing found | T1, T3, T5, T6 |
| N219 | **KEEP, TEXT** | yes, every d >= 2, 2d/(d-1) < p < infinity; same provisos | the same files; W, Theorem 5 of B, Theorem D3(c), (d) | focusing at one point for all times and on all frequency scales: consistent, the constant blows up exactly at p = 2d/(d-1) | T2, T4, T7 |
| N127 | **KEEP, TEXT** | the printed conjecture: refuted for every p > 4. Not answered: one of its two implications for every p, and both for p <= 4 | `lambda-p-direction-two`: `audit_hostile_A`, `blind_reconstruction_A` (level 1); one set for all q > 4: `audit_hostile_S`, `blind_reconstruction_S` (level 2) | small-ball estimate, finite sets and lower bound for the Lambda(q) constant re-derived: correct | T8, T9 |

## N160 (Hypothesis Sph)
1. *Question.* Quoted correctly (arXiv:1001.2789, p. 2, opened). The source asks no question there; the conjectured range is that of Seeger's Problem 10 (arXiv:1701.06637, opened), where the function eta need not be radial. The theorem on the sheet is for radial psi; the general case follows by a dyadic decomposition in frequency.
2. *What rests on preprints of others.* d = 2: Lai, entirely (I opened Theorem C, (13.1) and Lemma 13.1 and did not check the proof; by the two checks of the project it uses refereed theorems only). d >= 3 and 2(d+1)/(d+3) <= p < 2d/(d+1): the manuscript of N158 and Temur, whose Theorem 1 is itself stated under the assumption of that manuscript. Below that range: refereed theorems only. All this is said in the first lines of the sheet, in `our_status`, in the paper (abstract, theorems, Section 1.3) and in AUDIT.md. The short title (README, REPORT) says only "in part based on unrefereed preprints": it does not say that d = 2 is not ours (T1).
3. *Checks.* README and REPORT define "verified" by hostile audit AND blind reconstruction. For d >= 4 and p >= 2(d+1)/(d+3) there was none; `our_status` says so, the sheet only says "checked by two readers" (T3). Because of this gap in the checks I read the proof for d >= 4 and the critical exponent in the paper (Sections 3-5, 7.1, 7.2, 7.5; one reading, exponents recomputed): no gap found. For d = 3 I recomputed only the counting lemma (6.3); the rest of Section 6 I did not read. The two preprints were not checked by me.
4. *Credit.* For d >= 4 the proof of Lai's second preprint (fixed annulus) does not seem to need the product form of the coefficients: I looked at his Sections 3.3, 8.2, 9.1 and 9.3; the same is said in `second_check_N157_annulus_B.md`, Section 8 (marked there as not audited). So the critical range for d >= 4 is close to his text, and the sheet should say so (T5, T6).
5. *Priority.* No later text on Sph for d >= 3 found (preprint server and web, 15:32 PT). Lai and Temur: no new version, no withdrawal (pages opened today). The page of the manuscript of N158 was not opened again.

## N219 (endpoint local smoothing)
1. *Question.* Both attributing texts opened (Roos-Seeger, formula (8.1) with epsilon = 0; Guth-Wang-Zhang, footnote 2); quoted correctly. The paper of 2011 prints the theorem for d >= 4 and "strengthen Sogge's conjecture", not a formal conjecture; the sheet says "attributed".
2. *Time interval.* The theorem of 2011 has all L > 0 and times in [-L,L]; this follows from [1,2] by scaling because the number of derivatives is positive (paper, end of Section 7.5; checked).
3. *d = 2.* Lai states the estimate for one frequency scale; the sum over the scales is Section 10 of the paper of 2011, used outside its hypothesis d >= 4. The sheet says it and names the two places where it is written out. That Section 10 uses d >= 4 only through Lemma 6.2 agrees with the parts of it that I read; checker B of the planar preprint read it line by line for d = 2.
4. Provisos, checks, credit as for N160 (T2, T4, T7). Without the two preprints the result for d >= 3 is p > 2(d+1)/(d-1); this fallback should be on the sheet.
5. *Status outside.* The manuscript of N158 is not refereed; by `deep_check_N158_B.md` a survey of November 2026 treats local smoothing as open for this reason (I did not open it). In the final count N157, N159, N160, N219 should carry the words "in part based on unrefereed preprints of others".

## N127 (Lambda(p)-sets and log-integrability)
1. *Is "disproved" right?* Yes, for the conjecture as printed: it asserts two implications for every 2 < p < infinity, and the second one fails for every p > 4 (epsilon < p-4). The example is robust: one set with property (c)_p for all p. The scan did not load for me; two earlier readers compared the quotation with it.
2. *Is the open half named?* Yes in the first lines of the sheet, in `our_status`, README and REPORT. **No in `OPEN_STATUS.md`** (table and block P004-Q3): "answered (disproved)" (T9). The words "for p <= 4 neither implication is decided" stand only inside the sheet (T8). The definition of "verified" in REPORT is met here.
3. *Borderline entry.* The author asks for any implication between the two properties; none is known, and the natural half (from Lambda(p)-sets to log-integrability) is untouched. By the README definition of "partial" ("the question itself is still open") a strict reader could move it there. I keep it because a printed conjecture that is false is disproved; but it should be counted under "disproved" and never under "answered".
4. *Consistency.* No conflict with the theorems of Nazarov and Sartori (a difference set with the Lambda(p')-property makes the set itself Lambda(2p')) or with the necessary condition for progressions.
5. *Priority.* Search of 15:32 PT: nothing on this conjecture.

## For the final report
- N160 and N219 (also N157, N159, not on my list) rest in part on unrefereed preprints of others: d = 2 on Lai; d >= 3 near the critical exponent on the manuscript of N158 and on Temur. If one of these fails, the four entries fall back to "partial". The report should say this next to the count, not only in the entries.
- N127: count it as "conjecture disproved as printed", with the open implication in the same sentence.
- REPORT states without exception that "verified" needs a blind reconstruction; parts of several entries have none and say so. One added sentence is enough (T10, optional).
