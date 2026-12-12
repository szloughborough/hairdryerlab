import { getCollection } from 'astro:content';
import { COLLECTION_PREFIX } from '../data/site';
export async function GET() {
  const pages=[];
  for (const name of ['best','review','compare','for','learn','ca'] as const) {
    for (const entry of await getCollection(name)) {
      if(entry.data.draft) continue;
      const route=entry.data.route ?? `${COLLECTION_PREFIX[name]}${entry.data.slug}`;
      pages.push({title:entry.data.h1,description:entry.data.description,url:`/${route.replace(/^\/+|\/+$/g,'')}/`});
    }
  }
  return new Response(JSON.stringify(pages),{headers:{'Content-Type':'application/json; charset=utf-8'}});
}
