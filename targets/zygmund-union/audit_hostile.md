# Hostile audit (with literature duty) — zygmund-union (P005-Q3 / N132)

Auditor role: hostile referee (protocol `targets/ROLES.md`). Audited version: `constructor_A.md` (430 lines, timestamp Dec 7 00:59)
and `NOTE.md` ledger C1–C9 (74 lines, Dec 7 00:58). Source checked: Nazarov's archived English draft `paper.tex`
(5506 lines, fetched into `/tmp/zu_audit/`, not into the repository).

**Status: IN PROGRESS** (skeleton saved early; sections are filled in as the audit proceeds).

## 0. Cited statements checked against the draft (line numbers of `paper.tex`)
- Theorem 1.4 (l. 1114–1126): $\|p\|_W\le(14/\mu(E))^{n-1}\sup_E|p|$, $p=\sum_{k\le n}c_kz^{m_k}$, $m_k\in\mathbb Z$ distinct, $E\subset\mathbb T$ measurable. MATCHES A0(d).
- Lemma 3.3 (l. 3491–3502): $\|p\|_{L^2(I)}\le\{A\mu(I)/\mu(e)\}^{n-1/2}\|p\|_{L^2(e)}$, $p$ exponential polynomial of order $n$ with imaginary exponents, $e\subset I$. MATCHES A6-arc.
- (in progress)
