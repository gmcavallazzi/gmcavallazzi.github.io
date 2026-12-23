# gmcavallazzi.github.io

Personal site, built by GitHub Pages with Jekyll. No theme and no build step on your side:
push to `main` and GitHub rebuilds it.

## Where things live

| What | File |
|---|---|
| Papers (home "Selected work" and /research/) | `_data/papers.yml` |
| Side projects (with screenshots) | `_data/projects.yml` |
| Repositories on /code/ and the home page | `_data/code.yml` |
| Paper sketches | `_includes/sketch/`, made by `_tools/make_sketches.py` |
| Language and profile icons | `assets/icon/` (Simple Icons), drawn by `_includes/ico.html` |
| Home page text | `index.html` |
| About, experience, education | `about.html` |
| Styles | `assets/css/site.css` |
| Images | `assets/img/` |
| /flow/ page sections, labels, captions, colour bars | `_data/flow.yml`, `flow.html` |
| Flow videos, posters, axes, colour bars | `assets/flow/`, made by `_tools/ingest_flow_assets.py` |
| /convection/ page | `_data/convection.yml`, `convection.html`, `assets/convection/` |
| /opposition/ page | `_data/opposition.yml`, `opposition.html`, `assets/opposition/` |
| /torchannel/ page | `torchannel.html` (one `.row` per topic: label, equations, one short note), `assets/torchannel/charts/`, `assets/torchannel/data/` |
| /gallery/ page | `gallery.html`, `_data/torchannel_gallery.yml`, `_includes/gal_item.html`, `assets/torchannel/` |
| Small scales section of /gallery/ | `_data/small_scales.yml`, `assets/small_scales/` (interactive figure in `interactive/`) |
| Layout shared by the two video pages | `_layouts/vis.html` |
| Blog posts | `_posts/YYYY-MM-DD-title.md` |

To feature a paper on the home page, set `featured: true` in `_data/papers.yml`.
The first featured paper is the large one at the top; the rest become tiles, in file order.
Each tile uses `short`, `hook`, `stats` and `sketch`.

## Flow visualisations

The renders come from the `website_assets` folder. To refresh them, run
`python3 _tools/ingest_flow_assets.py /path/to/website_assets` (needs ffmpeg and Pillow):
it strips audio, moves the MP4 index to the front so videos start streaming at once,
and writes a WebP poster for each video. Then edit `_data/flow.yml` if a file name changed. For the convection package:
`python3 _tools/ingest_flow_assets.py /path/to/website_assets_convection convection 6`
For the opposition package: `python3 _tools/ingest_flow_assets.py /path/to/website_assets_opposition opposition 5`.
The method diagram goes to `assets/opposition/stills/training_and_deployment.webp` by hand.
Re-encode the videos with a keyframe every second (`-g 24`), or the in-step playback stalls in Safari.
(posters at 6 s, because those clips fade in from black).
Two videos in one figure (`names:` with two entries) start together and stay in step.
A figure with `speed:` and `rates:` plays its videos at different rates (speed times rate) so they show the same simulation time; they do not loop on their own but restart together when the first ends.

## Search engines and LLMs

- `_includes/head_meta.html` writes the title, description, link preview and the schema.org data
  (who you are on the home and About pages, the paper list on /research/). It reads
  `_config.yml` and `_data/papers.yml`, so a new paper needs no extra step. Update the job title
  there when it changes.
- `sitemap.xml` comes from the jekyll-sitemap plugin, `robots.txt` allows every crawler, and
  `llms.txt` is a plain-text summary of the site built from the same data files.
- `.github/workflows/indexnow.yml` tells Bing and the other IndexNow engines about the site after
  each deploy. The key is the `.txt` file with the long name in the root; keep the two in step.
- `google_site_verification` and `bing_site_verification` in `_config.yml` prove the site is yours.
  Leave them in place after verifying.

## Writing a post

Copy `_drafts/example-post.md` into `_posts/` with the date in the name, e.g.
`_posts/2027-01-15-why-the-reward-lied.md`, and push. Add `math: true` to the front
matter to render LaTeX with KaTeX.

## Preview locally

```bash
bundle install
bundle exec jekyll serve --drafts
```

Then open http://localhost:4000.
