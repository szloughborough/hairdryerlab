"""Scoped affiliate-site-builder contracts for this existing Astro publisher."""
import hashlib, json, pathlib, re, sys
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parents[1]
STOP = set('a an the in for of and or to with best how do does many is are by vs'.split())
BRANDS = set('aina conair dreame dyson laifen remington revlon shark slopehill wavytalk'.split())
TOPICS = set('hair dryer diffuser voltage wattage maintenance ionic ceramic curly wavy fine thin thick coarse damaged colour treated frizzy travel quiet noise speed drying canada canadian comparison comparisons review reviews type types'.split())

def words(value):
    return [w[:-1] if w.endswith('s') and len(w)>3 else w for w in re.findall(r'[a-z0-9]+',value.lower())]

def keyword_covered(title, keyword):
    return set(words(keyword))-STOP <= set(words(title))

def meaningful_h2(title, route, keyword):
    terms=set(words(title))
    if re.match(r'^\d+\.',title) and terms & BRANDS:return True
    if 'alternative' in terms and 'dyson' in terms:return True
    if route.startswith('/comparisons/') and route!='/comparisons/':
        return len(terms & BRANDS)>=2
    if route.startswith('/reviews/') and route!='/reviews/':
        return bool(terms & (set(words(keyword)) & BRANDS))
    return bool(terms & TOPICS) and len(terms-STOP)>=2

def reputation_question(value):
    return bool(re.search(r'\b(?:is|are|can|should)\b.*\b(?:brand|laifen|dyson|conair|remington|slopehill|shark|dreame|revlon|aina|wavytalk)\b.*\b(?:reliable|legit|legitimate|trustworthy|trusted|trust|scam|reputable|honest)\b',value,re.I))

def exact_set(actual,expected):
    return set(actual)==set(expected) and len(actual)==len(set(actual))

def cross_valid(route,targets,contract):
    allowed=contract['allowed_target_urls']
    if not exact_set(targets,allowed) or route in targets:return False
    return all(t.startswith('/comparisons/') and t!='/comparisons/' for t in targets) if route=='/hair-types/' else all(t.startswith(('/hair-types/','/best-hair-dryers/')) and t not in ['/hair-types/','/best-hair-dryers/'] for t in targets)

def digest_tree(root):
    digest=hashlib.sha256()
    for p in sorted(root.rglob('*')):
        if p.is_file():digest.update(p.relative_to(root).as_posix().encode()+b'\0'+p.read_bytes())
    return digest.hexdigest()

