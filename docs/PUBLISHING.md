# Publishing This Repository on GitHub

Follow these steps once. Replace `YOUR-USERNAME` and `lumen-deep` as you like.

## 0. Before you publish: fill in the placeholders
Search the repo for `YOUR-` and `<your` and replace them:
```bash
grep -rn "YOUR-\|<your" --include="*" . | grep -v node_modules | grep -v ".git/"
```
Typical ones: your GitHub username, your name in `LICENSE`, a contact email in `SECURITY.md` and `CODE_OF_CONDUCT.md`.

**Check for anything private** (personal paths, emails, keys, unreleased third-party images). This repository was generated without secrets, but look anyway before making anything public.

## 1. Create the repository
**Option A: GitHub website**
1. Sign in, click **New repository**.
2. Name: `lumen-deep`. Description: *An audio-haptic game you can play with your eyes closed.*
3. Choose **Public**. **Do not** tick "Add a README", .gitignore or licence (this repo already has them).
4. Click **Create repository**.

**Option B: GitHub CLI**
```bash
gh auth login
gh repo create lumen-deep --public --source=. --remote=origin --description "An audio-haptic game you can play with your eyes closed."
```

## 2. Push the code
From the repository folder:
```bash
git init -b main
git add .
git commit -m "Initial public release: Lumen Deep v15"
git remote add origin https://github.com/YOUR-USERNAME/lumen-deep.git   # skip if you used gh above
git push -u origin main
```

## 3. Turn on GitHub Pages (so people can play it)
1. Repository **Settings** then **Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The included workflow `.github/workflows/pages.yml` publishes `index.html` on each push to `main`.
4. After the first run, the game is live at `https://YOUR-USERNAME.github.io/lumen-deep/`. Put that link in `README.md`.

## 4. Repository settings worth switching on
- **About** panel: description, website (the Pages URL), topics: `accessibility`, `audio-game`, `blind-gamers`, `haptics`, `webgl`, `web-audio`, `game-design`, `erasmus-mundus`.
- **Issues** on; **Discussions** on (optional, good for playtest feedback).
- **Security** then **Private vulnerability reporting** on.
- **Branches**: protect `main` (require a pull request and passing CI).
- **Social preview:** upload `docs/img/04-play-arrows.png`.

## 5. Make a first release
```bash
git tag -a v15.0.0 -m "Lumen Deep v15"
git push origin v15.0.0
gh release create v15.0.0 --title "Lumen Deep v15" --notes-file CHANGELOG.md
```
(Use the website's **Releases** page if you do not use `gh`.) Attach `index.html` as a release asset so people can download the single file.

## 6. Already have a private repo? Make it public
**Settings** then scroll to **Danger Zone** then **Change repository visibility** then **Public**. Read the checklist in step 0 first: history becomes public too.

## 7. After publishing
- Check the Pages link on an Android phone.
- Share the playtest call (see [PLAYTEST_PROTOCOL.md](PLAYTEST_PROTOCOL.md)) with blind-gaming communities, respectfully and with compensation.
- Keep [CHANGELOG.md](../CHANGELOG.md) updated for every release.
