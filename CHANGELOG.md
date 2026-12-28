# Changelog

This changelog records changes to site behavior, operational tooling, scripts, build validation, and shared templates. Routine articles, post corrections, publication dates, and social copy do not require entries. Backfilled entries use the repository change date, not a verified deployment date.

## Unreleased: 2026-12-27 project thumbnails and product updates

- Fix the overlap between repository descriptions and counts on all ten locally generated GitHub thumbnails. Center the repository name and description together above the statistics, align the count boxes with the language panel, and bump the card style version to 9. Regenerate the PNGs from cached metadata and leave custom banners unchanged.
- Update the homepage, project catalog, LogGPT overview, and iPhone/iPad guide for Claude support in LogGPT 1.5.0. Explain how to export a Claude conversation alongside the illustrated ChatGPT instructions.
- Point the Secrets Kit overview and release notices to the 2.0.6 security maintenance announcement. Read the overview version and download link from shared release data. Check the current announcement and guide links against that data while retaining separate coverage for the 2.0.5 announcement.

## 2026-12-24: Image cleanup staging

- Stage temporary images under the ignored `utils/output/.image-cleanup-staging/` directory so Jekyll cannot pick them up during a build. Report the cleanup command's exit code when it fails without diagnostic output.

## 2026-12-23: Image privacy tools and conversation export guides

- Add the opt-in `utils/bin/audit_image_privacy.py` command. It checks PNG, JPEG, and WebP files without modifying them, reports selected metadata field names without exposing their values, and lists unreadable files and skipped symlinks separately. Cache scan results locally for incremental checks.
- Add `utils/bin/cleanup-site-images` to strip image metadata and provenance with UnicodeFix. Run an incremental pass on Jekyll startup, check Git changes on shutdown, and process individual images through the file watcher. Both image tools run locally and stay out of hosted checks.
- Add interactive Extract Chat examples with locally hosted Chart.js and screenshot fallbacks. Extend the diagram viewer to accept same-origin WebP images under `/assets/images/` alongside SVG files.
- Expand the LogGPT and Extract Chat guides and support links to cover saving files, inspecting exported agent activity, preparing Markdown chunks, customizing HTML, and printing a static PDF from Safari.

## 2026-12-14: Pages deployment, link checks, and project artwork

- Split GitHub Pages builds and deployments into separate jobs so a deployment can be retried independently. Serialize Pages runs, give the build read-only access to repository contents, and reserve the identity token permission for deployment.
- Apply project post permalinks and inject short links before the local link checker validates destinations.
- Document the Secrets Kit hero layout and add a tested Python/Pillow compositor that scales the original banner proportionally and places it in a consistent frame.
- Update the WebReader for Safari overview and add a privacy policy covering on-device speech, optional remote providers, and local storage.

## 2026-12-02: Ruby dependencies

- Update the locked versions of `addressable` from 2.9.1 to 2.10.0 and `public_suffix` from 7.0.5 to 7.1.0.

## 2026-12-01: Resource pages and project descriptions

- Add a reusable Parental Alienation Study Group announcement footer, expand the resource directory, and update selected country contacts. Distinguish local emergency services from international support directories.
- Name Remote Secret Sync explicitly in the Secrets Kit catalog description and update the corresponding reader test.

## 2026-11-30: Preview listener and project catalog

- Change the default `jekyll-site` preview listener to `0.0.0.0` (all IPv4 interfaces). Previews have no login and include drafts by default. Use `--localhost` to keep the preview on this machine or `JEKYLL_BIND_HOST` to select a bind address. The `--lan HOST` option controls the hostname advertised in preview links.
- Put LogGPT and Extract Chat first in the project catalog and set explicit public, private, or hidden visibility for each project.

## 2026-11-29: Preview options and LogGPT privacy

- Add `--localhost` to the preview wrapper and use the Mac's `.local` hostname in LAN preview links when available. Reject conflicting `--localhost` and `--lan` options.
- Revise the LogGPT privacy policy to cover Basic and Plus exports, Safari permissions, third-party file requests, and temporary storage on iPhone and iPad. Link the policy from the mobile guide.

## 2026-11-28: Tooling consolidation, short links, and artifact housekeeping

- Check short-link front matter locally with the same verifier used in CI. When metadata is missing or stale, show the command to backfill the affected post before staging it again.
- Consolidate maintained commands under `utils/`, with operator and authoring commands in `utils/bin/`, checks and build verifiers in `utils/bin/checks/`, shared support in `utils/lib/`, automated Ruby/Python/browser suites in `utils/tests/`, and manual network/email/service diagnostics in `utils/bin/diagnostics/`. Remove the old root scripts directory and relocated-tool aliases; update callers and tutorial references to canonical paths without compatibility symlinks.
- Replace the absolute `utils/bin/pre-commit` symlink with a portable wrapper that skips the networked, staging project-data refresh; leave the installed `.git/hooks/pre-commit` unchanged. Add a local-only Playwright wrapper that blocks external requests, rejects public/production hosts, owns its session lifecycle, and retains timestamped evidence.
- Add `utils/bin/check-site test` for deterministic local regressions, with `--site PATH` for an existing rendered build, and an artifact command that reports old browser diagnostics by default. Reviewed-manifest cleanup is explicit and is not part of commits or CI. Existing output is not deleted.
- Update the CHANGELOG and active operator guides to match current Pages artifact deployment, environment selection, support flow, tools, tests, and cleanup safeguards.
- Make each automatic release-notice heading a direct link to its announcement. Preserve the original notices and product-overview links, with source and rendered regression coverage.
- Add artifact safety and tooling-catalog coverage, including macOS case aliases, held-directory-descriptor deletion, changed-file refusal, active/pinned evidence, clean-checkout imports, canonical entry points, and rejection of retired paths or tooling symlinks. Declare the existing environment check's `packaging` dependency explicitly.

## 2026-11-27: Local validation environment and permission preservation

- Select the existing project RVM gemset and Conda `python-website-dev` environment for local GUI Git clients instead of inheriting an unrelated Python or Ruby installation. Check requirements without attempting package installation. Add regression coverage for environment selection and failure paths.
- Preserve the original file mode when text cleanup replaces changed files, preventing executable check scripts from losing permission bits. Add mode-preservation regression coverage.
- Update the locked `addressable` gem from 2.9.0 to 2.9.1.

## 2026-11-27: Project help, issue tracking, and LogGPT mobile guide

