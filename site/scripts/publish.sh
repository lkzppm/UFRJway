#!/usr/bin/env bash
# Publica a página: gera o build, confere e grava o resultado no ramo gh-pages (commit novo, sem
# reescrever histórico). Só envia ao GitHub com --push.
set -euo pipefail

cd "$(dirname "$0")/.."
push=false
[ "${1:-}" = "--push" ] && push=true

npm run build

# O build só pode ter a página: nenhum rastreador e nenhum termo da lista TERMOS_PROIBIDOS
# (expressão regular opcional, passada pelo ambiente; não fica escrita no repositório).
proibidos='googletagmanager|google-analytics|gtag\('
[ -n "${TERMOS_PROIBIDOS:-}" ] && proibidos="$proibidos|$TERMOS_PROIBIDOS"
if grep -rilE "$proibidos" dist; then
  echo "Conferência falhou: os arquivos acima têm termo proibido." >&2
  exit 1
fi
[ -f dist/.nojekyll ] || { echo "Falta dist/.nojekyll." >&2; exit 1; }

src_commit=$(git rev-parse --short HEAD)
tmp=$(mktemp -d)
trap 'git worktree remove --force "$tmp" 2>/dev/null || true' EXIT

git fetch origin gh-pages
git worktree add --detach "$tmp" origin/gh-pages
# Troca o conteúdo inteiro pelo build, preservando só o .git da árvore de trabalho.
find "$tmp" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -R dist/. "$tmp"/
git -C "$tmp" add -A
if git -C "$tmp" diff --cached --quiet; then
  echo "Nada mudou no build; gh-pages fica como está."
  exit 0
fi
git -C "$tmp" commit -m "feat(site): publica a página (site-src $src_commit)"
if $push; then
  git -C "$tmp" push origin HEAD:gh-pages
  echo "Publicado: https://lkzppm.github.io/UFRJway/"
else
  git branch -f gh-pages-pronto "$(git -C "$tmp" rev-parse HEAD)"
  echo "Commit pronto no ramo local gh-pages-pronto. Rode com --push para publicar."
fi
