# Theme system

`README.md` and everything in `assets/` are generated. Do not edit them by hand.

## Change colours yourself (the baseline)
Edit `theme/default.json` on GitHub (pencil icon) and commit. The Action rebuilds the profile.

| key | what it does |
|---|---|
| `accent` | main colour. Every crimson in the artwork follows it (hue and saturation; brightness is kept so text stays readable) |
| `bg` | optional near-black background colour, for example `"#0b0f1a"`. `null` = follows the accent |
| `text` | optional light text colour, for example `"#e6edf3"`. `null` = follows the accent |
| `name` | label shown under the swatches |
| `reset_after_hours` | how long a visitor's colour stays before it reverts |
| `repo` | only used when building on your own computer. In Actions the real repo is detected |

## Visitors
The circles in the Theme section open a pre-filled issue (`theme: ocean`). When it is submitted the Action
recolours the profile, comments, and closes the issue. A scheduled run (every 3 hours) reverts it to
`default.json` once `reset_after_hours` has passed. `theme: reset` reverts at once.
Visitors can only change the accent, and only to a preset or a six-digit hex colour.

## Files you may edit
- `theme/README.template.md`: the page layout (`{{tag}}`, `{{swatches}}` etc. are filled in)
- `theme/presets.json`: swatch names and colours
- `theme/src/*.svg`: the artwork. These are generated too, see below

## Changing the artwork or the wording
All text in the artwork is drawn as outlines, so it looks identical on every device (no font needed on the visitor's side).
The artwork is written in `theme/tools/make_src.py`. Edit the wording or layout there, then:

```
pip install fonttools uharfbuzz
python3 theme/tools/make_src.py     # redraws theme/src/*.svg
python3 theme/build.py              # rebuilds README.md + assets/
```

Fonts (all SIL Open Font License, in `theme/tools/fonts`): Cormorant Garamond, Inter, JetBrains Mono.
Keep to the colour names at the top of `make_src.py`, because `build.py` recolours exactly those.
The GitHub Action only runs `build.py`, which needs nothing installed.

## Moving to another account
Copy all files to the new profile repo (`<username>/<username>`), including the `.github/workflows` folder, then run the
**theme** workflow once from the Actions tab. Needs: repo public, Issues on, Actions on. If you push with git, the token
needs the `workflow` scope (uploading through the web page needs nothing extra).