- Add reusable project-help routing and issue-template examples; direct ordinary product reports to repository issue tracking and keep private contact for sensitive or account matters. Add an illustrated LogGPT iPhone/iPad guide and link it from product support.
- Sort project and blog listings by publication date rather than editorial update date. Generate product release notices from explicit public release metadata so older product posts can point readers to current information without editing historical publication dates.

## 2026-11-23: Trusted-LAN draft preview

- Allow `jekyll-site` to serve draft-inclusive previews on a caller-supplied LAN hostname while binding the listener to all IPv4 interfaces. Preserve canonical production URLs and existing build and indexing steps. The localhost-only default at the time changed on November 30. LAN previews have no authentication and must remain on trusted networks.
- Add wrapper regression tests and keep the existing GitHub Pages artifact workflow unchanged.

## 2026-11-20: Extract Chat policies and product documentation

- Publish Extract Chat-specific privacy and terms documents with distinct policy titles and links, and update the policy index to distinguish LogGPT from its companion application. Update Secrets-Kit product policy labels to reflect its released status.
- Add the Extract Chat macOS overview and illustrated workflow, and update project entry points and reader tests.

## 2026-11-18: Product policy and privacy updates

- Add Extract Chat policy drafts and expand the policy index to link product-specific privacy documents.

## 2026-11-13: Secrets Kit platform badges

- Highlighted macOS and glibc-based Linux support beneath the product headline, with supported architectures and locally included Apple/Linux SVG logos. Reused the shared product styling and preserved existing artwork, navigation, and compatibility details. Added template and responsive-spacing regression checks.

## 2026-11-12: Project metadata and LogGPT thumbnail

- Removed the LogGPT icon override so the normal project refresh generates and selects its GitHub statistics card. Preserved the separate banner and article artwork, with regression coverage for thumbnail selection and banner retention.
- Stop project metadata refreshes on request errors instead of treating them as private repositories or writing a partial catalog. Keep the existing 404 fallback and configured project order; restored the GitHub-confirmed public status of WebReader, VenvUtil, and TorchDevice. Added failure-path and ordering regressions.

## 2026-11-09: Comparison-symbol CI correction

- Corrected the Secrets Kit comparison test to expect the rendered em dash for undocumented features, using a Unicode escape so pre-commit text cleanup cannot turn the expectation back into a plain hyphen. Retained the exact symbol-set assertion, accessibility checks, and all deployment validation gates; no page or workflow behavior changed.

## 2026-11-09: Secrets Kit GA version target

- Updated the current Secrets Kit website release target, GA announcement, download/documentation links, homepage, catalog descriptions, and GA social copy from 2.0.2 to 2.0.3. Preserved article URLs, dates, immutable short-link inputs, and the historical preview body; its update notice now points to the revised GA release. This website update does not publish or qualify the upstream release.

## 2026-11-07: Secrets Kit post-GA presentation review

- Added a shared subpage header using the existing artwork and the Overview's full-width hero styling, between product navigation and the collapsed contents widget. Removed nested content padding that created a large gap below the TOC; the Overview retains its original hero position.
- Kept the Research statistics first and placed the METR/Hugging Face case beside the credential-exposure examples, with prominent primary references and the existing three-stage illustration. Added a short Security cross-reference, retained historical examples and evidence qualifications, and corrected stale released-client wording.
- Made the instant staff-time response-cost calculator an always-open, clearly titled section with a contents link, retaining local-only arithmetic, input validation, and the distinction between estimated staff time and total incident cost.
- Added a compact homepage release note between the introduction and existing calls to action. Enabled the separate November 7 GA announcement for publication and discovery without changing its permalink or short-link basis; retained the historical October 28 framing.
- Removed duplicate product-page jump-link rows in favor of the shared, initially collapsed contents widget. Restored shared heading/body typography and title spacing, retaining layout rules for tables, charts, and numeric displays. Corrected research section heading levels while preserving their IDs.
- Gave the Overview promise a scoped responsive headline and reused the site's lead-text style beneath the artwork, with compact, consistent gaps. Other product-page typography and shared hero image dimensions are unchanged.
- Centralized product-page navigation in the existing page layout, promoted Research alongside Compare, Pricing, Guides, and Security, and retained GitHub/Get Started with Help, RSS, and Updates under More. Reused the existing collapsible contents filter on long product pages, leaving the product landing page without a contents widget.
- Standardized current product copy and launch materials on Remote Secret Sync (RSS), preserving historical articles, competitor terminology, URLs, and existing section anchors. Made contact routes for maintenance contracts and consulting assistance explicit, with scope and fees agreed separately from RSS subscriptions.
- Kept the two primary comparison tables, workflow guidance, and architecture notes visible, with the sourced product catalog and detailed references in closed native disclosures. Retained source dates, competitor records, and existing section anchors. Added responsive table pinning for feature labels and, where space permits, the Secrets Kit column.
- Added focused coverage for navigation, contents links, collapsed reference sections, and the unpublished GA announcement. Release settings, services, billing, and release artifacts are outside this presentation pass.

## 2026-11-05: Local reader survives production validation builds

- Enabled the local reader explicitly in site-wide defaults, including project posts and series articles. Replaced build-environment gating with an exact-loopback hostname bootstrap so local commit checks cannot remove the reader by rebuilding the preview's shared output in production mode.
- Public hostnames never load the reader or contact its speech helper; added a second hostname check in the player and regression coverage for all supported loopback names, lookalike public domains, opt-outs, and duplicate initialization. Unlisted review pages retain their tracking exclusions and load the reader only on loopback hosts.

## 2026-11-04: Shared local editorial reader

- Moved development-only reader loading into a shared Liquid include used by the default and standalone review layouts. Extended browser reading to regular pages, project/product content, and unlisted documents while preserving the narrower blog-post reading area and existing playback controls. Added a per-page `local_reader: false` opt-out; production pages still omit the player.
- Excluded navigation, forms, embedded frames, update listings, and engagement/footer material from whole-page narration. Kept speech configuration, published narration, content URLs, and the CLI article extractor unchanged; documented isolated production builds to avoid overwriting local preview output.
- Kept the fixed reader controls inside narrow viewports by including padding in the panel width and tightening mobile button spacing.

## 2026-10-28: Local TTS relay response-header validation

