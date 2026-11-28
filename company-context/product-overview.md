# Punchline Platform — Product Overview

**The complete guide to what the Punchline Platform is, how it works, and where it's going.**

---

## What is the Punchline Platform?

The Punchline Platform is Dad Jokes Co.'s flagship subscription product. Think **"Spotify for dad jokes, with a writers' room on call."** It delivers a curated daily joke across SMS, podcast, newsletter, and a dedicated app — plus a searchable archive of every joke we've ever shipped, and a button to ask one of our writers for a custom joke when the moment calls for it.

### Core value proposition

**For dads, granddads, and step-dads who want fresh, audience-appropriate material to deploy with confidence,** the Punchline Platform **delivers a curated daily joke, a context-aware archive, and a writers' room you can ask for help.** Unlike Pun & Done Inc. (cheap, low-quality, no support) or a £6.99 joke book (static, untargeted, no updates), the Punchline Platform **gives you the right joke for the right audience at the right moment — every day, for less than a coffee a week.**

---

## Product Philosophy

### Key principles

**1. Curation over volume.**
We ship ~280 new jokes per month, not 28,000. Every one passes Cringe Sign-off. Subscribers should never feel they're scrolling through filler.

**2. Audience-aware by default.**
A joke for a two-year-old isn't a joke for a teenager. Filters, recommendations, and "ask the writers' room" all assume you have a specific dad in front of a specific audience.

**3. Meet the dad where he is.**
SMS for the dad who doesn't open apps. Podcast for the commute. Newsletter for the Sunday-morning coffee. App for the power user. One subscription, four delivery modes.

**4. The groan is the product.**
We are not chasing belly laughs. A groan from a teenager and a giggle from a toddler in the same moment is the gold standard. Design accordingly.

**5. Real writers, not just algorithms.**
We have actual human writers. The "Ask the Writers' Room" feature is what separates us from every AI-generated competitor. Defend it.

---

## Core Features

### 1. The Daily Joke

**What it is:** One curated joke, delivered every morning at 8am (or a user-chosen time) via the channel the subscriber prefers.

**Where it ships:**
- SMS (most popular)
- Push notification
- Email
- In-app

**Differentiation:**
- **Curated, not generated.** Every Daily Joke has been Cringe-Signed-Off.
- **Save in one tap.** Saves go to the subscriber's personal folder for later use.
- **Reply with a reaction.** Subscribers can text back a thumbs-up, eye-roll, or groan emoji to log audience response.

### 2. The Archive

**What it is:** A searchable library of every joke Dad Jokes Co. has ever shipped (currently ~9,500 jokes).

**Search dimensions:**
- Keyword search (basic text search across the joke body)
- Category browse (Animals, Food, Work, etc.)
- Saved folders (subscriber-created)

**Known weaknesses (per user research):**
- Keyword-only search; doesn't understand "moments" like "school run" or "bath time"
- No filtering by audience age
- No "told before" indicator (a major recurring ask)

**Roadmap fixes are in flight — see Roadmap section below.**

### 3. Ask the Writers' Room

**What it is:** A button that lets paid subscribers request a custom joke on a specific theme, audience, or context.

**Current state:**
- Available to all Pro and Family subscribers
- SLA: 72 hours (we miss this ~40% of the time)
- Volume: ~110 requests per week
- Fulfilment: hybrid — first reply often template-driven, follow-up from a human writer

**Known weaknesses:**
- Inconsistent turnaround
- First-response quality is uneven (Frank from user research figured out the system)
- Not surfaced clearly in the app; many subscribers don't know it exists

**This is a strategic feature — it's the human-touch differentiator vs AI competitors. It needs investment.**

### 4. Saved Folders

**What it is:** Subscribers can save any joke into a personal folder for later use.

**Current limits:**
- 50 jokes per folder before performance degrades (known bug)
- No "last told" date stamp (the most-requested feature)
- No export to PDF/print

**Power-user behaviour:** subscribers like Frank create folders by occasion ("Sunday lunch," "school run") and curate them weekly.

