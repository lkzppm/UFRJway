import { defineConfig } from 'astro/config';

// Página estática do UFRJway, publicada em https://lkzppm.github.io/UFRJway/ (branch gh-pages).
export default defineConfig({
  site: 'https://lkzppm.github.io',
  base: '/UFRJway',
  trailingSlash: 'ignore',
  devToolbar: { enabled: false },
  build: { inlineStylesheets: 'always' },
});
