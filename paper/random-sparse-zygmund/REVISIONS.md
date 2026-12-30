# Revisions — paper/random-sparse-zygmund

Response to `AUDIT_paper_1.md` (referee 1) and `AUDIT_paper_2.md` (referee 2), both PASS WITH MINOR REVISIONS.
Labels such as A1-R3 or A2-O2 mean item R3 of audit 1 or item O2 of audit 2. "Old" line numbers refer to the audited
`main.tex` (md5 `dd0aff8a…`, 756 lines), "new" line numbers to the revised `main.tex` (md5 `39af02b7…`, 766 lines).
Question 1.1 stays open everywhere. No theorem, proposition, lemma, remark or equation number changed: Proposition 9.4
now has part (a), the old statement, and a new part (b), and the three references to the old statement (new l.220,
l.655, l.659) now say "Proposition 9.4(a)".

## Files

| File | Old md5 | New md5 |
|---|---|---|
| `main.tex` | `dd0aff8aa49100e1576c927e55e6ede6` | `39af02b7940eac6b990fad7bfd08da46` |
| `main.pdf` | `833c457e98e5a2fceef65ac7f7ee3800` (17 pp.) | `bab0a8db58ef93043cc1c196604a436b` (18 pp.) |
| `code/checks.py` | `ebed5ef9932918554bcae7b8303ae805` | `0a535501cc3329301d252471b7192e1f` |
| `code/checks.txt` | `b94ff974a67ce79e19e31161487b3288` | `9dc6dffe330518c23c6cd52a38f0b4c8` |

Build: three pdflatex passes; the log has no warnings, no undefined references and no overfull or underfull boxes;
`latexmk -c` afterwards. PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. The author line
and the acknowledgment line are unchanged.

## Required changes

**A1-R1 = A2-R3 (abstract, old/new l.49; also old/new l.175).** Merged. The abstract now says "we determine the exponent
of m in the optimal constant when 1/(1−p), respectively 2/(1−p), is not an integer". Line 175 now says that the exponent
can be determined "for unions of arcs if 1/(1−p) ∉ ℤ and for their periodizations if 2/(1−p) ∉ ℤ", which is the
condition j/(1−p) ∉ ℤ of Theorem 1.8 written out for j = 1, 2.

**A1-R2 = A2-R4 (§11, old l.718 → new l.731).** Merged, with two deviations from both proposed texts. New text: "For fixed
m and a fixed number of arcs, if 2/(1−p) ∉ ℤ, the periodized arcs aligned with long progressions are the worst sets up to
factors depending only on p, and they determine the exponent of m; if 1/(1−p) ∉ ℤ, the same holds for unions of arcs,
with single arcs as the worst sets (Theorem 1.8)."
- Both proposals state "worst sets up to factors depending only on p" (or "independent of m") unconditionally. Theorem 1.8
  gives matching bounds, differing by the factor 4·28^{2ℓ_j−2}γ_{ℓ_j}, only when j/(1−p) ∉ ℤ, that is, when s_j = ℓ_j.
  Otherwise the upper bound is 2/c_{s_j}(m) with s_j = ℓ_j + 1, which exceeds the lower bound by a factor of order m^{−2},
  so the paper does not prove the claim in that case. The integrality condition therefore governs the whole sentence.
- Referee 1's "arcs aligned with long runs" became "single arcs": C(E, Λ) is invariant under rotations of E, so all
  arcs of length m are equally bad, and the lower bound of Theorem 1.8(a) for j = 1 is attained by every single arc.

