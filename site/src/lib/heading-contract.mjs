import {parseFragment,serialize} from 'parse5';
import headingPlans from '../data/heading-plan.json';

const text=node=>node.nodeName==='#text'?node.value:(node.childNodes??[]).map(text).join('');
const normal=value=>value.replace(/\s+/g,' ').trim();
const attr=(node,name)=>node.attrs?.find(a=>a.name===name)?.value;
const set=(node,name,value)=>{node.attrs??=[];const found=node.attrs.find(a=>a.name===name);if(found)found.value=value;else node.attrs.push({name,value});};
export const getHeadingPlan=route=>headingPlans.pages[route];

/** Public headings are generated from the approved plan, with old IDs retained. */
export function applyHeadingPlan(html,route){
  const plan=getHeadingPlan(route);if(!plan)throw new Error(`Missing heading plan: ${route}`);
  const tree=parseFragment(html);
  const replaceText=(node,value)=>{const anchor=node.childNodes?.find(c=>c.tagName==='a'&&attr(c,'href')?.startsWith('#'));const owner=anchor??node;owner.childNodes=[{nodeName:'#text',value,parentNode:owner}];};
  const walk=node=>{
    if(node.tagName==='h1'){replaceText(node,plan.h1);set(node,'data-heading-key','page_title');}
    if(node.tagName==='h2'){
      const existing=attr(node,'data-heading-key');const id=attr(node,'id');
      const section=plan.sections.find(s=>(id&&(s.original_id===id||s.rendered_source_id===id))||(!s.original_id&&s.current_text===normal(text(node))));
      const key=existing??section?.key;
      if(!key)throw new Error(`Unplanned H2 on ${route}: ${normal(text(node))}`);
      const title=plan.h2[key]??section?.title;
      if(!title)throw new Error(`Missing public heading for ${route}:${key}`);
      set(node,'data-heading-key',key);
      if(section?.original_id&&id!==section.original_id){set(node,'id',section.original_id);for(const child of node.childNodes??[])if(child.tagName==='a'&&attr(child,'href')?.startsWith('#'))set(child,'href','#'+section.original_id);}
      if(section?.action==='demote_to_label'){node.tagName='p';node.nodeName='p';set(node,'data-heading-role','label');set(node,'class',`${attr(node,'class')??''} heading-label`.trim());}
      else if(section?.action==='demote_to_h3'){node.tagName='h3';node.nodeName='h3';}
      replaceText(node,title);
    }
    for(const child of node.childNodes??[])walk(child);
  };
  walk(tree);return serialize(tree).trim();
}
