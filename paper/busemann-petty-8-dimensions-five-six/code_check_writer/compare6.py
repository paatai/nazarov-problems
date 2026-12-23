# Curated by Paata Ivanisvili
import re,sys
L=[l for l in open('cells6_output.txt').read().split('\n') if not l.startswith('#')];mx=[0]*9;cnt=0;typ={'F':0,'D':0};bad=[]
num=r'[-+]?\d+\.\d+'
for i in range(0,len(L)-1,2):
    if 'N1' not in L[i] or 'N1' not in L[i+1]: continue
    a=L[i];b=L[i+1]
    ga=[float(x) for x in re.findall(num,a[a.index('N1')+2:])];gb=[float(x) for x in re.findall(num,b[b.index('N1')+2:])]
    cnt+=1
    for k,(u,v) in enumerate(zip(ga,gb)): mx[k]=max(mx[k],abs(u-v))
    if 'E F' in a and 'E F' in b:
        typ['F']+=1
        if not(ga[8]>0 and gb[8]>0): bad.append(a)
    elif 'E F' not in a and 'E F' not in b:
        typ['D']+=1
        if not ga[6]>ga[7]: bad.append(a)
    else: bad.append((a,b))
print(cnt,'cells compared',typ,'largest absolute differences for N1,b,b1,S,S,T,D1,DT,EF:',['%.1e'%x for x in mx],'problems:',bad[:3])
