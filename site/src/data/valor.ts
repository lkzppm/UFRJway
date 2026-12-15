/**
 * As duas pirâmides da Bain (Elementos do Valor B2C, 30 elementos em 4 níveis; B2B, 40 em 5),
 * cruzadas com a análise do grupo (conteudo.json, extraído de eel873/proposta-e-valor/README.md).
 * Os nomes em português dos elementos analisados e os dos níveis "Muda a vida" e "Impacto social"
 * vêm da entrega (deck 10, slide 16); os demais são tradução nossa.
 */
import conteudo from './conteudo.json';

export type Estado = 'on' | 'no' | 'off';
export interface Elemento {
  key: string;
  pt: string;
  en: string;
  estado: Estado;
  /** id do cartão de justificativa na página (só para 'on' e 'no'). */
  id?: string;
  why?: string;
  feat?: string;
  hipotese?: boolean;
}
export interface Nivel {
  id: string;
  nome: string;
  en: string;
  elementos: Elemento[];
  entregues: number;
}
export interface Piramide {
  id: 'passageiro' | 'motorista' | 'b2b';
  rotulo: string;
  tipo: 'B2C' | 'B2B';
  /** Do topo para a base. */
  niveis: Nivel[];
  nao: Elemento[];
  total: number;
  entregues: number;
}

const slug = (s: string) =>
  s
    .toLowerCase()
    .normalize('NFD')
    .replace(/\p{M}/gu, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-|-$/g, '');
const e = (en: string, pt: string) => ({ key: slug(en), en, pt });
type Base = ReturnType<typeof e>;
interface NivelBase {
  id: string;
  nome: string;
  en: string;
  elementos: Base[];
}

/** B2C, do topo para a base. */
const B2C: NivelBase[] = [
  { id: 'impacto-social', nome: 'Impacto social', en: 'Social impact', elementos: [e('Self-transcendence', 'Autotranscendência')] },
  {
    id: 'muda-a-vida',
    nome: 'Muda a vida',
    en: 'Life changing',
    elementos: [
      e('Provides hope', 'Esperança'),
      e('Self-actualization', 'Autorrealização'),
      e('Motivation', 'Motivação'),
      e('Heirloom', 'Tradição'),
      e('Affiliation and belonging', 'Associação/Pertencimento'),
    ],
  },
  {
    id: 'emocional',
    nome: 'Emocional',
    en: 'Emotional',
    elementos: [
      e('Reduces anxiety', 'Reduz ansiedade'),
      e('Rewards me', 'Recompensa'),
      e('Nostalgia', 'Nostalgia'),
      e('Design/aesthetics', 'Design e estética'),
      e('Badge value', 'Valor de distintivo'),
      e('Wellness', 'Bem-estar'),
      e('Therapeutic value', 'Valor terapêutico'),
      e('Fun/entertainment', 'Diversão'),
      e('Attractiveness', 'Atratividade'),
      e('Provides access', 'Fornece acesso'),
    ],
  },
  {
    id: 'funcional',
    nome: 'Funcional',
    en: 'Functional',
    elementos: [
      e('Saves time', 'Economiza tempo'),
      e('Simplifies', 'Simplifica'),
      e('Makes money', 'Gera dinheiro'),
      e('Reduces risk', 'Reduz risco'),
      e('Organizes', 'Organiza'),
      e('Integrates', 'Integra'),
      e('Connects', 'Conecta'),
      e('Reduces effort', 'Reduz esforço'),
      e('Avoids hassles', 'Evita aborrecimentos'),
      e('Reduces cost', 'Reduz custo'),
      e('Quality', 'Qualidade'),
      e('Variety', 'Variedade'),
      e('Sensory appeal', 'Apelo sensorial'),
      e('Informs', 'Informa'),
    ],
  },
];

