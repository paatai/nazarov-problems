# Curated by Paata Ivanisvili
# Hostile audit A of N132: Lemma J when the dyadic intervals are far apart, and for finer and finer sets E (uses lemmaJ_attack.py).
# If the constants of the induction depended on the distance of the scales, or on the scale of E, the minimum would drop to about 1/(1-m)
# when the scales separate or when n grows.
import sys
import numpy as np
from lemmaJ_attack import attack
print("Curated by Paata Ivanisvili")
eps = [1e-4, 1e-6, 1e-8, 1e-10]
m = 0.5
print("m = 0.5, columns eps =", eps)
print("one interval at the scale W, E made of n cells")
for n in (128, 256, 512):
    for W in (1, 4, 16, 64):
        print("  n=%4d W=%3d " % (n, W), " ".join("%9.3g" % attack(n, m, e, [W], 8) for e in eps)); sys.stdout.flush()
print("two intervals, W1 = 1 and W2 -> far away; and W1 = 4")
for n in (256,):
    for Ws in ([1, 2], [1, 8], [1, 32], [1, 128], [4, 8], [4, 32], [4, 128]):
        print("  n=%4d W=%s" % (n, Ws), " ".join("%9.3g" % attack(n, m, e, Ws, 8) for e in eps)); sys.stdout.flush()
print("m = 0.25, one interval")
for n in (256,):
    for W in (1, 4, 16, 64):
        print("  n=%4d W=%3d " % (n, W), " ".join("%9.3g" % attack(n, 0.25, e, [W], 8) for e in eps)); sys.stdout.flush()
