# Curated by Paata Ivanisvili
"""Writes the decimal numbers of certificate_short.json to standard output, in the order in which verify2.cpp reads them."""
import json
c=json.load(open('certificate_short.json')); print(len(c))
for d in c: print(*[repr(t) for t in [d['R1'],d['R2'],int(d['first']),*d['M'],*d['Q'],*d['V'],d['zm'],*d['J'],*d['Jcap'],d['Dm'],d['ka'],*d['c'],*d['d'],d['M0'],d['mu'],*d['b']]])
