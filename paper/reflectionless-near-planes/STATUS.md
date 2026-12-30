Curated by Paata Ivanisvili

# STATUS: paper/reflectionless-near-planes

**Status: DRAFT, paper audit pending**

"Reflectionless measures near planes". **Version 1.0**, 30 December 2026, 10:14 PT. Problems N041, N045 (both stay PARTIAL; no new pair (s,d) is settled). Target `targets/riesz-near-planes`, Part 1.

| | |
|---|---|
| Pages | 23, 15 references, `amsart` |
| `main.tex` | md5 `27d3f4fc45f67134788596640769d00f` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, largest overfull box 2.0 pt |
| Sources | `targets/riesz-near-planes/constructor_L_v2.md` (md5 9879e22183cf9c48600a5c1e7f0d22d0; hostile audit VALID WITH FIXES, all built in; blind reconstruction PROVED); `targets/riesz-all-dimensions-5/theorem_N.md` (both checks passed) |

**What is new.** Theorem 1.1: a reflectionless measure with ν(B(x,r)) ≤ Λr^s, s not an integer, is nowhere close to a ⌊s⌋-plane; near a ⌈s⌉-plane its density decays like a power on a set of positive measure. Theorem 1.2: the same decay near every place at which the field of the outer masses is much stronger than the local density. Corollary 1.3: if the square of the density is not integrable with respect to dr/r at almost every point, the measure is doubling with constants that depend only on s and d. Theorem 1.4: the energy of a reflectionless measure does not concentrate at small distances. Theorem 1.5: measures on planes have flat blow-ups near every point. Corollary 9.1: recurrent random reflectionless measures.

**What stays open** (Section 1.4): the question of Jaye and Nazarov for all pairs (s,d) for which it was open; integers s; random measures that are not recurrent.

## For the paper auditors: points to attack first
1. Remark 3.3 and the proof of Theorem 1.5 (measures on planes that are not limits of nice ones). Added by the integrator; read by nobody else.
2. Corollary 9.1, "Energies": the bound E e_ν(R) ≤ CR^{2s} from (9.1) and (9.2). Written by the integrator from the auditor's argument.
3. Section 2 is the text of Theorem N with the constant K = 1; check the indices in Lemmas 2.3–2.5 and the end of the proof (choice of L_0, ζ, C_1).
4. Proposition 4.2: Step 2 (exponents g_j − l/2), Step 3 (the term M), Step 5 (only V_jλ_j has to converge).
5. Lemma 5.1: no loss of mass in the limit (i), stationarity (ii), entropy (iv).
6. Lemma 6.2: iteration to infinity with constants C_q; masses off the plane.
7. Proposition 7.1: order of the constants (7.1), measurability in (e) and (f), the count in (a), inequality (7.4).
8. Lemma 8.1 (sums over shells), Lemma 8.2 (energy o(M_j)), Proposition 8.3, Steps 1 and 2.
9. Remark 10.1: the examples.
10. Section 1: credits, and whether an earlier result on doubling or on light places is known.

Two parts can be added without a change of this text: "All points near a k-plane" (Theorem K*) and "A symmetrization formula and a reduction". Their checks are running. The numbers of all statements up to Section 9 do not change then; only the last section (Remarks) gets another number.
