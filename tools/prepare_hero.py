import os, json
from pathlib import Path
from io import BytesIO
from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
from PIL import Image
os.environ.pop('SSLKEYLOGFILE',None)
root=Path(__file__).resolve().parents[1]
source='https://unsplash.com/photos/a-red-fire-extinguisher-hanging-on-a-wall-GCmVg5lztwI'
url='https://images.unsplash.com/photo-1712640379137-6d2532f887a7?auto=format&fit=crop&w=1400&q=88'
image=Image.open(BytesIO(urlopen(url,timeout=30).read()))
image.save(root/'dist/assets/fire-safety.webp','WEBP',quality=88)
p=root/'asset-sources.json'; records=json.loads(p.read_text(encoding='utf-8'))
records.append({'path':'assets/fire-safety.webp','source':url,'source_page':source,'photographer':'Jakub Zerdzicki','usage':'Illustrative photo, not an installation by Vanther'})
p.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(image.size)
