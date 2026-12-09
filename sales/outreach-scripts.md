# Outreach scripts

Everything in [brackets] gets personalized from `leads/prospects.csv`, especially the
`observation` column. Never send a message that could go to any brand.

## Compliance rules (read first)
- **Cold email (CAN-SPAM):**
  - Use a real From name and an honest subject line.
  - Include the agency's **physical mailing address**. A PO box or registered virtual
    mailbox works.
  - Include a line like "Not interested? Reply 'no' and I won't email again."
  - Honor opt-outs right away by setting status to `opted_out`.
- **No automated or bulk texts or calls to cell phones (TCPA).** Phone calls only after
  they've asked for one.
- **DMs:** send them by hand, within platform limits. TikTok allows about 50 a day.
  No bots or fake accounts.
- **Never invent clients, results or numbers.** Until real case studies exist, call
  samples "spec work."
- Use a separate domain for cold email (for example `get[agency].com`), warm it up before
  sending, and keep it to about 20–30 personal emails a day per inbox.

---

## 1. TikTok / Instagram DM (sample video opener)
> Hey [Name], I've been using [product] and love it. I noticed [observation, e.g. "the
> top listing only has 2 videos, both without a hook in the first 2 seconds"].
>
> I made a quick 20-second spec video for it, no strings attached. Want me to send it
> over?

**If yes:** send the video plus:
> Here it is. I'd test 2–3 different openings on this. I do this for TikTok Shop brands:
> 10 videos with hook testing in 30 days. Happy to share how it works if you're curious.

## 2. Cold email (teardown opener)
**Subject:** [Brand]'s [product] videos, 3 quick ideas

> Hi [Name],
>
> I make short-form videos for TikTok Shop brands. I watched [Brand]'s recent videos and
> noticed [observation].
>
> I recorded a 2-minute breakdown with 3 hooks I'd test for [product]: [link]
>
> If it's useful, I run a 30-day pilot: 10 videos, each product tested with different
> hooks, $1,500 flat. Worth a 15-minute call?
>
> [Your name]
> [Agency] · [website]
> [Physical mailing address]
> Not interested? Reply "no" and I won't email again.

## 3. LinkedIn (for founders and marketing leads)
> Hi [Name], I make short-form video for e-commerce brands on TikTok Shop. I noticed
> [observation] and put together a few hook ideas for [product]. Mind if I send them?

## Follow-ups (same thread, short)
- **Day 3:** "Hey [Name], bumping this up. Happy to just send the sample/breakdown, no call needed."
- **Day 7:** One new value point: "Saw [competitor] is getting traction with [format].
  Here's how I'd adapt it for [product]."
- **Day 14 (last one):** "I'll stop here. If short-form video becomes a priority, I'm
  around. Good luck with [product]!"

Then set status to `lost`, or put it in `next_step` to try again in 60–90 days if they
said "not now."

## Reply handling
| They say | You say |
|---|---|
| "How much?" | Give the pilot price straight, then: "Most brands start with the pilot to see if the videos sell before committing." |
| "We already have a creator/agency" | "Makes sense. Most brands I talk to want more hook variations to test. Want 2 spec videos to compare side by side?" |
| "Not right now" | "Totally fair. Mind if I check back in [month]?" Note it in `next_step`. |
| "Send more info" | One short paragraph + one sample + a booking link. No PDFs. |
| "Stop" / "No" | "Understood, I won't reach out again." Set status to `opted_out`. |

## Daily targets (launch phase)
- 20–30 new personalized messages plus all follow-ups due.
- Track it all in `leads/prospects.csv`.