- Centralized browser Origin validation before allowlist matching and CORS header emission. Rejects line breaks, whitespace/control characters, and duplicate Origin headers instead of reflecting malformed values into responses. Retains valid local Jekyll origins, Safari-extension origin matching, and private-network preflight handling; public site templates and URLs are unchanged.
- Added direct validation and raw HTTP regression tests covering folded/malformed headers across health, preflight, and speech routes, plus normal local-origin and Safari-extension playback checks. Rejected requests never reach the speech backend.
- Added defensive CR/LF removal at the final CORS header write, using the sanitizer pattern recognized by CodeQL while retaining strict rejection of malformed requests. A separate boundary regression test verifies safe serialization independently of the validation helper; valid origins are unchanged.

## 2026-10-26: Secrets Kit coming-soon product section

- Refined the staged 2.0.2 pages against the development workspace: forthcoming documents render as text, setup explains independent manual/agent routes, compatibility gaps are explicit, and the client MIT license is linked locally. Added scoped client/RSS privacy and service information without changing the Safari-extension policies; unresolved retention, provider and commercial decisions remain marked for approval.
- Reduced product-page header, title, navigation and notice spacing, restored keyboard access to the mobile main-menu control on product pages, and added comparison jumps and an archive qualification for historical articles. Added a separate release-day checklist and activation checks for platform/policy approval and the announcement destination.

- Extended the existing project URL into a product hub with the blog below the overview, free unlimited LAN peer-to-peer positioning, planned Remote Secrets Sync pricing, and primary/secondary relay failover. Reused the existing artwork in a compact hero and added scoped responsive styles.
- Prepared seven public pages for setup, guides, remote sync, pricing, comparison, security, and support. The website targets version 2.0.2 with readiness false: it announces final testing while withholding future installer/documentation links and the installation copy control. A single release setting enables the production references after qualification; the agent handoff uses one repository URL.
- Routed product bugs directly to GitHub Issues, community questions to project Discussions, and private information to Contact. Added a practical reporting checklist and preserved the existing site footer for other pages.
- Added two product-column feature matrices and a searchable, script-optional catalog of 32 alternatives and adjacent tools with dated primary sources. Coverage distinguishes local storage, key custody, splitting/recovery, transfer, server dependence, outage behavior, pricing units, and product status. Competitor presentation observations are retained with the research data.
- Added focused publication-state, shared-release, navigation, comparison-source, and rendered-output checks. Production build flags, historical post URLs, product code and infrastructure are unchanged; publishing the site, promoting the product, and activating billing remain separate actions.

## 2026-10-21: Unlisted peer-review document packets

- Extended the existing review layout with optional packet navigation while retaining its script-free contents widget and search, crawler, and tracking exclusions. Documents can cross-link within their own unlisted packet without being added to public discovery listings or short-link maps.
- Added regression coverage for packet backlinks and isolation from public listings. Review diagrams are rendered to local static SVGs rather than requiring client-side scripts or external diagram services. Unlisted documents remain publicly accessible by URL, not access-controlled.
- Routed packet diagrams through the shared diagram component so both thumbnails and full-size links open the standard zoom/pan viewer. Added crawler/referrer exclusion metadata to the standalone, analytics-free viewer, preserving the existing same-origin SVG checks. Disabled native image dragging so browser drag-and-drop does not interrupt the viewer's pointer-based panning.
- Corrected the local source-link gate to resolve Jekyll's actual permalink and legacy-redirect mappings after the post-directory reorganization. Query strings no longer masquerade as filenames; query-only pagination stays on the current page. Missing destinations remain failures, and rendered links and anchors are still checked separately.
- Made local check selection accept names with or without `.sh`, honoring the pre-commit hook's existing metadata-refresh exclusion instead of needlessly repeating network refreshes during commits.

## 2026-10-20: Unlisted document review layout

- Added a plain review-document layout with crawler exclusion metadata, no outgoing referrer, no analytics or other scripts, and no public navigation or engagement blocks. Review copies can use existing search/sitemap exclusions without becoming blog posts or generating short-link map entries. These are unlisted public documents, not access-controlled pages.
- Made the human-readable sitemap respect `list_exclude`, and added tests for review rendering, section links, tracking exclusion, and absence from generated discovery surfaces.
- Reused the existing script-free, collapsible "On this page" contents widget above review documents, generated from their rendered H2/H3 anchors. Pages can opt out with `toc: false`; documents without eligible headings omit the widget automatically.

## 2026-10-20: Short-link campaign preservation and initial page views

- Added a local override of the existing Jekyll redirect layout to preserve incoming raw query parameters and fragments during JavaScript navigation. Kept immutable short-link inputs, destination mappings, canonical tags, `noindex`, and the meta-refresh/link fallback unchanged; added no cookies, storage, tracking service, or redirect hop.
- Disabled automatic initial GA4 page views only where the analytics include already sends an enriched manual page view, preventing duplicate initial views on those templates. Kept the measurement ID, other events, and existing production-only loading unchanged.
- Serialized analytics page titles as JavaScript strings so apostrophes, quotes, newlines, and closing-script text cannot break the inline initialization.
- Added offline template/JavaScript tests, generated mapping/analytics checks in CI, and a browser audit that intercepts all external requests. Documented the remaining native referrer replacement and JavaScript-disabled limitations, plus reporting recommendations without changing GA4 property settings.

## 2026-10-19: Homepage discovery and curated tools

- Reworked the homepage around local-first tools, professional services, recent engineering articles, and a shorter research introduction. Kept Secrets Kit's homepage description neutral, without beta recruitment or testing/feedback links. Replaced the private-repository selection with ordered editorial selections in `html/_data/homepage.yml`; repository visibility and project URLs are unchanged.
- Added homepage-scoped responsive cards using the existing light/dark palette and project banners. The homepage opts out of the repeated body title and generic content footer while retaining the shared header, site footer, and social metadata.
- Restored the original company banner above the new homepage introduction. Wired the custom header to `_config.yml`'s `header_pages` order and adjacent `header_navigation` labels/dropdowns, promoting Resources and adding Professional Services/Community Collaboration under Work With Us. Moved FAQ to configurable footer links and linked it from About and Services; existing destination URLs are unchanged.
- Corrected Secrets Kit's project page and source/generated catalog descriptions to distinguish available version 1 from limited-access version 2 beta testing. Qualified Windows as untested, retained the neutral homepage description, and removed open-beta availability claims without changing release links or historical articles.

## 2026-10-18: Theme consistency, discovery, and discussion-first engagement

