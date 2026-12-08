# Paper audit 1, version 2 — `paper/quasisymmetry-scale/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; did not read `AUDIT_paper_2_v2.md`).
Audited files: `main.tex` md5 8980155f1b81fc4c17b6fa508e216ef5, `main.pdf` md5 62a9038816bc6bf38d777a3aa66d0d2a (28 pp.).
Scratch: `paper/quasisymmetry-scale/code_audit1_v2/`.

Status: IN PROGRESS (saved incrementally).

## 0. Verdict

(pending)

## 1. Line-by-line check of the mathematics

### 1.1 Sections 1–5 (version-1 material, Theorems A, A′)
- Diffed against version 1 (`git show 44ccab1:paper/quasisymmetry-scale/main.tex`, md5 027c8ed2…, = the FINAL v1 of
  STATUS.md). Sections 3–5 (Definition 3.1 to Lemma 5.3): 275 lines each; the only changes are A → I for I₀(2c) in
  §4.2 (definition, (R3), (N4)), Step 3 of Proposition 4.8 and (4.13), and one added last sentence in Remark 4.12
  ("The constructions of Sections 7 and 8 avoid this zonal term …"), which is correct (the polynomials f_n of (7.1) and
  (8.4) vanish at 0, so Lemma 3.5 has no P_n term). §§2.1–2.2: identical. §9: statements and proofs identical to v1
  Proposition B, Corollary B′, Lemma C (only moved from §1 to §9 and unlettered). Propositions 10.1 and 10.8: identical up
  to A → I. These parts passed two paper audits in version 1; I re-read them and found nothing new.
- §2.3 (new): Lemma 2.8 (uniform Mehler–Heine for F_{n,j}; Λ_j decreasing on [0, j_{j,1}]) re-derived: majorant
  |a_m| ≤ (c²/2)^m/(m!)² from (−n)_m(n+1)_m = (−1)^m∏(λ_n − i(i+1)) and λ_nξ ≤ (1+1/n)y²/4 ≤ c²/2; termwise limits;
  Λ_j′ = −j!2^j y^{−j}J_{j+1} (DLMF 10.6.6), J_{j+1} > 0 on (0, j_{j,1}] since j_{j,1} < j_{j+1,1}. Correct.
  Lemma 2.9 (i)–(iii): correct (the identity G = erfc via G′ = erfc′ and G(0) = 1; the two bounds on ∫e^{−2tX−t²}).
- The Bessel facts quoted in §2.3 are correct as stated (j_{ν,1} > ν, monotonicity/continuity in ν, McMahon-type
  asymptotics j_{ν,1} = ν + 1.8557571ν^{1/3} + O(ν^{−1/3}), DLMF 10.21.40).

### 1.2 Section 6 (jump function, Lemma 6.1)
(pending)

### 1.3 Section 7 (Theorem B)
(pending)

### 1.4 Section 8 (Theorem B_k, Corollaries C, D)
(pending)

### 1.5 Sections 9–10 (obstructions)
(pending)

## 2. Flagged items of STATUS.md
(pending)

## 3. Proved-vs-verified ledger
(pending)

## 4. Fixes F1–F8
(pending)

## 5. Scope and credit
(pending)

## 6. Bibliography
(pending)

## 7. Author line, acknowledgment, writing rule
(pending)

## 8. Compilation and md5
(pending)
