# Page system: which pages to build

Most organic growth comes from pages that do not exist yet. This is the core of
Rafael Thayto's method as his sites show it: choose the exact questions you want
to be the answer to, then give each one a page built from real data. In his
words: "you can't publish slop content... you should choose carefully where you
want to appear. I want to appear in searches about 'How to create tech CVs'. In
that case your resources should be related to that citation."

## 1. Map intents

Collect the questions people type, from free sources first:

- Google autocomplete and "related searches"; "People also ask".
- Search Console queries (the only real volume you get for free).
- Support tickets, sales calls, in-app search, community threads, app store
  reviews: the customer's own words.
- The fixed question set from the baseline, and what AI engines answer to it:
  who they cite is who you compete with.

Classify each question by intent; the intent decides the page format:

| Intent        | Example                               | Page format                                 |
| ------------- | ------------------------------------- | ------------------------------------------- |
| Informational | "how to describe ERP on a resume"     | Guide that answers in the first paragraph   |
| Commercial    | "best X", "X alternative", "is X worth it" | Comparison with explicit criteria       |
| Navigational  | "brand login", "brand pricing"        | The official page                           |
| Transactional | "optimize resume online", "buy X"     | Landing with price and one call to action   |

Rules:

- **One page per cluster.** Variants of the same intent ("task management",
  "organize team tasks") live on one page. Two pages on one cluster cannibalize
  each other; merge them with a `301`.
- **The results page is the source of truth for format.** Search the query and
  look at the top ten: if they are comparisons, build a comparison.
- **Long tail first.** A specific query with low volume converts far better than
  the head term ("tarefa equipes remotas" had 7.5% of the impressions and half
  the clicks of "gestão de tarefas" in the Primo example). One page for the
  head, many for the tail, all pointing to the same offer.
- **Brand and generic queries need different pages.** Generic brings volume,
  brand brings conversion.
- Keyword volume tools are optional. When a project has one (DataForSEO,
  Semrush), use it to rank clusters, not to invent them.

## 2. The page types

Thayto's sites are built from a small set of page types repeated with
discipline. Pick the ones the product supports.

### Programmatic matrix (entity x intent)

Choose one entity list the audience identifies with (professions, tarot cards,
signs, cities, integrations) and a handful of intents that apply to every
entity. Every cell is a page with a fixed URL pattern:

- AjustaCV: 159 professions x 8 intents: `/curriculo-para/<job>`,
  `/analisar-curriculo/<job>`, `/corrigir-curriculo/<job>`,
  `/fazer-curriculo/<job>`, `/otimizar-curriculo/<job>`,
  `/palavras-chave-curriculo/<job>`, `/resumo-profissional/<job>`,
  `/carta-apresentacao-para/<job>`, plus `/exemplos/<job>`.
- AjustaLinkedIn: 346 professions x 8 (`/headline-linkedin/<job>`,
  `/sobre-linkedin/<job>`, ...).
- Minha Tiragem: 78 tarot cards, each with love, work, advice, reversed,
  yes-or-no, card combinations, plus Lenormand and Sibilla decks, signs, and
  "equal hours".

What keeps a matrix from being thin content, and the test to apply before
publishing:

- **Per-entity data, not a swapped noun.** Each cell carries facts true only of
  that entity: the keywords job ads for that profession repeat (CNH E, MOPP for
  truck drivers; COREN, UTI adulto for nurses), the three errors that cost that
  profession points, a typical score versus the example's score (41 vs 95), a
  sample bullet with real numbers. Store this as data and render it; the
  template supplies only structure.