- Added consistent browser-following light and dark palettes for page furniture, tables, code/Rouge tokens, source disclosures, forms, pagination, and shared components. Made the local stylesheet an actual Jekyll page and corrected import order so custom components are emitted once after the active skin rather than being superseded by the theme stylesheet. Kept existing transparent diagram artwork on its dark viewing canvas in either page appearance.
- Broadened the blog hub's Series Recent list to all series and included series companions in Hands-On, preserving standalone-only Technology, eligibility rules, and update-aware ordering.
- Added build-time **On this page** navigation by default for regular and project blog posts, using existing H2/H3 anchors. The initially collapsed native disclosure works without JavaScript, is excluded from search indexing, and is omitted when there are no eligible headings. Individual posts can opt out with `toc: false`.
- Added optional Markdown `project_intro` before project update history, initially populated for LogGPT and Extract Chat while retaining their fuller descriptions below the history.
- Reordered shared engagement to discussion, RSS, then one support block; repaired the RSS include and added optional `discussion_prompt` with tutorial examples. Preserved comment/support opt-outs and existing Giscus discussion identities.
- Added focused template/filter regression tests, a repeatable desktop/mobile browser contrast and navigation check, and authoring documentation. No content URLs, short-link identities, publication dates, categories, or series order were changed by this maintenance work.
- Added Pagefind indexing to the Pages workflow using the existing pinned Python tooling and local indexing options, with search-bundle checks, rendered reader regressions, permalink validation, and offline HTMLProofer checks before deployment.
- Restored five legacy section anchors used by six series links without changing current headings or article URLs. Suppressed GitHub buttons for nonpublic projects or missing repository URLs without removing retained project pages. Corrected the standalone permalink check's asset-fixture exclusion.

## 2026-09-22: Complete blog archive and configurable pagination

- Added `/blog/all/` as a chronological archive of discoverable main-site, series, Hands-On, and project posts. Kept `/blog/` as the section hub and labeled the navigation links **Blog Home** and **All Posts** accordingly.
- Added source links to archive entries using the configured blog sections and project catalog. Series posts show both their editorial section and series; project posts marked `visibility: none` are excluded from discovery listings.
- Gave the archive its own `archive_posts_count` setting and configurable `archive_page_sizes` choices, currently 10, 25, and 50. The shared pagination include uses ordinary Previous/Next links, preserves the selected size in `?per_page=`, supports browser history and bookmarks, and normalizes invalid page or size values.
- Corrected shared blog-list markup so list items are direct children of the list, updated the pagination controls, and documented the archive behavior in `docs/guides/blog-pagination.md`.

## 2026-09-17: Separate Technology and series listings

- Excluded series posts from the Technology section index so readers can browse standalone Technology posts separately from the series directory. Technology series posts retain their category and existing article URLs.

## 2026-09-13: Diagram captions and taxonomy additions

- Added optional captions to the shared `blog_diagram.html` include with matching post styling.
- Added `agent-skills` and `automation` to the canonical tag taxonomy for published posts.

## 2026-09-02: Safari extension access to the local TTS relay

- Added origin-pattern matching to the browser TTS relay and allowed Safari Web Extension origins alongside local Jekyll origins. Ordinary external webpage origins remain rejected by default.
- Updated `--allow-origin` help and relay documentation, with regression coverage for the default allowlist, extension speech requests, and rejected external origins.

## 2026-08-27: Retained narration and Safari audio compatibility

- Added `utils/bin/article-audio`, its defaults file, and tests for checking or generating narration for one post or an explicitly selected batch. Missing or stale narration is detected from cleaned prose, narration profile, chunk size, and audio hashes rather than file timestamps.
- Kept synthesis intermediates in a temporary directory and staged completed MP3 replacements so a synthesis failure leaves the previous complete MP3 intact. Retained artifacts contain the MP3 and an identity manifest, not the intermediate text and WAV chunks.
- Added the shared `post_audio.html` player, enabled only by a post's `audio` front matter. Audio generation does not enable that player or edit front matter automatically.
- Added Safari's native-audio playback path, user-gesture audio initialization, and in-memory object-URL cleanup to the dynamic proofreader.
- Corrected the local directory-listing handler to preserve WEBrick's normal HTTP status control flow, including `206 Partial Content` and `304 Not Modified`, instead of turning audio byte-range responses into error pages.

## 2026-08-26: Proofreader controls and draft-inclusive validation

- Improved the local proofreader's selection and cursor handling, added Restart, and preserved pause/resume behavior across asynchronous chunk preparation. Versioned the injected JavaScript URL to avoid stale cached controls.
- Excluded actual draft documents from the strict tag validator while retaining canonical-tag enforcement for publishable and scheduled posts, allowing draft-inclusive local previews to start normally.

## 2026-08-25: Article TTS tooling and taxonomy checks

- Added `utils/bin/article-tts` for rendered-prose extraction, dry-run inspection, paragraph-aware chunking, TTS playback, resumable chunk artifacts, and joined WAV/MP3 output. The extractor excludes page furniture, raw URLs, code blocks, tables, and media while retaining readable article text.
- Added a loopback browser relay and development-only player in the shared post layout. Browser playback keeps audio in memory, supports selection or whole-article reading, and keeps bridge endpoint and voice configuration out of page JavaScript. Responses are buffered audio chunks, not byte-level streaming.
- Added the canonical tag/content-type validator, tag inventory utilities, and GitHub Actions taxonomy check. Updated generated project-post templates to use `content_type` and prompt authors to choose canonical tags.
- Moved blog-section navigation to shared data and added content-type metadata to analytics.

## 2026-08-21: Stable project permalinks and compatibility redirects

- Froze all project-post canonical URL segments with explicit `permalink_slug` front matter so title and source-file edits cannot move published pages.
- Preserved the 26 former title-based project URLs as compatibility redirects without changing the current canonical paths used by Giscus.
- Updated the reliability monitor to check frozen canonical paths and declared redirects, and added a post-build CI verifier for project permalink outputs.

## 2026-08-18: Blog source organization and series directory

- Grouped general-site posts by series first, then by primary category for standalone articles; social copy now lives beside its article as an excluded text sidecar.
- Renamed the featured series to **Local First AI and Agent Operations**, added `/blog/series/`, and preserved the former series URL as a redirect.
- Made short links stable across source-directory moves with immutable `short_link_basis`; selected pages can now opt in with `short_link: true`.
- Moved the standalone diagram viewer to `html/tools/diagram-viewer.html` while retaining `/diagram-viewer/`.

