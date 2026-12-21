import urllib.request, urllib.parse, re, time, sys, json
qs = [
 'all:"trigonometric polynomials" AND all:nodal',
 'all:"trigonometric polynomials" AND all:"connected components"',
 'all:"trigonometric" AND all:"nodal domains"',
 'all:"nodal domains" AND all:torus AND all:variance',
 'all:"nodal components" AND all:torus',
 'all:"nodal components" AND all:variance',
 'all:"number of nodal domains" AND all:fluctuations',
 'all:"band-limited" AND all:nodal',
 'all:"band limited" AND all:"nodal"',
 'all:"excursion set" AND all:components AND all:variance',
 'all:"connected components" AND all:"zero set" AND all:variance AND all:Gaussian',
 'all:"Betti numbers" AND all:random AND all:variance AND all:nodal',
 'all:"random waves" AND all:"nodal domains" AND all:concentration',
 'all:"arithmetic random waves" AND all:"nodal domains"',
 'all:"Nazarov-Sodin" AND all:variance',
 'all:"Nazarov-Sodin constant"',
 'all:"component count" AND all:Gaussian',
 'all:"periodic" AND all:"Gaussian field" AND all:"nodal" AND all:"components"',
 'all:"Riemannian random waves" AND all:components',
 'all:"nodal set" AND all:"connected components" AND all:"variance"',
]
out={}
for q in qs:
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':100,'sortBy':'submittedDate','sortOrder':'descending'})
    for attempt in range(3):
        try:
            x=urllib.request.urlopen(url,timeout=60).read().decode()
            break
        except Exception as e:
            time.sleep(5)
    ents=[]
    for e in x.split('<entry>')[1:]:
        i=re.search(r'<id>(.*?)</id>',e,re.S).group(1).split('/abs/')[-1]
        t=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1))
        a=re.findall(r'<name>(.*?)</name>',e)
        p=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
        ents.append((i,p,t,', '.join(a[:4])))
    out[q]=ents
    print('###',q,len(ents))
    for en in ents: print('  ',en[0],en[1],'|',en[2],'|',en[3])
    time.sleep(3)
json.dump(out,open('arxiv_results.json','w'))
