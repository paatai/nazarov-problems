import sys
import enumerate_gensets as E
from collections import Counter
tot = Counter()
for name in sys.argv[1:]:
    s, c4, unc = E.run(name, 2)
    tot.update(s)
print('TOTAL R=2', dict(tot))
