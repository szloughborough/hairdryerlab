import {parseFragment, serialize} from 'parse5';

const text = node => node.nodeName === '#text' ? node.value : (node.childNodes ?? []).map(text).join('');
const clean = value => value.replace(/\s+/g, ' ').trim();

/** Derive machine-readable answers from the SAME rendered nodes readers receive. */
export function prepareArticleContent(html, moveIntro = false, moveFaq = false) {
  const tree = parseFragment(html);
  const faq = [];
  let inFaq = false, current;
  for (const node of tree.childNodes) {
    if (node.tagName === 'h2') {
      inFaq = /\bfaq\b|frequently asked questions/i.test(text(node));
      current = undefined;
      continue;
    }
    if (!inFaq || node.tagName !== 'p') continue;
    const first = node.childNodes?.find(child => child.nodeName !== '#text' || child.value.trim());
    if (first?.tagName === 'strong' && /\?\s*$/.test(text(first))) {
      const q = clean(text(first));
      current = {q, a: clean(text(node).slice(text(first).length))};
      faq.push(current);
    } else if (current) {
      current.a = clean(`${current.a} ${text(node)}`);
    }
  }
  const intro = [];
  const faqNodes = [];
  if (moveFaq) {
    let active = false;
    for (const node of tree.childNodes) {
      if (node.tagName === 'h2') active = /\bfaq\b|frequently asked questions/i.test(text(node));
      if (active && node.tagName !== 'hr') faqNodes.push(node);
    }
    tree.childNodes = tree.childNodes.filter(node => !faqNodes.includes(node));
    let previous;
    tree.childNodes = tree.childNodes.filter(node => {
      if (node.nodeName === '#text' && !node.value.trim()) return true;
      if (node.tagName === 'hr' && previous?.tagName === 'hr') return false;
      previous = node;
      return true;
    });
  }
  if (moveIntro) {
    for (const node of tree.childNodes) {
      if (/^h[1-6]$/.test(node.tagName ?? '') || node.tagName === 'hr') break;
      if (node.tagName === 'p') intro.push(node);
    }
    tree.childNodes = tree.childNodes.filter(node => !intro.includes(node));
  }
  return {
    html: serialize(tree).trim(),
    introHtml: serialize({...tree, childNodes: intro}).trim(),
    faqHtml: serialize({...tree, childNodes: faqNodes}).trim(),
    faq: faq.filter(item => item.a),
  };
}
