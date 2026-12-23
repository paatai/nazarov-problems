Curated by Paata Ivanisvili

# AUDIT — target `saw-maximal-paths-5` (N210, catalogue P121-Q1; 22 December 2026, PT)

Every dimension d >= 2, laws with finite support and p_c <= P(w_0 = max) <= p_c + kappa(d), p_c = p_c^site(Z^d), kappa(d) > 0 not explicit: the full conjecture of N210 at the critical value and in a neighbourhood above it. For d >= 3 the critical value was the last open case. The other cases: `targets/saw-maximal-paths-3/AUDIT.md` (P(max) < p_c), `targets/saw-maximal-paths-4/AUDIT.md`, Part A3 (p_c < P(max) < 1), `targets/saw-maximal-paths-2/AUDIT.md` (the plane; the passage from one box to all paths). **Together they give the conjecture for every d >= 2 and every law with finite support** (sheet N210, Theorem 1).

## Files

| File | md5 |
|---|---|
| `constructor_A.md` (frozen 14:56 PT) | 2d772d50e5c75bb44c006a1423897fdb |
| `blind_statements_A.md` | 9c979db191e9ee3b9a474bb28b3ffc32 |
| `blind_hints_A.md` (not opened by the blind reader) | 5120e4b393f5360fc008d409551b9456 |
| `audit_hostile_A.md` (first version 15:05 PT, final 15:18 PT) | 2bd847ec9cb9c7846a801995e2d6efb3 |
| `blind_reconstruction_A.md` (complete proofs 15:24 PT, final 15:40 PT) | 8924fa994b0c24436c23c130aec5da83 |
| used from outside: `../saw-maximal-paths-2/constructor_A_part5.md`, Claim M (audited version md5 4e770278cc8c14fed9289f22f4add6cc; the file has now a list of corrections at its end) | |

Programs: `code_A/room_check.py` (constructor), `code_audit_A/` (hostile audit), `code_blind_A/` (blind reader). They are evidence only; no proof uses a computer.

## Verdict (22 December 2026, 16:10 PT): VERIFIED

| Statement | Hostile audit | Blind reconstruction (level 1) | Recorder (third reading) |
|---|---|---|---|
| Theorem 1: for every d >= 2 there is kappa > 0 such that for p <= p_c+kappa the origin is joined to the boundary of the box B_n by an open path without good edges with probability <= e^{-cn} | VALID | VALID, own complete proof; c can be chosen depending only on d | no gap found |
| Theorem 2: the conjecture for every finite law with p_c <= P(max) <= p_c+kappa, every d >= 2 | VALID, with Claim M in the form in which it was verified | VALID, from Theorem 1 and Claim M | no gap found |
| Lemma 1 (a pivotal site can be turned into a pivotal good edge by a local change), Lemmas 2 and 3 | VALID | not stated to the reader; he proved a lemma of the same kind for sites | no gap found |
| Claim M of `saw-maximal-paths-2`, part 5 (p_c <= p < 1: the conjecture follows from the one-box property (Pl)) | VALID WITH FIXES (`../saw-maximal-paths-2/audit_hostile_A5.md`); the implication holds as stated | VALID, level 1 (`../saw-maximal-paths-2/blind_reconstruction_A5.md`) | no gap found (Lemmas 2.1, 3.1, 4.1, 4.2 and Section 6 read) |

- **Which form of Claim M is used.** The property (Pl) of `constructor_A_part5.md`, 5.2, asks for a free step in *every* path that is open in the box. It is stronger than the property (Pl*) in the corrections of that file and in `../saw-maximal-paths-4/`, and it is false for p close to 1. Theorem 1 gives the stronger property for p <= p_c+kappa. So the form of Claim M that is needed here is the one that passed both checks as it stands.
- **The critical value.** Nothing is assumed about the existence of an infinite open cluster at p_c. In Claim M the value p = p_c needs an argument for the number of closed sites on a maximal path (Lemma 2.1 there); it uses percolation only at p' > p_c.
- **Level.** The blind reader used the statements file, the rules, `constructor_A_part5.md` and the statements of the sheet N210; the hints were not opened. He looked at the literature after his proofs were complete. He reports one deviation from the rules: a `git log` command for his own report file, after the proofs.
- **Roles.** The constructor of this part is the coordinator of the project. The hostile auditor also audited Part A2 of `saw-maximal-paths-4` and wrote two other reports on N210; none of these results is used here. The recorder read the constructor's file line by line as a third reader; he is the author of one of the proofs in `saw-maximal-paths-4` (Version B), which is not used here.
- **The two proofs of Theorem 1 are different.** Both use the scheme of Aizenman and Grimmett (two parameters, Russo's formula, a local change, a differential inequality). The constructor deletes good edges, empties a cube together with its outer layer, and treats the case in which both arms of the connection meet the cube at the same corner by an explicit list (Lemma 3). The blind reader deletes "weak" sites and empties a cube together with its neighbours, so that the short path between the two arms has a good edge itself.

## Changes of wording asked for by the auditor (optional; the frozen file was not changed)

1. Lemma 2: "In all cases the step is the first step" is true after the exchange of v and v' in case (2b); there it is the last step of the path from v to v'.
2. Theorem 2, second sentence (open paths): it holds for all p <= p_c+kappa, the critical value included. The sheet has it in this form (Corollary 2).
3. Section 4, item 5: for d >= d_0 the interval up to c_1 log d/d was also known.

## Imported results

Exponential decay below p_c for site percolation (Menshikov; Aizenman and Barsky; on the sheet: Antunovic and Veselic); Russo's formula; Claim M (this project).

## Known and new

New as far as we can tell (searches of 22 December 2026 by the constructor, the auditor and the blind reader; short, not exhaustive). Known: the scheme of the proof (M. Aizenman, G. Grimmett, J. Stat. Phys. 63 (1991), 817-835). Its combinatorial lemma is false as stated (P. Balister, B. Bollobas, O. Riordan, arXiv:1402.0834; they prove site percolation for d = 2, 3 and call d >= 4 open). A recent preprint announces the theorem on essential enhancements of site percolation on Z^d for every d (T. S. Tomar, Hexagon preprint server, hexagon:2611.00465v3, December 2026, 109 pages; the recorder read the abstract and the list of theorems and searched the text: no statement on diminished processes or on exponential decay). It is not used here. The sentence "for general enhancements it is open" in Section 1 of the constructor is therefore to be read with this addition.

## Open

- Values of kappa(d) and of the constants. (kappa(d) is extremely small in both proofs.)
- For p close to 1 the statement of Theorem 1 is false, since good edges need many closed sites; the range p_c < p < 1 is treated by another method in `../saw-maximal-paths-4/`, Part A3.

Recorded on the sheet N210 as Theorem 4 and as case (B) of Theorems 1 and 3 (22 December 2026, 16:10 PT; status: solved).