- **Each intent answers a different question.** The first paragraph of each
  page type answers its own query ("the keywords ATS looks for in nurse job ads
  are...", "a nurse's resume is usually rejected for three errors...").
- **Overlap test.** Compare two cells by 5-word shingles (Jaccard). On AjustaCV,
  different intents for one profession overlap 7-26%, and the same intent for
  two professions overlaps about 33%. If two cells overlap much more than that,
  they are one page: merge or add data.
- **Each cell links to its row and column** (see the internal links rules in
  [technical-foundation](technical-foundation.md)) and to the product.
- Start with the entities that have demand and data; grow the list as the
  data grows. A cell you cannot fill with true specifics does not get published.

### Free tool, and one landing per intent

A free tool earns links, citations and the first conversion. AjustaCV runs one
free resume analysis and publishes it under several landings, each written for
a different query and framing the same tool from that angle:
`/ats` (ATS score), `/analisar-curriculo` (score 0-100 per category),
`/verificador-de-curriculo` (checklist), `/teste-ats` (can the filter read your
file), `/avaliar-curriculo` (three answers: eligibility, fit, quality),
`/revisar-curriculo` (four review passes). The `llms.txt` describes each one by
its angle, so an engine picks the right one for the question.

Do this only when each angle is a real way people ask for the tool; the page
copy, examples and FAQ differ, not just the H1.

### Alternative and "is it worth it" pages

For each competitor people search for, a page that judges it fairly:
"Zety vale a pena no Brasil ou é melhor ajustar o currículo?", "beBee vale a
pena", "Gupy vs 99jobs". What makes them citable:

- First-hand verification with a date: "we went to zety.com/br, the pricing page
  and its Reclame Aqui profile in September 2026".
- Exact facts with their source (trial price, renewal price, refund window).
- What the competitor does well, stated plainly, before where it falls short.
- A named, quotable test the reader can run ("the reverse copy-and-paste rule":
  export the PDF, select all, paste into a plain editor; if columns mix, the
  ATS will too).
- Before/after examples, then the alternative, then a decision section and an
  FAQ that repeats the comparison questions people ask.

### Comparison table page

For software, one page comparing the product with its named alternatives on
the criteria that decide (thaytool's `/compare`: isolation model, persistence,
cloud, pricing). The title is the comparison itself ("thaytool vs Superset vs
Conductor vs Maestri vs tmux"), the table sits near the top, and every claim
links out to the competitor's own docs ("Read them yourself. Every claim links
out.").

### Examples

Complete worked examples per entity (`/exemplos/<job>`: a full resume, why it
passes the ATS, the keywords, the score before and after, a button that opens
the editor with the example loaded). Examples are the most citable asset a
product has: concrete, complete, specific.

### Guides and blog

Answer-first articles for informational clusters, each linking to the matching
matrix pages and the tool. AjustaCV has about 750 such guides organized in 12
themes. Write them with
[answer-and-citation-writing](answer-and-citation-writing.md).

### Hub pages

One index of everything (AjustaCV `/recursos`: every article, tool and template
by theme, plus reading trails by situation), and one hub per theme or entity
type. Hubs make the matrix reachable and give AI crawlers one page to learn the
site from.

### Timely pages

Pages tied to a dated event the audience is searching for right now, published
before the peak: "Tarot das Eleições 2026", "Tarot de Ano Novo 2027",
"Calendário da sorte japonês 2027". Thayto's eleicoes2026brasil.com reached 36,667
impressions and 691 clicks in its first week.

### Product and pricing pages

The landing states the outcome and the price in the first screen, then proof,
then the steps, then the guarantees, then an FAQ. AjustaCV's home: "Antes de se
candidatar, veja a nota do seu currículo", the price per tier, "Prazo de 24
horas, ou reembolso", "7 dias para desistir". See
[conversion-and-aso](conversion-and-aso.md).

## 3. Multiply reach without duplicating

- **Languages.** Translate the matrix and guides into the languages the product
  serves, with localized slugs and `hreflang` (Minha Tiragem: about 1,070 pages
  each in English and Spanish).
- **Sister sites.** One product per domain, cross-linked in the footer
  (AjustaCV and AjustaLinkedIn), and a personal site that links to every
  product and is linked back from each (Thayto's thayto.com -> thayto labs ->
  each tool, every tool -> labs and thayto.com). Each site needs its own
  audience and content; a network of thin sites is a link scheme.
- **Free API, CLI or MCP server** over the same data (AjustaCV CLI via
  `npx ajusta@latest`, Minha Tiragem's MCP server): agents can use the product,
  not just read about it. See [machine-readable-layer](machine-readable-layer.md).

## Output of this step

A table with one row per cluster: cluster, intent, sample queries, target URL
(existing or to create), page type, data source for its specifics, priority.
Every planned page has a filled "data source" cell; a page without one is not
on the plan.
