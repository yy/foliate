# Changelog

## Unreleased

### Changed

- Body headings stay below the page title: when a page body uses `#` (or a setext `===` heading), every heading on that page moves down one level, so `#` renders as `<h2>`, `##` as `<h3>`, and so on, and the table of contents and heading anchors follow. Pages that start at `##` are unchanged. Bump the build schema so cached pages re-render.

## 0.13.0 - 2026-11-26

### Added

- ```` ```mermaid ```` code blocks render to inline, themeable SVG at build time with a vendored copy of [Pele](https://github.com/obsidianmd/pele) 1.10.0 (MIT), the renderer Obsidian uses since 1.15. Needs `node` on `PATH`; without it, or on a syntax error, the block stays a code block and the build warns. The default stylesheet maps Pele's `--pele-*` variables to the theme's colors and fonts. `make update-pele` refreshes the bundle.
- Obsidian callouts: `> [!type] Title` renders as a box, and `> [!type]- Title` or `> [!type]+ Title` as a foldable `<details>` that starts closed or open. The body is full Markdown, including math, lists, wikilinks, and nested callouts. Styles ship in `static/callouts.css`; sites with a custom `layout.html` need to link it.
- Obsidian highlights: `==text==` renders as `<mark>`. Text with spaces inside the markers, such as `a == b`, stays as written.
- Obsidian comments: `%%text%%`, inline or across lines, is stripped before rendering, so it never reaches page HTML, descriptions, the feed, or the search index. `%%` stays literal in code blocks (including Mermaid) and inline code. An unclosed `%%` hides the rest of the page, as in Obsidian, and the build warns.

### Fixed

- Quarto figure captions after HTML `<img>` tags keep the italic caption style, as they already did after Markdown images.
- Inside blockquotes, a list right after a paragraph renders as a list, and `$$` display math across `>` lines no longer passes the `>` markers to KaTeX.
- Bump the build schema so cached pages re-render with callouts, highlights, comment stripping, and these blockquote fixes.

## 0.12.0 - 2026-09-13

### Added

- `build.foldable_headings`: optional triangle buttons beside h2 headings to fold their sections, including subsections. Off by default; sections start expanded. Supports keyboard controls, links into folded sections, and printing all content.

### Changed

- Generated-asset publishing compares a content manifest with the remote copy and skips uploads when the asset tree and publisher configuration are unchanged.

### Fixed

- Validate `build.floating_toc` as a boolean instead of accepting truthy strings.

## 0.11.0 - 2026-07-31

### Added
- `build.floating_toc` config option: floating table of contents in the left margin on wide viewports (≥1320px), rendered from page headings. Off by default.
- `.nojekyll` is written to the build output so GitHub Pages skips Jekyll processing (#16).

### Fixed
- Lists directly following a paragraph (no blank line) now render as proper lists, matching CommonMark/Obsidian behavior (#18). Bullet lists and ordered lists starting at `1.` may interrupt a paragraph; other numbers (e.g. a line starting `2019.`) stay prose.
- Bump the build schema so the first build after upgrading does a one-time full rebuild. Without it, cached pages kept pre-upgrade HTML and missed the floating TOC and autolink changes until their source was next edited.

## 0.10.0 - 2026-07-31

### Changed
- Replace `mdx-linkify`/`bleach` (both unmaintained) with a built-in autolink extension. Any URL with an explicit `http(s)://` scheme is now linked, including modern TLDs (`.dev`, `.app`, ...) that bleach's pre-2013 TLD list missed. Schemeless text like `example.com` is no longer auto-linked.

### Fixed
- Localize Quarto publisher assets in Obsidian previews.
- Handle Quarto asset path conflicts.
- Fix wikilink restore for slugified private→public targets.

## 0.8.0 - 2026-07-09

### Added
- Client-side search overlay in the default theme, backed by the generated `search.json` index. Opens with `/` or Cmd/Ctrl-K (no visible nav trigger); filters published pages by title, tags, and content preview.
- Quarto `.qmd` render caching to skip unchanged renders on rebuild.

### Changed
- Build skips the preview tree during full builds.
- Refactored deploy rsync argument construction, build/watch helpers, and status report formatting.
- Tightened feed config validation and expanded config handling.

## 0.7.2 - 2026-03-23

### Fixed
- HTML-escape titles and descriptions in OG/Twitter meta tags — double quotes in titles no longer break link previews.

### Added
- `recent_pages` config option to control how many pages show on the wiki home page (default: 20).

## 0.7.1 - 2026-03-20

### Fixed
- Homepage wikilink rewrite now scoped to `class="wikilink"` anchors only, preventing false rewrites of regular links.
- Deploy staleness check no longer parses frontmatter for every `.md` file; uses cheap stat-based check instead.
- Deploy pull failure handling improved with clearer error/warning distinction.
- Watch mode path matching uses proper relative path computation instead of substring matching.
- `extract_first_image` handles `![alt](url "title")` syntax and angle-bracket URLs.
- Image path normalization handles `assets/` prefix without leading slash.
- Sitemap uses per-page `base_url` instead of a single global prefix.
- Home and wiki root redirects resolve against actual built page URLs.

## 0.7.0 - 2026-03-20

### Added
- **Slugified URLs**: Replace spaces with hyphens in URLs for cleaner links (e.g., `/wiki/My-Page/` instead of `/wiki/My%20Page/`). Legacy space-based URLs get lightweight redirect stubs with canonical tags. Enable with `slugify_urls = true` in `[build]` config (default for new sites via `foliate init`).
- Collision detection: build errors clearly when two pages would produce the same slugified URL (e.g., `my-page.md` and `my page.md`).

## 0.6.0 - 2026-03-06

### Changed
- Introduce typed `Page` dataclass to replace untyped dicts throughout the build pipeline.

### Added
- `nl2br` config option to convert single newlines to `<br>` tags (Obsidian-style).

## 0.5.3 - 2026-03-06

### Fixed
- Deploy dry-run now correctly detects changes from rsync output.
- Build ignores `.foliate/` markdown files.
- Homepage link rewrite handles apostrophes in href paths.
- Feed typing imports.
- Status comparison for non-git deploy targets.

## 0.5.2 - 2026-03-01

### Fixed
- Thread-safety crash in watch mode markdown rendering.
- Windows CI: escape backslashes in deploy path for TOML.

## 0.5.1 - 2026-03-01

### Fixed
- Status showing all pages as "modified" after reinstall.
- Wikilinks with backticks being sanitized as private pages.
- Recent pages link click area extending to full row width.
- Status module: cache clearing, shared paths, `.qmd` support, dry-run output.

### Added
- Remove stale HTML when pages become private or are deleted.

## 0.5.0 - 2026-02-28

### Added
- `foliate status` command to preview build changes without building.

## 0.4.5 - 2026-02-18

### Fixed
- Watch-mode wikilink sanitization regression.
- Watch falsely reporting server started when port is occupied.

### Added
- Document `home_page` config option in default template.

## 0.4.4 - 2026-02-14

### Fixed
- Windows compatibility.

### Added
- GitHub Actions CI workflow (Linux, macOS, Windows; Python 3.12/3.13).
- Release documentation.

## 0.4.3 - 2026-02-08

### Fixed
- Incremental feed/site artifact generation.

## 0.4.2 - 2026-02-08

### Fixed
- Build/watch/deploy edge cases.

## 0.4.1 - 2026-02-08

### Fixed
- `shutil.rmtree` failures during watch mode on macOS.
