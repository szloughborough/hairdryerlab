"""Regression failures that the scoped SEO audit must reject."""
import unittest, tempfile, pathlib, shutil, json
from seo_quality import keyword_covered, meaningful_h2, reputation_question, exact_set, cross_valid, audit, ROOT

class Contracts(unittest.TestCase):
    def test_keyword_requires_actual_words(self):
        self.assertFalse(keyword_covered('Dreame Pocket Pro for Canada','dreame hair dryer review'))
        self.assertTrue(keyword_covered('High-Speed Hair Dryers for Canada','high speed hair dryer'))
    def test_generic_heading_even_if_plan_matches(self):
        for heading in ['Features','Explore your options','The short answer']:
            self.assertFalse(meaningful_h2(heading,'/reviews/laifen/','laifen hair dryer'))
        self.assertTrue(meaningful_h2('Laifen Air specifications','/reviews/laifen/','laifen hair dryer'))
    def test_comparison_requires_both_entities(self):
        self.assertFalse(meaningful_h2('Dyson hair dryer specifications','/comparisons/laifen-vs-dyson/','laifen vs dyson'))
        self.assertFalse(meaningful_h2('Shark vs Dyson specifications','/comparisons/laifen-vs-dyson/','laifen vs dyson'))
        self.assertTrue(meaningful_h2('Laifen and Dyson specifications','/comparisons/laifen-vs-dyson/','laifen vs dyson'))
    def test_scenario_heading_keeps_differentiator(self):
        self.assertFalse(meaningful_h2('Hair dryer features','/hair-types/curly-hair/','best hair dryer for curly hair'))
        self.assertTrue(meaningful_h2('Curly hair diffuser attachment checks','/hair-types/curly-hair/','best hair dryer for curly hair'))
    def test_same_count_wrong_sitemap(self):
        self.assertFalse(exact_set(['/','/wrong/'],['/','/reviews/']))
    def test_same_type_guide_rejected_even_when_config_mutated(self):
        self.assertFalse(cross_valid('/hair-types/',['/hair-types/curly-hair/'],{'allowed_target_urls':['/hair-types/curly-hair/']}))
    def test_faq_source_and_schema_question_exclusion(self):
        self.assertTrue(reputation_question('Is Laifen a reliable brand?'))
        self.assertTrue(reputation_question('Is Dyson a trustworthy brand?'))
        self.assertTrue(reputation_question('Can I trust Laifen?'))
        self.assertTrue(reputation_question('Is Conair a good hair dryer brand?'))
        self.assertFalse(reputation_question('What long-term ownership evidence is available for Laifen hair dryers?'))

    def test_real_artifact_negative_mutations(self):
        # Exercise the published-page audit, rather than only its helper functions.
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp)/'dist';shutil.copytree(ROOT/'site/dist',root)
            config=json.loads((ROOT/'quality.config.json').read_text(encoding='utf-8'))
            config['manual_checks']['mobile']={'status':'passed','artifact_sha256':'stale'}
            cfg=pathlib.Path(tmp)/'quality.json';cfg.write_text(json.dumps(config),encoding='utf-8')
            plan=json.loads((ROOT/config['heading_plan']).read_text(encoding='utf-8'))
            route='/reviews/dreame/';page=root/'reviews/dreame/index.html';html=page.read_text(encoding='utf-8')
            original=plan['pages'][route]['h2']['candidate-title']
            plan['pages'][route]['h2']['candidate-title']='Features'
            page.write_text(html.replace(original,'Features'),encoding='utf-8')
            schema_only='{"@graph":[{"@type":"FAQPage","mainEntity":[{"name":"Is Laifen a reliable brand?","acceptedAnswer":{"text":"fixture"}}]}]}'
            page.write_text(page.read_text(encoding='utf-8').replace('</head>','<script type="application/ld+json">'+schema_only+'</script></head>'),encoding='utf-8')
            hair=root/'hair-types/index.html';hair.write_text(hair.read_text(encoding='utf-8').replace('data-cross-guides','data-missing-module'),encoding='utf-8')
            review=root/'reviews/index.html'
            from bs4 import BeautifulSoup
            review_tree=BeautifulSoup(review.read_text(encoding='utf-8'),'html.parser');review_tree.select_one('[data-topic-directory]').decompose();review_tree.select_one('[data-final-faq]').extract()
            review.write_text(str(review_tree),encoding='utf-8')
            source=pathlib.Path(tmp)/'source.mdx';source.write_text('  q: "Is Dyson a trustworthy brand?"',encoding='utf-8');plan['pages'][route]['source']=str(source)
            pp=pathlib.Path(tmp)/'plan.json';pp.write_text(json.dumps(plan),encoding='utf-8')
            result=audit(root,cfg,pp);rules={e['rule'] for e in result['hard_failures']}
            self.assertIn('h2-independent-topic-coverage',rules)
            self.assertIn('cross-type-guides',rules)
            self.assertIn('required-module',rules)
            self.assertIn('required-heading-count',rules)
            self.assertIn('final-faq-position',rules)
            rejected=[e['detail'] for e in result['hard_failures'] if e['rule']=='brand-reputation-faq']
            self.assertIn('Is Laifen a reliable brand?',rejected);self.assertIn('Is Dyson a trustworthy brand?',rejected)
            self.assertEqual(result['manual_checks']['mobile']['status'],'not_tested')

    def test_missing_manual_file_rejected_even_with_current_artifact(self):
        from seo_quality import digest_tree
        with tempfile.TemporaryDirectory() as tmp:
            config=json.loads((ROOT/'quality.config.json').read_text(encoding='utf-8'))
            config['manual_checks']['desktop']={'status':'passed','artifact_sha256':digest_tree(ROOT/'site/dist'),'evidence':'absent-evidence.json'}
            cfg=pathlib.Path(tmp)/'quality.json';cfg.write_text(json.dumps(config),encoding='utf-8')
            result=audit(ROOT/'site/dist',cfg)
            self.assertTrue(any(e['rule']=='manual-evidence-binding' for e in result['hard_failures']))

    def test_faq_order_and_missing_research_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=pathlib.Path(tmp)/'dist';shutil.copytree(ROOT/'site/dist',root)
            from bs4 import BeautifulSoup
            p=root/'reviews/laifen/index.html';soup=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser');soup.select_one('main').insert(0,soup.select_one('[data-final-faq]').extract());p.write_text(str(soup),encoding='utf-8')
            config=json.loads((ROOT/'quality.config.json').read_text(encoding='utf-8'));config['faq_research']='missing-research.json'
            cfg=pathlib.Path(tmp)/'quality.json';cfg.write_text(json.dumps(config),encoding='utf-8')
            result=audit(root,cfg);rules={e['rule'] for e in result['hard_failures']}
            self.assertIn('final-faq-position',rules);self.assertIn('faq-research-binding',rules)

    def test_unpublished_drafts_and_answer_only_framing_are_scanned(self):
        with tempfile.TemporaryDirectory() as tmp:
            drafts=pathlib.Path(tmp)
            (drafts/'pending.mdx').write_text('---\ndraft: true\nfaq:\n  - q: "Can I trust Laifen?"\n    a: "A trustworthy brand."\n---\n',encoding='utf-8')
            result=audit(draft_root=drafts)
            rules={e['rule'] for e in result['hard_failures']}
            self.assertIn('brand-reputation-source-faq',rules)
            self.assertIn('brand-reputation-source-answer',rules)

if __name__=='__main__':unittest.main()
