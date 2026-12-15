// Extrai da entrega (eel873/proposta-e-valor/README.md, no branch main) o texto que a página mostra:
// a proposta inicial literal, a tabela de evolução e as justificativas das pirâmides de valor.
// Uso: node scripts/sync-content.mjs <caminho do checkout do main>
// O resultado (src/data/conteudo.json) é versionado, para o build não depender do main.
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const main = process.argv[2];
if (!main) throw new Error('Informe o caminho do checkout do branch main.');
const REPO = 'https://github.com/lkzppm/UFRJway';
const DOC_DIR = 'eel873/proposta-e-valor';
const md = readFileSync(join(main, DOC_DIR, 'README.md'), 'utf8');

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
/** Caminho relativo ao README -> URL no GitHub. */
function href(u) {
  if (/^https?:/.test(u)) return u;
  const parts = (DOC_DIR + '/' + u).split('/');
  const out = [];
  for (const p of parts) p === '..' ? out.pop() : p !== '.' && out.push(p);
  return REPO + '/blob/main/' + out.join('/');
}
/** Markdown de linha -> HTML (negrito, itálico, código, links). */
function inline(s) {
  return esc(s.trim())
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, t, u) => '<a href="' + href(u) + '">' + t.replace(/`/g, '') + '</a>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/\*([^*]+)\*/g, '<em>$1</em>');
}
const slug = (s) => s.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

function section(startRe, level) {
  const lines = md.split('\n');
  const i = lines.findIndex((l) => startRe.test(l));
  if (i < 0) throw new Error('Seção não encontrada: ' + startRe);
  const stop = new RegExp('^#{1,' + level + '} ');
  let j = i + 1;
  while (j < lines.length && !stop.test(lines[j])) j++;
  return lines.slice(i + 1, j);
}
function table(lines) {
  const rows = lines.filter((l) => l.startsWith('|')).map((l) => l.slice(1, l.lastIndexOf('|')).split('|').map((c) => c.trim()));
  return rows.slice(2);
}
function element(cell) {
  const m = cell.match(/^\*\*(.+?)\*\*\s*\(\*(.+?)\*\)$/);
  if (!m) throw new Error('Elemento fora do padrão: ' + cell);
  return { key: slug(m[2]), pt: m[1], en: m[2] };
}
const hyp = (s) => /\*\*Hipótese\*\*/.test(s);
function analysed(re) {
  return table(section(re, 3)).map(([el, why, feat]) => ({ ...element(el), why: inline(why), feat: inline(feat), hipotese: hyp(why) }));
}
const para = (lines, re) => inline(lines.find((l) => re.test(l)) ?? '');

// 2. Proposta inicial: o bloco de citação, sem edição.
const quote = section(/^## 2\. /, 2).filter((l) => l.startsWith('>')).map((l) => l.replace(/^>\s?/, ''));
const blocks = quote.join('\n').split(/\n\s*\n/).map((b) => b.replace(/\n/g, ' ').trim()).filter(Boolean);
const proposta = {
  titulo: blocks[0].replace(/\*\*/g, ''),
  grupo: blocks[1].replace(/\*\*/g, ''),
  paragrafos: blocks.slice(2),
};

// 3. Evolução da proposta.
const evolucao = table(section(/^## 3\. /, 2)).map(([antes, depois]) => ({ antes: inline(antes), depois: inline(depois) }));

const s5 = section(/^## 5\. /, 2);
const s6 = section(/^## 6\. /, 2);
const s8 = section(/^## 8\. /, 2);
const naoB2c = table(section(/^## 7\. /, 2)).map(([el, seg, why]) => ({ ...element(el), segmento: seg, why: inline(why) }));

const out = {
  fonte: REPO + '/blob/main/' + DOC_DIR + '/README.md',
  proposta,
  evolucao,
  b2c: {
    passageiro: {
      quem: para(s5, /^Quem é:/),
      niveis: {
        funcional: analysed(/^### 5\.1 /),
        emocional: analysed(/^### 5\.2 /),
        'muda-a-vida': analysed(/^### 5\.3 /),
        'impacto-social': analysed(/^### 5\.4 /),
      },
      nao: naoB2c.filter((e) => /passageiro/i.test(e.segmento)),
    },
    motorista: {
      quem: para(s6, /^Quem é:/),
      niveis: {
        funcional: analysed(/^### 6\.1 /),
        emocional: analysed(/^### 6\.2 /),
        'muda-a-vida': analysed(/^### 6\.3 /),
        'impacto-social': analysed(/^### 6\.4 /),
      },
      nao: naoB2c.filter((e) => /motorista/i.test(e.segmento)),
    },
  },
  b2b: {
    aviso: inline(s8.filter((l) => l.startsWith('>')).map((l) => l.replace(/^>\s?/, '')).join(' ')),
    clientes: s8.filter((l) => l.startsWith('- ')).map((l) => inline(l.slice(2))),
    niveis: {
      basicos: analysed(/^### 8\.1 /),
      funcional: analysed(/^### 8\.2 /),
      facilidade: analysed(/^### 8\.3 /),
      individual: analysed(/^### 8\.4 /),
      inspiracional: analysed(/^### 8\.5 /),
    },
    nao: table(section(/^### 8\.6 /, 3)).map(([el, why]) => ({ ...element(el), why: inline(why) })),
    outra: para(section(/^### 8\.6 /, 2), /^Outra hipótese/),
  },
  leitura: para(section(/^## 9\. /, 2), /^A leitura geral/),
};

const dest = join(dirname(fileURLToPath(import.meta.url)), '..', 'src', 'data', 'conteudo.json');
writeFileSync(dest, JSON.stringify(out, null, 2) + '\n');
const n = (o) => Object.values(o).reduce((a, l) => a + l.length, 0);
console.log('proposta:', proposta.paragrafos.length, 'parágrafos · evolução:', evolucao.length, 'linhas');
console.log('passageiro:', n(out.b2c.passageiro.niveis), '+', out.b2c.passageiro.nao.length, 'não · motorista:', n(out.b2c.motorista.niveis), '+', out.b2c.motorista.nao.length, 'não · b2b:', n(out.b2b.niveis), '+', out.b2b.nao.length, 'não');
