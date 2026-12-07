STATUS (2026-12-07 23:15 UTC): paper audit 1 COMPLETE. Verdict: PASS WITH MINOR REVISIONS. There are three required changes (R1–R3), all in the abstract and §1.3. No mathematical error was found, and all 16 STATUS items are VALID.

# Paper audit 1 — `paper/disc-capacity/main.tex` (md5 be9c19e6c1839627949bbcb626470a06)

Author: Curated by Paata Ivanisvili. Role: paper auditor 1 of 2. The audit is independent: no `AUDIT_paper_2.md` was read, in this or any other paper directory.

**Scope.** The audit covered:
- `main.tex` and the committed `main.pdf` (md5 27f37439fd31ff0a261ffbcd2a53a0a3), 11 pp.;
- `STATUS.md`;
- `code/` (two scripts and their committed outputs).

These were checked against the verified record in `targets/disc-capacity/` (`NOTE.md`, `AUDIT.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md`) and against the cited sources. Scratch work stayed in `/tmp`: the build copy, the code copy, and the downloaded sources (BNS arXiv v2 PDF, BGZ arXiv source). No git write command was run.

**Summary.**
- Every proof in §§2–7 is correct. I checked each one line by line.
- No statement exceeds the verified list, except the 16 items that `STATUS.md` flags as beyond it. I checked those blind (Duty 2), and all are VALID.
- The credit is honest.
- The false NOTE C3(ii) form is not used anywhere.
- Hostile fixes 1–14 are all applied in the body.
- The build is clean, the PDF matches the source, and the metadata and hygiene are as required.
- The numerics reproduce exactly.

There are three required changes, all in the summaries:
- **R1:** the abstract states the equality case of Theorem A without the condition \(E=A_\delta\).
- **R2:** §1.3 calls the whole factor \(\frac c23^{-c}\eta^{1-c}\) "sharp", but only its order is sharp.
- **R3:** the §1.3 summary of Lemma S drops the hypothesis \(0<m\le1\). Without it the stated bound is false.

---

## Duty 1 — statements, credit, proofs, NOTE C3(ii), fixes 1–14

### 1a. Results versus the verified list, and proofs (line by line)

| Result | Within verified list? | Proof check |
|---|---|---|
| (F1)–(F4) | yes (standard) | (F2): the decay estimate \(1-\lvert\varphi_w(z)\rvert^2\le(1-\lvert z\rvert^2)/(1-\rho)^2\) is right, and it gives \(G\nu\to0\) uniformly. (F4): both displayed identities were re-derived. |
| Lemma 2.1 | statement yes, proof BEYOND (item 5) | Correct. Weyl's lemma gives \(s=G\nu+h\) a.e. Area means of superharmonic functions converge to the value at every point, so equality holds everywhere. Then \(h\to0\) at \(\T\), and the maximum principle gives \(h\equiv0\). |
| Lemma 2.2 | yes / item 5 | Correct (Jensen; \(\log\lvert1-\bar wz\rvert\) harmonic on \(\lvert z\rvert<1/\lvert w\rvert\); Tonelli with \(G\ge0\)). |
| Lemma 2.3 | yes / item 5 | Correct. Expanding gives the centre and \(R^2=\rho^2(1-\lvert a\rvert^2)^2/(1-\rho^2\lvert a\rvert^2)^2\), which I re-derived. Points with \(\lvert z\rvert\ge1\) are excluded via \(\lvert z-a\rvert^2-\lvert1-\bar az\rvert^2=(\lvert z\rvert^2-1)(1-\lvert a\rvert^2)\). (ii) follows from \(z=\frac{\zeta+a}{1+\bar a\zeta}\). (iii) uses \(G\sigma_\rho\equiv\log\frac1\rho\) on \(\overline D(0,\rho)\) together with (F3). |
| Remark 3.2 | (a), (c) yes; (b) item 3 | Correct (see item 3). |
| Lemma 3.3 | (ii) fix 6, (iii) fix 11; proofs item 4 | Correct (see item 4). |
| Prop. 3.4 | conclusion yes; parameters/proof item 1 | Correct (see item 1). |
| Theorem A, Lemmas 4.1–4.2 | yes (known in substance) | Correct; details below. |
| Lemma 5.1, Theorem B, Cor. B1 | yes (routine) | Correct; details below. |
| Lemma C0, (6.2), Prop. C(a), (b), (i), (ii) | yes (new as far as we can tell) | Correct; details below. |
| Lemma 6.1 | statement fix 7; proof item 6 | Correct (see item 6). |
| Prop. C(c), (iii) | qualitative (iii) yes; (c) and last sentence of (iii) item 7 | Correct (see item 7). |
| Lemma S, Lemma 7.1 | yes (new as far as we can tell) | Correct; details below. |