### 5. Eye-Roll Tolerance Survey

**What it is:** A periodic in-app survey asking subscribers to rate jokes their kids have heard, capturing audience tolerance levels for personalisation.

**Current state:**
- Completion rate: 12% (very low)
- No output is currently shown back to the subscriber — they fill it in and see nothing
- Internally used for segmentation models

**Known weaknesses (per user research):**
- Feels clinical and breaks the spell of joke-telling
- Name is opaque — Stefan thought it was a usability study
- No reward / no feedback loop

**Open question for 2026:** keep, redesign, or kill?

### 6. Cringe Sign-Off (internal)

**What it is:** Every joke before shipping must be signed off by Quality & Cringe Control. Not subscriber-facing, but core to our quality moat.

**Current state:**
- 48-hour SLA
- ~95% first-time pass rate
- Sign-off rules documented internally; not currently visible to writers (a Project Punchline workstream is addressing this)

---

## Roadmap

### Already shipped (current product)

✅ Daily Joke (SMS + push + email + in-app)
✅ Archive with keyword search
✅ Saved folders
✅ Ask the Writers' Room (basic)
✅ Eye-Roll Tolerance Survey (v1)
✅ Cringe Sign-Off internal workflow

### In progress (Q2 2026)

🚧 **"Told before" log** — a date-stamp on every saved joke so subscribers don't repeat themselves
🚧 **Context search** — search by moment ("school run," "Sunday lunch," "bath time") instead of just keywords
🚧 **Ask the Writers' Room — turnaround SLA fix** — bringing miss rate down from 40% to <10%
🚧 **In-notification save** — let subscribers swipe a push notification to save the joke without opening the app

### Planned (Q3–Q4 2026)

📅 **Family plan** — multi-dad household subscription
📅 **Audience-age filter** — filter the archive by target age
📅 **Granddad mode** — larger text, simpler navigation, big buttons
📅 **Delivery tip per joke** — one-line coaching on how to deliver ("pause before the punchline")
📅 **GPM dashboard for subscribers** — Spotify Wrapped, but for jokes you've delivered

### Research phase (exploring)

🔬 **AI-assisted joke drafting (internal)** — tool for our writers, not replacing them
🔬 **Group chat integration** — drop a joke straight into a WhatsApp family chat
🔬 **Corporate gifting product** — pre-bundled subscriptions for Father's Day
🔬 **Annual joke book** — a physical book of the year's best jokes (2027)

---

## Product Metrics

### North Star Metric

**Weekly Active Dads** — subscribers who deliver at least one platform joke to a real audience in a 7-day window.

**Why this metric?**
- Measures real-world use, not just app opens.
- Strongly correlates with retention.
- Aligns the team around the moment of audience contact, not engagement-for-engagement's-sake.

**Current:** 6,200 weekly active dads
**Q4 2026 goal:** 12,000 weekly active dads

---

### Product health metrics

**Activation:**
- **Definition:** Subscriber delivers their first platform joke to a real audience within 14 days of signing up
- **Current:** 38% overall (28% for New Dads, 52% for Veteran Dads)
- **Target (2026):** 55% overall
- **Why it matters:** Activated subscribers are 4× more likely to renew at month 3

**Retention:**
- **Definition:** % of subscribers active in month N who are still active in month N+3
- **Current:** 65%
- **Target:** 78%
- **Why it matters:** Retention drives LTV; current LTV/CAC ratio is 2.8, target is 4.0

**Groans Per Minute (GPM) on shipped jokes:**
- **Definition:** Average reported groans per minute on Daily Joke deliveries
- **Current:** 1.3
- **Target:** 1.8

**Eye-Roll Rate (EBR):**
- **Definition:** % of delivered jokes that earn an eye-roll reaction
- **Current:** Tracked but not yet a target — instrumentation incomplete