**A1-R3 (§9.2 after Proposition 9.4, and §11 old l.720).** Preferred option applied, as the new part (b) of
Proposition 9.4 (statement new l.642, proof new l.649; the old statement and proof are now part (a), new l.641 and
l.647). There is one difference from the sentence that referee 1 proposed. The event Ω'_n in the proof of Theorem 1.10
already contains {Λ_q(A_n) ≤ C} with C = C_q(η/2). So (b) holds with probability at least 1 − η for κ'_η itself, and
Theorem 1.10 need not be applied with η/2. The proof is the Hölder argument of (a): μ(F^{(D)}) ≥ m/2, Theorem 1.10 with
m/2 gives ∫_{F^{(D)}}|f|² ≥ (c_*(m/2)/4)‖f‖², and the error is at most C²θ'_C(m)^{1/r}‖f‖² ≤ (c_*(m/2)/8)‖f‖², so
C(E, A_n) ≤ 8/c_*(m/2). The sentence before the proposition (old l.629 → new l.636) now cites Theorems 1.6 and 1.10.

The §11 paragraph (old l.720 → new l.733) is rewritten. Its old range n^{3(1−p)/2−ε} ≲ k claimed more than
Proposition 9.4 proved. The new paragraph fixes η and the event Ω'_n of the proof of Theorem 1.10, which has probability
at least 1 − η for large n. It lists what is covered on Ω'_n: periodizations of unions of at most κ'_η(m, n) arcs
(Theorem 1.10), sets close in measure to periodizations of unions of at most κ'_η(m/2, n) arcs (Proposition 9.4(b)),
and sets of measure close to one. For the last family it cites Theorem 1.9(a) with η/2 in place of η, since
Λ_q(A_n) ≤ C_q(η/2) on Ω'_n; this is the requested threshold clause, stated so that all three families are covered on one
event. The remaining sets are unions of k arcs with κ'_η(m, n) < k ≤ n − 1, where κ'_η(m, n) ≥ a_η(m)n^{2(1−p)−ε} for
large n after A1-O1.

**A2-R1 (old l.403 → new l.407).** The inaccurate first sentence is replaced. After A2-O1 (below), the proof takes n of
order m^{−1/(1−p)}, not n ≈ 1/m. The new text: "In the proof we took n of order m^{−1/(1−p)}, so that E is an arc of
length of order n^{−(1−p)}, and no choice of n gives more than a constant times m^{−p/(1−p)}log(28/m)", followed by its
proof. The inequality improves on C(E, Λ) ≥ 1/m only if (J−1)! > (πnm)^{J−1}, hence only if J − 1 > πnm, which for
J = N_n ≤ n^p forces n < (πm)^{−1/(1−p)}. For such n, the converse in Proposition 1.5, with K = π^{−1/(1−p)}, bounds
log C(E, A) by 2(πm)^{−p/(1−p)}log(28/m) for every N-element A ⊂ [n]. The second sentence ("The obstruction is invisible
for fixed m as n → ∞ …") is kept.

**A2-R2 (old l.649 → new l.662).** Qualified. Inserted before the last sentence: "Theorem 1.10 and Proposition 9.4(b)
give (9.1) with N = 0, at the confidence level 1 − η, for the periodizations of unions of at most κ'_η(μ(E'), n) arcs and
for the sets that are close in measure to periodizations of unions of at most κ'_η(μ(E')/2, n) arcs. Beyond these sets,
we have not been able to prove it …".

## Optional suggestions

**A1-O1 (count-free bound ‖Y‖ ≤ 2L/W).** Applied. This strengthens Theorem 1.10, so it is listed in the flagged section
below.

**A1-O2 (condition a n^{(3(1−p)−ε)/2} ≥ 1 in n₁).** Subsumed. The lower-bound paragraph (old l.591 → new l.598) is
rewritten for the new (8.1). Its defining condition c_*n^{2(1−p)−ε} ≥ 64Γ for n ≥ n₁(m, η) gives x ≥ 1 explicitly, and
the paragraph uses ⌊x⌋ ≥ x/2.

**A1-O3 (dependence of the constant on η).** Applied: "c_η(m)n^{2(1−p)−ε} arcs at the confidence level 1 − η" in the
abstract (l.49) and "c_η(m)n^{2(1−p)−ε}" in §11 (new l.731).

**A1-O4 = A2-O4 (rename η(m) in Remark 9.6).** Applied: η(m) → ϑ(m) (old l.652 → new l.665).

