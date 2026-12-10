const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
function closeMenu() {
  menu.setAttribute('aria-expanded', 'false');
  menu.querySelector('.sr-only').textContent = 'Abrir menu';
  nav.classList.remove('open');
}
menu.addEventListener('click', () => {
  const open = menu.getAttribute('aria-expanded') !== 'true';
  menu.setAttribute('aria-expanded', String(open));
  menu.querySelector('.sr-only').textContent = open ? 'Fechar menu' : 'Abrir menu';
  nav.classList.toggle('open', open);
});
nav.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); }
});

const form = document.querySelector('#contact-form');
document.querySelectorAll('[data-service]').forEach(button => button.addEventListener('click', () => {
  form.elements.servico.value = button.dataset.service;
  if (button.dataset.environment) form.elements.ambiente.value = button.dataset.environment;
  document.querySelector('#contato').scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
  form.elements.servico.focus({ preventScroll: true });
}));
form.addEventListener('submit', event => {
  event.preventDefault();
  const data = new FormData(form);
  const note = String(data.get('mensagem') || '').trim();
  const text = `Olá, Vanther! Gostaria de conversar sobre ${data.get('servico')}. Imóvel: ${data.get('ambiente')}.${note ? ' Minha necessidade: ' + note : ''}`;
  window.open(`https://wa.me/5521995476028?text=${encodeURIComponent(text)}`, '_blank', 'noopener,noreferrer');
});

const environments = {
  condominio: { title: 'Mais cuidado com a vida em comum.', text: 'Orientação para síndicos e administradoras sobre os sistemas das áreas comuns, os projetos e as necessidades de manutenção.', items: ['Edificações residenciais e comerciais', 'Projetos, equipamentos e acompanhamento'], label: 'Falar sobre meu condomínio', value: 'Condomínio', image: 'architecture-1440.webp', srcset: 'architecture-800.webp 800w, architecture-1440.webp 1440w, architecture-2400.webp 2400w', alt: 'Edificações com arquitetura contemporânea, fotografia ilustrativa' },
  empresa: { title: 'Proteção que faz parte da operação.', text: 'Projetos e sistemas de prevenção de incêndio que consideram a atividade do negócio, a estrutura do imóvel e a circulação de pessoas.', items: ['Comércios, escritórios e estabelecimentos', 'Instalação, manutenção e regularização'], label: 'Falar sobre minha empresa', value: 'Empresa ou comércio', image: 'workplace-1800.webp', srcset: 'workplace-900.webp 900w, workplace-1800.webp 1800w', alt: 'Escritório com espaços de trabalho e iluminação natural, fotografia ilustrativa' },
  industria: { title: 'Atenção às particularidades de cada risco.', text: 'Avaliação das necessidades da edificação industrial para orientar projetos, instalação e manutenção dos sistemas contra incêndio.', items: ['Estrutura e atividade avaliadas em conjunto', 'Soluções definidas a partir do contexto técnico'], label: 'Falar sobre minha indústria', value: 'Indústria', image: 'safety-detail-1800.webp', srcset: 'safety-detail-900.webp 900w, safety-detail-1800.webp 1800w', alt: 'Equipamento de combate a incêndio e sinalização de segurança, fotografia ilustrativa' }
};
const tabs = [...document.querySelectorAll('[role=tab]')];
const panel = document.querySelector('#environment-panel');
function selectEnvironment(tab) {
  const choice = environments[tab.dataset.environment];
  tabs.forEach(item => { item.setAttribute('aria-selected', String(item === tab)); item.tabIndex = item === tab ? 0 : -1; });
  panel.setAttribute('aria-labelledby', tab.id);
  panel.querySelector('h3').textContent = choice.title;
  panel.querySelector('p').textContent = choice.text;
  panel.querySelectorAll('li').forEach((item, index) => { item.lastChild.textContent = choice.items[index]; });
  const button = panel.querySelector('button');
  button.textContent = choice.label;
  button.dataset.environment = choice.value;
  const image = document.querySelector('#environment-image');
  image.srcset = choice.srcset.split(', ').map(part => 'assets/' + part).join(', ');
  image.src = 'assets/' + choice.image;
  image.alt = choice.alt;
}
tabs.forEach((tab, index) => {
  tab.addEventListener('click', () => selectEnvironment(tab));
  tab.addEventListener('keydown', event => {
    let next;
    if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
    if (event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = tabs.length - 1;
    if (next !== undefined) { event.preventDefault(); selectEnvironment(tabs[next]); tabs[next].focus(); }
  });
});

const privacy = document.querySelector('#privacy-dialog');
const privacyOpener = document.querySelector('[data-privacy]');
privacyOpener.addEventListener('click', () => privacy.showModal());
privacy.querySelector('.dialog-close').addEventListener('click', () => privacy.close());
privacy.addEventListener('close', () => privacyOpener.focus());
privacy.addEventListener('click', event => {
  if (event.target !== privacy) return;
  const bounds = privacy.getBoundingClientRect();
  if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) privacy.close();
});
