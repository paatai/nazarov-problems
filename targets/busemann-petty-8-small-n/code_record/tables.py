# Curated by Paata Ivanisvili
# reads the two PRINTED tables of blind_reconstruction_A.md, Lemma 6, and writes them as plain numbers for check_tables.cpp (decimal strings are kept)
import re, sys
t = open(sys.argv[1], encoding='utf8').read(); a = t.index('*Main table*'); b = t.index('*Auxiliary table.*'); c = t.index('*Proof.*', b)
rows = lambda s: [re.findall(r'-?\d+(?:\.\d+)?', l) for l in s.split('\n') if re.match(r'\| \[\d', l)]
M, A = rows(t[a:b]), rows(t[b:c]); assert len(M) == len(A) == 20 and all(len(x) == 14 for x in M) and all(len(x) == 20 for x in A), (len(M), len(A), {len(x) for x in M}, {len(x) for x in A})
for m, x in zip(M, A):
    assert m[:2] == x[:2]; print(' '.join(m[:13])); print(' '.join(x[2:]))
