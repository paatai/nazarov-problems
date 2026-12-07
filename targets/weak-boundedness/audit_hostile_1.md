# Hostile audit 1 — target `weak-boundedness` (N036 / P030-Q2)

Auditor: hostile auditor 1 (with literature-novelty duty). Object audited: `constructor_A.md`, **version 4** (2026-12-07),
sections §0–§4 and §7–§8 (F1, F2, P1, P2, P3, E1, S, the §0 diagram). §5–§6 (S′, R′, Lemma Q, R) are audited by hostile
auditor 2 and are taken here as black boxes only for the coverage check of §0.
Interpretation: `NOTE.md` §2, version 1.1 (μ on ℝ^N with μ(B(x,r)) ≤ r^d; CZ kernels with size and Hölder smoothness in
both variables; all truncations T_ε, ε > 0, uniformly; closed axis-parallel cubes; closed balls; ∃A ≥ 1, C < ∞).
Source check: the quoted passage of NTV 2003, §0.3.3, pp. 166–167, and the CZ-kernel definition of §0 (p. 153) were compared
with `data/pdf/P030.txt`; NOTE §1–§2 reproduce them faithfully.

Status of this file: work in progress (first save). Sections are filled in as the audit proceeds.

## 1. F1, F2 (§1)
**F1(a).** 1_{ε<|x−y|≤r} = 1_{|x−y|>ε} − 1_{|x−y|>r}, so P^{(r,ε)} = P_ε − P_r and every bound C·μ(·) for the one-sided family
gives 2C·μ(·) for the two-sided one (in (W2)/(W4) both halves separately). Conversely P^{(r,ε)}(E,F) = P_ε(E,F) when
r > diam(E∪F). Checked. **F1(b).** If (W2)_a holds with (A,C), then max ≤ Cμ(AaQ) (μ(AQ) ≤ μ(AaQ)); if max ≤ Cμ(A'Q) then
(W2)_a holds with A = A' (μ(A'Q) ≤ μ(A'aQ)). Checked; same for balls.
**F2.** Integrand bounded by C_Kε^{−d} on E×E, μ⊗μ(E×E) < ∞, Fubini, swap. Checked, also P_ε(F,E) = −P_ε(E,F).
Verdict F1: VALID. F2: VALID.

## 2. P1, P2, P3 (§2)
(details below, to be completed)
