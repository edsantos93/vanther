from pathlib import Path
from urllib.request import urlopen, Request
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from PIL import Image, ImageOps
from fontTools.ttLib import TTFont
import json, os

os.environ.pop('SSLKEYLOGFILE', None)
ROOT = Path(__file__).resolve().parents[1]
assets = ROOT/'dist/assets'
sources = {
 'logo.png':'https://www.vanther.com.br/imagens/logo.png',
 'extintor.png':'https://www.vanther.com.br/imagens/extintor-index.png',
 'extintores.jpg':'https://www.vanther.com.br/imagens/extintores.jpg',
 'servicos.png':'https://www.vanther.com.br/imagens/servicos.png',
 'bradesco.png':'https://www.vanther.com.br/imagens/clientes/bradesco.png',
 'boticario.png':'https://www.vanther.com.br/imagens/clientes/boticario.png',
 'cpad.png':'https://www.vanther.com.br/imagens/clientes/cpad.png',
 'marinha.png':'https://www.vanther.com.br/imagens/clientes/marinha.png',
 'office.jpg':'https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1200&q=85',
 'building.jpg':'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=85',
}
def download(item):
 name, url=item
 data=urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=35).read()
 im=ImageOps.exif_transpose(Image.open(BytesIO(data)))
 im.thumbnail((1600,1600),Image.Resampling.LANCZOS)
 target=Path(name).stem+'.webp'
 im.save(assets/target,'WEBP',quality=88,method=6)
 return {'path':'assets/'+target,'source':url,'width':im.width,'height':im.height,'bytes':(assets/target).stat().st_size}
with ThreadPoolExecutor(max_workers=4) as pool:
 records=list(pool.map(download,sources.items()))
for page in ['index.html','a-empresa.html','servicos.html','projetos.html','clientes.html','contato.html']:
 data=urlopen('https://www.vanther.com.br/'+page,timeout=30).read()
 (ROOT/'research'/page).write_bytes(data)
font_url='https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/Manrope%5Bwght%5D.ttf'
font=TTFont(BytesIO(urlopen(font_url,timeout=30).read()));font.flavor='woff2';font.save(assets/'manrope.woff2')
(assets/'manrope-OFL.txt').write_bytes(urlopen('https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/OFL.txt',timeout=30).read())
records.append({'path':'assets/manrope.woff2','source':font_url,'license':'assets/manrope-OFL.txt'})
(ROOT/'asset-sources.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,ensure_ascii=False,indent=2))