**A1-O5 (abstract, confidence level of the reduction).** Applied (l.49). The last sentence of the abstract now reads
"we reduce the question to a bound for the number of small eigenvalues …, needed at a slightly higher confidence level
and only for sets E that are far in measure from all sets {x : Dx ∈ E'} with E' a union of at most c(m)n^{1−p−ε}/log n
arcs". The old wording was "far from the sets above". The new set family is the unstructured family of Corollary 9.5,
which also addresses A2-O7.

**A2-O1 (rate m^{−p/(1−p)} in Proposition 1.5).** Applied. This strengthens Proposition 1.5, so it is listed in the
flagged section below. The converse no longer assumes K ≥ 1, as the referee noted it need not.

**A2-O2 (§9.3(1): the Hilbert–Schmidt norm itself).** Applied in part (old l.658 → new l.671). Added: if N ≥ 4, then
E N_{A_n}(r) = (n − |r|)π₂ ≥ N²/(8n) for 0 < |r| ≤ n/2 by Lemma 2.5(iii) (t = 2), so for every fixed E with 0 < μ(E) < 1
and Λ = A_n we have E‖Q_E‖²_HS ≥ (N²/(8n))Σ_{0<|r|≤n/2}|χ̂_E(r)|². The sum tends to μ(E)(1 − μ(E)) by Parseval.
Declined: the deterministic version "≳ m n^{2p−1} for an arc of length m, for every A". It is false. For the arc
E = [0, 1/2) and any A ⊂ 2ℤ, χ̂_E vanishes at all nonzero even integers, so Q_E = 0. Its derivation also fails: the pair
count N(NL/n − 1) with L ≈ 1/(2m) is negative for fixed m and large n, since NL/n ≈ n^{p−1}/(2m) → 0.

**A2-O3 (μ_* ∈ (0, 1)).** Applied in the proof of Proposition 9.2(a) (old l.615 → new l.622): "Since ‖f‖_q ≥ ‖f‖, we
have 1 ≤ Λ_q(A_n) ≤ C, so μ_* ∈ (0, 1)."

**A2-O5 (r ≥ 1/(1−p)).** Applied in §9.3(3) (old l.660 → new l.673).

**A2-O6 (monotonicity in k of the conditions defining κ'_η).** Applied, new l.556 after (8.1). After A1-O1 only one
condition is left, 16⌈kΓ(m)⌉ ≤ c_*(m)W, and it is monotone in k. The same line notes Γ(m) ≥ 24/π > 1, which the
lower-bound paragraph uses.

**A2-O7 (abstract and l.720 versus Proposition 9.4).** Applied both ways. The abstract states the family of Corollary 9.5
(see A1-O5), and the extension of Proposition 9.4 to the sets of Theorem 1.10 is Proposition 9.4(b) (see A1-R3).

## Changes that strengthen a statement (both referees: please re-check)

1. **Theorem 1.10: κ'_η(m, n) ≥ a_η(m)n^{2(1−p)−ε}, where the paper previously had a_η(m)n^{(3(1−p)−ε)/2}** (A1-O1;
   statement l.214).
   - New (8.1), new l.552–553: Γ(m) as before, a_η(m) = c_*(m)/(128Γ(m)), and
     κ'_η(m, n) = max({0} ∪ {k ∈ ℕ : 16⌈kΓ(m)⌉ ≤ c_*(m)W}). The old (8.1) is old l.554–555.
   - The matrix Y (old l.584–587 → new l.582–594). For u ∈ {0, …, W−1} the windows I_{u+iW} partition ℤ. Let X_u be the
     off-diagonal part of ∫φ|g|² for this partition. Since every b ∈ ℤ is u + iW for exactly one pair (u, i), averaging
     over u and comparing with (8.2) gives ⟨Yc, c⟩ = W^{−1}Σ_u X_u.
   - Since spec φ ⊂ [−L, L] and 2L ≤ W, only adjacent windows interact, and only through the last L elements of one and
     the first L elements of the next. With 0 ≤ φ ≤ 1 this gives |X_u| ≤ Σ_{ν∈Z_u}|c_ν|², where Z_u collects the ν with
     ν − u ≡ −L, …, L−1 (mod W). Every ν lies in exactly 2L of the sets Z_u, so |⟨Yc, c⟩| ≤ (2L/W)‖g‖² ≤ (c_*/8)‖g‖²,
     because 16L ≤ c_*W. This uses only 0 ≤ φ ≤ 1, φ real, spec φ ⊂ [−L, L] and 2L ≤ W, all stated at new l.564 and
     l.559. In particular it needs no point counts in windows.
   - Consequences: Lemma 8.3 now concerns only Ω^Z_n (old l.536–540 → new l.540; old l.544 → new l.544, using "R is
     monotone"; the Hoeffding paragraph, old l.547–548, is deleted). The proof of Theorem 1.10 works on
     Ω'_n = Ω^Z_n ∩ {Λ_q(A_n) ≤ C} with n^{−1} ≤ η/2 (old l.560 → new l.559). The old window-count property (ii) is gone
     (old l.563–564 → new l.562). The new remark that 0 ≤ φ ≤ 1 is at new l.564. The reference [Ho] is removed (old
     l.729–731).
   - Lower bound (new l.598): if c_*n^{2(1−p)−ε} ≥ 64Γ, then W ≥ n^{2(1−p)−ε}/2 and c_*W ≥ 32Γ ≥ 32. Every k ≤ c_*W/(32Γ)
     satisfies 16⌈kΓ⌉ ≤ 16kΓ + 16 ≤ c_*W. With x = c_*n^{2(1−p)−ε}/(64Γ) ≥ 1, this gives
     κ'_η ≥ ⌊x⌋ ≥ x/2 = a_η(m)n^{2(1−p)−ε}.
   - Downstream: abstract (l.49); l.217 (the exponent 2(1−p) − ε is at least (3/2)(1−p), and a pointer to §9.3(4));
     §9.3(4) (old l.661 → new l.674, "Theorem 1.10 reaches n^{2(1−p)−ε} arcs", replacing "ours stops at about
     n^{3(1−p)/2} because of the matrix Y"); §11 (new l.731, l.733); §10.2 (new l.723).
   - New numerical check: `code/checks.py`, check 9. On 90 random cases with 2L ≤ W (dense and sparse Λ, up to 79 arcs),
     the largest ratio ‖Y‖/(2L/W) is 0.0945. The check is appended after check 8, so the printed results of checks 1–8
     are byte-identical to the old `checks.txt`. It was run with 2 threads.
   - Referee 1's own check is `code_audit1/ynorm_check.py`.
2. **Proposition 1.5: log(1/F(m)) ≥ (c_p − o(1))m^{−p/(1−p)}, c_p = (2(1−p)/(ep))(eπ)^{−p/(1−p)}, where the paper
   previously had (2p − o(1))m^{−p}log(1/m)** (A2-O1; statement old/new l.148).
   - Proof (old l.396–400 → new l.396–404): y = e^{−1}(eπm)^{−p/(1−p)}, n = ⌈y^{1/p}⌉ and J = N_n. The inequality and
     (J−1)! ≥ ((J−1)/e)^{J−1} give log(1/F(m)) ≥ 2(J−1)log((J−1)/(eπnm)). Here J − 1 ≥ (1 − o(1))y and
     nm < (1 + o(1))y^{1/p}m. Since y^{1−1/p} = e^{(1−p)/p}eπm, the ratio (J−1)/(eπnm) is at least
     (1 − o(1))e^{(1−p)/p}, which gives (c_p − o(1))m^{−p/(1−p)}.
   - The converse (old/new l.150) is generalized: log C(E, A) ≤ 2n^p log(28/m) for every N-element A ⊂ [n], by
     Lemma 2.3. In particular log C(E, A) ≤ 2K^p m^{−p/(1−p)}log(28/m) for K > 0 and n ≤ Km^{−1/(1−p)}. The old
     converse (n ≤ K/m, K ≥ 1) follows from n^p ≤ (K/m)^p.
   - New claim in the remark after the proof (new l.407; see A2-R1): no choice of n in this argument gives more than a
     constant times m^{−p/(1−p)}log(28/m).
   - Downstream: the abstract (l.49) now says F(m) ≤ exp(−c m^{−p/(1−p)}) for small m, with c > 0 depending only on p,
     replacing "faster than every power of m"; §11 (new l.731).
   - Referee 2's numerical check is `code_audit2/prop15_check.py`. Its best ratios to m^{−p/(1−p)} are 0.0197 for p = 0.6
     and 3.94·10^{−4} for p = 0.75, which equal c_p (0.01966 and 3.938·10^{−4}).
3. **Proposition 9.4(b)** (new l.642 and l.649; A1-R3): the statement and its proof are given under A1-R3 above.
4. **§9.3(1): E‖Q_E‖²_HS ≥ (N²/(8n))Σ_{0<|r|≤n/2}|χ̂_E(r)|²** (new l.671; A2-O2), as described under A2-O2 above.
5. **§11, second paragraph** (new l.733): the description of the uncovered sets on the single event Ω'_n, with
   Theorem 1.9(a) applied with η/2 (A1-R3 above).

## Other edits

- Old/new l.150: the converse is phrased "if E is measurable with μ(E) = m, then …; in particular, if K > 0 and
  n ≤ Km^{−1/(1−p)}, then …", which removed an overfull line.
- New l.668: the subsection "Where the methods stop" has a label, so that l.217 can refer to it.
- Old l.566 → new l.564: "Then φ is real, 0 ≤ φ ≤ 1 and spec φ ⊂ [−L, L]" (0 ≤ φ ≤ 1 holds because φ is a Fejér mean of
  χ_F). Old l.568 → new l.566: the citation of the Λ_q bound is now "(ii)".

## Round 2 (2026-12-07 01:43 PT; applied by the coordinator)
- **RR1 (both referees; l. 662).** Replaced "Theorem~\ref{thm:windows} and Proposition~\ref{prop:structured}(b) give \eqref{eq:rank} with $N=0$, at the
  confidence level $1-\eta$, for the periodizations" by "Theorems~\ref{thm:bourgain}(a) and~\ref{thm:windows} and Proposition~\ref{prop:structured}(b)
  give \eqref{eq:rank} with $N=0$, at the confidence level $1-\eta$, for the sets of measure close to one, for the periodizations" (referee 1's
  exact text). No other change.
- Build: three pdflatex passes, no warnings, no over/underfull boxes, no undefined references; 18 pp.; metadata unchanged.
- md5: `main.tex` ca123d00ec9eb39bd03f6211a66780c8, `main.pdf` 4865efed26176f843a915de9e04f1bc7.

## Version 2, revision 1 (2026-12-09 04:54 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1_v2.md` (F1–F4) and `AUDIT_paper_2_v2.md` (Fixes 1–3), with their exact texts:
- Line 270: audit 2 Fix 2a (= audit 1 F1): |D_1|, |D_2| ≤ n; k_0 = 2 for the boxes and k_0 = 2k for the unions of cells. Line 1002: audit 2 Fix 2b: |D_1|, |D_2| ≤ n.
- Abstract: audit 1 F2: Boolean combinations are reached through an approximation by polynomial-size families.
- §12: audit 1 F3: sets of measure at least n^{-θ}; by Remark rem:range the restriction cannot be dropped.
- Notation: audit 1 F4a–F4i (= audit 2 Fix 1): 𝒮_K(k) renamed 𝒢_K(k) (nine places; no \cS_K( remains).
- Line 273: audit 2 Fix 3: 'more than a_η(m) n^{2(1−p)−ε} arcs' (was 'many more than n^{2(1−p)}').
- §1.6 verification paragraph: 'Section sec:fixed has not yet been audited in its written form' → 'Section sec:fixed then passed two independent audits of the written text' (to be confirmed in the confirmation round).
No other change. Clean build, 26 pp.

## Version 2.1 (01:01 PT, 22 December 2026): one remark after Theorem 1.9 (Bourgain's theorem with polynomial failure probability); the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N233.

1. Section 1, remark after Theorem 1.9. Inserted: "A recent unrefereed preprint of Burstein, Iosevich and Krause \cite[Corollary~1.2]{BIK} contains a stronger form of Bourgain's theorem: for every $B>0$ a uniformly random subset of $[n]$ with $\lceil n^{2/q}\rceil$ elements has a $\Lambda_q$-constant at most $C_{q,B}$ with probability at least $1-n^{-B}$. As $p<2/q$, the set $A_n$ can be realized as a random subset of such a set, so $\Lambda_q(A_n)\le C_{q,B}$ with at least the same probability."
2. Bibliography, new entry [BIK]. Old: "\bibitem[Bo]{Bo}" New: "\bibitem[BIK]{BIK}
W.~Burstein, A.~Iosevich and B.~Krause, \emph{Bourgain's $\Lambda(p)$ selection theorem: a greedy proof with polynomial failure bounds}, preprint, arXiv:2609.12566 (2026).

\bibitem[Bo]{Bo}"
3. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
4. Version line "Version 2.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 65f1483906fec255dc90bc58a9fd45d9, `main.pdf` d029bdafa41d7e8cb6e550ecf1c9ab17. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## 22 December 2026, 22:48 PT: outdated status sentences corrected; the paper stays FINAL

1. Section 1.1, paragraph before "Results". Old: "that question is open as well, see \cite{ZU}." New: "that question is open as well for sets of measure at most $\frac12$, see \cite{ZU}; for sets of larger measure the answer is positive \cite[Theorem~1]{ZU2}."
2. Bibliography, new entry. New: "\bibitem[ZU2]{ZU2} Curated by Paata Ivanisvili, \emph{Zygmund's inequality for unions of spectra: large sets, and sums with few digits}, preprint, 2026."

No theorem, proof or number of a statement changed. Question 1.1 of the paper stays open. The new sentences were not read by the paper auditors.

md5: `main.tex` f7a2a98ea5573e10be08ab585c856fc3 (before: 65f1483906fec255dc90bc58a9fd45d9), `main.pdf` b5e41775d4a7cc35cd47646da4404cc2 (before: d029bdafa41d7e8cb6e550ecf1c9ab17), 26 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The texts of the old and the new PDF were compared word by word.

## Version 2.2 (19:16 PT, 29 December 2026): the question is answered in a later paper; the paper stays FINAL

1. `main.tex`, line 45 (version line; changed)
   - Old:
```
\date{Version 2.1, 22 December 2026}
```
   - New:
```
\date{Version 2.2, 29 December 2026}
```
2. `main.tex`, line 51 (abstract; changed)
   - Old:
```
The question remains open, and we do not settle it.
```
   - New:
```
The results of this paper were obtained before the question was answered; see the note in Section~1.4.
```
3. `main.tex`, line 274 (beginning of Section 1.4; inserted)
```
\emph{Note added on 29 December 2026.} Question~\ref{q:main} has a positive answer, for all $0<p<1$: see the companion paper \cite[Theorem~1.1 and Corollary~1.2]{RS}. There the missing step of Section~\ref{sec:scheme}, a bound for the number of small eigenvalues of $T_E^{A_n}$ that is uniform in $E$, is proved for all sets $E$ of measure at least $m$ and all large $n$, with probability at least $1-n^{-\alpha}$. The sentences below that call the question open describe the state before that paper. The explicit constants, sharp exponents and rates of the present paper are not contained in it.
```
4. `main.tex`, line 1003 (Section 12, first sentence; inserted)
```
 (Note added on 29 December 2026: it has been answered since then, see the beginning of Section~\ref{sec:open}.)
```
5. `main.tex`, line 1036 (bibliography; inserted)
```
\bibitem[RS]{RS}
Curated by Paata Ivanisvili, \emph{Polynomials with random sparse spectrum on sets of positive measure}, companion preprint, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `78e54b46bb8fdcf60615c21c42c8b706`, `main.pdf` md5 `95079120767108202c29754ef69b1e56`, 26 pages.
