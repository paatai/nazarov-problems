Curated by Paata Ivanisvili

# Paper cauchy-combs, version 1.2: check of the two additions in audit U2 (items 3.3 and 3.4), now Propositions 13.8 and 13.9

Author of both: the second auditor of Section 13 (`AUDIT_paper_U_2.md`, 3.3 and 3.4). Reader: the first auditor of Section 13 and merger, 08:31 PT, 30 December 2026. **Both are VALID, with complete proofs.** The texts in the paper were written by the reader from the report; the author has not seen them in this form.

## 3.3 = Proposition 13.8 (S+lambda T, |lambda|<=1, is an embedding; omitted area (pi s/2)(1-|lambda|^2))
| step | what I derived again | result |
|---|---|---|
| (a), coefficients | Re((1-e^{i psi})delta)>=0 for all psi forces delta real; Re(e^{-2it}(a_1(Z)-alpha))<=s/2 for all t; equality gives Z=P^t by (13.2) | correct |
| Step 1, (13.12) | k=g Phi(Z): k_u=-i k_v+2 pi g phi(Z) conj Z_u; derivative of the mean; limit int phi dA; Fubini, since g is bounded for u<=max(c,B); values of the mean at almost every Z(zeta'), because Z^{-1} maps null sets to null sets; the same with g=1, limit 0; difference | correct |
| Step 2 | Re 1/(1+lambda r)=1/2+(1-|r|^2)/(2|1+lambda r|^2), also for r=infinity; mean of the modulus over |lambda|=1 is 1 for |r| not 1, so Tonelli applies; proportion{|r|<1} - proportion{|r|>1} = 1; all levels c by Fubini | correct |
| Step 3 | points of approximate continuity; |S-S'|=|lambda||T-T'|<=|lambda||S-S'| gives S=S', T=T', P=P'; (E3) from the area formula with multiplicity at most 1; it needs only (E1), (E2) and (Q1) | correct |
| Step 4 | pi s Re(1-lambda)-(pi s/2)|1-lambda|^2=(pi s/2)(1-|lambda|^2) | correct |
| test | `code_audit_U1/disc_test.py`: outside of three discs, P and Q by least squares: a_1(P)-a_1(Q) real, |T-T'|<|S-S'| for 25 million pairs, area formula to 5 digits for four values of lambda | agrees |

## 3.4 = Proposition 13.9 (a closed set K of length 0 and capacity 0 with s>0)
| step | what I derived again | result |
|---|---|---|
| reduction | X is simply connected and not compact; a Green function gives embeddings with the complements of a disc and of a segment; D(phi)>=c_0 for phi with compact support in X and phi=1 for u>=1 | correct |
| the set | l_j=(h_j-2h_{j+1})/(N_j-1); 2^i h_i -> 0; K is an intersection of closed sets | correct |
| capacity | log(1/h_j)>=pi N_{j-1}; energy >= 2^{-j} pi 4^{j+1}=2^{j+2} pi for every j; countably many other points | correct |
| coordinates | the end of the column of a block is at d=log(l_j/(2h_{j+1}))=pi N_j; dist >= |kappa| there, so the map is bi-Lipschitz for the metric |dW|/dist with an absolute constant; gluing with the same d | correct |
| estimate (13.13) | (1) area at most h_j^2; (2) masses of the cells at most 2/N_j, Cauchy-Schwarz over the cells; the masses near the two blocks differ a little, which does not matter, because in (3) only a bounded density is needed; (3) distance pi(N_j/4-1)>=pi N_j/8 from e to the sides, since N_j>=16; (4) (1/pi)log(N_j/4); (5) the segment has a fixed proportion of the end of the column | correct |
| sum | sets of different blocks are disjoint; sum of (1+log N_j)2^{-j} is finite; a_0=1, a_i=0 for large i | correct |
| test | `code_audit_U1/strip_test.py`: resistance 1.235, 1.304, 1.368 for N=16, 32, 64, growth about (log N)/(4 pi); without the folds N/2 | agrees |

A second proof of the statement "capacity 0 is not sufficient for s=0", found independently and before I read U2: item o1 in `AUDIT_paper_U_1.md`, with the countable set {0} u {e^{-sqrt n}: n>=10}. It has been read by its author only and is not printed.
