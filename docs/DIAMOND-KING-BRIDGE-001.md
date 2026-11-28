# Diamond King Bridge — TRTT Voyage Blogger Publishing Module

**Project:** DR-TRTT-OPS-001  
**Module:** blog-publishing  
**Human Owner:** Diamond Raja  
**AI collaborator:** Diamond King (ChatGPT)  
**Status:** Source-level repository connection; no runtime synchronization.

## Connected repositories
- [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6) — canonical project memory, decisions, governance and registry.
- [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey) — Learning Universe, Idea Universe and curated learning artifacts.
- [Travelpayout](https://github.com/TRTT-VOYAGE/Travelpayout) — authoritative Travelpayout partner catalog and outbound referral hub.
- [Amazon Picks](https://github.com/TRTT-VOYAGE/AMAZON) — authoritative six-item Amazon allowlist and referral UI.
- [TRTT Blogger Package](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG) — Blogger theme candidate, static page sources, publication policy and draft-only workflow.

## Source-of-truth boundaries
- This repository owns the Blogger theme candidate, Blogger page source fragments, content standards, draft validator and Blogger DRAFT automation.
- Travelpayout's main branch remains authoritative for partner data. This repo stores a reconciled publication snapshot only.
- AMAZON main remains authoritative for the six approved product names and URLs. This repo stores a publication snapshot only.
- Command Center main remains authoritative for cross-project memory, decisions and project governance.
- Learning Journey main remains authoritative for its learning and idea content.

## Shared record contract
Cross-repository references may identify project code, system ID, record type/ID, title, owner, status, source repository/path/commit, evidence URLs, update time and visibility. Do not copy private chats, secrets, sensitive personal data or unrelated personal content.

## Synchronization and safety
- Bridge mode is manual, version-controlled references and reviewed data snapshots.
- No automatic repository replication, webhook, background agent or ChatGPT Memory↔GitHub synchronization is implemented.
- No raw private ChatGPT conversation is copied into this repository.
- No FlightScoutPro assets, secrets or blog identifiers are used.
- Blogger API credentials are optional GitHub Actions secrets and are never read/displayed by the source validation workflow.
- Blogger API workflow may create only verified DRAFTS. It never publishes and never sends Telegram.
- Live theme import, static page installation, live publication, production deployment, DNS/security changes and account permission changes require separate Owner approval.

## Operational rule
Every substantive task must be recorded append-only in this repository's docs/BUILD-LOG.md and in the Command Center memory log/HTML trace. Preserve previous records.


## Final central bridge merge — 2026-11-28

The Command Center fifth-module bridge PR #112 has merged to main at `6eb0cc4fc0b2445a596e7823a89a026db2d065c5`. The central machine-readable registry now includes TRTTVOYAG-BLOG as module five. This is a manual version-controlled source bridge, not automatic synchronization. Blogger theme import and page installation remain NOT TESTED.


## Diamond Horizon theme memory application — 2026-11-28

The canonical Blogger theme incorporates the Command Center Diamond Horizon design source recorded in Cocvghuj-trtt-news-bot PR #141 (merge commit `289416b757a5fc6e3b9f7c6c6ab8b06171d7970b`). The separate Command Center Mitti backup remains a rollback archive and is not the Diamond Horizon design. The package retains its full Blog1 implementation and all 20 widget IDs; both previous theme variants are archived for traceability. This is a source change only, not a live Blogger import.
