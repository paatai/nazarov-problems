Curated by Paata Ivanisvili

# N026, constructor A: working notes (first save, 21 December 2026, 22:35 PT) - NOT the final report

Status: a complete proof of C_[-1,1](Q) = C_pm(Q) for the one-sided level sets {T phi >= lambda} (the definition used in the
source, (1.1) of arXiv:1612.03958) has been found; write-up in progress. The two-sided sets {|T phi| >= lambda} are being checked.

Idea. Coordinates p = (lambda - x)/2, q = (lambda + x)/2 (x = value of phi, lambda = 1 - value of psi). +-1 steps move one of p, q;
|eps| <= 1 steps are the steps with dp dq <= 0. Fix the weight w (finite tree) and the set T of leaves where psi >= 1 is required.
g_n(p,q) = infimum of the cost <|phi| w> at node n over +-1 strategies (constant-weight steps may be inserted: they do not change
[w]_{A_1}). Then g_n is homogeneous of degree 1 and convex in p for fixed q, hence (perspective function) jointly convex.
If P = (P_+ + P_-)/2 with p_+ <= p_-, q_+ >= q_- then (1,1) is a positive combination of (1/q_+,1/q_-) and (1/p_+,1/p_-), so
P is a positive combination of two midpoints of rescaled pairs with equal q, resp. equal p, and subadditivity of g gives the
one-step inequality for the eps-step.
