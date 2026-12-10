# Vanther — proposta de nova home

Home responsiva com identidade vermelha e azul da Vanther, H1 sobre sistemas contra incêndio no Rio de Janeiro, serviços, públicos, apresentação institucional, referências de portfólio, FAQ e contato.

## Executar

Python 3 e Node.js:

```sh
npm start
# http://127.0.0.1:4180/
npm run check
```

HTML, CSS e JavaScript sem framework. Arquivos publicáveis em `dist/`. Somente a home faz parte desta proposta; a navegação usa seções da página.

## Conteúdo e privacidade

Marca, cores, serviços e contatos consultados no site oficial https://www.vanther.com.br/ em 10/12/2026. Os logotipos de clientes são referências do portfólio institucional publicado, sem afirmar relacionamento atual. Não foram criados depoimentos, anos de experiência, números de atendimentos, garantias de aprovação ou certificações.

Os formulários preparam uma mensagem para o celular comercial público (21) 99547-6028 no WhatsApp. A pessoa revisa e envia a mensagem no aplicativo. Não há backend, coleta em servidor, analytics ou cookies de rastreamento. O recebimento real deve ser homologado com a empresa antes da implantação definitiva.

Todas as páginas da proposta (apenas `index.html`) usam `noindex,nofollow,noarchive` em robots e googlebot. O domínio oficial não foi alterado.

## Imagens e fontes

Proveniência original registrada em `asset-sources.json`; a revisão editorial e os arquivos de maior resolução estão em `redesign-sources.json`. Logo e referências de clientes vêm do site institucional. Fotografias do Unsplash são ilustrativas, não representam obras da Vanther. A abertura usa arquitetura em grande escala e detalhe de segurança de Jakub Żerdzicki. Imagens responsivas, de até 2.400 px, hospedadas localmente. Manrope e Barlow Condensed têm licenças OFL em `dist/assets/`.

Todos os ícones de interface são oficiais da biblioteca `lucide-static` 1.89.0, incluindo menu, fechamento, FAQ e seletores. SVGs originais, manifesto e licença ISC estão em `dist/assets/lucide/`. `tools/redesign_home.py` compila os símbolos usados na página; `tools/verify.py` confere a geometria contra os arquivos oficiais, as imagens responsivas, links e noindex. Não é necessário baixar a biblioteca inteira no navegador.

## GitHub Pages

Repositório solicitado: `edsantos93/vanther`. Publicação pela raiz de `gh-pages`, extraída de `dist/` com `git subtree split --prefix=dist`. A branch `main` mantém o código e as fontes.

Antes da produção: validar direitos de marca e imagens, conteúdo, dados comerciais, escopo de serviços, atendimento pelo WhatsApp e integração desejada. Remover noindex somente após autorização.
