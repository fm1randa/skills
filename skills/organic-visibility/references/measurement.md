# Measurement

Each tool answers one question: Search Console says what the search engine did
with the site, analytics says what the visit became, server logs say what the
crawler actually found, and a fixed question set says what AI engines answer.
Adapted from the Primo Academy trail (CC BY-SA 4.0, see
[the license note](LICENSE-primo-academy.md)), with Thayto's practice.

## Search Console (and Bing Webmaster Tools)

- Work per URL and per query, never from the site-wide average position, which
  mixes unrelated queries into a number nobody searched.
- Read each URL row and act on its pattern:

  | Pattern                          | Diagnosis                         | Action                                    |
  | -------------------------------- | --------------------------------- | ----------------------------------------- |
  | Good position, low CTR           | Snippet does not convince         | Rewrite title and description             |
  | High CTR, poor position          | Promising page, weak relevance    | Deepen content, internal links            |
  | Zero impressions                 | Indexing                          | URL Inspection before any rewrite         |
  | Healthy but small volume         | Content misses what people search | Back to the intent map                    |

- URL Inspection answers "why is this page missing": unknown, discovered but not
  indexed, indexed but not shown, or shown. Never rewrite a page that was never
  indexed.
- Expected CTR by position (market order of magnitude, positions 1-10): 28%,
  15%, 11%, 9%, 7%, 5%, 4%, 3%, 3%, 2%. Use it to size opportunities, not to
  predict.

## Analytics and logs

- Analytics: organic sessions, conversions per organic session, landing pages.
  Divide organic conversions by organic sessions only.
- AI referrals (chatgpt.com, perplexity.ai, claude.ai, gemini.google.com,
  copilot.microsoft.com) appear as referral traffic. Segment them: Thayto
  reports that most visitors arriving from ChatGPT convert, and that his
  product analytics (PostHog) shows more than Search Console does.
- Server or CDN logs: which bots visit, which URLs, which status codes. The
  first question to ask: what statuses did Googlebot and the AI bots get in the
  last two weeks? No AI bot visits means no AI citation is possible; check
  `robots.txt` and the CDN's bot settings.

## AI visibility: the fixed question set

Answers in chat produce no click and no session, so Search Console reads zero
whether or not the brand is cited. Measure directly:

1. Write 20-40 questions the audience really asks, once, one per line. They
   never change; changing them breaks comparability.
2. Run every question in each engine that matters (ChatGPT, Claude, Gemini,
   Perplexity, Google AI Overviews), from a clean session (Thayto checks in an
   incognito tab), two or three times each.
3. Record date, engine, question, cited (yes/no), cited URL, and the role:
   **source** ("according to X...") or **option** (listed among others), and
   which competitors appeared.
4. Compute **share of voice**: the percentage of questions where the brand is
   cited, against each competitor, on the same set.
5. Compare week over week on the same engine, same set, same time of day.
   Ignore swings of a few points; models change and answers vary.

Read the raw rows, not only the percentage: questions never cited are the gap
list (a page to create or fix); the URL cited most is the page to strengthen;
questions a competitor wins are the next content.

Automate the run (a script reads the questions, calls each engine's API with
search enabled, records the rows) and keep the interpretation manual. Paid
trackers exist (Profound and others, which Thayto points to for AI visibility
scores); the fixed set is the free version and the one you control.

When citations do not come, check in this order: the passage is not
self-contained; the page has no visible date; the opinion has no author; the
claim has no number with a source. Then check whether the bots visit at all.

## Timing

- Measure before changing anything; keep the baseline with its date.
- Judge technical and title changes after 30-60 days; engines recrawl and
  re-rank on their own cycles. A week-two verdict leads to the wrong reversal.
- Change one thing per page per test.
- AI visibility can move fast and break fast: Thayto saw a new site reach 19k
  impressions and 141 clicks in under 30 days, and lost an AI spot after
  changing URLs and titles. Treat pages that are being cited as production.

## Maintenance cadence

| When        | Time        | What                                                                 |
| ----------- | ----------- | -------------------------------------------------------------------- |
| Weekly      | 30 min      | Fixed question set run; AI referral sessions                         |
| Monthly     | 30-60 min   | Search Console coverage, per-URL performance, errors; bot statuses in logs |
| Quarterly   | An afternoon | Pages that lost position, stale facts, new pages without links, missing answer blocks |
| Twice a year | A day      | Core Web Vitals p75, heavy dependencies, third-party scripts         |

Give each review an owner. A page that drops 40% is an incident: set an alert
the way you would for production errors. If there is no time to maintain 200
pages, keep 10 excellent ones and consolidate the rest. It is a long game:
"if you stop, you fall behind".
