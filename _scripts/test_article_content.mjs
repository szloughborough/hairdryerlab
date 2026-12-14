import assert from 'node:assert/strict';
import {prepareArticleContent} from '../site/src/lib/article-content.mjs';
const source='<p>Original <a href="/guides/">buying advice</a>.</p><h2 id="facts">Facts</h2><p>Preserve the facts.</p><h2>Hair dryer FAQ</h2><p><strong>Does it fit?</strong> Check the manufacturer’s exact model.</p><p><strong>Where to buy?</strong></p><p>Use <a href="https://example.com">this merchant</a>.</p><h2>Verdict</h2><p>Not an FAQ answer.</p>';
const result=prepareArticleContent(source,true);
assert.match(result.introHtml,/Original/);assert.doesNotMatch(result.html,/Original/);
assert.match(result.html,/Preserve the facts/);
assert.deepEqual(result.faq,[{q:'Does it fit?',a:'Check the manufacturer’s exact model.'},{q:'Where to buy?',a:'Use this merchant.'}]);
assert.equal(prepareArticleContent('<p>No questions.</p>').faq.length,0);
console.log('Rendered FAQ identity, paragraph answers, intro relocation and section boundaries pass.');
