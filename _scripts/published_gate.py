"""Validate shipped HTML, not just MDX. Requires requirements-qa.txt."""
import argparse, collections, csv, io, json, pathlib, re, sys
from urllib.parse import urljoin, urlsplit, unquote
from bs4 import BeautifulSoup

def normalized(text):
    return ' '.join(text.split())

def visible_faq(soup):
    result=[]
    for article in soup.select('.article-body'):
        active=False; current=None
        for node in article.find_all(recursive=False):
            if node.name=='h2':
                active=bool(re.search(r'\bfaq\b|frequently asked questions',node.get_text(),re.I));current=None;continue
            if not active or node.name!='p':continue
            first=next((x for x in node.contents if str(x).strip()),None)
            if getattr(first,'name',None)=='strong' and first.get_text().strip().endswith('?'):
                current={'q':normalized(first.get_text()),'a':normalized(node.get_text()[len(first.get_text()):])};result.append(current)
            elif current:current['a']=normalized(current['a']+' '+node.get_text())
    return result

def inspect(root):
    pages={p.relative_to(root).as_posix():BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser') for p in root.rglob('*.html')}
    errors=[]; counts=collections.Counter(); matrix=[]
    def error(page, rule, detail): errors.append({'page':page,'rule':rule,'detail':detail})
    for page,soup in pages.items():
        counts['html_pages']+=1
        for label,selector in [('h1','h1'),('canonical','link[rel=canonical]')]:
            if len(soup.select(selector))!=1:error(page,label,'must occur once')
        canonical=soup.select_one('link[rel=canonical]')
        expected='https://hairdryerlab.ca/'+('' if page=='index.html' else page.removesuffix('index.html'))
        if page!='404.html' and canonical and canonical.get('href')!=expected:error(page,'canonical','unexpected route')
        ids=[e['id'] for e in soup.select('[id]')]
        for key,n in collections.Counter(ids).items():
            if n>1:error(page,'duplicate-id',key)
        if soup.select_one('.product-roster'):
            counts['commercial_pages']+=1
            if not soup.select_one('.article-intro p'):error(page,'introduction','missing before-selection introduction')
            if not soup.select_one('.disclosure'):error(page,'disclosure','missing')
            dimensions=soup.select('.evidence-coverage dl>div')
            if len(dimensions)!=8:error(page,'eight-dimensions',len(dimensions))
            for row in dimensions:
                matrix.append({'page':page,'dimension':row.dt.get_text(' ',strip=True),'status':row.dd.get_text(' ',strip=True),'section':row.a.get('href') if row.a else '', 'bench_measurement':'Not completed'})
        article=soup.select_one('.article-body')
        for paragraph in soup.select('.article-body p'):
            if paragraph.get_text().lstrip().startswith('| **'):error(page,'orphan-table-row','table data rendered as paragraph')
        expected_faq=visible_faq(soup)
        actual=[]
        for script in soup.select('script[type="application/ld+json"]'):
            try:graph=json.loads(script.string or script.get_text()).get('@graph',[])
            except ValueError:error(page,'json-ld','invalid JSON');continue
            for node in graph:
                if node.get('@type')=='FAQPage':
                    counts['faq_pages']+=1
                    actual.extend({'q':normalized(q['name']),'a':normalized(q['acceptedAnswer']['text'])} for q in node['mainEntity'])
                def forbidden(value):
                    if isinstance(value,dict):
                        if value.get('@type')=='Product':
                            counts['product_entities']+=1
                            if not isinstance(value.get('image'),str) or not value['image'].startswith('https://'):error(page,'product-image','absolute own image required')
                        if value.get('@type') in ['Offer','AggregateRating'] or 'aggregateRating' in value:error(page,'commercial-schema','unsupported offer/rating')
                        for v in value.values():forbidden(v)
                    elif isinstance(value,list):
                        for v in value:forbidden(v)
                forbidden(node)
        if actual!=expected_faq:error(page,'faq-visible-identity','questions or answers differ')
        counts['faq_questions']+=len(actual)
        if soup.select_one('.article-body') and page not in ['404.html']:
            all_types=[n.get('@type') for script in soup.select('script[type="application/ld+json"]') for n in json.loads(script.get_text()).get('@graph',[])]
            if soup.select_one('.product-roster') and not any(t in ['Article','HowTo'] for t in all_types):error(page,'article-schema','commercial editorial page lacks article entity')
        if page=='guides/index.html':
            targets=[a.get('href','') for a in soup.select('[data-directory-item] a')]
            if len(targets)!=6 or any(not t.startswith('/guides/') or t=='/guides/' for t in targets):error(page,'guide-directory',targets)
        if article and len(expected_faq)<5:error(page,'faq-count','published content requires >=5; no filler generation')
        for link in soup.select('a[href]'):
            href=link['href']; rel=link.get('rel',[])
            if 'sponsored' in rel:
                counts['affiliate_links']+=1
                action=link.find_parent(attrs={'data-affiliate-action':True})
                note=action.select_one('[data-commission-disclosure]') if action else None
                if not note or 'commission' not in note.get_text().lower() or note.find_parent('details') and not link.find_parent('details'):error(page,'nearby-disclosure',href)
                if not link.has_attr('data-affiliate-link') or not link.get('data-placement') or not link.get('data-asin') or link.get('data-asin')=='unspecified':error(page,'affiliate-attribution',href)
                if 'nofollow' not in rel or 'noopener' not in rel or link.get('target')!='_blank':error(page,'affiliate-attributes',href)
            url=urlsplit(urljoin(expected,href))
            if url.netloc!='hairdryerlab.ca' or url.scheme not in ['http','https']:continue
            path=unquote(url.path.lstrip('/'));target=path+'index.html' if not pathlib.PurePosixPath(path).suffix else path
            if target in pages:
                if url.fragment and not pages[target].find(id=unquote(url.fragment)):error(page,'internal-fragment',href)
            elif not (root/path).is_file():error(page,'internal-path',href)
        for image in soup.select('img'):
            decorative=image.get('alt')=='' and image.get('aria-hidden')=='true'
            if not image.get('alt') and not decorative:error(page,'image-alt',image.get('src'))
    return {'counts':dict(counts),'errors':errors},matrix

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',default='site/dist');parser.add_argument('--output');parser.add_argument('--coverage');args=parser.parse_args()
    report,matrix=inspect(pathlib.Path(args.root))
    if args.output:pathlib.Path(args.output).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    if args.coverage:
        with open(args.coverage,'w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=['page','dimension','status','section','bench_measurement']);writer.writeheader();writer.writerows(matrix)
    print(json.dumps(report,ensure_ascii=False,indent=2));sys.exit(1 if report['errors'] else 0)
