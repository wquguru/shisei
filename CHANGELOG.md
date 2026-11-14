# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org).
For a data library, a minor version adds poses or views; a major version renames IDs, changes file names or changes
the catalog schema.

## [Unreleased]

### Changed
- Every picture (pose line art, photos, maps and the six libraries) moves to an R2 image host at
  `shisei-media.indaloop.app` (`build_site.py --media`, uploaded by the new `tools/sync_media.py`); the Pages site keeps
  pages, scripts and share cards, about 3,400 files instead of 16,000. Desktop downloads from the image host fetch the
  file first, since browsers ignore `download` across origins.
- Share cards: one JPEG per page kind and language (home, poses, each library; 32 in all) instead of one PNG per pose
  and per library item (3,260 files, 646 MB). Pose and item pages still name themselves in their title and description.

### Added
- The home hero title carries two tiny looping clips (a sunset after line one, a vertical dancer before line two)
  and a scrubber under "AI video studio", sized in em so they follow every breakpoint and language; still under
  `prefers-reduced-motion`.
- The home page's plugin window is a live HTML demo of the plugin's Drama and Remake screens (`web/demo.js`, four
  languages, real frames and clips in `web/demo/`), the real runs are three moving cards, and a new section shows
  series with regulars and fixed voices (D-20). `/changelog/` merges the plugin's reader-facing changelog from
  dsh-shisei (`--plugin-changelog`, default `../dsh-shisei/site/changelog.yaml`) and filters by product (D-21).
- Home page leads with dsh-shisei (拾戏 Shisei: Drama / Remake), wording from its README, and the pose library
  follows as "also included" (D-19): a hero with two auto-switching lines and a demo window (`web/studio-demo.mp4`,
  `web/case-remake.webp`, the DeepSeek Harness lockup `web/dsh-harness{,-white}.png`), three promises, real runs with
  step-by-step cost, and an install block. The site switches to the plugin's colour tokens (cool grey, one amber
  accent), and every page gets an open-source footer (`Site.footer`) modelled on the cicada site.
- The pose grid moves to its own page, `poses/` (four languages, in the sitemap); the home page keeps the library
  intro and marquee. Old home links (`#P001-diag`, `#all`, `?series=…`) redirect there. The home page drops the version
  badge and the GPU referral capsule and gets more room between sections (design canvas 「P2 宽松版」).
- The four library files dsh-shisei reads (`scenes.json`, `props.json`, `furniture.json`, `costumes.json` at the
  site root) carry `schema: 1` and `plugin: true`, and their shape is a contract (docs/DESIGN.md): `build_site.py`
  and `verify.py` stop when a field the plugin relies on breaks (`check_plugin_feed`). Version 1 only grows; a
  breaking change ships under a new path, since installed plugins cannot read a bumped number.
- General items of those four libraries say "use it in dsh-shisei" in the lightbox and on their item page, linking to
  the home page's `#studio` band; the band's note says the plugin reads the library online (nothing to download) and,
  in ja / en / ko, that its interface now speaks the reader's language while scripts and subtitles stay Chinese.
- Home page makes room for dsh-shisei, the plugin that shoots short dramas with the library (design canvas
  version B, library first): a dark band between the hero and the grid (`#studio`: what it does, the author's test
  numbers, a link to the repo, its screenshot as `web/studio-{800,1320}.webp`), a "Short dramas · NEW" nav link on
  every page and in the phone menu, the hero badge's first half pointing at the band, and a dsh-shisei footer link.
  The making-of post moves from the hero badge to the footer. Four languages; the band says the plugin UI is
  Chinese-only for now.
- Library items can be shared: the library lightbox gets Share and an item-page link. Every general-rated item has a
  page per language (`<lib>/<ID>/`, `site_pages.item_page`: views, names, prompt, previous / next, same category) with
  its own 1200×630 card, and each library page a card of its own instead of the home card (`og_cards.item_card`,
  `lib_card`). Library cards sit on the image host beside the library images (`--media`), so `site/` stays under the
  Pages file cap; sitemap lists the item pages. Lingerie (suggestive) gets no page or card and shares the library
  link with its hash (D-06, D-11).

### Changed
- One phone save path: the album prefetch and share-sheet save shared by the pose lightbox, the library lightbox and
  the tray now live in `common.js` (`ShiseiAlbum`) instead of three copies.
- Hero badge split in two: the making-of thread plus a GPU referral link to UCloud Compshare (`rel="sponsored"`,
  tooltip discloses the commission), shorter copy on phones so it stays one line.