**Theorem A (focus).**
- *Lemma 4.1.*
  - On \(K\): \(u\le-\delta\le-\frac\delta Vp\), because \(p\le V\).
  - On each component \(\Omega\) of \(\D\setminus K\), \(s=u+\frac\delta Vp\) is subharmonic.
  - At \(\zeta\in K\): \(\limsup s\le u(\zeta)+\delta\le0\), by upper semicontinuity of \(u\) and \(\sup p\le V\).
  - At \(\zeta\in\T\): \(\limsup s\le0\), by \(u\le0\) and \(p\to0\).
  - (F1) then gives \(s\le0\).
  - The division by \(V\) needs \(V>0\). This holds because \(G\) is bounded below by a positive constant on \(K\times K\), but it is not stated (O9).
- *Lemma 4.2(i).*
  - Compactness: \(F_t\subset D(0,r_0)\), and closedness follows from the continuity of \(p\) off \(K\).
  - Support: \(\min(p,t)\) is constant on the open set \(\{p>t\}\) and harmonic on \((\D\setminus K)\cap\{p<t\}\), and the complement of these two sets lies in \(F_t\).
  - Lemma 2.1 gives \(p_t=G\nu_t\).
  - Unit mass: \(p_t=p\) on \(\lvert z\rvert=r\in(r_0,1)\), and Lemma 2.2 applies to both \(\nu_t\) and \(\lambda\).
  - Finally \(I_G(\nu_t)=\int p_t\,d\nu_t\le t\).
- *Lemma 4.2(ii).* Compare \(p\) with \(V\log\frac1{\lvert z\rvert}/\log\frac1r\) on the annulus. The inclusion uses \(t\le V\).
- *Proof of Theorem A.* \(F_{cV}\subset A_{c\delta}\), which gives \(\capD A_{c\delta}\ge e^{-cV}\). Then take the supremum over \(K\).
- *Equality case.* \(u=m\log\lvert\varphi_a\rvert=-mG(\cdot,a)\) gives \(A_t=\Delta(a,e^{-t/m})\), and Lemma 2.3(iii) gives equality for \(E=A_\delta\). The text after the theorem correctly says the inequality is strict for smaller \(E\). The theorem statement and the §1.3 bullet both say "and \(E=A_\delta\)". The abstract does not (R1).

**Theorem B and Corollary B1 (focus).**
- *Lemma 5.1.* It follows from \(1-\rho_C^2\le\lvert1-\bar wz\rvert\le\sigma_C\).
- *Theorem B.* The proof works with compact \(K\subset E\) directly, so the monotone-convergence step of hostile fix 4 does not arise.
  - \(F=F_{cV}\subset\overline D(0,r^c)\), by Lemma 4.2(ii) with \(t=cV\le V\).
  - The chain \(\cpt F\ge(1-r^{2c})\capD F\ge(1-r^{2c})(\capD K)^c\ge(1-r^{2c})\sigma_E^{-c}(\cpt K)^c\) is right.
- *Corollary B1.*
  - \(1-r^{2c}\ge1-r^c\ge c(1-r)\ge c\eta/2\), using concavity.
  - \(\lvert1-\bar wz\rvert\le(1-\lvert a\rvert^2)+\lvert a\rvert s+s\le\eta(2-\eta)+(1+\lvert a\rvert)s\le3\eta\).
  - Constant: \(\frac c2\,3^{-c}\eta^{1-c}\). All verified.

**Lemma C0, Lemma 6.1 and Proposition C.**
- *Lemma C0.* \(P(a,\cdot)\le q\). The Poisson integral of \(\log\lvert z-\cdot\rvert\) on \(\T\) equals \(\log\lvert1-\bar az\rvert\). Continuity up to \(\overline\D\) holds because the density is bounded.
- *Ratio identity.* \(\frac{\cpt A_{c\delta}}{(\cpt E)^\gamma}=e^{(\gamma-c)L}\beta^{1-\gamma}\frac{(1-e^{-2L}(1-\beta))^\gamma}{1-e^{-2cL}(1-\beta)}\), re-derived from (6.2). Also \(\beta=4m/(1+m)^2\in[m,4m]\) and \(q=1/m\).
- *(a), (b), (i), (ii).* All bounds re-derived. In (b), the inequality used is \(\Lambda\le L+\ell\), the correct direction (this is fix 1).
- *(c), (iii).* See item 7.
- *Lemma 6.1.* See item 6.

**Lemma S and Lemma 7.1.**
- *Lemma 7.1.*
  - Both formulas for \(U_{\tau_t}\) hold; the case \(\lvert\zeta\rvert=1\) follows by continuity (fix 13).
  - The supremum: maximum modulus applied to \(\frac{\zeta-a}{1-t\zeta}\) inside and \(\frac{1-aw}{1-tw}\) outside. The derivative \(\frac{2(t-a)(1-at)}{(1-2tx+t^2)^2}\le0\) was re-derived.
