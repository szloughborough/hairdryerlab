export const BUYING_DIMENSIONS = [
  ['Durability & lifespan', /durab|reliab|lifespan|failure|long.term/i],
  ['Safety & heat control', /heat|overheat|temperature|scalp|safety/i],
  ['Airflow & drying speed', /airflow|drying|dry.time|wind.speed/i],
  ['Noise', /noise|quiet|decibel|\bdb\b/i],
  ['Weight & handling', /weight|lightweight|handling|ergonom|\bgrams\b/i],
  ['Attachments & fit', /attachment|diffuser|nozzle|magnetic/i],
  ['Warranty & service', /warranty|service|after.sales|repair/i],
  ['Price & value', /price|value|budget|cost/i],
];

// A content-location inventory, never a substitute for technical product evidence.
export function buyingCoverage(headings) {
  return BUYING_DIMENSIONS.map(([label, pattern]) => {
    const heading = headings.find(h => pattern.test(h.text) && !/faq|frequently/i.test(h.text));
    return {label, href:heading ? `#${heading.slug}` : undefined,
      status:heading ? 'Discussion available' : 'Not separately assessed'};
  });
}
