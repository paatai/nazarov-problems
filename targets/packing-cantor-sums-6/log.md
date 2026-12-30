Curated by Paata Ivanisvili

# N191, all irrational pairs with s < 1: log of the constructor (started 2026-12-30 06:16 PT)

Every entry carries a tag [proved] / [heuristic] / [numerical] / [fails: why].

## Step 0
Reading: NOTE_from_coordinator.md, sheet N191, packing-cantor-sums-5, cantor-sums-liouville, cantor-sums-algebraic.
06:25 Read note, sheet (items (1)-(13)), [P5] constructor_A.md (Lemma 1, Theorem P, Lemma 2 (Matveev), Lemma 3, Theorem H, Lemma 5, Theorem E).
  cantor-sums-all-pairs(-2), cantor-sums-liouville in EX are about N189/N190 (Lebesgue measure, s > 1); only tools transfer.
06:40 First observations (to be checked and written in constructor.md, Section 1):
  (o1) Step 2 of the note, "bad ratios with pi >= eta: finitely many": FALSE. lambda_c = U_c/V_c for c with one extra digit at
       position i (i = 1,2,...) all have an exact partner of probability >= 1/2 and accumulate at mu* = (1-a)/(1-b). [to write]
  (o2) Step 3(i): height gives LENGTH of an exact coincidence >= c*level, but the weight is 2^{-t}, t = number of non-zero digits;
       a long sparse configuration has large weight. "Summable" not justified. [to write]
  (o3) Replacement: Evertse-Schlickewei-Schmidt (Ann. Math. 2002): number of exact coincidences with <= N non-zero digits is
       <= B(N) UNIFORMLY in (a,b) (a,b<1/2, irrational ratio) and in lambda. No algebraicity needed. [to prove]
  (o4) Resonant approximants (rational log-ratio) have infinitely many exact coincidences (periodic); elimination near such
       a pair gives no bound. [to write]
06:33 constructor.md Section 1, Steps 1, 2 written. Step 2: finiteness of bad ratios refuted (c_i with one extra digit).
06:40 Step 3 checked: (i) gap (weight 2^{-t} vs length), (ii) only very old levels, resonant approximants, common components.
06:45 Lemma U written with proof (ESS 2002, uniform in a, b, lambda). Corollaries U1 (immortal levels <= C(T)), U2 (no bounded chain).
06:41 Section 3 (resonance, epochs, gap at n ~ Q_{k+1}/10, (B1)/(B2)) written.
06:42 Section 4 written: Lemma 4.1 (discrepancy <= 3 for q points), Prop G', Cor G' (all irrational theta).
06:43 3.4 (integer bases: no exact coincidences, p-adic) and Section 5 (assessment: (A) heuristic, (B) as proposed refuted) written.
06:44 Cross-references fixed, 3.4 moved before Section 4, status line set (PARTIAL).
06:49 Section 6: exact search (cubic field units): control finds the all-ones overlaps; 8 non-resonant unit pairs: 0 exact coincidences.
06:50 Section 7: Orponen's mechanism (uniform relative error, homogeneous IFS) vs linear drift along resonance progressions here.
06:51 blind_statements.md written (Claims 1-7).
06:53 Step 1 remark (ii) qualified.
06:54 Remark 2.1 added (plan of the note needs l_0^C; ESS super-exponential; open).
06:54 Final read-through: Step 2 wording, 3.3 example, Section 7 qualified.
06:56 Corollary G'' (levels with sparse exact coincidences removed via Lemma U) added; Section 5 wording adjusted.
06:56 MAIN_READY.txt written (PARTIAL); constructor.md, blind_statements.md, code/exact_search.py frozen.
07:01 constructor_2.md started: Section 1 (only levels matter), Proposition V (valuations; trdeg; class R*).
07:03 Proposition W (dominated units: Lev finite) and Section 4 (answer to item 4) written in constructor_2.md.
07:04 Remark 3.1 (curves through a dominated unit point), numerical check (w^4,v^4): 0 coincidences; status set.
07:05 blind_statements_2.md written.
07:05 MAIN_READY_2.txt written; constructor_2.md, blind_statements_2.md frozen.
07:09 notes_medium.md: probability form of Theorem P [proved], Baker vs medium [heuristic], branching picture, open point for units.
07:09 Session summary: verdict (A) heuristic, (B) as proposed refuted (bounded complexity); MAIN_READY.txt + MAIN_READY_2.txt (PARTIAL) reported to the coordinator; frozen: constructor.md, blind_statements.md, code/exact_search.py, constructor_2.md, blind_statements_2.md. Open: medium complexity (all pairs), sparse middle-aged (transcendental pairs), non-dominated units (exact coincidences).
