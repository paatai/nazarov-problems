Curated by Paata Ivanisvili

# Status panel, reader 4: N082 and N054

22 December 2026, 14:18–14:25 PT. Rules: `/tmp/coord/RULES_PANEL.md`. No other panel file was opened. Read: the sheets
N082 and N054 (statement, restatement, "Our progress"), `targets/bilipschitz-factorization-2/AUDIT.md`,
`targets/pv-cauchy-measures-4/AUDIT.md`, the paragraphs on N082 and N054 in `catalog/recheck/reverse_audit_1.md`
(`reverse_audit_2.md` and `reverse_audit_3.md` contain nothing on them), and for N082 the source itself: arXiv:math/0402412v2,
Lemma 3.3 and its proof, Lemma 3.4 and its proof, Section 7.1 (copy in /tmp).

| Problem | Kind of question | Recommendation | Exact missing statement |
|---|---|---|---|
| N082 | one precise question (yes/no), with an ambiguous order of the choices of φ and h | **PARTIAL** | for every L: one solution F that excludes every pair (φ, h) with φ > 0 chosen after F (a solution, or a positive function with \|φ−1\| ≤ C‖q‖) and h L-bi-Lipschitz on ½𝔻; or good pairs for every F |
| N054 | remark that an open-ended problem is open ("the full characterization of them is still unknown") | **PARTIAL** | an intrinsic description of the positive solutions without atoms off a line (at least: which C¹ or real-analytic arcs, and which finite unions of smooth arcs, carry them), and of the solutions with atoms |

## N082

**1. What the source asks.** NPS, Section 7.1: "Recall that the lemma [3.4] states that, for any solution F [...], there exist
a harmonic function U, a positive function φ, and a quasi-conformal homeomorphism h of 𝔻 such that F = φ·(U∘h). It remains
unclear to us whether h can be chosen to be C¹-smooth (or Lipschitz) with controlled differential: ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)." It is a
precise question with a yes/no answer, but the order of the choices is not fixed by the text. In the source itself: Lemma 3.3
constructs φ from q alone (φ = ψ/‖ψ‖, ψ = Σ F_i with F_0 = 1, ΔF_{i+1} = −qF_i); Lemma 3.4 says "Let F be any non-zero solution
[...]. Then there exist a K-quasiconformal homeomorphism h [...] and a harmonic function U [...] such that F = ϕ·(U∘h)", and its
proof writes F = ϕu with the ϕ of Lemma 3.3. So in the lemma φ is fixed before F. In the recollection in Section 7.1, which is
the sentence that carries the question, φ stands among the objects that exist after "for any solution F", and the stated purpose
(to remove the double logarithm in Theorems 1.4 and 3.2) needs only some factorization for each F, with φ bounded above and below.
**Which reading the source asks about:** the question is about the factorization of Section 7.1 as recalled there, in which φ is
chosen together with h for the given F; the authors ask whether "h can be chosen", but nothing in their sentence keeps φ fixed,
and their motivation does not need it. I read it as: for every F, is there a factorization F = φ·(U∘h) (φ > 0, in the role of the
positive solution of Lemma 3.3) with ‖dh‖, ‖dh⁻¹‖ ≤ C(‖q‖)? The version with the φ of Lemma 3.3 fixed before F is a natural
special case (it is the lemma as proved), not the question itself.

**2. Status.** PARTIAL. Settled (both checks): if φ is fixed before F, in particular for the φ of Lemma 3.3, the answer is no for
every q ≢ 0 in ½𝔻, for C¹ and for Lipschitz maps, even with a constant depending on q and φ (A1); no single φ serves all F (A2);
with φ chosen after F only the constants 1 + M‖q‖ are excluded (A3). Open: φ chosen after F with a constant C(‖q‖).

**3. Missing statement.** For every L < ∞ (and some small q ≢ 0) a solution F of ΔF + qF = 0 in 𝔻 such that there is no
positive solution φ (equivalently for the purpose: no positive φ with 1 − C‖q‖ ≤ φ ≤ 1) and no homeomorphism h, L-bi-Lipschitz
on ½𝔻, with F = φ·(U∘h) and U harmonic; or, conversely, such a pair (φ, h) for every F with L = C(‖q‖).

**4. Strongest objection.** The question refers explicitly to Lemma 3.4, where φ is the function of Lemma 3.3, fixed by q before
F, and it asks only whether *h* can be chosen; under this reading Theorem A1 is a complete negative answer for every small
q ≢ 0, and the label would be DISPROVED AS PRINTED (with the φ-after-F version recorded as an open variant).

## N054

**1. What the source asks.** Jaye–Nazarov, introduction, closing remarks: "The description of finite measures ν on ℂ for which the
corresponding Cauchy transform C(ν) (understood in the principal value sense) vanishes ν-almost everywhere has also attracted the
attention of many authors. The full characterization of them is still unknown [...]". It is a remark that names an open-ended
problem (a description of all such measures; in that paper "measure" means non-negative, atoms allowed).

**2. Status.** PARTIAL. Settled: the structure of all solutions (atoms plus densities on a countably rectifiable set); the
carriers of complex solutions without atoms; all solutions as total-variation limits of explicit elementary ones (an exact
if-and-only-if, with a condition at the atoms), and positive ones as such limits after small motions; a complete description
of the positive solutions on a line (formula and geometric criterion); a parametrization on one Lipschitz graph; and now (E):
the compact carriers of positive solutions without atoms form a complete analytic, non-Borel family, and polynomial preimages
carry positive solutions. The main case that the source names, the full characterization of the (non-negative) measures,
is not settled: off a line the positive solutions are known only by approximation, which gives no test easier than the
equation; (E)(a) is a statement on the sets, not on the measures (which form a Borel set), and it excludes only Borel
criteria. The result of `pv-cauchy-measures-4` does not change the earlier vote for PARTIAL.

**3. Missing statement.** A description of the positive solutions without atoms in the plane that goes beyond approximation,
comparable to the line case: in particular, which C¹ (or real-analytic) arcs and which finite unions of smooth arcs carry a
non-zero positive solution, and with which densities (the main direction of Theorem 4 for real-algebraic curves and the
statement for one real-analytic arc are written but not verified); and a description of the solutions with atoms beyond the
approximation theorem (A)(b).

**4. Strongest objection.** The approximation theorems already give an exact if-and-only-if description of all solutions, with
and without atoms, and Corollary 3 shows that no Borel description of the carriers exists, so for an open-ended remark one may
argue that the problem is answered as far as it can be.
