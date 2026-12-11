# Paper audit 1 — version 17 draft (reflectionless-products, N060)

Curated by Paata Ivanisvili

**Verdict: PASS** (no fixes required).

## Audited files
- `v17_draft/main.tex`, md5 59549777220570dfa8596817a09eb71b (verified), against version 16 FINAL `main.tex`, md5 b28c06d7b543bbd1530a3aa6708d6e8d (verified), with `diff` and a word diff.
- The diff touches only lines 607, 641, 644, 674–679, 4450, 4534–4596 (new subsection), 4603, 4674, 4680 and 4684 of v17. These are the §1 results paragraph, Scope, Verification §1.13, Markers, Organization, the Section 23 intro, rem:logenergy(b), the new `subsec:halfgrowth`, and Section 24. Nothing else changed.
- Sources checked: the end of `targets/reflectionless-products/AUDIT.md` (nineteenth pass: hostile audit S says VALID WITH FIXES, presentational; blind reconstruction S, level 1, proves R1 and R2 with the correction ν ≠ 0; coordinator verdict VERIFIED, N060 stays PARTIAL), and `targets/ROLES.md`.

## New theorem (thm:halfgrowth) and its proof: checked line by line
- **Statement** matches the verified record exactly. It has ν ≠ 0 and supp ν ⊂ [0,∞). Part (i): o(R^{1+β/2}) implies ν = cδ_p. Part (ii): O(R^{1+β/2}) and not a single atom imply N ≍ R^{1+β/2}. It includes the blind's correction ν ≠ 0.
- **Reduction from (ii) to (i), and the translation step.** Both are correct. The translate has mass function N(R−1) ≤ N(R). Enlarging C to cover all R ≥ 1 is legitimate because N is bounded on compacts. thm:K, as stated at line 267 (ν ≠ 0, ∫τ^{-β}dν < ∞ implies a single atom), gives Φ = ∞.
- **lem:logeq** extends Steps 1–2 to κ = 1+β/2. This is hostile fix F-a, which allows κ in [β,1+β); stating it for κ ≤ 1+β/2 is enough. The justification is plausible and consistent with v16 Step 2, which uses α ∈ [0,1−β/2).
- **Step 1.** b_m ≤ e^{-κm}N(e^{m+1}) ≤ Ce^κ holds. The signs of 𝒢 follow from 𝒢(u) = e^{-αu}[1+k(e^u−1)] (lem:kernelG, line 1793). The bound |𝒢(u)| ≤ C₃e^{σu} for u ≤ −1 holds because 1−α = σ.
- **Step 2.** At κ = 1+σ we have β < κ < 1+β, so lem:kernelG applies. lem:symbol(b) gives 𝓑(1+β/2) = 0 and (d) gives Re 𝓑(1+β/2+iξ) > 0 for ξ ≠ 0; both checked against the lemma text. Monotone convergence gives ĝ_e ∈ L¹, and Fubini then gives a nonnegative energy for finite positive μ (ρ_W is finite). The text correctly states that coercivity is not used.
- **Step 3 (eq:leftcut).** X_L ≥ Φ(T₁)J_W because 𝒢(x−y) > e^{-αx}e^{αy} for x > y. X_R ≤ 0, and Main_W ≥ 0 via the even part (absolute integrability from lem:logeq). Hence (Φ(T₁)−c₁)J ≤ |X_R|. It is labelled as new (fix F-d).
- **Step 4 (eq:outer).** The far pairs give C₃e^σS₋S₊ (indices i = n−p, j = q−n). For the near pairs: if x ≤ T < y < x+1 and T ∈ [n,n+1], then x ∈ (n−1,n+1] and y ∈ (n,n+2). Since (y−x)^{1−β} ≤ 1, ∫Y_T dT ≤ ε_n, and T_n exists (fix F-c, which also covers ε_n = 0).
- **Step 5.** T₁ = s−½ gives j₀ > 0 because s is an interior point of supp ρ (fix F-b). The bounds S_± ≤ (m_n+Be^{-σJ})/(1−e^{-σ}) and ε_n ≤ 4m_n² hold, and the choices of J and η give the contradiction j₀ < j₀. From ν([e^m,e^{m+1}]) ≥ e^{κm}b_m and n = ⌊log R⌋−J−1 we get N(R) > ηe^{-κ(2J+2)}R^κ. Correct. (T₀ ≥ 0 is implicit because Φ(·) is defined only on [0,∞); this is harmless.)
- **Scope paragraph.** Correct. The containment of thm:powergrowth and thm:regvar below R^{1+β/2} holds, and so does the settling of the two open cases of rem:logenergy(b). The examples check out: t_+^{β/2}, Thm J, Thm X, b_m → ∞ for Thm L, and Φ < ∞ for t_+^{β/2−1} (Prop G). 𝓑(κ) < 0 on (1+β/2,1+β) is lem:symbol(b).
- **rem:blindS** carries † (`\onepass`), as it should, since only the blind reconstruction checked it. The sign of c₁(a) → −∞ and the inequality |E_L| ≥ |c₁(a)|J are consistent. The ν ≠ 0 observation matches the record.

