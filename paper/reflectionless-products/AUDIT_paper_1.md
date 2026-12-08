# Paper audit 1 — `paper/reflectionless-products/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; `AUDIT_paper_2.md` not read).
Audited version: `main.tex` md5 690cad7f7e1f4907bfd15428962ac43e, `main.pdf` md5 dfa7fc120695d11d3f95f74708f55f83
(both recomputed at the start of the audit; they match `STATUS.md`). 20 pages.
Scratch files: `paper/reflectionless-products/code_audit1/`.

Status: IN PROGRESS (saved incrementally).

## 1. Line-by-line check of the mathematics

### §2 (Theorem A)
- (2.1)–(2.3), closed form of c_{d,s}: checked (a − n/2 = (β+1)/2 with n = d−1, a = (s+1)/2).
- Lemma 2.4: checked. (i) the bound (|x'−y'|²+(t−τ)²)^{(1−s)/2} ≤ |x'−y'|^{1−s} uses 1−s<0; (ii) h(t) = c_{d,s}|t|^{−1−β}
  for |t| ≥ 1 and h bounded above and below on |t|<1: correct.
- Lemma 2.5: checked. Operator norm of DK(z) = max(1, s)|z|^{−s−1} = s|z|^{−s−1} since s > d−1 ≥ 1. The splitting into
  U×U, U^c×U, U×U^c, U^c×U^c and the identification of the mixed pieces with ∫_{U^c} ψ R(fμ) dμ are correct; the
  independence of ψ and U is correctly argued.
- Proposition 2.8: checked step by step (uniform bound C_f, limit of Λ_n for u ≠ 0 via the tail bound C_3(n−n_0)^{−β},
  the diagonal case u = 0 via oddness of K(·,0) on the shell, dominated convergence on the finite measure ν×ν on J×J).
- Proof of Theorem A (converse with f = a(x')G(t)): correct.
- Remark 2.9 (a)–(c): correct (c: uniqueness of Haar measure on bounded slices plus π–λ).

(continued below)
