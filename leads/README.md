# Leads

`prospects.csv` is the master list of prospects in all three segments (brands, local businesses, creators). The `lead-scout` agent
adds rows. The founder and the `outreach-writer` agent update `status`.

## Who qualifies
Every lead must be able to pay **and** have a visible gap in its short-form video.

### Segment `brand`: online brands
A good-fit brand:
- Sells physical products on **TikTok Shop and/or Shopify** in our target categories.
- Shows signs of real sales, roughly **$10k–$200k a month**: sales counts on TikTok Shop,
  reviews, active ads, or estimates from a lead tool.
- Has **weak content**: few videos, poor or missing hooks, static images, no creators,
  or the same video posted over and over.
- Has a **reachable decision-maker**: founder, marketing lead, or a public business email.

Skip these: dropshippers, tiny Etsy/print-on-demand shops, brands with an in-house team
posting daily, and restricted categories (weapons, adult content, vapes, unproven
health claims).

### Segment `local`: local businesses
- In the founder's city/region (see `BUSINESS_PLAN.md`), or any US city for remote work.
- Good margins and visual services: med spa, salon, barber, gym or studio, restaurant,
  dentist, home services.
- Signs they can pay: a real storefront, 50+ Google reviews, ads running, or several staff.
- Content gap: last post over 2 weeks old, photos only, no Reels/TikTok, or low engagement.

### Segment `creator`: creators
- About 10k–500k followers, or a podcast/YouTube channel posting regularly.
- Signs they can pay: sponsors, a product or course, coaching, or an editor they've
  posted a job for.
- Content gap: long videos with few or no clips, weak hooks, no captions, or posting
  on only one platform.

## Columns
| Column | Meaning |
|---|---|
| segment | `brand`, `local` or `creator` |
| brand | Business, brand or creator name |
| website | Shop or website URL |
| tiktok | TikTok handle or shop link |
| instagram | Instagram handle |
| category | Product category, business type or creator niche |
| city | City/state (local), otherwise blank |
| est_monthly_sales | Rough sales estimate (brands), review count (local) or audience size (creators), and the source |
| observation | One specific weakness or opportunity in their content (used for personalization) |
| contact_name | Founder or marketing contact, if public |
| contact_channel | email / tiktok_dm / ig_dm / linkedin / walk_in / youtube_email |
| contact_detail | Public business email or profile URL |
| status | new → drafted → contacted → replied → call_booked → starter (pilot/starter month/first clips) → retainer, or lost / opted_out |
| last_touch | YYYY-MM-DD of last message |
| next_step | What happens next, and when |
| notes | Anything else |

**Opt-outs:** if anyone asks not to be contacted, set `status` to `opted_out` and never
contact them again.
