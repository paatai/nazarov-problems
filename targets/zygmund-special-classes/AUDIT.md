Curated by Paata Ivanisvili

# AUDIT — target `zygmund-special-classes` (N133; 22 December 2026, PT)

## Object

R = R(Λ) is the largest number of representations of a non-zero integer as a difference of two elements of Λ ⊂ ℤ; C(E,Λ) is the best constant in ‖f‖² ≤ C(E,Λ)∫_E|f|² for the f with spectrum in Λ; C is an absolute constant.

- (a) log C(E,Λ) ≤ C·(R/|E|)·log(2K) if E is a union of at most K arcs.
- (b) log C(E,Λ) ≤ C·(R/|E|)·log(2N) for every measurable E, |E| > 0, if Λ lies in an interval of length N ≥ 1.
- (c) For K = 1 and R = 1 the order 1/|E| in (a) is right.

(a) and (b) are Proposition 1 in Section 5 of `targets/hadamard-log-power/second_check_proposition_B.md`, where they were found as a by-product. This folder has no `constructor_A.md`. (c) was on the sheet before (item (5); `targets/zygmund-exponent/AUDIT.md`).

| File | md5 |
|---|---|
| `targets/hadamard-log-power/second_check_proposition_B.md` | be0ebb05fddfc43effb6de0c6db3b72e |
| `blind_statements_A.md` | 699ca10ecc2f7448cc0d2b61fdd49e28 |
| `blind_reconstruction_A.md` | 3ffff24f5f652591ea47d8e4e7e3dc97 |

## Checks

| Check | Time | Result |
|---|---|---|
| Second reading of the proof of (a) and (b), line by line | 02:01 PT | VALID, no gap; changes of wording, all carried out. Reported in `second_check_proposition_B.md`, Section 5; the reader left no file of his own. |
| Blind reconstruction, level 1 (`blind_reconstruction_A.md`) | 03:28 PT | (a), (b), (c) VALID, no correction; own complete proofs. |
| Recorder's reading of the proof printed on the sheet, together with Steps 1, 2 and 4 of the preceding theorem, which it uses | 04:01 PT | no gap |

**No separate hostile audit is on file.** A file `audit_hostile_A.md` was announced, but at 04:01 PT it was not in this folder. So the sheet says of (a) and (b) "checked by a second reading and by an independent reconstruction". The recorder is also the author of the blind reconstruction.

## The two proofs

1. *On the sheet* (the shorter one, because it uses steps that are printed there). The local estimate for arbitrary small shifts (Gram determinants and the Turán–Nazarov lemma) is applied to short arcs around the end points of the components of E. In one step the shortest component grows by the factor 9/8, at the cost C^n with n ≤ 8R/|F|. For (b) the set E is replaced by a sublevel set of |f|² of the same measure, which is a union of at most N arcs.
2. *In the blind reconstruction.* A combination of n+1 equally spaced shifts without bad part gives a difference equation with unimodular roots, valid on all of 𝕋. In one step the measure of a union of at most K arcs grows by the factor 4. The Turán–Nazarov lemma is not used for (a). For (b) the zeros of f near and far from the arcs of length 1/N are counted.

## Errata to `blind_reconstruction_A.md` (the file was not changed after its final version)

- Section 9, "I also found no theorem that contains (a) for one arc with the bound exp(C R/|E|)": for one arc the bound exp(B(R)/|E|) is classical (Mandelbrojt's theorem; F. Nazarov 1993, Section 4.3; proofs by Belov and by Mikheev). Only the linear dependence on R is not stated there. The report was written without knowledge of the sheet.
- Section 9, last item: the quoted bound with the exponent 2+ε can be replaced by log C(E,Λ) ≤ C·R²/|E|² (sheet N133). So log C(E,Λ) ≤ C·(R/|E|)·min(log(2K), R/|E|).

## Known and new

- Known: one arc, up to the dependence on R. With log(2K)+log(2R/|E|) in place of log(2K), and the same for N, both bounds are in `paper/zygmund-exponent` (with explicit constants).
- New as far as we can tell: (a) for K ≥ 2 and (b) in the present form.

## What stays open

- Whether the factor log(2K) is needed. If it can be dropped for all K, then log C(E,Λ) ≤ C·R/|E| for all measurable sets, and β* = 1: for a trigonometric polynomial f replace E by a sublevel set of |f|².
- β* ∈ [1,2] is unchanged.

## Not on the sheet

`blind_reconstruction_A.md`, Section 7: for K equally spaced arcs of equal length the factor log(2K) is not needed, for any Λ (proof in five lines from (a) with K = 1). Nobody else has read this remark.

Recorded on the sheet N133 on 22 December 2026, 04:01 PT (status unchanged: partial).
