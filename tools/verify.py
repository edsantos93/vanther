from pathlib import Path
from collections import Counter
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import json, re
root=Path(__file__).resolve().parents[1]/'dist'
soup=BeautifulSoup((root/'index.html').read_text(encoding='utf-8'),'html.parser')
errors=[]
if len(soup.select('h1'))!=1:errors.append('Expected one H1')
for name in ['robots','googlebot']:
 if 'noindex' not in soup.find('meta',attrs={'name':name})['content']:errors.append('Missing noindex')
ids=Counter(tag['id'] for tag in soup.select('[id]'))
errors.extend('Duplicate ID: '+key for key,n in ids.items() if n>1)
for tag in soup.select('a[href],use[href],img[src],script[src],link[href]'):
 url=tag.get('href',tag.get('src',''))
 if url.startswith('#'):
  if not soup.find(id=url[1:]):errors.append('Missing anchor: '+url)
 elif not urlparse(url).scheme:
  if not (root/url.split('?')[0]).is_file():errors.append('Missing asset: '+url)
for tag in soup.select('[aria-controls]'):
 if not soup.find(id=tag['aria-controls']):errors.append('Missing controlled element')
for tag in soup.select('script[type="application/ld+json"]'):json.loads(tag.string)
options={o.get_text(strip=True) for o in soup.select('#contact-service option')}
errors.extend('Invalid service choice' for b in soup.select('[data-service]') if b['data-service'] not in options)
for sheet in root.glob('*.css'):
 for url in re.findall(r'url\([\'\"]?([^\)\'\"]+)',sheet.read_text(encoding='utf-8')):
  if not url.startswith('data:') and not (root/url).is_file():errors.append('Missing CSS asset: '+url)
for tag in soup.select('[srcset]'):
 for candidate in tag['srcset'].split(','):
  if not (root/candidate.strip().split()[0]).is_file():errors.append('Missing responsive image: '+candidate)
for svg in soup.select('svg:not(.icon-library)'):
 if not svg.has_attr('data-lucide'):errors.append('Icon outside Lucide library')
for symbol in soup.select('.icon-library symbol'):
 original=BeautifulSoup((root/'assets/lucide'/(symbol['data-lucide']+'.svg')).read_text(encoding='utf-8'),'html.parser').svg
 children=lambda tag:[str(child) for child in tag.children if getattr(child,'name',None)]
 if children(symbol)!=children(original):errors.append('Icon geometry differs from official Lucide: '+symbol['id'])
print(json.dumps({'pages':len(list(root.glob('*.html'))),'h1':soup.h1.get_text(' ',strip=True),'noindex':True,'lucide_instances':len(soup.select('svg[data-lucide]')),'errors':errors},ensure_ascii=True,indent=2))
if errors:raise SystemExit(1)
