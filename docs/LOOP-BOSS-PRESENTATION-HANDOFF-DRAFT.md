# LOOP BOSS ↔ Presentation Hub — Draft Handoff Blueprint

**Document ID:** TRTT-PRESENTATION-LOOP-BOSS-DRAFT-001  
**Canonical repository:** TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER  
**Repository ID:** 1475148501  
**Human Owner:** ABU TAHER  
**Status:** DRAFT DESIGN — NO LIVE BLOGGER WRITE — NO MERGE

> HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.

## 1. Purpose and ownership

This repository owns the TRTT Voyage Blogger theme candidate, static-page source, theme package validation and the optional Blogger DRAFT-only article workflow. Publishing Website owns its separate website/editorial source. LOOP BOSS coordinates evidence and task routing; it does not own Blogger content, theme source or publishing accounts.

This is an additive handoff document. It does not import a theme, modify Blogger, publish content, send Telegram messages, sync GitLab, or change live website routing.

## 2. Canonical six-hub routing

| Hub | Canonical repository | Responsibility |
|---|---|---|
| Factory / LOOP BOSS | TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE | Orchestration, task routing, gates and evidence |
| Governance | TRTT-VOYAGE/TheRules | Owner authority, policy, privacy, licence and authorization |
| CRM Product | TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM | Independent CRM product and customer workflows |
| Discovery / Spider Web | TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY | Public repository discovery and provenance-labelled catalogue |
| Publishing | TRTT-VOYAGE/TRTT-Voyage-Publishing-Website | Website, editorial and publishing experience |
| Presentation | TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER | Blogger theme and visual presentation |

The README's hub table is updated in this PR to use current canonical repository identities. Repository links are navigation/ownership references, not proof of API, data, runtime or deployment integration.

## 3. Current theme design baseline

Canonical theme candidate: blogger/theme/TRTT-Voyage-Diamond-Horizon.xml.

- Original TRTT Diamond Horizon theme candidate; the old Mitti/Way2Themes backup is not the active design source.
- Mobile-first, responsive editorial layout with a 1180px content width.
- Brand palette: Pink #E98BAF, Piyaji #B77991, Kathali #D6A542, Royal Midnight #11152D, White #FFFFFF; restrained Cyan #67E8F9 and Diamond Gold #FFD700.
- Six top-level navigation items: Home, News, Travel, AI, Tools and About.
- Four homepage discovery cards: News, Travel, AI and Tools.
- Travel Booking and Amazon Picks are separate hero actions and standalone pages, not additional top-level menu items.
- Keyboard-operable Dark/Light switch with system default and guarded browser preference storage.
- Diary, My dairy and THINKING ROOM are filtered from homepage cards only; underlying posts and label routes are preserved.
- Legacy TRTT News24BD chips are hidden without changing stored labels.
- PageList1 and Profile1 are hidden without deleting widgets; ReportAbuse1 remains.
- Complete Blogger Blog1 post/comments/comment-form/pagination/feed/status/next-previous/metadata structure is preserved.
- Twenty observed Blogger widget IDs are preserved.
- Seven prepared static-page sources: Travel Booking, Amazon Picks, About, Privacy, Disclaimer, Affiliate Disclosure and Contact.
- Current Owner-supplied affiliate snapshots remain in this repository's data sources. The blueprint does not copy raw partner URLs into CORE or invent redirects, prices, availability, commission or product claims.

## 4. Publishing and content boundaries

- This repository is a Blogger-ready source package, not proof of a live Blogger installation.
- Static-page source files do not create Blogger pages automatically.
- The package does not provide live flight/hotel inventory, checkout, payment processing, affiliate conversion reporting or commission analytics.
- Preserve all existing Blogger posts, pages, labels, layout and widget configuration.
- Keep personal diary, family/personal experiments and Thinking Room material off the public homepage.
- Do not add personal contact details or guessed social URLs.
- Preserve the Owner's current Diamond Horizon theme freeze and the 2–3 new news articles identified by the Owner; do not rewrite, delete, re-date, re-label or republish them during theme adaptation.
- Never expose Blogger blog IDs, OAuth credentials, refresh tokens, GitLab tokens or other secrets.

## 5. Draft-only Blogger workflow

The optional workflow can create Blogger article DRAFTS only after an Owner-merged change adds an HTML article under blog/drafts/*.html and all four required secrets are configured:
- BLOGGER_BLOG_ID
- BLOGGER_CLIENT_ID
- BLOGGER_CLIENT_SECRET
- BLOGGER_REFRESH_TOKEN

If any required secret is absent, draft creation must safely skip. If draft creation runs, the script must validate the article, check duplicate titles, create with isDraft=True and read back the post ID, title, exact content and DRAFT status. It never publishes and never sends Telegram.

This GitHub Draft PR does not execute the Blogger API workflow or verify secret availability.

## 6. Safe validation

The source tree contains .github/workflows/validate.yml, whose contents specify:
- pull_request and push to main triggers;
- contents:read permission;
- Python 3.12;
- scripts/validate_blog_package.py;
- validate-only checks for blog/drafts/*.html;
- python -m unittest discover -s tests -v.

**Current GitHub Actions state overrides file-presence assumptions:** the Actions workflow API reports the Validate TRTT Voyage Blogger Package workflow as state DELETED. No pull_request run was returned for this Draft PR. Therefore the package validator and unit tests are **NOT TESTED on this exact PR head**. Do not treat the workflow file's presence as an active workflow, and do not manually dispatch or re-enable it under this PR.

A Draft PR may run workflows only when GitHub reports the workflow as active and the event is accepted. If the Owner later authorizes workflow restoration, the safe expected validation remains the offline package validator, draft HTML validate-only checks and unit suite.

A successful package validator or unit suite would not prove Blogger's proprietary compiler, theme import, Layout editor, static-page installation, real comments/pagination, live routes, browser/device rendering, affiliate redirects or production deployment.

Required status vocabulary: PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, WAITING FOR OWNER.

## 7. Release gates

Before any live theme import:
1. Owner exports the current live Blogger XML.
2. Existing widget IDs, layout placements, menu settings, page URLs and comments/pagination behavior are recorded.
3. Current post inventory is rechecked; the older 111-post figure is not a current verified count.
4. The new XML is compared against the 20 observed widget IDs.
5. Owner separately authorizes import.
6. Blogger Layout, comments, pagination, labels, search pages, mobile and desktop rendering are checked.
7. A pre-import XML rollback copy is retained.

No live theme import, page installation, live publication, Telegram delivery, DNS/routing change, payment/checkout or production deployment is authorized by this Draft.

## 8. Command Center memory trace

The Presentation repository instructions request a matching append-only entry in the Command Center memory log and HTML trace. The Command Center repository has a separate trigger/approval gate. That external memory/HTML write is therefore **WAITING FOR OWNER** and is not claimed complete by this PR. No private personal information is copied into this public document.

## 9. Owner-only lifecycle

This PR and all work in the Draft-only programme remain OPEN / UNMERGED. No auto-merge, ready-for-review transition, live Blogger write or deployment. The Owner decides future merge order.

**HUMAN LEADS. AI ASSISTS. GITHUB PROVES. NO CHEATING.**
