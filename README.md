# UFRJway — fonte da página do projeto

Este ramo (`site-src`) guarda o código-fonte da página pública do UFRJway, servida em
<https://lkzppm.github.io/UFRJway/> a partir do ramo `gh-pages`. O conteúdo do projeto (especificação,
documentação e trabalhos de EEL873) fica no ramo `main`; aqui só existe a página.

A página é a entrega do trabalho "Divulgue o seu projeto + Pirâmide do Valor" (EEL873, Prof. Geraldo
Xexéo, UFRJ, 2026/2): mostra a proposta inicial informal e a análise de valor pelas pirâmides B2C e B2B
da Bain & Company.

Grupo P: Julio Cesar Menescal, Eduardo Martins e Lucas Pereira Pacheco de Medeiros.

## Como está organizado

| Caminho | O que é |
|---|---|
| `site/src/pages/index.astro` | A página (uma só), montada a partir dos componentes. |
| `site/src/components/` | Uma seção por componente: hero, problema, como funciona, contribuição, segurança, proposta, valor, equipe, rodapé. |
| `site/src/data/conteudo.json` | Proposta inicial e análise de valor, extraídas do `main`. Arquivo gerado: não edite à mão. |
| `site/src/data/valor.ts` | Catálogo dos 30 elementos B2C e dos 40 B2B, que a página cruza com a análise. |
| `site/src/data/site.ts` | Links (repositório, trabalhos, planilha), equipe e fontes dos dados. |
| `site/src/styles/` | Tokens de cor e tipografia (claro e escuro) e os estilos das seções. |
| `site/src/scripts/main.ts` | Enfeite progressivo. A página se lê inteira sem JavaScript. |
| `site/scripts/sync-content.mjs` | Regera o `conteudo.json` a partir de um checkout do `main`. |
| `site/scripts/publish.sh` | Gera o build, confere e publica no `gh-pages`. |

## Rodar

Precisa de Node 22.23.4 ou mais novo (exigência do Astro 7).

```bash
cd site
npm install
npm run dev        # http://localhost:4321/UFRJway/
npm run build      # gera site/dist
npm run preview    # serve o build
```

## Atualizar o conteúdo

A proposta e as justificativas da análise de valor não são reescritas aqui: vêm de
`eel873/proposta-e-valor/README.md`, no `main`. Depois de mudar aquele arquivo:

```bash
cd site
npm run sync -- /caminho/de/um/checkout/do/main
```

O build falha se a análise citar um elemento que não existe no catálogo da pirâmide.

## Publicar

```bash
cd site
./scripts/publish.sh          # build + conferências + commit local no gh-pages
./scripts/publish.sh --push   # o mesmo, e envia o gh-pages
```

O `gh-pages` recebe só o conteúdo de `site/dist` (com `.nojekyll`), sempre como um commit novo.

## Regras da página

- O produto se chama UFRJway. Identidade visual: `docs/brand/` e `docs/design-system.md`, no `main`.
- Todo dado tem fonte na `spec/` (as fontes aparecem numeradas no rodapé). O que é hipótese aparece
  marcado como hipótese.
- Sem cookies, rastreadores ou analytics, e sem nenhum recurso carregado de fora.
- Fontes tipográficas Plus Jakarta Sans e Montserrat, embutidas sob a SIL Open Font License 1.1
  (textos em `site/public/licencas/`).
- As telas do app usam dados fictícios de demonstração.