**Time-To-Groan (TTG):**
- **Definition:** Time from joke idea to first audience delivery, across the company
- **Current:** 14 days
- **Target (per [[project-punchline-brief-v1.0]]):** 7 days

---

## Pricing & Packaging

### Current plans

**Free**
- One joke per week (taster)
- Basic archive (last 30 days only)
- Community support
- £0

**Pro** — £4.99/month or £49/year
- Daily Joke across all four channels
- Full archive access (~9,500 jokes)
- Saved folders (50-joke limit per folder)
- Ask the Writers' Room (72-hour SLA)
- Eye-Roll Tolerance Survey participation

**Family** (launching Q3 2026) — £8.99/month or £89/year
- Everything in Pro
- Up to 4 dad-profiles per household
- Granddad mode (large text)
- Shared "household folder" — jokes seen by the whole family
- Priority Ask the Writers' Room (24-hour SLA)

### Competitive pricing

| Product | Entry price | Notes |
|---------|-------------|-------|
| **Dad Jokes Co. Pro** | £4.99/mo | Our position |
| **Dad Jokes Co. Family** | £8.99/mo | Launching Q3 |
| Pun & Done Inc. | £1.99/mo | 60% cheaper, much lower quality |
| Giggle Direct | £2.40/mo (£29/yr) | Includes physical greeting cards |
| Joke book | £6.99 once | No churn, no upgrades |

**Our pricing strategy:** Premium, justified by quality and curation. Compete on value, not price.

---

## Tech Stack (light)

**Frontend:**
- React + TypeScript (web)
- React Native (iOS and Android)
- Tailwind CSS

**Backend:**
- Node.js + Express
- PostgreSQL (joke CMS, subscriber DB)
- Redis (delivery queue, caching)

**Delivery infrastructure:**
- Twilio (SMS)
- SendGrid (email)
- Firebase Cloud Messaging (push)
- Acast (podcast hosting)

**Data:**
- Mixpanel (engagement analytics)
- Custom internal "Punch Dashboard" (GPM, EBR, DJI rollups)

**Infrastructure:**
- AWS (hosting)
- Cloudflare (CDN)

---

## Product Principles in Action

### Example: How we shipped "Save in one tap"

**Principle: Meet the dad where he is.**
- Subscribers told us repeatedly: "I see a great joke at 8am, by 6pm I've forgotten it."
- Solution: a single tap on the SMS or push to save the joke to "For Later" — without opening the app.

**Principle: The groan is the product.**
- We also added a reaction-reply: "How did it land?" prompting subscribers to text back a groan/laugh/eye-roll emoji within 24 hours of saving.

**Principle: Real writers, not just algorithms.**
- Aggregated reactions feed the writers' room weekly review, so they see which saved jokes actually got told.

**Result:** Save rate from SMS went from 8% to 31% in the first month after launch.

---

## Active Product Projects (2026)

As the Punchline Platform PM, you're working on:

**Project 1: New Dad activation**
- Goal: Lift New Dad activation from 28% → 50%
- Timeline: Q1–Q2 2026
- Status: In progress (PRD nearing completion)

**Project 2: "Told before" log**
- Goal: Ship the single most-requested feature from user research
- Timeline: Q2 2026
- Status: PRD done, dev starts in 3 weeks

**Project 3: Ask the Writers' Room — SLA fix**
- Goal: Reduce missed SLAs from 40% to <10%
- Timeline: Q1 2026
- Status: Discovery (working with Joke Writing and Delivery on capacity model)

---

## Where to read more

- [[company-overview]] — context, mission, OKRs
- [[competitive-landscape]] — who we're up against
- [[maven/claude-code-fundamentals/Project-Punchline/GLOSSARY]] — GPM, EBR, DJI, all the acronyms
- [[project-punchline-brief-v1.0]] — internal transformation programme
- [[maven/claude-code-fundamentals/Project-Punchline/user-research/user-research-plan]] — current user research

---

**The Punchline Platform's job is to make sure no dad delivers the wrong joke to the wrong audience again. Everything else is a means to that end.**
