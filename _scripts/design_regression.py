"""Verify preserved production routes, commercial destinations and reviewed copy changes."""
import json, pathlib, re, subprocess, urllib.parse, collections
from html.parser import HTMLParser
from design_invariants import snapshot

ROOT=pathlib.Path('site/dist');OUT=pathlib.Path('screenshots/after');OUT.mkdir(exist_ok=True,parents=True)
old=json.loads(pathlib.Path('screenshots/evidence/phase2-baseline.json').read_text(encoding='utf-8'));now=snapshot(ROOT)
def leaves(a,b,path=''):
    if type(a)!=type(b):return [(path,a,b)]
    if isinstance(a,dict):return sum((leaves(a.get(k),b.get(k),path+'/'+k) for k in a.keys()|b.keys()),[])
    if isinstance(a,list):
        if len(a)!=len(b):return [(path,a,b)]
        return sum((leaves(x,y,path+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))),[])
    return [] if a==b else [(path,a,b)]
issues=[];approved=[];commercial=[]
if set(old)!=set(now):issues.append({'routes_missing':list(old.keys()-now.keys()),'routes_added':list(now.keys()-old.keys())})
for route,before in old.items():
    if route not in now:continue
    after=now[route]
    for pattern in [r'8,261\s+verified\s+(?:Canadian\s+|Amazon\.ca\s+)?reviews',r'\b98\s+(?:hair dryer\s+)?models\b',r'Models covered\s+98']:
        if re.search(pattern,after['text'],re.I):issues.append({'page':route,'ambiguous_sample_scope':pattern})
    for field in ['title','canonical']:
        if before[field]!=after[field]:issues.append({'page':route,'unexpected':field})
    am={m.get('name',m.get('property')):m for m in before['meta']};bm={m.get('name',m.get('property')):m for m in after['meta']}
    for key in am.keys()|bm.keys():
        if am.get(key)!=bm.get(key):
            if key=='theme-color' or (key in ['description','og:description','twitter:description'] and '93.1% verified purchases' in bm.get(key,{}).get('content','')):approved.append({'page':route,'meta':key})
            else:issues.append({'page':route,'unexpected_meta':key})
    for path,a,b in leaves(before['schemas'],after['schemas']):
        if path.endswith('/acceptedAnswer/text') or path.endswith('/description'):approved.append({'page':route,'schema_copy':path})
        else:issues.append({'page':route,'unexpected_schema':path})
    a={(x['href'],x['rel'],x['target']) for x in before['affiliate']};b={(x['href'],x['rel'],x['target']) for x in after['affiliate']}
    if a-b:issues.append({'page':route,'missing_affiliate':sorted(a-b)})
    if b-a:issues.append({'page':route,'added_affiliate':sorted(b-a)})
    if a:commercial.append({'page':route,'destinations':len(a),'links_before':len(before['affiliate']),'links_after':len(after['affiliate'])})

class DOM(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[];self.h1=0;self.image_missing_alt=[]
    def handle_starttag(self,t,a):
        a=dict(a)
        if 'id'in a:self.ids.append(a['id'])
        if t=='a' and a.get('href'):self.links.append(a['href'])
        if t=='h1':self.h1+=1
        if t=='img' and 'alt'not in a:self.image_missing_alt.append(a.get('src'))
docs={}
for p in ROOT.rglob('*.html'):
    d=DOM();d.feed(p.read_text(encoding='utf-8'));docs[p.relative_to(ROOT).as_posix()]=d
    if d.h1!=1:issues.append({'page':str(p),'h1':d.h1})
    if len(d.ids)!=len(set(d.ids)):issues.append({'page':str(p),'duplicate_ids':[k for k,c in collections.Counter(d.ids).items() if c>1]})
    if d.image_missing_alt:issues.append({'page':str(p),'missing_alt':d.image_missing_alt})
broken=[]
for route,dom in docs.items():
    base='https://hairdryerlab.ca/'+('' if route=='index.html' else route.removesuffix('index.html'))
    for href in dom.links:
        url=urllib.parse.urlsplit(urllib.parse.urljoin(base,href))
        if url.netloc!='hairdryerlab.ca' or url.scheme not in ['http','https']:continue
        path=urllib.parse.unquote(url.path.lstrip('/'));path=path+'index.html' if not pathlib.PurePosixPath(path).suffix else path
        if path in docs:
            if url.fragment and urllib.parse.unquote(url.fragment) not in docs[path].ids:broken.append({'page':route,'href':href,'reason':'missing fragment'})
        elif not (ROOT/path).is_file():broken.append({'page':route,'href':href,'reason':'missing file'})

protected=['site/src/data/affiliate-links.mjs','site/src/data/affiliate-products.mjs','site/src/data/products.ts','site/src/components/Analytics.astro','site/src/components/JsonLd.astro','site/src/components/Seo.astro']
for filename in protected:
    p=pathlib.Path(filename)
    if p.exists():
        original=subprocess.check_output(['git','show','a003c47:'+filename]).decode('utf-8').replace('\r\n','\n')
        if p.read_text(encoding='utf-8')!=original:issues.append({'protected_changed':filename})
report={'pages':len(now),'route_set_preserved':set(old)==set(now),'issues':issues,'broken_internal_links':broken,'reviewed_metadata_schema_changes':approved,'commercial':commercial,'protected_files':protected}
(OUT/'regression.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(now),'issues':len(issues),'broken_internal_links':len(broken),'commercial_pages':len(commercial),'reviewed_copy_changes':len(approved)},ensure_ascii=False))
for i in issues+broken:print(i)
raise SystemExit(1 if issues or broken else 0)