- *Lemma S(i).* The function \(m\log\lvert1-az\rvert+v\) is subharmonic on \(\overline\D\) and equals \(u\) on \(\T\).
- *Lemma S(ii).* Integrate against \(\tau_t\) (Tonelli applies because the kernel is bounded above) and use \(\sup(\log\lvert\zeta-a\rvert-U_{\tau_t})=\log\frac{1+a}{1+t}\ge0\) with \(\mu'(\C)\le1\). Then choose \(t=(1-m)/a\). This choice needs \(m\le1\) to give \(t\ge0\); the hypothesis \(0<m\le1\) is in the lemma, but it is missing from the §1.3 summary (R3).

### 1b. Credit

The credit statements are honest and consistent with `audit_hostile.md` §6, in the abstract, §1.3 "Credit", Remark 4.3 and §8:
- Theorem A is "known in substance", with Kołodziej/BGZ named and the weaker factor \(\frac{1-c}c\) explained.
- Theorem B and Corollary B1 are called "routine consequences".
- Only Proposition C and Lemma S are claimed new, "as far as we can tell".
- Lemma C0 (the classical balayage of \(\delta_a\)) is not claimed new.

### 1c. NOTE C3(ii)

The false explicit form, which lacks the factor \(\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)^{1-c}\), appears nowhere:
- Prop. C(b) is exactly the corrected bound of hostile fix 2.
- Prop. C(ii) carries \((1+o(1))\).

### 1d. Hostile fixes 1–14

| Fix | Where | Applied? |
|---|---|---|
| 1 (C(ii) justification) | proof of (b), (ii): \(\Lambda\le L+\ell\) | yes |
| 2 (C3(ii) explicit bound) | Prop. C(b) | yes |
| 3 (C(iii) qualifier) | Prop. C(iii); §1.3 "Obstructions" | yes |
| 4 (Thm B monotone convergence) | proof via compact \(K\) and Lemma 5.1 | does not arise |
| 5 (Remark B2 scope) | Remark 6.4 (\(\rho\le1/5\), \(E\subset\overline D(a,\frac{2\eta\rho}{1-\rho})\subset\overline D(a,\eta/2)\)) | yes |
| 6 (R1 threshold) | Lemma 3.3(ii) | yes |
| 7 (mass forces \(\eta\gtrsim m\)) | Lemma 6.1 with full proof | yes |
| 8 (NOTE C4 wording) | Remark 7.2(b), tagged "not a theorem" | yes |
| 9 (Remark S1 slips) | the slipped claims are absent from the paper | yes |
| 10 (\(\theta_m\) numbers) | Remark 7.2(c): 0.21, 0.35, 0.40 | yes |
| 11 (faithfulness record; one level) | §3(a)–(c); Lemma 3.3(iii) | yes |
| 12 (F2 reference) | (F3) cites [ST, Ch. II, §5] | yes (see O5) |
| 13 (continuity at \(\T\)) | Lemma C0 and Lemma 7.1 proofs | yes |
| 14 (\(u\equiv-\infty\); equality only for \(E=A_\delta\); "natural capacity") | after Theorem A; Theorem A statement; §1.3 bullet. The phrase "natural capacity" does not occur. | yes in the body; **not in the abstract** (R1) |

---

## Duty 2 — blind check of the 16 STATUS items

