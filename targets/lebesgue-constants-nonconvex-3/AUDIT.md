Curated by Paata Ivanisvili

# AUDIT: target `lebesgue-constants-nonconvex-3` (problem N223; 29 and 30 December 2026, PT)

**Subject.** Nazarov's conjecture (recorded by Liflyand 2006, Section 4.2): for every bounded W ⊂ ℝⁿ that contains a ball the Lebesgue constants of NW are at least c lnⁿN. Two parts. **Part L** (constructor A, 29 December): finite sets A ⊂ ℤ² with full and sparse rows, and the planar lattice statement [0,N)² ⊂ R ⊂ [−CN,CN]². **Part O** (older text, 29 December): sets that are definable in an o-minimal expansion of the real field, every n ≥ 2.

## Verdict: all claims passed the hostile audit and the blind reconstruction (level 1). The conjecture stays open; the status of N223 stays partial.

| Claim | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| L1: ‖A‖ ≥ cε^{3/2} log s (L/log(e²LΛ))^{1/2}, arbitrarily many sparse rows | VALID | PROVED, other proof |
| L2, L3: the same for lattice sets, every lattice direction | VALID | PROVED |
| L4 (main): ‖A‖ ≥ c log X log Y if ≥ κY rows have ≥ δX points and the other rows carry ≤ (XY)^{1−ε} points | VALID | PROVED, other proof |
| L5 (main): ‖R‖ ≥ c log²N if in one lattice direction all but N²(N/m)^{−ε} points lie on lines with ≥ δN/m points | VALID | PROVED |
| L6: a counterexample has > ½N²(N/m)^{−ε} points on intermediate lines in every direction | VALID | PROVED |
| L7: rows made of residue classes of one modulus | VALID | PROVED |
| O: definable W: ‖ℤⁿ∩(NW+b)‖ ≥ cN^{1/2}, or W is a polyhedron up to dimension ≤ n−1; in both cases c(n) lnⁿN | VALID WITH FIXES (credit, one reference) | PROVED, other proof |

The auditors and the blind readers worked independently. Only automated readers were involved.

**Statements with fewer readers.**
- *Quantitative forms 4⁺, 5⁺, 6⁺* (blind reader, Section 8: no windows; full rows need only X^{1−α/4} points). The integrator derived every step again (30 December): **valid**. So two readers, the finder included. They are the form in the paper; L4, L5, L6 are special cases.
- *E1, E2 of the hostile auditor* (a window of scales; intermediate rows at most Λ times as many as the full ones, loss 1/Λ). The integrator checked both: valid. With the lemmas of the blind reader one gets E2 for a window of scales and with the loss 1/log(2Λ) instead of 1/Λ. This version is **new and has been read by nobody but the integrator**; it is a separate last section of the paper, nothing else depends on it, and it is not on the sheet. *(Added on 31 December 2026: these are Theorem 7.1 and Corollary 7.2 of `paper/lebesgue-definable-sparse-lines`, final since 30 December 2026. Both paper auditors derived them again: valid.)*

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | ab1e1c279a567ac617a28ae350d840ee | version 2, the audited text of L1–L6 |
| `constructor_A2.md` | a3bf2dd07cbfc352ef7041363809ed6f | L7 and the example of ramps |
| `blind_statements_A.md`, `blind_statements_A2.md` | e4355a57…, 4c8d85ad… | statements given to the blind reader |
| `audit_hostile_A.md` | d5195a3e8f5580c1485af5032219ca08 | hostile audit of L1–L7, with E1, E2 |
| `blind_reconstruction_A.md`, `code_blind_A/` | 0a45e7ed49c04b7cee5b55fde33ca68d | L1–L7 and 4⁺, 5⁺, 6⁺ |
| `ominimal_text.md` | 4f1f416bb4422f3d655cc9112e58f9e5 | the audited text of O |
| `audit_hostile_ominimal.md` | 22a4b625ba574f5f9d37e345226f2a37 | hostile audit of O |
| `blind_statements_ominimal.md`, `blind_reconstruction_ominimal.md` | –, 2666837c9aa3a7981751d541cd9de66a | O |
| `code_integrator/` | – | test of the central inequality (evidence only) |

(In the exchange folder the audits and reconstructions have the names `n223_3_audit_hostile.md`, `n223_3_blind_reconstruction.md`, `n223_3_blind_code/`, `n223_ominimal_audit_hostile.md`, `n223_ominimal_blind_reconstruction.md`; `ominimal_text.md` is `older_texts/n223_ominimal_text.md`. One line was put in front of `code_blind_A/test_lemmas.txt`.)

## Where the claims are, and which proof is taken

Paper: `paper/lebesgue-definable-sparse-lines/main.tex` (new; the three older papers of N223 are final). Sheet: items (xvii)–(xix).

