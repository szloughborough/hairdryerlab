"""Capture/compare deployment metadata and commercial mappings during redesign."""
import argparse, collections, hashlib, json, pathlib
from html.parser import HTMLParser

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta=[]; self.canonical=[]; self.links=[]; self.schemas=[]; self.title=''; self.text=[]; self.mode=None; self.buf=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='meta' and (a.get('name') or a.get('property')): self.meta.append(a)
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href'))
        if tag=='a' and a.get('href'): self.links.append({k:a.get(k,'') for k in ['href','rel','target']})
        if tag=='title': self.mode='title'
        if tag=='script': self.mode='schema' if a.get('type')=='application/ld+json' else 'script';self.buf=[]
        if tag=='style': self.mode='style'
    def handle_endtag(self,tag):
        if tag=='script' and self.mode=='schema':
            try:self.schemas.append(json.loads(''.join(self.buf)))
            except ValueError:self.schemas.append(''.join(self.buf))
        if tag in ['script','style','title']:self.mode=None
    def handle_data(self,d):
        if self.mode=='schema':self.buf.append(d)
        elif self.mode=='title':self.title+=d
        elif self.mode not in ['script','style']:self.text.append(d)

def snapshot(root):
    out={}
    for p in sorted(root.rglob('*.html')):
        doc=p.read_text(encoding='utf-8');r=Page();r.feed(doc)
        out[p.relative_to(root).as_posix()]={'title':r.title,'meta':r.meta,'canonical':r.canonical,'schemas':r.schemas,
          'affiliate':sorted([l for l in r.links if 'sponsored' in l['rel'] or any(x in l['href'] for x in ['amazon.ca','levanta','partnerboost','artemis'])],key=lambda l:l['href']),
          'links':r.links,'text':' '.join(' '.join(r.text).split())}
    return out

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('mode',choices=['capture','compare']);a.add_argument('--root',default='site/dist');a.add_argument('--baseline',default='screenshots/evidence/phase2-baseline.json');a.add_argument('--output',default='screenshots/after/invariants.json');args=a.parse_args()
    now=snapshot(pathlib.Path(args.root));target=pathlib.Path(args.baseline)
    if args.mode=='capture':
        target.parent.mkdir(parents=True,exist_ok=True);target.write_text(json.dumps(now,ensure_ascii=False,indent=2),encoding='utf-8');print('Captured',len(now),'HTML files')
    else:
        old=json.loads(target.read_text(encoding='utf-8'));report={'pages_before':len(old),'pages_after':len(now),'missing':sorted(old.keys()-now.keys()),'added':sorted(now.keys()-old.keys()),'differences':[]}
        for key in sorted(old.keys()&now.keys()):
            for field in ['title','meta','canonical','schemas','affiliate']:
                if old[key][field]!=now[key][field]:report['differences'].append({'page':key,'field':field,'before':old[key][field],'after':now[key][field]})
        p=pathlib.Path(args.output);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({k:v if k!='differences' else collections.Counter(x['field'] for x in v) for k,v in report.items()},ensure_ascii=False))