## 2026-08-16: Engagement footer, post list fixes, support block

### Summary

- **Support This Work** (Patreon, Ko-Fi, Buy Me a Coffee): on by default site-wide via `content_footer.html`; posts still show it above comments/Giscus; opt out with `show_support: false` (contact, community).
- Fixed project blog lists: filter by each post's `category` field (not `site.categories`); restored **Project Blog Entries** heading on project landing pages.
- Diagram viewer back at `html/diagram-viewer.html` (permalink unchanged: `/diagram-viewer/`).

## 2026-08-16: Post updates, corrections, and list ordering

- Added policy and docs for three tiers of post-publish change: silent fix, technical correction (`corrected_at`, `correction_note`), and major update (`update_notice`, `last_modified_at`).
- New Jekyll plugin [`html/_plugins/02_post_list_metadata.rb`](html/_plugins/02_post_list_metadata.rb) sets `list_date` / `list_sort_key` so major updates promote in homepage and `blog_list.html` without changing permalinks or `short_url`.
- Article layout shows update/correction metadata separately; series index sorts by `series_order` (supports labels like `2A`).
- Documentation: [docs/workflows/post-updates-and-ordering.md](docs/workflows/post-updates-and-ordering.md); cross-links in publishing guide, blog templates, and project overview.

### Notes

- Publish `date`, filename, and slug remain immutable after publish.
- Tag pages and series prev/next navigation are unchanged.

## 2025-11-15: Navigation layout jitter investigation

### Summary

- Investigated header/menu "jump" on `collaborate`, `contact`, and `faq` pages caused by platform-dependent scrollbar visibility.
- Tested `scrollbar-gutter`, forced `overflow-y: scroll`, and other CSS approaches, but macOS overlay scrollbars still hid the gutter on short pages.
- Rolled the stylesheet back to its original state; no functional change shipped until we identify a cross-browser-safe approach.
- Added a default hero-image block to `layout: page`, so pages such as `collaborate.md` now render the specified `image:` (or the default OG art) just like blog posts do.
- Added a `hide_banner_image`/`image: none` opt-out path in `layout: page`/`layout: post`, letting special pages such as `404.html` suppress the OG hero when it would be distracting.
- Site reliability monitor now mirrors the `case_preserving_permalinks` plugin when it builds project post URLs (title-based, lowercase slugs) **and uses the post front matter date**; it now follows the real permalinks (e.g., `/projects/venvutil/2025/06/25/.../`) instead of older filename-based guesses like `/2025/06/26/.../`.
- Updated `jekyll-site build` to export `JEKYLL_ENV=production`, ensuring the generated canonical/OG URLs use `https://unixwzrd.ai` and keeping HTMLProofer happy during pre-commit checks.
- Added a `set_production_url` plugin that forces `site.url` to `https://unixwzrd.ai` whenever `JEKYLL_ENV=production` (even if Jekyll tries to fall back to `http://localhost:4000` or `http://0.0.0.0:4000`), eliminating the remaining "not an HTTPS link" warnings.
- Taught `05_site_link_checker.sh` to invoke `jekyll-site build -n` automatically so HTMLProofer always runs against a fresh production build (no more stale `_site/` output during pre-commit).
- Documented the issue so future work can build on the findings without re-running the same experiments.

### Notes

- This remains a known UI quirk on macOS where short pages lack a scrollbar; fixing it cleanly will require a different strategy (potentially JavaScript-based detection or layout adjustments).
- No other assets or configurations were changed as part of this investigation.

## 2025-09-26: PA Awareness references integrity and link checks

### Fixes

- Restored missing reference anchors in `html/projects/PA-Awareness-1/_posts/2025-09-25-parental-alienation-awareness-part-5.md` (23 `ref-source-...` ids) to match master drafts.
- Validated forward/backward references against drafts (`html/projects/PA-Awareness-1/_drafts/2025-09-25-pa-paper-*.md`); no changes made to drafts.
- Rebuilt site and reran link checks; PA-Awareness internal links (including fragment anchors) now pass.

### Notes

- Only anchors were appended (non-intrusive) at the end of Part 5; post content unchanged.
- URL structure remains Jekyll-generated; no permalinks added.

## 2025-07-10: Documentation Refactor and Consistency Improvements

### Major Documentation Overhaul

- Refactored: Monolithic site operations guide into modular documentation structure
  - Split 702-line [`site-operations.md`](docs/guides/site-operations.md) into 8 focused guides for better maintainability
  - Created logical separation: environment, services, deployment, troubleshooting, maintenance, security, reference, monitoring
  - Each guide contains detailed, up-to-date instructions with cross-navigation
  - Preserved all original content with 100% migration verification
- Consolidated: Multiple checklists into single comprehensive checklist
  - Merged [`site-improvement-checklist.md`](docs/guides/checklist.md) and [`site-reliability-checklist.md`](docs/guides/checklist.md) into unified [`checklist.md`](docs/guides/checklist.md)
  - Eliminated duplicate content and conflicting task tracking
  - Organized tasks by priority: urgent, high, medium, low
  - Added maintenance schedules, troubleshooting procedures, and success metrics
- Streamlined: File naming convention for clarity and consistency
  - Renamed files to 2-3 word descriptions: [`checklist.md`](docs/guides/checklist.md), [`monitoring.md`](docs/guides/monitoring.md), [`github-actions.md`](docs/guides/github-actions.md), [`strategy.md`](docs/guides/strategy.md)
  - Removed verbose, sentence-like filenames for better navigation
  - Updated all cross-references and navigation links

### Consistency Improvements

- Removed: All emojis from section headers for professional consistency
- Standardized: Section naming across all documentation guides
- Eliminated: Date stamps from section headers for cleaner presentation
- Removed: Duplicate content (GitHub Pages deployment section now only in [`deployment.md`](docs/guides/deployment.md))
- Updated: Main site operations guide with comprehensive navigation to all sub-guides

### Documentation Structure