1. **Prop. 3.4 — VALID.**
   - \(g=H\,\mathrm{Re}\frac1{1+\eps-z}>0\) on \(\overline\D\).
   - \(\{g\ge s\}=\overline\D\cap\overline D(1+\eps-\frac{\delta R}s,\frac{\delta R}s)\), from \(\mathrm{Re}\frac1w\ge\frac sH\iff\lvert w-\frac H{2s}\rvert\le\frac H{2s}\) and \(H/(2s)=\delta R/s\).
   - \(h=-H\,\mathrm{Re}\,q-\eta'\) gives \(-g-2\eta'\le h\le-g<0\), hence the two inclusions for \(t>2\eta'=c\delta/2\).
   - \(t=\delta\): the inner set contains \(\overline D(1-\frac R2,\frac R2)\setminus\{1\}\), so \(\cpt E\ge R/2\). Since \(\delta-2\eta'\ge\delta/2\), the outer disc has radius at most \(2R\).
   - \(t=c\delta\): the outer level is \(c\delta/2\), so the radius is at most \(2R/c\).
   - The final ratio is \((2R/c)/(R/2)^\gamma=2^{1+\gamma}c^{-1}R^{1-\gamma}\).
2. **§3(a) parenthetical — VALID.**
   - The perturbation is \((1-\mu(\C))(\log\lvert z-\zeta_0\rvert-\log\rho)\).
   - For \(z\in\overline\D\) it lies in \([\,(1-\mu(\C))\log\frac{\rho-1}\rho,\ (1-\mu(\C))\log\frac{\rho+1}\rho\,]\), and \(\frac\rho{\rho-1}\ge\frac{\rho+1}\rho\). So the stated bound is right.
   - "Would change little" is informal: the new \(u\) may be positive on \(\overline\D\) by up to \((1-\mu(\C))\log\frac{\rho+1}\rho\). Optional precision O11.
3. **Remark 3.2(b) — VALID.**
   - \(u=U_\mu-M\) is subharmonic on \(\C\). Then \(u\le0\) on \(\T\) implies \(u\le0\) on \(\D\), by (F1) and upper semicontinuity.
   - Conversely, \(\D\) is connected and hence non-thin at every point of \(\T\) ([Ra, Thm 3.8.3]). This gives \(u(\zeta)=\limsup_{z\to\zeta,z\in\D}u(z)\le0\).
4. **Lemma 3.3 — VALID.**
   - (i): the two conditions \(x^\eps\le\kappa\) and \(x^\eps(\log\frac1x)^{1-c}\le\kappa\delta_0^{1-c}\) cover the two cases of the minimum.
   - (ii): \(\kappa^{1/(c+\eps)}\le\kappa\) since \(\kappa<1\). The case split on \(\cpt A_\delta\le\kappa\) is correct, and \(A_\delta\) is admissible: it is \(G_\delta\) and has positive capacity. The other right-hand sides are nondecreasing in \(\cpt E\), including that of Q_log.
   - (iii): \(\lambda=\delta_0/\delta\le1\) and \(\{\lambda u\le-c\delta_0\}=A_{c\delta}\).
5. **Lemmas 2.1–2.3 and (F2) — VALID** (see the table in 1a).
6. **Lemma 6.1 — VALID.**
   - \(\mu\vert_\D=m\delta_a\) and \(U_{\mu_1}=M-m\log\lvert1-\bar az\rvert\) on \(\D\).
   - The expansion is dominated by \(\sum\lvert z\rvert^k/k\). Comparing the holomorphic parts gives \(m_k=-m\bar a^k\).
   - \(\Phi_b=\frac{\lvert\zeta\rvert^2-\lvert b\rvert^2}{\lvert\zeta-b\rvert^2}\ge\frac{1-\lvert b\rvert}{1+\lvert b\rvert}\) on \(\lvert\zeta\rvert\ge1\), and \(\int\Phi_b\,d\mu_1=\mu_1(\C)-2m\,\mathrm{Re}\frac{b\bar a}{1-b\bar a}\).
   - Taking \(b=ta/\lvert a\rvert\) and letting \(t\to1\) gives \(\mu_1(\C)\ge\frac{2m\lvert a\rvert}{1-\lvert a\rvert}\).
7. **Prop. C(c) and the last sentence of (iii) — VALID.**
   - \(\log(1-e^{-2})=-0.14541>-0.1455\).
   - For \(L\ge1\): \(\Lambda\ge L+\ell-0.1455\ge0.85L+\ell\ge0.85(L+\ell)\), using \(\ell\ge0\). Also \(\Lambda\le L+\ell\).
   - \((1-e^{-2})^cm^{1-c}\le\mathrm{ratio}\le(4m)^{1-c}/(1-e^{-2c})\), with \(m=\frac\delta\Lambda\cdot\frac\Lambda L\) and \(\frac\Lambda L\in[0.85(1+\frac\ell L),1+\frac\ell L]\).
   - Lower constant: \((1-e^{-2})^c0.85^{1-c}\ge0.85\), since \(1-e^{-2}=0.8647\).
   - Last sentence of (iii): \(1+\ell/L\asymp\ell/L\) when \(\ell/L\) is large.
8. **Remark 4.3 — VALID.**
   - Monotonicity: apply Theorem A with \(\delta=t_2\), \(c=t_1/t_2\) and \(E=A_{t_2}\).
   - Dimension-one identification: with \(dd^c=\frac1{2\pi}\Delta\), the Bedford–Taylor capacity is \(1/V_\D\) in the paper's normalization of \(G\). Other normalizations change it by a constant.
   - Factor comparison: \(s=c\delta\), \(t=(1-c)\delta\) give \(\frac{1-c}c\) against \(\frac1c\).
   - "Not found in print in this form" is consistent with the literature section of the hostile audit.
   - "Both inequalities rest on two classical facts" is interpretive but defensible. In dimension one, the monotonicity of \(t/V_\D(A_t)\) implies (2.1): use \(\{\varphi<-s-t\}\subset A_{s+t}\) and \(A_{s+\eps'}\subset\{\varphi<-s\}\), then let \(\eps'\to0\). Optional wording O3.
   - "Gives nothing in logarithmic capacity near \(\T\)" is slightly strong: Corollary B1 does give the factor \(\eta^{1-c}\). Optional O2.
9. **Remark 5.2 — VALID.**
   - (a): the first constant, \((1-r^{2c})\sigma_E^{-c}\), tends to 1 because \(1-r^2\le\sigma_E\le1+r^2\). The second, \(2^{-c}(1-r^{2c})\), tends to \(2^{-c}\), so "the constant" should name the first (optional O1).
   - For \(u=m\log\lvert z\rvert\) and \(E=A_\delta\), the ratio is exactly 1.
   - (b): \(\kappa(\cpt E)^c\ge(\cpt E)^{c+\eps}\iff(\cpt E)^\eps\le\kappa\). Corollary B1 gives the threshold \(\eta\ge C_c(\cpt E)^{\eps/(1-c)}\) with \(C_c=(2\cdot3^c/c)^{1/(1-c)}\).
10. **Remark 6.3 — VALID.**
    - The identity \(\cpt A_t=\beta\,\capD A_t\,(1-e^{-2t/m}(1-\beta))^{-1}\) follows from (6.2) and \(\capD A_t=e^{-t/m}\).
    - The extra factor lies in \([(1-e^{-2L})^c,(1-e^{-2cL})^{-1}]\).
    - The analogy with [Iv] is fair. However, [Iv, Theorem 2.2] gives the loss as an upper bound \(e(2m)^{1-c}\), not "\((2m)^{1-c}\)" (optional O6).
11. **Remark 6.4 — VALID.**
    - \(m=\eta/(2-\eta)\) gives \(mq=1\). This is the family of Prop. C, since \(\frac{1-m}{1+m}=1-\eta\).
    - \(m\le\eta\) gives \(\rho\le e^{-\delta/\eta}\).
    - Lemma 2.3(ii) and \(1-a^2\le2\eta\) give \(E\subset\overline D(a,\frac{2\eta\rho}{1-\rho})\). The radius is at most \(\eta/2\) exactly when \(\rho\le1/5\).
    - Ratio: \((1-a^2)^{1-c}\frac{(1-\rho^2a^2)^c}{1-\rho^{2c}a^2}\le\frac{(2\eta)^{1-c}}{1-\rho^{2c}}\).
12. **Remark 7.2(a) — VALID.**
    - \(U_\nu(a)=m\log\frac1{1-\lvert a\rvert^2}\) by Lemma C0, so (i) is an equality.
    - \(m\log\frac{(1+m)^2}{4m}\ge m\log\frac1m-m\log4=m\log\frac em-(1+\log4)m\).
13. **Example 8.1 — VALID.**
    - \(\lvert z-1\rvert\le\frac32\eta\) on \(E\), so \(u\le\log\frac{3\eta}4=-\delta\). Also \(E\subset\D\) because \(1-\eta/2<1\).
    - \(A_{c\delta}=\D\cap\overline D(1,2e^{-c\delta})\supset\overline D(1-\frac r2,\frac r2)\setminus\{1\}\).
    - Ratio \(\ge(3/2)^c\). Also \(\log\frac1{\cpt E}=\log\frac2\eta=\delta+\log\frac32\).
    - In the Möbius family, Prop. C(c) gives \(\Lambda\ge0.85L\ge0.85\delta/\eta\), using \(m\le\eta\).
14. **§8 after Problem 2 — VALID.**
    - Q_log with \(\kappa=0.85\) for \(\delta\ge m\): \(0.85(\delta/\Lambda)^{1-c}\ge0.85\min\{1,\delta/\Lambda\}^{1-c}\).
    - The exponent cannot decrease: by (b)/(ii), for fixed \(\delta\) the ratio is at most \((1+o(1))4^{1-c}(\delta/\Lambda)^{1-c}\) with \(\Lambda\to\infty\). Any smaller exponent \(1-c-\tau\) would force \((\delta/\Lambda)^\tau\gtrsim1\).
15. **Problems 3–4 and the remark — VALID.**
    - The formulations are well posed: \(C=C(c)\), and the \(o(1)\) is uniform over triples with the given \(\delta\).
    - Remark: with \(z_0=a\), \(m_r=m\) for \(r<1-\lvert a\rvert\). Also \(A_\delta\subset\overline D(a,4m\rho/(1-\rho))\subset\overline D(a,m/C)\) for large \(\delta/m\). Prop. C(a) with \(\gamma=c\) then caps the left side at \((4m)^{1-c}(\cpt A_\delta)^c/(1-e^{-2cL})\).
16. **"Problems 3 and 4 ⟹ Q-δ₀" — VALID.**
    - The displayed bound for \(E=A_{\delta_0}\) gives \(\ge(\cpt E)^{c+\eps}\) for small \(\cpt E\), because the \(o(1)\) is uniform.
    - Lemma 3.3 then passes to general \(E\), by (ii) at the single level \(\delta_0\), and to \(\delta\ge\delta_0\), by (iii). The two steps commute, since scaling maps \(A_\delta\) to \(A'_{\delta_0}\).

---

## Duty 3 — citations

- **[BNS].**
  - The §6.2 quote ("Potential theory approach") matches the source verbatim: lines 732–757, p. 15 of the arXiv v2 PDF.
  - The comparison lemma of §3, as restated in §1.1, matches in its hypotheses, threshold dependence and conclusion.
  - The \(N\)-adic stopping-time rule is in the proof in §3.
  - Journal data match the publisher page: Math. Scand. 95 (2004), no. 1, 44–58, with the DOI given.
- **[BGZ].** Corollary 2.5 and (2.1) are as quoted, for \(\varphi\in\mathcal F(\Omega)\) and \(s,t>0\). BGZ attribute the inequality for psh test functions to Kołodziej's memoir, which is [Ko] here. The paper also appeared in print (O4).
- **[Ra].**
  - Theorem 2.3.1 (maximum principle) and Theorem 3.8.3 (connected sets are non-thin at points of their closure) match their use. §3.7 (Riesz measure) and Ch. 5 (capacity; a disc of radius \(R\) has capacity \(R\)) are consistent with the table of contents.
  - The convention "the constant \(-\infty\) is allowed" is consistent with Ransford's later theorems, which carry the hypothesis \(u\not\equiv-\infty\). It is not used in any proof.
- **[ST].** In the 1997 edition, Ch. II is "Recovery of Measures, Green Functions and Balayage" and §II.5 is "Green Potentials" (pp. 123–136). This is the right reference for (F3). `STATUS.md` misnames Ch. II as "Weighted Potentials", which is Ch. I (O7).
- **[La], [AG].** These are "see also" references for (F3).
  - Landkof Ch. II is "Capacity and equilibrium measure", for Riesz kernels; Green functions are in Ch. IV.
  - Armitage–Gardiner Ch. 5, "Polar Sets and Capacity", covers reduced functions and the capacity of compact sets. A published review of the book notes that it does not discuss energy, so [AG] does not support the energy identity \(I_G(\lambda)=V_\D(K)\).
  - Harmless as "see also"; see O5.
- **[Iv].**
  - The title, §2, Theorem 2.2 and Corollary 2.3 match (the theorem counter is shared), as does the sentence "As far as we know, the bound \(\lvert E\rvert^{c+\epsilon}\) has not been proved" (§2, "Scope and novelty").
  - Two small imprecisions (O6):
    - [Iv, Cor. 2.3] proves failure "by a factor at least of order" \((\log(1/\lvert E\rvert))^{1-c}\), while §1.1 says "of order".
    - [Iv, Thm 2.2] bounds the interval loss above by \(e(2m)^{1-c}\), while Remark 6.3 says "is \((2m)^{1-c}\)".
- **[Ko].** It is cited only through BGZ, and the attribution matches BGZ.

## Duty 4 — numerics

- Both scripts were rerun single-threaded from a copy in `/tmp/pa1_dc`. Their outputs are identical to the committed `code/*_output.txt`.
- `check_numbers.py` takes about 1 s and passes all 19 checks. The worst log-margin, \(-1.2\cdot10^{-10}\), is rounding at \(L\le10^6\), as stated in `STATUS.md`.
- `lemma_S_lp.py` takes about 7 s and gives \(\theta_m=0.210,0.345,0.398\). This matches "0.21, 0.35, 0.40".
- The values at \(1-\lvert a\rvert=10^{-3}\) and \(10^{-4}\) differ by 0.14%, 0.34% and 1.0%, which matches "about 1% or less".
- The paper correctly calls this evidence only.
- Label slips in `check_numbers.py`, not in the paper (O8):
  - line 28 cites "(6.1)" for the capacity formula, which is (6.2);
  - lines 148 and 161 say "Remark 6.3" for the check of Remark 6.4.

## Duty 5 — build and metadata

- Three `pdflatex` passes on a scratch copy: no warnings, no undefined references or citations, no overfull or underfull boxes; 11 pages.
- `main.tex` md5 is be9c19e6c1839627949bbcb626470a06, unchanged during the audit.
- The committed PDF matches the source. After removing `/CreationDate`, `/ModDate` and `/ID`, it is byte-identical to the fresh build, and the extracted text is identical.
- PDF metadata: Author is "Curated by Paata Ivanisvili"; Creator, Producer, Subject and Keywords are empty; Title is the paper title.
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. There is no other author, affiliation or e-mail.
- The prescribed acknowledgment sentence is the only content of an unnumbered "Acknowledgments" subsection, directly before `\begin{thebibliography}` (lines 525–528).
- I searched `main.tex`, the PDF text, `STATUS.md` and `code/`, case-insensitively, for company, lab, product, agent and e-mail-domain names. Apart from that sentence there are only a false positive (inside the word "Mathematical") and arXiv identifiers.

## Duty 6 — writing quality

- The writing is precise and plain, and almost everything is stated at the right strength.
- Interpretive statements are marked as such: §3(b)–(c), Remark 6.3, the heuristic in §8, and Remark 7.2(b) ("not a theorem").
- Numerics are labelled as evidence.
- The open problems are stated as open.
- The overclaims are confined to the two summary sentences of R1 and R2. The missing hypothesis is in the summary bullet of R3.
- Optional polish is listed under O1–O11.

---

## Required changes

**R1 (abstract, equality case of Theorem A; fix 14, blind P1).** In the abstract, replace

> with equality for multiples of Green functions;

by

> with equality when $u$ is a negative multiple of a Green function and $E=\{u\le-\delta\}$;

**R2 (§1.3, paragraph after the results list, line 93).** Replace

> and up to the sharp factor $\frac c23^{-c}\eta^{1-c}$ for $E\subset\overline D(a,\eta/2)$, $\eta=1-|a|$.

by

> and, for $E\subset\overline D(a,\eta/2)$ with $\eta=1-|a|$, up to the factor $\frac c23^{-c}\eta^{1-c}$, whose order $\eta^{1-c}$ is sharp.

Remark 6.4 shows only that the order \(\eta^{1-c}\) is sharp. Its upper bound \((2\eta)^{1-c}/(1-\rho^{2c})\) does not match the constant \(\frac c23^{-c}\).

**R3 (§1.3, "One atom" bullet, line 91).** Replace

> If $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$, then

by

> If $0<m\le1$, $m\log|z-a|+U_{\mu'}-M\le0$ on $\T$ and $\mu'(\C)\le1$, then

Without \(m\le1\) the displayed bound is false. Take \(\mu'=0\) and \(M=m\log(1+\lvert a\rvert)\). Then \(U_{\mu'}(a)-M=-m\log(1+\lvert a\rvert)>m\log\frac em\) whenever \(m>e(1+\lvert a\rvert)\). Lemma S itself has the hypothesis.

After R1–R3, rebuild the PDF (three passes) and update the md5 values in `STATUS.md`.

## Optional changes

- **O1 (Remark 5.2(a)).** Replace "As $r\to0$ the constant in Theorem~\ref{thm:B} tends to $1$" by "As $r\to0$ the first constant in Theorem~\ref{thm:B}, $(1-r^{2c})\sigma_E^{-c}$, tends to $1$".
- **O2 (Remark 4.3, last sentence).** Replace "it ignores the mass bound and gives nothing in logarithmic capacity near $\T$, where Proposition~\ref{prop:C} shows a genuine loss." by "it ignores the mass bound, and near $\T$ it gives in logarithmic capacity only the factor of order $\eta^{1-c}$ of Corollary~\ref{cor:B1}; Proposition~\ref{prop:C} shows that a genuine loss occurs there."
- **O3 (Remark 4.3).** Make two edits:
  - Replace "Both inequalities rest on two classical facts:" by "Theorem~\ref{thm:A} rests on two classical facts:".
  - After "(the ``series rule'' for condensers, Lemma~\ref{lem:superlevel})." insert "In dimension one it implies the inequality above."
- **O4 ([BGZ]).** Add the published version: Complex analysis and digital geometry, Acta Univ. Upsaliensis Skr. Uppsala Univ. C Organ. Hist. 86, Uppsala Universitet, Uppsala, 2009, 57–74; arXiv:0802.3265.
- **O5 ((F3)).** Replace "see also \cite[Ch.~II]{La} and \cite[Ch.~5]{AG}" by "see also \cite[Ch.~II]{La}; for the capacitary potential, \cite[Ch.~5]{AG}". Alternatively, drop the two "see also" references.
- **O6 ([Iv]).**
  - In §1.1, replace "by a factor of order $(\log(1/|E|))^{-(1-c)}$" by "the ratio to $|E|^c$ can be as small as a constant times $(\log(1/|E|))^{-(1-c)}$".
  - In Remark 6.3, replace "where the loss is $(2m)^{1-c}$" by "where the loss is at most $e(2m)^{1-c}$".
- **O7 (`STATUS.md`).**
  - Change "Ch. II "Weighted Potentials"" to "Ch. II "Recovery of Measures, Green Functions and Balayage", §II.5 "Green Potentials"".
  - Optionally record that Ransford 2.3.1 and 3.8.3 were checked against secondary sources by this audit.
- **O8 (`code/check_numbers.py`).** Change "(6.1)" to "(6.2)" (line 28), and "Remark 6.3" to "Remark 6.4" (lines 148 and 161). Then rerun the script and recommit the output.
- **O9 (§4).** After "Fix a compact set $K\subset E$ with $V:=V_\D(K)<\infty$", add "(then $V>0$, since $G$ is bounded below by a positive constant on $K\times K$)".
- **O10 (§8 hedging).**
  - Replace "The following lemma, if true, would be the key local step." by "The following statement, if true, could serve as the key local step."
  - Replace "a step of the same kind would be needed in the interval version" by "a step of the same kind would presumably be needed in the interval version".
- **O11 (§3(a) parenthetical).** After "which tends to $0$ as $\rho\to\infty$", add "(subtracting a further $(1-\mu(\C))\log\frac{\rho+1}{\rho}$ restores $u\le0$)".

---

**FINAL VERDICT: PASS WITH MINOR REVISIONS.** The required changes are R1 (abstract: equality only for \(E=\{u\le-\delta\}\)), R2 (§1.3: only the order \(\eta^{1-c}\) is sharp) and R3 (§1.3 One-atom bullet: add \(0<m\le1\)). Optional changes are O1–O11.

## Re-review (round 1)

Date: 2026-12-07 23:25 UTC.

**Files compared.**
- Old: `/tmp/dc_before_rev.tex` (md5 be9c19e6c1839627949bbcb626470a06).
- New: `main.tex` (md5 96191c6350debf3cba7814361d8c1290) and `main.pdf` (md5 ac44d2f3dc635eb4cbe85c6f58227730). Both equal the committed HEAD versions.
- Scope, as requested: the inserted text, the build, whether the PDF matches the source, and the metadata, author line and acknowledgment.

**Diff.** There are exactly ten change sites, all listed in `REVISIONS.md` Round 1, and nothing else changed. Each is correct:
1. **Abstract, Theorem A equality (R1).** My R1 text is used verbatim: "with equality when $u$ is a negative multiple of a Green function and $E=\{u\le-\delta\}$".
2. **Abstract, "this order is sharp".** Correct. Only the order \(\eta^{1-c}\) is sharp (Remark 6.4).
3. **§1.1, "by a factor at least of order $(\log(1/|E|))^{1-c}$".** This matches the wording of [Iv, Corollary 2.3].
4. **§1.3, One-atom bullet (R3).** "If $0<m\le1$, …" is used verbatim.
5. **§1.3, closing paragraph (R2).** My R2 text is used verbatim.
6. **(Q_unif), "$\gamma\in[0,1)$".**
   - Prop. C(i) still disproves it, since it covers every \(\gamma<1\).
   - With \(\gamma\ge0\), the right-hand side \(\kappa x^\gamma\) is nondecreasing in \(x=\cpt E\). This makes the proof of Lemma 3.3(ii) literally correct for Q_unif; it was not for negative \(\gamma\).
7. **Remark 4.3, "Theorem A rests on two classical facts".** Correct. The following sentence, "We therefore regard Theorem A as known in substance", still reads well.
8. **Prop. C(iii), "\(\asymp_c(\ell/L)^{1-c}\)".** Correct. The two-sided constants of Prop. C(c), 0.85 and \(4^{1-c}/(1-e^{-2c})\), depend on \(c\).
9. **Remark 6.3, "at most $e(2m)^{1-c}$".** This matches [Iv, Theorem 2.2].
10. **Remark 7.2(c).** The new text is "the supremum tends, as $|a|\to1$, to about $m\log\frac1m-\theta_mm$ (it is bounded by Lemma S(ii))".
    - The limit is still offered only as a suggestion ("This suggests"), which is right.
    - The bound by Lemma S(ii) is correct for measures of mass at most 1. The LP imposes this constraint (`code/lemma_S_lp.py`, docstring line 3).
    - The earlier, unchanged words "over measures $\mu'$ carried by $\T$" do not state the mass condition. Optional, not required: insert "with $\mu'(\C)\le1$" after "carried by $\T$".
11. **[BGZ].** "in: Complex analysis and digital geometry, Acta Univ. Upsaliensis Skr. Uppsala Univ. C Organ. Hist. 86, Uppsala Universitet, Uppsala, 2009, pp. 57–74; arXiv:0802.3265". This matches the publication data verified in the first audit (O4).

**Build.**
- Three `pdflatex` passes on a scratch copy in `/tmp/pa1_rr/build`, all with exit code 0.
- The final log has no warnings: the only match is the package name `infwarerr`.
- No undefined references or citations, no overfull or underfull boxes, no rerun request; 11 pages.

**PDF matches source.** After removing `/CreationDate`, `/ModDate` and `/ID`, the fresh PDF is byte-identical to the committed `main.pdf` (416622 bytes each), and the extracted text is identical.

**Metadata and hygiene: unchanged.**
- Author is "Curated by Paata Ivanisvili".
- Creator, Producer, Subject and Keywords are empty; Title is the paper title.
- The author line (line 49) is unchanged: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The prescribed acknowledgment block (lines 525–526) is unchanged, directly before the bibliography.
- A name search of the new source finds nothing besides that sentence.

**Re-review verdict: PASS.**
