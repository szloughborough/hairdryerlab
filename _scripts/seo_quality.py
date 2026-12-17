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
    if route.startswith('/comparisons/') and route!='/comparisons/':
        expected=set(words(keyword)) & BRANDS
        return len(expected)>=2 and expected <= terms
    if route.startswith('/reviews/') and route!='/reviews/':
        return bool(terms & (set(words(keyword)) & BRANDS))
    if re.match(r'^\d+\.',title) and terms & BRANDS:return True
    scopes={'curly-hair':{'curly','wavy'},'damaged-hair':{'damaged','colour'},'fine-hair':{'fine','thin'},'frizzy-hair':{'frizzy','frizz'},'thick-hair':{'thick','coarse'},'quiet-hair-dryer':{'quiet','noise','loud','decibel'},'travel-hair-dryer':{'travel','voltage'}}
    scope=scopes.get(route.strip('/').split('/')[-1]) if route.startswith('/hair-types/') else None
    if scope and not terms & scope:return False
    if 'alternative' in terms and 'dyson' in terms:return True
    return bool(terms & TOPICS) and len(terms-STOP)>=2

def reputation_question(value):
    v=value.lower();brands='|'.join(sorted(BRANDS));has_brand=bool(re.search(r'\b(?:'+brands+r'|brand)\b',v))
    if not has_brand:return False
    return bool(re.search(r'\b(?:can|should)\b.*\btrust\b',v) or re.search(r'\b(?:legit|scam|fraud|trustworthy|reputable|fake brand)\b',v) or ('brand' in v and re.search(r'\b(?:reliable|good|honest|legitimate)\b',v)))

def reputation_answer(value):
    return bool(re.search(r'\bunproven rather than unreliable\b|\b(?:trustworthy|reputable|legitimate) brand\b|\bnot (?:a )?(?:scam|fake brand)\b',value,re.I))

def evidence_current(check,artifact):
    path=ROOT/check.get('evidence','__missing__')
    if check.get('artifact_sha256')!=artifact or not path.is_file():return False
    try:record=json.loads(path.read_text(encoding='utf-8'))
    except (ValueError,OSError):return False
    if record.get('artifact_sha256')!=artifact:return False
    if check.get('evidence_sha256')!=hashlib.sha256(path.read_bytes()).hexdigest():return False
    screenshots={**record.get('full_screenshots',{}),**record.get('state_screenshots',{}),**record.get('viewport_screenshots',{})}
    for filename,digest in screenshots.items():
        screen=path.parent/filename
        if not screen.is_file() or hashlib.sha256(screen.read_bytes()).hexdigest()!=digest:return False
    return True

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

