"""Apply the editorial opening and compile genuine Lucide symbols into the HTML."""
from pathlib import Path
from bs4 import BeautifulSoup
import json
root=Path(__file__).resolve().parents[1];dist=root/'dist'
page=dist/'index.html';soup=BeautifulSoup(page.read_text(encoding='utf-8'),'html.parser')
mapping={'i-shield':'shield-check','i-plan':'file-check','i-install':'network','i-tool':'wrench','i-ext':'fire-extinguisher','i-chat':'messages-square','i-phone':'phone','i-check':'check','i-mail':'mail','i-building':'building-2','i-menu':'menu','i-close':'x','i-plus':'plus','i-minus':'minus','i-ruler':'ruler','i-scan':'scan-line','i-layers':'layers','i-flame':'flame','i-compass':'compass'}
symbols=[]
for key,name in mapping.items():
 source=BeautifulSoup((dist/'assets/lucide'/(name+'.svg')).read_text(encoding='utf-8'),'html.parser').svg
 symbols.append(f'<symbol id="{key}" viewBox="0 0 24 24" data-lucide="{name}">'+''.join(str(child) for child in source.children)+'</symbol>')
library=BeautifulSoup('<svg class="icon-library" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" data-library="lucide-static@1.89.0"><defs>'+''.join(symbols)+'</defs></svg>','html.parser').svg
soup.select_one('.icon-library').replace_with(library)
def icon(key,cls='icon'):
 return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><use href="#{key}"/></svg>'
hero=f'''<section class="concept-hero" id="inicio" aria-labelledby="hero-title">
 <picture class="hero-architecture"><source media="(max-width:600px)" srcset="assets/architecture-800.webp 800w, assets/architecture-1440.webp 1440w" sizes="100vw"><img src="assets/architecture-2400.webp" srcset="assets/architecture-1440.webp 1440w, assets/architecture-2400.webp 2400w" sizes="100vw" width="2400" height="1600" alt="Arquitetura de edifícios vista de baixo, fotografia ilustrativa" fetchpriority="high"></picture>
 <div class="hero-shade" aria-hidden="true"></div>
 <div class="shell concept-inner">
  <div class="concept-copy"><p class="concept-kicker">{icon('i-compass')}Engenharia que coloca a vida em primeiro lugar</p>
   <h1 id="hero-title"><span class="headline-row">Sistemas contra<br class="headline-mobile-break"> <span class="fire-word">incêndio</span></span><span class="headline-row"> no<br class="headline-mobile-break"> <span class="hero-city">Rio de Janeiro.</span></span></h1>
   <p class="concept-lead">Grandes estruturas. Pequenos detalhes.<br><strong>O mesmo compromisso com a sua proteção.</strong></p>
   <p class="concept-description">Projetos, instalação e manutenção para cuidar de pessoas, patrimônios e da continuidade de cada rotina.</p>
   <div class="concept-actions"><a class="button button-red" href="#contato">{icon('i-chat')}Planejar a proteção do meu imóvel</a><a class="concept-link" href="#solucoes">Explorar nossas soluções</a></div>
  </div>
  <aside class="hero-detail" aria-label="O cuidado em cada escala"><div class="detail-heading">{icon('i-scan')}<span>Da edificação<br><strong>ao detalhe.</strong></span></div>
   <figure><img src="assets/safety-detail-900.webp" srcset="assets/safety-detail-900.webp 900w, assets/safety-detail-1800.webp 1800w" sizes="(max-width:600px) 150px, 290px" width="1800" height="1201" alt="Detalhe de um extintor com sinalização de segurança" loading="eager"><figcaption>{icon('i-shield')}<span>Proteção não é um detalhe.<br><strong>É o ponto de partida.</strong></span></figcaption></figure>
  </aside>
 </div>
 <div class="shell hero-signature"><span>VANTHER <span>·</span> SISTEMAS CONTRA INCÊNDIO</span><p>Projetar. Proteger. Cuidar.</p></div>
</section>
<div class="shell protection-path" aria-label="Como a Vanther pode ajudar"><div class="path-intro"><span>Um olhar completo</span><strong>para sua proteção.</strong></div>
 <button type="button" data-service="Projetos e regularização">{icon('i-plan')}<span><strong>Projetar</strong><small>Projetos e regularização</small></span></button>
 <button type="button" data-service="Instalação de sistemas">{icon('i-install')}<span><strong>Instalar</strong><small>Sistemas e equipamentos</small></span></button>
 <button type="button" data-service="Manutenção de sistemas">{icon('i-tool')}<span><strong>Cuidar</strong><small>Manutenção e acompanhamento</small></span></button>
</div>'''
old=soup.select_one('#inicio');fragment=BeautifulSoup(hero,'html.parser')
existing=soup.select_one('.protection-path')
if existing:existing.decompose()
old.replace_with(fragment)

toggle=soup.select_one('.menu-toggle')
toggle.clear();toggle.append(BeautifulSoup(icon('i-menu','icon menu-open-icon')+icon('i-close','icon menu-close-icon')+'<span class="sr-only">Abrir menu</span>','html.parser'))
close=soup.select_one('.dialog-close');close.clear();close.append(BeautifulSoup(icon('i-close'),'html.parser'))
for summary in soup.select('.faq-list summary'):
 for old_icon in summary.select('svg'):old_icon.decompose()
 summary.append(BeautifulSoup(icon('i-plus','icon faq-plus')+icon('i-minus','icon faq-minus'),'html.parser'))

for svg in soup.select('svg:not(.icon-library)'):
 use=svg.select_one('use')
 if use:
  svg['viewbox']='0 0 24 24'
  svg['data-lucide']=mapping[use['href'][1:]]

env=soup.select_one('#environment-image')
env['src']='assets/architecture-1440.webp';env['srcset']='assets/architecture-800.webp 800w, assets/architecture-1440.webp 1440w, assets/architecture-2400.webp 2400w';env['sizes']='(max-width:850px) 100vw, 45vw';env['width']='2400';env['height']='1600'
about=soup.select_one('.about-image>img')
about['src']='assets/safety-detail-1800.webp';about['srcset']='assets/safety-detail-900.webp 900w, assets/safety-detail-1800.webp 1800w';about['sizes']='(max-width:600px) 100vw, 45vw';about['width']='1800';about['height']='1201';about['alt']='Extintor instalado junto à sinalização de segurança, fotografia ilustrativa'

for old in soup.select('link[href^="opening.css"]'):old.decompose()
for element in soup.select('link[rel=stylesheet],script[src]'):
 if element.name=='script':element['src']='app.js?v=editorial-20261210'
 else:element['href']='styles.css?v=editorial-20261210'
sheet=soup.new_tag('link',rel='stylesheet',href='opening.css?v=editorial-20261210');soup.head.append(sheet)
if not soup.select_one('link[href="assets/barlow-condensed-600.woff2"]'):
 soup.head.append(soup.new_tag('link',rel='preload',href='assets/barlow-condensed-600.woff2',attrs={'as':'font','type':'font/woff2','crossorigin':''}))
soup.find('meta',property='og:image')['content']='https://edsantos93.github.io/vanther/assets/architecture-2400.webp'
page.write_text(str(soup),encoding='utf-8')
print('Editorial opening compiled with',len(symbols),'official Lucide symbols.')
