undefined

## Operational Contract — Blogger Theme & Presentation

**System role:** presentation layer for the TRTT Voyage Blogger experience. This repository owns theme source, responsive layout, navigation, design tokens and theme-package validation; editorial content creation and publishing governance remain separate.

### Theme change lifecycle
1. Inspect the current XML theme, widget IDs, layout assumptions, assets and existing validation scripts.
2. Define the visual or compatibility change and list affected templates/widgets.
3. Work on a feature branch; preserve existing widgets, page routes and content unless the Owner explicitly authorizes a change.
4. Implement the smallest scoped theme change.
5. Run python scripts/validate_blog_package.py and python -m unittest discover -s tests -v when applicable.
6. Review XML, links, responsive behavior, accessibility, script safety and the complete diff.
7. Prepare a PR with screenshots or test evidence where available; wait for Owner review and merge.

### Input / output contract
- **Inputs:** approved design requirements, current theme XML, verified navigation map, design tokens and documented Blogger constraints.
- **Outputs:** versioned theme source, validation results, change notes and a review-ready PR.
- **Not implied:** live Blogger installation, page creation, Layout edits, theme publication, DNS changes or production deployment.

### Quality and preservation gates
Preserve existing post/page content and widget identities. Check mobile/desktop layout, keyboard access, color contrast, safe script behavior, links and XML validity. Mark visual checks NOT TESTED when no browser/device evidence exists. Use IMPLEMENTED, PARTIAL, PLANNED, NOT TESTED or BLOCKED for capability status.

### Owner approval
Export/backup the current live Blogger theme before any live replacement. Owner approval is required for Blogger API access, credentials, theme installation, layout/page mutation, publishing or production changes. A passing local validator does not prove the live blog changed.
