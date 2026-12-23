# Curated by Paata Ivanisvili
"""Joins the partial certificates.  usage: python3 merge6.py out.json part1.json part2.json ..."""
import json,sys
S=[];R=[];K=None
for f in sys.argv[2:]:
    z=json.load(open(f)); assert K is None or K==z['K']; K=z['K']; S+=z['strips']; R+=z['cells']
with open(sys.argv[1],'w') as o: o.write('{"note": "Curated by Paata Ivanisvili",\n"K": '+json.dumps(K)+',\n"strips": [\n'+',\n'.join(map(json.dumps,S))+'],\n"cells": [\n'+',\n'.join(map(json.dumps,R))+']}\n')
print(len(S),'intervals',len(R),'cells')
