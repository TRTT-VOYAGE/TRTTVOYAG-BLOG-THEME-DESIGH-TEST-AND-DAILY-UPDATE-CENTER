# Six-Hub Presentation Interface — TRTT Voyage Blogger Theme Design Center

**Hub:** Presentation  
**Canonical repository:** `TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER`  
**Authorization:** `TRTT-GUP-SPIDER-WEB-ECOSYSTEM-002`  
**Status:** Documentation contract only; no theme, Blogger or production change.

## 1. Responsibility

This repository owns Blogger theme source, design tokens, responsive layout, navigation/menu, UI assets, theme-package validation and presentation documentation.

It is not the canonical editorial source or the publishing control plane. The Publishing hub owns editorial content and the publishing handoff; the Presentation hub owns the theme and presentation layer.

## 2. Six-hub relationship map

| Hub | Repository | Presentation relationship |
|---|---|---|
| Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Defines policy, privacy, provenance and Owner approval |
| Factory / OS-AI | [DR-DK SOVEREIGN AI OS](https://github.com/TRTT-VOYAGE/DR-DK-SOVEREIGN-AI-OS) | Prepares scoped engineering plans and PR evidence |
| Discovery | [Discovery Hub](https://github.com/TRTT-VOYAGE/TRTT-VOYAGE-DISCOVERY-HUB) | Lists public repository identity and relationship evidence |
| CRM Product | [TRTT-CLIENTFLOW](https://github.com/TRTT-VOYAGE/TRTT-CLIENTFLOW) | Independent product UI/runtime; no theme dependency implied |
| Publishing | [TRTT Voyage Publishing Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Owns editorial source and publishing handoff |
| Presentation | This repository | Owns Blogger theme and visual presentation source |

These are public navigation and responsibility links, not runtime dependencies.

## 3. Change contract

Before a theme change:
1. Inspect the current XML theme, widget IDs, page routes, assets and layout assumptions.
2. Identify affected templates/widgets and the exact source paths.
3. Preserve existing content, routes and observed widget identities unless the Owner explicitly authorizes a change.
4. Use a scoped feature branch and a focused repository-specific PR.
5. Record validation honestly and wait for Owner review/merge.

The current repository instructions identify 20 observed Blogger widget IDs and require preservation. The live Blogger theme, Layout and page installation remain outside GitHub-source changes.

## 4. GUP / Spider Web interface

GUP may consume public repository metadata, README/instruction files, theme-source paths and documented validation evidence to prepare a bounded proposal. Spider Web may expose a public directory link to this repository.

No system may infer from a branch, PR, screenshot or directory listing that the theme has been imported, that Blogger pages have been installed, or that the live site has changed.

## 5. Safety and release boundary

- No live Blogger theme import, page/layout mutation, Blogger publication, Telegram delivery, DNS change or production deployment without separate explicit Owner approval.
- Never expose Blogger OAuth secrets, tokens, cookies, private drafts or personal data.
- Preserve the existing theme freeze and Owner-identified news articles.
- Keep the approved TRTT palette and existing public brand links; do not invent URLs.
- A GitHub merge does not prove Blogger runtime behavior.

## 6. Test status for this change

Under authorization `TRTT-GUP-SPIDER-WEB-ECOSYSTEM-002`, no tests, CI, workflow dispatch, browser checks, crawler runs or runtime validation are executed. Record **NOT RUN — OWNER INSTRUCTION** / **NOT TESTED**.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
