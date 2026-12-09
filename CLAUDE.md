# Project: short-form video agency for e-commerce brands

This repo is the workspace for the founder's agency.

**Before doing any work, read `BUSINESS_PLAN.md`.** It has the founder's profile,
budget, goals and ground rules, plus the decisions made so far. Keep its Status and
Decisions log up to date when something changes.

## Agent team (`.claude/agents/`)
| Agent | Use it for |
|---|---|
| `lead-scout` | Finding and qualifying brands → `leads/prospects.csv` |
| `outreach-writer` | Personalized, compliant DMs and emails → `sales/drafts/` |
| `creative-strategist` | Hooks, scripts and video briefs → `content/briefs/`, `clients/<brand>/briefs/` |
| `sales-closer` | Call briefs, proposals, agreements → `clients/<brand>/` |
| `client-ops` | Onboarding, weekly reports, billing, business admin → `clients/`, `ops/` |

## Where things live
- `playbook/LAUNCH.md`: the 30-day launch checklist
- `sales/`: offer and pricing, outreach scripts, call script, agreement template
- `leads/`: prospect list and qualification rules
- `content/`: video brief template and spec-work briefs
- `ops/`: onboarding, business setup, revenue log
- `site/`: agency landing page
- `research_notes/` and `reports/`: research behind the plan

## Rules
- Never put passwords, client logins or API keys in this repo.
- Outreach is drafted by agents and sent by the founder personally. Follow the
  compliance rules in `sales/outreach-scripts.md`.
