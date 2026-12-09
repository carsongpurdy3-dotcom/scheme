# Leads

`prospects.csv` is the master list of brands we might work with. The `lead-scout` agent
adds rows. The founder and the `outreach-writer` agent update `status`.

## Who qualifies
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

## Columns
| Column | Meaning |
|---|---|
| brand | Brand name |
| website | Shop or website URL |
| tiktok | TikTok handle or shop link |
| instagram | Instagram handle |
| category | Product category |
| est_monthly_sales | Rough estimate, and where it came from |
| observation | One specific weakness or opportunity in their content (used for personalization) |
| contact_name | Founder or marketing contact, if public |
| contact_channel | email / tiktok_dm / ig_dm / linkedin |
| contact_detail | Public business email or profile URL |
| status | new → drafted → contacted → replied → call_booked → pilot → retainer, or lost / opted_out |
| last_touch | YYYY-MM-DD of last message |
| next_step | What happens next, and when |
| notes | Anything else |

**Opt-outs:** if anyone asks not to be contacted, set `status` to `opted_out` and never
contact them again.
