"""Real published-HTML mutations for the newly approved contracts."""
import json,pathlib,shutil,tempfile,unittest
from bs4 import BeautifulSoup
from published_gate import inspect

class PublishedContracts(unittest.TestCase):
 def test_reject_missing_disclosure_article_and_product_image(self):
  original=pathlib.Path(__file__).resolve().parents[1]/'site/dist'
  with tempfile.TemporaryDirectory() as tmp:
   root=pathlib.Path(tmp)/'dist';shutil.copytree(original,root)
   path=root/'best-hair-dryers/index.html';s=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser')
   s.select_one('[data-commission-disclosure]').decompose()
   # Decorative brand marks are valid only with deliberate empty alt + aria-hidden.
   s.select_one('.brand-logo__mark').attrs.pop('aria-hidden',None)
   for script in s.select('script[type="application/ld+json"]'):
    data=json.loads(script.get_text())
    data['@graph']=[n for n in data['@graph'] if n.get('@type')!='Article']
    for n in data['@graph']:
     if n.get('@type')=='ItemList':n['itemListElement'][0]['item'].pop('image',None)
    script.string=json.dumps(data)
   path.write_text(str(s),encoding='utf-8')
   result,_=inspect(root);rules={e['rule'] for e in result['errors']}
   self.assertTrue({'nearby-disclosure','article-schema','product-image','image-alt'}<=rules,rules)
 def test_reject_station_page_in_guide_directory(self):
  original=pathlib.Path(__file__).resolve().parents[1]/'site/dist'
  with tempfile.TemporaryDirectory() as tmp:
   root=pathlib.Path(tmp)/'dist';shutil.copytree(original,root)
   path=root/'guides/index.html';s=BeautifulSoup(path.read_text(encoding='utf-8'),'html.parser')
   s.select_one('[data-directory-item] a')['href']='/privacy-policy/'
   path.write_text(str(s),encoding='utf-8')
   result,_=inspect(root);self.assertIn('guide-directory',{e['rule'] for e in result['errors']})

if __name__=='__main__':unittest.main()
