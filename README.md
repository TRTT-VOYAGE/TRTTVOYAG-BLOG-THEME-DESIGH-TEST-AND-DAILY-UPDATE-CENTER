# TRTT Voyage — Blogger Publishing Package

> **Original Owner request (preserved):** "Make is ready for blog. Do all, follow the rules.no bug, use new teavelpayout and amazon link etc. Took your time, i need it hunders"

**Brand:** TRTT Voyage — From Vision to Global Brand! Explore Beyond. Discover Everything.  
**Motto:** ONE TEAM. ONE VISION. ONE JOURNEY.  
**Official website:** https://www.trttvoyage.com/

This repository is the Blogger-ready source package for the TRTT Voyage publication. It contains an original Diamond Horizon theme candidate, copy-ready Blogger static pages, reconciled Travelpayout and Amazon affiliate catalogs, offline validation, and an optional Blogger API workflow that can create verified DRAFTS only.

## Included

| Area | Source | Purpose |
|---|---|---|
| Blogger theme | blogger/theme/TRTT-Voyage-Diamond-Horizon.xml | Original TRTT Diamond Horizon template candidate |
| Static pages | blogger/pages/ | Travel Booking, Amazon Picks, About, Privacy, Disclaimer, Affiliate Disclosure and Contact |
| Travel partner data | data/travelpayout-partners.json | 40 active Owner-supplied Travelpayout placements |
| Amazon data | data/amazon-picks.json | Exactly six Owner-approved Amazon items |
| Draft validation | scripts/create_blogger_html_draft.py | Validates article HTML and optionally creates a Blogger DRAFT |
| Package validation | scripts/validate_blog_package.py | Offline checks for theme, pages, links and privacy boundaries |
| Tests | tests/ | Dependency-free regression tests |
| CI | .github/workflows/validate.yml | Runs package validation on PRs and main pushes |

## Navigation prepared for Blogger

1. Home
2. News
3. Travel
4. AI
5. Tools
6. Amazon Picks
7. Travel Booking
8. About

Theme page paths: /p/amazon-picks.html, /p/travel-booking.html and /p/about-us.html. Create the Blogger static pages with matching slugs, then confirm final URLs in Blogger before installing the theme. The menu does not create pages automatically.

## Affiliate catalogs

### Travelpayout
- 43 Owner-supplied source entries were reconciled.
- 40 active placements are included.
- 3 GigSky placements are excluded from the active page, following the later Owner direction.
- Exact supplied short URLs and full tracking URLs are retained in the JSON source data.
- Marker 787950 and tracking parameter trs=606759 are retained where supplied.
- No hotel partner URL was present in the source register, so no hotel card is invented.
- Redirect destinations, campaign validity, marker attribution, current program status, availability and commissions remain NOT VERIFIED.

### Amazon
Exactly six Owner-supplied items are included. Names and short URLs are preserved. No prices, ratings, product images, stock claims or product specifications are invented. The label "Unknown books" remains as supplied.

### Public-page behavior
Affiliate links use rel="sponsored nofollow noopener noreferrer" and open in a new tab. Disclosures appear near the catalogs. Visitors complete transactions on the third-party provider's own site.

This package is an outbound referral directory. It does not provide live fare search, hotel inventory, booking checkout, payment processing, conversion analytics or commission reporting.

## Theme design and preservation
- Original TRTT Diamond Horizon theme source; not the old Mitti/Way2Themes backup.
- Palette: #E98BAF, #B77991, #D6A542, #11152D, #FFFFFF, with restrained #67E8F9 and #FFD700 accents.
- Mobile-first, responsive, system fonts, no external CSS/JavaScript library.
- Preserves 20 observed Blogger widget IDs.
- Includes a complete Blog1 widget path for posts, comments, comment form, pagination, feed links, status messages, next/previous navigation and post metadata JSON; unused ad, Disqus and social-share includes are removed.
- Thinking Room and personal diary content remain separate.
- Footer contains only the verified public WhatsApp Channel, Telegram Channel and Buy Me a Coffee links. No personal WhatsApp number, personal LinkedIn profile or unverified Pinterest URL is included.
- No redirect, auto-publish, delete behavior, eval(), location.href or secret values.

## Local validation
Python 3.12 or later; standard library only:
- python scripts/validate_blog_package.py
- python -m unittest discover -s tests -v

The Blogger API client is installed only by the optional draft workflow when the required secrets are configured.

## Blogger DRAFT workflow
When an Owner-merged change adds an HTML article under blog/drafts/*.html, the workflow checks whether these exact GitHub Actions secrets are configured:
- BLOGGER_BLOG_ID — TRTT Voyage blog only
- BLOGGER_CLIENT_ID
- BLOGGER_CLIENT_SECRET
- BLOGGER_REFRESH_TOKEN

If any are missing, draft creation is skipped and reported; no post is created. If all are configured, the script validates the article, checks for duplicate titles, creates with isDraft=True, and reads the post back to verify ID, title, exact content and DRAFT status. It never publishes and never sends Telegram messages.

Each article must include exactly one H1, at least six H2 sections (five main sections plus FAQ), marker 787950, https://trttvoyage.com, at least one real HTTPS image with descriptive alt text, affiliate disclosure when relevant, safe HTML and HTTPS links. Placeholder images are rejected.

## Release boundaries
- This repository does not directly change Blogger Theme, Layout, page settings or existing posts.
- Do not replace the live theme until the Owner has exported the current Blogger XML and recorded the existing widget/layout configuration.
- Preserve all existing Blogger posts and pages; 111 was an earlier Owner-provided inventory figure, not a current verified count.
- Blogger theme import, static-page installation, live publication, DNS and production routing remain explicit Owner-approved actions.
- Do not claim Blogger API access or secret availability until a real workflow run verifies it.
- GitHub Pages/Vercel deployment is not configured by this repository.

See docs/RELEASE-CHECKLIST.md, docs/INTEGRATION-BOUNDARIES.md and docs/BUILD-LOG.md.

**TRTT Voyage — ONE TEAM. ONE VISION. ONE JOURNEY.**


## Diamond King multi-repository bridge

This Blogger module is connected to the TRTT Voyage project through manual, version-controlled references. The Command Center remains the canonical memory and governance hub. The authoritative affiliate source catalogs remain in their own repositories.

- [Diamond King Command Center](https://github.com/TRTT-VOYAGE/trttvoyage-diamond-king-chatgpt-6)
- [Learning Journey](https://github.com/TRTT-VOYAGE/diamond-raja-diamond-king-learning-journey)
- [Travelpayout](https://github.com/TRTT-VOYAGE/Travelpayout)
- [Amazon Picks](https://github.com/TRTT-VOYAGE/AMAZON)
- [Bridge specification](docs/DIAMOND-KING-BRIDGE-001.md)

This is not automatic data synchronization or ChatGPT Memory synchronization.
