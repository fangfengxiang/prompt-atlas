from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
required={'category','id','title','english','kind','tags','source','status','source_type','checked','prompt_origin'}
items=[];ids=set();cats=['guides','museum','library','patterns','research','experiments']
for path in sorted((root/'content').glob('*/*.md')):
 text=path.read_text(encoding='utf-8');_,meta,body=text.split('---\n',2);r=json.loads(meta)
 assert required<=r.keys(),path
 assert r['id'] not in ids and r['id']==path.stem and r['category']==path.parent.name and r['category'] in cats,path
 assert r['source'].startswith('https://') and r['tags'] and body.strip(),path
 if 'prompt_en' in r:
  assert r.get('prompt_zh') and r.get('collection') and r.get('hook') and r.get('why'),path
  if r.get('bilingual_kind')=='author_submission':
   assert r.get('author') and r.get('original_lang') in ('zh','en') and r.get('rights_note') and r.get('source_label'),path
  else:
   assert r.get('bilingual_kind')=='adaptation' or (r.get('source_blob') and r.get('license')),path
 ids.add(r['id']); m=re.search(r'\n## 可复制示例（本站原创改写）\n```text\n(.*?)\n```\s*$',body,re.S)
 r['prompt']=m.group(1) if m else '';r['body']=(body[:m.start()] if m else body).strip();items.append(r)
assert set(cats)=={x['category'] for x in items}
items.sort(key=lambda r:(cats.index(r['category']),r['id']))
html=(root/'site/index.html').read_text(encoding='utf-8');assert html.count('__DATA__')==1
out=root/'docs';out.mkdir(exist_ok=True);(out/'index.html').write_text(html.replace('__DATA__',json.dumps(items,ensure_ascii=False).replace('<','\\u003c')),encoding='utf-8');(out/'.nojekyll').touch();print(f'Validated and generated {len(items)} entries in docs/index.html')