/** B2B, do topo para a base. */
const B2B: NivelBase[] = [
  {
    id: 'inspiracional',
    nome: 'Valor inspiracional',
    en: 'Inspirational value',
    elementos: [e('Vision', 'Visão'), e('Hope', 'Esperança'), e('Social responsibility', 'Responsabilidade social')],
  },
  {
    id: 'individual',
    nome: 'Valor individual',
    en: 'Individual value',
    elementos: [
      e('Network expansion', 'Rede de contatos'),
      e('Marketability', 'Empregabilidade'),
      e('Reputational assurance', 'Garantia de reputação'),
      e('Design and aesthetics', 'Design e estética'),
      e('Growth and development', 'Crescimento'),
      e('Reduced anxiety', 'Menos ansiedade'),
      e('Fun and perks', 'Diversão e benefícios'),
    ],
  },
  {
    id: 'facilidade',
    nome: 'Facilidade de fazer negócios',
    en: 'Ease of doing business value',
    elementos: [
      e('Time savings', 'Economia de tempo'),
      e('Reduced effort', 'Menos esforço'),
      e('Decreased hassles', 'Menos aborrecimentos'),
      e('Information', 'Informação'),
      e('Transparency', 'Transparência'),
      e('Organization', 'Organização'),
      e('Simplification', 'Simplificação'),
      e('Connection', 'Conexão'),
      e('Integration', 'Integração'),
      e('Availability', 'Disponibilidade'),
      e('Variety', 'Variedade'),
      e('Configurability', 'Configurabilidade'),
      e('Responsiveness', 'Responsividade'),
      e('Expertise', 'Expertise'),
      e('Commitment', 'Comprometimento'),
      e('Stability', 'Estabilidade'),
      e('Cultural fit', 'Afinidade cultural'),
      e('Risk reduction', 'Redução de risco'),
      e('Reach', 'Alcance'),
      e('Flexibility', 'Flexibilidade'),
      e('Component quality', 'Qualidade dos componentes'),
    ],
  },
  {
    id: 'funcional',
    nome: 'Valor funcional',
    en: 'Functional value',
    elementos: [
      e('Improved top line', 'Aumento de receita'),
      e('Cost reduction', 'Redução de custo'),
      e('Product quality', 'Qualidade do produto'),
      e('Scalability', 'Escalabilidade'),
      e('Innovation', 'Inovação'),
    ],
  },
  {
    id: 'basicos',
    nome: 'Requisitos básicos',
    en: 'Table stakes',
    elementos: [
      e('Meeting specifications', 'Atendimento às especificações'),
      e('Acceptable price', 'Preço aceitável'),
      e('Regulatory compliance', 'Conformidade regulatória'),
      e('Ethical standards', 'Padrões éticos'),
    ],
  },
];

interface Analisado {
  key: string;
  pt: string;
  en: string;
  why: string;
  feat?: string;
  hipotese?: boolean;
}

function montar(
  id: Piramide['id'],
  rotulo: string,
  tipo: Piramide['tipo'],
  base: NivelBase[],
  analise: Record<string, Analisado[]>,
  nao: Analisado[],
): Piramide {
  const on = new Map(Object.values(analise).flat().map((a) => [a.key, a]));
  const no = new Map(nao.map((a) => [a.key, a]));
  const known = new Set(base.flatMap((n) => n.elementos.map((x) => x.key)));
  for (const k of [...on.keys(), ...no.keys()]) {
    if (!known.has(k)) throw new Error('Elemento da análise fora do catálogo da pirâmide ' + id + ': ' + k);
  }
  for (const nivel of base) {
    for (const a of analise[nivel.id] ?? []) {
      if (!nivel.elementos.some((x) => x.key === a.key)) throw new Error(a.key + ' não pertence ao nível ' + nivel.id);
    }
  }
  const niveis: Nivel[] = base.map((n) => {
    const elementos: Elemento[] = n.elementos.map((x) => {
      const a = on.get(x.key);
      if (a) return { ...x, pt: a.pt, estado: 'on', id: id + '-' + x.key, why: a.why, feat: a.feat, hipotese: a.hipotese };
      const b = no.get(x.key);
      if (b) return { ...x, pt: b.pt, estado: 'no', id: id + '-' + x.key, why: b.why };
      return { ...x, estado: 'off' };
    });
    return { id: n.id, nome: n.nome, en: n.en, elementos, entregues: elementos.filter((x) => x.estado === 'on').length };
  });
  const todos = niveis.flatMap((n) => n.elementos);
  return {
    id,
    rotulo,
    tipo,
    niveis,
    nao: todos.filter((x) => x.estado === 'no'),
    total: todos.length,
    entregues: todos.filter((x) => x.estado === 'on').length,
  };
}

export const PIRAMIDES: Piramide[] = [
  montar('passageiro', 'Passageiro', 'B2C', B2C, conteudo.b2c.passageiro.niveis, conteudo.b2c.passageiro.nao),
  montar('motorista', 'Motorista', 'B2C', B2C, conteudo.b2c.motorista.niveis, conteudo.b2c.motorista.nao),
  montar('b2b', 'Instituição', 'B2B', B2B, conteudo.b2b.niveis, conteudo.b2b.nao),
];

export const QUEM = {
  passageiro: conteudo.b2c.passageiro.quem.replace(/^Quem é:\s*/, ''),
  motorista: conteudo.b2c.motorista.quem.replace(/^Quem é:\s*/, ''),
};
export { conteudo };
