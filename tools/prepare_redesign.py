"""Fetch pinned official Lucide assets and responsive, licensed photo derivatives."""
from pathlib import Path
from io import BytesIO
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import tarfile,json,os
os.environ.pop('SSLKEYLOGFILE',None)
root=Path(__file__).resolve().parents[1]
assets=root/'dist/assets'; vendor=assets/'lucide'; vendor.mkdir(exist_ok=True)
version='1.89.0'
icons=['shield-check','file-check','network','wrench','fire-extinguisher','messages-square','phone','check','mail','building-2','menu','x','plus','minus','chevron-down','ruler','scan-line','layers','flame','compass']
url=f'https://registry.npmjs.org/lucide-static/-/lucide-static-{version}.tgz'
with tarfile.open(fileobj=BytesIO(urlopen(url,timeout=35).read()),mode='r:gz') as archive:
 for name in icons:
  data=archive.extractfile('package/icons/'+name+'.svg').read()
  (vendor/(name+'.svg')).write_bytes(data)
 for member in archive.getmembers():
  if member.name.lower() in {'package/license','package/license.txt'}:
   (vendor/'LICENSE.txt').write_bytes(archive.extractfile(member).read())
(vendor/'manifest.json').write_text(json.dumps({'package':'lucide-static','version':version,'source':url,'icons':icons},indent=2)+'\n',encoding='utf-8')
photos={
 'architecture':('photo-1486406146926-c627a92ad1ab',[2400,1440,800]),
 'safety-detail':('photo-1712640379137-6d2532f887a7',[1800,900]),
 'workplace':('photo-1497366754035-f200968a6e72',[1800,900]),
 'fire-cabinet':('photo-1618607779902-5e491bf83477',[1800,900]),
}
jobs=[(name,photo,width) for name,(photo,widths) in photos.items() for width in widths]
def fetch(job):
 name,photo,width=job
 url=f'https://images.unsplash.com/{photo}?auto=format&fit=max&w={width}&q=90'
 image=Image.open(BytesIO(urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()))
 file=assets/f'{name}-{width}.webp';image.save(file,'WEBP',quality=88,method=6)
 return {'path':'assets/'+file.name,'source':url,'width':image.width,'height':image.height,'bytes':file.stat().st_size,'usage':'Fotografia ilustrativa; não representa obra da Vanther'}
with ThreadPoolExecutor(max_workers=4) as pool:records=list(pool.map(fetch,jobs))
(root/'redesign-sources.json').write_text(json.dumps({'lucide':{'version':version,'source':url,'license':'assets/lucide/LICENSE.txt'},'photos':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'icons':len(icons),'photos':records},ensure_ascii=True,indent=2))
