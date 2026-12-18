"""Reconcile approved wording with existing provenance, never fresh research."""
import hashlib,json,pathlib,re
from bs4 import BeautifulSoup
from published_gate import visible_faq
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'reports/skill-compliance-2026-12-18'
def save(p,v):p.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
path=ROOT/'site/src/data/faq-research.json';data=json.loads(path.read_text(encoding='utf-8'))
for route,record in data['pages'].items():
 source=ROOT/record['source'];record['source_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
 html=ROOT/'site/dist'/route.strip('/')/'index.html'
 answers={q['q']:q['a'] for q in visible_faq(BeautifulSoup(html.read_text(encoding='utf-8'),'html.parser'))}
 for q in record['questions']:
  q['answer_excerpt']=answers[q['question']]
  for e in q['evidence']:e['sha256']=hashlib.sha256((ROOT/e['path']).read_bytes()).hexdigest()
data['maintenance']={'date':'2026-12-18','authorization':'用户确认 reports/project-skill-audit-2026-12-18.md 七项整改','scope':'Approved historical-data wording and group/model boundaries; same questions and legacy evidence. Not fresh factual verification.'}
save(path,data)
before=json.loads((OUT/'before.json').read_text(encoding='utf-8'));diff=[];errors=[];assets={}
for p in (ROOT/'site/dist').rglob('*.html'):
 name=p.relative_to(ROOT/'site/dist').as_posix();s=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser');b=before[name]
 merchants=[[a.get('href'),a.get('rel'),a.get('target')] for a in s.select('a[rel~=sponsored]')]
 if merchants!=b['merchants']:errors.append(name+': merchant contract changed')
 if s.select_one('link[rel=canonical]').get('href')!=b['canonical']:errors.append(name+': canonical changed')
 after={'title':s.title.get_text(),'description':s.select_one('meta[name=description]').get('content'),'schema':[json.loads(n.get_text()) for n in s.select('script[type="application/ld+json"]')]}
 for k in after:
  if b[k]!=after[k]:diff.append({'page':name,'field':k,'before':b[k],'after':after[k]})
 for img in s.select('img[src]'):
  src=img['src'];item=assets.setdefault(src,{'id':'media-'+hashlib.sha256(src.encode()).hexdigest()[:12],'path':src,'source_url':src if src.startswith('https:') else None,'license_basis':None,'review_status':'pending_documentary_evidence','kind':'product' if 'amazon.com' in src else 'logo','used_on':[]})
  item['used_on'].append('/'+name.removesuffix('index.html'))
save(OUT/'metadata-schema-comparison.json',diff)
save(OUT/'preservation.json',{'pages':len(before),'merchant_anchors':sum(len(b['merchants']) for b in before.values()),'errors':errors,'scope':'Exact per-page ordered href/rel/target triples and canonicals against pre-edit committed dist'})
for p in (ROOT/'site/public/brand').iterdir():
 if p.suffix.lower() not in ['.png','.jpg','.webp','.ico']:continue
 src='/brand/'+p.name
 if src not in assets:assets[src]={'id':'media-'+hashlib.sha256(src.encode()).hexdigest()[:12],'path':src,'source_url':None,'license_basis':None,'review_status':'pending_documentary_evidence','kind':'social' if p.name.startswith('og-') else 'logo','used_on':[],'shipping_status':'local asset included in static export; usage may be metadata or browser icon'}
 assets[src]['file_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
save(ROOT/'media-manifest.json',{'date':'2026-12-18','status':'evidence_pending_not_authorization','policy':'Inventory only; source URL is not license. No permissions inferred from existing use. Existing assets retained under approved audit scope; obtain evidence before declaring release readiness.','items':list(assets.values())})
if errors:raise SystemExit(errors)
print('Provenance reconciled; assets:',len(assets),'metadata/schema changed fields:',len(diff))
