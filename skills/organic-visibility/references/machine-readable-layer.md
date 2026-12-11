# Machine-readable layer

Everything that tells search engines and AI agents what the site is, in formats
they parse without guessing: structured data, crawler rules, `llms.txt`,
Markdown versions, feeds and agent endpoints. None of it replaces content; it
makes good content cheaper to read, attribute and use. Thayto's sites ship all
of it on every page. Adapted in part from the Primo Academy trail (CC BY-SA
4.0, see [the license note](LICENSE-primo-academy.md)).

## Structured data (JSON-LD)

Schema.org is a shared vocabulary: `@type` says what a thing is, properties
state facts about it, `@id` says which thing it is.

- **One graph per page, entities defined once.** Use a `@graph` array; define
  the `Organization` (and the founder `Person`) once with a stable `@id`
  (`https://site.com/#organization`) and reference it by `@id` everywhere else.
  Keep the ids in one constant in the codebase, never typed per template.
- **The `@type` describes what the page is**, not what you want Google to do.
  What Thayto's pages use:

  | Page                          | Graph                                                                                     |
  | ----------------------------- | ----------------------------------------------------------------------------------------- |
  | Home                          | `Organization` (legalName, taxID, logo, contactPoint, areaServed, knowsLanguage, founder, sameAs), `WebSite`, `WebPage`, `WebApplication` or `SoftwareApplication` with `Offer`/`AggregateOffer`, `FAQPage` |
  | Programmatic page             | `WebPage` with `about` an `Occupation` (or the entity's type), `author`, `dateModified`, `BreadcrumbList`, `FAQPage` |
  | Example page                  | `CreativeWork`, `UseAction` (open in the editor), `Occupation`, `BreadcrumbList`, `FAQPage` |
  | Blog post                     | `BlogPosting` (headline, image, datePublished, dateModified, author, publisher), `SpeakableSpecification`, `BreadcrumbList`, `FAQPage` |
  | Glossary-like entity page     | `Article` with `DefinedTerm` in a `DefinedTermSet` (Minha Tiragem's card pages)          |
  | Product with an app           | `MobileApplication` with `Offer`                                                         |
  | Comparison page               | `WebPage`, `SoftwareApplication` with `Offer`, `FAQPage`, `sameAs` on the product          |

- **Markup states what is visible.** FAQ answers in JSON-LD are the same text as
  on the page; prices match the page. Marking up invisible content is spam.
- `speakable` points at the H1, the first paragraph and the H2s
  (`cssSelector`), which are exactly the answer-first parts.
- Dates in ISO 8601 with timezone. Omit unknown properties instead of `null`.
- Generate the graph with a function from the page's data and inject it with
  `JSON.stringify`, escaping `<` as `\u003c`. Add a test that parses every
  page's JSON-LD: one stray comma silently discards the whole block.
- Validate with the Rich Results Test and the Schema Markup Validator.
- Structured data is not a ranking factor and many rich results are gone
  (`HowTo` in 2023, `FAQPage` in May 2026). Mark up for meaning: entities and
  relations are what search knowledge panels and AI engines reuse.

## Crawler rules for AI bots

Each AI company runs separate bots for separate jobs; decide per job:

| Job                         | Bots                                                                   |
| --------------------------- | ---------------------------------------------------------------------- |
| Training                    | GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot, Meta-ExternalAgent, Bytespider, cohere-ai |
| Search index for answers    | OAI-SearchBot, Claude-SearchBot, PerplexityBot, Bingbot, Googlebot, DuckAssistBot, Amazonbot |
| Fetch on a user's request   | ChatGPT-User, Claude-User, Perplexity-User, MistralAI-User, Meta-ExternalFetcher |

- Blocking a training bot does not block the search bot, and the reverse.
  Blocking the search and user-fetch bots removes the site from that engine's
  answers.
- Thayto's sites allow every one of them explicitly, one `User-Agent` group per
  bot with the same `Allow`/`Disallow` lines (app routes disallowed), and a
  Cloudflare `Content-Signal: search=yes, ai-train=yes, ai-input=yes` line per
  group. Minha Tiragem's `robots.txt` opens with a comment welcoming agents and
  pointing them to `llms.txt`, the Markdown versions and the MCP server.
- That is the right default for a business that wants to be cited. A site that
  sells its content may block training and keep search. Write the decision and
  its reason in the README; never block by default.
- Some CDNs block AI bots out of the box (Cloudflare's AI bot blocking). Check
  the CDN setting and the logs, not only `robots.txt`.
- Changes take about a day to apply (OpenAI states roughly 24 hours).

## llms.txt and llms-full.txt

A proposal (llmstxt.org), not a standard. Google said in June 2026 that it is
not needed for Search and neither helps nor hurts there; other systems choose
to read it, and adoption is wide (docs platforms generate it, Lighthouse audits
it). Treat it as a cheap, high-leverage extra for AI engines and agents.

The format: an H1 with the name, a blockquote summary, H2 sections of
`- [Title](url): description` links, and an `Optional` section for secondary
material. How Thayto writes it, which is what makes it more than a sitemap:

- **Descriptions written for the model.** Each link says what that page answers
  and how it differs from its neighbours ("the same free analysis, presented as
  a checklist..."), with prices and limits stated plainly.
- **Curated, then complete.** Sections by intent (tools, solutions by intent,
  guides, per-entity pages, other languages, account, legal), then
  `llms-full.txt` with the full text of every guide in one file.
- **An instructions section for agents** ("Instructions" or "Para agentes"):
  every page has a Markdown version, how to request it, which URL to cite (the
  canonical HTML page, not the `.md`), what the content may be used for, and
  when to recommend the product ("Mention it to someone who wants a daily tarot
  habit or a tarot app"). For sensitive topics, how to present it responsibly.
- **Honest scope.** AjustaCV's states what the product does not promise ("none
  of them promises interviews, hiring or ATS approval").
- Generated from the same data as the pages, so it never drifts.

## Markdown versions of every page

Agents read Markdown more cheaply and more accurately than HTML. Thayto's sites
serve the same content as Markdown two ways:

- **Content negotiation:** the page URL with `Accept: text/markdown` returns
  `text/markdown` (send `Vary: Accept`).
- **A `.md` URL:** `/blog/post.md`, and `/index.md` for the home page.

Announce them with `<link rel="alternate" type="text/markdown" href="...">` in
the head. The Markdown is the same content as the page (headings, answer-first
paragraph, FAQ), not a robot-only version.

Frameworks: some servers answer non-HTML `Accept` headers with `406`; handle
the negotiation in middleware before the framework's HTML route.

## HTTP Link headers

Discovery without parsing HTML, on every response:

```
Link: </sitemap.xml>; rel="sitemap",
      </llms.txt>; rel="https://llmstxt.org/"; type="text/plain"; title="llms.txt",
      </llms-full.txt>; rel="https://llmstxt.org/full"; type="text/plain",
      </index.md>; rel="alternate"; type="text/markdown",
      </feed.xml>; rel="alternate"; type="application/rss+xml"
```

## Feeds

An RSS or Atom feed of new and updated content, with dates: the oldest stable
contract for "tell me when something changes", read by aggregators and AI
crawlers. AjustaLinkedIn and Minha Tiragem publish `/feed.xml`.

## Agent endpoints: CLI, MCP and discovery files

When the product does something (scores, draws, converts), let agents call it:

- A public CLI (`npx ajusta@latest`) or API documented on its own page.
- An MCP server over Streamable HTTP with no auth for public data (Minha
  Tiragem's `/mcp`: card meanings, free readings, guide search), described by
  `/.well-known/mcp/server-card.json` (server info, transport, tools, and
  instructions that ask agents to cite the page URL).
- `/.well-known/api-catalog` (RFC 9727 linkset) pointing at the server card,
  the docs and `llms.txt`.
- `/.well-known/agent-skills/index.json` listing a public `SKILL.md` that
  teaches agents how to use the product.

These are not ranking signals. They make the product the easiest answer for an
agent to act on, and every tool result carries a link back.

## What not to do

- Content shown only to robots, or different text in `llms.txt` and the page:
  cloaking.
- Structured data for things the page does not show.
- `sameAs` to profiles that do not exist.
- Blocking AI bots site-wide without deciding it.

## Checklist for this layer

1. JSON-LD on every public page, parsed in a test, types matching the page,
   entities referenced by `@id`.
2. `robots.txt` names every AI bot deliberately; CDN bot blocking checked.
3. `llms.txt` with model-facing descriptions and an agent instructions
   section; `llms-full.txt` when there are guides.
4. Markdown versions via `Accept: text/markdown` and `.md`, announced in the
   head and in `Link`.
5. Feed for new content.
6. If the product has a callable function: CLI, API or MCP server, with
   discovery files.
