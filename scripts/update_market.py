import json, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=root/'market-data.json'
try: data=json.loads(p.read_text())
except (OSError,ValueError): data={}
req=urllib.request.Request('https://www.tcmb.gov.tr/kurlar/today.xml',headers={'User-Agent':'HSE-Display/1.0'})
with urllib.request.urlopen(req,timeout=20) as resp: xml=resp.read()
r=ET.fromstring(xml)
for code,key in [('USD','usdTry'),('EUR','eurTry')]:
    row=next((x for x in r.findall('Currency') if x.attrib.get('Kod')==code),None)
    if row is None: raise ValueError('Missing '+code)
    val=float(row.findtext('ForexSelling','0'))
    unit=float(row.findtext('Unit','1'))
    if val<=0 or unit<=0: raise ValueError('Invalid '+code)
    data[key]=round(val/unit,4)
data['tcmbDate']=r.attrib.get('Tarih','Unknown')
data['updatedAt']=datetime.now(timezone.utc).isoformat()
# BIST remains unset until an authorized market-data provider is connected.
data.setdefault('bist100',None)
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