- Six libraries on the site: props, furniture, animals, scenes and lighting join the costumes, each with a page per
  language (`<lib>/`, one template `web/library.html` + `library.js`). A "Library" menu in the desktop nav and a full
  screen menu on phones (below 1100 px, where the nav links were hidden) from `common.js`. The tray holds a pose plus
  one item per library, maps the pose angle to each library's views and joins a combined prompt. The home band shows
  the six libraries. Library images go to a second Pages project (`--media`): one deployment holds 20,000 files.
- Costumes on the site: a costume library page per language (`costume/`, 484 items with a passing view, grey tiers
  only; the transparent versions stay in the download packs) with category, gender and view filters, a four-view
  lightbox and lingerie blurred like the suggestive poses. A pairing tray (`web/tray.js`) keeps one pose and one
  costume across both pages, maps the pose angle to the costume view and gives the combined prompt and both images
  (phones: one share sheet). The pose lightbox gets "Pick a costume for this pose"; the home page a band after the grid.

### Changed
- Pose cards claim 290 px in `sizes`, so 2x desktop screens load the w600 tier instead of w900 (about 40% fewer
  bytes per card).
- Performance: fonts are self-hosted Latin subsets (Inter Tight, JetBrains Mono; 65 KB, OFL files in `web/fonts/`)
  and CJK text uses system fonts, replacing Google Fonts (28 requests, 1.6 MB, often unreachable from mainland China).
  The lightbox fetches what is on screen first and preloads only afterwards, two at a time, cancelled on every step;
  overview tiles pick 300 or 600 px by screen. Re-renders keep existing nodes and swap decoded images, so changing angle
  no longer flashes; failed images offer a retry. Marquee tiles past the first eight load lazily (25 images on first
  load instead of 53); grid cards use content-visibility.
- Phones: the overview's button is "Save this angle" and hands every format of the angle (up to five images) to
  the share sheet at once ("Save 5 Images" on iOS); an enlarged format saves just that image ("Save clay"). Browsers
  that cannot share files, such as WeChat, show "How to save" with a long-press hint. Desktop is unchanged.
- The lightbox preloads what the next step needs once the shown images are in: the overview's other angles, an
  enlarged format's other angles and this angle's other formats, and the next pose's opening view. Low priority,
  skipped on Save-Data and 2G connections.
- Enlarged formats get a format row under the image: "All" (the overview) and each format of the set, one tap to switch;
  it replaces the "← All formats" buttons. On phones, swiping up and down on the image steps through the same row and
  flashes the format name. The phone overview shows all five images (three columns, the photo filling the third), and
  the "This pose also has a photo" row is gone. Marquee tiles still outline their format, without the label.

### Removed
- The transparent w900 tier of costumes, furniture and props (`images/*/alpha/`, 2,166 files, 89 MB): the site never
  showed it and no download pack carried it. Only the #D9D9D9 grey tiers remain; the cut-outs stay in the source sets
  (D-18). Removed from all history as well, so a fresh clone is about 89 MB smaller.

### Fixed
- Costume library: the lingerie category's repair round brings it to 1889 of 1976 views and 484 of 494 items
  (was 1870 and 482). Background left inside cut-outs and leg openings by the matte is cleared, and pale floating
  pieces it dropped (white cuffs, a collar) are restored, with the new `tools/costume_holes.py`.
- Phone lightbox cramped on first open: the box is 100dvh, about 180 px shorter while the address bar shows, and only the
  image gave way. The meta line, angle row and format note are trimmed on phones so the image keeps its height.

- The lightbox opens on an overview of the angle: line art, clay, depth and normal in a 2×2 grid and the photo in a
  column beside it (a row under it on phones). Click a tile to see that format alone, "← All formats" goes back. The
  format bar is gone; sets with only line art open on the line art. `#P001-diag` is the overview, `-line` and the other
  format suffixes open one format, and the old `-compare` links land on the overview. Strings in all four languages.

### Changed
- Back to the overview is a black "← All formats · Clay" pill on the stage (desktop) or the first button of the bottom
  bar (phones); Esc and the browser's back go to the overview before closing. Marquee tiles open the overview with
  their format outlined and a short-lived "The one you clicked" label. Strings in all four languages.

### Fixed
- Lightbox ← → sometimes did nothing: opening a map format focused the line-art slider first, which took the keys.
  The close button now takes the first focus and the slider no longer swallows the arrow keys.