## Section 1, §1.13, open problems, markers
- §1 results paragraph, Scope ("growth conjecture, now proved"; thm:halfgrowth excludes o(R^{1+β/2}) for non-atoms), §1.13 ("nineteen passes", "tenth to nineteenth", paragraph "Results added in version 17"), Markers ("versions 4 to 17") and Organization all agree with the AUDIT.md record. The quadrature is tagged [numerical] (`\numerical`). The blind's packet and its level 1 status are reported as in the record.
- Section 24: the conjecture heading reads "[Proved; Theorem thm:halfgrowth]" and the problem is "answered". The remaining open questions are stated: the stronger question when limsup N/R^{1+β/2} = ∞, index 1+β, which measures have growth ≍ R^{1+β/2} beyond the examples, and an explicit full description. N060 is not claimed to be solved. No overclaim found.
- Markers: thm:halfgrowth and lem:logeq are unmarked, which matches the two VALID checks. rem:blindS has †.

## Formalities
- Title, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, the acknowledgment sentence (once, line 4762) and the bibliography are unchanged from v16. The source contains only doi.org URLs, and the PDF text does too. No company names were added.

## Build
- Fresh `/tmp/a1v17.*`, four pdflatex passes, `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`.
- Result: 0 errors, 0 warnings, 0 overfull/underfull boxes, no undefined references, no '??' in the PDF text. 154 pages; PDF Author "Curated by Paata Ivanisvili".
- **md5 of the built PDF: 03c5539de176d02e9e79b1ab04f5ac99, identical to `v17_draft/main.pdf`.**

## Fixes
None.

## Confirmation of revision 1
**PASS.**
- `v17_draft/main.tex` md5 03aa8ebaa3a769bb9db14455abbf6b3e (verified). The new string 'The parts of these steps that give \eqref{eq:logeq} and the integrability bound use neither the bounds for $N$' occurs exactly once, in the proof of lem:logeq, and the old string no longer occurs. Replacing the new string by the old one restores md5 59549777220570dfa8596817a09eb71b, the draft audited above, so nothing else changed.
- The wording is accurate. In Step 2 of the proof of thm:powergrowth (v17 lines 4504–4508), eq:logeq follows from Step 1. The integrability bound follows from (H1) and the tail bound β2^{1+β}e^Lτ^{-1-β}, with κ entering only through t^{-α-κ} ≤ 1. The N-bounds are used only for B and c₂, which lem:logeq does not claim. B is re-derived in Step 1 of thm:halfgrowth from N ≤ CR^{1+β/2}.
- Clean build: fresh `/tmp/a1v17r1.*`, four pdflatex passes, `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`. Result: 0 errors, 0 warnings, 0 overfull/underfull boxes, no undefined references, no '??'. 154 pages; PDF Author "Curated by Paata Ivanisvili". **md5 06380be5df0abb01736959f91e5a217c, identical to `v17_draft/main.pdf`.**
