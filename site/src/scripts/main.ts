/**
 * Enfeite progressivo. A página se lê inteira sem este arquivo: aqui ficam só o botão de tema, as
 * entradas ao rolar, a contagem dos números, o destaque da seção na barra e a ligação entre a
 * pirâmide e as justificativas. Nada é enviado a lugar nenhum; o tema fica no localStorage.
 */
declare global {
  interface Window {
    __ufrjway?: boolean;
  }
}
window.__ufrjway = true;

const root = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const $$ = <T extends Element>(sel: string, from: ParentNode = document) => Array.from(from.querySelectorAll<T>(sel));

// --- Tema ---------------------------------------------------------------------------------------
const themeBtn = document.querySelector<HTMLButtonElement>('[data-theme-toggle]');
const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
const syncTheme = () => themeBtn?.setAttribute('aria-pressed', String(isDark()));
themeBtn?.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  root.dataset.theme = next;
  try {
    localStorage.setItem('ufrjway-tema', next);
  } catch {
    // Sem armazenamento (modo privado): o tema vale só para esta visita.
  }
  syncTheme();
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', syncTheme);
syncTheme();

// --- Entradas ao rolar e contagem ----------------------------------------------------------------
function countUp(el: HTMLElement) {
  const target = Number(el.dataset.count);
  const decimals = Number(el.dataset.decimals ?? 0);
  const fmt = (v: number) => v.toFixed(decimals).replace('.', ',');
  const t0 = performance.now();
  const tick = (t: number) => {
    const p = Math.min(1, (t - t0) / 1400);
    el.textContent = fmt(target * (1 - Math.pow(1 - p, 3)));
    if (p < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}
const reveal = new IntersectionObserver(
  (entries) => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      e.target.classList.add('in');
      if (!reduce.matches) $$<HTMLElement>('[data-count]', e.target).forEach(countUp);
      reveal.unobserve(e.target);
    }
  },
  { rootMargin: '0px 0px -10% 0px' },
);
$$('.reveal').forEach((el) => reveal.observe(el));

// --- Barra: seção atual e menu de telas estreitas -------------------------------------------------
const links = new Map($$<HTMLAnchorElement>('[data-nav]').map((a) => [a.dataset.nav!, a]));
const spots = ['topo', ...links.keys()].map((id) => document.getElementById(id)).filter((s): s is HTMLElement => !!s);
let spyFrame = 0;
// A seção atual é a última cujo topo já passou de 40% da janela; vale também para saltos por âncora.
function spy() {
  spyFrame = 0;
  const line = innerHeight * 0.4;
  let current = '';
  for (const s of spots) if (s.getBoundingClientRect().top <= line) current = s.id;
  links.forEach((a, id) => (id === current ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
}
addEventListener(
  'scroll',
  () => {
    spyFrame ||= requestAnimationFrame(spy);
  },
  { passive: true },
);
spy();
const menu = document.querySelector<HTMLDetailsElement>('[data-nav-menu]');
if (menu) {
  menu.addEventListener('click', (ev) => {
    if ((ev.target as Element).closest('a')) menu.open = false;
  });
  document.addEventListener('click', (ev) => {
    if (menu.open && !menu.contains(ev.target as Node)) menu.open = false;
  });
  document.addEventListener('keydown', (ev) => {
    if (ev.key === 'Escape' && menu.open) {
      menu.open = false;
      menu.querySelector('summary')?.focus();
    }
  });
}

// --- Pirâmide e justificativas ---------------------------------------------------------------------
const narrow = matchMedia('(max-width: 959px)');
const sheet = document.querySelector<HTMLDialogElement>('[data-sheet]');
const sheetBody = sheet?.querySelector<HTMLElement>('[data-sheet-body]');
const chips = new Map($$<HTMLAnchorElement>('a.el[data-el]').map((a) => [a.dataset.el!, a]));

function setActive(id: string | null) {
  chips.forEach((a, key) => a.classList.toggle('is-active', key === id));
  $$('.why.is-active').forEach((c) => c.classList.remove('is-active'));
  if (id) document.getElementById(id)?.classList.add('is-active');
}
chips.forEach((chip, id) => {
  chip.addEventListener('click', (ev) => {
    const card = document.getElementById(id);
    if (!card) return;
    setActive(id);
    // Em telas estreitas a pirâmide e os cartões não cabem lado a lado: o porquê sobe numa folha.
    if (narrow.matches && sheet && sheetBody && typeof sheet.showModal === 'function') {
      ev.preventDefault();
      const copy = card.cloneNode(true) as HTMLElement;
      copy.removeAttribute('id');
      copy.classList.remove('is-active');
      sheetBody.replaceChildren(copy);
      sheet.showModal();
    }
  });
});
sheet?.addEventListener('click', (ev) => {
  if (ev.target === sheet) sheet.close();
});

// Ao rolar os cartões (telas largas), o elemento correspondente acende na pirâmide.
const sync = new IntersectionObserver(
  (entries) => {
    for (const e of entries) if (e.isIntersecting && !narrow.matches) setActive(e.target.id);
  },
  { rootMargin: '-38% 0px -52% 0px' },
);
$$('.why[id]').forEach((card) => sync.observe(card));

// A pirâmide fica presa ao rolar; se for mais alta que a janela, prende pela base (ver valor.css).
const maps = $$<HTMLElement>('[data-viz]');
const measure = () => maps.forEach((m) => m.offsetHeight && m.style.setProperty('--viz-h', m.offsetHeight + 'px'));
const radios = $$<HTMLInputElement>('input[data-vz]');
radios.forEach((r) =>
  r.addEventListener('change', () => {
    setActive(null);
    measure();
  }),
);
addEventListener('resize', measure, { passive: true });
if (document.fonts?.ready) document.fonts.ready.then(measure);
measure();

// Link direto para uma justificativa de outra aba: abre a aba certa antes de rolar.
function openTarget() {
  const target = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null;
  const panel = target?.closest('.vz-panel');
  if (!target || !panel?.parentElement) return;
  const radio = radios[Array.from(panel.parentElement.children).indexOf(panel)];
  if (radio && !radio.checked) {
    radio.checked = true;
    measure();
    target.scrollIntoView();
  }
}
addEventListener('hashchange', openTarget);
openTarget();

export {};
