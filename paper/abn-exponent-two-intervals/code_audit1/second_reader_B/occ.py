# Curated by Paata Ivanisvili
# every "old" LaTeX text of the issue list must occur exactly once in main.tex
import re
T=open('main.tex').read(); R=open('REPORT.md').read()
olds=re.findall(r'OLD:\n```latex\n(.*?)\n```',R,re.S); news=re.findall(r'NEW:\n```latex\n(.*?)\n```',R,re.S)
print(len(olds),'old texts,',len(news),'new texts')
for i,o in enumerate(olds,1): print(i,'occurrences',T.count(o),'line',T[:T.find(o)].count('\n')+1 if o in T else None)