def audit(root=ROOT/'site/dist', config_path=None, plan_path=None):
    config_path=config_path or ROOT/'quality.config.json';config=json.loads(config_path.read_text(encoding='utf-8'))
    plan_path=plan_path or ROOT/config['heading_plan'];plans=json.loads(plan_path.read_text(encoding='utf-8'))['pages']
    errors=[];pages=[];advisory=[]
    def fail(route,rule,detail):errors.append(dict(page=route,rule=rule,detail=detail))
    actual_urls=[n.text for n in ET.parse(root/'sitemap-0.xml').getroot().iter() if n.tag.endswith('}loc')]
    if not exact_set(actual_urls,config['expected_urls']):fail('sitemap','exact-approved-url-set',{'missing':sorted(set(config['expected_urls'])-set(actual_urls)),'extra':sorted(set(actual_urls)-set(config['expected_urls']))})
    intro_routes=set(config['directory_introduction_urls']+config['brand_review_pages']['urls'])
    for route,plan in plans.items():
        path=root/('404.html' if route=='/404/' else route.lstrip('/')+'index.html')
        if not path.exists():fail(route,'missing-page',str(path));continue
        soup=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser')
        h1=soup.select('h1');h2=soup.select('h2');intro=soup.select_one('[data-introduction]')
        if len(h1)!=1 or h1[0].get_text(' ',strip=True)!=plan['h1']:fail(route,'h1-plan','missing or mismatched H1')
        if not plan['functional'] and (not h1 or not keyword_covered(h1[0].get_text(' ',strip=True),plan['primary_keyword'])):fail(route,'h1-keyword-coverage',plan['primary_keyword'])
        for node in h2:
            title=node.get_text(' ',strip=True);key=node.get('data-heading-key')
            if plan['h2'].get(key)!=title:fail(route,'h2-plan',title)
            if not plan['functional'] and not meaningful_h2(title,route,plan['primary_keyword']):fail(route,'h2-independent-topic-coverage',title)
        for section in plan['sections']:
            if section['original_id'] and not soup.find(id=section['original_id']):fail(route,'preserved-heading-id',section['original_id'])
        intro_count=len(re.findall(r"\S+",intro.get_text(' ',strip=True))) if intro else 0
        if route in intro_routes and not 80<=intro_count<=100:fail(route,'introduction-80-100',intro_count)
        faq=[]
        for script in soup.select('script[type="application/ld+json"]'):
            for node in json.loads(script.string or script.get_text()).get('@graph',[]):
                if node.get('@type')=='FAQPage':faq.extend(q['name'] for q in node['mainEntity'])
        source=(ROOT/plan['source']).read_text(encoding='utf-8') if plan.get('source') else ''
        # All source FAQ question fields, visible bold questions and structured questions.
        questions=faq+[n.get_text(' ',strip=True) for n in soup.select('.article-body strong') if n.get_text().strip().endswith('?')]+re.findall(r'^\s*-?\s*q:\s*["\']?(.*)',source,re.M)
        for question in questions:
            question=question.strip().strip('"\'')
            if reputation_question(question):fail(route,'brand-reputation-faq',question)
        faq_range=config['brand_review_pages'].get('count_exceptions',{}).get(route,{}).get('range',[5,6])
        if route in config['brand_review_pages']['urls'] and not faq_range[0]<=len(faq)<=faq_range[1]:fail(route,'brand-faq-count',len(faq))
        if route in config['guide_indexes']:
            section=soup.select_one('[data-cross-guides]');targets=[n.get('href') for n in section.select('a[href]')] if section else []
            if not cross_valid(route,targets,config['guide_indexes'][route]):fail(route,'cross-type-guides',targets)
            if section and section.find_next_sibling():fail(route,'cross-guides-last-module','not last in main')
        for kind,node in [('title',soup.title),('description',soup.select_one('meta[name=description]'))]:
            value=node.get_text() if kind=='title' else node.get('content','')
            if plan['metadata'][kind]!=value:fail(route,'metadata-plan',kind)
            low,high=(50,60) if kind=='title' else (150,160)
            if not low<=len(value)<=high:advisory.append(dict(page=route,rule=kind+'-length',characters=len(value)))
        pages.append(dict(url=route,h1=plan['h1'],h2_count=len(h2),introduction_words=intro_count,faq_count=len(faq)))
    artifact=digest_tree(root)
    manual={}
    for kind,check in config['manual_checks'].items():
        current=check.get('artifact_sha256')==artifact
        manual[kind]={'status':check['status'] if current else 'not_tested','evidence':check.get('evidence') if current else None}
    return dict(status='failed' if errors else 'passed',artifact_sha256=artifact,config_sha256=hashlib.sha256(config_path.read_bytes()).hexdigest(),heading_plan_sha256=hashlib.sha256(plan_path.read_bytes()).hexdigest(),expected_urls=config['expected_urls'],actual_urls=actual_urls,pages=pages,hard_failures=errors,advisory=advisory,manual_checks=manual,not_tested=['Live GSC ranking/CTR effects','GA4 receipt','Physical devices and screen readers','Field Core Web Vitals'])

if __name__=='__main__':
    result=audit();output=ROOT/'reports/build/quality-audit.json';output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'pages':len(result['pages']),'hard_failures':result['hard_failures'],'advisories':len(result['advisory']),'artifact_sha256':result['artifact_sha256']},indent=2));sys.exit(bool(result['hard_failures']))