- Core Operations: [`environment-setup.md`](docs/guides/environment-setup.md), [`service-management.md`](docs/guides/service-management.md), [`deployment.md`](docs/guides/deployment.md), [`blog-pagination.md`](docs/guides/blog-pagination.md), [`troubleshooting.md`](docs/guides/troubleshooting.md), [`maintenance.md`](docs/guides/maintenance.md), [`security.md`](docs/guides/security.md), [`reference-utilities.md`](docs/guides/reference-utilities.md)
- Supporting Guides: [`monitoring.md`](docs/guides/monitoring.md), [`github-actions.md`](docs/guides/github-actions.md), [`strategy.md`](docs/guides/strategy.md), [`testing.md`](docs/guides/testing.md), [`checklist.md`](docs/guides/checklist.md)
- Archive: Preserved original [`site-operations-archive-2025-07-09.md`](docs/guides/site-operations-archive-2025-07-09.md) for reference
- Navigation: Each guide includes "Back to Site Operations Guide" link for easy navigation

### Benefits

- Better Organization: Logical separation of concerns makes information easier to find
- Improved Maintainability: Smaller, focused files are easier to update and maintain
- Reduced Confusion: Single checklist eliminates duplicate/conflicting task tracking
- Professional Presentation: Consistent naming and formatting throughout
- Complete Coverage: All original content preserved with enhanced organization

### Technical Details

- Verified: 100% content migration from original guide to new structure
- Tested: All cross-references and navigation links work correctly
- Maintained: All operational procedures and technical details preserved
- Enhanced: Added missing sections that were overlooked in initial migration
- Documented: Comprehensive audit trail of all changes and improvements

## 2025-07-09

- Unified blog listing: main blog now shows all posts (main + project).
- Added client-side JavaScript pagination for blog listings (configurable post count per page, smooth navigation, URL updates with ?page=).
- Pagination controls styled for dark backgrounds and accessibility.
- Excerpts now strip images and are truncated to a configurable word count.
- Blog and project blog post limits are configurable in [`_config.yml`](_config.yml) and can be overridden in page front matter.
- Blog list template and CSS updated for consistent, modern look.

## 20250701_03-rel: Redirect System Implementation & Script Modularization

### Major Accomplishments

- Implemented: Comprehensive redirect system to fix 404 errors
  - Fixed URL mismatches between site monitor config and actual Jekyll permalinks
  - Created static HTML redirect files at correct output paths
  - Implemented proper HTTP status codes (301/302) for SEO
  - Added `published: false` to redirect posts to prevent duplicate content
  - Aligned front matter dates with filenames for consistency
- Separated: Monolithic jekyll-service script into modular components
  - [`jekyll-site`](utils/bin/jekyll-site): Standalone Jekyll site management with OpenGraph refresh
  - [`file_watcher`](utils/bin/file_watcher): Standalone file system monitoring and change detection
  - [`site-service`](utils/bin/site-service): Future orchestration script (placeholder)
  - Added command-line options for flexible configuration
  - Improved process management and cleanup
- Enhanced: Site reliability monitoring with comprehensive testing
  - Updated site monitor configuration with corrected URLs
  - Fixed permalink mismatches in critical pages list
  - Implemented comprehensive testing for all components
  - Added health check mode for quick validation
  - Created test scripts for email functionality and crontab setup

### Technical Implementation

- Created: Email testing script ([`test_email.py`](utils/bin/diagnostics/test_email.py)) for notification system
- Created: Crontab setup script ([`setup_crontab.sh`](utils/bin/setup_crontab.sh)) for automated monitoring
- Updated: Site monitor configuration ([`site_monitor_config.json`](utils/etc/site_monitor_config.json)) with corrected URLs and improved structure
- Implemented: Proper process cleanup to prevent orphaned file watcher processes
- Enhanced: Error handling and logging across all monitoring components

### Documentation Updates

- Updated: `worklog.md` (retired) with comprehensive documentation of recent accomplishments
- Updated: [`TODO.md`](TODO.md) to reflect completed work and current priorities
- Organized: Project documentation structure for better maintainability
- Cleaned: Temporary files and deprecated content

### Benefits

- Fixed 404 Errors: All critical pages now accessible with proper redirects
- Modular Architecture: Easier maintenance and testing of individual components
- Automated Monitoring: Ready for email notifications and scheduled checks
- Better Documentation: Clear record of accomplishments and next steps
- Clean Codebase: Removed deprecated content and organized structure

## 20250127_01-rel: Site Reliability System Enhancement & Documentation

### Major Enhancements

- Enhanced: Site reliability monitor with external link validation and missing page tracking
- Added: Page management utilities and comprehensive documentation
- Improved: Email authentication with OAuth2 support
- Created: Project overview and status tracking documents

*See detailed documentation in [`PROJECT_OVERVIEW.md`](docs/PROJECT_OVERVIEW.md) and [`README.md`](docs/README.md)*

## 20250701_02-rel: Site Reliability Monitor Enhancements & Service Script Improvements

### Major Enhancements

- Enhanced: Site reliability monitor with improved output formatting and smart defaults
  - Summary Counts: Shows totals for pages, images, and links checked
  - Verbose Mode: `-V` flag shows all checked items in detail
  - Early Exit Logic: Stops checking if site is down to avoid timeouts
  - Smart 404 Handling: Properly handles 404 pages without false image errors
  - Final Summary: Warm fuzzy feeling when all checks pass
- Improved: Service management scripts with smart refresh control
  - New Flags: `-r|--refresh` and `-n|--no-refresh` for OG data control
  - Smart Defaults: Restart defaults to fast mode, start defaults to complete mode
  - Conflict Resolution: `-n` takes precedence when both flags specified
  - Shortened Flags: `-j|--jekyll` and `-w|--watcher` for service selection
- Added: Jekyll redirect system for URL changes
  - Redirect Support: Uses `jekyll-redirect-from` plugin for clean redirects
  - URL Integrity: Maintains old links while allowing URL structure changes
  - Automatic Sorting: Critical pages list automatically sorted for consistency

### Service Script Improvements

- Updated: [`jekyll-site`](utils/bin/jekyll-site) with enhanced flag handling and help
  - Added `-r|--refresh` flag for explicit OG data refresh
  - Improved conflict handling with warnings instead of exits
  - Better help messages with examples and default behaviors
  - Smart defaults: restart = fast mode, start = complete mode
- Updated: [`site-service`](utils/bin/site-service) with improved orchestration
  - Passes through refresh flags to jekyll-site
  - Added shortened service selection flags (`-j`, `-w`)
  - Enhanced help messages with comprehensive examples
  - TODO comment for future watcher config file approach
- Enhanced: Output formatting and user experience
  - Clear status indicators (success, failure, slow)
  - Informative messages about default behaviors
  - Conflict warnings that allow operation to continue

### Technical Improvements

