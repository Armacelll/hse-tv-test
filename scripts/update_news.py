import json,urllib.request,urllib.parse
from pathlib import Path
from datetime import datetime,timezone
root=Path(__file__).resolve().parents[1]
query='(manufacturing OR industrial) (safety OR sustainability OR technology)'
params=urllib.parse.urlencode({'query':query,'mode':'artlist','maxrecords':'15','timespan':'3d','format':'json','sort':'datedesc'})
req=urllib.request.Request('https://api.gdeltproject.org/api/v2/doc/doc?'+params,headers={'User-Agent':'Mozilla/5.0 (compatible; HSE-Dashboard/1.0)'})
with urllib.request.urlopen(req,timeout=35) as r: data=json.load(r)
items=[]
for item in data.get('articles',[]):
    title=item.get('title','').strip();url=item.get('url','')
    if len(title)>=20 and url.startswith('https://') and len(title)<250:
        items.append({'title':title,'url':url})
    if len(items)>=8:break
if not items:raise ValueError('No valid recent headlines; retain existing file')
(root/'news-data.json').write_text(json.dumps({'updatedAt':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),'articles':items},ensure_ascii=False,indent=2)+'\n')
