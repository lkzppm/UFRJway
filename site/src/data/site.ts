/** Endereços e dados fixos da página. Tudo o que é link para a entrega aponta para o branch main. */
export const REPO = 'https://github.com/lkzppm/UFRJway';
export const BLOB = REPO + '/blob/main/';
export const PAGE = 'https://lkzppm.github.io/UFRJway/';
export const PLANILHA = 'https://docs.google.com/spreadsheets/d/1NDd0B9fVvSE6UUclrC3XMlhVfflat7feG0TLdciXcMk/edit';
export const PDF_PROPOSTA = BLOB + 'eel873/proposta-e-valor/proposta-inicial-grupo-p.pdf';

export const SECOES = [
  { id: 'problema', label: 'Problema' },
  { id: 'como-funciona', label: 'Como funciona' },
  { id: 'seguranca', label: 'Segurança' },
  { id: 'proposta', label: 'Proposta' },
  { id: 'valor', label: 'Valor' },
  { id: 'equipe', label: 'Equipe' },
] as const;

export const SPEC = {
  problema: BLOB + 'spec/01-problem-and-context.md',
  produto: BLOB + 'spec/04-product-spec.md',
  legal: BLOB + 'spec/05-legal-safety-privacy.md',
  negocio: BLOB + 'spec/14-business-model.md',
  indice: BLOB + 'spec/README.md',
};

/** Os trabalhos da disciplina, na ordem do Moodle (a mesma do índice em eel873/README.md). */
export const TRABALHOS = [
  {
    n: 1,
    titulo: 'Descrição informal do projeto',
    resumo: 'A proposta inicial informal do UFRJway, entregue em 25/08/2026.',
    href: BLOB + 'eel873/descricao-informal/README.md',
  },
  {
    n: 2,
    titulo: 'Partes interessadas',
    resumo: 'Planilha com as 17 partes interessadas: necessidades, motivações, poder, influência e engajamento.',
    href: BLOB + 'eel873/partes-interessadas/README.md',
  },
  {
    n: 3,
    titulo: 'Desejos das partes interessadas',
    resumo: 'Os desejos de cada parte interessada, priorizados com MoSCoW.',
    href: BLOB + 'eel873/desejos-moscow/README.md',
  },
  {
    n: 4,
    titulo: 'Divulgue o seu projeto + Pirâmide do Valor',
    resumo: 'Proposta inicial e análise de valor B2C e B2B, a origem desta página.',
    href: BLOB + 'eel873/proposta-e-valor/README.md',
  },
  {
    n: 5,
    titulo: 'Histórias do usuário',
    resumo: 'Histórias escritas a partir dos desejos, com a planilha de partes interessadas.',
    href: BLOB + 'eel873/historias-do-usuario/README.md',
  },
  {
    n: 6,
    titulo: 'Casos de uso',
    resumo: 'Diagrama de casos de uso e três descrições completas.',
    href: BLOB + 'eel873/casos-de-uso/README.md',
  },
  {
    n: 7,
    titulo: 'Gestão de projeto',
    resumo: 'Plano de gerenciamento: escopo, EAP, diagrama de rede, cronograma de linha de base, recursos e BAC.',
    href: BLOB + 'eel873/gestao-de-projeto/README.md',
  },
] as const;

export const RELATORIO_FINAL = {
  titulo: 'Relatório final',
  resumo: 'Resumo consolidado de todos os trabalhos do projeto, em PDF.',
  href: BLOB + 'eel873/EEL873_2026-2_Relatorio-Final-UFRJway.pdf',
} as const;

/** Autoria (Grupo P). O caso de uso é o que cada um descreveu no trabalho 6. */
export const EQUIPE = [
  {
    nome: 'Julio Cesar Menescal',
    iniciais: 'JM',
    uc: 'UC-09 Solicitar vaga em carona',
    href: BLOB + 'eel873/casos-de-uso/UC-09_Solicitar-Vaga-Em-Carona.md',
  },
  {
    nome: 'Eduardo Martins',
    iniciais: 'EM',
    uc: 'UC-13 Realizar carona',
    href: BLOB + 'eel873/casos-de-uso/UC-13_Realizar-Carona.md',
  },
  {
    nome: 'Lucas Pereira Pacheco de Medeiros',
    iniciais: 'LP',
    uc: 'UC-06 Oferecer carona',
    href: BLOB + 'eel873/casos-de-uso/UC-06_Oferecer-Carona.md',
  },
] as const;

/** Fontes numeradas dos dados citados na página. */
export const FONTES = [
  {
    id: 'spec01',
    label: 'Especificação do UFRJway, 01 — Problema e contexto (§1, §4 e §5), que reúne os dados e as fontes originais.',
    href: SPEC.problema,
  },
  {
    id: 'eneds',
    label:
      'Rocha, Meyer, Balassiano e Balassiano. Artigo sobre o Caronaê no ENEDS 2016: pesquisa com 701 pessoas da comunidade UFRJ e dados do Plano Diretor UFRJ 2020.',
    href: 'https://anais.eneds.org.br/index.php/eneds/article/download/419/379/722',
  },
  {
    id: 'spec04',
    label: 'Especificação do UFRJway, 04 — Produto (princípios, personas, escopo do MVP e fluxos).',
    href: SPEC.produto,
  },
  {
    id: 'spec05',
    label: 'Especificação do UFRJway, 05 — Requisitos legais, segurança e privacidade.',
    href: SPEC.legal,
  },
] as const;

export const fonte = (id: (typeof FONTES)[number]['id']) => FONTES.findIndex((f) => f.id === id) + 1;

export const REFERENCIAS = [
  {
    texto: 'ALMQUIST, Eric; SENIOR, John; BLOCH, Nicolas. The Elements of Value. Harvard Business Review, set. 2016.',
    href: 'https://hbr.org/2016/09/the-elements-of-value',
  },
  {
    texto: 'ALMQUIST, Eric; CLEGHORN, Jamie; SHERER, Lori. The B2B Elements of Value. Harvard Business Review, mar. 2018.',
    href: 'https://hbr.org/2018/03/the-b2b-elements-of-value',
  },
  {
    texto:
      'XEXÉO, Geraldo. Valor em Marketing (deck 10). EEL873 — Engenharia de Software, UFRJ, 2026/2. Slides 9 e 12 (conceito de valor), 14–16 (B2C), 19–21 (B2B) e 25 (revisão).',
    href: null,
  },
  {
    texto: 'GRUPO P. Descrição – Software para Caronas Universitárias (proposta inicial informal). EEL873, 25 ago. 2026.',
    href: PDF_PROPOSTA,
  },
] as const;