- Fixed: Image checking logic to properly handle 404 pages
  - 404 pages with `alt="404"` no longer flagged as broken images
  - Separate logic for 404 pages vs other pages
- Added: Automatic sorting of critical pages in config
  - Pages sorted alphabetically when config loaded
  - Consistent ordering for easier debugging and maintenance
- Improved: Monitor output with summary counts
  - "X pages checked and passed" format
  - "X failed out of Y checked" for failures
  - Clean, professional output suitable for automation

### Documentation Updates

- Updated: [`PROJECT_OVERVIEW.md`](docs/PROJECT_OVERVIEW.md) with recent accomplishments
- Updated: [`site-operations.md`](docs/guides/site-operations.md) with new service management
- Updated: [`site-reliability-monitoring.md`](docs/guides/monitoring.md) with output examples
- Added: Comprehensive help messages to all service scripts

### Benefits

- Faster Development: Smart defaults reduce unnecessary OG refreshes
- Better UX: Clear output formatting and helpful messages
- Flexible Control: Explicit flags for when you need complete vs fast mode
- Maintainable: Sorted configs and improved error handling
- Professional: Clean output suitable for CI/CD and monitoring

## 20250626_08-rel: File Watcher System Testing and Verification

### Testing Implementation

- Added: Comprehensive test suite for file watcher system ([`test_file_watcher.py`](utils/bin/diagnostics/test_file_watcher.py))
  - Tests file watcher startup and shutdown
  - Tests dynamic watcher script reloading
  - Tests watcher script execution
  - Tests Jekyll service integration
  - Tests error handling with broken scripts
- Added: Quick test script for fast verification ([`quick_test.py`](utils/bin/diagnostics/quick_test.py))
  - Basic functionality tests for rapid feedback
  - Suitable for CI/CD pipelines and development workflow
- Added: Comprehensive testing documentation ([`testing.md`](docs/guides/testing.md))
  - Manual testing procedures
  - Automated test suite usage
  - Troubleshooting guide
  - Success/failure indicators

## 20250701_01-rel: Site Reliability Monitoring System

### New Features

- Added: Comprehensive Site Reliability Monitoring System
  - Automated Health Checks: Monitors site availability, critical pages, response times, and images
  - Post-Commit Verification: Automatically checks site after deployments with configurable delay
  - Periodic Monitoring: Scheduled health checks with email alerts for issues
  - Email Alerting: Configurable SMTP alerts for deployment success/failure and ongoing issues
- Added: Site reliability monitor script ([`site_reliability_monitor.py`](utils/bin/site_reliability_monitor.py))
  - Three monitoring modes: health, post-commit, periodic
  - Configurable critical pages and response time thresholds
  - Custom health check support
  - Comprehensive logging to file and console
- Added: Automation scripts for monitoring integration
  - Post-commit monitor ([`post_commit_monitor.sh`](utils/bin/post_commit_monitor.sh))
  - Periodic monitor ([`periodic_monitor.sh`](utils/bin/periodic_monitor.sh))
  - Setup script ([`setup_site_monitoring.sh`](utils/bin/setup_site_monitoring.sh))
- Added: Configuration system ([`site_monitor_config.json`](utils/etc/site_monitor_config.json))
  - Email settings for Gmail and other SMTP providers
  - Configurable health check parameters
  - Deployment timing settings
- Added: Comprehensive documentation ([`monitoring.md`](docs/guides/monitoring.md))
  - Quick start guide
  - Configuration instructions
  - Integration with git hooks and CI/CD
  - Troubleshooting guide

### Benefits

- **Proactive Issue Detection**: Catches problems before users report them
- **Automated Verification**: Eliminates need for manual page-by-page checking
- **Performance Monitoring**: Tracks response times and identifies degradation
- **Deployment Confidence**: Verifies deployments work correctly before users notice issues
- **Immediate Alerts**: Email notifications with detailed issue descriptions

### Integration

- COMPATIBLE: Works alongside existing pre-commit checks and file watcher system
- FLEXIBLE: Supports git hooks, CI/CD pipelines, and cron scheduling
- EXTENSIBLE: Custom health check support for specific needs
- CONFIGURABLE: Adjustable thresholds and monitoring parameters

### Verification Results

- VERIFIED: File watcher system works correctly in all tested scenarios
- CONFIRMED: Jekyll service integration with `-j` and `-w` flags functions properly
- TESTED: Dynamic script loading detects new watcher scripts automatically
- VALIDATED: Image path fixer watcher processes files correctly in real-time
- CONFIRMED: Error handling prevents watcher crashes from broken scripts

### Documentation Updates

- UPDATED: Testing procedures and verification methods
- DOCUMENTED: Manual testing steps for ongoing development
- PROVIDED: Troubleshooting guide for common issues
- ESTABLISHED: Testing standards for future development

## 20250626_07-rel: File Watcher System Implementation

### New Features

- ADDED: General file watcher system for automatic script execution on file changes
  - Main watcher: `utils/bin/file_watcher.py`
  - Watcher scripts directory: `utils/bin/watchers/`
  - Automatically runs scripts when files in `html/` directory change
- ADDED: Image path fixer watcher script (`utils/bin/watchers/image_path_fixer.py`)
  - Automatically fixes image paths in Markdown files when they are modified
  - Runs during development to catch image path issues in real-time
- ADDED: Comprehensive documentation for the watcher system
  - README in `utils/bin/watchers/` explaining how to add new watchers
  - Updated operations guide with file watcher system documentation
- INTEGRATED: File watcher with Jekyll service script
  - File watcher starts/stops automatically with Jekyll server
  - Added `-W` and `-J` flags for selective service control
  - Proper PID management for both services

### Technical Details

- USED: watchdog library for file system monitoring
- IMPLEMENTED: Debouncing to prevent multiple rapid executions
- PROVIDED: Environment variables to watcher scripts (WATCHER_FILE, WATCHER_EVENT, WATCHER_NAME)
- SUPPORTED: Easy addition of new watchers by dropping Python scripts in watchers directory
- ENHANCED: Jekyll service script with selective service management

## 20250626_06-rel: Incremental Image Path Check & Pre-commit Performance Planning

### Enhancements

- IMPROVED: Image path check script now uses incremental mode with timestamp tracking
  - Only scans Markdown files modified since the last check, greatly improving pre-commit speed
  - Timestamp file stored in utils/etc/.image_paths_last_check
  - Full scan can be forced with --full option