| Claim | Paper | Sheet | Proof in the paper |
|---|---|---|---|
| O, curved boundary piece | Theorem 1.1 | (xvii)(a) | blind reader, Proposition 2: a test function with two layers, no sections and no asymptotic formula. The text under audit (Lemma P with plane sections) is the second proof |
| O, alternative and c(n) | Theorem 1.2, Corollary 1.3 | (xvii)(b) | geometry: blind reader, Lemma 1. Polyhedra and stability are quoted from `paper/lattice-lebesgue` (Theorems 1.7(1), 1.5); lattice points on lower-dimensional sets: argument of the hostile auditor. The blind reader has a self-contained proof for polyhedra, too (Lemmas 3–5) |
| 4⁺, L4 | Theorem 1.4, Corollary 1.5 | (xviii)(a) | blind reader, Sections 1–3, 8. Sheet: constructor's proof (random classes and the tree inequality) |
| L7 | Theorem 1.6 | (xviii)(d) | blind reader, Section 4 |
| L1 | Theorem 1.7 | (xix), outline | blind reader, Section 5. Second proof: constructor, scheme of Cohen, Davenport and Pichorides |
| 5⁺, 6⁺, L5, L6 | Corollaries 1.8, 1.9 | (xviii)(b), (c), (e) | blind reader, Sections 7, 8 |
| L2, L3 | Corollary 1.10 | (xix), last sentence | blind reader, Section 6 |
| extension of E1, E2 | Theorem 7.1, Corollary 7.2 | not on the sheet | integrator |

## Fixes required by the audits, and where they were carried out

| Audit, no. | Fix | Where |
|---|---|---|
| L, 1 (C1) | Gowers' question is about sets all of whose nonempty rows are large, and Hanson answered it; the version with arbitrary other rows is a stronger question | paper 1.5 "Rows"; sheet, credits |
| L, 2 (C2) | Bloom–Green: Lemmas 2.1, 2.2, Proposition 3.1 | not needed: the paper proves the construction and cites the article without numbers |
| L, 3 (D3) | passage from a bounded set W to R | paper 1.4, first paragraph (on the sheet: item (i)) |
| L, 4 (D1) | the corollaries on lines are automatic where the square itself has intermediate lines | paper, after Corollary 1.10; sheet (xviii)(c) |
| L, 5 | r ≥ N/2 − 3/2; data of Pichorides' paper | paper: Lemma 6.1 replaces the count; reference checked with Crossref |
| L, D6 | for a fixed set W hardly anything new | paper 1.6 |
| A2, cosmetic | range of the ramps | paper, after Theorem 1.6: N ≤ y < 2N or −N ≤ y < 0 |
| O, 1 | credit: Liflyand 1986/89, Brandolini 1990 | paper 1.5; sheet, Section 2 and credits |
| O, 2 | source for C² cells and frontiers: van den Dries–Miller, 4.2 and 4.7 | paper 2.2; sheet, proof 15 |
| O, 5 | "if at least one cusp changes the set" | paper, after Corollary 1.3; sheet, "Still open" |
| O, 3, 4 | concern Lemma W | Lemma W is not integrated |
| integrator | the text cites Theorem 1.6 of `paper/lattice-lebesgue`; in version 4 it is Theorem 1.7 | paper, sheet |

## Literature checked by the integrator (30 December 2026)

Opened: Liflyand 2006 (Theorems 1.3, 4.2, 6.1, Section 6.2), Petridis (Theorem 1.2 and the question after it), Hanson (Theorems 1.2, 1.3), Bloom–Green (Lemmas 2.1, 2.2, Proposition 3.1), Burgin–Mao (cites Petridis and Hanson, no result on small rows), van den Dries–Miller (4.2, 4.4, 4.7, revised version of 2001), Brandolini 1990 and 1993 (excerpts). Bibliographic data: Crossref. Not opened: Podkorytov 1984 (quoted from Liflyand), Liflyand 1986/89, Wilkie, Stein. No earlier result with arbitrary additional small rows was found. New for the paper: Liflyand's question on intermediate growth, and Podkorytov's convex sets with the order lnᵖN, p > 2; by Corollary 1.3 they are not definable in any o-minimal expansion of the real field.

## Not integrated

Lemma W, its example and its last sentence, and the remark that clean Hölder arcs in a counterexample are straight (`ominimal_text.md`, Sections 5, 6): checked by the hostile auditor (VALID, two with fixes), but not among the statements of the blind reconstruction. E1 (Theorem 1.7 with the hypothesis on the order of the rows only in a window of scales): valid, but not in the paper. E2 is contained in Theorem 7.1.

## Record

Constructor A: 29 December, 21:28–23:01 PT. Hostile audit of L1–L7: finished 23:10 PT. Blind reconstruction of L1–L7: 23:16–23:35 PT. O: hostile audit 23:08–23:20 PT, blind reconstruction 23:08–23:15 PT (the auditor of O had an own, weaker proof before; he says so). Integration: 29 December, 23:50 PT, to 30 December. All checks were made by automated readers. Numerical tests are evidence only.
