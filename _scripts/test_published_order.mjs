import assert from 'node:assert/strict';
import {sortPublishedItems} from '../site/src/lib/published-order.mjs';
const order=['/reviews/','/guides/'];
const a=[{url:'/new-z/'},{url:'/guides/'},{url:'/new-a/'},{url:'/reviews/'}];
const expected=['/reviews/','/guides/','/new-a/','/new-z/'];
assert.deepEqual(sortPublishedItems(a,order,x=>x.url).map(x=>x.url),expected);
assert.deepEqual(sortPublishedItems([...a].reverse(),order,x=>x.url).map(x=>x.url),expected);
assert.equal(a[0].url,'/new-z/');
console.log('Published order is stable across reversed loader traversal; unknown approved additions sort deterministically.');
