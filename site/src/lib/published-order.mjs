/** Preserve the existing editorial order independent of glob/cache traversal. */
export function sortPublishedItems(items, order, key) {
  const ranks = new Map(order.map((url, index) => [url, index]));
  return [...items].sort((a,b) => {
    const left=key(a),right=key(b);
    const delta=(ranks.get(left)??order.length)-(ranks.get(right)??order.length);
    return delta || (left<right?-1:left>right?1:0);
  });
}