def audit(root=ROOT/'site/dist', config_path=None, plan_path=None, draft_root=None):
    config_path=config_path or ROOT/'quality.config.json';config=json.loads(config_path.read_text(encoding='utf-8'))
    plan_path=plan_path or ROOT/config['heading_plan'];plans=json.loads(plan_path.read_text(encoding='utf-8'))['pages']
    errors=[];pages=[];advisory=[]
    research_path=ROOT/config['faq_research'];research=json.loads(research_path.read_text(encoding='utf-8')) if research_path.is_file() else {'pages':{}}
    def fail(route,rule,detail):errors.append(dict(page=route,rule=rule,detail=detail))
    for draft in (draft_root or ROOT/'deliverables/drafts').glob('*.mdx'):
        raw=draft.read_text(encoding='utf-8')
        candidates=re.findall(r'(?m)^\s*-?\s*q:\s*(.*)|^\*\*(.+\?)\*\*',raw)
        for pair in candidates:
            question=next((v for v in pair if v),'').strip().strip('"\'')
            if reputation_question(question):fail(str(draft),'brand-reputation-source-faq',question)
        if reputation_answer(raw):fail(str(draft),'brand-reputation-source-answer','excluded reputation framing in draft')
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
        actual_keys=[n.get('data-heading-key') for n in h2]
        for key in plan['h2']:
            if actual_keys.count(key)!=1:fail(route,'required-heading-count',key)
        for selector in config.get('required_modules',{}).get(route,[]):
            if len(soup.select(selector))!=1:fail(route,'required-module',selector)
        for section in plan['sections']:
            if section['original_id'] and not soup.find(id=section['original_id']):fail(route,'preserved-heading-id',section['original_id'])
        intro_count=len(re.findall(r"\S+",intro.get_text(' ',strip=True))) if intro else 0
        if route in intro_routes and not 80<=intro_count<=100:fail(route,'introduction-80-100',intro_count)
        if route in intro_routes and (not intro or soup.h1.find_next_sibling() is not intro):fail(route,'introduction-position','must immediately follow H1')
        if soup.select_one('.product-roster') and len(soup.select('[data-research-sources]'))!=1:fail(route,'model-source-module','one source disclosure required')
        author=soup.select_one('.authorbox__name')
        if author and (author.get_text(strip=True)=='hair-dryer-lab-editorial' or not author.select_one('a[rel~=author]')):fail(route,'author-identity','visible team name and existing profile link required')
        faq=[]
        for script in soup.select('script[type="application/ld+json"]'):
            for node in json.loads(script.string or script.get_text()).get('@graph',[]):
                if node.get('@type')=='FAQPage':faq.extend(q['name'] for q in node['mainEntity'])
        faq_answers=[q['acceptedAnswer']['text'] for script in soup.select('script[type="application/ld+json"]') for node in json.loads(script.string or script.get_text()).get('@graph',[]) if node.get('@type')=='FAQPage' for q in node['mainEntity']]
        source=(ROOT/plan['source']).read_text(encoding='utf-8') if plan.get('source') else ''
        # All source FAQ question fields, visible bold questions and structured questions.
        questions=faq+[n.get_text(' ',strip=True) for n in soup.select('.article-body strong') if n.get_text().strip().endswith('?')]+re.findall(r'^\s*-?\s*q:\s*["\']?(.*)',source,re.M)
        for question in questions:
            question=question.strip().strip('"\'')
            if reputation_question(question):fail(route,'brand-reputation-faq',question)
        from published_gate import visible_faq
        visible=visible_faq(soup)
        for answer in faq_answers+[f['a'] for f in visible]+re.findall(r'^\s*a:\s*(.*)',source,re.M):
            if reputation_answer(answer):fail(route,'brand-reputation-answer',answer)
        if faq:
            record=research['pages'].get(route)
            source_file=ROOT/plan['source']
            binding=re.search(r'(?m)^faq_research:\s*"?([^"\n]+)',source)
            if not binding or binding[1].strip()!=route:fail(route,'faq-research-binding','draft must name its route record')
            if not record or record.get('source_sha256')!=hashlib.sha256(source_file.read_bytes()).hexdigest():fail(route,'faq-research-binding','missing or stale source record')
            elif sorted(' '.join(words(q)) for q in faq)!=sorted(' '.join(words(q['question'])) for q in record['questions']):fail(route,'faq-research-questions','actual questions not covered')
            else:
                recorded={' '.join(words(q['question'])):' '.join(words(q['answer_excerpt'])) for q in record['questions']}
                for item in visible:
                    if recorded.get(' '.join(words(item['q'])))!=' '.join(words(item['a'])):fail(route,'faq-research-answer','record no longer matches the published answer')
                for question in record['questions']:
                    for evidence in question.get('evidence',[]):
                        f=ROOT/evidence['path']
                        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=evidence['sha256']:fail(route,'faq-research-evidence',evidence['path'])
                    if not question.get('evidence') or not question.get('selection_basis'):fail(route,'faq-research-evidence','missing selection or evidence')
        if route in config.get('final_faq_urls',[]):
            final=soup.select('[data-final-faq]')
            if len(final)!=1 or final[0].find_next_sibling() is not None:fail(route,'final-faq-position','must be the last module in main')
            elif final[0].find_parent('details'):fail(route,'final-faq-position','must not be in directory reference disclosure')
            if final and len(final[0].select('h2'))!=1:fail(route,'final-faq-count','one FAQ group required')
            for item in visible:
                n=len(item['a'].split())
                if n>100:fail(route,'brand-faq-answer-length',n)
                elif n<40:advisory.append(dict(page=route,rule='concise-existing-faq-answer',words=n))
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
        current=evidence_current(check,artifact)
        if check['status']=='passed' and not current:fail('manual:'+kind,'manual-evidence-binding','declared passed but missing, stale or changed evidence')
        manual[kind]={'status':check['status'] if current else 'not_tested','evidence':check.get('evidence') if current else None}
    return dict(status='failed' if errors else 'passed',artifact_sha256=artifact,config_sha256=hashlib.sha256(config_path.read_bytes()).hexdigest(),heading_plan_sha256=hashlib.sha256(plan_path.read_bytes()).hexdigest(),expected_urls=config['expected_urls'],actual_urls=actual_urls,pages=pages,hard_failures=errors,advisory=advisory,manual_checks=manual,not_tested=['Live GSC ranking/CTR effects','GA4 receipt','Physical devices and screen readers','Field Core Web Vitals','Independent fresh verification of all legacy FAQ facts; provenance records are not fresh collection'])

if __name__=='__main__':
    result=audit();output=ROOT/'reports/build/quality-audit.json';output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'pages':len(result['pages']),'hard_failures':result['hard_failures'],'advisories':len(result['advisory']),'artifact_sha256':result['artifact_sha256']},indent=2));sys.exit(bool(result['hard_failures']))