- Angle thumbnails for a view without clay, depth or normal said "undefined"; they show a layers icon like the line
  and photo gaps. Switching format on such an angle stays there and shows the gap box ("斜侧 · 暂无白模") with the
  ways out (this angle's line art, the nearest angle with that format) instead of jumping to another angle.

### Added
- Home marquee: a tile opens its pose in the lightbox at that angle and in that format (a depth tile opens depth).
  The rows pause on hover as before and stay out of the tab order; the grid remains the keyboard way in.

### Changed
- Chinese hero title 姿势参考 · 五机位: the site has five formats now, so the title names none of them; 线稿 stays in
  the line below and in the page title.
- README: the tagline in all four languages mentions the clay, depth and normal maps; the repository size note covers
  the maps and the costume library (it said 63 MB); a new screenshot of the hero with the mixed-format marquee.
  AGENTS.md describes the maps in §1.
- Page titles, meta descriptions and home share cards in ja / en / ko (and the zh description) mention the clay,
  depth and normal maps, so search results show them; the home card subtitle breaks only between phrases.
  AGENTS.md §6 gains the format names per language and the wording rules (白模 is only the clay format).

## [0.4.1] - 2026-10-31

### Changed
- Downloads say what each zip holds. The panel leads with "Line art · all series" (line art and photos, chips with
  the counts), then a new `shisei-complete` zip with every format (69 MB), one zip per map format
  (`shisei-clay`, `shisei-depth`, `shisei-normal`: depth and normal were one `shisei-controlnet` zip, but people pick
  one ControlNet and the normals are twice the size), the series zips marked line art + photos, and the originals
  marked line art + photos at full size, with a note that the maps have no originals. The hero download button no
  longer shows the line-art zip's size as if it were everything. README download tables gain a contents column.
- Chinese copy: 白模 now only names the clay format; the mannequin line art is 素体 (hero title 姿势线稿参考, page
  title, share card, pose-page descriptions, README). Every language's hero line mentions the three map formats.

## [0.4.0] - 2026-10-31

### Added
- Clay, depth and normal maps for 944 line views (270 sets), made from the line art and pixel-aligned with it
  (Qwen-Image-Edit clay, Depth Anything V2 depth, Marigold normals; docs/GENERATION.md). Catalog `maps: {view: file}`,
  `images/{clay,depth,normal}/` in the three tiers, QC round 5 in qc.json `maps`: an alignment score
  (`tools/map_align.py`), a five-panel review (`review_sheets.py --mode maps`, `docs/qc/maps_prompt.md`) and a clay
  close-up for nipple marks (`--mode mapclay`, `maps_nipple_prompt.md`); `build_images.py maps=…`, `verify.py` and
  `qc_merge.py` handle them. Of 1,212 reviewed views, 268 fail (misaligned upper-body renders, modelled faces or nipples).
- Lightbox: the line / photo / compare switch adds clay, depth and normal, each with a one-line note; a slider wipes the
  line art in over a map. Downloads get `_clay` / `_depth` / `_normal` names, deep links `#P001-diag-clay`. The home
  marquee mixes the three formats in, labelled. The grid and its filters are unchanged. Strings in all four languages.
- Release zips `shisei-clay` and `shisei-controlnet` (depth + normal), all series, w900; the download panel and the
  READMEs list them under "Other formats".
- Scene, prop, furniture, light and animal libraries, first run (D-12–D-17; the gallery pages come later): 1328 views generated by Muse from `series_brief.py`, taken in with `series_intake.py` (props and furniture matted onto `#D9D9D9` like costumes), reviewed per view by Sonnet with `docs/qc/{scene,prop,furniture,light,animal}_prompt.md` and merged by `series_qc.py`. 895 views pass: scenes 168/204, props 114/144, furniture 163/240, lights 108/165, animals 342/575; WebP tiers in `images/<lib>/` built by `series_build.py`, checked by `verify.py`.
- Costume library data and images (D-10, D-11; the gallery pages come later): 494 costume cards in 12 categories in
  `data/costumes.json`, generated by Muse as ghost-mannequin product photos in four views, matted locally and QC'd
  per view. 1870 of 1976 views pass (482 items); WebP on the house grey `#D9D9D9` in three tiers plus a transparent
  w900 (`images/costume/`). The lingerie category LG is all suggestive. Tools: `costume_cards.py`, `costume_brief.py`,
  `costume_intake.py`, `costume_sheets.py`, `costume_qc.py`, `costume_build.py`; docs/costume/PLAN.md.
- Phones: the lightbox download button reads "Save to Photos" and hands the w900 image to the system share sheet
  (its "Save Image" goes to the photo album; `<a download>` only reached Files / Downloads). Browsers without file
  sharing, such as WeChat, get a long-press hint over the image instead. Strings in all four languages.
- Single-view fills from the original generator (Muse, round fill-r1): `import_fills.py` stages them, catalog
  `fills: {view: source}` points each view at its fill source, and build, review, dups, merge, pack and verify resolve
  the source per view. Batches 01–19: 79 of 126 delivered views passed QC; std now has 300 of 365 views, upper 359
  of 400, sexy 352 of 400, duo 201 of 275 (docs/GENERATION.md).
- Pose descriptions (`desc_en`, the copyable prompt in the lightbox) for all 215 sexy, upper and duo poses, taken
  verbatim from the descriptions the views were generated from (Muse prompt export); every pose now has one.
  `import_descs.py` fills them, `import_series.py` keeps them on re-import and `verify.py` requires one per pose.
- Home hero: a "making of" badge above the title links the X article on how the library was built; it replaces the
  `SHISEI · 姿勢` eyebrow, strings in all four languages.

## [0.3.0] - 2026-10-29

### Added
- Release zips for v0.3.0 (w900 per series and all, plus originals): 280 sets, 1,222 images (1,133 line-art views and
  89 photos), CC0. The READMEs link each zip directly under the badges and in a Downloads table; `pack_release.py`
  rewrites those links, counts and sizes, and `verify.py` checks the links match `data/packs.json`.
- 43 sets redrawn from a second generator (`source: digi`, D-09) where the original had at most two usable views or
  showed another pose: 21 of the 23 hidden std sets (D-07), U051 and U072 (never generated before) and 20 sparse
  sets. Whole sets only, after the full QC round 3. std now shows 71 of 73 sets, upper 80 of 80; 1,133 views pass.
- Compare mode: the lightbox's source switch is now line art / photo / compare. Compare shows both at one height side
  by side (no overlay: they are framed differently), keeps the gap box for a missing side, marks angles that have both,
  and offers both 900 downloads. `L` cycles the three; deep link `#P001-diag-compare`. Pose pages with photos get a
  「线稿与实拍对照」 section. The grid keeps two modes.

### Changed
- README content note and tagline brought up to date (suggestive poses are blurred, not hidden; 280 poses, not 255);
  status, roadmap, gallery features, layout and deploy command refreshed in all four languages.
- Phone nav (≤720 px) keeps GitHub as a 44 px icon button with the GitHub mark (it was hidden); the language pill
  shows a short code (中 / 日 / EN / 한) and the brand shrinks so it all fits 360 px. Pose and changelog pages too.
- The hero title is two phrases that never break inside (description + highlighted angle count), with Shisei moved
  to an eyebrow: Chinese and Japanese no longer split a word such as 姿势 across lines, Korean keeps words whole.
- The category row drops the NEW and all-five-angles chips (NEW equalled "not std", already a series tab; all five
  angles covered 41 % of sets) and is hidden under All series. Old `?new=1` / `?full=1` links are ignored.
- Cards no longer carry a NEW badge: the latest version covered 75 % of sets.
- Suggestive poses are blurred in place instead of hidden (D-06): every series and count is visible, one tap reveals
  a set for this visit, the switch (now `role="switch"`, first in the phone row) shows all; after two single reveals a
  bar offers to show all. The lightbox opens veiled sets blurred with downloads held back.
- Every count on the site comes from one computation in `build_site.py`, also published as `/stats.json`. Page
  titles and the home share card say 1,100+ line-art views instead of "69 poses × 5 angles" (which counted only std
  general sets); descriptions give 280 sets and 1,133 views; no copy says every pose has five angles.
- Missing views read as friendly, not as errors: the dashed box and the「暂未收录」/「质检未通过」 copy give way to an
  icon, 「正在补画」 (or 「暂无实拍」 for photos) and a button to the nearest angle that has one; hollow dots mark the
  missing angles, the phone's three columns keep only the icon and a word, pose pages match. All four languages.
- The redrawn sets use a slightly different mannequin (construction lines, milder high and low angles), and their
  full-size originals are 900 × 1200.
- `qc_merge.py` scopes result files by `source`; `import_redraws.py` stages whole-set redraws; build, sheet, dup and
  pack tools take a `digi=` source; `verify.py` checks sources; `catalog.csv` gains a `source` column.
- Phone layout is more compact. The filter sheet and its button are gone: the angle, source and view switches sit in
  the sticky bar, which is down from 184 px to 114 px because the series row scrolls away. The grid defaults to three
  columns (about 11 poses per screen instead of 4.5), with a toggle back to two; the choice is kept in localStorage.
  The lightbox goes full screen, so one set fits without scrolling: previous / next set buttons, a set counter, and
  names, description and the secondary actions behind a details button.
- The phone hero fits one screen (1002 px -> about 720 px): one marquee row, smaller title and chips, so the
  gallery heading shows on first load.
- A third image tier, `w600` (600 × 800, ~17 KB), feeds the grid on high-density screens, which used to fetch w900:
  about 40% fewer bytes per grid image. The repository grows to about 56 MB.
- Repeat visits load faster: scripts and styles are cached for a year as `assets/<name>.<content hash>.<ext>` (a
  hash in the name, not a `?v=` query, which Pages ignores when looking up a file), images for a
  week with background revalidation (`site/_headers` for Cloudflare Pages). The hero marquee loads at low priority.
- Images and the project's own data are now CC0 1.0 (`LICENSE-images`); code and docs stay Apache-2.0. Every zip ships
  LICENSE, LICENSE-images and NOTICE. README and NOTICE credit the pose list to ai-pose-gallery by ギア (@giaaibusi).
- The README logo and screenshot link to the gallery at shisei.indaloop.app, in the README's language.
- Page titles, descriptions, hero headings and README taglines now say what people search for in each language:
  白模 / 素体ポーズ集 / mannequin pose reference / 마네킹 포즈 자료, free CC0, and the AI tools (Nano Banana, ChatGPT,
  ComfyUI, Midjourney).
- README screenshot retaken from the live gallery; README pose and view counts brought up to date.

### Fixed
- Lightbox angle arrows: ← → keys kept working only while focus stayed inside the lightbox, so they stopped after a
  click on a view chip, the line/photo switch or the image; the arrow buttons now grey out on poses with one view or
  none instead of looking live and doing nothing.

### Removed
- Photo renders of P019, P020 and P022 (14): they show the old drawing's pose, not the redrawn one.
- P006 front view: the drawing has three arms, which the QC review missed. Manual QC results now go in
  `data/qc-input/fail_manual.json`.
- Eight views a reviewer had failed but `qc_merge.py` let through: the floor-line rule matched "ground" inside
  "background". S006 diag / side / below (wall drawn), S068 front / side / below (ruled line), U032 below (table
  edge), D048 side (leg cut by the frame). The rule now only forgives line-level fails that name nothing but a floor
  line.
- 41 views with extra, missing or malformed limbs, hands drawn as stumps, or feet cut by the frame, found by a new
  limb-count check (`docs/qc/limbs_prompt.md`, `review_sheets.py --mode limbs`) and confirmed by a person. S039
  (every view drew stumps for hands) is no longer shown.

## [0.2.0] - 2026-10-29

### Added
- Two new series: upper body (80 poses, U001–U080) and full-body sexy (80 poses, S001–S080). The catalog gains
  `series`, `rating`, `added_in` and `gaps`; `photos` becomes a `{view: file}` map.
- Duo series: 55 two-figure poses (D001–D055, `bodies` MF / FF), rated suggestive; 49 sets and 193 / 275 views pass QC.
- Line-art QC for all 1,375 views ([docs/qc/](docs/qc/README.md)): Sonnet panel review plus a pose-name check,
  merged by `tools/qc_merge.py` into `data/qc.json`. 1,049 views pass; failed views leave `images/` and the catalog.
- Content-rating review of every shown set ([docs/qc/rating_prompt.md](docs/qc/rating_prompt.md)); 15 ratings changed by hand
  (`data/rating_overrides.json`): 13 to general, P057 and P071 to suggestive.
- Photo-render QC ([docs/qc/photo_prompt.md](docs/qc/photo_prompt.md)): 103 / 112 pass, results in `qc.json` `photos`.
- Gallery: series tabs, a "sexy content" switch (hidden by default, D-06), an "all 5 angles" filter, "failed QC" vs
  "not generated" placeholders, and counts computed from the data.
- Tools: `import_series.py`, `review_sheets.py`, `line_dups.py`, `qc_merge.py`, `export_csv.py`; `build_images.py`
  replaces `build_images.sh` and prunes files that are no longer in the catalog.
- Licensed under Apache-2.0 (`LICENSE`, `NOTICE`) for code, catalog, docs and images; the full-size zip now includes
  both files. Licensing rules in [docs/LICENSING.md](docs/LICENSING.md).
- `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, issue templates (bug, pose request) and a PR template.
- Japanese and Korean READMEs; all four READMEs gain the logo, a gallery screenshot, roadmap and licence sections.
- Static gallery in `web/`, built into `site/` by `tools/build_site.py`: hero with pose marquee, 23 new poses row,
  category / angle / line-art-or-photo / by-pose-or-single filters, search, warm-grey cards that take their category
  colour on hover, per-card angle dots, lightbox with downloads and copyable pose description, keyboard (← → ↑ ↓ L Esc,
  `/` for search) and swipe navigation, deep links, ja / zh / en / ko UI, dark theme, mobile filter sheet.
- Logo (line of action) and favicon.
- A page per pose in four languages (`pose/P001/`, `ja/pose/P001/` …) with all angles, other-language names,
  prev / next and same-category links; the gallery and each language get their own URL (`/`, `/ja/`, `/en/`, `/ko/`).
- Share button (lightbox, pose pages, changelog, footer): system share sheet on phones, otherwise copy link plus X,
  Facebook, Pinterest and per-language Weibo / LINE / Reddit. Every page has a 1200×630 share card rendered from the
  line art (`tools/og_cards.py`, headless Chrome).
- In-site changelog (`web/changelog.yaml` → `/changelog/` in four languages, Atom feed per language).
- SEO: canonical, hreflang + x-default, Open Graph and Twitter cards, JSON-LD (WebSite + Dataset, ImageGallery,
  BreadcrumbList, CollectionPage), sitemap.xml with image entries, robots.txt, 404 page, web manifest and icons;
  the build fails on a missing share tag or a broken relative link.
- Gallery design: desktop, lightbox, mobile filter sheet and five pose-card states ([docs/DESIGN.md](docs/DESIGN.md)).
- Gallery download panel: the w900 tier as one zip per series and one for all series (recommended, about a quarter
  of the originals' size), plus an originals zip; sizes come from `data/packs.json`. `tools/pack_release.py` replaces
  `pack_release.sh` and packs only views that passed QC (the old script zipped the whole source set).

### Changed
- Suggestive poses (sexy, duo, upper's Sexy and Chest emphasis) are now hidden by default; the switch shows them (D-06).
- Neutral names for suggestive poses: duo categories no longer use sex-position terms (e.g. 後背位 → 前後に並ぶ,
  From-behind → One behind the other), and ja names in the sexy and upper series match the plainer zh / en / ko wording.
- Gallery: the language button is now a menu listing all four languages (it used to cycle through them, and a
  `?lang` in the address could send the reader back); pose counts in the hero cover the whole library and no longer
  change with the sexy-content switch.

### Removed
- 157 std views that failed QC, including 23 whole sets whose drawing is a different pose from their name (D-07).
- 9 photo renders that failed QC (cropped limbs, an extra foot).
- Gallery search (and the `/` shortcut, `?q=`) and the "N new poses" row on the home page; the NEW filter stays.

## [0.1.0] - 2026-10-28

First version, prepared for open-sourcing.

### Added
- 73 standard full-body poses × 5 angles (front, three-quarter, side, above, below): 364 of 365 line-art views.
  P062 *below* is a known gap after nine failed attempts.
- 23 new poses on top of the earlier 50: lying 5, squatting 6, leaning forward 6, arching back 3, twist 3. Their
  numbers in the source list are kept in `orig_id`.
- 111 photo renders for 23 poses (P001–P022 in five angles, P050 front).
- `data/catalog.json` and `catalog.csv`: categories and names in ja / zh / en / ko, an English pose description,
  file per view, list of views that have photos.
- Two web tiers per image (`w300`, `w900`, WebP, metadata stripped), 55 MB → 17 MB; full-size originals as a
  Release asset.
- `tools/verify.py` (catalog ↔ files, known gaps), `tools/build_images.sh`, `tools/pack_release.sh`, CI.

[Unreleased]: ../../compare/v0.4.1...HEAD
[0.4.1]: ../../compare/v0.4.0...v0.4.1
[0.4.0]: ../../compare/v0.3.0...v0.4.0
[0.3.0]: ../../compare/v0.2.0...v0.3.0
[0.2.0]: ../../compare/v0.1.0...v0.2.0
[0.1.0]: ../../releases/tag/v0.1.0
