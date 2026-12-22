# Curated by Paata Ivanisvili
# Paper audit 1. Section 2.5: hypotheses of Theorem 1.1 of Gass and Stecconi for the field g = f'-conj(z) f, R^2 -> R^2.
# For the moment of order p they need that (d^a g)_{|a| <= p-1} is non-degenerate.  d-bar g = -f, d-bar^2 g = 0.
import numpy as np
zb = .3-.4j
J1 = np.array([[-zb, 1, 0], [0, -zb, 1], [-1, 0, 0]])                                   # g, d g, d-bar g in terms of f, f', f''
J2 = np.array([[-zb, 1, 0, 0], [0, -zb, 1, 0], [-1, 0, 0, 0], [0, 0, -zb, 1], [0, -1, 0, 0], [0, 0, 0, 0]])   # + d^2 g, d d-bar g, d-bar^2 g
print("p = 2: 3 components, rank %d (non-degenerate);  p = 3: 6 components, rank %d (degenerate)" % (np.linalg.matrix_rank(J1), np.linalg.matrix_rank(J2)))
