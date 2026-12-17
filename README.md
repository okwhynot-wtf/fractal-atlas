# Fractal Atlas

The portfolio for Matt Scherf / okwhynot-wtf’s spatial fractal projects. This repository indexes canonical projects; it does not replace or redeploy them. No dependencies beyond Python 3.10+ for builds, and no tracking, backend or embedded WebGL.

## Preview and test

    python3 build.py
    python3 check.py
    python3 -m http.server 8000 --directory dist

Open http://localhost:8000. Use `python3 check.py --external` for a live outbound link audit; GitHub may rate-limit automated checks, so this is an explicit check, not a flaky merge gate.

## First GitHub Pages release

1. Create the standalone public repo `okwhynot-wtf/fractal-atlas` (no other repo is touched).
2. Push this source directory on `main`; the downloadable package includes an optional prebuilt `dist` for offline preview, but do not commit it.
3. **Settings → Pages → Build and deployment → Source: GitHub Actions**. Run **Check and publish Fractal Atlas** from Actions if the initial workflow ran before Pages was configured.
4. Check the homepage, one project page and a demo handoff at `https://okwhynot-wtf.github.io/fractal-atlas/`.
5. If desired, require the build check via branch protection. This file ships the checks, not a rule already configured in GitHub.

## Capture → curate → publish

- **Capture privately:** save the exact recipe/commit, seed, one still and a reproducible view. Export browser-local collections. Keep personal archives and the private Learning Lab out of this repo.
- **Curate:** give each construction one stable slug. New renders and parameter variants stay with their parent. A different rule or distinct result can get its own card. Use one card in the public repo; do not auto-import every upstream commit or speculative draft.
- **Write:** copy a comparable file from `projects/*.md`. The front matter uses JSON between delimiters, so it needs no YAML dependency; the paragraph after front matter is the public pitch. Record class, one compact rule, a concrete scope/evidence statement and canonical links. Prefer pinning new mathematics to a release or commit. For the present edition several links intentionally follow living public references. Repository links are omitted for private projects.
- **Illustrate:** add a verified reuse-safe `assets/slug.webp` and credit it in `assets/images.json` with the original project still URL. Otherwise the build generates a labelled editorial illustration. No Parallax media is republished.
- **Review:** branch, make the card, build, verify links and mobile layout, then open a pull request. Check the formula against the exact source, avoid presenting bounds as equalities, distinguish finite renders from infinite claims, and mark independent review and historical originality accurately. Merge to main to publish. No public deployment happens for a pull request.
