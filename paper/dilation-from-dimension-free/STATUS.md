Curated by Paata Ivanisvili

# STATUS: "From the dimension-free dilation inequality to the sharp one: an obstruction and a sufficient property", version 1.1

Status: DRAFT, paper audit pending (only for the additions of version 1.1; version 1.0 is FINAL, both paper audits ACCEPT WITH FIXES, all fixes applied)

- **Date:** 21:36 PT, 29 December 2026. **Pages:** 12 (version 1.0: 10), `amsart`, 14 references. **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55). The paper presents a PARTIAL result. It does not claim to answer the question of Bobkov and Nazarov for A -> A_delta and n >= 2.
- **md5:** `main.tex` d40664d063a7a4eba59505930c5a2699, `main.pdf` f279b504eb3a54b1ae48fbb631365ec9 (the md5 of the PDF changes with every build). Version 1.0: `main.tex` f161e92aab79110cdac5b593064abed9.
- **Compilation:** `TZ=America/Los_Angeles nice -n 10 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull boxes. Abstract: 1920 characters. All theorem, equation and section numbers of version 1.0 are unchanged (compared label by label).

## What is new in version 1.1
Section 7 and the sentences that refer to it (list in `REVISIONS.md`).
- Lemma 7.1, Theorem 7.2: a proof of the sharp inequality (1.3) for A -> A_delta by localization. NOT new as a result (Bobkov-Nazarov 2007, Fradelizi 2009) and close to Fradelizi's proof. Together with Section 6.1 it gives the second statement of Theorem 1.4 without quoting (1.3).
- Proposition 7.3: none of the assumptions (M), (P), (E), (1.1) of Theorem 1.4 can be dropped. New as far as we know; the only part that needs an argument is the example without (M).
- Remark 7.4: (1.1) can be replaced by a much weaker inequality.

## Sources (md5)
| File | md5 | used for |
|---|---|---|
| `targets/dilation-self-improvement/constructor_S.md` | e20eeb8038fa53283797ae41119b6885 | the use of the localization theorem in Theorem 7.2 |
| `n104_audit_hostile.md` | 1993279ea06a48c1c8602c20b7c9409c | Proposition 7.3 (its F2), Remark 7.4 (its Section 8), credits (F1, F3), C1, C2 |
| `n104_blind_reconstruction.md` | 6bd99b5bcc47505908b4e603b5b3520e | the computation at the end of the proof of Lemma 7.1 |

## Which part was checked by whom
| Part | Checks before the paper audit |
|---|---|
| Sections 1-6 (except the new sentences) | version 1.0, two paper audits |
| Lemma 7.1 | proved in the blind reconstruction (Lemma 2 there) and, in another form, in the constructor's text (Lemmas 2-4, VALID) and in Section 5 of the audit |
| Theorem 7.2 | the same argument in the constructor's text (Step 3, VALID) |
| Proposition 7.3, without (M) | written by the auditor, checked by the integrator only |
| Remark 7.4 | stated by the auditor without details; details by the integrator, no second reader |

The integrator who wrote Section 7 is also the blind reader of N104. So Section 7 has not been read by an independent third person.

## Points that a paper auditor should attack
1. Lemma 7.1: the direction of monotonicity in Case 1 (after the reflection the density is nonincreasing and the gap has its LEFT end point in F); Case 2 if D accumulates at alpha; the replacement of Y by Z.
2. Theorem 7.2: semicontinuity of f and Phi, the case of a point mass, I is contained in K, no atoms.
3. Proposition 7.3: (P) and (E) for the operation without (M); the claim that condition (5.1) at x is the same for A and A' (measures on segments that are not point masses have densities).
4. Remark 7.4: the bound t <= |x-y|/R and the monotonicity of delta t + C t^2.
5. Wording: that Section 7 is not presented as a new derivation of (1.3), and that Section 1.1 ("We do not answer it") and Section 1.4 still describe the content correctly.