- PLANNED: Added TODO for performance review and optimization of all check scripts and pre-commit hooks

## 20250626_05-rel: Image Path Fix for VenvUtil Blog Post

### Bug Fixes

- FIXED: Image display issue in VenvUtil Summer Update blog post
  - Converted Markdown image syntax inside HTML div to proper HTML img tag
  - Changed `![Order From Chaos](/assets/images/projects/venvutil/Ordering_Venvs.png)` to `<img src="/assets/images/projects/venvutil/Ordering_Venvs.png" alt="Order From Chaos">`
  - Image now displays correctly instead of appearing briefly and disappearing

### Technical Details

- USED: `utils/bin/fix_image_paths.py` script to automatically detect and fix the issue
- CONFIRMED: Site builds successfully with the corrected image syntax
- VERIFIED: Image path is correct and image file exists in expected location

## 20250626_04-rel: Service Script Improvements and Sass Reversion

### Critical Fixes

- FIXED: Jekyll service script process management and restart functionality
- REVERTED: Failed Sass migration attempt back to working `@import` and `adjust-color()` syntax
- FIXED: Service script now properly handles missing PID files and port conflicts

### Service Script Improvements

- IMPROVED: `utils/bin/jekyll-service` with better process management
- ADDED: Port conflict detection and automatic cleanup of existing processes
- ADDED: Graceful handling of missing PID files during restart operations
- ENHANCED: Process termination with both SIGTERM and SIGKILL fallback
- VERIFIED: Service script now works reliably for start/stop/restart operations

### Sass/SCSS Status

- REVERTED: All SCSS files back to working `@import` syntax
- MAINTAINED: `adjust-color()` functions (deprecation warnings accepted for now)
- DECIDED: To address Sass modernization as separate planned project
- CONFIRMED: Site builds and serves correctly with current Sass setup

### Technical Details

- UPDATED: Service script to check for port conflicts before starting
- IMPROVED: Error handling for process management edge cases
- MAINTAINED: Working site functionality while planning future Sass improvements
- DOCUMENTED: Decision to accept deprecation warnings temporarily

## 20250626_03-rel: Sass Migration Attempt (REVERTED)

### Note: This migration was attempted but reverted due to compatibility issues

- ATTEMPTED: Migration to Dart Sass module system with `@use "sass:color"`
- ENCOUNTERED: Jekyll Sass converter compatibility issues with Dart Sass modules
- REVERTED: Back to working `@import` and `adjust-color()` syntax
- DECIDED: To address Sass modernization as separate planned project

## 20250626_02-home-blog-improvements: Home Page and Blog Index Enhancements

### Improvements

- Home page now uses index.md for proper Markdown rendering and formatting
- Added 'Latest Updates' section to home page with 7 most recent blog post headlines (no excerpts)
- Added 'View all blog posts' link to consolidated blog index at the bottom of the home page
- Blog index (/blog/) now lists all posts from all sources with excerpts
- Improved navigation and user experience for blog discovery

### Fixes

- Resolved issues with Markdown not rendering on home page
- Ensured only one root index file exists for correct Jekyll processing

## 20250626_01-rel: Critical Build Fixes and Image Path Corrections

### Critical Fixes

- FIXED: Missing jekyll-seo-tag plugin causing build failures
- FIXED: Image path reference in Case-Analytics related post
  - Corrected `/assets/images/boy-robot-road-unizwzrd-mia-watching.png` to `/assets/images/projects/Case-Analytics/boy-robot-road-unizwzrd-mia-watching.png`

### Build System

- ADDED: jekyll-seo-tag plugin to Gemfile for proper SEO functionality
- VERIFIED: Site builds successfully without critical errors
- CONFIRMED: All external links are functioning (social media rate limiting is expected)

### Documentation

- UPDATED: Pre-commit checklist with resolved issues
- DOCUMENTED: False positive Liquid syntax warning in footer template

## 20250320_01-rel: Link Checker Improvements and Blog Fixes

### Bug Fixes

- FIXED: Link checker to properly handle URL-encoded characters like %20 (spaces)
- FIXED: Blog post date issue where future-dated posts weren't showing correctly
- FIXED: Image display in project tables to avoid cropping

### Improvements

- IMPROVED: Project image styling with consistent rounded corners and hover effects
- IMPROVED: Project link organization for both public and private repositories
- UPDATED: Ensured all projects link to project blog (both title and image)

## 20240223_02-rel: Blog Layout and Template Fixes

### Bug Fixes

- FIXED: Blog post layout issue where titles and dates weren't displaying correctly
- FIXED: Post layout template now correctly uses page variables instead of post variables
- FIXED: Join Us include file formatting issues
- FIXED: Liquid syntax in footer template
- FIXED: Dependabot URL gem vulnerability

### Documentation

- UPDATED: Documentation to reflect latest changes
- IMPROVED: Worklog with details about template fixes

## 20240223_01-rel: Unified Blog System and Pagination

### Blog System Improvements

- FIXED: Blog display on home page with proper pagination (5 posts per page)
- MOVED: Latest Updates section to home layout template
- ADDED: Proper pagination navigation
- FIXED: Project blog integration
- UPDATED: Templates for consistent blog display across site

## 20240220_01-rel: Major Site Structure and Process Updates

### Blog System Improvements

- NEW: Unified blog list component for consistent display across site
- IMPROVED: Blog styling and organization
  - Consistent post date and excerpt formatting
  - Unified "Read More" link styling
  - Better heading hierarchy

### Project Structure

- NEW: Standardized project directory structure
  - Added _drafts and_posts directories for each project
  - Created template system for new posts
  - Improved project asset management
- IMPROVED: Project integration and navigation

### Security and Build Process

- SECURITY: Updated nokogiri from 1.16.7 to 1.18.3
- NEW: Comprehensive pre-commit check system
  - Permalink validation
  - Front matter checking
  - Link validation
  - Build verification
- IMPROVED: Jekyll service management and build process

### Documentation

- NEW: Comprehensive documentation in docs/ directory
  - Tool documentation
  - Workflow guides
  - Templates
  - Maintenance procedures
- IMPROVED: Development process documentation

### Breaking Changes

- Project blog posts must use new directory structure
- All commits must pass pre-commit checks
- Stricter permalink and front matter requirements

### Migration Required

- Update existing project posts to new structure
- Set up pre-commit hooks
- Update permalinks to meet new requirements
- Add required front matter to all pages








