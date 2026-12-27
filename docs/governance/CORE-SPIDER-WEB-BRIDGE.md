# CORE ↔ Presentation Hub — Spider Web Bridge

**Status:** OPEN FOR OWNER REVIEW — NOT ONBOARDED  
**Scope:** Documentation-only, repository-local bridge and navigation record.

## Control plane

- **Central Boss / control hub:** [TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE)
- **Permanent Mother ledger:** [CORE PR #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682) — must remain OPEN / DRAFT / UNMERGED.
- **Direct Parent / central bridge:** [CORE PR #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) — OPEN; lineage/navigation reference only.

## Six canonical Operating Hubs

| Hub | Repository | Responsibility | Current bridge PR |
|---|---|---|---|
| Factory / CORE | [TRTT-LOOP-BOSS-CORE](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE) | Orchestration and control plane | [#773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) |
| Governance | [TheRules](https://github.com/TRTT-VOYAGE/TheRules) | Governance and policy | [#281](https://github.com/TRTT-VOYAGE/TheRules/pull/281) |
| CRM Product | [TRTT-LOOP-BOSS-CRM](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM) | CRM and customer workflows | [#78](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CRM/pull/78) |
| Discovery | [TRTT-LOOP-BOSS-DISCOVERY](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY) | Repository discovery and Spider Web | [#724](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-DISCOVERY/pull/724) |
| Publishing | [TRTT-Voyage-Publishing-Website](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website) | Editorial and publishing handoff | [#266](https://github.com/TRTT-VOYAGE/TRTT-Voyage-Publishing-Website/pull/266) |
| Presentation | [Blogger Theme Design Center](https://github.com/TRTT-VOYAGE/TRTTVOYAG-BLOG-THEME-DESIGH-TEST-AND-DAILY-UPDATE-CENTER) | Theme source, design tokens and presentation | This PR |

## Bridge contract

- This repository is the **Presentation** hub. It owns Blogger theme candidates, design tokens, navigation and offline package validation.
- CORE is the central coordination/control hub. This document provides repository-local navigation and governance traceability between this hub and CORE.
- The relationship is documentation/navigation only. It does **not** establish an API, shared database, code dependency, credential sharing, automated synchronization, runtime integration, deployment coupling, or live Blogger installation.
- No private data, secrets, Blogger credentials, or personal records are included.
- TheRules policy remains subject to its stated review/Owner-approval status; this record does not imply policy acceptance.

## Acceptance and verification

- [ ] Owner review and merge of this PR.
- [ ] Read back this file from the default branch after Owner merge.
- [ ] Verify both directions: this repository PR links to Mother #682 and Parent CORE #773; Mother #682 records this exact PR.
- [ ] Run applicable repository validation/tests for any future implementation changes.

**Connection status: NOT VERIFIED / NOT ONBOARDED** until the acceptance and evidence steps above are complete. No tests or runtime checks are claimed by this documentation-only change.

## Lineage and authority

- **Direct Parent:** [CORE #773](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/773) — cross-repository lineage/navigation only; no code dependency is implied.
- **Mother:** [CORE #682](https://github.com/TRTT-VOYAGE/TRTT-LOOP-BOSS-CORE/pull/682).
- The Owner retains all review and merge authority. The assistant does not merge this PR.
