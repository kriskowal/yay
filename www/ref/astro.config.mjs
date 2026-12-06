// The YAY 3.0.0 reference: an Astro Starlight site, built static and served
// by kriskowal.com at /yay/3.0.0/ref/. The pages under src/content/docs/ are
// written by gen.py from the test corpus; do not edit them by hand.
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sidebar from './sidebar.json' with { type: 'json' };

export default defineConfig({
  base: '/yay/3.0.0/ref/',
  trailingSlash: 'always',
  // No `site`: Starlight then writes no sitemap, and the reference is unlisted.
  build: { format: 'directory' },
  integrations: [
    starlight({
      title: 'YAY 3.0.0 reference',
      description: 'The YAY 3.0.0 reference: the language, its errors, transcoding, the libraries and the yay command.',
      head: [
        { tag: 'meta', attrs: { name: 'robots', content: 'noindex, nofollow' } },
        // The language pages' target-language selector: in <head>, so the chosen
        // port shows from the first paint (public/lang.js).
        { tag: 'script', attrs: { src: '/yay/3.0.0/ref/lang.js' } },
        // Load Comic Mono before the first paint, so code never shifts when it arrives.
        { tag: 'link', attrs: { rel: 'preload', href: '/yay/ComicMono.woff2', as: 'font', type: 'font/woff2', crossorigin: '' } },
        { tag: 'link', attrs: { rel: 'preload', href: '/yay/ComicMono-Bold.woff2', as: 'font', type: 'font/woff2', crossorigin: '' } },
      ],
      customCss: ['./src/styles/yay.css'],
      components: {
        SiteTitle: './src/components/SiteTitle.astro',
      },
      pagefind: false,
      disable404Route: true,
      favicon: '/favicon.svg',
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
      sidebar,
    }),
  ],
});
