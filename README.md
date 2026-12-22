# Writing tools UI review

[Open the screen galleries](https://markbeachill.github.io/ui-review/)

- [Writing Doctor](ui-review/writing-doctor/index.html)
- [TutorPrompts and Draft Desk](ui-review/tutor/index.html)
- [Sports Reporter](ui-review/sports-reporter/index.html)
- [Reflective Writer](ui-review/reflective/index.html)

All captures use fictional examples. Desktop views use simulated local storage. Select a screenshot to see it at full size. The HTML indexes and image manifests are generated from the products' shared review tooling.

## Updating one product on Windows

Use the product checkout containing Review-UI.cmd and Copy-to-Website.cmd. The label review changes must be present in your checkout. Open Command Prompt there. Use Node 22 or later, Python 3.10 or later, Edge or Chrome, Git and GitHub CLI. Sign in with gh auth login if needed.

1. Run `Review-UI.cmd --size all` to capture all four views. Inspect `Label review\index.html` and `Label review\captures.csv`. Fix failures before copying.
2. Run `Copy-to-Website.cmd` to stage a local copy. Inspect the pictures in `Label review\website\ui-review`.
3. Run `Copy-to-Website.cmd --github markbeachill/ui-review` and verify the destination before typing PUBLISH. Check the Pages deployment after the push.

Keep Pages configured to deploy from main, / (root). Keep the root and product index pages in place. The copier checks existing files against gallery-files.json before updating a product. Keep private diagnostics, notes, prompts, drafts, comparison images and review.json in the product workspace.

For an offline preview, open index.html from a local copy. No build tools are needed to view the site.
