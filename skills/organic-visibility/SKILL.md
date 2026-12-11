---
name: organic-visibility
description: >-
  Method for making a site show up in Google (SEO), get extracted as the answer
  (AEO) and get cited by ChatGPT, Claude, Gemini and Perplexity (GEO), then turn
  that traffic into customers. Use when auditing or improving a site's organic
  traffic or AI visibility; planning which pages to create (programmatic pages,
  comparison and alternative pages, free tools, FAQs); writing or rewriting
  content so it ranks and gets cited; setting up robots.txt, sitemap, canonical,
  JSON-LD, llms.txt or Markdown versions of pages; or measuring Search Console
  and AI citation results.
---

# Organic Visibility

Organic visibility is an engineering problem with a funnel. Every organic visit
passes four gates, and each gate leaks on its own:

1. **Found**: the crawler reaches, renders and indexes the page.
2. **Extracted**: the engine lifts a passage of the page as the answer.
3. **Cited**: a generative engine names the page, with attribution, in its reply.
4. **Converted**: the person who arrives becomes a customer.

Fixing one gate never recovers what leaks at another, so the first question about
any problem is which gate is leaking. The work below is distilled from three
sources (see Provenance): Rafael Thayto's own sites, the method he tests on
AjustaCV and then replicates; the Primo Academy trail "Visibilidade Orgânica";
and, for the conversion gate only, Thallis Ribeiro's offer-first practice.

## Non-negotiables

- **Write for the person who asked.** Every page answers a real question with
  information that exists nowhere else on the site: its own data, its own
  example, its own verdict. Volume without that is slop, and slop is what both
  Google and the AI engines learn to skip.
- **Machines read what people read.** Structured data, `llms.txt` and Markdown
  versions describe content that is visible on the page. A version only robots
  see is cloaking.
- **Dates are facts.** `dateModified` and `lastmod` change only when the content
  changes.
- **Protect what already wins.** When a page is being cited by AI engines, keep
  its URL, title and description; an SEO tweak there can cost the citation
  (Thayto lost an AI spot right after changing them).
- **Measure before you touch, judge after 30 to 60 days.** Search and AI
  engines recrawl and re-rank on their own cycles; a one-week comparison proves
  nothing.

## Workflow

Run the steps in order for an audit or an improvement project. For a single
question (a robots rule, one page's copy), open the matching reference instead.

### 1. Take the baseline

Record, with today's date, before changing anything:

- Search Console, last 90 days, one row per URL: impressions, clicks, CTR,
  position. Organic conversions per landing page from the analytics tool.
- A **fixed question set**: 20 to 40 questions the audience really asks (support
  tickets, sales calls, forums, Search Console queries). Run each in every AI
  engine that matters and record cited (yes/no), the cited URL, and whether the
  brand appears as the source or only as an option. The set never changes later;
  it is the measuring instrument.
- AI and search bot hits in the server or CDN logs, if available.

Done when the baseline file exists in the project with its date and the
question set is saved one question per line.

### 2. Audit the four gates

Run `scripts/visibility_audit.py site <origin>` and
`scripts/visibility_audit.py page <url>...` for the mechanical checks, then work
through the checklists in the references for the rest. The output is one
spreadsheet, one row per URL, with: URL, impressions, clicks, CTR, position,
status, title, description, canonical, robots, H1, `@type`s, internal links in,
answer-first (yes/no), citable block (yes/no), author and date visible (yes/no).
The script fills status, title, description, canonical, robots, H1 and
`@type`s; the metrics come from Search Console, and internal links in, citable
block and visible author and date are checked by hand.

Done when every indexable URL in scope has every column filled.

### 3. Map intents to pages

List the questions people type around the product, cluster them by intent, and
give every cluster exactly one target URL, existing or to create. This is where
most growth comes from: Thayto's sites win on the pages that did not exist yet,
not on polishing the home page. Use [page-system](references/page-system.md) for
the page types and the programmatic matrix.

Done when every cluster has one target URL and no two URLs target the same
cluster.

### 4. Prioritize

Score each finding `impact / (effort x risk)`, each on 1 to 10, unknown effort
counted as high. The default order, when scores tie:

1. Indexing and canonical errors (they waste everything else).
2. Titles and descriptions of pages that already get impressions.
3. Answer-first blocks on pages that already rank.
4. Missing pages from step 3, highest-intent clusters first.
5. Core Web Vitals.
6. Machine-readable layer, entity and authority work.

Push back on full redesigns, stack migrations and link buying: none of them is
the bottleneck.

### 5. Implement

Change code and content, gate by gate, using the references. Every change is a
file and a line, not "improved SEO". Validate JSON-LD by parsing it in a test.

### 6. Verify and schedule the re-measure

Re-run the audit script on every changed URL, request reindexing in Search
Console, run the fixed question set once more as the day-0 record, and write
down the dates for the 30- and 60-day re-measure.

Done when the audit is clean on every changed URL and the re-measure dates are
recorded where the team will see them.

## Reference library

| When the work is about...                                                                     | Open                                                             |
| --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Crawl, rendering, indexing, robots, canonical, sitemap, internal links, Core Web Vitals, JS apps | [technical-foundation](references/technical-foundation.md)       |
| Which pages to create: intent map, programmatic matrix, free tools, comparisons, hubs           | [page-system](references/page-system.md)                         |
| Writing a page: titles, answer-first blocks, citable blocks, E-E-A-T, FAQs, content decay       | [answer-and-citation-writing](references/answer-and-citation-writing.md) |
| JSON-LD, AI bots in robots.txt, llms.txt, Markdown versions, feeds, MCP                         | [machine-readable-layer](references/machine-readable-layer.md)   |
| Links, digital PR, brand as an entity, sameAs, Wikidata, communities                            | [authority-and-entity](references/authority-and-entity.md)       |
| Search Console, analytics, logs, AI citation tracking, maintenance cadence                      | [measurement](references/measurement.md)                         |
| Turning organic visits into customers, and app store listings                                   | [conversion-and-aso](references/conversion-and-aso.md)           |

## Provenance

- **Rafael Thayto** ([@thayto_dev](https://x.com/thayto_dev)): method read from
  his sites (ajustacv.com, ajustalinkedin.com, minhatiragem.com, thaytool.com,
  thayto.com) and his posts on AEO/GEO/SEO, collected in December 2026. He
  reports 9k clicks from SEO and 3.5k from AI answers on AjustaCV, B2B leads
  going from 3-4 to 10-12 a day at a client, and BlindPay's AI visibility score
  going from under 2% to over 20% in two months. These are his own numbers.
- **Primo Academy**, trail "Visibilidade Orgânica: SEO, AEO e GEO na Prática" by
  Luciano dii Souza (aprenda.oprimo.dev, 31 lessons and the final project),
  content licensed CC BY-SA 4.0. The references adapt it; see
  [the license note](references/LICENSE-primo-academy.md).
- **Thallis Ribeiro** ([@thallisribeiro](https://x.com/thallisribeiro)): a
  compiled reading of his posts. His channel is paid ads, not organic search, so
  only his offer and landing-page rules enter, in the conversion reference.
