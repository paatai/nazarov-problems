import urllib.request, urllib.parse, json, time, re
def get(url):
    for a in range(5):
        try:
            return json.loads(urllib.request.urlopen(url,timeout=60).read().decode())
        except Exception as e:
            print('ERR',e); time.sleep(10*(a+1))
    return None
allw=json.load(open('oa_citing.json'))
for k,wid,pages in [('NS16','W2964120864',[2]),('NS09','W2082444183',[2,3])]:
    for p in pages:
        d=get('https://api.openalex.org/works?'+urllib.parse.urlencode({'filter':'cites:'+wid,'per-page':100,'page':p,'select':'id,display_name,publication_year,doi','mailto':'audit@example.org'}))
        if d is None: print('FAILED',k,p); continue
        print(k,'page',p,len(d['results']),'count',d['meta']['count'])
        for w in d['results']:
            e=allw.setdefault(w['id'],[w['display_name'],w.get('publication_year'),w.get('doi'),[]])
            if k not in e[3]: e[3].append(k)
        time.sleep(3)
pat=re.compile(r'varian|fluctuat|concentrat|torus|tori\b|toral|trigonometric|periodic|central limit|CLT|second moment|number of (nodal|connected)|components|Betti|nodal domains',re.I)
sel=[(v[1],v[0],v[2],sorted(v[3])) for k,v in allw.items() if pat.search(v[0] or '')]
sel.sort(key=lambda x:(x[0] or 0))
print('total distinct citing',len(allw),'keyword-selected',len(sel))
for s in sel: print(s[0],'|',s[1],'|',s[2],'|',','.join(s[3]))
json.dump(allw,open('oa_citing_full.json','w'))
